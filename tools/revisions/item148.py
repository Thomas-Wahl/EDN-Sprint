"""Item 148 · Infections naso-sinusiennes de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

SPILF = ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com")
CFORL = ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org")
HAS = ("HAS · Choix et durées d’antibiothérapie : sinusite", "https://www.has-sante.fr")

LOT = Lot(items=[148], theme={148: "orl"}, icone={148: "ear"}, etiquette={148: "Infections naso-sinusiennes"})
C = LOT.cartes.append

C(Carte("sin-def", "148-01", "maladies", "Infections naso-sinusiennes", "match", 2,
    "Associe chaque infection à sa définition",
    ["Appariement infections naso-sinusiennes"],
    ["Fosses nasales, cavum, sinus", "Âge"],
    "Définitions",
    "Rhinite : fosses nasales ; rhinopharyngite : fosses nasales et cavum (enfant) ; sinusite : muqueuse sinusienne ; ethmoïdite : sinus ethmoïdal du jeune enfant.",
    CFORL, saisie=appariement(("Inflammation des fosses nasales et du cavum", "Rhinopharyngite"), ("Inflammation de la muqueuse d’un sinus", "Sinusite"),
                              ("Œdème palpébral fébrile du jeune enfant", "Ethmoïdite"))))
C(Carte("sin-etio", "148-02", "germes", "Germes des sinusites bactériennes", "multi", 2,
    "Bactéries responsables des sinusites aiguës purulentes ?",
    ["Pneumocoque, Haemophilus influenzae, Moraxella, streptocoque"],
    ["Surinfection après rhinite virale", "Dentaire si maxillaire unilatérale"],
    "Germes",
    "Les sinusites aiguës sont le plus souvent virales ; la surinfection bactérienne implique pneumocoque, Haemophilus influenzae, Moraxella catarrhalis, streptocoques ; anaérobies si origine dentaire.",
    SPILF, saisie=multiple("+Streptococcus pneumoniae", "+Haemophilus influenzae", "+Moraxella catarrhalis", "Pseudomonas aeruginosa", "Clostridioides difficile")))
C(Carte("sin-dentaire", "148-02", "etiologies", "Sinusite maxillaire d’origine dentaire", "diagnosis", 3,
    "Rhinorrhée purulente fétide unilatérale avec cacosmie chez l’adulte : diagnostic ?",
    ["Sinusite d’origine dentaire", "Sinusite odontogène", "Sinusite maxillaire dentaire"],
    ["Anaérobies", "Cliché panoramique", "Traiter la cause"],
    "Unilatérale fétide",
    "Une sinusite maxillaire unilatérale, fétide, fait rechercher une cause dentaire (germes anaérobies) : panoramique dentaire ou scanner, traitement dentaire.",
    CFORL))
C(Carte("sin-diag", "148-03", "signes", "Sinusite maxillaire aiguë purulente", "multi", 2,
    "Arguments en faveur d’une sinusite maxillaire aiguë bactérienne ?",
    ["Douleur unilatérale, augmentée penché en avant, pulsatile, persistant plus de 3 jours, rhinorrhée purulente unilatérale"],
    ["2 critères majeurs sur 3", "Après une rhinopharyngite"],
    "Bactérienne",
    "Arguments : douleur sous-orbitaire unilatérale ou majorée penché en avant, pulsatile, maximale le soir, persistant malgré le traitement symptomatique plus de 3 jours ; rhinorrhée purulente unilatérale.",
    SPILF, saisie=multiple("+Douleur unilatérale", "+Douleur majorée tête penchée en avant", "Évolution de 3 jours", "+Rhinorrhée purulente unilatérale",
                           "Rhinorrhée claire bilatérale", "Éternuements en salve")))
C(Carte("sin-frontale", "148-03", "maladies", "Sinusites à risque", "multi", 3,
    "Localisations de sinusite qui imposent une antibiothérapie d’emblée ?",
    ["Frontale, ethmoïdale, sphénoïdale"],
    ["Risque de complications", "Imagerie"],
    "Localisations",
    "Les sinusites frontales, ethmoïdales et sphénoïdales exposent à des complications (orbitaires, méningées, intracrâniennes) : antibiothérapie d’emblée ; le maxillaire est la plus fréquente.",
    SPILF, saisie=multiple("+Frontale", "+Ethmoïdale", "+Sphénoïdale", "Maxillaire non compliquée", "Rhinopharyngite")))
C(Carte("sin-rhinopharyngite", "148-04", "maladies", "Rhinopharyngite aiguë", "diagnosis", 1,
    "Jeune enfant, rhinorrhée, fièvre modérée, toux, tympans normaux : diagnostic ?",
    ["Rhinopharyngite aiguë", "Rhinopharyngite", "Rhume"],
    ["Pas d’antibiotique", "Évolution en 7-10 jours", "Complications : otite, sinusite"],
    "Virale",
    "La rhinopharyngite est une infection virale bénigne du jeune enfant (rhinorrhée, obstruction nasale, fièvre modérée), résolutive en 7 à 10 jours ; l’examen recherche une otite.",
    SPILF))
C(Carte("sin-rhino-complic", "148-04", "complications", "Complications de la rhinopharyngite", "multi", 3,
    "Complications de la rhinopharyngite à surveiller chez l’enfant ?",
    ["Otite moyenne aiguë, sinusite, conjonctivite purulente, laryngite, bronchiolite"],
    ["Fièvre > 3 jours", "Réexaminer"],
    "Complications",
    "Otite moyenne aiguë (la plus fréquente), sinusite (ethmoïdite chez le petit), conjonctivite purulente, laryngite, bronchiolite ; reconsulter si fièvre > 3 jours ou aggravation.",
    SPILF, saisie=multiple("+Otite moyenne aiguë", "+Conjonctivite purulente", "Pneumonie franche lobaire", "+Laryngite", "Appendicite", "Infection urinaire")))
C(Carte("sin-rhinite", "148-05", "maladies", "Rhinite allergique", "diagnosis", 2,
    "Éternuements en salves, rhinorrhée claire, prurit nasal et oculaire chaque printemps ?",
    ["Rhinite allergique", "Rhinite allergique saisonnière", "Pollinose"],
    ["Pollens", "Prick-tests", "Antihistaminiques"],
    "Récurrence annuelle",
    "La rhinite allergique associe éternuements, rhinorrhée claire, obstruction et prurit, souvent avec conjonctivite ; diagnostic par prick-tests ; antihistaminiques et corticoïdes nasaux.",
    CFORL))
C(Carte("sin-rhinite-types", "148-05", "maladies", "Types de rhinites", "match", 3,
    "Associe chaque rhinite à son mécanisme",
    ["Appariement rhinites"],
    ["Aiguë ou chronique", "Allergique ou non"],
    "Rhinites",
    "Rhinite virale (aiguë, contagieuse), allergique (IgE, saisonnière ou perannuelle), médicamenteuse (vasoconstricteurs au long cours), vasomotrice (non allergique).",
    CFORL, saisie=appariement(("Usage prolongé de vasoconstricteurs nasaux", "Rhinite médicamenteuse"), ("Prick-test positif aux acariens", "Rhinite allergique perannuelle"),
                              ("Rhume contagieux de l’hiver", "Rhinite virale"), ("Rhinorrhée au froid, tests négatifs", "Rhinite vasomotrice"))))
C(Carte("sin-ethmoidite", "148-06", "maladies", "Ethmoïdite aiguë", "diagnosis", 2,
    "Jeune enfant, fièvre élevée, œdème palpébral supérieur unilatéral inflammatoire : diagnostic ?",
    ["Ethmoïdite aiguë", "Ethmoïdite"],
    ["Jeune enfant", "Rechercher une complication orbitaire", "Urgence"],
    "Œdème palpébral",
    "L’ethmoïdite aiguë du jeune enfant donne un œdème palpébral inflammatoire de l’angle interne, fébrile ; rechercher une complication orbitaire (exophtalmie, ophtalmoplégie, baisse de vision).",
    SPILF))
C(Carte("sin-ethmoidite-mm", "148-12", "signes", "Iconographie de l’ethmoïdite", "truefalse", 3,
    "Photographie d’une ethmoïdite aiguë de l’enfant : vrai ou faux ?",
    ["Œdème palpébral unilatéral prédominant à l’angle interne ; exophtalmie = complication"],
    ["Paupière supérieure", "Œil fermé"],
    "Aspect",
    "Œdème inflammatoire palpébral, débutant à l’angle interne de l’œil, unilatéral ; une exophtalmie, une ophtalmoplégie ou une mydriase signent une complication orbitaire.",
    SPILF, saisie=vrai_faux("V L’œdème débute à l’angle interne de l’œil | L’œdème débute à l’angle externe de l’œil", "V Une exophtalmie signe une complication | Une exophtalmie est banale", "F L’atteinte est habituellement bilatérale | L’atteinte est habituellement unilatérale",
                            "F La fièvre est absente | La fièvre est habituelle")))
C(Carte("sin-rhino-tt", "148-07", "prises-en-charge", "Traitement de la rhinopharyngite", "truefalse", 1,
    "Rhinopharyngite de l’enfant : vrai ou faux ?",
    ["Lavages de nez et paracétamol ; pas d’antibiotique"],
    ["Virale", "Pas de vasoconstricteur chez l’enfant"],
    "Symptomatique",
    "Traitement symptomatique : lavage nasal au sérum physiologique, antipyrétique ; pas d’antibiotique, de vasoconstricteur nasal (contre-indiqué avant 15 ans), d’antitussif ou de mucolytique chez le petit.",
    SPILF, saisie=vrai_faux("V Les lavages de nez sont recommandés | Les lavages de nez sont déconseillés", "F Un antibiotique prévient l’otite | Un antibiotique ne prévient pas l’otite", "F Les vasoconstricteurs nasaux sont indiqués chez l’enfant de 4 ans | Les vasoconstricteurs nasaux sont contre-indiqués chez l’enfant de 4 ans",
                            "V Le paracétamol traite la fièvre | Le paracétamol est contre-indiqué")))
C(Carte("sin-rhinite-tt", "148-07", "medicaments", "Traitement de la rhinite allergique", "treatment", 3,
    "Traitement de fond le plus efficace sur l’obstruction d’une rhinite allergique persistante ?",
    ["Corticoïde nasal", "Corticoïdes intranasaux", "Corticothérapie nasale"],
    ["Antihistaminique H1", "Éviction de l’allergène", "Désensibilisation"],
    "Obstruction",
    "Rhinite allergique : éviction allergénique, antihistaminiques H1 oraux, corticoïdes nasaux (plus efficaces sur l’obstruction), immunothérapie allergénique si contrôle insuffisant.",
    CFORL))
C(Carte("sin-atb", "148-08", "medicaments", "Antibiothérapie de la sinusite maxillaire", "treatment", 2,
    "Antibiotique de première intention d’une sinusite maxillaire aiguë purulente de l’adulte ?",
    ["Amoxicilline"],
    ["7 jours", "Allergie : pristinamycine ou C2G-C3G selon le type", "Fluoroquinolone si frontale ou sphénoïdale"],
    "Sinusite",
    "Sinusite maxillaire purulente : amoxicilline 3 g par jour en 3 prises pendant 7 jours (HAS 2021) ; si allergie, céfuroxime-axétil (sans contre-indication aux céphalosporines) ou pristinamycine ; lévofloxacine réservée aux formes frontales, sphénoïdales ou compliquées.",
    HAS, precisions=[P("Durée habituelle ?", saisie=unique("+7 jours", "14 jours", "21 jours"))]))
C(Carte("sin-atb-vf", "148-08", "prises-en-charge", "Indications de l’antibiothérapie", "truefalse", 3,
    "Sinusite de l’adulte : vrai ou faux ?",
    ["Antibiotique si maxillaire purulente avérée, frontale, ethmoïdale ou sphénoïdale"],
    ["Pas pour la rhinite purulente", "Rhinorrhée purulente ≠ bactérienne"],
    "Indications",
    "L’antibiothérapie est indiquée pour une sinusite maxillaire purulente avérée, les sinusites frontales, ethmoïdales, sphénoïdales, ou compliquées ; une rhinorrhée purulente au cours d’une rhinopharyngite ne suffit pas.",
    HAS, saisie=vrai_faux("V Une sinusite frontale justifie un antibiotique | Une sinusite frontale ne justifie pas d’antibiotique", "F Une rhinorrhée purulente au 3e jour d’un rhume impose un antibiotique | Une rhinorrhée purulente au 3e jour d’un rhume n’impose pas d’antibiotique",
                          "V Une sinusite sphénoïdale justifie une imagerie | Une sinusite sphénoïdale se passe d’imagerie", "F La durée de traitement est de 15 jours | La durée de traitement est le plus souvent de 5 à 7 jours")))
C(Carte("sin-ethmo-tt", "148-09", "prises-en-charge", "Prise en charge de l’ethmoïdite", "multi", 3,
    "Prise en charge d’une ethmoïdite aiguë de l’enfant ?",
    ["Hospitalisation si forme sévère, antibiothérapie IV (C3G + métronidazole ou amoxicilline-clavulanate), scanner si complication suspectée"],
    ["Œil", "Drainage si abcès"],
    "Ethmoïdite",
    "Ethmoïdite non compliquée : amoxicilline-acide clavulanique ; formes sévères ou compliquées : hospitalisation, C3G IV ± métronidazole, scanner, avis ORL et ophtalmologique, drainage d’un abcès sous-périosté.",
    SPILF, saisie=multiple("+Amoxicilline-acide clavulanique si forme non compliquée", "+Scanner si signe orbitaire", "Collyre antibiotique", "+Hospitalisation si forme sévère",
                           "Abstention thérapeutique", "Corticothérapie")))
C(Carte("sin-imagerie", "148-10", "imagerie", "Imagerie des sinusites", "match", 4,
    "Associe chaque situation à l’imagerie indiquée",
    ["Appariement situation et imagerie"],
    ["Pas d’imagerie si maxillaire simple", "Scanner"],
    "Imagerie",
    "Sinusite maxillaire typique : aucune imagerie ; complication, sinusite frontale ou sphénoïdale, échec : scanner des sinus ; suspicion de complication cérébrale : IRM.",
    CFORL, saisie=appariement(("Sinusite maxillaire typique", "Aucune imagerie"), ("Sinusite sphénoïdale", "Scanner des sinus"),
                              ("Céphalées et troubles de conscience", "IRM cérébrale"))))
C(Carte("sin-prelev", "148-11", "biologie", "Prélèvement microbiologique", "multi", 5,
    "Indications d’un prélèvement microbiologique dans une sinusite ?",
    ["Échec de l’antibiothérapie, complication, immunodépression, sinusite nosocomiale"],
    ["Prélèvement au méat moyen sous endoscopie", "Non systématique"],
    "Prélèvement",
    "Le prélèvement (méat moyen sous endoscopie ou ponction) est réservé aux échecs, formes compliquées, immunodéprimés et sinusites nosocomiales.",
    CFORL, saisie=multiple("+Échec de deux antibiothérapies", "+Sinusite compliquée", "+Immunodépression", "Sinusite maxillaire typique de l’adulte sain", "Rhinite virale")))
C(Carte("sin-complic", "148-13", "complications", "Sinusite compliquée", "multi", 2,
    "Signes d’alerte d’une sinusite compliquée ?",
    ["Œdème palpébral, exophtalmie, diplopie, baisse d’acuité, syndrome méningé, troubles de conscience"],
    ["Orbitaires", "Endocrâniennes"],
    "Alerte",
    "Signes orbitaires (œdème palpébral, exophtalmie, ophtalmoplégie, baisse d’acuité) ou neurologiques (céphalées intenses, syndrome méningé, confusion, déficit) imposent une prise en charge urgente.",
    SPILF, saisie=multiple("+Exophtalmie", "Rhinorrhée claire", "+Syndrome méningé", "+Baisse d’acuité visuelle", "Rhinorrhée purulente", "Douleur maxillaire isolée")))
C(Carte("sin-thrombophleb", "148-13", "complications", "Thrombophlébite du sinus caverneux", "diagnosis", 5,
    "Sinusite sphénoïdale, fièvre, exophtalmie bilatérale et ophtalmoplégie ?",
    ["Thrombophlébite du sinus caverneux", "Thrombose du sinus caverneux"],
    ["Paralysie des III, IV, VI", "IRM", "Anticoagulation discutée"],
    "Complication veineuse",
    "La thrombophlébite du sinus caverneux complique une sinusite sphénoïdale ou ethmoïdale : exophtalmie, ophtalmoplégie, chémosis bilatéralisé ; IRM et antibiothérapie IV urgente.",
    CFORL))
C(Carte("sin-chronique", "148-14", "etiologies", "Causes des sinusites chroniques", "multi", 4,
    "Causes de rhinosinusite chronique ?",
    ["Polypose naso-sinusienne, origine dentaire, aspergillome, mucoviscidose, dyskinésie ciliaire, tumeur"],
    ["Plus de 12 semaines", "Unilatérale : tumeur"],
    "Chronique",
    "Rhinosinusite chronique (> 12 semaines) : polypose (asthme, intolérance à l’aspirine), cause dentaire, aspergillome (pâte d’obturation), mucoviscidose, dyskinésie ciliaire, déficit immunitaire ; unilatérale : éliminer une tumeur.",
    CFORL, saisie=multiple("+Polypose naso-sinusienne", "Otite séreuse", "+Mucoviscidose", "+Origine dentaire", "Rhinite virale", "Migraine")))
C(Carte("sin-widal", "148-14", "maladies", "Syndrome de Widal", "diagnosis", 4,
    "Polypose naso-sinusienne, asthme et intolérance à l’aspirine : quel syndrome ?",
    ["Syndrome de Widal", "Maladie respiratoire exacerbée par l’aspirine", "Triade de Widal"],
    ["Anosmie", "AINS contre-indiqués", "Corticoïdes nasaux"],
    "Association",
    "Le syndrome de Widal associe polypose naso-sinusienne, asthme et intolérance à l’aspirine et aux AINS ; anosmie fréquente ; traitement par corticoïdes nasaux, chirurgie, biothérapies.",
    CFORL))

LOT.combos += [
    ("Rhinites et rhinopharyngites", ["sin-def", "sin-rhinopharyngite", "sin-rhino-tt", "sin-rhino-complic", "sin-rhinite"]),
    ("Sinusite de l’adulte", ["sin-diag", "sin-etio", "sin-atb", "sin-frontale", "sin-complic"]),
    ("Ethmoïdite", ["sin-ethmoidite", "sin-ethmoidite-mm", "sin-ethmo-tt"]),
]

# --- variantes 2026-12 ---
C(Carte("sin-v-ethmo-scan", "148-09", "imagerie", "Ethmoïdite compliquée", "single", 6,
    "Ethmoïdite avec ophtalmoplégie et baisse d’acuité. Examen urgent ?",
    ["Scanner injecté orbitaire"],
    ["Abcès", "Coupes", "Contraste"],
    "Compliquée",
    "Ethmoïdite de l’enfant : hospitalisation si forme sévère ou compliquée (ophtalmoplégie, baisse d’acuité, mydriase, anesthésie cornéenne, chémosis), scanner injecté en urgence (abcès sous-périosté), antibiothérapie IV (C3G + métronidazole ou amoxicilline-acide clavulanique), drainage chirurgical si abcès.",
    SPILF, saisie=unique("+Scanner injecté orbitaire", "Échographie orbitaire", "IRM différée", "Radiographie standard des sinus")))
C(Carte("sin-v-ethmo-diag", "148-06", "signes", "Diagnostic d’ethmoïdite", "truefalse", 6,
    "Ethmoïdite aiguë de l’enfant : vrai ou faux ?",
    ["Œdème palpébral unilatéral fébrile"],
    ["Paupière", "Âge", "Côté"],
    "Jeune enfant",
    "Ethmoïdite aiguë : jeune enfant, fièvre élevée, œdème palpébral inflammatoire unilatéral prédominant à l’angle interne de l’œil, rhinorrhée purulente homolatérale. Rechercher les signes de gravité orbitaires.",
    CFORL, saisie=vrai_faux("V L’œdème palpébral prédomine à l’angle interne | L’œdème palpébral prédomine à l’angle externe",
                            "V L’ethmoïdite touche surtout le jeune enfant | L’ethmoïdite touche surtout l’adulte",
                            "F L’œdème palpébral est bilatéral | L’œdème palpébral est unilatéral")))
C(Carte("sin-v-def", "148-01", "maladies", "Infections nasosinusiennes", "single", 6,
    "Inflammation de la muqueuse des fosses nasales et des sinus ?",
    ["Rhinosinusite"],
    ["Cavités", "Muqueuse", "Face"],
    "Définition",
    "Infections nasosinusiennes : rhinopharyngite (fosses nasales et rhinopharynx, virale), rhinosinusite aiguë (muqueuse nasale et sinusienne : maxillaire, frontale, ethmoïdale, sphénoïdale), ethmoïdite de l’enfant. Sinusites frontales, ethmoïdales et sphénoïdales exposent à des complications graves.",
    CFORL, saisie=unique("+Rhinosinusite", "Rhinopharyngite", "Ethmoïdite", "Otite moyenne")))
C(Carte("sin-v-photo", "148-12", "signes", "Aspect d’une ethmoïdite", "single", 6,
    "Photo d’enfant fébrile : paupière supérieure gonflée, rouge, angle interne, un seul côté ?",
    ["Ethmoïdite aiguë"],
    ["Sinus", "Orbite", "Unilatéral"],
    "Enfant fébrile",
    "Aspect typique : œdème inflammatoire unilatéral de la paupière supérieure prédominant à l’angle interne, chez un enfant fébrile. Diagnostics différentiels : dacryocystite (tuméfaction sous le canthus interne), orgelet, conjonctivite, piqûre d’insecte.",
    CFORL, saisie=unique("+Ethmoïdite aiguë", "Conjonctivite virale", "Orgelet", "Dacryocystite")))
C(Carte("sin-w-eth-hospit", "148-09", "prises-en-charge", "Ethmoïdite de l’enfant", "single", 6,
    "Ethmoïdite aiguë extériorisée du nourrisson : prise en charge ?",
    ["Hospitalisation et antibiotiques IV"],
    ["Orbite", "Céfotaxime", "Surveillance"],
    "Urgence pédiatrique",
    "L’ethmoïdite aiguë du nourrisson et de l’enfant impose une hospitalisation, une antibiothérapie IV (C3G ± fosfomycine ou clindamycine selon gravité), une surveillance ophtalmologique et un scanner si signe de complication.",
    SPILF, saisie=unique("+Hospitalisation et antibiotiques IV", "Amoxicilline orale à domicile", "Lavage nasal et surveillance", "Corticoïdes oraux sans antibiotique chez l’enfant")))
C(Carte("sin-w-eth-scanner", "148-09", "imagerie", "Ethmoïdite de l’enfant", "single", 6,
    "Ethmoïdite avec exophtalmie et ophtalmoplégie : examen urgent ?",
    ["Scanner orbitaire injecté"],
    ["Abcès sous-périosté", "Collection", "Orbite"],
    "Complication orbitaire",
    "Exophtalmie, ophtalmoplégie, baisse visuelle ou mydriase signent une complication orbitaire : scanner injecté en urgence pour rechercher un abcès sous-périosté ou orbitaire à drainer.",
    CFORL, saisie=unique("+Scanner orbitaire injecté", "Radiographie des sinus", "Échographie orbitaire", "IRM cérébrale programmée à distance")))
C(Carte("sin-w-eth-diag", "148-06", "signes", "Diagnostic d’ethmoïdite", "single", 6,
    "Nourrisson fébrile, œdème inflammatoire de l’angle interne de l’œil : diagnostic ?",
    ["Ethmoïdite aiguë"],
    ["Paupière supérieure", "Angle interne", "Fièvre"],
    "Infection des cellules ethmoïdales",
    "L’ethmoïdite aiguë du nourrisson et du jeune enfant se révèle par une fièvre élevée et un œdème palpébral inflammatoire débutant à l’angle interne de l’œil, sans conjonctivite purulente.",
    CFORL, saisie=unique("+Ethmoïdite aiguë", "Conjonctivite bactérienne", "Orgelet", "Dacryocystite aiguë du nouveau-né")))
C(Carte("sin-w-eth-vf", "148-06", "signes", "Diagnostic d’ethmoïdite", "truefalse", 6,
    "Ethmoïdite aiguë de l’enfant : vrai ou faux ?",
    ["Œdème palpébral fébrile"],
    ["Paupière", "Âge", "Orbite"],
    "Urgence",
    "L’ethmoïdite touche surtout le jeune enfant (sinus ethmoïdal présent dès la naissance) ; elle peut se compliquer d’atteinte orbitaire, de thrombophlébite ou de méningite.",
    CFORL, saisie=vrai_faux("V Elle peut survenir chez le nourrisson | Elle survient après 15 ans",
                            "V Une baisse visuelle est un signe de gravité | Une baisse visuelle est un signe banal",
                            "V La fièvre est souvent élevée | La fièvre est souvent absente")))
C(Carte("sin-w-def", "148-01", "maladies", "Infections nasosinusiennes", "single", 6,
    "Inflammation de la muqueuse nasale et du cavum, virale, de l’enfant : nom ?",
    ["Rhinopharyngite"],
    ["Cavum", "Virus", "Enfant"],
    "Atteinte haute",
    "Infections nasosinusiennes : rhinite (fosses nasales), rhinopharyngite (fosses nasales et cavum, surtout virale chez l’enfant), sinusite (cavités sinusiennes), ethmoïdite.",
    CFORL, saisie=unique("+Rhinopharyngite", "Sinusite maxillaire", "Ethmoïdite", "Laryngite sous-glottique")))
C(Carte("sin-w-eth-photo", "148-12", "signes", "Aspect d’une ethmoïdite", "single", 6,
    "Photographie d’ethmoïdite : aspect typique de la paupière ?",
    ["Œdème rouge de la paupière supérieure"],
    ["Angle interne", "Inflammation", "Unilatéral"],
    "Atteinte palpébrale",
    "Aspect typique : œdème inflammatoire unilatéral, rouge, de la paupière supérieure prédominant à l’angle interne, chez un enfant fébrile.",
    CFORL, saisie=unique("+Œdème rouge de la paupière supérieure", "Vésicules palpébrales", "Paupière normale", "Chalazion de la paupière inférieure isolé")))
C(Carte("sin-w-compl-frontal", "148-13", "complications", "Sinusite compliquée", "single", 6,
    "Sinusite frontale avec céphalées intenses et œdème frontal : risque ?",
    ["Complication intracrânienne"],
    ["Abcès", "Méningite", "Thrombophlébite"],
    "Diffusion",
    "Les sinusites frontales, ethmoïdales et sphénoïdales exposent à des complications graves : méningite, abcès cérébral, thrombophlébite, complications orbitaires ; signes d’alerte imposant un avis spécialisé.",
    CFORL, saisie=unique("+Complication intracrânienne", "Allergie", "Polypose", "Rhinite chronique saisonnière")))
C(Carte("sin-w-compl-vf", "148-13", "complications", "Sinusite compliquée", "truefalse", 6,
    "Signes de sinusite compliquée : vrai ou faux ?",
    ["Signes orbitaires ou méningés"],
    ["Œil", "Nuque", "Céphalée"],
    "Gravité",
    "Signes d’alerte : syndrome méningé, exophtalmie, œdème palpébral, troubles de la mobilité oculaire, baisse visuelle, douleurs insomniantes non calmées.",
    CFORL, saisie=vrai_faux("V Un syndrome méningé impose une hospitalisation | Un syndrome méningé se traite en ville",
                            "V Une exophtalmie est un signe d’alerte | Une exophtalmie est un signe banal",
                            "V Une sinusite sphénoïdale peut se compliquer | Une sinusite sphénoïdale est bénigne")))
C(Carte("sin-w-rhino-ttt", "148-07", "medicaments", "Traitement de la rhinopharyngite", "single", 6,
    "Rhinopharyngite aiguë de l’enfant : traitement ?",
    ["Lavages nasaux et paracétamol"],
    ["Symptomatique", "Viral", "Sérum physiologique"],
    "Sans antibiotique",
    "La rhinopharyngite est virale : traitement symptomatique (lavages nasaux, paracétamol) ; pas d’antibiotique, pas de vasoconstricteur chez l’enfant, pas de mucolytique.",
    SPILF, saisie=unique("+Lavages nasaux et paracétamol", "Amoxicilline", "Corticoïdes", "Vasoconstricteur nasal pendant dix jours")))
C(Carte("sin-w-rhino-vaso", "148-07", "medicaments", "Traitement de la rhinite", "single", 6,
    "Vasoconstricteurs oraux pour un rhume : risque à connaître ?",
    ["AVC et infarctus"],
    ["Pseudoéphédrine", "Effets graves", "ANSM"],
    "Effets cardiovasculaires",
    "Les vasoconstricteurs oraux (pseudoéphédrine) exposent à des effets graves (AVC, infarctus, HTA) disproportionnés pour une maladie bénigne : déconseillés.",
    SPILF, saisie=unique("+AVC et infarctus", "Hypoglycémie", "Hypothyroïdie", "Insuffisance surrénale aiguë")))
C(Carte("sin-w-adulte-amox", "148-08", "medicaments", "Traitement de la sinusite de l’adulte", "single", 6,
    "Sinusite maxillaire aiguë purulente de l’adulte : durée de l’amoxicilline ?",
    ["7 jours"],
    ["Durée courte", "Pneumocoque", "Première ligne"],
    "Durée",
    "Sinusite maxillaire aiguë purulente : amoxicilline 7 jours ; allergie : pristinamycine ou céphalosporine selon le cas ; fluoroquinolones réservées aux formes frontales, ethmoïdales, sphénoïdales ou échecs.",
    HAS, saisie=unique("+7 jours", "3 jours", "21 jours", "6 semaines comme une ostéite")))
C(Carte("sin-w-adulte-indic", "148-08", "prises-en-charge", "Traitement de la sinusite de l’adulte", "single", 6,
    "Sinusite maxillaire de l’adulte : critère justifiant l’antibiotique ?",
    ["Douleur unilatérale persistante"],
    ["Rhinorrhée purulente", "Évolution", "Critères"],
    "Probabilité bactérienne",
    "Antibiotique si au moins 2 critères : douleur infraorbitaire unilatérale persistante ou pulsatile, augmentation de la douleur, rhinorrhée unilatérale purulente, persistance au-delà de 3 jours ; ou origine dentaire.",
    HAS, saisie=unique("+Douleur unilatérale persistante", "Rhinorrhée claire", "Fièvre à 38 °C", "Obstruction nasale bilatérale isolée")))
C(Carte("sin-w-diag-dent", "148-03", "etiologies", "Diagnostic de sinusite", "single", 6,
    "Sinusite maxillaire unilatérale fétide récidivante : cause à rechercher ?",
    ["Origine dentaire"],
    ["Molaire", "Anaérobies", "Panoramique"],
    "Foyer de voisinage",
    "Une sinusite maxillaire unilatérale à pus fétide évoque une origine dentaire (molaires supérieures) : panoramique dentaire ou cone beam, soins dentaires, antibiotique couvrant les anaérobies.",
    CFORL, saisie=unique("+Origine dentaire", "Allergie", "Polypose", "Mucoviscidose de l’adulte jeune")))
C(Carte("sin-w-diag-vf", "148-03", "signes", "Diagnostic de sinusite", "truefalse", 6,
    "Diagnostic de sinusite aiguë de l’adulte : vrai ou faux ?",
    ["Diagnostic clinique"],
    ["Douleur", "Rhinorrhée", "Imagerie"],
    "Pas d’imagerie en routine",
    "Le diagnostic de sinusite maxillaire aiguë est clinique ; la radiographie des sinus n’est plus indiquée ; le scanner est réservé aux formes compliquées, récidivantes ou atypiques.",
    HAS, saisie=vrai_faux("V La radiographie des sinus n’est plus indiquée | La radiographie des sinus est indiquée en routine",
                          "V La douleur augmente en penchant la tête | La douleur disparaît en penchant la tête",
                          "V Une rhinopharyngite précède souvent | Une rhinopharyngite protège de la sinusite")))
C(Carte("sin-w-rhino-diag", "148-04", "signes", "Rhinopharyngite", "single", 6,
    "Nourrisson, rhinorrhée, fièvre à 38,5 °C depuis 2 jours, tympans normaux : diagnostic ?",
    ["Rhinopharyngite"],
    ["Virus", "Cavum", "Crèche"],
    "Infection virale",
    "La rhinopharyngite associe rhinorrhée, obstruction nasale, fièvre modérée, toux ; examen des tympans systématique (otite associée) ; évolution spontanément favorable en 7 à 10 jours.",
    SPILF, saisie=unique("+Rhinopharyngite", "Otite moyenne aiguë", "Ethmoïdite", "Pneumonie franche lobaire aiguë")))
C(Carte("sin-w-rhino-otite", "148-04", "complications", "Rhinopharyngite", "single", 6,
    "Complication à rechercher systématiquement chez l’enfant atteint de rhinopharyngite ?",
    ["Otite moyenne aiguë"],
    ["Tympans", "Otoscopie", "Fièvre prolongée"],
    "Complication fréquente",
    "Les complications de la rhinopharyngite de l’enfant sont surtout l’otite moyenne aiguë (examen des tympans) et la conjonctivite ; plus rarement sinusite, ethmoïdite.",
    SPILF, saisie=unique("+Otite moyenne aiguë", "Méningite", "Pneumothorax", "Insuffisance cardiaque aiguë du nourrisson")))
C(Carte("sin-w-rhinite-all", "148-05", "maladies", "Rhinite allergique", "single", 6,
    "Rhinite allergique suspectée : examen de première intention ?",
    ["Prick-tests cutanés"],
    ["Allergologue", "Pollens", "Sensibilisation"],
    "Diagnostic allergologique",
    "La rhinite allergique associe rhinorrhée claire, éternuements en salves, prurit nasal et oculaire, obstruction, de façon saisonnière ou perannuelle ; tests cutanés ; antihistaminiques, corticoïdes nasaux.",
    CFORL, saisie=unique("+Prick-tests cutanés", "Scanner des sinus", "Rhinoscopie", "Biopsie de la muqueuse nasale sous anesthésie")))
C(Carte("sin-w-rhinite-unilat", "148-05", "signes", "Rhinite", "single", 6,
    "Obstruction nasale unilatérale avec épistaxis chez l’adulte : conduite ?",
    ["Endoscopie nasale"],
    ["Tumeur", "Fibroscopie", "ORL"],
    "Signe d’alerte",
    "Les symptômes unilatéraux persistants (obstruction, épistaxis, rhinorrhée) imposent une endoscopie nasale à la recherche d’une tumeur ; la rhinite banale est bilatérale.",
    CFORL, saisie=unique("+Endoscopie nasale", "Antihistaminique", "Lavages nasaux", "Antibiotique pendant 7 jours")))
C(Carte("sin-w-etio-virus", "148-02", "germes", "Étiologies des infections nasosinusiennes", "single", 6,
    "Agents les plus fréquents des rhinopharyngites aiguës ?",
    ["Virus"],
    ["Rhinovirus", "Saison", "Contagion"],
    "Origine virale",
    "Les rhinopharyngites sont virales (rhinovirus, coronavirus, VRS, adénovirus) ; les sinusites bactériennes sont dues surtout au pneumocoque, à Haemophilus influenzae et à Moraxella catarrhalis.",
    SPILF, saisie=unique("+Virus", "Staphylocoque doré", "Streptocoque A", "Anaérobies d’origine dentaire")))
C(Carte("sin-w-prelev", "148-11", "germes", "Prélèvements microbiologiques", "single", 6,
    "Situation justifiant un prélèvement microbiologique dans une sinusite ?",
    ["Échec ou complication"],
    ["Ponction", "Méat moyen", "Immunodépression"],
    "Documentation",
    "Un prélèvement (méat moyen sous endoscopie, ponction) est indiqué en cas d’échec, de complication, d’immunodépression ou de sinusite nosocomiale ; il n’est pas utile dans la forme simple.",
    CFORL, saisie=unique("+Échec ou complication", "Première sinusite simple", "Rhinopharyngite", "Rhinite allergique saisonnière")))
C(Carte("sin-w-img", "148-10", "imagerie", "Imagerie des infections nasosinusiennes", "single", 6,
    "Sinusite récidivante de l’adulte : examen d’imagerie de référence ?",
    ["Scanner des sinus"],
    ["Coupes", "Méats", "Os"],
    "Bilan anatomique",
    "Le scanner des sinus (ou cone beam) est l’examen de référence en cas de sinusite compliquée, récidivante ou chronique, ou de doute ; la radiographie standard n’a plus d’indication.",
    CFORL, saisie=unique("+Scanner des sinus", "Radiographie de Blondeau", "Échographie", "IRM cérébrale avec injection")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("sin-u-et1", "148-02", "etiologies", "Sinusite maxillaire dentaire", "single", 5,
    "Sinusite maxillaire unilatérale, rhinorrhée fétide : cause à rechercher ?",
    ["Cause dentaire"],
    ["Anaérobies", "Mauvaise odeur", "Unilatéral"],
    "Origine",
    "Les sinusites aiguës sont le plus souvent virales ; une sinusite maxillaire unilatérale à rhinorrhée fétide fait rechercher une cause dentaire (germes anaérobies), justifiant un antibiotique couvrant les anaérobies.",
    CFORL, saisie=unique("+Cause dentaire", "Allergie aux acariens", "Polypose nasosinusienne", "Reflux gastro-œsophagien")))
C(Carte("sin-u-et2", "148-02", "germes", "Rhinopharyngite", "single", 4,
    "Rhinopharyngite aiguë de l’enfant : agent le plus fréquent ?",
    ["Rhinovirus"],
    ["Virus", "Saison", "Bénin"],
    "Agent",
    "Les rhinopharyngites sont virales (rhinovirus surtout, coronavirus, VRS, adénovirus) ; pas d’antibiotique.",
    SPILF, saisie=unique("+Rhinovirus", "Streptocoque A", "Haemophilus influenzae", "Staphylococcus aureus")))
C(Carte("sin-u-dg1", "148-03", "signes", "Sinusite maxillaire", "truefalse", 5,
    "Sinusite maxillaire aiguë de l’adulte : vrai ou faux ?",
    ["Clinique, scanner si compliquée"],
    ["Douleur", "Soir", "Imagerie"],
    "Diagnostic",
    "Sinusite maxillaire : douleur sous-orbitaire unilatérale, pulsatile, maximale le soir, persistant malgré le traitement symptomatique plus de 3 jours, rhinorrhée purulente ; diagnostic clinique, scanner réservé aux formes compliquées ou atypiques ; les sinusites frontales, ethmoïdales et sphénoïdales exposent à des complications.",
    CFORL, saisie=vrai_faux("V La douleur est maximale le soir | La douleur est maximale en début de matinée",
                            "V Le scanner est réservé aux formes compliquées | Le scanner est demandé d’emblée",
                            "V La persistance au-delà de 3 jours de traitement symptomatique est un argument | La guérison en 24 heures est un argument")))
C(Carte("sin-u-rp1", "148-04", "signes", "Rhinopharyngite", "single", 4,
    "Rhinopharyngite de l’enfant : évolution attendue ?",
    ["Guérison en 7 à 10 jours"],
    ["Virus", "Bénigne", "Spontanée"],
    "Évolution",
    "La rhinopharyngite est une infection virale bénigne du jeune enfant, résolutive en 7 à 10 jours ; examen des tympans systématique ; reconsulter si fièvre > 3 jours ou gêne respiratoire.",
    SPILF, saisie=unique("+Guérison en 7 à 10 jours", "Chronicité au-delà de 3 mois", "Otite moyenne aiguë dans la majorité des cas", "Évolution vers une sinusite chronique")))
C(Carte("sin-u-rp2", "148-04", "prises-en-charge", "Rhinopharyngite", "multi", 5,
    "Rhinopharyngite de l’enfant : éléments de la prise en charge ?",
    ["Examen des tympans", "Lavages de nez", "Reconsulter si fièvre > 3 jours"],
    ["Otoscopie", "Sérum", "Surveillance"],
    "Conduite",
    "Rhinopharyngite : examen des tympans, lavages de nez, antipyrétique si inconfort ; pas d’antibiotique ; reconsulter si fièvre > 3 jours, otalgie ou gêne respiratoire.",
    SPILF, saisie=multiple("+Examen des tympans", "+Lavages de nez", "+Reconsulter si fièvre > 3 jours", "Amoxicilline 6 jours", "Radiographie des sinus")))
C(Carte("sin-u-cpl1", "148-13", "complications", "Sinusite compliquée", "multi", 5,
    "Sinusite aiguë : signes d’alerte d’une complication ?",
    ["Œdème palpébral", "Troubles de la mobilité oculaire", "Céphalée intense", "Raideur de nuque"],
    ["Orbite", "Méninges", "Avis ORL"],
    "Signes d’alerte",
    "Signes d’une sinusite compliquée : œdème ou inflammation palpébrale, exophtalmie, troubles de la mobilité oculaire, baisse visuelle, céphalée intense, douleurs insomniantes non calmées, signes méningés ou neurologiques ; prise en charge urgente, scanner, antibiothérapie IV.",
    CFORL, saisie=multiple("+Œdème palpébral", "Mobilité oculaire normale", "+Céphalée intense", "+Raideur de nuque", "Rhinorrhée claire", "Éternuements")))
C(Carte("sin-u-cpl2", "148-13", "complications", "Ethmoïdite", "single", 5,
    "Enfant, fièvre, œdème palpébral supérieur et exophtalmie : diagnostic ?",
    ["Ethmoïdite aiguë compliquée"],
    ["Orbite", "Scanner", "Urgence"],
    "Complication orbitaire",
    "L’ethmoïdite aiguë de l’enfant se complique de cellulite orbitaire (œdème palpébral, exophtalmie, troubles oculomoteurs) : scanner et antibiothérapie IV urgente.",
    CFORL, saisie=unique("+Ethmoïdite aiguë compliquée", "Conjonctivite virale banale", "Orgelet de la paupière supérieure", "Chalazion inflammatoire isolé")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("sin-s-rh1", "148-05", "medicaments", "Rhinite médicamenteuse", "single", 5,
    "Obstruction nasale chronique chez un utilisateur de vasoconstricteurs nasaux : diagnostic ?",
    ["Rhinite médicamenteuse"],
    ["Rebond", "Long cours", "Sevrage"],
    "Démarche",
    "Rhinites : allergique (prick-tests), infectieuse, médicamenteuse (vasoconstricteurs au long cours : rebond), hormonale ; les symptômes unilatéraux persistants (obstruction, épistaxis, rhinorrhée purulente) imposent une endoscopie nasale à la recherche d’une tumeur.",
    CFORL, saisie=unique("+Rhinite médicamenteuse", "Rhinite allergique", "Polypose nasosinusienne", "Rhinite atrophique")))
C(Carte("sin-s-rh2", "148-05", "signes", "Rhinite et examen", "single", 5,
    "Rhinite chronique : examen clinique clé chez le spécialiste ?",
    ["Endoscopie nasale"],
    ["Fosses nasales", "Optique", "Méats"],
    "Examen",
    "L’examen des fosses nasales par endoscopie nasale précise l’aspect de la muqueuse, recherche polypes et tumeur, surtout en cas de symptômes unilatéraux.",
    CFORL, saisie=unique("+Endoscopie nasale", "Radiographie des sinus", "IRM cérébrale", "Audiogramme")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("sin-j-eth1", "148-06", "complications", "Ethmoïdite : gravité", "multi", 5,
    "Ethmoïdite aiguë de l’enfant : signes de complication orbitaire ?",
    ["Exophtalmie", "Ophtalmoplégie", "Baisse d’acuité visuelle"],
    ["Scanner", "Abcès sous-périosté"],
    "Gravité",
    "Ethmoïdite : œdème palpébral inflammatoire fébrile de l’angle interne, chez le jeune enfant (sinus ethmoïdal présent dès la naissance). Exophtalmie, ophtalmoplégie, baisse d’acuité, mydriase aréflexique ou anesthésie cornéenne imposent un scanner en urgence (abcès, cellulite orbitaire).",
    CFORL, saisie=multiple("+Exophtalmie", "+Ophtalmoplégie", "+Baisse d’acuité visuelle", "Rhinorrhée claire", "Éternuements en salve")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("sin-h-eth2", "148-09", "medicaments", "Ethmoïdite : antibiothérapie", "single", 5,
    "Ethmoïdite aiguë sévère de l’enfant : antibiothérapie IV ?",
    ["C3G et métronidazole"],
    ["Anaérobies", "Hospitalisation"],
    "Traitement",
    "Forme sévère : hospitalisation, antibiothérapie IV (céfotaxime ou ceftriaxone + métronidazole, ou amoxicilline-acide clavulanique), scanner injecté en urgence pour rechercher un abcès sous-périosté et drainage si abcès. Forme modérée : amoxicilline-acide clavulanique per os avec surveillance.",
    SPILF, saisie=unique("+C3G et métronidazole", "Amoxicilline orale en monothérapie", "Fluoroquinolone", "Vancomycine")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("sin-g-def1", "148-01", "maladies", "Sinusite : localisation grave", "single", 5,
    "Sinusite avec céphalée rétro-orbitaire intense, insomniante : localisation à craindre ?",
    ["Sphénoïdale"],
    ["Complications", "Profond"],
    "Siège",
    "Rhinosinusites aiguës : maxillaire (la plus fréquente, souvent virale ou dentaire), frontale, ethmoïdale (enfant, risque orbitaire), sphénoïdale (céphalée rétro-orbitaire, risque de thrombophlébite et méningite) : ces trois dernières imposent une imagerie et un traitement rapide.",
    CFORL, saisie=unique("+Sphénoïdale", "Maxillaire", "Rhinopharyngite", "Rhinite allergique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("sin-f-eth1", "148-12", "complications", "Ethmoïdite : complication orbitaire", "single", 6,
    "Ethmoïdite de l’enfant avec ophtalmoplégie et mydriase : signification ?",
    ["Complication orbitaire"],
    ["Abcès", "Œil"],
    "Gravité",
    "Ethmoïdite aiguë : œdème palpébral unilatéral prédominant à l’angle interne, tuméfaction sous le canthus interne, fièvre ; exophtalmie, ophtalmoplégie, baisse d’acuité ou mydriase signent une complication orbitaire (abcès sous-périosté) : scanner en urgence.",
    CFORL, saisie=unique("+Complication orbitaire", "Conjonctivite associée", "Forme bénigne", "Allergie médicamenteuse")))
C(Carte("sin-f-rhi1", "148-07", "medicaments", "Rhinite allergique : immunothérapie", "single", 6,
    "Rhinite allergique mal contrôlée malgré corticoïde nasal et éviction : option ?",
    ["Immunothérapie allergénique"],
    ["Désensibilisation", "Allergène"],
    "Traitement",
    "Rhinopharyngite : lavage nasal au sérum physiologique, paracétamol, pas d’antibiotique ; les vasoconstricteurs oraux exposent à des effets graves (AVC, infarctus) ; rhinite allergique : éviction, antihistaminiques, corticoïde nasal, immunothérapie allergénique si contrôle insuffisant.",
    HAS, saisie=unique("+Immunothérapie allergénique", "Antibiothérapie prolongée", "Corticoïdes oraux au long cours", "Vasoconstricteur nasal continu")))
C(Carte("sin-f-adu1", "148-08", "medicaments", "Sinusite frontale : antibiotique", "single", 6,
    "Sinusite frontale de l’adulte, allergie aux bêta-lactamines : antibiotique ?",
    ["Lévofloxacine"],
    ["Fluoroquinolone", "Gravité"],
    "Molécule",
    "Sinusite maxillaire purulente avérée : amoxicilline 7 jours (céfuroxime-axétil si allergie sans contre-indication aux céphalosporines) ; une rhinorrhée purulente au cours d’une rhinopharyngite ne suffit pas ; sinusites frontale, ethmoïdale ou sphénoïdale : amoxicilline-acide clavulanique 7 jours ; une fluoroquinolone active sur le pneumocoque (lévofloxacine) n’est utilisée qu’en cas de contre-indication aux bêta-lactamines (HAS).",
    SPILF, saisie=unique("+Lévofloxacine", "Amoxicilline", "Ciprofloxacine", "Céfixime")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("sin-d-prel1", "148-11", "biologie", "Prélèvement dans la sinusite", "single", 4,
    "Sinusite maxillaire aiguë : indication du prélèvement microbiologique ?",
    ["Échec du traitement"],
    ["Endoscopie", "Méat"],
    "Indication",
    "Infections naso-sinusiennes : le prélèvement n’est pas utile dans la forme simple ; il est réservé aux échecs, aux complications, aux sinusites nosocomiales ou de l’immunodéprimé ; il se fait au méat moyen sous endoscopie ou par ponction du sinus.",
    SPILF, saisie=unique("+Échec du traitement", "Premier épisode non compliqué", "Rhinorrhée claire bilatérale", "Fièvre modérée de 48 heures")))
C(Carte("sin-d-prel2", "148-11", "biologie", "Site du prélèvement sinusien", "single", 5,
    "Sinusite : site du prélèvement microbiologique ?",
    ["Méat moyen sous endoscopie"],
    ["Fosse nasale", "Drainage"],
    "Technique",
    "Prélèvement au méat moyen sous endoscopie (ou ponction du sinus) ; l’écouvillon narinaire, contaminé, n’a pas d’intérêt.",
    SPILF, saisie=unique("+Méat moyen sous endoscopie", "Écouvillon de l’entrée narinaire", "Prélèvement de gorge", "Hémoculture isolée")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("sin-n-img1", "148-10", "imagerie", "Imagerie d’une sinusite aiguë", "single", 4,
    "Sinusite aiguë compliquée : examen de référence ?",
    ["Scanner injecté"],
    ["Orbite", "Cérébrale"],
    "Examen",
    "Sinusite aiguë non compliquée : pas d’imagerie ; la radiographie standard n’a plus d’indication. Scanner (ou cone beam) si sinusite compliquée, récidivante, chronique, échec ou forme sphénoïdale ; IRM si suspicion de complication cérébrale.",
    SPILF, saisie=unique("+Scanner injecté", "Radiographie de Blondeau", "Échographie des sinus maxillaires", "Panoramique dentaire")))
C(Carte("sin-n-img2", "148-10", "imagerie", "Radiographie des sinus", "truefalse", 4,
    "Imagerie des sinusites aiguës : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Blondeau", "Cone beam"],
    "Indications",
    "La radiographie standard n’a plus d’indication ; scanner ou cone beam si compliquée, récidivante ou chronique ; IRM si complication cérébrale suspectée.",
    SPILF, saisie=vrai_faux("V La radiographie standard n’a plus d’indication | La radiographie standard reste l’examen de première intention", "V L’IRM est demandée si complication cérébrale suspectée | L’IRM est demandée dans la sinusite maxillaire simple", "V Le scanner est indiqué si sinusite récidivante | Le scanner est indiqué dans la sinusite simple de l’adulte")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("sin-m-chr2", "148-14", "seuils", "Sinusite chronique : durée", "single", 4,
    "Rhinosinusite chronique : durée des symptômes ?",
    ["> 12 semaines"],
    ["Chronicité", "Obstruction"],
    "Durée",
    "Rhinosinusite chronique : symptômes > 12 semaines (obstruction, rhinorrhée, douleur, anosmie).",
    CFORL, saisie=unique("+> 12 semaines", "> 3 jours", "> 10 jours", "> 1 an")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("sin-p-rhi1", "148-05", "imagerie", "Rhinite unilatérale", "unique", 3,
    "Obstruction nasale unilatérale persistante : examen indispensable ?",
    ["Endoscopie nasale"],
    ["Nez", "Tumeur"],
    "Examen",
    "Les symptômes unilatéraux persistants (obstruction, épistaxis, rhinorrhée) imposent une endoscopie nasale à la recherche d’une tumeur ; la rhinite banale est bilatérale.",
    CFORL, saisie=unique("+Endoscopie nasale", "Radiographie des sinus", "Tests cutanés allergologiques", "Lavage nasal et réévaluation à 6 mois")))
C(Carte("sin-p-rhi2", "148-05", "maladies", "Type de rhinite", "match", 3,
    "Indice clinique et type de rhinite : appariez.",
    ["Appariement"],
    ["Nez", "Orientation"],
    "Orientation",
    "Éternuements en salves, prurit, saison : rhinite allergique. Vasoconstricteurs nasaux au long cours : rhinite médicamenteuse. Symptômes unilatéraux persistants : tumeur à éliminer par endoscopie.",
    CFORL, saisie=appariement(("Éternuements en salves saisonniers", "Rhinite allergique"), ("Vasoconstricteurs au long cours", "Rhinite médicamenteuse"), ("Obstruction unilatérale persistante", "Tumeur à éliminer"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("sin-n2-loc1", "148-01", "complications", "Sinusites à risque", "multiple", 3,
    "Localisations de sinusite exposant à des complications graves ?",
    ["Frontale", "Ethmoïdale", "Sphénoïdale"],
    ["Sinus", "Gravité"],
    "Siège",
    "Les sinusites frontale, ethmoïdale et sphénoïdale exposent à des complications (orbitaires, méningées, thrombophlébite) : imagerie (scanner) et traitement rapide. La sinusite maxillaire est la plus fréquente et la moins grave.",
    SPILF, saisie=multiple("+Frontale", "+Ethmoïdale", "+Sphénoïdale", "Maxillaire aiguë purulente", "Rhinite allergique")))
C(Carte("sin-n2-rh1", "148-04", "maladies", "Rhinopharyngite aiguë", "unique", 1,
    "Rhinopharyngite aiguë de l’enfant : origine habituelle ?",
    ["Virale"],
    ["Nez", "Enfant"],
    "Étiologie",
    "La rhinopharyngite est une infection virale bénigne du jeune enfant : rhinorrhée, obstruction nasale, fièvre modérée. Traitement symptomatique (lavages de nez, antipyrétique si inconfort), pas d’antibiotique.",
    SPILF, saisie=unique("+Virale", "Pneumococcique", "Streptococcique A", "Fongique")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("sin-r2-eti1", "148-02", "germes", "Rhinosinusite aiguë : étiologies", "unique", 2,
    "Cause la plus fréquente des rhinosinusites aiguës de l’adulte ?",
    ["Virus"],
    ["Nez", "Saison"],
    "Agent causal",
    "Les rhinopharyngites et la plupart des sinusites aiguës sont virales (rhinovirus, coronavirus, adénovirus). Surinfection bactérienne : pneumocoque, Haemophilus influenzae, Moraxella ; une sinusite maxillaire d’origine dentaire implique des anaérobies, justifiant un antibiotique couvrant les anaérobies.",
    SPILF, saisie=unique("+Virus", "Pneumocoque", "Staphylocoque doré", "Aspergillus fumigatus")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("sin-s2-eth1", "148-12", "signes", "Ethmoïdite aiguë de l’enfant", "truefalse", 3,
    "Ethmoïdite : siège de l’œdème et gravité, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Orbite", "Enfant"],
    "Aspect typique",
    "Aspect typique : œdème palpébral inflammatoire avec tuméfaction sous le canthus interne, chez un enfant fébrile. Signes de gravité : exophtalmie, ophtalmoplégie, baisse d’acuité visuelle, mydriase (abcès sous-périosté, cellulite orbitaire). Diagnostics différentiels : conjonctivite, piqûre d’insecte, dacryocystite.",
    CFORL, saisie=vrai_faux("V Tuméfaction au canthus interne | Tuméfaction au canthus externe", "V Baisse d’acuité : gravité | Baisse d’acuité : banale", "V Enfant fébrile | Apyrexie de règle")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("sin-u2-pre1", "148-11", "prises-en-charge", "Prélèvement des sinusites", "truefalse", 3,
    "Prélèvements dans les infections naso-sinusiennes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sinus", "Bactériologie"],
    "Indications",
    "Infections naso-sinusiennes : le prélèvement n’est pas utile dans la forme simple. Il est réservé aux échecs, aux formes compliquées, nosocomiales ou de l’immunodéprimé, par ponction du sinus ou prélèvement endoscopique au méat moyen. L’écouvillon narinaire, contaminé par la flore, est inutile.",
    SPILF, saisie=vrai_faux("V Réservé aux échecs et complications | Réalisé dès la première sinusite", "V Prélèvement endoscopique au méat moyen | Écouvillon narinaire", "V Forme simple : pas de prélèvement | Forme simple : prélèvement avant antibiotique")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("sin-w2-chr1", "148-14", "etiologies", "Sinusites chroniques", "match", 3,
    "Associer chaque sinusite chronique à sa cause évoquée.",
    ["Appariement"],
    ["Sinus", "Chronique"],
    "Étiologies",
    "Rhinosinusite chronique : bilatérale (polypose nasosinusienne, anosmie fréquente, traitement par corticoïdes nasaux ; mucoviscidose, déficit immunitaire, dyskinésie ciliaire) ou unilatérale (cause dentaire : dépassement de pâte d’obturation avec aspergillome du sinus maxillaire ; tumeur à éliminer).",
    CFORL, saisie=appariement(("Polypose nasosinusienne", "Anosmie bilatérale"), ("Aspergillome maxillaire", "Pâte d’obturation dentaire"), ("Unilatérale qui saigne", "Tumeur à éliminer"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("sin-a3-abc1", "148-09", "complications", "Ethmoïdite : abcès sous-périosté", "unique", 2,
    "Ethmoïdite compliquée : collection à rechercher au scanner ?",
    ["Abcès sous-périosté"],
    ["Orbite", "Enfant"],
    "Collection",
    "Ethmoïdite aiguë du nourrisson et de l’enfant : hospitalisation si forme sévère, antibiothérapie IV (C3G + métronidazole) ; exophtalmie, ophtalmoplégie, baisse d’acuité, anesthésie cornéenne ou mydriase aréflexique : scanner injecté en urgence pour rechercher un abcès sous-périosté, dont le drainage est chirurgical.",
    CFORL, saisie=unique("+Abcès sous-périosté", "Mucocèle frontale", "Kyste dermoïde orbitaire", "Polype antrochoanal")))
C(Carte("sin-a3-diag1", "148-06", "signes", "Ethmoïdite : signes de gravité orbitaire", "multiple", 2,
    "Ethmoïdite : signes orbitaires imposant un scanner urgent ?",
    ["Mydriase aréflexique", "Anesthésie cornéenne", "Ophtalmoplégie"],
    ["Paupière", "Fièvre"],
    "Gravité",
    "Ethmoïdite aiguë (sinus ethmoïdal présent dès la naissance) : fièvre, œdème palpébral supérieur unilatéral inflammatoire de l’angle interne, rhinorrhée purulente homolatérale, sans conjonctivite purulente ; exophtalmie, ophtalmoplégie, baisse d’acuité, mydriase aréflexique, anesthésie cornéenne imposent un scanner en urgence.",
    CFORL, saisie=multiple("+Mydriase aréflexique", "+Anesthésie cornéenne", "+Ophtalmoplégie", "Larmoiement clair", "Rhinorrhée homolatérale")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("sin-b3-rhino1", "148-04", "prises-en-charge", "Rhinopharyngite : traitement", "unique", 1,
    "Rhinopharyngite de l’enfant : traitement ?",
    ["Lavages de nez et antipyrétique"],
    ["Rhume", "Enfant"],
    "Traitement",
    "Rhinopharyngite : virale, la plus fréquente des infections de l’enfant ; obstruction nasale, rhinorrhée, fièvre modérée, toux ; guérison en 7 à 10 jours ; examen des tympans ; traitement symptomatique (lavages de nez, antipyrétique si inconfort), pas d’antibiotique ; complications : otite moyenne aiguë, ethmoïdite chez le petit, gêne respiratoire.",
    SPILF, saisie=unique("+Lavages de nez et antipyrétique", "Amoxicilline pendant 6 jours d’emblée", "Corticoïde oral court", "Vasoconstricteur nasal")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("sin-c3-img1", "148-01", "imagerie", "Sinusites : imagerie", "multiple", 2,
    "Sinusites imposant une imagerie (scanner) ?",
    ["Sphénoïdale", "Frontale", "Ethmoïdale"],
    ["Sinus", "Scanner"],
    "Imagerie",
    "Rhinosinusite : la sinusite maxillaire est la plus fréquente ; sinusites frontale, ethmoïdale et sphénoïdale (céphalée rétro-orbitaire, insomniante : risque orbitaire, risque de thrombophlébite) : ces trois dernières imposent une imagerie et un traitement rapide.",
    CFORL, saisie=multiple("+Sphénoïdale", "+Frontale", "+Ethmoïdale", "Maxillaire aiguë simple", "Rhinite allergique")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("sin-f3-eth1", "148-09", "complications", "Ethmoïdite : complications", "match", 3,
    "Stade de complication orbitaire et signe : appariez.",
    ["Appariement"],
    ["Orbite", "Enfant"],
    "Complications",
    "Ethmoïdite aiguë de l’enfant : œdème palpébral inflammatoire de l’angle interne ; complications orbitaires (classification de Chandler) : cellulite préseptale, cellulite orbitaire (exophtalmie), abcès sous-périosté, abcès orbitaire, thrombophlébite du sinus caverneux ; signes de gravité : exophtalmie, ophtalmoplégie, baisse d’acuité, mydriase aréflexique : scanner injecté urgent, antibiothérapie IV ± drainage.",
    CFORL, saisie=appariement(("Œdème palpébral sans exophtalmie", "Cellulite préseptale"), ("Exophtalmie douloureuse", "Cellulite orbitaire"), ("Atteinte bilatérale et paralysies oculomotrices", "Thrombophlébite caverneuse"))))
C(Carte("sin-f3-def1", "148-01", "maladies", "Sinusite maxillaire : critères", "multiple", 2,
    "Sinusite maxillaire aiguë bactérienne : arguments ?",
    ["Douleur unilatérale", "Augmentation en tête penchée", "Rhinorrhée purulente unilatérale"],
    ["Sinus", "Infection"],
    "Arguments",
    "Infections nasosinusiennes : rhinopharyngite (virale, enfant), rhinosinusite aiguë (inflammation des fosses nasales et des sinus, virale le plus souvent) ; sinusite maxillaire bactérienne : au moins 2 critères parmi : douleur sous-orbitaire unilatérale ou majorée en tête penchée, pulsatile, maximale en fin d’après-midi et la nuit, persistance ou augmentation des douleurs malgré un traitement symptomatique > 48 h, rhinorrhée purulente unilatérale.",
    SPILF, saisie=multiple("+Douleur unilatérale", "+Augmentation en tête penchée", "+Rhinorrhée purulente unilatérale", "Fièvre isolée de 24 heures", "Rhinorrhée claire bilatérale")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("sin-g3-eth1", "148-13", "prises-en-charge", "Ethmoïdite de l’enfant : conduite", "unique", 3,
    "Ethmoïdite aiguë de l’enfant avec exophtalmie : conduite ?",
    ["Hospitalisation, scanner et antibiotique IV"],
    ["Enfant", "Orbite"],
    "Conduite",
    "Ethmoïdite aiguë de l’enfant : œdème palpébral supérieur et inférieur, fièvre ; signes de gravité : exophtalmie, ophtalmoplégie, baisse d’acuité, mydriase (abcès sous-périosté) ; hospitalisation, scanner injecté, antibiothérapie IV (céfotaxime + métronidazole ou amoxicilline-clavulanate), drainage chirurgical si abcès.",
    CFORL, saisie=unique("+Hospitalisation, scanner et antibiotique IV", "Amoxicilline orale et contrôle à 48 h", "Corticoïdes locaux et lavages nasaux", "Simple surveillance à domicile avec antipyrétique")))
C(Carte("sin-g3-rp1", "148-04", "prises-en-charge", "Rhinopharyngite : antibiotique", "truefalse", 1,
    "Rhinopharyngite aiguë de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Rhume"],
    "Traitement",
    "Rhinopharyngite aiguë : virale, guérison spontanée en 7 à 10 jours ; lavages de nez au sérum physiologique, antipyrétique si inconfort ; antibiotique non indiqué même si rhinorrhée purulente ; vasoconstricteurs contre-indiqués chez l’enfant ; surveiller l’apparition d’une otite.",
    SPILF, saisie=vrai_faux("V Évolution spontanément favorable | Évolution habituellement compliquée", "V Lavages de nez recommandés | Lavages de nez déconseillés", "F Antibiotique si rhinorrhée purulente | Pas d’antibiotique si rhinorrhée purulente")))
C(Carte("sin-g3-dent1", "148-02", "prises-en-charge", "Sinusite maxillaire d’origine dentaire", "unique", 3,
    "Sinusite maxillaire d’origine dentaire : antibiotique de référence ?",
    ["Amoxicilline-acide clavulanique"],
    ["Sinus", "Dent"],
    "Traitement",
    "Sinusite maxillaire d’origine dentaire (unilatérale, rhinorrhée fétide, cacosmie) : flore polymicrobienne avec anaérobies ; antibiothérapie par amoxicilline-acide clavulanique, traitement de la dent causale ; sinusite aiguë purulente classique : amoxicilline 7 jours.",
    SPILF, saisie=unique("+Amoxicilline-acide clavulanique", "Amoxicilline 5 jours", "Azithromycine 3 jours", "Pristinamycine en première intention")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("sin-h3-eth2", "148-06", "maladies", "Ethmoïdite : particularités", "truefalse", 2,
    "Ethmoïdite aiguë du nourrisson : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Orbite"],
    "Ethmoïdite",
    "Ethmoïdite aiguë : sinus ethmoïdal présent dès la naissance (atteinte possible chez le nourrisson) ; œdème palpébral fébrile sans conjonctivite purulente, rhinorrhée purulente homolatérale ; rechercher une complication orbitaire (cellulite orbitaire, abcès sous-périosté) ou de thrombophlébite ; mydriase aréflexique et anesthésie cornéenne imposent un scanner en urgence.",
    CFORL, saisie=vrai_faux("V Sinus ethmoïdal présent dès la naissance | Sinus ethmoïdal absent avant 6 ans", "V Rhinorrhée purulente homolatérale possible | Rhinorrhée bilatérale de règle", "F Conjonctivite purulente au premier plan | Pas de conjonctivite purulente")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("sin-l3-def1", "148-01", "maladies", "Sinusite : définition", "truefalse", 2,
    "Sinusite aiguë de l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sinus", "Douleur"],
    "Sinusite",
    "La sinusite maxillaire est la plus fréquente de l’adulte ; arguments de sinusite bactérienne (au moins 2 critères parmi) : augmentation des douleurs malgré un traitement symptomatique > 48 h, douleur unilatérale pulsatile maximale en fin d’après-midi, rhinorrhée purulente unilatérale ; sinusites frontales, ethmoïdales et sphénoïdales (céphalée rétro-orbitaire) exposent à des complications graves et imposent souvent une imagerie ; ethmoïdite du jeune enfant.",
    SPILF, saisie=vrai_faux("V Maxillaire la plus fréquente | Sphénoïdale la plus fréquente", "V Douleur maximale en fin d’après-midi | Douleur maximale au réveil", "F Sphénoïdite sans risque de complication | Sphénoïdite à risque de complications graves")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("sin-n3-eti1", "148-02", "etiologies", "Infections nasosinusiennes : germes", "truefalse", 2,
    "Infections nasosinusiennes aiguës : étiologies, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sinus", "Germes"],
    "Étiologies",
    "Les rhinopharyngites et la plupart des sinusites aiguës sont virales ; la surinfection bactérienne implique surtout pneumocoque et Haemophilus influenzae, plus rarement Moraxella et streptocoque ; la sinusite maxillaire d’origine dentaire est due à une flore polymicrobienne avec anaérobies, justifiant un antibiotique couvrant les anaérobies et le traitement de la dent causale.",
    SPILF, saisie=vrai_faux("V Sinusite dentaire : anaérobies | Sinusite dentaire : virus", "V Pneumocoque en tête des bactéries | Staphylocoque en tête des bactéries", "F Sinusites aiguës surtout bactériennes | Sinusites aiguës surtout virales")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("sin-r3-loc1", "148-13", "complications", "Sinusites à risque", "multiple", 2,
    "Sinusites aiguës à risque de complication : localisations ?",
    ["Frontale", "Ethmoïdale", "Sphénoïdale"],
    ["Sinus", "Complication"],
    "Localisation",
    "Sinusites à risque de complication : frontale, ethmoïdale (enfant : œdème palpébral, exophtalmie), sphénoïdale (céphalées rétro-orbitaires, troubles visuels) ; elles imposent une prise en charge urgente ; signes d’alerte imposant un avis spécialisé : syndrome méningé, exophtalmie, œdème palpébral, troubles visuels, douleurs insomniantes non calmées ; drainage chirurgical si abcès.",
    SPILF, saisie=multiple("+Frontale", "+Ethmoïdale", "+Sphénoïdale", "Maxillaire non compliquée", "Rhinopharyngite")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("sin-s3-muc1", "148-07", "medicaments", "Rhinopharyngite du nourrisson : contre-indication", "unique", 2,
    "Rhinopharyngite du nourrisson : médicament contre-indiqué ?",
    ["Mucolytiques"],
    ["Nourrisson", "Nez"],
    "Contre-indication",
    "Rhinopharyngite : traitement symptomatique (lavage nasal au sérum physiologique, paracétamol), pas d’antibiotique ; contre-indication des mucolytiques chez le petit (avant 2 ans) et des vasoconstricteurs ; les vasoconstricteurs oraux exposent à des effets graves (AVC, infarctus) disproportionnés pour une maladie bénigne.",
    SPILF, saisie=unique("+Mucolytiques", "Paracétamol", "Sérum physiologique", "Aucun")))
C(Carte("sin-s3-cef1", "148-08", "medicaments", "Sinusite et allergie à la pénicilline", "unique", 2,
    "Sinusite maxillaire aiguë, allergie à la pénicilline sans CI aux céphalosporines : antibiotique ?",
    ["Céfuroxime-axétil"],
    ["Sinus", "Allergie"],
    "Alternative",
    "Sinusite maxillaire aiguë de l’adulte : antibiotique si au moins 2 critères (douleur unilatérale, persistance au-delà de 3 jours, augmentation la nuit, rhinorrhée purulente unilatérale) ; une rhinorrhée purulente au cours d’une rhinopharyngite ne suffit pas ; amoxicilline 7 jours ; céfuroxime-axétil si allergie sans contre-indication aux céphalosporines ; fluoroquinolones réservées.",
    SPILF, saisie=unique("+Céfuroxime-axétil", "Amoxicilline", "Lévofloxacine d’emblée", "Doxycycline")))
C(Carte("sin-s3-eth1", "148-09", "signes", "Ethmoïdite : œdème palpébral", "unique", 2,
    "Ethmoïdite aiguë de l’enfant : localisation de l’œdème palpébral ?",
    ["Angle interne de l’œil"],
    ["Enfant", "Orbite"],
    "Signe",
    "Ethmoïdite aiguë du nourrisson et de l’enfant : fièvre, œdème palpébral inflammatoire de l’angle interne de l’œil (paupière supérieure) ; urgence ; signes de gravité (exophtalmie, ophtalmoplégie, baisse d’acuité, mydriase) : scanner et antibiothérapie IV, drainage si abcès.",
    CFORL, saisie=unique("+Angle interne de l’œil", "Paupière inférieure seule exclusivement", "Angle externe", "Sourcil")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("sin-t3-asp1", "148-12", "imagerie", "Ethmoïdite : collection", "unique", 2,
    "Ethmoïdite compliquée de l’enfant : collection à rechercher au scanner ?",
    ["Abcès sous-périosté"],
    ["Orbite", "Enfant"],
    "Collection",
    "Ethmoïdite aiguë de l’enfant : aspect typique, œdème inflammatoire de la paupière supérieure et de l’angle interne de l’œil, fièvre ; diagnostics différentiels : piqûre d’insecte, conjonctivite, orgelet ; signes de gravité (ophtalmoplégie, mydriase, baisse d’acuité) : scanner à la recherche d’un abcès sous-périosté.",
    CFORL, saisie=unique("+Abcès sous-périosté", "Mucocèle frontale", "Kyste dermoïde", "Hématome sous-dural")))

# --- questions nouvelles v69 ---
C(Carte("v69-148-01", "148-03", "signes", "Pus en rhinoscopie", "unique", 6,
    "Sinusite maxillaire : dans quel méat voit-on le pus ?",
    ["Méat moyen"],
    ["Rhinoscopie antérieure", "Drainage du sinus"],
    "Sous le cornet du même nom",
    "Les sinus maxillaire, frontal et ethmoïdal antérieur se drainent sous le cornet moyen : le pus y est très évocateur de sinusite.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Méat moyen", "Méat inférieur", "Méat supérieur", "Méat acoustique")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-148-01", "148-03", "etiologies", "Sinusites", "unique", 5,
    "Sinusite de l’adulte : bactérie la plus fréquente avec Haemophilus ?",
    ["Pneumocoque"],
    ["Diplocoque Gram positif", "Amoxicilline"],
    "Microbiologie",
    "S. pneumoniae et H. influenzae dominent ; anaérobies si origine dentaire.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Pneumocoque", "Klebsielle", "Colibacille", "Staphylocoque blanc")))
C(Carte("v70-148-02", "148-03", "signes", "Sinusites", "unique", 5,
    "Rhinopharyngite ou sinusite : durée des symptômes qui oriente vers la seconde ?",
    ["Plus de 10 jours"],
    ["Ou réaggravation", "Purulence"],
    "Repère",
    "Persistance > 10 jours ou aggravation après amélioration évoquent une surinfection bactérienne.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Plus de 10 jours", "2 jours", "4 jours", "24 heures")))
C(Carte("v70-148-03", "148-03", "signes", "Sinusites", "unique", 5,
    "Douleur au-dessus de l’œil, pulsatile, matinale : quelle sinusite ?",
    ["Frontale"],
    ["Risque méningé", "Traiter d’emblée"],
    "Sémiologie",
    "La sinusite frontale expose aux complications intracrâniennes : antibiotique systématique.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Frontale", "Maxillaire", "Sphénoïdale", "Dentaire")))
C(Carte("v70-148-04", "148-05", "signes", "Rhinites", "unique", 5,
    "Rhinite allergique : quels mots résument les symptômes ?",
    ["PAREO"],
    ["Interrogatoire", "Cinq lettres"],
    "Sémiologie",
    "PAREO : Prurit, Anosmie, Rhinorrhée, Éternuements, Obstruction.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+PAREO", "CENTOR", "RICE", "ABCDE")))
C(Carte("v70-148-05", "148-06", "etiologies", "Ethmoïdite", "unique", 5,
    "Ethmoïdite aiguë de l’enfant : bactérie redoutée en premier ?",
    ["Staphylocoque doré"],
    ["Pneumocoque et streptocoque A aussi", "Suppuration"],
    "Microbiologie",
    "S. aureus, pneumocoque, Haemophilus, streptocoque A : couverture large IV.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Staphylocoque doré", "Coqueluche", "Gonocoque", "Mycoplasme")))
C(Carte("v70-148-06", "148-06", "mecanismes", "Ethmoïdite", "unique", 4,
    "Pourquoi l’ethmoïdite est-elle la sinusite du jeune enfant ?",
    ["Sinus présent à la naissance"],
    ["Maxillaire vers 6 ans", "Frontal vers 10 ans"],
    "Mécanisme",
    "L’ethmoïde est pneumatisé dès la naissance, le maxillaire vers 5-6 ans, le frontal après 10 ans.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Sinus présent à la naissance", "Sinus plus grand", "Os plus dur", "Immunité absente")))
C(Carte("v70-148-07", "148-07", "sante-publique", "Rhinites", "unique", 4,
    "Rhinopharyngite de l’enfant : durée normale ?",
    ["7 à 10 jours"],
    ["Fièvre 3 à 4 jours", "Virale"],
    "Repère",
    "Évolution spontanée en 7-10 jours ; fièvre au-delà de 3-4 jours : chercher une complication.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+7 à 10 jours", "24 heures", "3 semaines", "2 mois")))
C(Carte("v70-148-08", "148-07", "medicaments", "Rhinites", "unique", 5,
    "Vasoconstricteur nasal : à partir de quel âge ?",
    ["15 ans"],
    ["Moins de 5 jours", "Convulsions, AVC"],
    "Repère",
    "Contre-indiqué avant 15 ans ; au-delà, cure très courte ou s’abstenir.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+15 ans", "3 ans", "6 ans", "10 ans")))
C(Carte("v70-148-09", "148-07", "prises-en-charge", "Rhinites", "unique", 5,
    "Rhinite perannuelle allergique : quelle mesure pour le lit ?",
    ["Housse anti-acariens"],
    ["Lavage à 60 °C", "Aérer"],
    "Prise en charge",
    "Housse intégrale, lavage à 60 °C, température < 19 °C, humidité basse.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Housse anti-acariens", "Couette en plumes", "Humidifier la chambre", "Moquette neuve")))
C(Carte("v70-148-10", "148-08", "prises-en-charge", "Sinusites", "unique", 5,
    "Sinusite maxillaire de l’adulte : quand réévaluer sous simple traitement symptomatique ?",
    ["2 à 3 jours"],
    ["Antibiotique différé", "Pas de facteur de risque"],
    "Délai",
    "Diagnostic incertain : traitement symptomatique et réévaluation à 48-72 h.",
    ("HAS · Choix et durées d’antibiothérapie : sinusite", "https://www.has-sante.fr"), saisie=unique("+2 à 3 jours", "12 heures", "15 jours", "1 mois")))
C(Carte("v70-148-11", "148-08", "medicaments", "Sinusites", "unique", 5,
    "Sinusite aiguë : place d’un AINS ?",
    ["Déconseillé"],
    ["Diffusion de l’infection", "Paracétamol préféré"],
    "Traitement",
    "Les AINS peuvent favoriser les complications suppuratives ; préférer le paracétamol.",
    ("HAS · Choix et durées d’antibiothérapie : sinusite", "https://www.has-sante.fr"), saisie=unique("+Déconseillé", "En cure de 10 jours", "Obligatoire", "En aérosol")))
C(Carte("v70-148-12", "148-09", "prises-en-charge", "Ethmoïdite", "unique", 5,
    "Ethmoïdite sans signe orbitaire : quel spécialiste avec le pédiatre ?",
    ["ORL et ophtalmologiste"],
    ["Surveillance de la vision", "Hospitalisation"],
    "Acteur",
    "La vision et la motilité sont surveillées plusieurs fois par jour.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+ORL et ophtalmologiste", "Dentiste", "Neurologue seul", "Dermatologue")))
C(Carte("v70-148-13", "148-12", "signes", "Ethmoïdite", "unique", 5,
    "Conjonctivite ou ethmoïdite : que montre la conjonctive dans la seconde ?",
    ["Pas de sécrétion"],
    ["Fièvre", "Œdème de l’angle interne"],
    "Sémiologie",
    "L’absence de sécrétion purulente distingue l’ethmoïdite de la conjonctivite.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Pas de sécrétion", "Pus abondant", "Chémosis purulent", "Hémorragie")))
C(Carte("v70-148-14", "148-13", "signes", "Sinusites", "unique", 5,
    "Sinusite et paralysies du III, IV et VI avec chémosis : complication ?",
    ["Thrombose du sinus caverneux"],
    ["Bilatéralisation", "Anticoagulant discuté"],
    "Sémiologie",
    "Ophtalmoplégie fébrile, chémosis, exophtalmie : IRM/angioscanner en urgence.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Thrombose du sinus caverneux", "Méningite", "Abcès frontal", "Labyrinthite")))
C(Carte("v70-148-15", "148-13", "prises-en-charge", "Sinusites", "unique", 5,
    "Sinusite avec signe neurologique : quelle imagerie d’abord ?",
    ["Scanner cérébral et sinus injecté"],
    ["Empyème", "Avant toute PL"],
    "Prise en charge",
    "Un signe focal ou un syndrome méningé impose un scanner injecté en urgence.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Scanner cérébral et sinus injecté", "Doppler", "Échographie", "Panoramique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-148-16", "148-08", "medicaments", "Sinusite", "unique", 4,
    "Sinusite maxillaire virale : quel traitement ?",
    ["Lavage nasal et antalgiques"],
    ["Guérison en 7 à 10 jours", "Bilatérale"],
    "Repère",
    "Symptomatique ; antibiotique si unilatérale, pulsatile ou persistante.",
    ("HAS · Choix et durées d’antibiothérapie : sinusite", "https://www.has-sante.fr"), saisie=unique("+Lavage nasal et antalgiques", "Amoxicilline d’emblée", "Corticoïde injectable retard", "Aérosol d’antibiotique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-148-17", "148-03", "maladies", "Sinusites", "unique", 5,
    "Céphalée du sommet du crâne, permanente, qui empêche de dormir : quelle sinusite ?",
    ["Sphénoïdale"],
    ["Scanner", "Voisinage du sinus caverneux"],
    "Diagnostic",
    "Atypique, elle expose à des complications graves : scanner et avis ORL.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Sphénoïdale", "Maxillaire", "Mastoïdienne", "Ethmoïdale")))
C(Carte("v70-148-18", "148-04", "sante-publique", "Rhinopharyngite", "unique", 3,
    "Jeune enfant en crèche : combien de rhinopharyngites par an est banal ?",
    ["6 à 8"],
    ["Collectivité", "Maturation immunitaire"],
    "Nombre",
    "C’est la « maladie d’adaptation » : aucun bilan si les épisodes sont simples.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+6 à 8", "1", "20 à 25", "Plus de 40")))
C(Carte("v70-148-19", "148-05", "maladies", "Rhinite", "unique", 7,
    "Rhinite perannuelle, tests cutanés négatifs, éosinophiles nasaux élevés : quel nom ?",
    ["NARES"],
    ["Anosmie", "Risque de polypose"],
    "Diagnostic",
    "Rhinite non allergique à éosinophiles : corticoïde nasal.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+NARES", "Rhinite virale", "Rhinite atrophique", "Ozène")))
C(Carte("v70-148-20", "148-07", "medicaments", "Rhinite allergique", "unique", 4,
    "Antihistaminique récent dans la rhinite allergique : quel avantage ?",
    ["Peu de somnolence"],
    ["Cétirizine et desloratadine", "Rhinite allergique"],
    "Traitement",
    "Il passe peu dans le cerveau et n’a pas d’effet anticholinergique.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Peu de somnolence", "Effet corticoïde", "Une seule prise à vie", "Action antibiotique")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-148-21", "148-02", "germes", "Infection nasosinusienne", "unique", 7,
    "Diabétique en acidocétose, nécrose noire du nez : quel agent ?",
    ["Mucorale"],
    ["Champignon filamenteux", "Amphotéricine B"],
    "Microbiologie",
    "Débridement chirurgical urgent.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Mucorale", "Rhinovirus", "Pneumocoque", "Moraxella")))
C(Carte("v70-148-22", "148-03", "imagerie", "Sinusite aiguë", "unique", 6,
    "Sinusite maxillaire typique : quel examen d’imagerie ?",
    ["Aucun"],
    ["Diagnostic clinique", "Forme non compliquée"],
    "Exploration",
    "Le scanner est réservé aux doutes et aux complications.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Aucun", "Radiographie standard", "IRM", "Scanner injecté")))
C(Carte("v70-148-23", "148-04", "sante-publique", "Rhinopharyngite", "unique", 5,
    "Rhinopharyngite : après quel âge devient-elle moins fréquente ?",
    ["7 ans"],
    ["Maladie d’adaptation", "Immunité acquise"],
    "Repère",
    "Pic entre 6 mois et 7 ans.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+7 ans", "1 an", "12 ans", "16 ans")))
C(Carte("v70-148-24", "148-06", "mecanismes", "Ethmoïdite aiguë", "unique", 7,
    "Ethmoïdite : quelle fine paroi laisse passer l’infection vers l’œil ?",
    ["Lame papyracée"],
    ["Os très mince", "Paroi interne de l’orbite"],
    "Mécanisme",
    "La lame criblée conduit, elle, vers les méninges.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Lame papyracée", "Lame criblée", "Vomer", "Plancher orbitaire")))
C(Carte("v70-148-25", "148-06", "biologie", "Ethmoïdite aiguë", "unique", 6,
    "Ethmoïdite aiguë : quel prélèvement avant l’antibiotique IV ?",
    ["Hémocultures"],
    ["Fièvre élevée", "Hospitalisation"],
    "Microbiologie",
    "Un prélèvement au méat moyen peut aussi être fait.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Hémocultures", "ECBU", "Coproculture", "Myélogramme")))
C(Carte("v70-148-26", "148-08", "seuils", "Sinusite de l’adulte", "unique", 7,
    "Sinusite maxillaire : quelle dose d’amoxicilline chez l’adulte ?",
    ["1 g x 3/j"],
    ["Sept jours", "Pneumocoque visé"],
    "Quantité",
    "HAS 2021 : 3 g par jour en 3 prises, pendant 7 jours.",
    ("HAS · Choix et durées d’antibiothérapie : sinusite", "https://www.has-sante.fr"), saisie=unique("+1 g x 3/j", "250 mg x 2/j", "500 mg/j", "4 g x 3/j")))
C(Carte("v70-148-27", "148-08", "prises-en-charge", "Sinusite de l’adulte", "unique", 7,
    "Sinusite aiguë récidivante du même côté : quel spécialiste ajouter ?",
    ["Dentiste"],
    ["Dent 14 à 18 ou 24 à 28", "Panoramique"],
    "Acteur",
    "Sans traitement de la dent, elle récidive.",
    ("HAS · Choix et durées d’antibiothérapie : sinusite", "https://www.has-sante.fr"), saisie=unique("+Dentiste", "Cardiologue", "Dermatologue", "Rhumatologue")))
C(Carte("v70-148-28", "148-09", "complications", "Ethmoïdite", "unique", 7,
    "Ethmoïdite compliquée : quelle perte définitive craint-on ?",
    ["Vision"],
    ["Névrite optique", "Hyperpression orbitaire"],
    "Complication",
    "Mydriase aréflexique et immobilité du globe sont des signes de gravité.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Vision", "Audition", "Odorat", "Goût")))
C(Carte("v70-148-29", "148-09", "seuils", "Ethmoïdite", "unique", 6,
    "Ethmoïdite aiguë : quel âge est le plus touché ?",
    ["2 à 3 ans"],
    ["Ethmoïde seul développé", "Dès 6 mois"],
    "Repère",
    "Le sinus frontal n’apparaît que vers 7 à 10 ans.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+2 à 3 ans", "12 à 15 ans", "20 à 30 ans", "Plus de 60 ans")))
C(Carte("v70-148-30", "148-12", "signes", "Ethmoïdite aiguë", "unique", 6,
    "Yeux rouges et collés au réveil, enfant sans fièvre : quel diagnostic ?",
    ["Conjonctivite"],
    ["Sécrétions au réveil", "Pas de fièvre élevée"],
    "Sémiologie",
    "Dans l’ethmoïdite, la conjonctive reste claire.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Conjonctivite", "Ethmoïdite", "Uvéite", "Kératite")))
C(Carte("v70-148-31", "148-13", "complications", "Sinusite compliquée", "unique", 7,
    "Sinusite, puis tuméfaction molle au-dessus des sourcils : quelle complication ?",
    ["Ostéite du frontal"],
    ["Pott’s puffy tumor", "Abcès sous-périosté"],
    "Repère",
    "Elle impose un scanner et un geste chirurgical.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Ostéite du frontal", "Kyste sébacé", "Érysipèle simple", "Hématome")))
C(Carte("v70-148-32", "148-13", "seuils", "Sinusite compliquée", "unique", 7,
    "Quelle sinusite de l’adulte est traitée d’emblée, même sans certitude ?",
    ["Sphénoïdale"],
    ["Nerfs crâniens voisins", "Céphalée rétro-orbitaire"],
    "Repère",
    "Frontale et ethmoïdale sont aussi traitées d’emblée.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Sphénoïdale", "Maxillaire légère", "Rhinite allergique", "Dentaire guérie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-148-33", "148-05", "biologie", "Rhinite", "unique", 8,
    "Nez qui coule comme de l’eau après un choc frontal : quelle protéine doser ?",
    ["Bêta-2-transferrine"],
    ["Brèche de la lame criblée", "Risque de méningite"],
    "Biologie",
    "Rhinorrhée unilatérale, augmentée tête en avant.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Bêta-2-transferrine", "Albumine", "Ferritine", "CRP")))
C(Carte("v70-148-34", "148-07", "prises-en-charge", "Rhinite", "unique", 6,
    "Désensibilisation aux pollens : quelle durée minimale ?",
    ["3 ans"],
    ["Sublinguale ou injectable", "Bénéfice après l’arrêt"],
    "Repère",
    "Première prise surveillée 30 minutes.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+3 ans", "3 semaines", "6 mois", "20 ans")))
C(Carte("v70-148-35", "148-07", "prises-en-charge", "Rhinite", "unique", 6,
    "Spray nasal de corticoïde : vers où diriger l’embout ?",
    ["Vers la paroi externe"],
    ["Main opposée à la narine", "Moins de saignements"],
    "Prise en charge",
    "Moucher ou laver le nez avant.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Vers la paroi externe", "Vers la cloison", "Vers le front", "Vers la langue")))
C(Carte("v70-148-36", "148-13", "prises-en-charge", "Sinusite", "unique", 7,
    "Sinusite compliquée d’un empyème sous-dural : quelle prise en charge ?",
    ["Neurochirurgie en urgence"],
    ["Convulsions", "Antibiothérapie IV à forte dose"],
    "Repère",
    "Drainage du sinus dans le même temps.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Neurochirurgie en urgence", "Extraction dentaire", "Aérosols", "Immunothérapie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-148-37", "148-01", "maladies", "Rhinosinusite", "unique", 7,
    "Sinusite chronique : à partir de combien de temps ?",
    ["12 semaines"],
    ["Sans résolution complète", "Polypes à chercher"],
    "Durée",
    "Aiguë : moins de 4 semaines.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+12 semaines", "2 semaines", "4 jours", "12 mois")))
C(Carte("v70-148-38", "148-02", "etiologies", "Sinusites", "unique", 7,
    "Sinus maxillaire opaque d’un seul côté avec calcification centrale : quelle cause ?",
    ["Balle fongique"],
    ["Pâte dentaire ancienne", "Aspergillus"],
    "Étiologie",
    "Méatotomie, sans antifongique.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Balle fongique", "Mucoviscidose", "Kyste banal", "Virus")))
C(Carte("v70-148-39", "148-03", "signes", "Sinusite", "unique", 7,
    "Sinusite maxillaire : quelle position augmente la douleur ?",
    ["Tête penchée en avant"],
    ["Douleur infra-orbitaire", "Pulsatile, vespérale"],
    "Geste",
    "Unilatérale, irradiant aux dents.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Tête penchée en avant", "Allongé sur le dos", "Tête tournée à droite", "Tête en arrière")))
C(Carte("v70-148-40", "148-04", "signes", "Rhinopharyngite", "unique", 7,
    "Écoulement nasal devenu purulent chez l’enfant : que signifie-t-il ?",
    ["Évolution banale du rhume"],
    ["Nez clair puis épais", "Aucun antibiotique"],
    "Principe",
    "La couleur ne change pas le traitement.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Évolution banale du rhume", "Surinfection bactérienne", "Sinusite aiguë", "Allergie débutante")))
C(Carte("v70-148-41", "148-04", "sante-publique", "Rhinopharyngite", "unique", 7,
    "Rhinopharyngite du nourrisson : quel médicament nasal est interdit ?",
    ["Vasoconstricteur"],
    ["Contre-indiqué avant 15 ans", "Risque neurologique et cardiaque"],
    "Santé publique",
    "Lavages de nez à la place.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Vasoconstricteur", "Sérum physiologique", "Eau de mer", "Solution saline tiède")))
C(Carte("v70-148-42", "148-05", "signes", "Rhinite", "unique", 7,
    "Rhinite chronique : quelle maladie bronchique rechercher ?",
    ["Asthme"],
    ["Terrain atopique", "Spirométrie si doute"],
    "Sémiologie",
    "Une muqueuse, une maladie.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Asthme", "Mucoviscidose tardive", "Emphysème", "Cancer bronchique")))
C(Carte("v70-148-43", "148-06", "signes", "Ethmoïdite", "unique", 7,
    "Ethmoïdite : comment est la conjonctive ?",
    ["Sans pus"],
    ["Œdème palpébral", "Se distingue d’une conjonctivite"],
    "Sémiologie",
    "Pus conjonctival : autre diagnostic.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Sans pus", "Toujours purulente", "Ulcérée", "Membraneuse")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-148-44", "148-10", "signes", "Sinusite", "unique", 7,
    "Sinusite sphénoïdale : où siège la douleur ?",
    ["Vertex ou rétro-orbitaire"],
    ["Permanente, insomniante", "Voisinage des nerfs optiques"],
    "Anatomie",
    "Scanner et avis en urgence.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Vertex ou rétro-orbitaire", "Joue", "Dent supérieure", "Mandibule")))
C(Carte("v70-148-45", "148-14", "etiologies", "Sinusite", "unique", 7,
    "Polypes nasaux chez un enfant : quelle maladie rechercher ?",
    ["Mucoviscidose"],
    ["Test de la sueur", "Rares avant 10 ans"],
    "Étiologie",
    "Dyskinésie ciliaire aussi.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Mucoviscidose", "Asthme simple", "Rougeole", "Amygdalite")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-148-46", "148-08", "complications", "Sinusite", "unique", 6,
    "Sinusite sphénoïdale : où siège la douleur ?",
    ["Vertex"],
    ["Derrière les yeux aussi", "Antibiotique systématique"],
    "Anatomie",
    "Risque de thrombose du sinus caverneux.",
    ("HAS · Choix et durées d’antibiothérapie : sinusite", "https://www.has-sante.fr"), saisie=unique("+Vertex", "Joue", "Dent", "Menton")))
C(Carte("v70-148-47", "148-09", "prises-en-charge", "Ethmoïdite", "unique", 7,
    "Ethmoïdite : quel geste si l’abcès orbitaire comprime l’œil ?",
    ["Drainage chirurgical"],
    ["Mydriase", "Vision menacée"],
    "Prise en charge",
    "Voie endonasale ou externe.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Drainage chirurgical", "Ponction lombaire", "Lavage d’oreille", "Énucléation")))
C(Carte("v70-148-48", "148-12", "signes", "Ethmoïdite", "unique", 7,
    "Photo d’ethmoïdite : œil dévié en bas et en dehors. Où est la collection ?",
    ["Sous le périoste interne"],
    ["Lame papyracée", "Proptose non axile"],
    "Sémiologie",
    "Le scanner la mesure.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Sous le périoste interne", "Dans la cornée", "Dans la joue", "Dans le sac lacrymal")))
C(Carte("v71-148-01", "148-12", "complications", "Ethmoïdite compliquée", "unique", 6,
    "Ethmoïdite, œil saillant et immobile : quel type de complication ?",
    ["Complication orbitaire"],
    ["Mydriase, baisse d’acuité", "Chirurgie urgente"],
    "Type",
    "Abcès sous-périosté ou intra-orbitaire : la vision est menacée en quelques heures.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Complication orbitaire", "Complication auditive", "Complication dentaire", "Complication laryngée")))
C(Carte("v71-148-02", "148-12", "maladies", "Paupière inflammatoire", "unique", 5,
    "Rhinite, 39,5 °C, angle interne de l’œil gonflé à 3 ans : quelle infection ?",
    ["Ethmoïdite aiguë"],
    ["Hospitalisation", "Scanner"],
    "Infection",
    "Le sinus ethmoïdal est déjà développé à la naissance. La cellulite de l’orbite et la cécité menacent.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Ethmoïdite aiguë", "Conjonctivite virale", "Orgelet", "Chalazion")))
C(Carte("v71-148-03", "148-12", "signes", "Conjonctive propre", "unique", 6,
    "Paupière fébrile et gonflée, conjonctive blanche : quel signe négatif fait craindre l’ethmoïdite ?",
    ["Pas de sécrétion"],
    ["Conjonctivite écartée", "Unilatéral"],
    "Signe",
    "Une conjonctivite colle les cils et rougit l’œil lui-même.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Pas de sécrétion", "Pas de fièvre", "Pas de douleur", "Pas de rougeur")))
C(Carte("v71-148-04", "148-12", "maladies", "Œil collé", "unique", 2,
    "Sécrétions purulentes des deux yeux, vision normale, enfant gai : diagnostic ?",
    ["Conjonctivite"],
    ["Lavage au sérum physiologique", "Contagieuse"],
    "Diagnostic",
    "Lavages et hygiène des mains suffisent souvent. Pas d’éviction obligatoire en crèche.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Conjonctivite", "Glaucome congénital", "Ethmoïdite", "Uvéite")))
C(Carte("v71-148-05", "148-01", "maladies", "Durée de la sinusite", "unique", 3,
    "Comment appelle-t-on une rhinosinusite de plus de 12 semaines ?",
    ["Rhinosinusite chronique"],
    ["Polypes, dents", "Endoscopie"],
    "Nom",
    "Une cause dentaire se cherche si un seul côté est pris.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Rhinosinusite chronique", "Rhinosinusite aiguë", "Rhinosinusite récidivante", "Rhinite saisonnière")))
C(Carte("v71-148-06", "148-01", "etiologies", "Dent et sinus", "unique", 5,
    "Quelle cause évoque une sinusite maxillaire d’un seul côté ?",
    ["Dentaire"],
    ["Odeur fétide", "Prémolaires, molaires"],
    "Cause",
    "Après 50 ans, un cancer du sinus se cherche aussi.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Dentaire", "Allergique", "Virale", "Climatique")))
C(Carte("v71-148-07", "148-09", "signes", "Angle de l’œil", "unique", 4,
    "Où débute le gonflement dans l’ethmoïdite aiguë ?",
    ["Angle interne de l’œil"],
    ["Paupière supérieure", "Pas de conjonctivite"],
    "Localisation",
    "Une dacryocystite gonfle au contraire sous le canthus interne.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Angle interne de l’œil", "Angle externe", "Joue", "Tempe")))
C(Carte("v71-148-08", "148-09", "complications", "Perdre un œil", "unique", 5,
    "Quelle fonction peut disparaître dans une ethmoïdite compliquée ?",
    ["Vision"],
    ["Compression du nerf optique", "Pupille à surveiller"],
    "Fonction",
    "Baisse d’acuité ou pupille paresseuse : bloc en urgence.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Vision", "Odorat", "Audition", "Goût")))
C(Carte("v71-148-09", "148-09", "prises-en-charge", "Pus à évacuer", "unique", 5,
    "Que fait-on quand l’abcès de l’orbite fait baisser la vue ?",
    ["Drainage chirurgical"],
    ["Bloc en urgence", "Antibiotiques maintenus"],
    "Geste",
    "La voie endonasale est souvent possible.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+Drainage chirurgical", "Corticoïde oral", "Collyre", "Surveillance simple")))
C(Carte("v71-148-10", "148-09", "medicaments", "Antibiotique dans la veine", "unique", 5,
    "Quelle association IV traite une ethmoïdite sévère de l’enfant ?",
    ["C3G et métronidazole"],
    ["Anaérobies, pneumocoque", "Hospitalisation"],
    "Association",
    "Un relais oral suit après amélioration nette.",
    ("SPILF-SFP-GPIP · Infections respiratoires hautes (2021)", "https://www.infectiologie.com"), saisie=unique("+C3G et métronidazole", "Gentamicine et rifampicine", "Amoxicilline et colistine", "Macrolide et cycline")))
C(Carte("v71-148-11", "148-13", "complications", "Cerveau et sinus", "unique", 4,
    "Quelle famille de complications guette une sinusite frontale non traitée ?",
    ["Complications intracrâniennes"],
    ["Abcès, empyème, thrombophlébite", "Céphalée intense"],
    "Famille",
    "Raideur de nuque, convulsion ou somnolence : scanner injecté.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Complications intracrâniennes", "Complications pulmonaires", "Complications articulaires", "Complications rénales")))
C(Carte("v71-148-12", "148-13", "prises-en-charge", "Pus sous la dure-mère", "unique", 6,
    "Quel spécialiste opère un empyème sous-dural d’origine sinusienne ?",
    ["Neurochirurgien"],
    ["Urgence", "ORL le même jour"],
    "Spécialiste",
    "L’état peut se dégrader en quelques heures.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Neurochirurgien", "Dentiste", "Cardiologue", "Pneumologue")))
C(Carte("v71-148-13", "148-13", "complications", "Bosse molle", "unique", 7,
    "Pott’s puffy tumor : quelle infection se cache dessous ?",
    ["Ostéite du frontal"],
    ["Sinusite négligée", "Adolescent"],
    "Infection",
    "Un scanner injecté cherche un empyème associé.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Ostéite du frontal", "Mastoïdite", "Dacryocystite", "Folliculite")))
C(Carte("v71-148-14", "148-05", "maladies", "Allergique sans allergie", "unique", 5,
    "Éosinophiles dans le mucus et prick-tests négatifs : quelle rhinite ?",
    ["NARES"],
    ["Sensible aux corticoïdes locaux", "Risque de polypose"],
    "Nom",
    "Elle peut évoluer vers une polypose nasale.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+NARES", "Rhinite atrophique", "Rhinite vasomotrice", "Rhinite médicamenteuse")))
C(Carte("v71-148-15", "148-05", "biologie", "Ce n’est pas un rhume", "unique", 4,
    "Quel marqueur prouve que l’écoulement nasal est du LCR ?",
    ["Bêta-2-transferrine"],
    ["Fracture de l’étage antérieur", "Unilatéral"],
    "Marqueur",
    "La bandelette au glucose n’est plus recommandée.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Bêta-2-transferrine", "Glucose à la bandelette", "Lysozyme", "Albumine salivaire")))
C(Carte("v71-148-16", "148-05", "complications", "Du nez aux bronches", "unique", 2,
    "Rhinite allergique : quelle maladie touche jusqu’à un tiers des patients ?",
    ["Asthme"],
    ["Sifflements", "EFR"],
    "Maladie",
    "Traiter le nez améliore aussi les bronches.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Asthme", "Bronchiolite oblitérante", "Tuberculose", "Sarcoïdose")))
C(Carte("v71-148-17", "148-05", "imagerie", "Des gouttes sur l’avant-bras", "unique", 2,
    "Rhume des foins : quel examen lit-on au bout de quinze minutes ?",
    ["Prick-tests cutanés"],
    ["Papule > 3 mm", "Antihistaminique arrêté"],
    "Test",
    "On arrête les antihistaminiques quelques jours avant.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+Prick-tests cutanés", "Patch-tests", "Intradermoréaction à 72 heures", "Test de provocation nasale")))
C(Carte("v71-148-18", "148-05", "signes", "Cinq lettres pour un nez", "unique", 3,
    "Acronyme français des signes de la rhinite allergique : lequel ?",
    ["PAREO"],
    ["Prurit, éternuements", "Nez bouché ou qui coule"],
    "Acronyme",
    "Le P désigne le prurit nasal.",
    ("Collège français d’ORL · Rhinosinusites", "https://www.orlfrance.org"), saisie=unique("+PAREO", "ABCDE", "BATHE", "CRASH")))
