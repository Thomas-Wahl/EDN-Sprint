"""Item 140 · Soins palliatifs pluridisciplinaires. Accompagnement de la personne malade et de son entourage."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEMP = ("Collège national des enseignants pour la formation universitaire en soins palliatifs · Référentiel, items 139-140", "https://www.sfap.org")
LOI = ("Loi n° 2016-87 du 2 février 2016 créant de nouveaux droits en faveur des malades et des personnes en fin de vie (Claeys-Leonetti)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[140], theme={140: "prevention"}, icone={140: "care"}, etiquette={140: "Soins palliatifs et accompagnement"})
C = LOT.cartes.append

C(Carte("palc-proportionnalite", "140-01", "methodologie", "Proportionnalité des soins", "multi", 2,
    "Situations imposant une réflexion sur la proportionnalité des traitements ?",
    ["Maladie grave évolutive avec traitement lourd"],
    ["Loi Claeys-Leonetti", "Qualité de vie"],
    "Obstination déraisonnable",
    "Une démarche réflexive sur la proportionnalité des investigations et des traitements s’impose quand leur bénéfice attendu devient incertain au regard de leur poids : maladie grave évolutive ou terminale, défaillances d’organe multiples, grand âge avec polypathologie, réanimation prolongée, nutrition ou hydratation artificielles, demande de limitation par le patient. La loi interdit l’obstination déraisonnable (traitements inutiles, disproportionnés ou n’ayant d’autre effet que le maintien artificiel de la vie) ; la nutrition et l’hydratation artificielles sont des traitements.",
    LOI, saisie=multiple("+Maladie grave évolutive", "+Défaillances d’organe multiples", "+Réanimation prolongée", "+Demande du patient de limiter les soins", "Infection bénigne chez un sujet jeune", "Entorse de cheville du sportif")))
C(Carte("palc-communication", "140-02", "methodologie", "Communiquer lors du passage en soins palliatifs", "truefalse", 2,
    "Vrai ou faux sur l’annonce du passage à une visée palliative ?",
    ["Explorer ce que le patient sait et souhaite"],
    ["Espoir", "Progressivité"],
    "Annonce",
    "Communiquer sur le passage à une visée palliative : préparer l’entretien, explorer ce que le patient sait et souhaite savoir, informer progressivement et honnêtement, avec des mots simples, sans abandonner (« on ne peut plus guérir, mais on peut encore beaucoup soigner »), laisser place aux émotions, recentrer sur les objectifs de confort et de qualité de vie, recueillir les souhaits (directives anticipées, personne de confiance, lieu de fin de vie), associer les proches avec l’accord du patient, préserver un espoir réaliste.",
    CEMP, saisie=vrai_faux("V L’information est progressive et adaptée | L’information est donnée d’emblée en totalité", "V On recueille les souhaits du patient | Les souhaits du patient ne sont pas recueillis", "F On cache la situation au patient", "F Le passage en soins palliatifs signifie l’arrêt des soins | Le passage en soins palliatifs ne signifie pas l’arrêt des soins")))
C(Carte("palc-adaptation", "140-03", "mecanismes", "Mécanismes psycho-adaptatifs", "multi", 2,
    "Mécanismes de défense du patient atteint de maladie grave ?",
    ["Déni"],
    ["Retour à un état antérieur", "Mobilisation"],
    "Protéger",
    "Mécanismes psycho-adaptatifs du patient : mécanismes de défense inconscients (déni, isolation, déplacement, projection agressive, régression, maîtrise, sublimation, combativité, ambivalence) et stratégies d’ajustement conscientes (coping). Ils évoluent dans le temps et protègent de l’angoisse ; le soignant les respecte sans les forcer, mais repère ceux qui deviennent délétères. Le modèle des étapes du deuil de Kübler-Ross (déni, colère, marchandage, dépression, acceptation) est illustratif et non linéaire.",
    CEMP, saisie=multiple("+Déni", "+Projection agressive", "+Régression", "+Combativité", "Mensonge du soignant", "Hyperthymie")))
C(Carte("palc-refus", "140-04", "methodologie", "Refus de traitement", "truefalse", 1,
    "Vrai ou faux sur le refus de traitement par un patient ?",
    ["Le médecin respecte la volonté du patient informé"],
    ["Délai de réflexion", "Traçabilité"],
    "Respect",
    "Refus de traitement (loi Kouchner 2002, loi Claeys-Leonetti 2016) : toute personne a le droit de refuser ou de ne pas recevoir un traitement. Le médecin doit respecter la volonté de la personne après l’avoir informée des conséquences de ses choix et de leur gravité ; il peut faire appel à un autre membre du corps médical ; le patient doit réitérer sa décision dans un délai raisonnable ; la décision est inscrite dans le dossier. Le médecin sauvegarde la dignité et dispense les soins palliatifs. Repères cliniques : rechercher une dépression, une douleur non contrôlée, une incompréhension, une pression extérieure.",
    LOI, saisie=vrai_faux("V Le refus est respecté après information | Le refus est ignoré", "V La décision est tracée dans le dossier | La décision n’a pas à être tracée", "F Le médecin peut passer outre le refus d’un patient lucide", "F Le refus entraîne l’arrêt des soins palliatifs | Le refus n’interrompt pas les soins palliatifs")))
C(Carte("palc-souhait-mourir", "140-05", "methodologie", "Souhait de mourir", "multi", 2,
    "Attitudes face à un patient qui exprime le souhait de mourir ?",
    ["Accueillir et explorer la demande"],
    ["Explorer la demande", "Humeur"],
    "Explorer",
    "Face à un souhait de mourir : accueillir la parole sans jugement, explorer le sens de la demande (souffrance physique non soulagée, souffrance psychique, sentiment d’être un fardeau, peur de l’avenir, perte de dignité, dépression), réévaluer et traiter les symptômes, proposer un soutien psychologique, rappeler le cadre légal (pas d’euthanasie ni de suicide assisté dans la loi Claeys-Leonetti ; possibilité de sédation profonde et continue dans des conditions précises), en discuter en équipe. Le souhait est souvent fluctuant. Divergence : un texte sur l’aide à mourir est débattu au Parlement depuis 2025 ; le référentiel EDN reste fondé sur la loi de 2016.",
    LOI, saisie=multiple("+Accueillir la demande sans jugement", "+Rechercher une souffrance non soulagée", "+Rechercher une dépression", "+En discuter en équipe", "Prescrire une injection létale", "Ignorer la demande")))
C(Carte("palc-ethique", "140-06", "sante-publique", "Questions éthiques et légales en fin de vie", "match", 2,
    "Associez chaque dispositif de la loi Claeys-Leonetti à sa définition.",
    ["Directives anticipées → volontés écrites du patient"],
    ["Personne de confiance", "Sédation"],
    "Loi 2016",
    "Loi Claeys-Leonetti (2016) : interdiction de l’obstination déraisonnable ; directives anticipées (volontés écrites sur la fin de vie, sans limite de validité, révisables, s’imposant au médecin sauf urgence vitale le temps de l’évaluation ou si manifestement inappropriées, après procédure collégiale) ; personne de confiance (témoignage prioritaire sur la volonté du patient hors d’état de s’exprimer) ; sédation profonde et continue maintenue jusqu’au décès, associée à l’analgésie et à l’arrêt des traitements de maintien en vie, à la demande du patient (affection grave et incurable, pronostic vital engagé à court terme, souffrance réfractaire, ou arrêt d’un traitement engageant le pronostic vital) ou en cas d’arrêt des traitements chez un patient qui ne peut s’exprimer.",
    LOI, saisie=appariement(("Directives anticipées", "Volontés écrites du patient"), ("Personne de confiance", "Témoigne de la volonté du patient"), ("Sédation profonde et continue", "Maintenue jusqu’au décès"), ("Obstination déraisonnable", "Traitements disproportionnés interdits"))))
C(Carte("palc-accompagner", "140-07", "prises-en-charge", "Accompagner le patient et son entourage", "multi", 1,
    "Repères pour accompagner une personne en fin de vie et ses proches ?",
    ["Disponibilité et écoute"],
    ["Entourage", "Associations"],
    "Présence",
    "Repères : disponibilité, écoute active, présence, respect du rythme et des valeurs du patient, soins de confort, attention aux besoins spirituels et existentiels, information et soutien des proches (épuisement des aidants, congé de proche aidant et allocation journalière d’accompagnement d’une personne en fin de vie), interventions de bénévoles d’accompagnement, préparation au deuil, accompagnement des enfants, recours aux équipes mobiles de soins palliatifs, prise en compte des souhaits sur le lieu de décès.",
    CEMP, saisie=multiple("+Disponibilité et écoute", "+Soutien des aidants", "+Bénévoles d’accompagnement", "+Préparation au deuil", "Limiter les visites des proches", "Cacher le diagnostic aux proches")))
C(Carte("palc-deliberation", "140-08", "methodologie", "Délibération et décision collégiale", "order", 2,
    "Ordonnez la procédure collégiale de limitation des traitements chez un patient qui ne peut s’exprimer.",
    ["Recueillir la volonté du patient"],
    ["Consultant", "Traçabilité"],
    "Procédure collégiale",
    "Procédure collégiale (patient hors d’état d’exprimer sa volonté) : engagée par le médecin en charge ; recherche de la volonté du patient (directives anticipées, puis témoignage de la personne de confiance, puis des proches) ; concertation avec l’équipe de soins et avis motivé d’au moins un médecin consultant, sans lien hiérarchique ; décision prise par le médecin en charge, motivée ; information de la personne de confiance ou des proches ; inscription dans le dossier. La délibération éthique distingue faits, valeurs en conflit, options possibles et leurs conséquences.",
    LOI, saisie=ordre("Recueillir la volonté du patient", "Concertation avec l’équipe", "Avis d’un médecin consultant", "Décision motivée du médecin en charge", "Information des proches et traçabilité")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("palc-i-ada2", "140-03", "methodologie", "Défense ou coping", "match", 4,
    "Notion et caractéristique : appariez.",
    ["Appariement"],
    ["Patient", "Soignant"],
    "Adaptation",
    "Mécanismes de défense : inconscients, protègent de l’angoisse. Stratégies d’ajustement (coping) : conscientes. Modèle de Kübler-Ross : étapes du deuil (déni, colère, marchandage, dépression, acceptation), non linéaires.",
    CEMP, saisie=appariement(("Mécanisme de défense", "Inconscient"), ("Coping", "Stratégie consciente"), ("Modèle de Kübler-Ross", "Étapes du deuil"))))
C(Carte("palc-i-ada3", "140-03", "prises-en-charge", "Attitude face au déni", "unique", 4,
    "Patient dans le déni de sa maladie grave : attitude ?",
    ["Respecter sans forcer"],
    ["Délétère", "Inconscient"],
    "Défense",
    "Les mécanismes de défense protègent le patient : le soignant les respecte sans les forcer, mais repère ceux qui deviennent délétères (refus de soins, mise en danger) et propose un accompagnement.",
    CEMP, saisie=unique("+Respecter sans forcer", "Confronter le patient rapidement", "Informer la famille à sa place", "Prescrire un antidépresseur")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("palc-l-col1", "140-08", "sante-publique", "Procédure collégiale", "order", 3,
    "Patient hors d’état d’exprimer sa volonté : ordre de recherche ?",
    ["Directives anticipées", "Personne de confiance", "Famille ou proches"],
    ["Fin de vie", "Volonté"],
    "Hiérarchie",
    "Procédure collégiale : concertation avec l’équipe et avis motivé d’au moins un médecin consultant sans lien hiérarchique ; recherche de la volonté du patient : directives anticipées, puis témoignage de la personne de confiance, à défaut de la famille ou des proches. La délibération éthique distingue faits, valeurs et normes.",
    LOI, saisie=ordre("Directives anticipées", "Personne de confiance", "Famille ou proches")))
C(Carte("palc-l-pro1", "140-01", "sante-publique", "Obstination déraisonnable", "truefalse", 3,
    "Proportionnalité des soins : vrai ou faux ?",
    ["Évaluer"],
    ["Fin de vie", "Loi"],
    "Proportionnalité",
    "Une démarche réflexive sur la proportionnalité des investigations et des traitements s’impose quand leur bénéfice attendu devient incertain au regard de leur poids (grand âge avec polypathologie, maladie évoluée). La loi interdit l’obstination déraisonnable : actes inutiles, disproportionnés ou n’ayant d’autre effet que le maintien artificiel de la vie. La nutrition et l’hydratation artificielles sont des traitements.",
    LOI, saisie=vrai_faux("V Nutrition artificielle = traitement | Nutrition artificielle = soin de base intouchable", "V Obstination déraisonnable interdite | Obstination déraisonnable recommandée", "V Pertinente en polypathologie du grand âge | Réservée à l’enfant")))
C(Carte("palc-l-mou1", "140-05", "sante-publique", "Souhait de mourir", "multiple", 3,
    "Patient exprimant un souhait de mourir : attitude ?",
    ["Explorer le sentiment d’être un fardeau", "Proposer un soutien psychologique", "Rechercher une souffrance non soulagée"],
    ["Fin de vie", "Écoute"],
    "Attitude",
    "Face à un souhait de mourir : écouter sans jugement, explorer ses motifs (douleur, sentiment d’être un fardeau, dépression, peur), proposer un soutien psychologique et les soins palliatifs. Pas d’euthanasie ni de suicide assisté dans la loi Claeys-Leonetti ; un texte sur l’aide à mourir est débattu au Parlement depuis 2025, le référentiel EDN reste fondé sur la loi de 2016.",
    CEMP, saisie=multiple("+Explorer le sentiment d’être un fardeau", "+Proposer un soutien psychologique", "+Rechercher une souffrance non soulagée", "Prescrire un produit létal", "Changer de sujet")))
C(Carte("palc-l-da1", "140-06", "sante-publique", "Directives anticipées", "truefalse", 3,
    "Directives anticipées et fin de vie : vrai ou faux ?",
    ["Évaluer"],
    ["Volonté", "Loi 2016"],
    "Règles",
    "Les directives anticipées s’imposent au médecin, sauf urgence vitale le temps de l’évaluation et si elles sont manifestement inappropriées (après procédure collégiale). La personne de confiance a un témoignage prioritaire sur la volonté du patient hors d’état de s’exprimer. Sédation profonde et continue possible si pronostic vital engagé à court terme ou arrêt d’un traitement engageant le pronostic vital.",
    LOI, saisie=vrai_faux("V S’imposent au médecin | Simple avis consultatif", "V Exception : urgence vitale le temps d’évaluer | Exception : désaccord de la famille", "V Témoignage prioritaire de la personne de confiance | Témoignage prioritaire du conjoint")))
C(Carte("palc-l-ref1", "140-04", "sante-publique", "Refus de traitement", "truefalse", 3,
    "Refus d’un traitement vital : réitération, vrai ou faux ?",
    ["Évaluer"],
    ["Consentement", "Loi"],
    "Repères",
    "Toute personne a le droit de refuser ou de ne pas recevoir un traitement (loi Kouchner 2002, Claeys-Leonetti 2016). Le médecin informe des conséquences ; si le refus met la vie en danger, le patient doit réitérer sa décision dans un délai raisonnable et le médecin peut faire appel à un autre membre du corps médical. Le médecin sauvegarde la dignité et dispense les soins palliatifs.",
    LOI, saisie=vrai_faux("V Réitération dans un délai raisonnable | Refus définitif dès la première expression", "V Appel possible à un confrère | Interdiction de solliciter un confrère", "V Soins palliatifs maintenus | Arrêt des soins de confort")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("palc-a-acc1", "140-07", "prises-en-charge", "Accompagner en fin de vie", "multiple", 2,
    "Maladie grave : repères d’accompagnement ?",
    ["Soins de confort", "Attention aux besoins spirituels", "Souhaits sur le lieu de décès"],
    ["Présence", "Entourage"],
    "Accompagnement",
    "Accompagner : présence, respect du rythme du patient, soins de confort, attention aux besoins spirituels, soutien de l’entourage, prise en compte des souhaits sur le lieu de décès, recours aux équipes mobiles de soins palliatifs.",
    CEMP, saisie=multiple("+Soins de confort", "+Attention aux besoins spirituels", "+Souhaits sur le lieu de décès", "Examens de dépistage", "Réduction des visites")))
C(Carte("palc-a-acc2", "140-07", "prises-en-charge", "Équipe mobile de soins palliatifs", "unique", 2,
    "Patient en soins palliatifs en service de médecine : renfort ?",
    ["Équipe mobile de soins palliatifs"],
    ["Conseil", "Confort"],
    "Ressources",
    "L’équipe mobile de soins palliatifs conseille et soutient les équipes, le patient et ses proches, sans se substituer au médecin référent.",
    CEMP, saisie=unique("+Équipe mobile de soins palliatifs", "SMUR", "Unité de soins intensifs", "Centre antipoison")))
C(Carte("palc-a-com1", "140-02", "methodologie", "Communication en situation palliative", "multiple", 3,
    "Annonce du passage en soins palliatifs : repères ?",
    ["Laisser place aux émotions", "Recentrer sur le confort", "Préserver un espoir réaliste"],
    ["Entretien", "Proches"],
    "Communication",
    "Préparer l’entretien, parler avec des mots simples, laisser place aux émotions, recentrer sur les objectifs de confort, associer les proches avec l’accord du patient, préserver un espoir réaliste.",
    CEMP, saisie=multiple("+Laisser place aux émotions", "+Recentrer sur le confort", "+Préserver un espoir réaliste", "Annoncer par téléphone", "Informer les proches avant le patient")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("palc-y2-mec1", "140-03", "signes", "Mécanismes de défense du patient", "match", 2,
    "Associer chaque mécanisme psycho-adaptatif à sa description.",
    ["Appariement"],
    ["Maladie grave", "Défense"],
    "Défenses",
    "Mécanismes psycho-adaptatifs : déni (refus de la réalité), isolation (récit sans émotion), projection agressive, régression, maîtrise, sublimation, combativité ; ils protègent de l’angoisse et évoluent dans le temps ; le soignant les respecte mais repère ceux qui deviennent délétères (refus de soins, mise en danger).",
    CEMP, saisie=appariement(("Déni", "Refus de la réalité"), ("Isolation", "Récit sans émotion"), ("Régression", "Dépendance infantile"), ("Projection agressive", "Colère envers l’équipe"))))
C(Carte("v71-140-01", "140-08", "sante-publique", "Limitation des traitements", "unique", 8,
    "Hôpital public, famille opposée à un arrêt des traitements : quel tribunal saisir ?",
    ["Tribunal administratif"],
    ["Référé-liberté", "Décision médicale contestée"],
    "Juridiction",
    "Le référé-liberté est jugé en quelques jours. En clinique privée, on saisit le juge judiciaire.",
    ("Loi n° 2016-87 du 2 février 2016 créant de nouveaux droits en faveur des malades et des personnes en fin de vie (Claeys-Leonetti)", "https://www.legifrance.gouv.fr"), saisie=unique("+Tribunal administratif", "Tribunal correctionnel", "Conseil de prud’hommes", "Cour d’assises")))
C(Carte("v71-140-02", "140-08", "sante-publique", "Procédure collégiale", "unique", 6,
    "Procédure collégiale : quel lien hiérarchique avec le médecin consultant ?",
    ["Aucun"],
    ["Avis motivé", "Indépendance"],
    "Lien",
    "Son avis doit être libre. Le médecin en charge reste celui qui décide.",
    ("Loi n° 2016-87 du 2 février 2016 créant de nouveaux droits en faveur des malades et des personnes en fin de vie (Claeys-Leonetti)", "https://www.legifrance.gouv.fr"), saisie=unique("+Aucun", "Il est le chef de service", "Il est l’interne", "Il est le directeur")))
C(Carte("v71-140-03", "140-08", "sante-publique", "Juge de l’hôpital", "unique", 7,
    "Quel juge contrôle une décision d’arrêt des soins prise dans un CHU ?",
    ["Tribunal administratif"],
    ["Référé-liberté", "Service public"],
    "Juge",
    "En clinique privée, c’est le tribunal judiciaire. Le Conseil d’État juge en appel.",
    ("Loi n° 2016-87 du 2 février 2016 créant de nouveaux droits en faveur des malades et des personnes en fin de vie (Claeys-Leonetti)", "https://www.legifrance.gouv.fr"), saisie=unique("+Tribunal administratif", "Tribunal de police", "Conseil de prud’hommes", "Cour d’assises")))
C(Carte("v71-140-04", "140-03", "prises-en-charge", "Il ne veut pas savoir", "unique", 2,
    "Cancer métastatique, « ce n’est qu’un kyste », dit-il : quelle attitude ?",
    ["Respecter sans forcer"],
    ["Mécanisme de défense", "Rester disponible"],
    "Attitude",
    "On explore ce qu’il sait et souhaite savoir.",
    ("Collège national des enseignants pour la formation universitaire en soins palliatifs · Référentiel, items 139-140", "https://www.sfap.org"), saisie=unique("+Respecter sans forcer", "Répéter le mot cancer", "Convoquer la famille", "Demander un avis psychiatrique d’office")))
C(Carte("v71-140-05", "140-07", "sante-publique", "Rester assis à côté", "unique", 1,
    "Accompagner un mourant : quelle attitude soignante passe avant les gestes techniques ?",
    ["La disponibilité et l’écoute"],
    ["Temps", "Présence"],
    "Attitude",
    "Le soutien des proches et des aidants en fait partie.",
    ("Collège national des enseignants pour la formation universitaire en soins palliatifs · Référentiel, items 139-140", "https://www.sfap.org"), saisie=unique("+La disponibilité et l’écoute", "La rapidité et l’efficacité", "La neutralité et le silence prescrit", "La fermeté et la distance")))
C(Carte("v71-140-06", "140-07", "sante-publique", "Des gens en plus", "unique", 1,
    "Fin de vie : quels intervenants non soignants offrent une présence aux malades ?",
    ["Des bénévoles d’accompagnement"],
    ["Association", "Convention"],
    "Intervenants",
    "Ils sont formés et ne remplacent ni soignants ni famille.",
    ("Collège national des enseignants pour la formation universitaire en soins palliatifs · Référentiel, items 139-140", "https://www.sfap.org"), saisie=unique("+Des bénévoles d’accompagnement", "Des visiteurs médicaux", "Des délégués syndicaux", "Des experts judiciaires")))
C(Carte("v71-140-07", "140-07", "sante-publique", "Croire, douter, prier", "unique", 2,
    "Maladie grave : à quels besoins répond l’aumônier de l’hôpital ?",
    ["Aux besoins spirituels"],
    ["Sens de la vie", "Rites"],
    "Besoins",
    "Ils existent aussi chez les personnes non croyantes.",
    ("Collège national des enseignants pour la formation universitaire en soins palliatifs · Référentiel, items 139-140", "https://www.sfap.org"), saisie=unique("+Aux besoins spirituels", "Aux besoins nutritionnels", "Aux besoins financiers", "Aux besoins juridiques")))
C(Carte("v71-140-08", "140-08", "prises-en-charge", "Un regard extérieur", "unique", 2,
    "Procédure collégiale : quel avis extérieur au service est obligatoire ?",
    ["L’avis d’un médecin consultant"],
    ["Sans lien hiérarchique", "Motivé"],
    "Avis",
    "Le médecin en charge décide et inscrit ses raisons dans le dossier.",
    ("Loi n° 2016-87 du 2 février 2016 créant de nouveaux droits en faveur des malades et des personnes en fin de vie (Claeys-Leonetti)", "https://www.legifrance.gouv.fr"), saisie=unique("+L’avis d’un médecin consultant", "L’avis d’un juge", "L’avis d’un prêtre", "L’avis d’un psychologue scolaire")))
C(Carte("v71-140-09", "140-08", "prises-en-charge", "Si elle ne peut plus parler", "unique", 2,
    "Patient incapable de s’exprimer, sans écrit : qui consulter avant la famille ?",
    ["La personne de confiance"],
    ["Désignation par écrit", "Témoignage prioritaire"],
    "Qui",
    "Son témoignage prévaut sur tout autre.",
    ("Loi n° 2016-87 du 2 février 2016 créant de nouveaux droits en faveur des malades et des personnes en fin de vie (Claeys-Leonetti)", "https://www.legifrance.gouv.fr"), saisie=unique("+La personne de confiance", "Le voisin le plus proche", "Le notaire", "Le maire")))
