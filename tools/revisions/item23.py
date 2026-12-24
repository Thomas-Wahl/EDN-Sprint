"""Item 23 · Grossesse normale."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr")
HAS = ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr")
HAS_T21 = ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr")
AMELI = ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr")
CSP = ("Code de la santé publique · Légifrance", "https://www.legifrance.gouv.fr")
HCE = ("Haut Conseil à l’égalité 2018 · Actes sexistes durant le suivi gynécologique et obstétrical", "https://www.haut-conseil-egalite.gouv.fr")
CRAT = ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr")

LOT = Lot(items=[23], theme={23: "gyn"}, icone={23: "child"}, etiquette={23: "Grossesse normale"})
C = LOT.cartes.append

C(Carte("gn-physio", "23-01", "mecanismes", "Modifications physiologiques", "truefalse", 2,
    "Modifications physiologiques de la grossesse : vrai ou faux ?",
    ["Débit cardiaque et DFG augmentés, anémie de dilution"],
    ["Hypercoagulabilité", "Créatinine basse"],
    "Hypervolémie",
    "Grossesse : augmentation du volume plasmatique (anémie de dilution), du débit cardiaque (30 à 50 %) et de la fréquence cardiaque, baisse de la PA au 2e trimestre, compression cave en décubitus dorsal ; DFG augmenté de 50 % (créatinine basse), dilatation des voies urinaires ; hyperventilation (alcalose respiratoire compensée) ; hypercoagulabilité (fibrinogène élevé) ; hyperleucocytose et VS élevée ; insulinorésistance au 2e et 3e trimestres ; RGO, constipation.",
    CNGOF, saisie=vrai_faux("V Le DFG augmente | Le DFG diminue", "V Le fibrinogène augmente | Le fibrinogène diminue", "F La créatinine augmente normalement | La créatinine baisse normalement", "V Le débit cardiaque augmente | Le débit cardiaque diminue",
                            "F La VS est un bon marqueur d’inflammation | La VS augmente physiologiquement")))
C(Carte("gn-hb", "23-01", "seuils", "Anémie de la grossesse", "range", 2,
    "Seuil d’hémoglobine définissant l’anémie au 1er trimestre ?",
    ["11 g/dL"],
    ["10,5 g/dL au 2e trimestre", "Hémodilution"],
    "Seuil OMS",
    "Anémie pendant la grossesse : hémoglobine < 11 g/dL au 1er et au 3e trimestre, < 10,5 g/dL au 2e trimestre (hémodilution maximale). Une NFS est faite au 6e mois.",
    CNGOF, saisie=curseur("Hémoglobine", 11, 8, 14, 0.5, "g/dL"),
    precisions=[P("Seuil au 2e trimestre ?", ["10,5 g/dL", "10,5", "10.5"])]))
C(Carte("gn-diag", "23-02", "biologie", "Diagnostic de grossesse", "multi", 1,
    "Éléments du diagnostic de grossesse ?",
    ["β-hCG plasmatique, échographie endovaginale"],
    ["Sac visible vers 5 SA", "Localisation intra-utérine"],
    "β-hCG",
    "Le diagnostic repose sur le dosage plasmatique de l’hCG (positif environ 10 jours après la fécondation) ; les tests urinaires sont qualitatifs. L’échographie endovaginale confirme la localisation intra-utérine (sac visible vers 5 SA), l’évolutivité (activité cardiaque vers 6 SA) et le nombre d’embryons. Clinique : aménorrhée, signes sympathiques (nausées, tension mammaire), utérus augmenté et ramolli.",
    CNGOF, saisie=multiple("+Dosage plasmatique de l’hCG", "+Échographie endovaginale", "Dosage de la progestérone", "Hystéroscopie", "Courbe de température")))
C(Carte("gn-terme", "23-03", "prises-en-charge", "Datation de la grossesse", "single", 1,
    "Méthode de référence pour dater la grossesse ?",
    ["Longueur cranio-caudale à l’échographie du 1er trimestre"],
    ["Entre 11 et 13 SA + 6 jours", "Précision de 5 jours"],
    "Échographie précoce",
    "La datation repose sur la longueur cranio-caudale mesurée à l’échographie du 1er trimestre (11 à 13 SA + 6 jours), précise à environ 5 jours ; elle fixe la date de début de grossesse, même si elle diffère de la date des dernières règles. Le terme théorique est à 41 SA en France. SA = semaines d’aménorrhée comptées depuis le 1er jour des dernières règles.",
    CNGOF, saisie=unique("+Longueur cranio-caudale au T1", "Date des dernières règles", "Biométrie du 3e trimestre", "Hauteur utérine"),
    precisions=[P("Terme théorique de la grossesse en France ?", ["41 SA", "41 semaines d’aménorrhée", "41"])]))
C(Carte("gn-fdr", "23-04", "etiologies", "Facteurs de risque à repérer", "sort", 2,
    "Range chaque facteur de risque : médical ou psychosocial et professionnel ?",
    ["Médicaux : HTA, diabète ; psychosociaux : précarité, port de charges"],
    ["Entretien prénatal précoce", "Orientation selon le risque"],
    "Nature",
    "Facteurs médicaux : âge, antécédents obstétricaux (prématurité, prééclampsie, césarienne), maladies chroniques (HTA, diabète, épilepsie, thrombose), grossesse multiple. Psychosociaux : précarité, isolement, violences, addictions, troubles psychiatriques. Professionnels : station debout prolongée, port de charges, travail de nuit, exposition aux toxiques ou aux radiations, contact avec de jeunes enfants (CMV).",
    HAS, saisie=tri("Médical", "Psychosocial ou professionnel", a=["HTA chronique", "Antécédent de prééclampsie", "Diabète de type 1"],
                    b=["Précarité", "Port de charges lourdes", "Violences conjugales"])))
C(Carte("gn-maternite", "23-05", "prises-en-charge", "Niveaux de maternité", "match", 2,
    "Associe chaque situation au niveau de maternité adapté.",
    ["Niveau 1 : normal ; 2 : néonatologie ; 3 : réanimation néonatale"],
    ["Transfert in utero", "Selon le risque néonatal"],
    "Risque néonatal",
    "Niveau 1 : grossesse normale, nouveau-né à terme. Niveau 2 : unité de néonatologie (2B avec soins intensifs), prématurité modérée à partir de 32-33 SA. Niveau 3 : réanimation néonatale, grande prématurité (avant 32 SA), poids estimé < 1 500 g, malformation nécessitant une prise en charge immédiate. Le choix se fait selon le risque et se réévalue tout au long de la grossesse.",
    HAS, saisie=appariement(("Grossesse simple sans facteur de risque", "Niveau 1"), ("Menace d’accouchement à 34 SA", "Niveau 2"),
                            ("Menace d’accouchement à 28 SA", "Niveau 3"))))
C(Carte("gn-declaration", "23-06", "prises-en-charge", "Déclaration de grossesse", "truefalse", 1,
    "Déclaration de grossesse : vrai ou faux ?",
    ["Avant 14 SA, par médecin ou sage-femme, ouvre les droits"],
    ["En ligne", "Assurance maternité"],
    "Avant la fin du 3e mois",
    "La déclaration de grossesse est faite par un médecin ou une sage-femme, en ligne, avant la fin du 3e mois (14 SA). Elle ouvre les droits à l’assurance maternité et aux prestations familiales. La 1re consultation prénatale a lieu avant cette date.",
    AMELI, saisie=vrai_faux("V Elle est faite avant 14 SA | Elle est faite avant 24 SA", "V Une sage-femme peut la faire | Elle est réservée au médecin", "F Elle est faite par la patiente au 6e mois | Elle est faite par le professionnel avant la fin du 3e mois", "V Elle ouvre les droits de l’assurance maternité | Elle n’ouvre pas de droits"),
    precisions=[P("Terme limite de la déclaration de grossesse ?", ["14 SA", "fin du 3e mois", "3 mois"])]))
C(Carte("gn-bio", "23-07", "biologie", "Examens biologiques du 1er trimestre", "multi", 1,
    "Examens obligatoires de la 1re consultation prénatale ?",
    ["Groupe-Rhésus, RAI, toxoplasmose, rubéole, syphilis, glycosurie, protéinurie"],
    ["VIH proposé", "Hépatite B"],
    "Immunité",
    "1re consultation : groupe sanguin ABO et Rhésus (2 déterminations), RAI, sérologies de la toxoplasmose et de la rubéole (sauf immunité documentée), syphilis, Ag HBs (désormais au 1er trimestre, autrefois au 6e mois), glycosurie et protéinurie ; VIH et hépatite C proposés systématiquement ; glycémie à jeun si facteur de risque de diabète. Le dépistage systématique du CMV au 1er trimestre est recommandé par la HAS depuis juin 2025 chez les femmes non immunisées, sans être un examen obligatoire.",
    HAS, saisie=multiple("+Groupe et Rhésus", "+Sérologie de la toxoplasmose", "+Sérologie de la syphilis", "Dosage de la TSH", "Ionogramme sanguin")))
C(Carte("gn-bio-suivi", "23-07", "biologie", "Examens selon le terme", "match", 2,
    "Associe chaque examen à son terme de réalisation.",
    ["NFS 6e mois, HGPO 24-28 SA, streptocoque B en fin de grossesse"],
    ["Toxoplasmose mensuelle si non immune", "RAI si Rhésus négatif"],
    "Calendrier",
    "Toxoplasmose : mensuelle si non immune. NFS : 6e mois. RAI : 6e mois si Rhésus négatif ou antécédent de transfusion, puis 8e-9e mois. HGPO 75 g : 24 à 28 SA si facteur de risque de diabète gestationnel. Prélèvement vaginal pour streptocoque B : en fin de grossesse (34 à 38 SA). Glycosurie et protéinurie : à chaque consultation.",
    HAS, saisie=appariement(("NFS", "6e mois"), ("HGPO 75 g", "24 à 28 SA"), ("Streptocoque B", "34 à 38 SA"), ("Sérologie de toxoplasmose si non immune", "Chaque mois"))))
C(Carte("gn-dg", "23-07", "etiologies", "Dépistage du diabète gestationnel", "multi", 2,
    "Début de grossesse : qui dépister pour une hyperglycémie gestationnelle ?",
    ["Âge ≥ 35 ans, IMC ≥ 25, antécédents de diabète gestationnel ou macrosomie"],
    ["Facteurs de risque", "Hérédité"],
    "Dépistage ciblé",
    "Dépistage ciblé du diabète gestationnel si : âge ≥ 35 ans, IMC ≥ 25 kg/m², antécédent de diabète gestationnel ou d’enfant macrosome, diabète chez un apparenté du 1er degré. Glycémie à jeun au 1er trimestre puis HGPO 75 g entre 24 et 28 SA.",
    HAS, saisie=multiple("Âge de 25 ans", "+IMC à 29", "+Antécédent de macrosomie", "+Mère diabétique de type 2", "Primiparité à 25 ans", "Tabagisme")))
C(Carte("gn-t21", "23-08", "prises-en-charge", "Dépistage de la trisomie 21", "order", 1,
    "Ordonne la démarche de dépistage de la trisomie 21.",
    ["Information, dépistage combiné, ADN libre si risque, caryotype"],
    ["Proposé, non obligatoire", "Consentement écrit"],
    "Dépistage combiné",
    "Le dépistage est proposé à toutes les femmes, après information, avec consentement écrit. Dépistage combiné du 1er trimestre (clarté nucale et longueur cranio-caudale entre 11 et 13 SA + 6 jours, marqueurs sériques PAPP-A et β-hCG libre, âge maternel). Si risque ≥ 1/1 000 : ADN libre circulant (DPNI) proposé ; si ≥ 1/50 : caryotype fœtal d’emblée possible. Un DPNI positif doit être confirmé par caryotype.",
    HAS_T21, saisie=ordre("Information et consentement", "Dépistage combiné du 1er trimestre", "ADN libre circulant si risque intermédiaire", "Caryotype fœtal si test positif")))
C(Carte("gn-t21-seuils", "23-08", "seuils", "Seuils de risque", "match", 2,
    "Associe chaque risque combiné à la conduite proposée.",
    ["< 1/1 000 : rien ; 1/1 000-1/51 : ADN libre ; ≥ 1/50 : caryotype"],
    ["Risque calculé", "Le choix reste à la patiente"],
    "Seuil",
    "Risque combiné < 1/1 000 : pas d’examen supplémentaire. Entre 1/1 000 et 1/51 : ADN libre circulant dans le sang maternel. ≥ 1/50 (ou clarté nucale ≥ 3,5 mm) : caryotype fœtal proposé d’emblée (ADN libre possible). La patiente peut refuser chaque étape.",
    HAS_T21, saisie=appariement(("Risque à 1/5 000", "Aucun examen supplémentaire"), ("Risque à 1/300", "ADN libre circulant"), ("Risque à 1/20", "Caryotype fœtal proposé"))))
C(Carte("gn-t21-pos", "23-09", "prises-en-charge", "Dépistage positif", "truefalse", 2,
    "ADN libre circulant positif pour la trisomie 21 : vrai ou faux ?",
    ["Confirmation par caryotype, CPDPN, choix éclairé"],
    ["Amniocentèse après 15 SA", "Risque de fausse couche"],
    "Confirmation",
    "Un DPNI positif n’est pas un diagnostic : il doit être confirmé par un caryotype fœtal (biopsie de trophoblaste de 11 à 14 SA ou amniocentèse à partir de 15 SA, risque de fausse couche d’environ 0,5 à 1 %). En cas de trisomie confirmée : information par le centre pluridisciplinaire de diagnostic prénatal ; la patiente peut poursuivre la grossesse ou demander une interruption médicale de grossesse, possible à tout terme.",
    HAS_T21, saisie=vrai_faux("V Il doit être confirmé par caryotype | Il suffit au diagnostic sans caryotype", "F Il permet seul une interruption médicale de grossesse | Il ne permet pas seul une interruption médicale de grossesse", "V L’amniocentèse se fait à partir de 15 SA | L’amniocentèse se fait dès 8 SA",
                              "V Le CPDPN accompagne la décision | Le CPDPN n’intervient pas")))
C(Carte("gn-consult", "23-10", "prises-en-charge", "Consultations prénatales", "multi", 1,
    "Éléments de chaque consultation prénatale mensuelle ?",
    ["PA, poids, hauteur utérine, bruits du cœur, bandelette urinaire"],
    ["7 consultations obligatoires", "Mouvements actifs fœtaux"],
    "Examen obstétrical",
    "7 consultations prénatales obligatoires, mensuelles à partir du 3e mois. À chaque fois : interrogatoire (contractions, métrorragies, MAF, signes fonctionnels), poids, PA, hauteur utérine (à partir du 4e mois), bruits du cœur fœtal, bandelette urinaire (glycosurie, protéinurie). Le toucher vaginal n’est pas systématique. S’y ajoutent l’entretien prénatal précoce, les séances de préparation à la naissance et la consultation d’anesthésie.",
    HAS, saisie=multiple("+Pression artérielle", "+Hauteur utérine", "+Bandelette urinaire", "Glycosurie", "Toucher vaginal", "Échographie mensuelle")))
C(Carte("gn-hu", "23-10", "seuils", "Hauteur utérine", "range", 2,
    "Hauteur utérine attendue à 32 SA ?",
    ["28 cm"],
    ["Environ 4 cm par mois", "32 cm à 8 mois et demi"],
    "Croissance utérine",
    "Repère : hauteur utérine d’environ 4 cm par mois de grossesse jusqu’au 7e mois (28 cm à 32 SA), puis 30 à 32 cm en fin de grossesse. Une hauteur insuffisante fait chercher un RCIU ou un oligoamnios ; une hauteur excessive une macrosomie, un hydramnios ou une grossesse multiple.",
    CNGOF, saisie=curseur("Hauteur utérine", 28, 16, 40, 1, "cm")))
C(Carte("gn-pros", "23-11", "sante-publique", "Professionnels du suivi", "match", 2,
    "Associe chaque professionnel à son rôle dans le suivi de grossesse.",
    ["Sage-femme, généraliste, obstétricien, PMI"],
    ["Grossesse physiologique", "Pathologie"],
    "Rôle",
    "Une grossesse physiologique peut être suivie par une sage-femme ou un médecin généraliste ; l’obstétricien prend en charge les grossesses à risque. L’anesthésiste voit la patiente au 3e trimestre. La PMI, l’assistante sociale, le psychologue et le tabacologue interviennent selon les besoins.",
    HAS, saisie=appariement(("Sage-femme", "Suivi complet d’une grossesse physiologique"), ("Gynécologue-obstétricien", "Grossesse à haut risque"),
                            ("Médecin anesthésiste", "Consultation du 3e trimestre"), ("PMI", "Suivi médico-social et visites à domicile"))))
C(Carte("gn-echo", "23-12", "imagerie", "Échographies obstétricales", "match", 1,
    "Associe chaque échographie à son objectif principal.",
    ["11-13 SA datation ; 22 SA morphologie ; 32 SA croissance"],
    ["Trois échographies", "Placenta et présentation"],
    "Terme",
    "Trois échographies recommandées : 1er trimestre (11 à 13 SA + 6 jours) : datation, vitalité, nombre de fœtus et chorionicité, clarté nucale. 2e trimestre (20 à 25 SA) : morphologie, croissance, placenta. 3e trimestre (30 à 35 SA) : croissance, présentation, localisation placentaire, liquide amniotique.",
    CNGOF, saisie=appariement(("Échographie de 12 SA", "Datation et clarté nucale"), ("Échographie de 22 SA", "Morphologie fœtale"),
                              ("Échographie de 32 SA", "Croissance et présentation"))))
C(Carte("gn-petits-maux", "23-13", "signes", "Petits maux de la grossesse", "match", 2,
    "Associe chaque petit mal à son moment typique.",
    ["Nausées : 1er trimestre ; pyrosis et crampes : fin de grossesse"],
    ["Bénins", "Signes d’alerte à éliminer"],
    "Terme",
    "Petits maux : nausées et vomissements (1er trimestre), hypersialorrhée, pyrosis (surtout 3e trimestre), constipation et hémorroïdes, crampes nocturnes, lombalgies et douleurs ligamentaires, jambes lourdes et varices, syndrome du canal carpien, pollakiurie, leucorrhées physiologiques, insomnie. Ils sont bénins mais imposent d’éliminer une complication.",
    CNGOF, saisie=appariement(("Nausées matinales", "1er trimestre"), ("Pyrosis", "3e trimestre"), ("Syndrome du canal carpien", "Fin de grossesse, œdèmes"))))
C(Carte("gn-maux-ttt", "23-14", "medicaments", "Traiter les petits maux", "match", 2,
    "Associe chaque petit mal au traitement de première intention.",
    ["Alginate, macrogol, doxylamine-pyridoxine, contention"],
    ["Mesures hygiéno-diététiques d’abord", "CRAT"],
    "Traitement",
    "Nausées : fractionner les repas, gingembre, doxylamine-pyridoxine ou métoclopramide. Pyrosis : surélever la tête du lit, éviter les repas tardifs, alginates ou antiacides, IPP possibles. Constipation : fibres, hydratation, activité, laxatifs osmotiques (macrogol). Jambes lourdes : contention veineuse, surélévation. Douleur : paracétamol ; AINS contre-indiqués à partir de 24 SA. Consulter le CRAT au moindre doute.",
    CRAT, saisie=appariement(("Pyrosis", "Alginate"), ("Constipation", "Macrogol"), ("Nausées", "Doxylamine-pyridoxine"), ("Jambes lourdes", "Bas de contention"))))
C(Carte("gn-maux-nonmed", "23-14", "prises-en-charge", "Conseils hygiéno-diététiques", "truefalse", 1,
    "Conseils pendant la grossesse : vrai ou faux ?",
    ["Activité physique, zéro alcool, prévention toxoplasmose et listériose"],
    ["Acide folique", "Arrêt du tabac"],
    "Zéro alcool",
    "Conseils : aucun alcool, arrêt du tabac et du cannabis, activité physique adaptée, alimentation équilibrée, supplémentation en acide folique (0,4 mg/j, dès le projet de grossesse jusqu’à 12 SA), prévention de la toxoplasmose (si non immune) et de la listériose (fromages au lait cru, charcuterie), pas d’automédication, vaccination antigrippale et contre la coqueluche.",
    CNGOF, saisie=vrai_faux("V Aucun alcool n’est recommandé | Une consommation modérée d’alcool est autorisée", "V L’activité physique est conseillée | L’activité physique est déconseillée", "F Un verre de vin par jour est sans risque | Un verre de vin par jour n’est pas sans risque",
                            "V Les fromages au lait cru sont évités | Les fromages au lait cru sont autorisés")))
C(Carte("gn-alerte", "23-15", "signes", "Signes devant faire consulter", "multi", 1,
    "Signes devant faire consulter en urgence à la maternité ?",
    ["Métrorragies, contractions, fièvre, perte de liquide, baisse des MAF, céphalées"],
    ["Expliquer à chaque consultation", "Cholestase gravidique"],
    "Signes d’alerte",
    "Consulter en urgence : saignements, contractions régulières ou douleurs abdominales, perte de liquide, fièvre, diminution des mouvements actifs fœtaux, céphalées, troubles visuels ou douleur épigastrique (prééclampsie), vomissements incoercibles, prurit palmo-plantaire nocturne (cholestase gravidique), traumatisme abdominal.",
    CNGOF, saisie=multiple("+Métrorragies", "+Diminution des mouvements fœtaux", "+Fièvre", "Leucorrhées blanches", "Nausées au 1er trimestre", "Crampes nocturnes")))
C(Carte("gn-cholestase", "23-15", "maladies", "Orienter selon le signe", "match", 2,
    "Associe chaque signe d’alerte à la complication évoquée.",
    ["Cholestase, prééclampsie, rupture des membranes, hyperémèse"],
    ["Recours adapté", "Urgences obstétricales"],
    "Complication",
    "Prurit palmo-plantaire nocturne au 3e trimestre : cholestase gravidique (acides biliaires). Céphalées et phosphènes : prééclampsie. Écoulement de liquide clair : rupture prématurée des membranes. Vomissements incoercibles avec perte de poids : hyperémèse gravidique. Toutes relèvent d’une évaluation à la maternité.",
    CNGOF, saisie=appariement(("Prurit palmo-plantaire nocturne", "Cholestase gravidique"), ("Céphalées et phosphènes", "Prééclampsie"),
                              ("Écoulement de liquide clair", "Rupture des membranes"), ("Vomissements avec perte de 5 % du poids", "Hyperémèse gravidique"))))
C(Carte("gn-projet", "23-16", "prises-en-charge", "Projet de naissance", "truefalse", 3,
    "Projet de naissance : vrai ou faux ?",
    ["Souhaits du couple, discutés avec l’équipe, adaptables"],
    ["Entretien prénatal précoce", "Préparation à la naissance"],
    "Souhaits",
    "Le projet de naissance formalise les souhaits du couple pour l’accouchement et l’accueil de l’enfant (analgésie, positions, accompagnant, peau à peau, allaitement). Il est élaboré avec la sage-femme lors de l’entretien prénatal précoce et des séances de préparation, discuté avec l’équipe, et adaptable si une complication survient.",
    HAS, saisie=vrai_faux("V Il exprime les souhaits du couple | Il est rédigé par l’équipe sans le couple", "V Il est discuté avec l’équipe | Il est imposé sans discussion", "F Il s’impose quelle que soit la situation médicale | Il s’adapte à la situation médicale",
                          "V Il peut aborder l’allaitement | Il ne peut pas aborder l’allaitement")))
C(Carte("gn-psy", "23-17", "sante-publique", "Dimension psychosociale", "multi", 2,
    "Outils de la dimension psychosociale du suivi de grossesse ?",
    ["Entretien prénatal précoce, entretien postnatal, PMI, repérage des violences"],
    ["Obligatoire", "Dépression du post-partum"],
    "Quatrième mois",
    "L’entretien prénatal précoce, obligatoire, est proposé dès le début de la grossesse par une sage-femme ou un médecin : attentes, vulnérabilités (précarité, isolement, violences, addictions, troubles psychiques), orientation (PMI, assistante sociale, psychologue, staff médico-psycho-social). Un entretien postnatal précoce est aussi obligatoire pour repérer une dépression du post-partum. Le co-parent est associé.",
    CSP, saisie=multiple("+Entretien prénatal précoce", "+Repérage des violences", "+Entretien postnatal précoce", "Orientation vers le centre de rééducation", "Hospitalisation au 8e mois", "Test psychométrique")))
C(Carte("gn-social", "23-18", "sante-publique", "Couverture sociale", "truefalse", 1,
    "Couverture sociale de la grossesse : vrai ou faux ?",
    ["100 % à partir du 6e mois, congé maternité de 16 semaines"],
    ["Examens obligatoires remboursés", "Congé paternité"],
    "6e mois",
    "Les examens obligatoires sont pris en charge à 100 %. À partir du 1er jour du 6e mois et jusqu’à 12 jours après l’accouchement, tous les soins sont pris en charge à 100 %, même non liés à la grossesse. Congé maternité : 16 semaines pour le 1er ou 2e enfant (6 avant, 10 après), 26 semaines à partir du 3e. Congé paternité et d’accueil : 25 jours plus 3 jours de naissance. Protection contre le licenciement, absences autorisées pour les examens.",
    AMELI, saisie=vrai_faux("V Tous les soins sont à 100 % dès le 6e mois | Tous les soins sont à 100 % dès le 1er mois", "V Le congé maternité est de 16 semaines pour un 1er enfant | Le congé maternité est de 26 semaines pour un 1er enfant", "F Les examens obligatoires restent à charge | Les examens obligatoires sont pris en charge",
                            "V Les absences pour examens sont autorisées | Les absences pour examens sont interdites")))
C(Carte("gn-conge", "23-18", "seuils", "Congé maternité", "range", 2,
    "Durée du congé maternité pour un premier enfant ?",
    ["16 semaines"],
    ["Prénatal et postnatal", "26 semaines dès le 3e enfant"],
    "Code du travail",
    "Congé maternité : 16 semaines pour un 1er ou 2e enfant (6 semaines prénatales et 10 postnatales, report partiel possible), 26 semaines à partir du 3e enfant, 34 semaines pour des jumeaux.",
    AMELI, saisie=curseur("Durée", 16, 6, 40, 1, "semaines"),
    precisions=[P("Durée à partir du 3e enfant ?", ["26 semaines", "26"])]))
C(Carte("gn-violences", "23-19", "sante-publique", "Violences obstétricales", "multi", 2,
    "Exemples de violences obstétricales et gynécologiques ?",
    ["Gestes sans consentement, propos humiliants, expression abdominale"],
    ["Information", "Recours possibles"],
    "Respect",
    "Les violences obstétricales et gynécologiques sont des actes ou propos irrespectueux, humiliants ou non consentis : toucher vaginal ou épisiotomie sans information ni consentement, expression abdominale, propos sexistes ou culpabilisants, refus d’analgésie sans motif. La loi impose information et consentement à chaque acte. Recours : commission des usagers, Ordre, plainte.",
    HCE, saisie=multiple("+Épisiotomie sans consentement", "+Propos humiliants", "+Expression abdominale", "Césarienne en urgence expliquée et consentie", "Péridurale demandée par la patiente")))

LOT.combos += [("Suivre une grossesse normale", ["gn-terme", "gn-declaration", "gn-bio", "gn-consult", "gn-echo"]),
               ("Grossesse : dépistages et droits", ["gn-t21", "gn-t21-seuils", "gn-dg", "gn-social", "gn-alerte"])]

# --- variantes 2026-12 ---
C(Carte("gn-v-terme", "023-03", "imagerie", "Détermination du terme", "single", 6,
    "Datation de la grossesse : examen de référence ?",
    ["Échographie à 11-13 SA"],
    ["Longueur", "Premier trimestre", "Mesure"],
    "Plus fiable que les règles",
    "Le terme se détermine par la mesure de la longueur cranio-caudale à l’échographie du premier trimestre (11-13 SA + 6 j), plus fiable que la date des dernières règles. Le début de grossesse est fixé et ne se corrige plus ensuite.",
    CNGOF, saisie=unique("+Échographie à 11-13 SA", "Date des dernières règles", "Échographie à 22 SA", "Dosage quantitatif de hCG")))
C(Carte("gn-v-decl", "023-06", "sante-publique", "Déclaration de grossesse", "single", 6,
    "Date limite de déclaration de la grossesse ?",
    ["14 SA"],
    ["Assurance maladie", "Droits", "Premier examen"],
    "Fin du 3e mois",
    "La déclaration de grossesse est faite par le médecin ou la sage-femme lors du premier examen prénatal, avant la fin du 3e mois (14 SA), auprès de l’Assurance maladie et de la CAF : elle ouvre les droits (prise en charge, congé maternité).",
    AMELI, saisie=unique("+14 SA", "8 SA", "22 SA", "28 SA")))
C(Carte("gn-v-echo", "023-12", "imagerie", "Échographies obstétricales", "truefalse", 6,
    "Échographies obstétricales : vrai ou faux ?",
    ["12, 22 et 32 SA"],
    ["Nuque", "Morphologie", "Croissance"],
    "Trois rendez-vous",
    "Trois échographies sont proposées : 11-13 SA (datation, clarté nucale, nombre de fœtus, morphologie précoce), 20-24 SA (morphologique), 30-34 SA (croissance, placenta, présentation).",
    HAS, saisie=vrai_faux("V L’échographie du 1er trimestre mesure la clarté nucale | L’échographie du 3e trimestre mesure la clarté nucale",
                          "V L’échographie de 22 SA est morphologique | L’échographie de 22 SA est de datation",
                          "F Les trois échographies sont imposées par la loi | Les trois échographies sont proposées")))
C(Carte("gn-v-pyrosis", "023-13", "prises-en-charge", "Petits maux de la grossesse", "single", 6,
    "Enceinte de 34 SA, brûlures rétrosternales après les repas. Traitement ?",
    ["Antiacides et fractionnement"],
    ["Progestérone", "Repas", "Position"],
    "Mesures simples",
    "Petits maux : nausées et vomissements (1er trimestre), pyrosis (fin de grossesse : fractionnement des repas, surélévation de la tête, antiacides, IPP si besoin), constipation, hémorroïdes, crampes, lombalgies, varices, syndrome du canal carpien. Éliminer une cause grave (prééclampsie devant une douleur épigastrique).",
    CNGOF, saisie=unique("+Antiacides et fractionnement", "Fibroscopie œso-gastrique en urgence", "Corticoïdes oraux", "Suppression du repas du soir")))
C(Carte("gn-v-diag", "023-02", "imagerie", "Diagnostic de grossesse", "single", 5,
    "Retard de règles, hCG positive : examen localisant la grossesse ?",
    ["Échographie endovaginale"],
    ["Sac", "Sonde", "Utérus"],
    "Où est l’œuf",
    "Diagnostic de grossesse : hCG plasmatique positive ; l’échographie endovaginale localise la grossesse (sac intra-utérin visible vers 5 SA, hCG ≈ 1 500 UI/L), précise la vitalité et le nombre d’embryons, et élimine une GEU.",
    CNGOF, saisie=unique("+Échographie endovaginale", "Dosage de la progestérone", "Hystéroscopie", "Toucher vaginal")))
C(Carte("gn-w-terme-lcc", "023-03", "methodologie", "Détermination du terme", "single", 6,
    "Datation de la grossesse : mesure échographique de référence ?",
    ["Longueur cranio-caudale"],
    ["Premier trimestre", "Embryon", "11-13 SA"],
    "Mesure précoce",
    "La datation repose sur la longueur cranio-caudale mesurée entre 11 et 13 SA + 6 j ; elle fixe le terme et n’est plus modifiée ensuite.",
    CNGOF, saisie=unique("+Longueur cranio-caudale", "Diamètre bipariétal à 32 SA", "Longueur fémorale", "Date des dernières règles déclarée par la patiente")))
C(Carte("gn-w-decl-droits", "023-06", "sante-publique", "Déclaration de grossesse", "single", 6,
    "Déclaration de grossesse avant 14 SA : intérêt principal ?",
    ["Ouverture des droits"],
    ["Assurance maladie", "CAF", "Prestations"],
    "Protection sociale",
    "La déclaration de grossesse, faite par le médecin ou la sage-femme avant 14 SA, ouvre les droits à l’assurance maternité et aux prestations familiales.",
    AMELI, saisie=unique("+Ouverture des droits", "Choix du prénom", "Inscription à la crèche", "Autorisation de travail de nuit pour la future mère")))
C(Carte("gn-w-echo-22", "023-12", "imagerie", "Échographies obstétricales", "single", 6,
    "Échographie de 22 SA : objectif principal ?",
    ["Morphologie fœtale"],
    ["Malformations", "Organes", "Deuxième trimestre"],
    "Anatomie",
    "Trois échographies recommandées : 11-13 SA (datation, clarté nucale, grossesse multiple), 22 SA (morphologie), 32 SA (croissance, présentation, placenta).",
    HAS, saisie=unique("+Morphologie fœtale", "Datation", "Présentation", "Mesure de la clarté nucale pour la trisomie 21")))
C(Carte("gn-w-maux-nausees", "023-13", "signes", "Petits maux de la grossesse", "single", 6,
    "Nausées de grossesse : période habituelle ?",
    ["Premier trimestre"],
    ["hCG", "Matin", "Début"],
    "Début de grossesse",
    "Nausées et vomissements surviennent surtout au 1er trimestre ; pyrosis, constipation, crampes, lombalgies et jambes lourdes plutôt en fin de grossesse.",
    CNGOF, saisie=unique("+Premier trimestre", "Troisième trimestre", "Post-partum", "Pendant les neuf mois sans amélioration")))
C(Carte("gn-w-diag-hcg", "023-02", "biologie", "Diagnostic de grossesse", "single", 6,
    "Diagnostic biologique de grossesse le plus fiable ?",
    ["hCG plasmatique"],
    ["Sang", "Quantitatif", "Sensibilité"],
    "Dosage sanguin",
    "Le diagnostic de grossesse repose sur le dosage plasmatique de l’hCG ; l’échographie endovaginale localise la grossesse et vérifie son évolutivité.",
    CNGOF, saisie=unique("+hCG plasmatique", "Progestérone", "Œstradiol", "Courbe de température sur un mois")))
C(Carte("gn-w-violences", "023-19", "sante-publique", "Violences obstétricales", "single", 6,
    "Épisiotomie réalisée sans information ni accord de la patiente : qualification ?",
    ["Violence obstétricale"],
    ["Consentement", "Information", "Accouchement"],
    "Acte non consenti",
    "Les violences obstétricales et gynécologiques comprennent les gestes sans information ni consentement, les propos humiliants, le non-respect de la pudeur, l’expression abdominale.",
    HCE, saisie=unique("+Violence obstétricale", "Geste habituel", "Faute de la patiente", "Pratique recommandée sans information préalable")))
C(Carte("gn-w-pros-sf", "023-11", "sante-publique", "Professionnels du suivi", "single", 6,
    "Grossesse à bas risque : professionnel pouvant assurer seul le suivi ?",
    ["Sage-femme"],
    ["Bas risque", "Compétence", "Premier recours"],
    "Physiologie",
    "Une grossesse à bas risque peut être suivie par une sage-femme, un médecin généraliste ou un gynécologue ; l’obstétricien intervient en cas de risque ; la PMI accompagne.",
    HAS, saisie=unique("+Sage-femme", "Pédiatre", "Anesthésiste", "Pharmacien d’officine")))
C(Carte("gn-w-t21-adn", "023-08", "biologie", "Dépistage de la trisomie 21", "single", 6,
    "Risque combiné de trisomie 21 à 1/300 : examen proposé ?",
    ["ADN fœtal libre circulant"],
    ["Sang maternel", "Non invasif", "Dépistage"],
    "Deuxième ligne",
    "Risque combiné entre 1/1 000 et 1/51 : dépistage par ADN fœtal libre circulant ; ≥ 1/50 : caryotype fœtal d’emblée possible ; < 1/1 000 : pas d’examen supplémentaire.",
    HAS, saisie=unique("+ADN fœtal libre circulant", "Amniocentèse d’emblée", "IRM fœtale", "Échographie de contrôle à 32 SA")))
C(Carte("gn-w-consult-bu", "023-10", "biologie", "Surveillance de la grossesse", "single", 6,
    "Consultation prénatale mensuelle : examen urinaire réalisé ?",
    ["Bandelette urinaire"],
    ["Protéines", "Glucose", "Prééclampsie"],
    "Dépistage",
    "Chaque consultation mensuelle : PA, poids, hauteur utérine, bruits du cœur fœtal, bandelette urinaire (protéinurie, glycosurie, nitrites), recherche de signes d’alerte.",
    HAS, saisie=unique("+Bandelette urinaire", "ECBU", "Protéinurie des 24 heures", "Cytologie urinaire et recherche d’hématies dysmorphes")))
C(Carte("gn-w-maux-crat", "023-14", "medicaments", "Médicaments pendant la grossesse", "single", 6,
    "Source de référence française pour vérifier un médicament pendant la grossesse ?",
    ["CRAT"],
    ["Tératogènes", "Centre", "Site"],
    "Centre spécialisé",
    "Le CRAT (Centre de référence sur les agents tératogènes) informe sur les risques des médicaments pendant la grossesse et l’allaitement.",
    CRAT, saisie=unique("+CRAT", "Vidal grand public", "Forum de parents", "Notice du laboratoire lue par la patiente")))
C(Carte("gn-w-social-100", "023-18", "sante-publique", "Couverture sociale", "single", 6,
    "Prise en charge à 100 % des soins de la femme enceinte : dès quand ?",
    ["Sixième mois"],
    ["Assurance maternité", "Remboursement", "Calendrier"],
    "Fin de grossesse",
    "Les examens obligatoires sont pris en charge à 100 % dès le début ; tous les soins le sont à partir du 1er jour du 6e mois jusqu’à 12 jours après l’accouchement.",
    AMELI, saisie=unique("+Sixième mois", "Premier mois", "Neuvième mois", "Jour de l’accouchement et suites de couches")))
C(Carte("gn-w-alerte-pa", "023-15", "complications", "Complications de la grossesse", "single", 6,
    "Enceinte de 33 SA, céphalées, PA 160/105, protéinurie : orientation ?",
    ["Maternité en urgence"],
    ["Prééclampsie", "Gravité", "Hospitalisation"],
    "Prise en charge spécialisée",
    "Une HTA sévère avec céphalées et protéinurie évoque une prééclampsie sévère : adresser en urgence à la maternité. Autres alertes : métrorragies, contractions, perte de liquide, baisse des mouvements, fièvre.",
    HAS, saisie=unique("+Maternité en urgence", "Contrôle dans un mois", "Antihypertenseur et retour", "Repos à domicile sans surveillance particulière")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("gn-s-terme1", "023-03", "prises-en-charge", "Terme théorique", "single", 5,
    "Terme théorique de la grossesse en France ?",
    ["41 SA"],
    ["Aménorrhée", "Date prévue", "Dépassement"],
    "Terme",
    "Les SA sont comptées depuis le 1er jour des dernières règles ; la datation échographique du 1er trimestre (longueur cranio-caudale) fixe la date de début de grossesse même si elle diffère de la date des règles ; le terme théorique est à 41 SA en France.",
    CNGOF, saisie=unique("+41 SA", "38 SA", "40 SA", "42 SA")))
C(Carte("gn-s-terme2", "023-03", "prises-en-charge", "Datation", "single", 5,
    "Date des règles et datation échographique au 1er trimestre discordantes : référence ?",
    ["Datation échographique"],
    ["Longueur cranio-caudale", "Correction", "Début de grossesse"],
    "Datation",
    "La datation échographique du 1er trimestre (longueur cranio-caudale entre 11 et 13 SA + 6 j) fixe la date de début de grossesse, même si elle diffère de la date des dernières règles.",
    CNGOF, saisie=unique("+Datation échographique", "Date des dernières règles", "Moyenne des deux dates", "Dosage de l’hCG")))
C(Carte("gn-s-maux1", "023-13", "signes", "Petits maux et alerte", "single", 5,
    "Enceinte de 33 SA, « brûlures d’estomac » épigastriques brutales : diagnostic à éliminer ?",
    ["Prééclampsie"],
    ["Barre", "Tension artérielle", "Protéinurie"],
    "Alerte",
    "Les petits maux de la grossesse (nausées, pyrosis, constipation, crampes, jambes lourdes, lombalgies) sont bénins mais imposent d’éliminer une complication : une douleur épigastrique en barre au 3e trimestre doit faire rechercher une prééclampsie ou un HELLP syndrome.",
    CNGOF, saisie=unique("+Prééclampsie", "Reflux gastro-œsophagien banal", "Gastrite à Helicobacter", "Ulcère gastrique")))
C(Carte("gn-s-maux2", "023-13", "signes", "Jambes lourdes", "single", 5,
    "Grossesse : période habituelle des jambes lourdes ?",
    ["Fin de grossesse"],
    ["Veines", "Compression", "Chaleur"],
    "Chronologie",
    "Nausées au 1er trimestre ; pyrosis, crampes, jambes lourdes et lombalgies plutôt en fin de grossesse ; tout signe atypique fait éliminer une cause grave (thrombose veineuse, prééclampsie).",
    CNGOF, saisie=unique("+Fin de grossesse", "Premier trimestre", "Post-partum immédiat", "Avant la conception")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("gn-q-maux1", "023-14", "medicaments", "AINS et grossesse", "single", 5,
    "AINS pendant la grossesse : terme à partir duquel ils sont contre-indiqués ?",
    ["24 SA"],
    ["Canal artériel", "Rein fœtal", "Toxicité"],
    "Terme",
    "Petits maux : reflux (alginate), constipation (macrogol, fibres), nausées (doxylamine-pyridoxine), jambes lourdes (contention) ; paracétamol en première intention contre la douleur ; AINS contre-indiqués à partir de 24 SA ; consulter le CRAT au moindre doute.",
    CRAT, saisie=unique("+24 SA", "8 SA", "36 SA", "41 SA")))
C(Carte("gn-q-maux2", "023-14", "medicaments", "Antalgique de grossesse", "single", 3,
    "Douleur pendant la grossesse : antalgique de première intention ?",
    ["Paracétamol"],
    ["Palier 1", "Sécurité", "Grossesse"],
    "Traitement",
    "Le paracétamol est l’antalgique de première intention pendant toute la grossesse, à la dose minimale efficace.",
    CRAT, saisie=unique("+Paracétamol", "Ibuprofène", "Aspirine à dose antalgique", "Tramadol")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("gn-j-sur1", "023-10", "seuils", "Hauteur utérine", "single", 5,
    "Grossesse normale : croissance de la hauteur utérine jusqu’au 7e mois ?",
    ["4 cm par mois"],
    ["Mètre ruban", "Fond utérin", "Mensuel"],
    "Repère",
    "Consultation prénatale mensuelle : PA, poids, hauteur utérine (≈ 4 cm par mois jusqu’au 7e mois ; 28 cm à 32 SA), bruits du cœur fœtal, bandelette urinaire, mouvements actifs ; 7 consultations prénatales obligatoires.",
    HAS, saisie=unique("+4 cm par mois", "1 cm par mois", "10 cm par mois", "1 cm par semaine")))
C(Carte("gn-j-sur2", "023-10", "methodologie", "Consultations obligatoires", "single", 4,
    "Grossesse : nombre de consultations prénatales obligatoires ?",
    ["7"],
    ["Mensuel", "Suivi", "Réglementaire"],
    "Suivi",
    "Le suivi prénatal comporte 7 consultations obligatoires (une par mois à partir du 4e mois, la première avant 15 SA) et 3 échographies recommandées.",
    AMELI, saisie=unique("+7", "3", "12", "20")))
C(Carte("gn-j-dg1", "023-02", "imagerie", "Sac intra-utérin", "single", 5,
    "Échographie endovaginale : terme d’apparition du sac gestationnel intra-utérin ?",
    ["5 SA"],
    ["Endovaginale", "Visibilité", "Précoce"],
    "Repère",
    "hCG plasmatique positive environ 10 jours après la fécondation ; sac intra-utérin visible vers 5 SA en échographie endovaginale, embryon avec activité cardiaque vers 6 SA.",
    CNGOF, saisie=unique("+5 SA", "2 SA", "10 SA", "14 SA")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("gn-h-bio1", "023-07", "biologie", "Grossesse : sérologies", "truefalse", 5,
    "Examens biologiques de la grossesse : vrai ou faux ?",
    ["VIH et hépatite C proposés"],
    ["Première consultation", "Immunité"],
    "Bilan",
    "Obligatoires : groupe ABO-Rh, RAI, toxoplasmose et rubéole sauf immunité documentée, syphilis ; glycosurie et protéinurie mensuelles. Proposés systématiquement : VIH, hépatite C ; AgHBs obligatoire au 6e mois. NFS au 6e mois, HGPO 24-28 SA si facteur de risque, streptocoque B en fin de grossesse.",
    CNGOF, saisie=vrai_faux("V La sérologie toxoplasmose est répétée chaque mois si négative | La sérologie toxoplasmose est faite une fois si négative",
                          "V L’AgHBs est recherché au 6e mois | L’AgHBs n’est recherché qu’à l’accouchement",
                          "F La rubéole est contrôlée malgré une immunité documentée | La rubéole n’est pas contrôlée si l’immunité est documentée")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("gn-e-decl1", "023-06", "sante-publique", "Déclaration : auprès de qui", "single", 3,
    "Déclaration de grossesse : adressée à quel organisme ?",
    ["Assurance maladie et CAF"],
    ["14 SA", "Droits", "Formulaire"],
    "Destinataire",
    "La déclaration de grossesse, faite par le médecin ou la sage-femme lors du 1er examen prénatal (avant 14 SA), est transmise à l’Assurance maladie et à la CAF ; elle ouvre les droits (prise en charge, prestations).",
    AMELI, saisie=unique("+Assurance maladie et CAF", "Mairie", "Agence régionale de santé", "Protection maternelle")))
C(Carte("gn-e-viol1", "023-19", "sante-publique", "Violences obstétricales : exemple", "single", 4,
    "Refus non motivé d’une analgésie demandée pendant le travail : qualification ?",
    ["Violence obstétricale"],
    ["Consentement", "Douleur", "Accouchement"],
    "Qualification",
    "Violences obstétricales et gynécologiques : gestes sans consentement (toucher vaginal, épisiotomie), propos humiliants, refus d’analgésie sans motif médical, expression abdominale.",
    HCE, saisie=unique("+Violence obstétricale", "Erreur médicale", "Aléa thérapeutique", "Choix d’équipe")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("gn-d-alert1", "023-15", "signes", "Prurit de grossesse", "single", 4,
    "Prurit palmoplantaire nocturne au 3e trimestre : dosage à demander ?",
    ["Acides biliaires"],
    ["Cholestase", "Paumes"],
    "Foie",
    "Cholestase gravidique : prurit palmoplantaire nocturne, acides biliaires élevés ; risque fœtal. Signes d’alerte imposant la maternité : saignements, contractions, perte de liquide, fièvre, baisse des mouvements, céphalées, troubles visuels, douleur épigastrique, traumatisme abdominal.",
    CNGOF, saisie=unique("+Acides biliaires", "Lipase", "Ferritine", "Glycémie")))
C(Carte("gn-d-alert2", "023-15", "signes", "Traumatisme et grossesse", "single", 5,
    "Enceinte, chute sur le ventre sans symptôme : conduite ?",
    ["Évaluation à la maternité"],
    ["Hématome", "Monitoring"],
    "Ne pas banaliser",
    "Tout traumatisme abdominal pendant la grossesse relève d’une évaluation à la maternité (risque d’hématome rétroplacentaire), comme saignements, contractions, douleurs abdominales, troubles visuels, céphalées ou douleur épigastrique.",
    CNGOF, saisie=unique("+Évaluation à la maternité", "Surveillance à domicile", "Antalgique et repos", "Consultation au prochain suivi")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("gn-b-pro1", "023-11", "sante-publique", "Professionnels de la grossesse", "multi", 4,
    "Suivi de grossesse : intervenants possibles ?",
    ["Sage-femme, médecin, PMI, psychologue, tabacologue"],
    ["Parcours", "Besoins"],
    "Équipe",
    "Suivi de la femme enceinte : sage-femme, médecin généraliste ou gynécologue-obstétricien (grossesse à bas risque) ; obstétricien pour le haut risque ; la PMI accompagne ; le psychologue, l’assistante sociale, le tabacologue interviennent selon les besoins ; entretien prénatal précoce.",
    CNGOF, saisie=multiple("+Sage-femme", "+PMI", "+Tabacologue", "Kinésithérapeute respiratoire", "Orthophoniste")))
C(Carte("gn-b-pro2", "023-11", "sante-publique", "Grossesse à bas risque", "single", 5,
    "Grossesse à bas risque : professionnels habilités au suivi ?",
    ["Sage-femme ou médecin"],
    ["Généraliste", "Bas risque"],
    "Suivi",
    "Une grossesse à bas risque peut être suivie par une sage-femme, un médecin généraliste ou un gynécologue ; le haut risque relève de l’obstétricien.",
    HAS, saisie=unique("+Sage-femme ou médecin", "Obstétricien hospitalier", "Pédiatre de maternité", "Médecin du travail")))
C(Carte("gn-b-t21a", "023-08", "biologie", "DPNI positif", "single", 4,
    "DPNI positif pour la trisomie 21 : étape suivante ?",
    ["Caryotype fœtal"],
    ["Confirmation", "Prélèvement invasif"],
    "Confirmation",
    "Dépistage de la T21 : clarté nucale à l’échographie (longueur cranio-caudale entre 11 et 13 SA + 6 j) + marqueurs sériques PAPP-A et β-hCG + âge = risque combiné ; risque ≥ 1/50 ou clarté nucale ≥ 3,5 mm : caryotype fœtal d’emblée possible ; 1/1 000-1/51 : DPNI. Un DPNI positif doit être confirmé par caryotype. La patiente peut refuser chaque étape.",
    HAS_T21, saisie=unique("+Caryotype fœtal", "Interruption de grossesse d’emblée", "Nouveau DPNI à 4 semaines", "Échographie de contrôle à 4 semaines")))
C(Carte("gn-b-t21b", "023-08", "imagerie", "Clarté nucale", "single", 5,
    "Clarté nucale : seuil justifiant un caryotype d’emblée ?",
    ["≥ 3,5 mm"],
    ["11-13 SA", "Échographie"],
    "Seuil",
    "Une clarté nucale ≥ 3,5 mm justifie un caryotype d’emblée, quel que soit le risque combiné.",
    HAS_T21, saisie=unique("+≥ 3,5 mm", "≥ 0,5 mm", "≥ 10 mm", "≥ 1,5 mm")))
C(Carte("gn-b-echo1", "023-12", "imagerie", "Échographies obstétricales", "single", 4,
    "Échographie du 2e trimestre : terme ?",
    ["20-25 SA"],
    ["Morphologique", "Trimestre"],
    "Terme",
    "Trois échographies recommandées : 11-13 SA + 6 j (datation, clarté nucale), 20-25 SA (morphologique, localisation placentaire), 30-35 SA (croissance, présentation, placenta, liquide amniotique).",
    CNGOF, saisie=unique("+20-25 SA", "8-10 SA", "36-38 SA", "15-17 SA")))
C(Carte("gn-b-echo2", "023-12", "imagerie", "Échographie du 3e trimestre", "multi", 5,
    "Échographie de 30-35 SA : objectifs ?",
    ["Croissance, présentation, placenta, liquide amniotique"],
    ["Biométries", "Troisième"],
    "Contenu",
    "Croissance fœtale, présentation, localisation placentaire, liquide amniotique.",
    CNGOF, saisie=multiple("+Croissance fœtale", "+Présentation", "+Liquide amniotique", "Clarté nucale", "Datation de la grossesse")))
C(Carte("gn-b-cs1", "023-18", "sante-publique", "Congé prénatal", "single", 4,
    "Congé maternité, 1er ou 2e enfant : durée prénatale ?",
    ["6 semaines"],
    ["Postnatal", "10 semaines"],
    "Durée",
    "Grossesse : prise en charge à 100 % des frais médicaux à partir du 6e mois, même non liés à la grossesse ; congé maternité 16 semaines (6 semaines prénatales, 10 postnatales), 26 au 3e enfant, 34 semaines pour des jumeaux ; report partiel possible ; protection contre le licenciement ; congé paternité 25 jours plus 3 jours de naissance.",
    AMELI, saisie=unique("+6 semaines", "2 semaines", "12 semaines", "16 semaines")))
C(Carte("gn-b-cs2", "023-18", "sante-publique", "Prise en charge à 100 %", "single", 5,
    "Grossesse : début de la prise en charge à 100 % de tous les soins ?",
    ["6e mois"],
    ["Assurance maladie", "Tous soins"],
    "Moment",
    "À partir du 1er jour du 6e mois, tous les frais médicaux, même non liés à la grossesse, sont pris en charge à 100 %.",
    AMELI, saisie=unique("+6e mois", "1er mois", "9e mois", "3e mois")))
C(Carte("gn-b-cs3", "023-18", "sante-publique", "Congé paternité", "single", 5,
    "Congé paternité et d’accueil de l’enfant : durée ?",
    ["25 jours plus 3 jours de naissance"],
    ["Père", "2021"],
    "Durée",
    "Depuis 2021 : 25 jours calendaires (32 pour des naissances multiples) plus 3 jours de naissance.",
    AMELI, saisie=unique("+25 jours plus 3 jours de naissance", "11 jours sans jours de naissance", "6 semaines comme la mère", "3 jours au total")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("gn-t-proj1", "023-16", "prises-en-charge", "Projet de naissance", "truefalse", 3,
    "Projet de naissance : moment d’élaboration et souplesse ?",
    ["Évaluer"],
    ["EPP", "Souhaits"],
    "Grossesse",
    "Projet de naissance : élaboré avec la sage-femme ou le médecin lors de l’entretien prénatal précoce ; il précise les souhaits (positions, analgésie, accueil de l’enfant, séances de préparation) et reste adaptable si une complication survient.",
    HAS, saisie=vrai_faux("V Élaboré lors de l’entretien prénatal précoce | Élaboré en salle de naissance", "V Adaptable si complication | Opposable à l’équipe en cas de complication", "V Précise les souhaits d’analgésie | Ne traite pas de l’analgésie")))
C(Carte("gn-t-mat1", "023-05", "prises-en-charge", "Type de maternité", "match", 4,
    "Orientation : type de maternité ?",
    ["Appariement"],
    ["Néonatalogie", "Réanimation"],
    "Niveaux de maternité",
    "Type 1 : nouveau-né à terme sans pathologie ; type 2A : néonatalogie, prématurité modérée à partir de 32-33 SA ; type 2B : néonatalogie avec soins intensifs ; type 3 : réanimation néonatale, < 32 SA, poids estimé < 1 500 g, malformation nécessitant une prise en charge immédiate. Le choix se réévalue tout au long de la grossesse.",
    CNGOF, saisie=appariement(("Grossesse à bas risque", "Type 1"), ("Prématurité à 34 SA", "Type 2"), ("Poids estimé < 1 500 g", "Type 3"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("gn-o-t21", "023-09", "prises-en-charge", "Dépistage de T21 positif", "truefalse", 4,
    "Risque élevé de T21 : vrai ou faux ?",
    ["Évaluer"],
    ["Caryotype", "Trophoblaste"],
    "Conduite",
    "Information par le centre pluridisciplinaire de diagnostic prénatal ; proposition d’ADN fœtal libre ou d’un caryotype fœtal (biopsie de trophoblaste de 11 à 14 SA ou amniocentèse après 15 SA, risque de fausse couche d’environ 0,5 à 1 %) ; si T21 confirmée, la patiente peut poursuivre la grossesse ou demander une IMG, possible à tout terme.",
    HAS_T21, saisie=vrai_faux("V Trophoblaste de 11 à 14 SA | Trophoblaste à 30 SA", "V Fausse couche ≈ 0,5 à 1 % | Fausse couche ≈ 20 %", "V Poursuite de grossesse possible | IMG imposée")))
C(Carte("gn-o-psy1", "023-17", "prises-en-charge", "Dimension psychosociale de la grossesse", "truefalse", 4,
    "Suivi psychosocial de la grossesse : vrai ou faux ?",
    ["Évaluer"],
    ["Entretien", "Vulnérabilité"],
    "Suivi",
    "L’entretien prénatal précoce, obligatoire, est proposé dès le début de la grossesse par une sage-femme ou un médecin : vulnérabilités, troubles psychiques, violences, précarité ; orientation (assistante sociale, PMI, psychologue), staff médico-psycho-social. Un entretien postnatal précoce est aussi obligatoire pour repérer une dépression du post-partum. Le co-parent est associé.",
    HAS, saisie=vrai_faux("V Entretien postnatal précoce obligatoire | Pas d’entretien après la naissance", "V Co-parent associé | Co-parent exclu", "V Staff médico-psycho-social | Pas de concertation médico-sociale")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("gn-i-phy1", "023-01", "mecanismes", "Modifications physiologiques de la grossesse", "truefalse", 3,
    "Physiologie de la grossesse : vrai ou faux ?",
    ["Évaluer"],
    ["Plasma", "Ventilation"],
    "Physiologie",
    "Augmentation du volume plasmatique (30 à 50 %) supérieure à celle des globules rouges : anémie physiologique (Hb < 10,5 g/dL au 2e trimestre = anémie) ; hyperventilation avec alcalose respiratoire compensée ; dilatation des voies urinaires ; compression cave en décubitus dorsal.",
    CNGOF, saisie=vrai_faux("V Volume plasmatique augmenté de 30 à 50 % | Volume plasmatique diminué", "V Alcalose respiratoire compensée | Acidose respiratoire", "V Dilatation des voies urinaires | Rétrécissement des voies urinaires", "V Compression cave en décubitus dorsal | Décubitus dorsal recommandé")))
C(Carte("gn-i-phy2", "023-01", "seuils", "Anémie de la grossesse", "unique", 3,
    "Anémie au 2e trimestre de la grossesse : seuil d’hémoglobine ?",
    ["< 10,5 g/dL"],
    ["Hémodilution", "Trimestre"],
    "Seuil",
    "Seuils d’anémie : Hb < 11 g/dL aux 1er et 3e trimestres, < 10,5 g/dL au 2e trimestre (hémodilution maximale).",
    HAS, saisie=unique("+< 10,5 g/dL", "< 8 g/dL", "< 13 g/dL", "< 12,5 g/dL")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("gn-a-frg1", "023-04", "etiologies", "Facteurs de risque en grossesse", "multiple", 2,
    "Grossesse : facteurs de risque professionnels ?",
    ["Station debout prolongée", "Travail de nuit", "Exposition aux toxiques"],
    ["Prématurité", "Poste"],
    "Travail",
    "Facteurs professionnels : station debout prolongée, port de charges, travail de nuit, exposition aux toxiques, contact avec de jeunes enfants (CMV). Facteurs médicaux et psychosociaux : grossesse multiple, troubles psychiatriques, précarité, violences.",
    HAS, saisie=multiple("+Station debout prolongée", "+Travail de nuit", "+Exposition aux toxiques", "Travail assis avec pauses", "Télétravail")))
C(Carte("gn-a-frg2", "023-04", "etiologies", "Risque infectieux professionnel", "unique", 3,
    "Femme enceinte : profession exposant au CMV ?",
    ["Auxiliaire de crèche"],
    ["Enfants", "Salive"],
    "Exposition",
    "Le contact avec de jeunes enfants (crèche, école maternelle) expose au CMV ; prévention par l’hygiène des mains vis-à-vis des sécrétions.",
    HAS, saisie=unique("+Auxiliaire de crèche", "Comptable", "Agricultrice céréalière", "Conductrice de bus")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("gn-c-sur1", "023-10", "seuils", "Hauteur utérine", "unique", 3,
    "Hauteur utérine attendue en fin de grossesse ?",
    ["30 à 32 cm"],
    ["Mètre ruban", "Croissance"],
    "Repère",
    "Hauteur utérine ≈ 4 cm par mois de grossesse jusqu’à 7 mois, puis 30 à 32 cm en fin de grossesse ; une hauteur insuffisante fait chercher un RCIU ou un oligoamnios.",
    CNGOF, saisie=unique("+30 à 32 cm", "20 à 22 cm", "40 à 42 cm", "15 à 18 cm")))
C(Carte("gn-c-sur2", "023-10", "prises-en-charge", "Suivi de grossesse normale", "truefalse", 3,
    "Surveillance d’une grossesse normale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prénatal", "Calendrier"],
    "Suivi",
    "7 consultations prénatales, mensuelles à partir du 3e mois ; entretien prénatal précoce et séances de préparation à la naissance ; toucher vaginal non systématique ; mesure de la hauteur utérine, tension, bandelette urinaire.",
    HAS, saisie=vrai_faux("V Consultations mensuelles dès le 3e mois | Consultations hebdomadaires dès le 3e mois", "V Toucher vaginal selon la clinique | Toucher vaginal exigé à chaque visite", "V Entretien prénatal précoce proposé | Entretien prénatal en post-partum")))
C(Carte("gn-c-sur3", "023-10", "signes", "Hauteur utérine trop faible", "multiple", 3,
    "Hauteur utérine inférieure à l’attendu : causes à rechercher ?",
    ["RCIU", "Oligoamnios", "Erreur de terme"],
    ["Mètre ruban", "Biométrie"],
    "Hypothèses",
    "Une hauteur utérine insuffisante fait chercher un retard de croissance intra-utérin, un oligoamnios ou une erreur de terme ; échographie de contrôle.",
    CNGOF, saisie=multiple("+RCIU", "+Oligoamnios", "+Erreur de terme", "Hydramnios", "Grossesse gémellaire")))
C(Carte("gn-c-pmx1", "023-13", "signes", "Épigastralgie au 3e trimestre", "unique", 3,
    "Douleur épigastrique en barre au 3e trimestre : diagnostic à éliminer ?",
    ["Prééclampsie"],
    ["Barre", "Fin de grossesse"],
    "Alerte",
    "Une douleur épigastrique en barre au 3e trimestre doit faire rechercher une prééclampsie (HELLP) : tension, protéinurie, bilan biologique.",
    CNGOF, saisie=unique("+Prééclampsie", "Reflux gastro-œsophagien", "Constipation", "Lombalgie")))
C(Carte("gn-c-pmx2", "023-13", "signes", "Petits maux selon le trimestre", "match", 2,
    "Petit maux de grossesse et période typique : appariez.",
    ["Appariement"],
    ["Gestation", "Calendrier"],
    "Chronologie",
    "Nausées et vomissements surtout au 1er trimestre ; reflux et constipation progressifs ; lombalgies plutôt en fin de grossesse. Bénins, ils imposent d’éliminer une complication devant tout signe atypique.",
    CNGOF, saisie=appariement(("Nausées et vomissements", "1er trimestre"), ("Lombalgies", "Fin de grossesse"), ("Douleur en barre épigastrique", "3e trimestre, alerte"))))
C(Carte("gn-c-pmx3", "023-13", "prises-en-charge", "Vomissements gravidiques", "truefalse", 3,
    "Nausées et vomissements de grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gestation", "Hydratation"],
    "Prise en charge",
    "Fréquents au 1er trimestre, bénins le plus souvent ; une perte de poids > 5 %, une déshydratation ou une cétonurie évoquent des vomissements incoercibles (hyperemesis gravidarum) nécessitant hospitalisation ; tout signe atypique fait éliminer une cause grave.",
    CNGOF, saisie=vrai_faux("V Surtout au 1er trimestre | Surtout au 3e trimestre", "V Perte de poids > 5 % : alerte | Perte de poids > 5 % : banale", "V Cétonurie évoque une forme sévère | Cétonurie rassurante")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("gn-p-ter2", "023-03", "seuils", "Semaines d’aménorrhée", "truefalse", 3,
    "Terme et datation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Terme", "Calcul"],
    "Définition",
    "Les SA sont comptées depuis le 1er jour des dernières règles ; la datation échographique fixe la date de début de grossesse même si elle diffère de la date des règles, et ne se corrige plus ensuite.",
    CNGOF, saisie=vrai_faux("V SA comptées depuis le 1er jour des règles | SA comptées depuis la fécondation", "V Datation précise à environ 5 jours | Datation précise à environ 3 semaines", "V Pas de correction ultérieure | Correction à chaque échographie")))
C(Carte("gn-p-dia1", "023-02", "biologie", "Diagnostic de grossesse", "multiple", 3,
    "hCG et échographie précoce : affirmations exactes ?",
    ["hCG positive vers 10 jours après fécondation", "Activité cardiaque vers 6 SA"],
    ["Grossesse", "Dosage"],
    "Diagnostic",
    "hCG plasmatique positive environ 10 jours après la fécondation ; les tests urinaires sont qualitatifs ; l’échographie voit un embryon avec activité cardiaque vers 6 SA et précise le nombre d’embryons.",
    CNGOF, saisie=multiple("+hCG positive vers 10 jours après fécondation", "+Activité cardiaque vers 6 SA", "Tests urinaires quantitatifs", "Sac gestationnel visible dès 2 SA")))
C(Carte("gn-p-mx1", "023-14", "medicaments", "Petits maux de la grossesse", "match", 3,
    "Petits maux de grossesse et mesure : appariez.",
    ["Appariement"],
    ["Grossesse", "Conseils"],
    "Petits maux",
    "Reflux : éviter les repas tardifs, surélever la tête du lit. Constipation : fibres et hydratation. Nausées : repas fractionnés. Au moindre doute médicamenteux : consulter le CRAT (Centre de référence sur les agents tératogènes), dose minimale efficace.",
    CRAT, saisie=appariement(("Reflux", "Éviter les repas tardifs"), ("Constipation", "Fibres et hydratation"), ("Nausées", "Repas fractionnés"))))
C(Carte("gn-p-mx2", "023-14", "medicaments", "Acide folique", "unique", 3,
    "Acide folique en prévention : jusqu’à quel terme ?",
    ["12 SA"],
    ["Grossesse", "Tube neural"],
    "Supplémentation",
    "Supplémentation en acide folique dès le projet de grossesse jusqu’à 12 SA pour prévenir les anomalies de fermeture du tube neural.",
    CNGOF, saisie=unique("+12 SA", "6 SA", "24 SA", "Jusqu’à l’accouchement")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("gn-r2-dec1", "023-06", "sante-publique", "Déclaration de grossesse", "truefalse", 2,
    "Déclaration de grossesse : délai et professionnels, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Droits"],
    "Déclaration",
    "Déclaration avant 14 SA (fin du 3e mois), remplie par le médecin ou la sage-femme lors du premier examen prénatal (qui a lieu avant cette date) ; elle ouvre les droits à la prise en charge et aux prestations familiales.",
    AMELI, saisie=vrai_faux("V Avant 14 SA | Avant 22 SA", "V Sage-femme habilitée | Sage-femme non habilitée", "V Ouvre les prestations familiales | Sans effet sur les prestations")))
C(Carte("gn-r2-alr1", "023-15", "prises-en-charge", "Grossesse : signes d’alerte", "multiple", 2,
    "Femme enceinte : signes imposant de consulter à la maternité ?",
    ["Saignements", "Traumatisme abdominal", "Diminution des mouvements actifs", "Perte de liquide"],
    ["Grossesse", "Alerte"],
    "Alerte",
    "Signes d’alerte imposant la maternité : saignements, contractions, perte de liquide, diminution des mouvements actifs fœtaux, douleurs abdominales, céphalées et troubles visuels (pré-éclampsie), fièvre. Tout traumatisme abdominal pendant la grossesse relève d’une évaluation à la maternité (risque d’hématome rétroplacentaire).",
    CNGOF, saisie=multiple("+Saignements", "+Traumatisme abdominal", "+Diminution des mouvements actifs", "+Perte de liquide", "Nausées du premier trimestre", "Pollakiurie isolée")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("gn-u2-vob1", "023-19", "sante-publique", "Violences obstétricales", "truefalse", 2,
    "Violences obstétricales et gynécologiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Consentement", "Accouchement"],
    "Droits des patientes",
    "Les violences obstétricales et gynécologiques regroupent les actes, paroles ou comportements non consentis ou irrespectueux : toucher vaginal sans consentement, refus d’analgésie sans motif médical, non-respect de la pudeur, propos sexistes. Les examens gynécologiques sont des actes intimes : la loi impose information et consentement. La patiente peut saisir la commission des usagers de l’établissement.",
    HCE, saisie=vrai_faux("V Toucher vaginal sans consentement | Toucher vaginal expliqué et accepté", "V Refus d’analgésie sans motif médical | Péridurale récusée pour contre-indication", "V Saisine possible de la commission des usagers | Saisine réservée au médecin traitant")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("gn-y2-cmv1", "023-04", "etiologies", "Exposition professionnelle au CMV", "multiple", 2,
    "Grossesse : expositions professionnelles à risque infectieux ?",
    ["Crèche", "École maternelle", "Soignante"],
    ["Grossesse", "Travail"],
    "Exposition",
    "Facteurs de risque professionnels : contact avec de jeunes enfants (crèche, école maternelle : CMV, parvovirus B19, varicelle), soignants ; prévention par l’hygiène des mains vis-à-vis des sécrétions (salive, urines). Facteurs médicaux : grossesse multiple, antécédents obstétricaux ; psychosociaux : précarité, isolement, troubles psychiatriques.",
    HAS, saisie=multiple("+Crèche", "+École maternelle", "+Soignante", "Travail de bureau isolé", "Télétravail exclusif")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("gn-z2-afo1", "023-14", "seuils", "Acide folique : début de supplémentation", "unique", 1,
    "Acide folique : quand débuter la supplémentation ?",
    ["Dès le projet de grossesse"],
    ["Folates", "Tube"],
    "Début",
    "Supplémentation en acide folique (0,4 mg/j) dès le projet de grossesse, au moins 4 semaines avant la conception, jusqu’à 12 SA pour prévenir les anomalies de fermeture du tube neural ; 5 mg/j si antécédent.",
    HAS, saisie=unique("+Dès le projet de grossesse", "À la première échographie", "Au début du deuxième trimestre", "Après l’accouchement")))
C(Carte("gn-z2-tu1", "023-02", "biologie", "Tests urinaires de grossesse", "truefalse", 2,
    "Diagnostic de grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Test"],
    "Tests",
    "Les tests urinaires sont qualitatifs ; l’hCG plasmatique est quantitative et la plus fiable. Échographie : localise la grossesse, précise le nombre d’embryons, la vitalité et le terme. Signes cliniques : aménorrhée, tension mammaire, nausées, utérus augmenté de volume et ramolli.",
    CNGOF, saisie=vrai_faux("V Test urinaire qualitatif | Test urinaire quantitatif", "V Échographie : nombre d’embryons | Échographie : groupe sanguin fœtal", "V Utérus augmenté et ramolli | Utérus rétracté et dur")))
C(Carte("gn-z2-ter1", "023-03", "prises-en-charge", "Datation échographique définitive", "unique", 2,
    "Datation du 1er trimestre : peut-on la modifier ensuite ?",
    ["Non, elle reste la référence"],
    ["Grossesse", "Terme"],
    "Datation",
    "La datation échographique du 1er trimestre (LCC à 11-13 SA) fixe la date de début de grossesse et le terme, même si elle diffère de la date des dernières règles ; elle n’est plus modifiée ensuite par les biométries ultérieures.",
    CNGOF, saisie=unique("+Non, elle reste la référence", "Oui, à chaque échographie", "Oui, au 3e trimestre", "Non, sauf si le fœtus est petit")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("gn-a3-pm1", "023-13", "prises-en-charge", "Petits maux de grossesse : signes d’alerte", "unique", 2,
    "À 35 SA, « jambes lourdes » et mollet droit douloureux : à éliminer ?",
    ["Thrombose veineuse profonde"],
    ["Œdème", "Unilatéral"],
    "Alerte",
    "Les petits maux de grossesse (nausées, pyrosis, constipation, jambes lourdes, crampes, lombalgies, leucorrhées physiologiques) sont bénins mais tout signe atypique impose d’éliminer une complication : thrombose veineuse, prééclampsie, infection.",
    CNGOF, saisie=unique("+Thrombose veineuse profonde", "Insuffisance veineuse superficielle", "Crampe physiologique du 3e trimestre", "Sciatique par compression utérine")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("gn-c3-hu1", "023-10", "signes", "Hauteur utérine anormale", "match", 2,
    "Hauteur utérine et cause à rechercher : appariez.",
    ["Appariement"],
    ["Obstétrique", "Mesure"],
    "Hauteur",
    "Surveillance mensuelle : PA, poids, hauteur utérine, bruits du cœur, bandelette urinaire, recherche de signes d’alerte ; 7 consultations prénatales et 3 échographies recommandées ; séances de préparation à la naissance. Une hauteur utérine insuffisante fait chercher un retard de croissance intra-utérin ou un oligoamnios, une hauteur excessive une macrosomie, un hydramnios ou une grossesse multiple.",
    CNGOF, saisie=appariement(("Hauteur insuffisante", "Retard de croissance"), ("Hauteur excessive", "Macrosomie ou hydramnios"), ("Hauteur très excessive au 2e trimestre", "Grossesse multiple"))))
C(Carte("gn-c3-alert1", "023-15", "prises-en-charge", "Traumatisme abdominal et grossesse", "unique", 2,
    "Enceinte de 30 SA, choc abdominal léger sans symptôme : conduite ?",
    ["Évaluation à la maternité"],
    ["Grossesse", "Traumatisme"],
    "Choc",
    "Signes d’alerte imposant la maternité : métrorragies, contractions, rupture de la poche, fièvre, diminution des mouvements actifs, céphalées, troubles visuels, douleur épigastrique (prééclampsie), prurit (cholestase). Tout traumatisme abdominal pendant la grossesse relève d’une évaluation à la maternité (risque d’hématome rétroplacentaire, monitoring).",
    CNGOF, saisie=unique("+Évaluation à la maternité", "Repos à domicile sans contrôle", "Échographie à la prochaine visite", "Simple antalgique et surveillance à domicile")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("gn-e3-pro1", "023-04", "sante-publique", "Grossesse : risques professionnels", "multiple", 2,
    "Grossesse : expositions professionnelles à risque ?",
    ["Station debout prolongée", "Solvants organiques", "Travail en crèche"],
    ["Grossesse", "Travail"],
    "Expositions",
    "Facteurs de risque de la grossesse : médicaux (HTA, diabète, obésité, antécédents obstétricaux) et psychosociaux (précarité, isolement, violences, addictions) ; professionnels : station debout prolongée, port de charges, travail de nuit, horaires prolongés, agents chimiques (solvants, CMR), rayonnements ionisants, risques infectieux (crèche : CMV, parvovirus) ; aménagement de poste par le médecin du travail.",
    CNGOF, saisie=multiple("+Station debout prolongée", "+Solvants organiques", "+Travail en crèche", "Travail sur écran", "Télétravail")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("gn-f3-rgo1", "023-14", "prises-en-charge", "Grossesse : reflux", "multiple", 1,
    "Pyrosis de la femme enceinte : mesures ?",
    ["Repas fractionnés", "Surélévation de la tête du lit", "Alginates"],
    ["Grossesse", "Estomac"],
    "Mesures",
    "Petits maux de la grossesse : reflux (fractionnement des repas, surélévation de la tête du lit, alginates/antiacides, IPP possible si échec), nausées (fractionnement, doxylamine-pyridoxine), constipation (fibres, hydratation, macrogol), hémorroïdes, crampes (magnésium), lombalgies ; vérifier tout médicament sur le CRAT.",
    CRAT, saisie=multiple("+Repas fractionnés", "+Surélévation de la tête du lit", "+Alginates", "Décubitus après les repas", "Repas copieux le soir")))
C(Carte("gn-f3-term1", "023-03", "seuils", "Grossesse : terme dépassé", "unique", 2,
    "Grossesse : terme à partir duquel on parle de dépassement de terme ?",
    ["42 SA"],
    ["Grossesse", "Terme"],
    "Seuil",
    "Datation de la grossesse : longueur cranio-caudale à l’échographie entre 11 et 13 SA + 6 j (référence, non modifiée ensuite) ; terme théorique 41 SA (début de grossesse + 9 mois) ; dépassement de terme au-delà de 42 SA ; surveillance renforcée dès 41 SA et déclenchement discuté entre 41 et 42 SA.",
    CNGOF, saisie=unique("+42 SA", "37 SA", "39 SA", "45 SA")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("gn-g3-pm1", "023-13", "prises-en-charge", "Grossesse : constipation", "unique", 1,
    "Constipation de la femme enceinte : traitement de première intention ?",
    ["Règles hygiéno-diététiques"],
    ["Grossesse", "Transit"],
    "Traitement",
    "Petits maux de la grossesse : constipation (progestérone : hydratation, fibres, activité ; laxatifs osmotiques ou de lest si besoin), reflux (fractionnement, surélever la tête du lit, antiacides), nausées (fractionnement, doxylamine-pyridoxine), crampes, jambes lourdes (contention), hémorroïdes.",
    HAS, saisie=unique("+Règles hygiéno-diététiques", "Laxatif stimulant au long cours", "Lavements quotidiens au sérum", "Huile de paraffine prolongée")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("gn-h3-diag1", "023-02", "biologie", "Grossesse : hCG et échographie", "unique", 3,
    "Seuil d’hCG à partir duquel un sac intra-utérin doit être visible ?",
    ["≈ 1 500 UI/L"],
    ["Grossesse", "Échographie"],
    "Seuil",
    "Diagnostic de grossesse : clinique (aménorrhée, tension mammaire, nausées), hCG plasmatique (dosage répété : vérifie son évolutivité) ; l’échographie endovaginale confirme la localisation intra-utérine (sac visible dès hCG ≈ 1 500 UI/L), précise la vitalité (activité cardiaque vers 6 SA) et le nombre d’embryons.",
    CNGOF, saisie=unique("+≈ 1 500 UI/L", "≈ 50 UI/L", "≈ 100 000 UI/L", "≈ 300 UI/L")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("gn-i3-alerte1", "023-15", "signes", "Grossesse : signes d’alerte", "match", 2,
    "Associer chaque signe pendant la grossesse à sa complication",
    ["Appariement"],
    ["Grossesse", "Urgence"],
    "Alerte",
    "Signes d’alerte imposant la maternité : céphalées, troubles visuels, douleur épigastrique (prééclampsie) ; traumatisme abdominal (risque d’hématome rétroplacentaire : monitoring) ; prurit palmo-plantaire nocturne au 3e trimestre (cholestase gravidique) ; vomissements incoercibles avec perte de poids (hyperemesis) ; métrorragies ; contractions ; rupture des membranes ; baisse des mouvements actifs.",
    CNGOF, saisie=appariement(("Douleur épigastrique en barre", "Prééclampsie"), ("Prurit palmo-plantaire nocturne", "Cholestase gravidique"), ("Traumatisme abdominal", "Hématome rétroplacentaire"), ("Vomissements avec perte de poids", "Hyperemesis gravidarum"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("gn-l3-pm1", "023-13", "signes", "Grossesse : petits maux", "match", 2,
    "Associer chaque petit mal de la grossesse à son repère",
    ["Appariement"],
    ["Femme", "Gêne"],
    "Petits maux",
    "Petits maux de la grossesse : nausées du 1er trimestre, reflux gastro-œsophagien (surélévation de la tête du lit, fractionnement), constipation, hémorroïdes, jambes lourdes plutôt en fin de grossesse, paresthésies des mains par syndrome du canal carpien, leucorrhées souvent physiologiques, lombalgies ; ils sont bénins mais tout signe atypique fait éliminer une complication (prééclampsie, cholestase).",
    CNGOF, saisie=appariement(("Jambes lourdes", "Fin de grossesse"), ("Reflux", "Surélévation de la tête du lit"), ("Paresthésies des mains", "Canal carpien"), ("Leucorrhées", "Souvent physiologiques"))))
C(Carte("gn-l3-med1", "023-14", "medicaments", "Médicaments et grossesse", "truefalse", 2,
    "Médicaments pendant la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Médicament"],
    "Prescription",
    "Supplémentation en acide folique (0,4 mg/j) dès le projet de grossesse jusqu’à 12 SA pour prévenir les anomalies de fermeture du tube neural ; paracétamol : antalgique de première intention pendant toute la grossesse, à la dose minimale efficace ; AINS contre-indiqués à partir de 24 SA ; au moindre doute médicamenteux, consulter le CRAT (Centre de référence sur les agents tératogènes).",
    CRAT, saisie=vrai_faux("V Acide folique jusqu’à 12 SA | Acide folique à partir de 12 SA", "V CRAT : agents tératogènes | CRAT : agents anticoagulants", "F AINS autorisés à partir de 24 SA | AINS contre-indiqués à partir de 24 SA")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("gn-m3-ter1", "023-03", "prises-en-charge", "Détermination du terme", "truefalse", 2,
    "Datation de la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Échographie"],
    "Terme",
    "Le terme se détermine par la mesure de la longueur cranio-caudale à l’échographie du premier trimestre (entre 11 et 14 SA) ; elle fixe la date de début de grossesse même si elle diffère de la date des dernières règles et n’est plus modifiée ensuite par les biométries ultérieures ; terme théorique = début de grossesse + 9 mois (41 SA) ; surveillance renforcée dès 41 SA ; déclenchement entre 41 et 42 SA.",
    CNGOF, saisie=vrai_faux("V Longueur cranio-caudale au 1er trimestre | Biométrie fémorale au 3e trimestre", "V Datation non modifiée ensuite | Datation corrigée à chaque échographie", "F Surveillance renforcée dès 39 SA | Surveillance renforcée dès 41 SA")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("gn-o3-pm1", "023-13", "signes", "Petits maux de la grossesse", "match", 2,
    "Associer chaque petit mal de la grossesse à sa période ou son signe d’alerte",
    ["Appariement"],
    ["Gestation", "Symptômes"],
    "Petits maux",
    "Les petits maux de la grossesse sont bénins mais tout signe atypique fait éliminer une cause grave : nausées et vomissements du 1er trimestre (hyperemesis gravidarum si perte de poids > 5 %, cétonurie : hospitalisation), reflux gastro-œsophagien et constipation progressifs, lombalgies plutôt en fin de grossesse, crampes, varices, hémorroïdes, syndrome du canal carpien.",
    CNGOF, saisie=appariement(("Vomissements avec perte de poids > 5 %", "Hyperemesis gravidarum"), ("Nausées du premier trimestre", "Bénin"), ("Lombalgies", "Fin de grossesse"), ("Paresthésies nocturnes des doigts", "Canal carpien"))))
C(Carte("gn-o3-med1", "023-14", "medicaments", "Grossesse : mesures médicamenteuses", "truefalse", 2,
    "Médicaments pendant la grossesse : principes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Prescription"],
    "Médicaments",
    "Supplémentation en acide folique 0,4 mg/j dès le projet de grossesse, au moins 4 semaines avant la conception jusqu’à 12 SA pour prévenir les anomalies de fermeture du tube neural ; le paracétamol est l’antalgique de première intention pendant toute la grossesse, à la dose minimale efficace ; AINS contre-indiqués à partir de 24 SA ; consulter le CRAT au moindre doute médicamenteux.",
    CRAT, saisie=vrai_faux("V Acide folique avant la conception | Acide folique après 12 SA", "V Paracétamol en première intention | Ibuprofène en première intention", "F AINS sans risque au 3e trimestre | AINS contre-indiqués au 3e trimestre")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("gn-q3-pm2", "023-13", "signes", "Petits maux de grossesse", "truefalse", 2,
    "Petits maux de grossesse : pyrosis, constipation et signes atypiques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gestation", "Confort"],
    "Petits maux",
    "Petits maux de la grossesse : nausées et vomissements du 1er trimestre, reflux gastro-œsophagien et pyrosis (surtout en fin de grossesse), constipation (mesures hygiéno-diététiques puis laxatifs osmotiques), hémorroïdes, crampes, lombalgies, jambes lourdes ; ils sont bénins mais tout signe atypique impose d’éliminer une complication (pré-éclampsie, thrombose, pyélonéphrite).",
    CNGOF, saisie=vrai_faux("V Pyrosis fréquent en fin de grossesse | Pyrosis rare au 3e trimestre", "V Constipation : mesures hygiéno-diététiques d’abord | Constipation : laxatif stimulant d’emblée", "V Signe atypique : éliminer une complication | Signe atypique : rassurer sans examen")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("gn-ov1-gs1", "023-07", "biologie", "Grossesse : examen immuno-hématologique initial", "unique", 3,
    "Première consultation prénatale, aucune carte valide : examen immuno-hématologique obligatoire ?",
    ["Groupe sanguin"],
    ["Premier trimestre", "Rhésus"],
    "Bilan obligatoire",
    "Examens obligatoires de la première consultation prénatale : groupage sanguin ABO-RH1 avec phénotype RH-KEL1 (deux déterminations en l’absence de carte complète), recherche d’anticorps irréguliers, sérologies de la syphilis, de la rubéole et de la toxoplasmose en l’absence d’immunité connue, glycosurie et protéinurie ; dépistage du VIH proposé ; hémogramme au 6e mois ; l’électrophorèse de l’hémoglobine est réservée aux femmes à risque d’hémoglobinopathie.",
    CNGOF, saisie=unique("+Groupe sanguin", "Hémogramme", "Électrophorèse de l’hémoglobine", "Test de Kleihauer")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-023-01", "023-05", "sante-publique", "Choix de la maternité", "unique", 4,
    "Maternité avec service de néonatologie mais sans réanimation néonatale : quel type ?",
    ["Type 2"],
    ["Couveuses sur place", "Pas de ventilation prolongée"],
    "Santé publique",
    "Type 1 : obstétrique seule ; type 2 : avec néonatologie (2A) ou soins intensifs (2B) ; type 3 : avec réanimation néonatale.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Type 2", "Type 1", "Type 3", "Maison de naissance")))
C(Carte("v70-023-02", "023-07", "biologie", "Suivi de grossesse", "unique", 5,
    "Femme enceinte RhD négatif : quel examen sanguin évite une injection inutile d’anti-D ?",
    ["Génotypage RHD fœtal"],
    ["ADN circulant", "Dès 11 SA"],
    "Exploration",
    "Le génotypage RHD fœtal sur sang maternel identifie les fœtus RhD négatif : la prophylaxie est alors inutile.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Génotypage RHD fœtal", "Test de Kleihauer", "Électrophorèse de l’hémoglobine", "Test de Coombs direct")))
C(Carte("v70-023-03", "023-08", "biologie", "Dépistage de la T21", "unique", 4,
    "Risque combiné de trisomie 21 à 1/2 000 : que proposer ?",
    ["Suivi habituel"],
    ["Moins d’une chance sur mille", "Nuque normale"],
    "Biologie",
    "Le DPNI est proposé entre 1/51 et 1/1 000 ; le caryotype d’emblée dès 1/50 ; en dessous de 1/1 000, on poursuit le suivi échographique.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+Suivi habituel", "ADN fœtal libre circulant", "Amniocentèse", "Biopsie de trophoblaste")))
C(Carte("v70-023-04", "023-08", "seuils", "Dépistage de la T21", "unique", 4,
    "Longueur cranio-caudale permettant la mesure de la clarté nucale ?",
    ["45 à 84 mm"],
    ["Coupe sagittale stricte", "Premier trimestre"],
    "Seuil",
    "La clarté nucale se mesure pour une longueur cranio-caudale de 45 à 84 mm, soit de 11 SA à 13 SA + 6 jours.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+45 à 84 mm", "10 à 30 mm", "90 à 120 mm", "25 à 40 mm")))
C(Carte("v70-023-05", "023-12", "imagerie", "Échographies obstétricales", "unique", 4,
    "Meilleur paramètre échographique pour dater une grossesse au 1er trimestre ?",
    ["Longueur cranio-caudale"],
    ["Avant 14 SA", "Précision à quelques jours"],
    "Imagerie",
    "La longueur cranio-caudale mesurée entre 11 et 13 SA + 6 jours date la grossesse à ± 5 jours.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Longueur cranio-caudale", "Diamètre bipariétal", "Diamètre du sac vitellin", "Périmètre abdominal")))
C(Carte("v70-023-06", "023-16", "sante-publique", "Projet de naissance", "unique", 3,
    "Entretien prénatal précoce : est-il obligatoire ?",
    ["Oui, depuis 2020"],
    ["Proposé dès le 1er trimestre", "Sage-femme ou médecin"],
    "Principe",
    "L’entretien prénatal précoce, obligatoire depuis mai 2020, repère les besoins et les vulnérabilités ; un entretien postnatal l’est depuis 2022.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Oui, depuis 2020", "Non, seulement conseillé", "Oui, depuis 1994", "Non, réservé aux grossesses à risque")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-023-07", "023-06", "sante-publique", "Suivi de grossesse", "unique", 4,
    "Déclaration de grossesse : quel examen doit être fait avant ?",
    ["Premier examen prénatal"],
    ["Avant 15 SA", "Médecin ou sage-femme"],
    "Exploration",
    "1er examen prénatal avant la fin du 3e mois, puis déclaration.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+Premier examen prénatal", "Échographie du 2e trimestre", "Amniocentèse", "Test de O’Sullivan")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-023-08", "023-06", "sante-publique", "Suivi de grossesse", "unique", 4,
    "Entretien prénatal précoce obligatoire : à partir de quel mois ?",
    ["4e mois"],
    ["Entretien individuel ou en couple", "Vulnérabilités"],
    "Durée",
    "Obligatoire depuis 2020, il repère les fragilités et prépare le projet de naissance.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+4e mois", "1er mois", "7e mois", "9e mois")))
C(Carte("v70-023-09", "023-07", "biologie", "Suivi de grossesse", "unique", 5,
    "Numération sanguine obligatoire pendant la grossesse : à quel mois ?",
    ["6e mois"],
    ["Dépistage de l’anémie", "4e examen prénatal"],
    "Durée",
    "La NFS du 6e mois est obligatoire ; elle est proposée plus tôt en cas de risque.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+6e mois", "3e mois", "4e mois", "9e mois")))
C(Carte("v70-023-10", "023-09", "sante-publique", "Diagnostic prénatal", "unique", 5,
    "Avant une amniocentèse pour caryotype : que doit signer la patiente ?",
    ["Un consentement écrit"],
    ["Information préalable", "Risque de fausse couche"],
    "Génétique",
    "Attestation d’information et consentement écrit sont obligatoires.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+Un consentement écrit", "Une directive anticipée", "Une demande d’IMG", "Un refus de soins")))
C(Carte("v70-023-11", "023-18", "seuils", "Congé maternité", "unique", 5,
    "Congé maternité à partir du troisième enfant : durée totale ?",
    ["26 semaines"],
    ["Avant et après la naissance", "Famille de deux enfants"],
    "Repère",
    "8 semaines avant et 18 après ; 16 semaines au total pour les deux premiers.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+26 semaines", "10 semaines", "16 semaines", "34 semaines")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-023-12", "023-11", "sante-publique", "Suivi de grossesse", "unique", 6,
    "Sortie de maternité avec sage-femme à domicile : quel dispositif ?",
    ["PRADO"],
    ["Assurance maladie", "Accompagnement gratuit"],
    "Santé publique",
    "Il existe aussi après une chirurgie ou une insuffisance cardiaque.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+PRADO", "PMSI", "ESPIC", "PAERPA")))
C(Carte("v70-023-13", "023-12", "imagerie", "Échographie obstétricale", "unique", 4,
    "Grossesse normale : combien d’échographies sont recommandées ?",
    ["3"],
    ["Une par trimestre", "Remboursées"],
    "Nombre",
    "Vers 12, 22 et 32 SA.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+3", "1", "6", "2")))
C(Carte("v70-023-14", "023-19", "sante-publique", "Violences obstétricales", "unique", 6,
    "Suture vulvaire plus serrée que nécessaire, sans accord : quel nom ?",
    ["Point du mari"],
    ["Dyspareunie", "Aucun bénéfice"],
    "Santé publique",
    "Il s’agit d’un acte sans justification médicale.",
    ("Haut Conseil à l’égalité 2018 · Actes sexistes durant le suivi gynécologique et obstétrical", "https://www.haut-conseil-egalite.gouv.fr"), saisie=unique("+Point du mari", "Point de Lembert", "Épisiotomie", "Infibulation")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-023-15", "023-06", "sante-publique", "Suivi de grossesse", "unique", 7,
    "Combien d’examens prénataux obligatoires, premier compris ?",
    ["7"],
    ["Un par mois dès le 4e mois", "Remboursés à 100 %"],
    "Nombre",
    "L’entretien prénatal précoce s’y ajoute.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+7", "3", "12", "15")))
C(Carte("v70-023-16", "023-07", "biologie", "Suivi de grossesse", "unique", 7,
    "Femme enceinte : quelle bandelette à chaque consultation ?",
    ["Protéines et glucose"],
    ["Avec la pression artérielle", "Pré-éclampsie"],
    "Biologie",
    "Une croix de protéines fait doser le rapport protéines sur créatinine.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Protéines et glucose", "Sang et bilirubine", "Cétones seules", "Urobilinogène")))
C(Carte("v70-023-17", "023-08", "biologie", "Dépistage de la trisomie 21", "unique", 7,
    "Dépistage combiné : quels deux marqueurs sanguins du 1er trimestre ?",
    ["PAPP-A et β-hCG libre"],
    ["Avec la clarté nucale", "11 à 13 SA + 6 j"],
    "Biologie",
    "PAPP-A basse et β-hCG haute augmentent le risque.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+PAPP-A et β-hCG libre", "AFP et œstriol", "Inhibine et TSH", "CRP et AFP")))
C(Carte("v70-023-18", "023-12", "imagerie", "Échographies de grossesse", "unique", 7,
    "Échographie du 3e trimestre : quelle position vérifier ?",
    ["Présentation du fœtus"],
    ["Vers 32 SA", "Croissance"],
    "Geste",
    "Un siège à 36 SA fait proposer une version.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Présentation du fœtus", "Forme des reins maternels", "Sexe", "Clarté nucale")))
C(Carte("v70-023-19", "023-18", "sante-publique", "Droits de la femme enceinte", "unique", 7,
    "Femme enceinte salariée : que risque l’employeur s’il la licencie ?",
    ["La rupture est nulle"],
    ["Protection jusqu’à 10 semaines après le congé", "Sauf faute grave"],
    "Santé publique",
    "Protection étendue aux absences pour examens.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+La rupture est nulle", "Aucune conséquence", "Une simple amende", "Un avertissement écrit")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-023-20", "023-19", "prises-en-charge", "Violences obstétricales", "unique", 6,
    "Accouchement : quelle manœuvre sur le ventre est proscrite ?",
    ["Expression abdominale"],
    ["Traumatique, sans bénéfice", "HAS"],
    "Geste",
    "Aucune indication médicale depuis 2007.",
    ("Haut Conseil à l’égalité 2018 · Actes sexistes durant le suivi gynécologique et obstétrical", "https://www.haut-conseil-egalite.gouv.fr"), saisie=unique("+Expression abdominale", "Massage utérin après délivrance", "Palpation des contractions", "Échographie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-023-21", "023-02", "biologie", "Diagnostic de grossesse", "unique", 7,
    "hCG normale en début de grossesse : en combien de temps double-t-elle ?",
    ["48 heures"],
    ["Hausse d’au moins 50 %", "Jusqu’à 8 semaines"],
    "Durée",
    "Une stagnation évoque une GEU ou un arrêt.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+48 heures", "6 heures", "12 heures", "15 jours")))
C(Carte("v70-023-22", "023-11", "sante-publique", "Grossesse", "unique", 7,
    "Grossesse à haut risque : quel professionnel en assure le suivi ?",
    ["Gynécologue-obstétricien"],
    ["Utérus cicatriciel, HTA, jumeaux", "HAS : suivi B"],
    "Santé publique",
    "Avis A : consultation ponctuelle.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Gynécologue-obstétricien", "Sage-femme libérale seule", "Puéricultrice", "Infirmière de PMI")))
C(Carte("v70-023-23", "023-19", "sante-publique", "Violences obstétricales", "unique", 7,
    "Accouchement : que faut-il obtenir avant tout geste hors urgence ?",
    ["Consentement"],
    ["Information claire", "Loi de 2002"],
    "Santé publique",
    "Examen vaginal compris.",
    ("Haut Conseil à l’égalité 2018 · Actes sexistes durant le suivi gynécologique et obstétrical", "https://www.haut-conseil-egalite.gouv.fr"), saisie=unique("+Consentement", "Signature du père", "Accord du cadre", "Devis")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-023-24", "023-01", "mecanismes", "Grossesse", "unique", 7,
    "Grossesse : quelle évolution normale de la créatininémie ?",
    ["Elle baisse"],
    ["Filtration augmentée de 50 %", "40 à 60 µmol/L"],
    "Mécanisme",
    "80 µmol/L est déjà suspect.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Elle baisse", "Elle monte en flèche", "Elle reste fixe", "Elle triple")))
C(Carte("v70-023-25", "023-01", "mecanismes", "Grossesse", "unique", 7,
    "Grossesse : que devient la pression artérielle au deuxième trimestre ?",
    ["Elle baisse"],
    ["Vasodilatation, progestérone", "Remonte au terme"],
    "Mécanisme",
    "140/90 reste le seuil d’alerte.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Elle baisse", "Elle augmente de 30 mmHg", "Elle devient irrégulière", "Elle est imprenable")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-023-26", "023-04", "signes", "Suivi de grossesse", "unique", 7,
    "Premier trimestre : à partir de quel IMC orienter vers une surveillance renforcée ?",
    ["≥ 30"],
    ["Diabète gestationnel, prééclampsie", "Anesthésiste"],
    "Seuil",
    "Et < 18,5.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+≥ 30", "≥ 20", "≥ 25", "≥ 50")))
C(Carte("v71-023-01", "023-03", "imagerie", "Dater la grossesse", "unique", 3,
    "Longueur cranio-caudale à 12 SA : à quoi sert-elle surtout ?",
    ["Dater la grossesse"],
    ["Précision de 5 jours", "45 à 84 mm"],
    "Utilité",
    "Sa précision est de cinq jours. Après 14 SA, la datation devient imprécise.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Dater la grossesse", "Connaître le sexe", "Dépister le diabète", "Mesurer le col")))
C(Carte("v71-023-02", "023-03", "seuils", "Terme théorique", "unique", 3,
    "Conception un 1er janvier, soit 2 SA : à combien de SA fixe-t-on le terme ?",
    ["41 SA"],
    ["France", "Neuf mois de grossesse"],
    "Terme",
    "D’autres pays retiennent 40 SA. L’accouchement est dit à terme dès 37 SA.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+41 SA", "37 SA", "39 SA", "44 SA")))
C(Carte("v71-023-03", "023-03", "seuils", "Terme dépassé", "unique", 4,
    "Grossesse non accouchée : à partir de quand est-elle prolongée au point d’être post-terme ?",
    ["42 SA"],
    ["Déclenchement proposé", "Surveillance dès 41 SA"],
    "Seuil",
    "Dès 41 SA, on surveille tous les deux ou trois jours, car le risque fœtal augmente.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+42 SA", "38 SA", "39 SA", "46 SA")))
C(Carte("v71-023-04", "023-03", "prises-en-charge", "Deux dates", "unique", 5,
    "Règles et longueur de l’embryon donnent deux termes différents : quelle référence garder ?",
    ["Datation échographique"],
    ["Premier trimestre", "Cycles irréguliers"],
    "Choix",
    "L’ovulation varie d’une femme à l’autre. On ne change plus la date ensuite.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Datation échographique", "Date des règles", "Moyenne des deux", "Date du test urinaire")))
C(Carte("v71-023-05", "023-14", "sante-publique", "Fiabilité du conseil", "unique", 3,
    "Quel centre renseigne sur les médicaments pris pendant la grossesse ?",
    ["CRAT"],
    ["Hôpital Trousseau", "Allaitement aussi"],
    "Centre",
    "Le site est gratuit et ouvert à tous : risque, alternative, conduite.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+CRAT", "HAS", "INCa", "Cochrane")))
C(Carte("v71-023-06", "023-14", "medicaments", "Anti-inflammatoires interdits", "unique", 3,
    "À partir de quel terme un AINS est-il formellement interdit à la mère ?",
    ["24 SA"],
    ["Fermeture du canal artériel", "Une seule prise suffit"],
    "Terme",
    "Rein et cœur du fœtus sont menacés. On les évite dès le début.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+24 SA", "8 SA", "14 SA", "41 SA")))
C(Carte("v71-023-07", "023-14", "medicaments", "Mal de tête de grossesse", "unique", 2,
    "Quel antalgique conseille-t-on à une femme enceinte ?",
    ["Paracétamol"],
    ["À tous les termes", "Dose la plus faible"],
    "Antalgique",
    "3 g par jour au plus, le moins longtemps possible.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+Paracétamol", "Ibuprofène", "Aspirine", "Naproxène")))
C(Carte("v71-023-08", "023-14", "medicaments", "Début des folates", "unique", 3,
    "À quel moment commence-t-on la vitamine B9 ?",
    ["Dès le projet de grossesse"],
    ["Un mois avant au moins", "Spina bifida"],
    "Moment",
    "5 mg par jour en cas d’antécédent d’anomalie du tube neural ou d’antiépileptique.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+Dès le projet de grossesse", "Au premier retard de règles", "À la première échographie", "À l’accouchement")))
C(Carte("v71-023-09", "023-03", "imagerie", "Date définitive", "unique", 5,
    "Le terme fixé au premier trimestre change-t-il à l’échographie de 22 SA ?",
    ["Non, il reste la référence"],
    ["Fœtus petit à surveiller", "Pas de nouvelle date"],
    "Réponse",
    "Changer la date ferait passer à côté d’un retard de croissance.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Non, il reste la référence", "Oui, selon le fémur", "Oui, selon le poids", "Oui, selon la mère")))
C(Carte("v71-023-10", "023-10", "seuils", "Ruban sur le ventre", "unique", 4,
    "De combien la hauteur utérine augmente-t-elle par mois jusqu’au septième ?",
    ["4 cm"],
    ["20 cm à 5 mois", "Puis 2 cm par mois"],
    "Croissance",
    "Elle vaut environ le nombre de mois multiplié par quatre.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+4 cm", "0,5 cm", "10 cm", "15 cm")))
C(Carte("v71-023-11", "023-10", "seuils", "Fin de grossesse au ruban", "unique", 4,
    "Quelle hauteur utérine à terme ?",
    ["32 cm"],
    ["Entre 30 et 34", "Tête non engagée"],
    "Hauteur",
    "Plus haute : jumeaux, hydramnios ou gros bébé.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+32 cm", "16 cm", "24 cm", "45 cm")))
C(Carte("v71-023-12", "023-10", "sante-publique", "Rendez-vous mensuels", "unique", 2,
    "Combien de consultations suivent une grossesse normale ?",
    ["7"],
    ["Une par mois dès le quatrième", "Remboursées"],
    "Nombre",
    "La première doit avoir lieu avant la fin du troisième mois.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+7", "2", "4", "15")))
C(Carte("v71-023-13", "023-10", "etiologies", "Utérus trop petit", "unique", 4,
    "Quelle cause fœtale explique une hauteur utérine insuffisante ?",
    ["Retard de croissance"],
    ["Échographie", "Tabac, HTA"],
    "Cause",
    "Un oligoamnios et une erreur de terme se cherchent aussi.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Retard de croissance", "Gémellité", "Macrosomie", "Hydramnios")))
C(Carte("v71-023-14", "023-03", "imagerie", "Clarté nucale", "unique", 4,
    "Quel examen mesure la clarté nucale du fœtus ?",
    ["Échographie à 11-13 SA"],
    ["Dépistage de la trisomie 21", "Sert aussi à dater"],
    "Examen",
    "La mesure se combine à l’âge maternel et aux marqueurs sériques.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Échographie à 11-13 SA", "Échographie à 22 SA", "Échographie à 32 SA", "Amniocentèse")))
C(Carte("v71-023-15", "023-06", "sante-publique", "Dossier de maternité", "unique", 2,
    "Remplir le formulaire « vie maternité » : quel intérêt pour la femme ?",
    ["Ouverture des droits"],
    ["Prise en charge à 100 %", "Avant 14 SA"],
    "Intérêt",
    "Les examens obligatoires sont alors remboursés.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+Ouverture des droits", "Choix du sexe", "Dispense de suivi", "Inscription en crèche")))
C(Carte("v71-023-16", "023-06", "sante-publique", "Sept rendez-vous", "unique", 3,
    "Suivi d’une grossesse normale : combien d’examens sont obligatoires ?",
    ["7"],
    ["Un avant 15 SA", "Puis un chaque mois"],
    "Nombre",
    "S’y ajoutent un entretien précoce et trois échographies conseillées.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+7", "3", "5", "10")))
C(Carte("v71-023-17", "023-10", "etiologies", "L’utérus trop petit", "unique", 2,
    "Hauteur utérine sous la courbe : quelle anomalie fœtale vérifier à l’échographie ?",
    ["Retard de croissance"],
    ["Doppler ombilical", "Erreur de terme à exclure"],
    "Anomalie",
    "Une erreur de terme donne le même tableau.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Retard de croissance", "Macrosomie", "Hydramnios", "Placenta accreta")))
C(Carte("v71-023-18", "023-02", "imagerie", "Cinq semaines après les règles", "unique", 3,
    "Sonde vaginale : quand voit-on pour la première fois une grossesse en place ?",
    ["5 SA"],
    ["Couronne trophoblastique", "Embryon vers 6 SA"],
    "Terme",
    "L’activité cardiaque apparaît vers 6 SA.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+5 SA", "2 SA", "12 SA", "9 SA")))
C(Carte("v71-023-19", "023-02", "seuils", "Utérus vide : normal ou non ?", "unique", 3,
    "Quelle valeur de l’hormone fait attendre une image utérine par voie vaginale ?",
    ["≈ 1 500 UI/L"],
    ["Suspicion de GEU", "Contrôle à 48 heures"],
    "Taux",
    "Une cinétique est refaite à 48 heures.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+≈ 1 500 UI/L", "≈ 50 UI/L", "≈ 200 UI/L", "≈ 25 UI/L")))
C(Carte("v71-023-20", "023-02", "seuils", "Deux dosages espacés", "unique", 2,
    "Grossesse débutante évolutive : quel délai pour multiplier l’hormone par deux ?",
    ["48 heures"],
    ["Cinétique", "Même laboratoire"],
    "Délai",
    "Une montée plus lente évoque une GEU ou une fausse couche.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+48 heures", "2 heures", "10 jours", "3 semaines")))
C(Carte("v71-023-21", "023-18", "sante-publique", "Au-delà des seuls examens prénatals", "unique", 2,
    "Assurance maternité : à partir de quand une angine est-elle aussi couverte à 100 % ?",
    ["Sixième mois"],
    ["Jusqu’à 12 jours après l’accouchement", "Tous les frais"],
    "Date",
    "La couverture se prolonge après la naissance.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+Sixième mois", "Premier trimestre", "Huitième mois", "Deuxième échographie")))
C(Carte("v71-023-22", "023-18", "sante-publique", "Protégée par le Code du travail", "unique", 2,
    "Salariée renvoyée quinze jours après avoir annoncé sa grossesse : quelle conséquence ?",
    ["La rupture est nulle"],
    ["Certificat à envoyer", "Protection après le congé"],
    "Conséquence",
    "La protection se prolonge après le congé maternité.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+La rupture est nulle", "La rupture est différée", "Une amende seule", "Un préavis doublé")))
C(Carte("v71-023-23", "023-11", "sante-publique", "Rentrer accompagnée", "unique", 2,
    "Quel service de retour à domicile existe aussi pour l’insuffisance cardiaque ?",
    ["PRADO"],
    ["Sage-femme libérale", "Proposé avant la sortie"],
    "Service",
    "Il existe aussi pour l’insuffisance cardiaque.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+PRADO", "SAMU", "PMI", "HAD")))
C(Carte("v71-023-24", "023-18", "sante-publique", "Deux temps qui s’ajoutent", "unique", 2,
    "Arrivée d’un enfant unique : de quelle absence rémunérée dispose le second parent ?",
    ["25 jours, plus 3 de naissance"],
    ["Début obligatoire", "Fractionnable"],
    "Durée",
    "Une partie en est obligatoire.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+25 jours, plus 3 de naissance", "11 jours ouvrables, week-ends exclus", "10 semaines", "6 mois plus 1 jour")))
C(Carte("v71-023-25", "023-10", "seuils", "Quatre fois le mois", "unique", 2,
    "Sept mois de grossesse révolus : quelle hauteur utérine moyenne ?",
    ["28 cm"],
    ["Mètre ruban, du pubis au fond", "Quatre centimètres par mois"],
    "Hauteur",
    "La règle : le nombre de mois multiplié par quatre, jusqu’au septième.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+28 cm", "20 cm", "24 cm", "34 cm")))
C(Carte("v71-023-26", "023-06", "seuils", "Une date pour la caisse", "unique", 1,
    "Fin du troisième mois de grossesse : quel terme en semaines d’aménorrhée retient la caisse ?",
    ["14 SA"],
    ["Ouverture des droits", "Date limite administrative"],
    "Terme",
    "C’est la date limite pour la déclaration.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+14 SA", "10 SA", "18 SA", "22 SA")))
C(Carte("v71-023-27", "023-06", "prises-en-charge", "Deux destinataires", "unique", 1,
    "À qui transmettre l’imprimé signé qui annonce la grossesse ?",
    ["Assurance maladie et CAF"],
    ["Droits et prestations", "Télétransmission possible"],
    "Destinataires",
    "La déclaration en ligne prévient les deux organismes.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+Assurance maladie et CAF", "Mairie et préfecture", "ARS et Ordre des sages-femmes", "Maternité et PMI")))
C(Carte("v71-023-28", "023-06", "prises-en-charge", "Un temps pour parler", "unique", 2,
    "Entretien prénatal précoce : quand débute la période conseillée ?",
    ["4e mois"],
    ["Obligatoire depuis 2020", "Besoins du couple"],
    "Moment",
    "Il repère vulnérabilités, violences et besoins du couple.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+4e mois", "2e mois", "7e mois", "9e mois")))
C(Carte("v71-023-29", "023-06", "prises-en-charge", "La première visite", "unique", 1,
    "Quelle consultation ouvre les droits à l’assurance maternité ?",
    ["Premier examen prénatal"],
    ["Avant 14 SA", "Imprimé signé"],
    "Consultation",
    "Il comporte l’examen clinique et les sérologies obligatoires.",
    ("Assurance maladie · Grossesse et maternité", "https://www.ameli.fr"), saisie=unique("+Premier examen prénatal", "Entretien prénatal précoce", "Consultation d’anesthésie", "Échographie morphologique")))
C(Carte("v71-023-30", "023-13", "prises-en-charge", "Un feu derrière le sternum", "unique", 1,
    "Reflux de la femme enceinte : quelles premières mesures ?",
    ["Antiacides et fractionnement"],
    ["Petits repas répétés", "Dormir le buste surélevé"],
    "Mesures",
    "Un IPP est possible si ces mesures échouent.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Antiacides et fractionnement", "Misoprostol et jeûne", "Ibuprofène et repos au lit", "Régime sans sel et diurétique")))
C(Carte("v71-023-31", "023-13", "signes", "Le temps des haut-le-cœur", "unique", 1,
    "Vomissements gravidiques banals : à quelle période culminent-ils ?",
    ["Premier trimestre"],
    ["Parallèles à l’hCG", "Cèdent vers 14 SA"],
    "Période",
    "Après 16 SA, des vomissements doivent faire chercher une autre cause.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Premier trimestre", "Deuxième trimestre", "Troisième trimestre", "Suites de couches")))
C(Carte("v71-023-32", "023-13", "signes", "Des varices sous pression", "unique", 1,
    "Femme enceinte : à quelle période l’insuffisance veineuse gêne-t-elle le plus ?",
    ["Fin de grossesse"],
    ["Utérus qui comprime la veine cave", "Contention utile"],
    "Période",
    "L’utérus comprime les veines et la progestérone les relâche.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Fin de grossesse", "Semaine de l’implantation", "Deuxième mois", "Un an après l’accouchement")))
C(Carte("v71-023-33", "023-13", "complications", "Un seul mollet gonfle", "unique", 1,
    "Œdème d’une seule jambe chez une femme enceinte : quelle urgence écarter ?",
    ["Thrombose veineuse profonde"],
    ["Écho-Doppler", "Héparine si confirmée"],
    "Urgence",
    "La jambe gauche est la plus souvent atteinte.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Thrombose veineuse profonde", "Insuffisance veineuse banale", "Rupture de kyste poplité", "Crampe nocturne")))
C(Carte("v71-023-34", "023-09", "sante-publique", "Une signature avant le diagnostic", "unique", 1,
    "Amniocentèse décidée après un risque élevé : quel document la femme doit-elle remettre ?",
    ["Un consentement écrit"],
    ["Information préalable tracée", "Conservé avec le résultat"],
    "Document",
    "L’information préalable est elle aussi tracée au dossier.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+Un consentement écrit", "Un accord du conjoint", "Une ordonnance du généraliste", "Un certificat de mariage")))
C(Carte("v71-023-35", "023-15", "biologie", "Des démangeaisons qui inquiètent l’obstétricien", "unique", 1,
    "Paumes et plantes qui grattent la nuit à 33 SA, peau saine : quel dosage ?",
    ["Acides biliaires"],
    ["Plus de 10 µmol/L", "Risque fœtal au-delà de 100"],
    "Dosage",
    "Le risque fœtal augmente au-delà de 100 µmol/L.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Acides biliaires", "Ferritine", "Cortisol", "IgE totales")))
C(Carte("v71-023-36", "023-01", "seuils", "Le premier hémogramme", "unique", 1,
    "Hémogramme à 9 SA : au-dessous de quelle valeur parle-t-on d’anémie ?",
    ["11 g/dL"],
    ["OMS", "Fer et folates"],
    "Valeur",
    "Le même seuil vaut au troisième trimestre.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+11 g/dL", "8 g/dL", "9 g/dL", "13 g/dL")))
C(Carte("v71-023-37", "023-01", "seuils", "Le sang se dilue", "unique", 3,
    "Hémodilution maximale de la grossesse : sous quelle hémoglobine y parle-t-on d’anémie ?",
    ["< 10,5 g/dL"],
    ["Entre 14 et 28 SA", "Volume plasmatique augmenté"],
    "Seuil",
    "Le volume plasmatique augmente plus que la masse globulaire.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+< 10,5 g/dL", "< 12,5 g/dL", "< 8,5 g/dL", "< 13 g/dL")))
C(Carte("v71-023-38", "023-08", "prises-en-charge", "La preuve", "unique", 1,
    "DPNI positif : quel examen confirme avant toute décision ?",
    ["Caryotype fœtal"],
    ["Amniocentèse ou choriocentèse", "Couple informé"],
    "Examen",
    "Le DPNI reste un test de dépistage.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+Caryotype fœtal", "Deuxième DPNI", "Échographie mensuelle", "Dosage de l’AFP")))
C(Carte("v71-023-39", "023-08", "seuils", "Sans attendre les marqueurs", "unique", 2,
    "Nuque épaisse à 12 SA : dès quelle mesure proposer d’emblée un prélèvement ?",
    ["≥ 3,5 mm"],
    ["Cardiopathie aussi recherchée", "Coupe sagittale stricte"],
    "Mesure",
    "Avec un caryotype normal, on surveille surtout le cœur.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+≥ 3,5 mm", "≥ 1 mm", "≥ 2 mm", "≥ 8 mm")))
C(Carte("v71-023-40", "023-08", "prises-en-charge", "Un résultat rassurant", "unique", 1,
    "Risque combiné inférieur à 1/1 000 : quelle suite ?",
    ["Suivi habituel"],
    ["Échographie morphologique à 22 SA", "Risque faible, non nul"],
    "Suite",
    "Entre 1/51 et 1/1 000, un DPNI est proposé.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+Suivi habituel", "DPNI remboursé", "Amniocentèse", "Dépistage répété à 22 SA")))
C(Carte("v71-023-41", "023-08", "seuils", "Ni trop petit ni trop grand", "unique", 3,
    "Mesure valide de la nuque : quelle taille doit avoir l’embryon ?",
    ["45 à 84 mm"],
    ["11 à 13 SA et 6 jours", "Calcul du terme"],
    "Longueur",
    "En dehors de cet intervalle, le calcul du risque n’est pas validé.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+45 à 84 mm", "10 à 30 mm", "90 à 120 mm", "150 à 200 mm")))
C(Carte("v71-023-42", "023-08", "biologie", "Deux protéines du placenta", "unique", 1,
    "Prise de sang du premier trimestre pour la trisomie 21 : que dose-t-on ?",
    ["PAPP-A et β-hCG libre"],
    ["Combinés à l’âge et à la nuque", "Entre 11 et 13 SA"],
    "Marqueurs",
    "Le laboratoire doit recevoir le compte rendu d’échographie.",
    ("HAS 2017 · Dépistage de la trisomie 21 par ADN libre circulant", "https://www.has-sante.fr"), saisie=unique("+PAPP-A et β-hCG libre", "AFP et œstriol", "Inhibine et LH", "Prolactine et progestérone")))
C(Carte("v71-023-43", "023-07", "biologie", "Une carte à refaire", "unique", 1,
    "Enceinte sans carte transfusionnelle : que déterminer deux fois ?",
    ["Groupe sanguin"],
    ["ABO, RH et Kell", "RAI associée"],
    "Détermination",
    "Il décide de la prévention par anti-D.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Groupe sanguin", "Groupe HLA", "Groupe tissulaire", "Groupe plaquettaire")))
C(Carte("v71-023-44", "023-07", "biologie", "Injecter seulement si besoin", "unique", 2,
    "Mère Rhésus négatif : quel test sur son sang renseigne sur l’enfant à naître ?",
    ["Génotypage RHD fœtal"],
    ["ADN circulant", "Dès 11 SA"],
    "Test",
    "Si l’enfant est Rhésus négatif, la prévention devient inutile.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Génotypage RHD fœtal", "Test de Kleihauer", "Test de Coombs direct", "Électrophorèse de l’hémoglobine")))
C(Carte("v71-023-45", "023-07", "prises-en-charge", "Compter les globules rouges", "unique", 2,
    "Dépister l’anémie de la grossesse : à quel mois la numération obligatoire ?",
    ["6e mois"],
    ["Quatrième examen prénatal", "RAI répétée aussi"],
    "Mois",
    "Une ferritine et une NFS sont souvent faites dès le début de grossesse.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+6e mois", "1er mois", "3e mois", "9e mois")))
C(Carte("v71-023-46", "023-07", "prises-en-charge", "Une bandelette par mois", "unique", 1,
    "Pré-éclampsie et diabète, flacon à chaque visite : quelles substances urinaires ?",
    ["Protéines et glucose"],
    ["Pré-éclampsie et diabète", "Flacon à chaque visite"],
    "Substances",
    "Une croix de protéines fait mesurer le rapport protéines sur créatinine.",
    ("HAS 2016 · Suivi et orientation des femmes enceintes selon les situations à risque", "https://www.has-sante.fr"), saisie=unique("+Protéines et glucose", "Nitrites et pH", "Corps cétoniques et sang", "Densité et bilirubine")))
