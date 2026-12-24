"""Item 9 · Introduction à l’éthique médicale."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

COLL = ("Collège des enseignants de médecine légale et de santé publique · Item 9, éthique médicale", "https://www.uness.fr")
CSP = ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr")
CCIV = ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr")
ABM = ("Agence de la biomédecine · Don d’organes, DPN, DPI, génétique", "https://www.agence-biomedecine.fr")
DEONTO = ("Conseil national de l’Ordre des médecins · Code de déontologie médicale", "https://www.conseil-national.medecin.fr")
HAS = ("HAS · Directives anticipées, personne de confiance ; sédation profonde et continue (2018-2020)", "https://www.has-sante.fr")

LOT = Lot(items=[9], theme={9: "prevention"}, icone={9: "ethics"}, etiquette={9: "Éthique"})
C = LOT.cartes.append

C(Carte("ethi-def", "9-01", "methodologie", "Définition de l’éthique", "single", 1,
    "Quelle définition correspond à l’éthique ?",
    ["Réflexion sur les valeurs qui guident l’action"],
    ["Questionnement", "Pas une loi"],
    "Éthique",
    "L’éthique est une réflexion critique sur les valeurs et les finalités qui orientent l’action, face à une situation où plusieurs valeurs entrent en conflit. Elle questionne, elle n’impose pas : à distinguer de la morale (normes du bien et du mal admises), du droit (règles imposées et sanctionnées) et de la déontologie (devoirs d’une profession).",
    COLL, saisie=unique("+Réflexion sur les valeurs qui guident l’action", "Ensemble des devoirs d’une profession", "Règles imposées par la loi et sanctionnées", "Avis rendu par le CCNE")))
C(Carte("ethi-bioeth", "9-02", "sante-publique", "Bioéthique", "truefalse", 2,
    "Bioéthique en France : vrai ou faux ?",
    ["Éthique appliquée au vivant, lois de bioéthique révisées, CCNE consultatif"],
    ["Lois de 1994", "CCNE 1983"],
    "Bioéthique",
    "La bioéthique est l’éthique appliquée aux questions posées par les progrès de la biologie et de la médecine. En France : lois de bioéthique de 1994, révisées en 2004, 2011 et 2021 ; Comité consultatif national d’éthique (CCNE, créé en 1983) qui rend des avis non contraignants ; espaces de réflexion éthique régionaux ; Agence de la biomédecine pour l’encadrement.",
    COLL, saisie=vrai_faux("V Les lois de bioéthique sont révisées périodiquement | Les lois de bioéthique sont figées depuis leur adoption", "F Les avis du CCNE s’imposent aux médecins | Les avis du CCNE sont consultatifs", "V La première loi de bioéthique date de 1994 | La première loi de bioéthique date de 2014", "V Le CCNE a été créé en 1983 | Le CCNE a été créé en 2004")))
C(Carte("ethi-deonto", "9-03", "methodologie", "Déontologie médicale", "single", 1,
    "Qu’est-ce que la déontologie médicale ?",
    ["Devoirs des médecins, codifiés dans le CSP"],
    ["Instance", "Sanction disciplinaire"],
    "Déontologie",
    "La déontologie est l’ensemble des devoirs propres à une profession. Le code de déontologie médicale est rédigé par le Conseil national de l’Ordre des médecins et intégré au code de la santé publique (articles R.4127-1 et suivants) ; son non-respect expose à une sanction disciplinaire devant la chambre disciplinaire de l’Ordre.",
    DEONTO, saisie=unique("+Devoirs des médecins, codifiés dans le CSP", "Réflexion libre sur les valeurs", "Avis du CCNE", "Charte facultative de bonnes pratiques")))
C(Carte("ethi-principes", "9-04", "methodologie", "Quatre principes de l’éthique médicale", "match", 1,
    "Associe chaque principe de Beauchamp et Childress à sa définition.",
    ["Autonomie, bienfaisance, non-malfaisance, justice"],
    ["Principisme", "Quatre principes"],
    "Principes",
    "Les quatre principes de Beauchamp et Childress : respect de l’autonomie (décision libre et éclairée du patient), bienfaisance (agir pour le bien du patient), non-malfaisance (ne pas nuire, primum non nocere), justice (répartition équitable des soins et des ressources). Ils peuvent entrer en conflit : l’éthique consiste à les arbitrer au cas par cas.",
    COLL, saisie=appariement(("Autonomie", "Décision libre et éclairée du patient"), ("Bienfaisance", "Agir pour le bien du patient"), ("Non-malfaisance", "Ne pas nuire"), ("Justice", "Répartition équitable des ressources"))))
C(Carte("ethi-autonomie", "9-05", "prises-en-charge", "Consentement libre et éclairé", "multi", 1,
    "Conditions d’un consentement valable aux soins ?",
    ["Libre, éclairé, préalable, révocable à tout moment"],
    ["Loi 2002", "Loyale, claire, appropriée"],
    "Consentement",
    "Aucun acte ni traitement ne peut être pratiqué sans le consentement libre et éclairé de la personne, qui peut le retirer à tout moment (article L.1111-4 du CSP). Le consentement suppose une information préalable loyale, claire et appropriée. Il n’est pas obligatoirement écrit (l’écrit n’est exigé que dans des cas prévus par la loi : recherche, don entre vivants, génétique, DPN). L’urgence vitale avec impossibilité de consentir permet d’agir sans consentement.",
    CSP, saisie=multiple("+Libre", "+Éclairé par une information préalable", "+Révocable à tout moment", "Écrit et signé", "Définitif une fois donné", "Recueilli par l’infirmière")))
C(Carte("ethi-info", "9-06", "prises-en-charge", "Devoir d’information", "truefalse", 2,
    "Information du patient : vrai ou faux ?",
    ["Preuve à la charge du médecin, par tout moyen ; respecter le refus de savoir"],
    ["Article L.1111-2", "Entretien individuel"],
    "Information",
    "Toute personne a le droit d’être informée sur son état de santé, les investigations, traitements, leurs risques fréquents ou graves normalement prévisibles et les alternatives, au cours d’un entretien individuel. En cas de litige, la preuve de l’information incombe au professionnel ; elle peut être apportée par tout moyen (pas forcément un écrit). Seules l’urgence et l’impossibilité d’informer dispensent de l’information. La volonté du patient d’être tenu dans l’ignorance d’un diagnostic est respectée, sauf risque de transmission à des tiers.",
    CSP, saisie=vrai_faux("V La preuve de l’information incombe au médecin | La preuve de l’information incombe au patient", "F Seul un document écrit signé prouve l’information | La preuve de l’information peut être apportée par tout moyen", "V Le patient peut refuser de connaître un diagnostic | Le patient ne peut pas refuser de connaître un diagnostic", "F Les risques exceptionnels graves n’ont pas à être donnés | Les risques graves, même exceptionnels, doivent être donnés")))
C(Carte("ethi-refus", "9-07", "prises-en-charge", "Refus de soins", "order", 2,
    "Classe la conduite face au refus d’un traitement vital.",
    ["Informer des conséquences, délai de réflexion, réitération, tracer au dossier, poursuivre les soins"],
    ["Patient majeur capable", "Respect du refus"],
    "Refus",
    "Le médecin respecte la volonté de la personne après l’avoir informée des conséquences de ses choix et de leur gravité. Si le refus met sa vie en danger, la personne doit réitérer sa décision dans un délai raisonnable ; le médecin peut faire appel à un autre membre du corps médical. Tout est inscrit au dossier médical. Le médecin assure la continuité des soins, notamment les soins palliatifs. Le mineur ou le majeur sous tutelle : si le refus des représentants légaux risque d’entraîner des conséquences graves, le médecin délivre les soins indispensables.",
    CSP, saisie=ordre("Informer des conséquences du refus", "Laisser un délai de réflexion", "Recueillir la réitération du refus", "Tracer la décision dans le dossier", "Poursuivre les soins, dont palliatifs")))
C(Carte("ethi-confiance", "9-08", "prises-en-charge", "Personne de confiance", "truefalse", 1,
    "Rôle de la personne de confiance : vrai ou faux ?",
    ["Désignée par écrit, révocable, avis consultatif prioritaire"],
    ["Loi 2002", "Majeur"],
    "Personne de confiance",
    "Tout majeur peut désigner par écrit (cosigné par la personne désignée) une personne de confiance : parent, proche ou médecin traitant, révocable à tout moment. Elle accompagne le patient dans ses démarches et, s’il ne peut plus s’exprimer, est consultée en priorité : son témoignage prévaut sur tout autre témoignage (famille, proches), mais elle ne décide pas à la place du patient. La désignation est proposée à chaque hospitalisation. Un majeur sous tutelle peut en désigner une avec l’autorisation du juge ou du conseil de famille.",
    CSP, saisie=vrai_faux("V Elle est désignée par écrit | Elle est désignée oralement", "F Elle décide à la place du patient inconscient | Elle est consultée mais ne décide pas à la place du patient", "V Son témoignage prévaut sur celui de la famille | Le témoignage de la famille prévaut sur le sien", "F La désignation est définitive | La désignation est révocable à tout moment")))
C(Carte("ethi-vulnerable", "9-09", "sante-publique", "Vulnérabilité", "multi", 2,
    "Situations de vulnérabilité au sens éthique ?",
    ["Altération des facultés, dépendance, précarité, minorité, privation de liberté"],
    ["Capacité réduite", "Protection renforcée"],
    "Vulnérabilité",
    "Une personne vulnérable est une personne dont la capacité à défendre ses intérêts ou à consentir est réduite, de façon durable ou transitoire : altération des facultés mentales ou corporelles, âge (mineur, grand âge), maladie, dépendance, précarité, privation de liberté (détenus), grossesse, situation d’urgence. La vulnérabilité appelle une protection renforcée (recherche, mesures de protection, signalement) sans supprimer l’autonomie résiduelle.",
    COLL, saisie=multiple("+Altération des facultés mentales", "+Détenu", "+Grande précarité sociale", "+Mineur", "Adulte en bonne santé informé", "Médecin en exercice")))
C(Carte("ethi-protection-principes", "9-10", "sante-publique", "Principes des mesures de protection", "match", 2,
    "Associe chaque principe des mesures de protection à sa définition.",
    ["Nécessité, subsidiarité, proportionnalité, individualisation"],
    ["Loi du 5 mars 2007", "Intérêt de la personne"],
    "Principes",
    "Loi du 5 mars 2007 : une mesure de protection n’est prononcée qu’en cas de nécessité (altération médicalement constatée des facultés empêchant l’expression de la volonté), de subsidiarité (aucune autre solution moins contraignante : mandat, habilitation familiale, règles du mariage), de proportionnalité et d’individualisation au degré d’altération. Elle vise la protection de la personne et de ses biens, dans son intérêt et en favorisant son autonomie ; elle est limitée dans le temps et révisée.",
    CCIV, saisie=appariement(("Nécessité", "Altération médicalement constatée des facultés"), ("Subsidiarité", "Pas d’autre solution moins contraignante"), ("Proportionnalité", "Mesure adaptée au degré d’altération"), ("Révision", "Mesure limitée dans le temps"))))
C(Carte("ethi-protection-mesures", "9-11", "prises-en-charge", "Trois mesures de protection", "match", 1,
    "Associe chaque mesure de protection à son principe.",
    ["Sauvegarde : temporaire ; curatelle : assistance ; tutelle : représentation"],
    ["Juge des contentieux de la protection", "Gradation"],
    "Mesures",
    "Sauvegarde de justice : mesure temporaire et rapide (un an renouvelable une fois), la personne conserve l’exercice de ses droits, ses actes peuvent être annulés ou réduits ; possible par simple déclaration médicale au procureur. Curatelle : la personne est assistée (conseillée et contrôlée) pour les actes importants. Tutelle : la personne est représentée de manière continue dans les actes de la vie civile. Durée de la curatelle et de la tutelle : 5 ans renouvelables (jusqu’à 10 ou 20 ans selon les cas).",
    CCIV, saisie=appariement(("Sauvegarde de justice", "Protection temporaire, droits conservés"), ("Curatelle", "Assistance pour les actes importants"), ("Tutelle", "Représentation continue"))))
C(Carte("ethi-protection-procedure", "9-12", "prises-en-charge", "Procédure d’ouverture d’une mesure", "multi", 3,
    "Procédure d’ouverture d’une curatelle ou tutelle : éléments exacts ?",
    ["Certificat d’un médecin inscrit sur la liste du procureur, juge des contentieux de la protection"],
    ["Certificat circonstancié", "Droit d’être entendu"],
    "Procédure",
    "Requête adressée au juge des contentieux de la protection (ex-juge des tutelles) par la personne, un proche ou le procureur, accompagnée obligatoirement d’un certificat médical circonstancié rédigé par un médecin inscrit sur la liste établie par le procureur de la République (le médecin traitant ne peut pas le rédiger seul, son avis peut être joint). Audition de la personne par le juge (sauf dispense médicale). Alternatives : mandat de protection future (la personne désigne elle-même, à l’avance, son mandataire) et habilitation familiale (un proche désigné par le juge). La sauvegarde de justice médicale se fait par déclaration au procureur.",
    CCIV, saisie=multiple("+Certificat d’un médecin inscrit sur la liste du procureur", "+Décision du juge des contentieux de la protection", "+Audition de la personne par le juge", "Certificat du médecin traitant suffisant", "Décision du directeur de l’hôpital", "Accord du préfet")))
C(Carte("ethi-ivg", "9-13", "prises-en-charge", "Cadre de l’IVG", "truefalse", 1,
    "IVG en France : vrai ou faux ?",
    ["Jusqu’à 16 SA, sans délai de réflexion, mineure sans autorisation parentale"],
    ["Loi 2022", "Constitution 2024"],
    "IVG",
    "IVG possible jusqu’à 14 semaines de grossesse, soit 16 semaines d’aménorrhée (loi du 2 mars 2022) ; méthode médicamenteuse jusqu’à 9 SA (en ville comme à l’hôpital). Le délai de réflexion de 7 jours a été supprimé en 2016 (celui de 2 jours après l’entretien psychosocial en 2022). Entretien psychosocial obligatoire seulement pour la mineure, qui peut se passer de l’autorisation parentale en étant accompagnée d’un majeur de son choix. Clause de conscience : le médecin peut refuser mais doit informer sans délai et orienter. Liberté garantie par la Constitution depuis mars 2024. Prise en charge à 100 %.",
    CSP, saisie=vrai_faux("V L’IVG est possible jusqu’à 14 semaines de grossesse | L’IVG n’est possible que jusqu’à 12 semaines de grossesse", "F Un délai de réflexion de 7 jours est obligatoire | Aucun délai de réflexion n’est obligatoire", "V Une mineure peut avorter sans autorisation parentale | Une mineure doit obtenir l’autorisation parentale", "F La clause de conscience dispense d’orienter la patiente | La clause de conscience impose d’orienter la patiente")))
C(Carte("ethi-img", "9-14", "prises-en-charge", "Interruption médicale de grossesse", "single", 2,
    "Condition légale d’une IMG pour motif fœtal ?",
    ["Attestation de deux médecins d’un CPDPN"],
    ["Sans limite de terme", "Forte probabilité"],
    "IMG",
    "L’interruption médicale de grossesse est possible à tout terme si la poursuite met en péril grave la santé de la femme, ou s’il existe une forte probabilité que l’enfant soit atteint d’une affection d’une particulière gravité reconnue incurable au moment du diagnostic. Pour un motif fœtal, deux médecins membres d’un centre pluridisciplinaire de diagnostic prénatal (CPDPN) attestent, après avis consultatif de l’équipe ; la décision appartient à la femme.",
    CSP, saisie=unique("+Attestation de deux médecins du CPDPN", "Accord du juge", "Terme inférieur à 22 SA révolues", "Accord du conjoint")))
C(Carte("ethi-dpn", "9-15", "prises-en-charge", "Diagnostic prénatal", "truefalse", 2,
    "Diagnostic prénatal : vrai ou faux ?",
    ["Information obligatoire, consentement écrit pour les examens biologiques"],
    ["CPDPN", "Dépistage proposé"],
    "DPN",
    "Le diagnostic prénatal regroupe les pratiques visant à détecter in utero une affection d’une particulière gravité. Toute femme enceinte reçoit une information loyale sur la possibilité de recourir à des examens de dépistage (échographie, marqueurs sériques, ADN fœtal libre) qui lui sont proposés et non imposés. Les examens biologiques (marqueurs, caryotype, ADN libre) exigent un consentement écrit. Les centres pluridisciplinaires de DPN (CPDPN), agréés par l’Agence de la biomédecine, encadrent les situations complexes.",
    ABM, saisie=vrai_faux("V Le consentement écrit est requis pour le caryotype fœtal | Le caryotype fœtal se passe de consentement", "F Le dépistage de la trisomie 21 est obligatoire | Le dépistage de la trisomie 21 est proposé, non obligatoire", "V Les CPDPN sont agréés par l’Agence de la biomédecine | Les CPDPN sont agréés par la HAS", "V Les examens de dépistage sont proposés à toute femme enceinte | Les examens de dépistage sont réservés aux femmes de plus de 38 ans")))
C(Carte("ethi-dpi", "9-16", "prises-en-charge", "Diagnostic préimplantatoire", "single", 3,
    "Indication légale du diagnostic préimplantatoire ?",
    ["Couple à forte probabilité de maladie grave"],
    ["Embryon in vitro", "Anomalie identifiée"],
    "DPI",
    "Le DPI, réalisé sur l’embryon obtenu par FIV, n’est autorisé qu’à titre exceptionnel, pour un couple ayant une forte probabilité de donner naissance à un enfant atteint d’une maladie génétique d’une particulière gravité, incurable au moment du diagnostic, l’anomalie ayant été préalablement identifiée chez un parent ou un ascendant. Attestation par un médecin d’un CPDPN, centres autorisés par l’Agence de la biomédecine. Le choix du sexe hors maladie liée au sexe est interdit.",
    ABM, saisie=unique("+Risque élevé de maladie grave", "Choix du sexe de l’enfant", "Couple en FIV qui en fait la demande", "Recherche de caractères physiques")))
C(Carte("ethi-fin-vie", "9-17", "prises-en-charge", "Droits en fin de vie", "multi", 1,
    "Droits du patient en fin de vie selon la loi Claeys-Leonetti ?",
    ["Refus de l’obstination déraisonnable, soulagement, sédation profonde et continue, directives anticipées"],
    ["Loi de 2016", "Pas d’euthanasie"],
    "Fin de vie",
    "La loi Claeys-Leonetti (2 février 2016) garantit : le droit à une fin de vie digne et apaisée, le refus de l’obstination déraisonnable, le droit au soulagement de la douleur même si le traitement peut abréger la vie (double effet), le droit à une sédation profonde et continue jusqu’au décès dans des conditions définies, des directives anticipées contraignantes. Elle n’autorise ni l’euthanasie active ni l’assistance au suicide (débat législatif sur l’aide à mourir en cours depuis 2025 : vérifier le texte en vigueur).",
    CSP, saisie=multiple("+Refuser l’obstination déraisonnable", "+Être soulagé même au risque d’abréger la vie", "+Sédation profonde et continue dans certains cas", "+Rédiger des directives anticipées", "Euthanasie active sur demande", "Assistance au suicide par le médecin")))
C(Carte("ethi-obstination", "9-18", "prises-en-charge", "Obstination déraisonnable", "multi", 2,
    "Critères d’obstination déraisonnable selon la loi ?",
    ["Traitements inutiles, disproportionnés, seul maintien artificiel de la vie"],
    ["Loi Claeys-Leonetti", "LAT"],
    "Obstination",
    "Les actes ne doivent pas être poursuivis par une obstination déraisonnable lorsqu’ils apparaissent inutiles, disproportionnés ou n’ayant d’autre effet que le seul maintien artificiel de la vie : ils peuvent être limités ou arrêtés (LAT). La nutrition et l’hydratation artificielles sont des traitements. Le patient conscient décide lui-même ; hors d’état de s’exprimer, la décision médicale suit une procédure collégiale. Les soins de confort et palliatifs sont toujours poursuivis.",
    CSP, saisie=multiple("+Traitement inutile", "+Traitement disproportionné", "+Seul maintien artificiel de la vie", "Traitement coûteux", "Patient âgé de plus de 80 ans", "Demande de la famille")))
C(Carte("ethi-collegiale", "9-19", "prises-en-charge", "Procédure collégiale", "truefalse", 3,
    "Procédure collégiale de limitation des traitements : vrai ou faux ?",
    ["Médecin consultant sans lien hiérarchique ; le médecin en charge décide"],
    ["Patient hors d’état de s’exprimer", "Traçabilité"],
    "Procédure collégiale",
    "Pour un patient hors d’état de s’exprimer, la décision de limiter ou d’arrêter un traitement est prise par le médecin en charge du patient à l’issue d’une procédure collégiale : concertation avec l’équipe de soins et avis motivé d’au moins un médecin consultant sans lien hiérarchique. Elle tient compte des directives anticipées, à défaut du témoignage de la personne de confiance, à défaut de la famille ou des proches. La décision motivée est inscrite au dossier et la personne de confiance ou les proches en sont informés.",
    CSP, saisie=vrai_faux("V Un médecin consultant sans lien hiérarchique donne son avis | Un médecin de l’équipe sous la responsabilité du prescripteur donne l’avis consultant", "F La famille prend la décision finale | La décision finale revient au médecin en charge du patient", "V La décision est inscrite dans le dossier médical | La décision reste orale", "F Un vote à la majorité de l’équipe s’impose au médecin | Le médecin en charge prend la décision après avis de l’équipe")))
C(Carte("ethi-directives", "9-20", "prises-en-charge", "Directives anticipées", "truefalse", 2,
    "Directives anticipées : vrai ou faux ?",
    ["Écrites, sans limite de durée, révocables, contraignantes sauf exceptions"],
    ["Loi 2016", "Urgence vitale"],
    "Directives",
    "Tout majeur peut rédiger des directives anticipées (écrites, datées, signées ; modèle HAS facultatif), valables sans limite de durée depuis 2016, révisables et révocables à tout moment. Elles s’imposent au médecin, sauf en cas d’urgence vitale le temps d’évaluer la situation, ou lorsqu’elles apparaissent manifestement inappropriées ou non conformes à la situation médicale (refus décidé à l’issue d’une procédure collégiale et tracé). Ancienne règle : validité de 3 ans et simple valeur indicative (loi Leonetti 2005).",
    HAS, saisie=vrai_faux("V Elles n’ont plus de durée de validité", "F Elles sont valables 3 ans", "V Elles s’imposent au médecin sauf exceptions | Elles sont seulement indicatives pour le médecin", "V Elles peuvent être révoquées à tout moment | Elles sont définitives une fois rédigées")))
C(Carte("ethi-recherche", "9-21", "methodologie", "Textes fondateurs de la recherche", "match", 2,
    "Associe chaque texte à son apport en éthique de la recherche.",
    ["Nuremberg : consentement ; Helsinki : comité d’éthique ; Belmont : trois principes"],
    ["1947", "1964"],
    "Textes",
    "Code de Nuremberg (1947, après le procès des médecins nazis) : consentement volontaire du sujet indispensable. Déclaration d’Helsinki (Association médicale mondiale, 1964, révisée) : primauté de l’intérêt de la personne sur celui de la science, évaluation par un comité d’éthique indépendant. Rapport Belmont (1979) : respect des personnes, bienfaisance, justice. Loi Huriet-Sérusclat (1988) en France, remplacée par la loi Jardé.",
    COLL, saisie=appariement(("Code de Nuremberg, 1947", "Consentement volontaire indispensable"), ("Déclaration d’Helsinki, 1964", "Avis d’un comité d’éthique indépendant"), ("Rapport Belmont, 1979", "Respect, bienfaisance, justice"), ("Loi Huriet-Sérusclat, 1988", "Première loi française sur la recherche"))))
C(Carte("ethi-riph", "9-22", "methodologie", "Recherches impliquant la personne humaine", "match", 3,
    "Associe chaque catégorie de RIPH (loi Jardé) à son exigence de consentement.",
    ["Catégorie 1 : écrit ; catégorie 2 : exprès ; catégorie 3 : non-opposition"],
    ["CPP", "ANSM"],
    "Loi Jardé",
    "Loi Jardé (2012, appliquée depuis 2016) : catégorie 1, recherche interventionnelle à risque (médicament) : consentement libre, éclairé et écrit, avis d’un comité de protection des personnes (CPP) tiré au sort et autorisation de l’ANSM ; catégorie 2, risques et contraintes minimes : consentement libre, éclairé et exprès, avis du CPP ; catégorie 3, non interventionnelle : information et non-opposition, avis du CPP. Assurance obligatoire du promoteur, gratuité, possibilité de se retirer à tout moment.",
    CSP, saisie=appariement(("Catégorie 1, interventionnelle à risque", "Consentement écrit, CPP et ANSM"), ("Catégorie 2, risques minimes", "Consentement exprès, avis du CPP"), ("Catégorie 3, non interventionnelle", "Non-opposition, avis du CPP"))))
C(Carte("ethi-don", "9-23", "sante-publique", "Principes du don d’organes", "multi", 1,
    "Principes du don d’organes en France ?",
    ["Consentement présumé, gratuité, anonymat, sécurité sanitaire"],
    ["Opposition exprimée de son vivant", "Agence de la biomédecine"],
    "Don",
    "Principes : consentement présumé (toute personne est donneuse sauf refus exprimé de son vivant, principalement par inscription au registre national des refus, ou par écrit ou oralement auprès d’un proche qui en témoigne) ; gratuité (aucune rémunération) ; anonymat entre donneur et receveur (sauf don entre vivants) ; interdiction de la publicité au profit d’une personne ; sécurité sanitaire. L’Agence de la biomédecine gère la liste nationale d’attente et la répartition.",
    ABM, saisie=multiple("+Consentement présumé", "+Gratuité", "+Anonymat", "+Registre national des refus", "Accord de la famille", "Rémunération du donneur")))
C(Carte("ethi-don-decede", "9-24", "prises-en-charge", "Prélèvement sur personne décédée", "multi", 3,
    "Constat de mort encéphalique chez un patient ventilé : critères requis ?",
    ["Coma aréactif, absence de réflexes du tronc, apnée, deux EEG ou angiographie"],
    ["Maastricht III", "Procès-verbal"],
    "Mort encéphalique",
    "Constat de mort encéphalique : absence totale de conscience et d’activité motrice spontanée, abolition de tous les réflexes du tronc cérébral, absence de ventilation spontanée (épreuve d’hypercapnie), confirmés chez le patient ventilé par deux EEG nuls et aréactifs à 4 heures d’intervalle ou une angiographie (ou angioscanner) montrant l’arrêt de la circulation encéphalique. Procès-verbal signé par deux médecins indépendants de l’équipe de greffe. Prélèvement aussi possible après arrêt circulatoire, dont Maastricht III (après limitation des thérapeutiques). L’équipe recherche une opposition auprès des proches et consulte le registre.",
    ABM, saisie=multiple("+Abolition des réflexes du tronc cérébral", "+Absence de ventilation spontanée", "+Deux EEG nuls ou angiographie", "Accord de l’équipe de greffe", "Un EEG suffit", "Pupilles réactives")))
C(Carte("ethi-don-vivant", "9-25", "prises-en-charge", "Don entre vivants", "truefalse", 3,
    "Don d’organe entre vivants : vrai ou faux ?",
    ["Consentement devant le président du tribunal judiciaire, comité d’experts, dons croisés"],
    ["Rein", "Lien affectif"],
    "Donneur vivant",
    "Le donneur vivant (surtout rein, lobe hépatique) est un proche : famille, conjoint, ou toute personne justifiant d’un lien affectif étroit et stable depuis au moins 2 ans ; les dons croisés entre deux paires incompatibles sont autorisés. Le donneur, majeur, exprime son consentement devant le président du tribunal judiciaire (ou un magistrat désigné), révocable à tout moment ; un comité d’experts autorise le prélèvement (sauf père ou mère en dehors de l’urgence, où l’avis est requis selon les cas). Pas de prélèvement chez un mineur ou un majeur protégé, sauf moelle osseuse dans des cas encadrés.",
    ABM, saisie=vrai_faux("V Le consentement s’exprime devant le président du tribunal judiciaire | Le consentement s’exprime devant le médecin préleveur", "V Les dons croisés sont autorisés | Les dons croisés sont interdits", "F Un ami rencontré il y a 6 mois peut donner un rein | Une personne avec un lien affectif d’au moins 2 ans peut donner un rein", "F Le consentement est irrévocable une fois exprimé | Le consentement est révocable à tout moment")))
C(Carte("ethi-corps", "9-26", "sante-publique", "Éléments et produits du corps humain", "sort", 2,
    "Range chaque élément du corps humain selon le régime du don.",
    ["Gratuité et anonymat pour tous ; non-patrimonialité du corps"],
    ["Code civil", "Sang, gamètes"],
    "Corps humain",
    "Le corps humain, ses éléments et ses produits ne peuvent faire l’objet d’un droit patrimonial (article 16-1 du code civil) : gratuité, anonymat et consentement s’appliquent au don de sang, de moelle, de tissus, de gamètes, de lait. Depuis la loi de bioéthique de 2021, les enfants nés d’un don de gamètes peuvent accéder à leur majorité à l’identité du donneur, qui doit y consentir avant le don. Le lait maternel et le sang placentaire sont aussi donnés gratuitement. Cheveux, ongles, dents peuvent être cédés sans être soumis au régime des organes.",
    COLL, saisie=tri("Don gratuit et encadré", "Hors régime du don", a=["Sang", "Gamètes", "Moelle osseuse", "Lait maternel"], b=["Cheveux", "Ongles"])))
C(Carte("ethi-genetique", "9-27", "prises-en-charge", "Tests génétiques", "truefalse", 2,
    "Examen des caractéristiques génétiques : vrai ou faux ?",
    ["Consentement écrit, information de la parentèle, interdiction de discrimination"],
    ["Loi de bioéthique", "Assurance"],
    "Génétique",
    "L’examen des caractéristiques génétiques n’est fait qu’à des fins médicales ou de recherche scientifique (ou judiciaires), après consentement écrit et information préalable, avec rendu du résultat par le médecin prescripteur au cours d’une consultation. En cas d’anomalie grave pouvant faire l’objet de prévention ou de soins chez des apparentés, le patient a l’obligation d’informer sa parentèle (lui-même ou via le médecin, sans révéler de nom). Interdiction de toute discrimination fondée sur les caractéristiques génétiques (assurance, emploi). Tests en accès libre hors cadre médical interdits en France.",
    ABM, saisie=vrai_faux("V Un consentement écrit est requis | Un consentement oral suffit", "V Le patient doit informer sa parentèle en cas d’anomalie grave | Le patient n’a pas d’obligation envers sa parentèle", "F Un assureur peut demander un test génétique | Un assureur ne peut pas demander un test génétique", "F Un test génétique en accès libre sur internet est légal en France | Un test génétique en accès libre sur internet est illégal en France")))


# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ethi-def": "edn-009-01-v58",
    "ethi-bioeth": "edn-009-02-v58",
    "ethi-deonto": "lot-009-03",
    "ethi-principes": "lot-009-04",
    "ethi-autonomie": "lot-009-05",
    "ethi-info": "lot-009-06",
    "ethi-refus": "lot-009-07",
    "ethi-confiance": "lot-009-08",
    "ethi-protection-principes": "lot-009-10",
    "ethi-protection-mesures": "lot-009-11",
    "ethi-protection-procedure": "lot-009-12",
    "ethi-ivg": "lot-009-13",
    "ethi-img": "lot-009-14",
    "ethi-dpn": "lot-009-15",
    "ethi-dpi": "lot-009-16",
    "ethi-fin-vie": "lot-009-17",
    "ethi-obstination": "lot-009-18",
    "ethi-collegiale": "lot-009-19",
    "ethi-directives": "lot-009-20",
    "ethi-recherche": "lot-009-21",
    "ethi-riph": "lot-009-22",
    "ethi-don": "lot-009-23",
    "ethi-don-decede": "lot-009-24",
    "ethi-don-vivant": "lot-009-25",
    "ethi-corps": "lot-009-26",
    "ethi-genetique": "lot-009-27"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ethi-w-info", "9-06", "sante-publique", "Information du patient", "single", 6,
    "Information du patient : à qui revient la preuve qu’elle a été délivrée ?",
    ["Au médecin"],
    ["Charge de la preuve", "Tout moyen", "Dossier"],
    "Responsabilité",
    "Loi du 4 mars 2002 : information claire, loyale, appropriée sur l’état de santé, les traitements et leurs risques ; orale avant tout ; la preuve incombe au professionnel (par tout moyen).",
    CSP, saisie=unique("+Au médecin", "Au patient", "À la famille", "Au directeur de l’établissement")))
C(Carte("ethi-w-refus", "9-07", "sante-publique", "Refus de soin", "single", 6,
    "Patient majeur capable refusant un traitement vital : conduite ?",
    ["Respecter après information répétée"],
    ["Délai de réflexion", "Traçabilité", "Autonomie"],
    "Autonomie",
    "Refus de soin d’un patient capable : informer des conséquences, réitérer, laisser un délai de réflexion, tracer dans le dossier, proposer d’autres soins ; respecter la décision (sauf urgence vitale chez un mineur ou incapable).",
    CSP, saisie=unique("+Respecter après information répétée", "Traiter sous contrainte", "Saisir le procureur", "Demander l’accord écrit de la famille proche")))
C(Carte("ethi-w-pdc", "9-08", "sante-publique", "Personne de confiance", "single", 6,
    "Personne de confiance : forme de la désignation ?",
    ["Par écrit, révocable"],
    ["Cosignée", "À tout moment", "Majeur"],
    "Modalité",
    "Personne de confiance : désignée par écrit (cosigné), révocable à tout moment ; accompagne le patient et est consultée en priorité s’il ne peut exprimer sa volonté ; son avis prime sur celui des proches.",
    CSP, saisie=unique("+Par écrit, révocable", "Orale, définitive", "Par le médecin", "Par décision du juge des tutelles")))
C(Carte("ethi-w-prot", "9-11", "sante-publique", "Mesures de protection", "single", 6,
    "Mesure de protection temporaire, d’urgence, sans incapacité ?",
    ["Sauvegarde de justice"],
    ["Provisoire", "Un an", "Juge"],
    "Mesure la plus légère",
    "Trois mesures : sauvegarde de justice (temporaire, la personne conserve ses droits), curatelle (assistance), tutelle (représentation) ; certificat d’un médecin inscrit sur la liste du procureur.",
    CCIV, saisie=unique("+Sauvegarde de justice", "Tutelle", "Curatelle renforcée", "Habilitation familiale générale")))
C(Carte("ethi-w-ivg", "9-13", "sante-publique", "Interruption volontaire de grossesse", "single", 6,
    "IVG en France : délai légal maximal ?",
    ["14 semaines de grossesse"],
    ["16 SA", "Aménorrhée", "Loi de 2022"],
    "Délai",
    "IVG : jusqu’à 14 semaines de grossesse (16 SA) depuis 2022 ; médicamenteuse jusqu’à 7 semaines de grossesse (9 SA) ; plus de délai de réflexion obligatoire ; clause de conscience spécifique.",
    CSP, saisie=unique("+14 semaines de grossesse", "10 semaines de grossesse", "12 semaines d’aménorrhée", "22 semaines d’aménorrhée")))
C(Carte("ethi-w-obst", "9-18", "sante-publique", "Obstination déraisonnable", "single", 6,
    "Limitation ou arrêt des traitements chez un patient hors d’état de s’exprimer : procédure ?",
    ["Procédure collégiale"],
    ["Consultant", "Équipe", "Directives anticipées"],
    "Décision",
    "Loi Claeys-Leonetti : refus de l’obstination déraisonnable (traitements inutiles, disproportionnés ou n’ayant d’autre effet que le maintien artificiel de la vie) ; décision médicale après procédure collégiale, directives anticipées, personne de confiance.",
    HAS, saisie=unique("+Procédure collégiale", "Décision sans concertation", "Accord du juge", "Vote de la famille")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("ethi-g-obs1", "009-18", "methodologie", "Fin de vie : directives anticipées", "single", 5,
    "Patient inconscient, décision de limitation : volonté à rechercher en premier ?",
    ["Directives anticipées"],
    ["Écrit", "Loi"],
    "Ordre",
    "Patient hors d’état de s’exprimer : le médecin recherche d’abord les directives anticipées (qui s’imposent sauf urgence ou si manifestement inappropriées), puis le témoignage de la personne de confiance, à défaut de la famille ou des proches ; décision après procédure collégiale.",
    CSP, saisie=unique("+Directives anticipées", "Avis du médecin traitant", "Décision de la famille", "Avis du comité d’éthique")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("ethi-e-ref1", "009-07", "sante-publique", "Refus : avis d’un confrère", "single", 4,
    "Refus d’un traitement vital : recours possible du médecin ?",
    ["Appel à un autre médecin"],
    ["Persuasion", "Délai", "Collégialité"],
    "Recours",
    "Face au refus d’un traitement vital, le médecin respecte la volonté de la personne après l’avoir informée des conséquences ; il peut faire appel à un autre membre du corps médical, et la décision est inscrite au dossier.",
    CSP, saisie=unique("+Appel à un autre médecin", "Saisine du préfet", "Sédation", "Signalement au procureur")))
C(Carte("ethi-e-ref2", "009-07", "sante-publique", "Refus parental grave", "single", 5,
    "Refus parental d’une transfusion vitale chez un enfant : conduite ?",
    ["Délivrer les soins indispensables"],
    ["Mineur", "Urgence", "Conséquences graves"],
    "Conduite",
    "Si le refus des représentants légaux risque d’entraîner des conséquences graves pour la santé du mineur, le médecin délivre les soins indispensables ; hors urgence, saisine du procureur pour une ordonnance de placement provisoire.",
    CSP, saisie=unique("+Délivrer les soins indispensables", "Respecter le refus", "Attendre 48 heures", "Transférer l’enfant")))
C(Carte("ethi-e-prot1", "009-11", "sante-publique", "Sauvegarde médicale : formalité", "single", 5,
    "Sauvegarde de justice médicale : formalité ?",
    ["Déclaration au procureur"],
    ["Urgence", "Médecin traitant", "Certificat"],
    "Démarche",
    "La sauvegarde de justice peut résulter d’une déclaration médicale au procureur de la République (médecin + avis d’un psychiatre en établissement) ; la curatelle et la tutelle exigent un certificat circonstancié d’un médecin inscrit sur la liste du procureur.",
    CCIV, saisie=unique("+Déclaration au procureur", "Jugement du tribunal", "Avis du conseil de famille", "Expertise judiciaire")))
C(Carte("ethi-e-prot2", "009-11", "sante-publique", "Curatelle et tutelle : certificat", "single", 5,
    "Demande de curatelle ou tutelle : certificat exigé ?",
    ["Médecin inscrit sur liste"],
    ["Procureur", "Circonstancié", "Juge des tutelles"],
    "Pièce",
    "La requête au juge des contentieux de la protection doit être accompagnée d’un certificat circonstancié rédigé par un médecin inscrit sur la liste établie par le procureur de la République.",
    CCIV, saisie=unique("+Médecin inscrit sur liste", "Médecin traitant", "Psychiatre hospitalier", "Médecin du travail")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ethi-b-fdv1", "009-17", "sante-publique", "Loi Claeys-Leonetti", "single", 4,
    "Loi Claeys-Leonetti : date ?",
    ["2 février 2016"],
    ["Fin de vie", "Sédation"],
    "Date",
    "La loi Claeys-Leonetti (2 février 2016) crée le droit à une sédation profonde et continue maintenue jusqu’au décès dans des conditions définies, rend les directives anticipées contraignantes et renforce la personne de confiance. Elle n’autorise ni l’euthanasie active ni l’assistance au suicide ; un débat législatif sur l’aide à mourir est en cours depuis 2025 : vérifier le texte en vigueur.",
    CSP, saisie=unique("+2 février 2016", "22 avril 2005 (loi Leonetti initiale)", "4 mars 2002 (loi Kouchner)", "9 juin 1999 (accès aux soins palliatifs)")))
C(Carte("ethi-b-fdv2", "009-17", "sante-publique", "Ce que la loi n’autorise pas", "truefalse", 5,
    "Loi Claeys-Leonetti : vrai ou faux ?",
    ["Sédation jusqu’au décès, pas d’euthanasie"],
    ["Fin de vie", "2016"],
    "Cadre",
    "La loi de 2016 autorise une sédation profonde et continue maintenue jusqu’au décès dans des conditions définies ; elle n’autorise ni l’euthanasie active ni l’assistance au suicide.",
    CSP, saisie=vrai_faux(
        "V Elle permet une sédation profonde et continue jusqu’au décès | Elle interdit la sédation profonde jusqu’au décès",
        "V Elle n’autorise pas l’euthanasie active | Elle autorise l’euthanasie active sur demande",
        "V Elle n’autorise pas l’assistance au suicide | Elle autorise l’assistance au suicide",
        "V Les directives anticipées s’imposent au médecin, sauf exceptions | Les directives anticipées restent indicatives")))
C(Carte("ethi-b-don1", "009-23", "sante-publique", "Consentement présumé", "single", 4,
    "Don d’organes après décès en France : principe ?",
    ["Consentement présumé"],
    ["Refus exprimé", "Registre"],
    "Principe",
    "Don d’organes : toute personne est donneuse sauf refus exprimé de son vivant (registre national des refus, écrit confié à un proche, ou oralement auprès d’un proche qui en témoigne). Principes : gratuité (aucune rémunération), anonymat entre donneur et receveur, interdiction de la publicité au profit d’une personne. L’Agence de la biomédecine gère la liste nationale d’attente et le registre.",
    ABM, saisie=unique("+Consentement présumé", "Consentement écrit du défunt requis", "Accord exprès de la famille", "Décision du médecin réanimateur")))
C(Carte("ethi-b-don2", "009-23", "sante-publique", "Refus oral", "single", 5,
    "Refus du don exprimé oralement de son vivant : valeur ?",
    ["Valable si un proche en témoigne"],
    ["Registre", "Témoignage"],
    "Forme",
    "Le refus peut être inscrit au registre national, écrit et confié à un proche, ou exprimé oralement auprès d’un proche qui en témoigne par écrit.",
    ABM, saisie=unique("+Valable si un proche en témoigne", "Sans valeur juridique en l’absence d’écrit", "Valable seulement chez le notaire", "Valable après accord du médecin traitant")))
C(Carte("ethi-b-info1", "009-06", "sante-publique", "Information du patient", "single", 4,
    "Loi du 4 mars 2002 : modalité de l’information du patient ?",
    ["Entretien individuel"],
    ["Oral", "Preuve"],
    "Forme",
    "Toute personne a le droit d’être informée sur son état de santé (loi du 4 mars 2002) : investigations, traitements, risques fréquents ou graves normalement prévisibles, alternatives ; au cours d’un entretien individuel ; seules l’urgence ou l’impossibilité d’informer dispensent de l’information ; la volonté d’être tenu dans l’ignorance est respectée, sauf risque de transmission à des tiers. Charge de la preuve au médecin.",
    CSP, saisie=unique("+Entretien individuel", "Courrier recommandé au patient", "Affichage dans la salle d’attente", "Remise d’un formulaire signé suffit")))
C(Carte("ethi-b-info2", "009-06", "sante-publique", "Dispense d’information", "multi", 5,
    "Situations dispensant le médecin d’informer ?",
    ["Urgence, impossibilité d’informer"],
    ["Exceptions", "Loi 2002"],
    "Exception",
    "Seules l’urgence ou l’impossibilité d’informer dispensent de l’information ; le refus de savoir est respecté sauf risque de transmission à des tiers.",
    CSP, saisie=multiple("+Urgence", "+Impossibilité d’informer", "Risque d’anxiété du patient", "Pronostic grave", "Demande de la famille")))
C(Carte("ethi-b-info3", "009-06", "sante-publique", "Refus de savoir", "single", 5,
    "Patient refusant de connaître son diagnostic : limite ?",
    ["Risque de transmission à des tiers"],
    ["Ignorance", "Volonté"],
    "Limite",
    "La volonté d’être tenu dans l’ignorance d’un diagnostic est respectée, sauf lorsque des tiers sont exposés à un risque de transmission.",
    CSP, saisie=unique("+Risque de transmission à des tiers", "Pronostic vital engagé à court terme", "Demande de la famille d’informer", "Coût élevé du traitement")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ethi-n-aut1", "009-05", "sante-publique", "Consentement écrit", "truefalse", 4,
    "Consentement aux soins : vrai ou faux ?",
    ["Vrai/Faux"],
    ["L.1111-4", "Libre et éclairé"],
    "Autonomie",
    "Aucun acte ni traitement ne peut être pratiqué sans le consentement libre et éclairé de la personne (article L.1111-4 du CSP), après une information appropriée. Il n’est pas obligatoirement écrit : l’écrit n’est exigé que dans des cas prévus par la loi (recherche, IVG, don d’organe…). L’urgence vitale avec impossibilité de consentir permet d’agir sans consentement.",
    CSP, saisie=vrai_faux("V Le consentement n’est pas obligatoirement écrit | Le consentement est écrit pour chaque acte", "V L’urgence vitale permet d’agir sans consentement | L’urgence vitale impose d’attendre le consentement", "V Le consentement peut être retiré à tout moment | Le consentement donné ne peut plus être retiré", "V L’information doit être appropriée | L’information peut être omise si l’acte est banal")))
C(Carte("ethi-n-aut2", "009-05", "sante-publique", "Écrit exigé", "single", 5,
    "Consentement écrit exigé par la loi : exemple ?",
    ["Recherche impliquant la personne"],
    ["Loi", "Exception"],
    "Exemple",
    "L’écrit n’est exigé que dans des cas prévus par la loi : recherche interventionnelle, IVG, assistance médicale à la procréation, don d’organe du vivant, diagnostic génétique.",
    CSP, saisie=unique("+Recherche impliquant la personne", "Prise de sang", "Radiographie", "Vaccination grippale")))
C(Carte("ethi-n-def1", "009-01", "sante-publique", "Éthique et morale", "single", 4,
    "Éthique : définition ?",
    ["Réflexion sur des valeurs en conflit"],
    ["Morale", "Finalités"],
    "Définition",
    "L’éthique est une réflexion critique face à une situation où plusieurs valeurs entrent en conflit, interrogeant les finalités qui orientent l’action ; à distinguer de la morale (normes du bien), du droit (règles imposées) et de la déontologie (devoirs d’une profession).",
    COLL, saisie=unique("+Réflexion sur des valeurs en conflit", "Ensemble de règles imposées par l’État", "Devoirs d’une profession", "Normes du bien d’une société")))
C(Carte("ethi-n-def2", "009-01", "sante-publique", "Déontologie", "single", 4,
    "Ensemble des devoirs d’une profession : terme ?",
    ["Déontologie"],
    ["Ordre", "Code"],
    "Terme",
    "La déontologie regroupe les devoirs d’une profession (Code de déontologie médicale) ; le droit fixe des règles imposées ; la morale énonce des normes du bien ; l’éthique est un questionnement.",
    DEONTO, saisie=unique("+Déontologie", "Éthique", "Morale", "Droit de la santé publique")))
C(Carte("ethi-n-def3", "009-01", "sante-publique", "Morale", "single", 5,
    "Normes du bien et du mal d’une société : terme ?",
    ["Morale"],
    ["Valeurs", "Culture"],
    "Terme",
    "La morale énonce des normes du bien ; l’éthique questionne quand ces normes ou valeurs entrent en conflit.",
    COLL, saisie=unique("+Morale", "Éthique", "Déontologie", "Droit")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ethi-m-pri1", "009-04", "sante-publique", "Principes de Beauchamp et Childress", "multiple", 4,
    "Quatre principes de l’éthique biomédicale ?",
    ["Autonomie", "Bienfaisance", "Non-malfaisance", "Justice"],
    ["Beauchamp", "Arbitrer"],
    "Principes",
    "Les quatre principes de Beauchamp et Childress : autonomie, bienfaisance, non-malfaisance (primum non nocere), justice. Ils peuvent entrer en conflit ; l’éthique consiste à les arbitrer au cas par cas.",
    COLL, saisie=multiple("+Autonomie", "+Bienfaisance", "+Non-malfaisance", "+Justice", "Rentabilité", "Obéissance")))
C(Carte("ethi-m-pri2", "009-04", "sante-publique", "Primum non nocere", "single", 4,
    "« Primum non nocere » : principe ?",
    ["Non-malfaisance"],
    ["Latin", "Nuire"],
    "Principe",
    "Primum non nocere correspond au principe de non-malfaisance.",
    COLL, saisie=unique("+Non-malfaisance", "Autonomie", "Justice", "Bienfaisance")))
C(Carte("deon-m-def1", "009-03", "sante-publique", "Code de déontologie", "truefalse", 4,
    "Déontologie médicale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ordre", "Devoirs"],
    "Notions",
    "La déontologie est l’ensemble des devoirs propres à une profession ; le code de déontologie médicale est rédigé par le Conseil national de l’Ordre des médecins, intégré au code de la santé publique (articles R.4127-1 et suivants) ; son non-respect expose à une sanction disciplinaire.",
    DEONTO, saisie=vrai_faux("V Le code est rédigé par l’Ordre des médecins | Le code est rédigé par l’Assurance maladie", "V Le code de déontologie est intégré au code de la santé publique | Le code de déontologie est intégré au code pénal", "V Son non-respect expose à une sanction disciplinaire | Son non-respect expose seulement à une amende fiscale")))
C(Carte("deon-m-def2", "009-03", "sante-publique", "Articles du code de déontologie", "single", 5,
    "Code de déontologie : articles du CSP ?",
    ["R.4127-1 et suivants"],
    ["Réglementaire", "Médecins"],
    "Références",
    "Le code de déontologie médicale figure aux articles R.4127-1 et suivants du code de la santé publique.",
    DEONTO, saisie=unique("+R.4127-1 et suivants", "L.1110-1 et suivants", "Article 223-6", "L.1142-1")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ethi-r-pc1", "009-08", "sante-publique", "Personne de confiance", "truefalse", 4,
    "Personne de confiance, rôle et désignation : vrai ou faux ?",
    ["Évaluer"],
    ["Désignation", "Tutelle"],
    "Droit",
    "Désignée par écrit, révocable ; proposée à chaque hospitalisation ; elle accompagne le patient dans ses démarches et assiste aux entretiens ; si le patient est hors d’état de s’exprimer, son témoignage prime sur celui des proches ; un majeur sous tutelle peut en désigner une avec l’autorisation du juge ou du conseil de famille ; elle peut être le médecin traitant.",
    CSP, saisie=vrai_faux("V Son avis prime sur celui des proches | Son avis compte autant que celui des proches", "V Majeur sous tutelle : avec autorisation du juge | Majeur sous tutelle : désignation interdite", "V Proposée à chaque hospitalisation | Proposée une fois dans la vie", "V Le médecin traitant peut être désigné | Le médecin traitant ne peut pas être désigné")))
C(Carte("ethi-r-ivg1", "009-13", "sante-publique", "IVG : cadre légal", "truefalse", 5,
    "IVG, mineure et clause de conscience : vrai ou faux ?",
    ["Évaluer"],
    ["Loi 2022", "Constitution"],
    "Cadre",
    "Liberté garantie par la Constitution depuis mars 2024 ; délai porté à 14 semaines de grossesse par la loi du 2 mars 2022, qui a supprimé le délai de 2 jours après l’entretien psychosocial ; entretien psychosocial obligatoire seulement pour la mineure, qui peut se passer de l’autorisation parentale en étant accompagnée d’un majeur de son choix ; clause de conscience : le médecin peut refuser mais doit informer sans délai et orienter.",
    COLL, saisie=vrai_faux("V Mineure : accompagnement par un majeur de son choix | Mineure : autorisation parentale exigée", "V Entretien psychosocial imposé à la mineure | Entretien psychosocial imposé à la majeure", "V Médecin objecteur : informer sans délai | Médecin objecteur : pas d’obligation d’informer", "V Liberté inscrite dans la Constitution en 2024 | Liberté inscrite dans la Constitution en 1975")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("ethi-t-bio1", "009-02", "methodologie", "Bioéthique", "truefalse", 3,
    "Bioéthique : CCNE, lois et Agence de la biomédecine ?",
    ["Évaluer"],
    ["Lois", "Biologie"],
    "Cadre",
    "Bioéthique : éthique appliquée aux progrès de la biologie et de la médecine ; lois de bioéthique 1994, 2004, 2011, 2021 ; le CCNE rend des avis non contraignants ; espaces de réflexion éthique régionaux ; Agence de la biomédecine pour l’encadrement.",
    COLL, saisie=vrai_faux("V Avis du CCNE non contraignants | Avis du CCNE contraignants", "V Dernière loi de bioéthique en 2021 | Dernière loi de bioéthique en 2004", "V Encadrement par l’Agence de la biomédecine | Encadrement par la HAS")))
C(Carte("ethi-t-prot1", "009-12", "prises-en-charge", "Certificat de mesure de protection", "single", 4,
    "Tutelle ou curatelle : qui rédige le certificat ?",
    ["Médecin inscrit sur la liste"],
    ["Procureur", "Circonstancié"],
    "Procédure",
    "La demande de tutelle ou de curatelle est accompagnée d’un certificat médical circonstancié rédigé par un médecin inscrit sur la liste établie par le procureur de la République ; le médecin traitant ne peut pas le rédiger seul mais son avis peut être joint. La sauvegarde de justice médicale se fait par déclaration au procureur.",
    CCIV, saisie=unique("+Médecin inscrit sur la liste", "Médecin traitant", "Juge des tutelles", "Psychiatre de secteur du patient concerné")))
C(Carte("ethi-t-prot2", "009-12", "prises-en-charge", "Sauvegarde de justice médicale", "single", 4,
    "Sauvegarde de justice médicale : démarche ?",
    ["Déclaration au procureur"],
    ["Certificat", "Temporaire"],
    "Procédure",
    "Sauvegarde de justice sur déclaration médicale : déclaration au procureur de la République, accompagnée de l’avis conforme d’un psychiatre si le patient est hospitalisé ; mesure temporaire.",
    CCIV, saisie=unique("+Déclaration au procureur", "Requête au maire", "Jugement en audience", "Avis du conseil de famille")))
C(Carte("ethi-t-don1", "009-24", "prises-en-charge", "Constat de mort encéphalique", "multiple", 5,
    "Mort encéphalique : confirmation paraclinique ?",
    ["Deux EEG aréactifs", "Angioscanner cérébral"],
    ["4 heures", "Circulation"],
    "Prélèvement d’organes",
    "Mort encéphalique : examen clinique puis confirmation par deux EEG nuls et aréactifs à 4 heures d’intervalle ou par une angiographie (angioscanner) montrant l’arrêt de la circulation encéphalique ; procès-verbal signé par deux médecins indépendants de l’équipe de greffe.",
    ABM, saisie=multiple("+Deux EEG aréactifs", "+Angioscanner cérébral", "IRM de diffusion", "Doppler carotidien", "Ponction lombaire")))
C(Carte("ethi-t-don2", "009-24", "prises-en-charge", "Don d’organes post mortem", "truefalse", 4,
    "Prélèvement d’organes post mortem : vrai ou faux ?",
    ["Évaluer"],
    ["Opposition", "Greffe"],
    "Prélèvement",
    "Consentement présumé : on consulte le registre national des refus et on recherche une opposition auprès des proches ; procès-verbal signé par deux médecins indépendants de l’équipe de greffe ; prélèvement aussi possible après arrêt circulatoire (Maastricht).",
    ABM, saisie=vrai_faux("V Recherche d’une opposition auprès des proches | Accord écrit des proches exigé", "V Médecins du constat indépendants de la greffe | Constat par l’équipe de greffe", "V Prélèvement possible après arrêt circulatoire | Prélèvement réservé à la mort encéphalique")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ethi-o-img1", "009-14", "prises-en-charge", "Interruption médicale de grossesse", "truefalse", 4,
    "Interruption médicale de grossesse : vrai ou faux ?",
    ["Évaluer"],
    ["Terme", "Centre"],
    "Cadre légal",
    "IMG possible à tout terme si la poursuite met en péril grave la santé de la femme ou s’il existe une forte probabilité que l’enfant soit atteint d’une affection d’une particulière gravité reconnue incurable au moment du diagnostic ; attestation par deux médecins membres d’un centre pluridisciplinaire de diagnostic prénatal, après avis consultatif de l’équipe ; la décision appartient à la femme.",
    CSP, saisie=vrai_faux("V Possible à tout terme | Interdite après 14 SA", "V Décision de la femme | Décision du centre", "V Deux médecins d’un CPDPN | Un médecin traitant unique déclaré")))
C(Carte("ethi-o-rech1", "009-21", "methodologie", "Textes de la recherche biomédicale", "match", 4,
    "Texte de référence : apport ?",
    ["Appariement"],
    ["Éthique", "Historique"],
    "Protection des personnes",
    "Code de Nuremberg (1947), rédigé après le procès des médecins nazis : consentement volontaire. Déclaration d’Helsinki (Association médicale mondiale, 1964) : primauté de l’intérêt de la personne sur celui de la science. Loi Huriet (1988), remplacée par la loi Jardé (2012).",
    COLL, saisie=appariement(("Code de Nuremberg", "Procès des médecins nazis"), ("Déclaration d’Helsinki", "Association médicale mondiale"), ("Loi Huriet", "Remplacée par la loi Jardé"))))
C(Carte("ethi-o-dpi1", "009-16", "prises-en-charge", "Diagnostic préimplantatoire", "truefalse", 4,
    "Diagnostic préimplantatoire : vrai ou faux ?",
    ["Évaluer"],
    ["FIV", "Biomédecine"],
    "Cadre",
    "DPI : réalisé sur l’embryon obtenu par FIV, n’est autorisé qu’à titre exceptionnel pour un couple ayant une forte probabilité de donner naissance à un enfant atteint d’une maladie génétique d’une particulière gravité, l’anomalie ayant été préalablement identifiée chez un parent ; centres autorisés par l’Agence de la biomédecine. Le choix du sexe hors maladie liée au sexe est interdit.",
    ABM, saisie=vrai_faux("V Réalisé sur embryon obtenu par FIV | Réalisé sur le fœtus à 12 SA", "V Anomalie identifiée chez un parent | Recherche de nombreuses anomalies possibles", "V Choix du sexe interdit hors maladie | Choix du sexe libre")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ethi-l-rip1", "009-22", "sante-publique", "Recherches impliquant la personne humaine", "truefalse", 3,
    "RIPH (loi Jardé) : vrai ou faux ?",
    ["Évaluer"],
    ["Promoteur", "Protocole"],
    "Règles",
    "Loi Jardé (2012, appliquée depuis 2016) : toute RIPH requiert l’avis favorable d’un comité de protection des personnes (CPP), tiré au sort ; assurance du promoteur requise pour les recherches interventionnelles ; le participant peut se retirer à tout moment sans justification.",
    CSP, saisie=vrai_faux("V CPP tiré au sort | CPP choisi par le promoteur", "V Retrait possible à tout moment | Retrait interdit après inclusion", "V Loi votée en 2012 | Loi votée en 1988")))
C(Carte("ethi-l-vul1", "009-09", "sante-publique", "Vulnérabilité", "unique", 3,
    "Personne vulnérable : définition ?",
    ["Capacité à défendre ses intérêts réduite"],
    ["Protection", "Autonomie"],
    "Définition",
    "Une personne vulnérable est une personne dont la capacité à défendre ses intérêts et à consentir est réduite, de façon durable ou transitoire (maladie, âge, précarité, situation d’urgence). La vulnérabilité appelle une protection renforcée sans supprimer l’autonomie résiduelle.",
    COLL, saisie=unique("+Capacité à défendre ses intérêts réduite", "Personne âgée de plus de 75 ans", "Personne sous mesure de tutelle", "Personne sans domicile")))
C(Carte("ethi-l-vul2", "009-09", "sante-publique", "Vulnérabilité : conséquences", "truefalse", 3,
    "Vulnérabilité en éthique médicale : vrai ou faux ?",
    ["Évaluer"],
    ["Protection", "Consentement"],
    "Conséquences",
    "La vulnérabilité peut être durable ou transitoire (situation d’urgence, douleur) ; elle appelle une protection renforcée (recherche, consentement) sans supprimer l’autonomie résiduelle : on recherche toujours l’adhésion de la personne.",
    COLL, saisie=vrai_faux("V Peut être transitoire | Est permanente par définition", "V Préserver l’autonomie résiduelle | Décider à la place de la personne", "V La situation d’urgence peut rendre vulnérable | L’urgence n’affecte pas la capacité")))
C(Carte("ethi-l-cor1", "009-26", "sante-publique", "Éléments et produits du corps", "multiple", 4,
    "Corps humain (Code civil) : principes ?",
    ["Pas de droit patrimonial", "Gratuité du don", "Anonymat du don"],
    ["Bioéthique", "Article 16-1"],
    "Principes",
    "Article 16-1 du Code civil : le corps humain, ses éléments et ses produits ne peuvent faire l’objet d’un droit patrimonial. Les principes de gratuité, d’anonymat et de consentement s’appliquent au don de sang, d’organes et de gamètes. Cheveux, ongles, poils et dents peuvent être cédés sans être soumis au régime des organes.",
    CCIV, saisie=multiple("+Pas de droit patrimonial", "+Gratuité du don", "+Anonymat du don", "Rémunération du don de gamètes", "Vente d’organes encadrée")))
C(Carte("ethi-l-cor2", "009-26", "sante-publique", "Accès aux origines", "unique", 4,
    "Enfant né d’un don de gamètes : accès à l’identité du donneur ?",
    ["À sa majorité, s’il le demande"],
    ["Bioéthique", "2021"],
    "Accès",
    "Depuis la loi de bioéthique de 2021, les enfants nés d’un don de gamètes peuvent accéder à leur majorité aux données non identifiantes et à l’identité du donneur, qui doit y consentir au moment du don.",
    ABM, saisie=unique("+À sa majorité, s’il le demande", "Dès la naissance", "Sur décision du juge aux affaires familiales", "Pas d’accès possible")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ethi-a-dpn1", "009-15", "sante-publique", "Diagnostic prénatal", "multiple", 3,
    "Diagnostic prénatal : moyens ?",
    ["Échographie", "Marqueurs sériques", "Caryotype fœtal"],
    ["In utero", "Gravité"],
    "DPN",
    "Le diagnostic prénatal regroupe les pratiques visant à détecter in utero une affection d’une particulière gravité : échographies, marqueurs sériques, ADN fœtal circulant, prélèvements (caryotype). Les centres pluridisciplinaires de DPN encadrent les situations complexes.",
    CSP, saisie=multiple("+Échographie", "+Marqueurs sériques", "+Caryotype fœtal", "Scintigraphie fœtale", "Scanner abdominal maternel")))
C(Carte("ethi-a-col1", "009-19", "sante-publique", "Procédure collégiale", "truefalse", 3,
    "Procédure collégiale (Claeys-Leonetti) : vrai ou faux ?",
    ["Évaluer"],
    ["Fin de vie", "Équipe"],
    "Procédure",
    "Pour un patient hors d’état de s’exprimer, la décision de limitation ou d’arrêt des traitements est prise par le médecin après procédure collégiale : concertation avec l’équipe et avis d’au moins un consultant ; elle tient compte des directives anticipées, à défaut du témoignage de la personne de confiance, puis des proches, qui en sont informés.",
    CSP, saisie=vrai_faux("V Concertation avec l’équipe | Décision du médecin sans concertation", "V Directives anticipées prises en compte | Directives anticipées ignorées", "V Proches informés de la décision | Proches tenus à l’écart")))
C(Carte("ethi-a-pro1", "009-10", "sante-publique", "Mesures de protection", "unique", 3,
    "Réforme des mesures de protection des majeurs : loi ?",
    ["Loi du 5 mars 2007"],
    ["Tutelle", "Curatelle"],
    "Protection",
    "La loi du 5 mars 2007 a réformé la protection juridique des majeurs (sauvegarde de justice, curatelle, tutelle, habilitation familiale ajoutée en 2015) selon les principes de nécessité, subsidiarité et proportionnalité, en favorisant l’autonomie de la personne.",
    CCIV, saisie=unique("+Loi du 5 mars 2007", "Loi du 4 mars 2002", "Loi du 11 février 2005", "Loi du 22 avril 2005")))
C(Carte("ethi-a-pro2", "009-10", "sante-publique", "Principes de protection", "multiple", 3,
    "Mesure de protection des majeurs : principes ?",
    ["Nécessité", "Subsidiarité", "Proportionnalité"],
    ["Juge", "Autonomie"],
    "Principes",
    "Une mesure de protection n’est prononcée que si elle est nécessaire, si d’autres dispositifs (mandat, habilitation familiale) ne suffisent pas (subsidiarité) et proportionnée au degré d’altération ; elle vise la protection de la personne et de ses biens en favorisant son autonomie.",
    CCIV, saisie=multiple("+Nécessité", "+Subsidiarité", "+Proportionnalité", "Irrévocabilité", "Publicité")))
C(Carte("ethi-a-da1", "009-20", "sante-publique", "Directives anticipées", "multiple", 3,
    "Directives anticipées : cas où le médecin peut les écarter ?",
    ["Urgence vitale, le temps d’évaluer", "Manifestement inappropriées"],
    ["Collégial", "Fin de vie"],
    "Exceptions",
    "Les directives anticipées s’imposent au médecin, sauf en cas d’urgence vitale le temps d’évaluer la situation, ou lorsqu’elles apparaissent manifestement inappropriées ou non conformes à la situation médicale ; ce refus est décidé à l’issue d’une procédure collégiale. Le modèle HAS est facultatif.",
    CSP, saisie=multiple("+Urgence vitale, le temps d’évaluer", "+Manifestement inappropriées", "Rédigées depuis plus de 3 ans", "Désaccord de la famille")))
C(Carte("ethi-a-don1", "009-25", "sante-publique", "Don entre vivants", "truefalse", 3,
    "Prélèvement sur donneur vivant : vrai ou faux ?",
    ["Évaluer"],
    ["Rein", "Comité"],
    "Encadrement",
    "Le donneur vivant majeur (sauf moelle osseuse dans des cas encadrés) peut être un proche, ou une personne justifiant d’une vie commune stable depuis au moins 2 ans ; le consentement est recueilli devant le président du tribunal judiciaire ou un magistrat désigné, après information par un comité d’experts (hors urgence pour père ou mère). Organes : rein, lobe hépatique.",
    ABM, saisie=vrai_faux("V Vie commune d’au moins 2 ans admise | Vie commune d’au moins 10 ans exigée", "V Consentement devant un magistrat | Consentement oral au chirurgien", "V Don de lobe hépatique possible | Don de cœur possible")))
C(Carte("ethi-a-gen1", "009-27", "sante-publique", "Tests génétiques", "truefalse", 3,
    "Tests génétiques : vrai ou faux ?",
    ["Évaluer"],
    ["Consentement", "Apparentés"],
    "Encadrement",
    "Un examen génétique n’est possible qu’à des fins médicales ou de recherche scientifique (ou judiciaires), avec consentement écrit, et rendu par le médecin prescripteur en consultation. En cas d’anomalie grave pouvant faire l’objet de prévention ou de soins chez des apparentés, le patient doit les informer. L’usage par les assurances est interdit.",
    CSP, saisie=vrai_faux("V Rendu par le prescripteur en consultation | Rendu par courrier du laboratoire", "V Information des apparentés si anomalie grave | Information des apparentés interdite", "V Utilisation par un assureur interdite | Utilisation par un assureur autorisée")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("ethi-n2-obs1", "009-18", "prises-en-charge", "Patient hors d’état de s’exprimer", "order", 3,
    "Limitation de traitement, patient inconscient : ordre de recherche de sa volonté ?",
    ["Directives anticipées", "Personne de confiance", "Famille ou proches"],
    ["Fin de vie", "Volonté"],
    "Hiérarchie",
    "Hors d’état de s’exprimer : la décision médicale suit une procédure collégiale, après consultation des directives anticipées, puis le témoignage de la personne de confiance, à défaut celui de la famille ou des proches. Le patient conscient décide lui-même. Les actes ne doivent pas être poursuivis par une obstination déraisonnable lorsqu’ils apparaissent inutiles.",
    CSP, saisie=ordre("Directives anticipées", "Personne de confiance", "Famille ou proches")))
C(Carte("ethi-n2-obs2", "009-18", "prises-en-charge", "Qui décide de la limitation", "unique", 3,
    "Patient inconscient : qui décide d’une limitation des traitements ?",
    ["Le médecin, après procédure collégiale"],
    ["Fin de vie", "Collégialité"],
    "Décision",
    "Chez le patient hors d’état de s’exprimer, la décision de limitation ou d’arrêt est prise par le médecin en charge à l’issue d’une procédure collégiale, en tenant compte des directives anticipées et du témoignage de la personne de confiance.",
    CSP, saisie=unique("+Le médecin, après procédure collégiale", "La famille à l’unanimité", "La personne de confiance", "Le juge des tutelles")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("ethi-s2-prot1", "009-11", "sante-publique", "Mesures de protection juridique", "match", 3,
    "Associer chaque mesure de protection à sa durée initiale maximale.",
    ["Appariement"],
    ["Majeur", "Juge"],
    "Durées",
    "Trois mesures : sauvegarde de justice (1 an renouvelable une fois, la personne garde ses droits mais ses actes peuvent être annulés ou réduits), curatelle (assistance, 5 ans renouvelables) et tutelle (représentation, 5 ans renouvelables). La requête au juge des contentieux de la protection est accompagnée d’un certificat circonstancié d’un médecin inscrit sur la liste du procureur.",
    COLL, saisie=appariement(("Sauvegarde de justice", "1 an renouvelable une fois"), ("Curatelle", "5 ans, assistance"), ("Tutelle", "5 ans, représentation"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ethi-w2-def1", "009-01", "methodologie", "Éthique, droit et déontologie", "match", 2,
    "Éthique, droit, déontologie : associer chaque notion à sa définition.",
    ["Appariement"],
    ["Éthique", "Normes"],
    "Distinctions",
    "L’éthique est une réflexion critique face à une situation où plusieurs valeurs entrent en conflit, interrogeant les finalités qui orientent l’action. Le droit fixe des règles imposées et sanctionnées. La déontologie fixe les devoirs de la profession (Code de déontologie médicale). L’éthique questionne quand ces normes ne suffisent pas.",
    COLL, saisie=appariement(("Éthique", "Réflexion sur des valeurs en conflit"), ("Droit", "Règles imposées et sanctionnées"), ("Déontologie", "Devoirs de la profession"))))
C(Carte("ethi-w2-ref1", "009-07", "prises-en-charge", "Refus de soins", "truefalse", 3,
    "Refus de soins : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Consentement", "Mineur"],
    "Conduite",
    "Le majeur capable peut refuser un soin après information ; le médecin réitère l’information, peut faire appel à un autre membre du corps médical, assure la continuité des soins. Tout est inscrit au dossier médical. Si le refus des représentants légaux risque d’entraîner des conséquences graves pour la santé du mineur, le médecin délivre les soins indispensables (urgence vitale) ou saisit le procureur pour une ordonnance de placement provisoire.",
    CSP, saisie=vrai_faux("V Appel possible à un confrère | Interdiction de solliciter un confrère", "V Continuité des soins assurée | Arrêt du suivi après le refus", "V Mineur en danger : saisine du procureur | Mineur en danger : respect du refus parental")))
C(Carte("ethi-w2-don1", "009-23", "sante-publique", "Don d’organes", "truefalse", 2,
    "Don d’organes en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prélèvement", "Greffe"],
    "Principes",
    "Consentement présumé : toute personne est donneuse sauf refus exprimé de son vivant (registre national des refus, écrit confié à un proche, témoignage). Gratuité (aucune rémunération), anonymat entre donneur et receveur, interdiction de la publicité au profit d’une personne. L’Agence de la biomédecine gère la liste nationale d’attente.",
    ABM, saisie=vrai_faux("V Consentement présumé | Consentement écrit du défunt exigé", "V Refus possible par écrit confié à un proche | Refus valable par inscription au registre et nulle part ailleurs", "V Anonymat donneur-receveur | Receveur choisi par la famille")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ethi-x2-tut1", "009-12", "sante-publique", "Mise sous protection juridique", "multiple", 3,
    "Demande de mesure de protection : pièces ?",
    ["Certificat d’un médecin inscrit sur la liste du procureur", "Avis du médecin traitant joint", "Audition de la personne"],
    ["Majeur", "Juge"],
    "Certificat",
    "Requête au juge des contentieux de la protection accompagnée obligatoirement d’un certificat médical circonstancié rédigé par un médecin inscrit sur la liste du procureur de la République ; le médecin traitant ne peut pas le rédiger seul mais son avis peut être joint. Audition de la personne sauf dispense médicale. Mandat de protection future : la personne désigne elle-même son mandataire.",
    CSP, saisie=multiple("+Certificat d’un médecin inscrit sur la liste du procureur", "+Avis du médecin traitant joint", "+Audition de la personne", "Certificat du médecin traitant suffisant", "Accord écrit de l’employeur")))
C(Carte("ethi-x2-img1", "009-14", "sante-publique", "Interruption médicale de grossesse", "truefalse", 2,
    "IMG, conditions légales : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Fœtus"],
    "Conditions",
    "IMG possible à tout terme s’il existe une forte probabilité que l’enfant soit atteint d’une affection d’une particulière gravité reconnue incurable au moment du diagnostic, ou si la grossesse met en péril grave la santé de la femme. Attestation par deux médecins membres d’un centre pluridisciplinaire de diagnostic prénatal, après avis consultatif de l’équipe.",
    CSP, saisie=vrai_faux("V Possible après 14 semaines | Limitée à 14 semaines", "V Deux médecins d’un CPDPN attestent | Un médecin traitant atteste", "V Affection d’une particulière gravité incurable | Malformation mineure isolée")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ethi-b3-od1", "009-18", "sante-publique", "Patient conscient et limitation des traitements", "unique", 2,
    "Patient conscient demandant l’arrêt d’un traitement de survie : qui décide ?",
    ["Le patient lui-même"],
    ["Fin de vie", "Loi"],
    "Décision",
    "Les actes ne doivent pas être poursuivis par une obstination déraisonnable (inutiles, disproportionnés, seul maintien artificiel de la vie). Le patient conscient décide lui-même après information ; hors d’état de s’exprimer, la décision de limitation ou d’arrêt est prise par le médecin en charge à l’issue d’une procédure collégiale, après recherche des directives anticipées, puis de la personne de confiance, puis des proches.",
    CSP, saisie=unique("+Le patient lui-même", "Le médecin après procédure collégiale", "La personne de confiance", "Le comité d’éthique de l’hôpital")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ethi-c3-tut1", "009-11", "sante-publique", "Curatelle : effets", "unique", 2,
    "Curatelle : situation de la personne protégée ?",
    ["Assistée pour les actes importants"],
    ["Protection", "Majeur"],
    "Assistance",
    "Trois mesures : sauvegarde de justice (temporaire, la personne garde ses droits mais ses actes peuvent être annulés), curatelle (assistance pour les actes importants), tutelle (représentation continue). La requête au juge des contentieux de la protection doit être accompagnée d’un certificat circonstancié d’un médecin inscrit sur la liste du procureur.",
    CCIV, saisie=unique("+Assistée pour les actes importants", "Représentée pour chaque acte", "Libre de ses actes sans contrôle du juge", "Privée du droit de vote d’office")))
C(Carte("ethi-c3-sauv1", "009-11", "sante-publique", "Sauvegarde de justice médicale", "multiple", 2,
    "Sauvegarde de justice : caractéristiques ?",
    ["Mesure temporaire", "Personne gardant ses droits", "Actes annulables"],
    ["Protection", "Urgence"],
    "Sauvegarde",
    "Sauvegarde de justice : mesure temporaire, d’urgence ; la personne garde ses droits mais ses actes peuvent être annulés ou réduits ; sur déclaration médicale au procureur (médecin + avis d’un psychiatre en établissement) ou décision du juge.",
    CCIV, saisie=multiple("+Mesure temporaire", "+Personne gardant ses droits", "+Actes annulables", "Représentation par un tuteur", "Mesure définitive")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ethi-d3-def1", "009-01", "methodologie", "Éthique, morale, déontologie", "match", 2,
    "Éthique, morale, déontologie, notion et définition : appariez.",
    ["Appariement"],
    ["Philosophie", "Médecine"],
    "Notions",
    "L’éthique est une réflexion critique face à une situation où plusieurs valeurs entrent en conflit, interrogeant les finalités qui orientent l’action ; la morale énonce les normes du bien et du mal d’une société ; la déontologie est l’ensemble des devoirs propres à une profession (Code de déontologie médicale, intégré au CSP) ; le droit fixe les règles sanctionnées ; l’éthique questionne quand ces normes ne suffisent pas.",
    COLL, saisie=appariement(("Éthique", "Réflexion sur des valeurs en conflit"), ("Morale", "Normes du bien et du mal"), ("Déontologie", "Devoirs d’une profession"), ("Droit", "Règles sanctionnées par l’État"))))
C(Carte("ethi-d3-conf1", "009-04", "methodologie", "Principes de Beauchamp : conflit", "truefalse", 2,
    "Principes de Beauchamp et Childress : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éthique", "Principes"],
    "Principes",
    "Les quatre principes de Beauchamp et Childress : autonomie, bienfaisance, non-malfaisance, justice ; ils peuvent entrer en conflit (autonomie d’un refus de soins contre bienfaisance) ; l’éthique consiste à les arbitrer au cas par cas, sans hiérarchie fixe.",
    COLL, saisie=vrai_faux("V Ils peuvent entrer en conflit | Ils ne se contredisent pas", "V Arbitrage au cas par cas | Hiérarchie fixe entre eux", "F Trois principes | Quatre principes")))
C(Carte("ethi-d3-img1", "009-14", "prises-en-charge", "IMG : délai", "unique", 2,
    "IMG pour motif fœtal : limite de terme ?",
    ["Possible à tout terme"],
    ["Grossesse", "Diagnostic prénatal"],
    "Terme",
    "IMG possible à tout terme s’il existe une forte probabilité que l’enfant soit atteint d’une affection d’une particulière gravité reconnue comme incurable au moment du diagnostic, ou si la poursuite de la grossesse met en péril grave la santé de la femme ; attestation par deux médecins membres d’un centre pluridisciplinaire de diagnostic prénatal, après avis consultatif de l’équipe.",
    CSP, saisie=unique("+Possible à tout terme", "14 semaines de grossesse après les dernières règles", "22 SA", "24 SA")))
C(Carte("ethi-d3-img2", "009-14", "prises-en-charge", "IMG pour motif maternel", "unique", 3,
    "IMG pour péril maternel : composition de l’équipe ?",
    ["Comprend un spécialiste de l’affection maternelle"],
    ["Grossesse", "Mère"],
    "Équipe",
    "IMG pour motif maternel (péril grave pour la santé de la femme) : équipe pluridisciplinaire comprenant au moins un gynécologue-obstétricien membre d’un CPDPN, un praticien spécialiste de l’affection de la femme, un médecin ou une sage-femme choisi par la femme et un assistant social ou psychologue ; deux médecins attestent.",
    CSP, saisie=unique("+Comprend un spécialiste de l’affection maternelle", "Un médecin généraliste isolément", "Le juge des tutelles", "Le comité consultatif national d’éthique, saisi par la patiente elle-même")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ethi-e3-prot1", "009-12", "prises-en-charge", "Mesures de protection : pièces", "multiple", 2,
    "Demande de tutelle : pièces nécessaires ?",
    ["Requête au juge", "Certificat d’un médecin inscrit sur la liste", "Audition de la personne"],
    ["Protection", "Majeur"],
    "Pièces",
    "Ouverture d’une curatelle ou d’une tutelle : requête au juge des contentieux de la protection, accompagnée d’un certificat circonstancié d’un médecin inscrit sur la liste du procureur de la République (payant) ; audition de la personne ; sauvegarde de justice médicale : déclaration du médecin au procureur ; mandat de protection future : prévu par la personne elle-même.",
    CCIV, saisie=multiple("+Requête au juge", "+Certificat d’un médecin inscrit sur la liste", "+Audition de la personne", "Avis du médecin du travail", "Accord de l’employeur")))
C(Carte("ethi-e3-dpi1", "009-16", "prises-en-charge", "DPI : conditions", "truefalse", 2,
    "DPI en France : indications et encadrement légal, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Embryon", "Génétique"],
    "DPI",
    "Diagnostic préimplantatoire : autorisé si le couple a une forte probabilité de donner naissance à un enfant atteint d’une maladie génétique d’une particulière gravité, incurable au moment du diagnostic, l’anomalie ayant été identifiée chez un parent ; réalisé dans des centres autorisés après attestation d’un centre pluridisciplinaire de diagnostic prénatal ; FIV obligatoire.",
    ABM, saisie=vrai_faux("V Maladie génétique grave et incurable | Choix du sexe sans maladie", "V Anomalie identifiée chez un parent | Dépistage génétique large de convenance", "F Possible sans FIV | Nécessite une FIV")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ethi-h3-obs1", "009-18", "methodologie", "Obstination déraisonnable : loi", "truefalse", 2,
    "Obstination déraisonnable et limitation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Loi", "Fin de vie"],
    "Leonetti",
    "Les actes ne doivent pas être poursuivis par une obstination déraisonnable lorsqu’ils apparaissent inutiles, disproportionnés ou n’ayant d’autre effet que le seul maintien artificiel de la vie ; patient hors d’état de s’exprimer : la décision est prise par le médecin à l’issue d’une procédure collégiale ; le patient conscient décide lui-même après information ; directives anticipées qui s’imposent sauf urgence.",
    CSP, saisie=vrai_faux("V Procédure collégiale si patient hors d’état de s’exprimer | Décision familiale si patient hors d’état de s’exprimer", "V Directives anticipées qui s’imposent sauf urgence | Directives anticipées purement indicatives", "F Décision d’arrêt prise par la famille | Décision d’arrêt prise par le médecin")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ethi-j3-deo1", "009-03", "sante-publique", "Déontologie", "truefalse", 1,
    "Devoirs du médecin et code qui les fixe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ordre", "Devoirs"],
    "Déontologie",
    "La déontologie est l’ensemble des devoirs propres à une profession ; le code de déontologie médicale figure aux articles R.4127-1 et suivants du Code de la santé publique ; son respect est contrôlé par l’Ordre.",
    CSP, saisie=vrai_faux("V Devoirs propres à une profession | Règles morales universelles", "V Articles R.4127-1 et suivants | Articles du Code civil", "F Contrôlée par l’Assurance maladie | Contrôlée par l’Ordre")))
C(Carte("ethi-j3-img1", "009-14", "sante-publique", "Interruption médicale de grossesse", "truefalse", 3,
    "IMG pour motif fœtal ou maternel, terme et avis requis : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Éthique"],
    "IMG",
    "IMG pour motif fœtal possible à tout terme s’il existe une forte probabilité que l’enfant soit atteint d’une affection d’une particulière gravité reconnue incurable : attestation par deux médecins membres d’un centre pluridisciplinaire de diagnostic prénatal ; IMG pour motif maternel (péril grave pour la santé de la femme) : équipe pluridisciplinaire comprenant au moins un gynécologue-obstétricien membre d’un CPDPN, un praticien spécialiste de l’affection de la femme, un médecin ou une sage-femme choisi par la femme et un psychologue ou assistant social.",
    CSP, saisie=vrai_faux("V Possible à tout terme | Possible jusqu’à 14 SA seulement", "V Motif fœtal : attestation de deux médecins de CPDPN | Motif fœtal : décision du médecin traitant", "F Motif maternel sans spécialiste de l’affection | Motif maternel avec un spécialiste de l’affection")))
C(Carte("ethi-j3-dpi1", "009-16", "sante-publique", "Diagnostic préimplantatoire", "truefalse", 3,
    "Analyse génétique de l’embryon avant transfert : conditions, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Embryon", "Génétique"],
    "DPI",
    "Le DPI n’est autorisé qu’à titre exceptionnel pour un couple ayant une forte probabilité de donner naissance à un enfant atteint d’une maladie génétique d’une particulière gravité reconnue incurable au moment du diagnostic ; il est réalisé dans des centres autorisés par l’Agence de la biomédecine, après attestation par un médecin d’un centre pluridisciplinaire de diagnostic prénatal.",
    ABM, saisie=vrai_faux("V Centres autorisés par l’Agence de la biomédecine | Un centre de PMA sans autorisation", "V Maladie incurable au moment du diagnostic | Maladie curable de l’enfant", "F Possible pour choisir le sexe sans maladie | Réservé aux maladies génétiques graves")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ethi-k3-prot1", "009-12", "sante-publique", "Mesures de protection : procédure", "truefalse", 3,
    "Mise sous protection juridique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Juge", "Majeur"],
    "Procédure",
    "Requête au juge des contentieux de la protection accompagnée obligatoirement d’un certificat médical circonstancié rédigé par un médecin inscrit sur la liste du procureur (le médecin traitant ne peut pas le rédiger seul mais son avis peut être joint) ; audition de la personne sauf dispense médicale ; mandat de protection future prévu par la personne elle-même, qui désigne elle-même son mandataire.",
    CCIV, saisie=vrai_faux("V Certificat d’un médecin inscrit sur la liste du procureur | Certificat du médecin traitant suffisant", "V Mandat de protection future choisi par la personne | Mandat de protection future imposé par le juge", "F Audition de la personne interdite | Audition de la personne sauf dispense médicale")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ethi-n3-img1", "009-14", "sante-publique", "Interruption médicale de grossesse", "truefalse", 2,
    "IMG : délai et attestations requises, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Diagnostic prénatal"],
    "IMG",
    "IMG possible à tout terme s’il existe une forte probabilité que l’enfant soit atteint d’une affection d’une particulière gravité reconnue incurable au moment du diagnostic, attestation par deux médecins membres d’un centre pluridisciplinaire de diagnostic prénatal (CPDPN) ; pour péril grave pour la santé de la femme : équipe pluridisciplinaire comprenant au moins un gynécologue-obstétricien membre d’un CPDPN, après avis consultatif de l’équipe ; un médecin ou une sage-femme choisi par la femme peut être associé.",
    CSP, saisie=vrai_faux("V Possible à tout terme | Limitée à 14 SG", "V Attestation par deux médecins d’un CPDPN | Décision du médecin traitant", "F Possible pour convenance personnelle | Motif médical requis")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("ethi-p3-img1", "009-14", "sante-publique", "IMG : conditions", "match", 2,
    "Interruption médicale de grossesse : relier chaque élément à la règle",
    ["Appariement"],
    ["Loi", "Fœtus"],
    "Conditions",
    "IMG : possible à tout terme s’il existe une forte probabilité que l’enfant soit atteint d’une affection d’une particulière gravité reconnue incurable au moment du diagnostic (attestation par deux médecins membres d’un centre pluridisciplinaire de diagnostic prénatal, CPDPN) ou en cas de péril grave pour la santé de la femme (équipe pluridisciplinaire comprenant au moins un gynécologue-obstétricien membre d’un CPDPN et un spécialiste de l’affection) ; un médecin ou une sage-femme choisi par la femme peut être associé.",
    CSP, saisie=appariement(("Motif fœtal", "Attestation de deux médecins d’un CPDPN"), ("Péril maternel", "Avis d’une équipe avec un spécialiste de l’affection"), ("Terme maximal", "Aucun : possible à tout terme"), ("Praticien choisi par la femme", "Peut être associé à l’équipe"))))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-009-01", "009-02", "maladies", "Bioéthique", "unique", 4,
    "Combien de principes compte l’éthique de Beauchamp et Childress ?",
    ["4"],
    ["Autonomie, bienfaisance", "Justice"],
    "Nombre",
    "Autonomie, bienfaisance, non-malfaisance, justice.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 9, éthique médicale", "https://www.uness.fr"), saisie=unique("+4", "2", "7", "10")))
C(Carte("v70-009-02", "009-02", "maladies", "Bioéthique", "unique", 4,
    "« D’abord ne pas nuire » : quel principe éthique ?",
    ["Non-malfaisance"],
    ["Primum non nocere", "Bénéfice-risque"],
    "Repère",
    "Primum non nocere.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 9, éthique médicale", "https://www.uness.fr"), saisie=unique("+Non-malfaisance", "Autodétermination", "Justice distributive", "Véracité")))
C(Carte("v70-009-03", "009-08", "sante-publique", "Personne de confiance", "unique", 4,
    "Personne de confiance : peut-elle consentir à la place du patient ?",
    ["Non, elle témoigne"],
    ["Avis consulté", "Patient hors d’état"],
    "Principe",
    "Elle rapporte la volonté du patient ; la décision reste médicale.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, elle témoigne", "Non, sauf le week-end", "Oui, après 48 h", "Oui, si elle est de la famille")))
C(Carte("v70-009-04", "009-13", "sante-publique", "IVG", "unique", 4,
    "IVG médicamenteuse hors hôpital : jusqu’à quel terme ?",
    ["7 semaines de grossesse"],
    ["Mifépristone et misoprostol", "9 SA"],
    "Délai",
    "7 semaines de grossesse (9 SA) en ville.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+7 semaines de grossesse", "2 semaines de grossesse", "12 semaines de grossesse", "14 semaines de grossesse")))
C(Carte("v70-009-05", "009-13", "sante-publique", "IVG", "unique", 4,
    "IVG : quel délai de réflexion est imposé à une majeure ?",
    ["Aucun"],
    ["Supprimé", "Loi de 2022"],
    "Santé publique",
    "Le délai légal de réflexion a été supprimé en 2016, celui de 2 jours après l’entretien en 2022.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Aucun", "48 heures", "7 jours", "1 mois")))
C(Carte("v70-009-06", "009-21", "sante-publique", "Recherche biomédicale", "unique", 5,
    "Quel scandale américain a étudié la syphilis sans la traiter ?",
    ["Tuskegee"],
    ["1932-1972", "Rapport Belmont"],
    "Santé publique",
    "Tuskegee : à l’origine du rapport Belmont (1979).",
    ("Collège des enseignants de médecine légale et de santé publique · Item 9, éthique médicale", "https://www.uness.fr"), saisie=unique("+Tuskegee", "Framingham", "Milgram", "Stanford")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-009-07", "009-08", "sante-publique", "Personne de confiance", "unique", 5,
    "Personne de confiance : peut-elle consulter seule le dossier médical ?",
    ["Non, pas sans l’accord du patient"],
    ["Accompagnement", "Secret professionnel"],
    "Principe",
    "Elle assiste aux entretiens et témoigne, mais n’a pas d’accès propre au dossier.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, pas sans l’accord du patient", "Oui, à tout moment", "Oui, dès l’hospitalisation", "Non, sauf si elle est médecin")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-009-08", "009-05", "sante-publique", "Éthique médicale", "unique", 6,
    "Quel philosophe fonde la morale sur l’autonomie de la volonté ?",
    ["Kant"],
    ["Impératif catégorique", "Dignité"],
    "Santé publique",
    "La personne est une fin, jamais seulement un moyen.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Kant", "Bentham", "Aristote", "Mill")))
C(Carte("v70-009-09", "009-17", "sante-publique", "Fin de vie", "unique", 6,
    "Calmer la douleur au risque d’abréger la vie : quel principe ?",
    ["Double effet"],
    ["Intention de soulager", "Information tracée"],
    "Santé publique",
    "L’intention est l’apaisement, non la mort.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Double effet", "Précaution", "Subsidiarité", "Bienfaisance seule")))
C(Carte("v70-009-10", "009-21", "sante-publique", "Éthique de la recherche", "unique", 7,
    "Rapport Belmont : respect des personnes, bienfaisance et quel troisième principe ?",
    ["Justice"],
    ["Répartition équitable", "Sélection des sujets"],
    "Santé publique",
    "Il suit la révélation de l’étude de Tuskegee.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 9, éthique médicale", "https://www.uness.fr"), saisie=unique("+Justice", "Autonomie", "Confidentialité", "Solidarité")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-009-11", "009-06", "sante-publique", "Droits des patients", "unique", 7,
    "Défaut d’information avant un acte : quel préjudice est indemnisé ?",
    ["Perte de chance"],
    ["D’avoir pu refuser l’acte", "Fraction du dommage"],
    "Santé publique",
    "S’y ajoute un préjudice d’impréparation.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Perte de chance", "Faute pénale", "Aléa thérapeutique", "Vice caché")))
C(Carte("v70-009-12", "009-06", "sante-publique", "Droits des patients", "unique", 7,
    "Chirurgie esthétique : quel délai de réflexion après le devis ?",
    ["15 jours"],
    ["Devis détaillé obligatoire", "Aucun versement pendant ce temps"],
    "Échéance",
    "Pas de dérogation possible.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+15 jours", "24 heures", "2 mois", "6 mois")))
C(Carte("v70-009-13", "009-07", "sante-publique", "Droits des patients", "unique", 7,
    "Refus de soins : quel écrit s’impose si le malade devient inconscient ?",
    ["Directives anticipées"],
    ["Rédigées par un majeur", "Révocables"],
    "Santé publique",
    "Sauf urgence vitale ou caractère inapproprié.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Directives anticipées", "Ordonnance antérieure", "Testament", "Mandat bancaire")))
C(Carte("v70-009-14", "009-07", "sante-publique", "Droits des patients", "unique", 7,
    "Sortie contre avis médical : quel document fait-on signer ?",
    ["Attestation signée"],
    ["Risques expliqués avant", "Notée au dossier"],
    "Santé publique",
    "Un refus de signer est consigné.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Attestation signée", "Plainte", "Procuration", "Certificat médical initial")))
C(Carte("v70-009-15", "009-08", "sante-publique", "Droits des patients", "unique", 7,
    "Personne de confiance : combien peut-on en désigner à la fois ?",
    ["Une seule"],
    ["Écrit cosigné", "Parent, proche ou médecin traitant"],
    "Santé publique",
    "La dernière désignation prévaut.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Une seule", "Deux", "Trois", "Autant que voulu")))
C(Carte("v70-009-16", "009-13", "sante-publique", "IVG", "unique", 7,
    "IVG par aspiration : quelle profession y est autorisée depuis 2023 ?",
    ["Sage-femme"],
    ["En établissement de santé", "Formation requise"],
    "Santé publique",
    "Elle réalisait déjà la méthode médicamenteuse.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Sage-femme", "Aide-soignant", "Psychologue", "Puéricultrice")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-009-17", "009-02", "sante-publique", "Éthique", "unique", 7,
    "Bioéthique : quel président ou organisme national rend des avis consultatifs ?",
    ["CCNE"],
    ["Créé en 1983", "Biologie et santé"],
    "Santé publique",
    "Organise des états généraux avant chaque révision.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 9, éthique médicale", "https://www.uness.fr"), saisie=unique("+CCNE", "CNIL", "Conseil d’État", "ANSM")))
C(Carte("v70-009-18", "009-03", "sante-publique", "Éthique", "unique", 7,
    "Déontologie : quelle juridiction sanctionne le manquement d’un médecin ?",
    ["Chambre disciplinaire de l’Ordre"],
    ["Avertissement, blâme, interdiction, radiation", "Appel national"],
    "Santé publique",
    "Distincte du pénal et du civil.",
    ("Conseil national de l’Ordre des médecins · Code de déontologie médicale", "https://www.conseil-national.medecin.fr"), saisie=unique("+Chambre disciplinaire de l’Ordre", "Cour d’assises", "Prud’hommes", "Tribunal de commerce")))
C(Carte("v70-009-19", "009-04", "sante-publique", "Éthique", "unique", 7,
    "Un seul lit de réanimation, deux patients : quel principe éthique est en jeu ?",
    ["Justice"],
    ["Équité d’accès", "Ressource rare"],
    "Santé publique",
    "Critères médicaux et non sociaux.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 9, éthique médicale", "https://www.uness.fr"), saisie=unique("+Justice", "Autonomie", "Secret", "Véracité")))
C(Carte("v70-009-20", "009-10", "sante-publique", "Protection des majeurs", "unique", 7,
    "Tutelle : quelle durée initiale maximale habituelle ?",
    ["5 ans"],
    ["Juge des contentieux de la protection", "10 ans si altération définitive"],
    "Repère",
    "Renouvelable.",
    ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr"), saisie=unique("+5 ans", "6 mois", "1 an", "2 ans")))
C(Carte("v70-009-21", "009-10", "sante-publique", "Protection des majeurs", "unique", 7,
    "Mandat de protection future : quand prend-il effet ?",
    ["Quand l’altération est médicalement constatée"],
    ["Certificat d’un médecin de la liste", "Visa du greffe"],
    "Santé publique",
    "Signé en pleine capacité.",
    ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr"), saisie=unique("+Quand l’altération est médicalement constatée", "Dès la signature", "Au décès", "À 75 ans")))
C(Carte("v70-009-22", "009-22", "sante-publique", "Recherche clinique", "unique", 7,
    "Essai sur un médicament nouveau : quelle catégorie de la loi Jardé ?",
    ["1"],
    ["Interventionnelle, risque non minime", "ANSM et CPP"],
    "Seuil",
    "Assurance obligatoire.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+1", "2", "3", "Hors loi")))
C(Carte("v70-009-23", "009-23", "sante-publique", "Éthique", "unique", 7,
    "Don d’organes d’un vivant : devant qui le donneur consent-il ?",
    ["Président du tribunal judiciaire"],
    ["Ou magistrat désigné", "Comité d’experts ensuite"],
    "Santé publique",
    "Révocable à tout moment, oralement.",
    ("Agence de la biomédecine · Don d’organes, DPN, DPI, génétique", "https://www.agence-biomedecine.fr"), saisie=unique("+Président du tribunal judiciaire", "Notaire", "Médecin traitant", "Maire")))
C(Carte("v70-009-24", "009-27", "sante-publique", "Tests génétiques", "unique", 7,
    "Mineur bien portant : quand autoriser un test génétique prédictif ?",
    ["Si bénéfice direct dans l’enfance"],
    ["Mesure préventive ou curative immédiate", "Huntington : non"],
    "Exploration",
    "Sinon attendre la majorité.",
    ("Agence de la biomédecine · Don d’organes, DPN, DPI, génétique", "https://www.agence-biomedecine.fr"), saisie=unique("+Si bénéfice direct dans l’enfance", "Toujours à la demande des parents", "Jamais avant 25 ans", "Pour l’assurance")))
C(Carte("v71-009-01", "009-13", "sante-publique", "Temps de réflexion", "unique", 4,
    "Une majeure demande une IVG : quel délai doit-elle attendre ?",
    ["Aucun délai"],
    ["Entretien psychosocial proposé", "Loi de 2022"],
    "Délai",
    "Pour une mineure, l’entretien psychosocial est obligatoire.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Aucun délai", "48 heures", "7 jours", "1 mois")))
C(Carte("v71-009-02", "009-13", "sante-publique", "Qui peut aspirer", "unique", 5,
    "Quelle profession fait aussi l’IVG par aspiration à l’hôpital ?",
    ["Sage-femme"],
    ["Depuis 2023", "En établissement"],
    "Professionnel",
    "Médecins et sages-femmes disposent d’une clause de conscience.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Sage-femme", "Infirmier", "Pharmacien", "Kinésithérapeute")))
C(Carte("v71-009-03", "009-03", "sante-publique", "Un blâme sans juge pénal", "unique", 3,
    "Plainte d’un patient contre son généraliste libéral : qui prononce un blâme ?",
    ["Chambre disciplinaire de l’Ordre"],
    ["Première instance régionale", "Appel national"],
    "Juridiction",
    "Une conciliation est tentée avant de la saisir.",
    ("Conseil national de l’Ordre des médecins · Code de déontologie médicale", "https://www.conseil-national.medecin.fr"), saisie=unique("+Chambre disciplinaire de l’Ordre", "Tribunal administratif du département", "Conseil de prud’hommes", "Agence régionale de santé")))
C(Carte("v71-009-04", "009-03", "sante-publique", "Un code pour soigner", "unique", 2,
    "Secret, probité, indépendance : que regroupe le texte qui les énonce ?",
    ["Devoirs codifiés des médecins"],
    ["Rédigé par l’Ordre", "Décret en Conseil d’État"],
    "Contenu",
    "Ces règles sont inscrites dans le Code de la santé publique.",
    ("Conseil national de l’Ordre des médecins · Code de déontologie médicale", "https://www.conseil-national.medecin.fr"), saisie=unique("+Devoirs codifiés des médecins", "Usages locaux transmis oralement", "Droits des malades votés en 2002", "Peines prévues par la loi pénale")))
C(Carte("v71-009-05", "009-26", "sante-publique", "Savoir d’où l’on vient", "unique", 2,
    "Loi de 2021 : quand une personne issue d’un don peut-elle connaître le donneur ?",
    ["À sa majorité, s’il le demande"],
    ["Commission dédiée", "Donneur consentant d’emblée"],
    "Condition",
    "Le donneur accepte cette règle avant de donner.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 9, éthique médicale", "https://www.uness.fr"), saisie=unique("+À sa majorité, s’il le demande", "À six ans, avec ses parents", "Jamais", "À la naissance")))
C(Carte("v71-009-06", "009-22", "sante-publique", "Première case de la loi", "unique", 2,
    "Molécule testée contre placebo, administration imposée par le protocole : quelle catégorie de recherche ?",
    ["1"],
    ["Interventionnelle à risque non minime", "Autorisation de l’ANSM et avis du CPP"],
    "Catégorie",
    "Il faut l’autorisation de l’ANSM et l’avis du CPP.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+1", "2", "3", "4")))
C(Carte("v71-009-07", "009-23", "sante-publique", "Un magistrat pour un rein", "unique", 2,
    "Don de rein entre sœurs : qui recueille le consentement de la donneuse ?",
    ["Président du tribunal judiciaire"],
    ["Comité d’experts également", "Révocable à tout moment"],
    "Autorité",
    "Le consentement reste révocable jusqu’au bout.",
    ("Agence de la biomédecine · Don d’organes, DPN, DPI, génétique", "https://www.agence-biomedecine.fr"), saisie=unique("+Président du tribunal judiciaire", "Maire de la commune", "Notaire de famille", "Directeur de l’hôpital")))
C(Carte("v71-009-08", "009-10", "sante-publique", "Le texte de référence", "unique", 3,
    "Sauvegarde, curatelle, tutelle : quel texte les a réformées ?",
    ["Loi du 5 mars 2007"],
    ["Nécessité, subsidiarité, proportionnalité", "Mandat de protection future"],
    "Texte",
    "Elle a créé le mandat de protection future.",
    ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr"), saisie=unique("+Loi du 5 mars 2007", "Loi du 4 mars 2002", "Loi du 17 janvier 1975", "Loi du 2 février 2016")))
C(Carte("v71-009-09", "009-10", "seuils", "À renouveler devant le juge", "unique", 2,
    "Curatelle ou tutelle prononcée : quelle durée initiale maximale en règle générale ?",
    ["5 ans"],
    ["Exception à 10 ans si altération irrémédiable", "Certificat circonstancié"],
    "Durée",
    "Elle peut atteindre 10 ans si l’altération est irrémédiable.",
    ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr"), saisie=unique("+5 ans", "6 mois", "1 an", "20 ans")))
C(Carte("v71-009-10", "009-10", "sante-publique", "Un contrat qui dort", "unique", 2,
    "Mandat signé en bonne santé : à quel moment entre-t-il en application ?",
    ["Quand l’altération est médicalement constatée"],
    ["Certificat d’un médecin inscrit", "Visa du greffe"],
    "Moment",
    "Le greffier du tribunal vise alors le mandat.",
    ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr"), saisie=unique("+Quand l’altération est médicalement constatée", "Dès la signature", "Au soixante-dixième anniversaire", "Après le décès du mandant")))
C(Carte("v71-009-11", "009-23", "sante-publique", "Il l’avait dit à table", "unique", 2,
    "Opposition au don d’organes dite à table, jamais écrite : compte-t-elle ?",
    ["Valable si un proche en témoigne"],
    ["Retranscription écrite et signée", "Circonstances précises"],
    "Valeur",
    "L’équipe retranscrit ce témoignage par écrit.",
    ("Agence de la biomédecine · Don d’organes, DPN, DPI, génétique", "https://www.agence-biomedecine.fr"), saisie=unique("+Valable si un proche en témoigne", "Nulle sans acte notarié", "Nulle après 18 ans", "Valable pour le cœur seulement")))
C(Carte("v71-009-12", "009-08", "methodologie", "Deux signatures sur un papier", "unique", 1,
    "Personne de confiance : quelle formalité rend sa désignation valable ?",
    ["Un écrit révocable cosigné"],
    ["Signée par les deux", "Modifiable à tout moment"],
    "Formalité",
    "Le patient peut changer d’avis quand il veut.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Un écrit révocable cosigné", "Un acte notarié", "Un accord oral", "Un jugement")))
C(Carte("v71-009-13", "009-08", "methodologie", "Une voix, pas une signature", "unique", 2,
    "Patient inconscient : la personne de confiance décide-t-elle du traitement ?",
    ["Non, elle témoigne"],
    ["Avis prépondérant sur les proches", "Décision médicale"],
    "Rôle",
    "Elle rapporte la volonté du malade, le médecin décide.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, elle témoigne", "Oui, elle signe", "Oui, sauf en urgence", "Oui, avec le juge")))
C(Carte("v71-009-14", "009-08", "methodologie", "Le classeur reste fermé", "unique", 2,
    "Personne de confiance qui réclame seule le compte rendu : le lui remet-on ?",
    ["Non, pas sans l’accord du patient"],
    ["Secret professionnel", "Présence possible aux entretiens"],
    "Réponse",
    "Elle peut assister aux entretiens si le malade le souhaite.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, pas sans l’accord du patient", "Oui, de plein droit", "Oui, après huit jours", "Oui, si elle paie")))
C(Carte("v71-009-15", "009-08", "methodologie", "Choisir entre ses filles", "unique", 1,
    "Personne de confiance : combien de noms inscrire sur le formulaire ?",
    ["Un seul"],
    ["Parent, proche ou médecin traitant", "Changement possible"],
    "Nombre",
    "Une nouvelle désignation annule la précédente.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Un seul", "Deux", "Trois", "Autant que voulu")))
C(Carte("v71-009-16", "009-07", "prises-en-charge", "Le dernier mot", "unique", 1,
    "Malade lucide, dialyse refusée : quelle conduite légale ?",
    ["Respecter après information répétée"],
    ["Délai raisonnable", "Décision réitérée inscrite au dossier"],
    "Conduite",
    "Le médecin garantit alors les soins palliatifs et le confort.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Respecter après information répétée", "Dialyser sous contrainte", "Demander l’accord de la famille", "Signaler au procureur")))
C(Carte("v71-009-17", "009-07", "prises-en-charge", "Un deuxième regard", "unique", 2,
    "Refus d’un soin vital : quel recours la loi ouvre-t-elle au praticien ?",
    ["Appel à un autre médecin"],
    ["Reformuler l’information", "Avis extérieur"],
    "Recours",
    "La décision finale appartient toujours au patient.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Appel à un autre médecin", "Appel au juge des tutelles", "Appel au préfet", "Appel au conseil de surveillance")))
C(Carte("v71-009-18", "009-07", "prises-en-charge", "L’intérêt de l’enfant", "unique", 2,
    "Parents opposés à un geste qui sauve leur enfant : que prévoit la loi ?",
    ["Délivrer les soins indispensables"],
    ["Danger pour la santé du mineur", "Procureur informé"],
    "Conduite",
    "Le médecin cherche d’abord à convaincre si le délai le permet.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Délivrer les soins indispensables", "Attendre la majorité", "Suivre le choix des parents", "Obtenir l’accord des grands-parents")))
C(Carte("v71-009-19", "009-07", "prises-en-charge", "Écrire pour plus tard", "unique", 1,
    "Quel document garde la voix d’un patient qui ne peut plus parler ?",
    ["Directives anticipées"],
    ["Révocables à tout moment", "Sans limite de durée"],
    "Document",
    "Elles s’imposent au médecin, sauf urgence ou caractère inapproprié.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Directives anticipées", "Consentement opératoire", "Testament notarié", "Lettre de sortie")))
C(Carte("v71-009-20", "009-07", "prises-en-charge", "Partir quand même", "unique", 1,
    "Patient qui quitte les urgences malgré les risques expliqués : quelle trace écrite ?",
    ["Attestation signée"],
    ["Risques expliqués avant", "À défaut, mention au dossier"],
    "Trace",
    "Elle ne décharge pas le médecin d’avoir informé clairement.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Attestation signée", "Plainte au procureur", "Certificat d’hospitalisation", "Main courante")))
C(Carte("v71-009-21", "009-11", "prises-en-charge", "Protéger dès aujourd’hui", "unique", 2,
    "Patient confus qui dilapide ses biens : quelle formalité pour la sauvegarde médicale ?",
    ["Déclaration au procureur"],
    ["Un an renouvelable une fois", "Avis d’un psychiatre hors hôpital"],
    "Formalité",
    "La personne garde ses droits, mais ses actes sont contestables.",
    ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr"), saisie=unique("+Déclaration au procureur", "Jugement du tribunal", "Vote du conseil de famille", "Acte notarié")))
C(Carte("v71-009-22", "009-11", "prises-en-charge", "Un certificat particulier", "unique", 2,
    "Tenue par le procureur, honoraires non remboursés : qui certifie ?",
    ["Médecin inscrit sur liste"],
    ["Tenue par le procureur", "Honoraires non remboursés"],
    "Rédacteur",
    "Il peut demander l’avis du médecin traitant.",
    ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin inscrit sur liste", "Médecin traitant au choix", "Médecin du travail", "Médecin conseil de l’assurance")))
C(Carte("v71-009-23", "009-11", "prises-en-charge", "Ni libre ni remplacée", "unique", 2,
    "Curatélaire qui vend son appartement : quel degré d’autonomie ?",
    ["Assistée pour les actes importants"],
    ["Achats courants seule", "Double signature pour une vente"],
    "Situation",
    "Le curateur ne se substitue pas à la personne.",
    ("Code civil · Majeurs protégés, articles 415 à 495 (loi du 5 mars 2007)", "https://www.legifrance.gouv.fr"), saisie=unique("+Assistée pour les actes importants", "Représentée pour tous les actes", "Libre de tous ses actes", "Privée de tous les actes civils")))
C(Carte("v71-009-24", "009-13", "sante-publique", "Un vote à Versailles", "unique", 1,
    "IVG et loi fondamentale : que s’est-il passé en 2024 ?",
    ["Liberté inscrite dans la Constitution"],
    ["Congrès", "Mars"],
    "Événement",
    "Le délai légal reste de 14 semaines de grossesse.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Liberté inscrite dans la Constitution", "Délai porté à 20 semaines", "Clause de conscience supprimée", "Remboursement réduit")))
C(Carte("v71-009-25", "009-13", "sante-publique", "Un secret bien gardé", "unique", 1,
    "IVG en France : comment une mineure peut-elle avorter ?",
    ["Sans autorisation parentale"],
    ["Secret gardé", "Adulte de son choix"],
    "Condition",
    "Elle est accompagnée par un majeur de son choix.",
    ("Code de la santé publique · Droits des malades (loi du 4 mars 2002), loi Claeys-Leonetti du 2 février 2016", "https://www.legifrance.gouv.fr"), saisie=unique("+Sans autorisation parentale", "Sans entretien psychosocial", "Sans majeur accompagnant", "Sans son propre accord")))
