"""Item 141 · Sédation pour détresse en phase terminale, demandes d’euthanasie et de suicide assisté."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFAP = ("SFAP · Référentiel de soins palliatifs (item 141) ; HAS · Sédation profonde et continue maintenue jusqu’au décès (2018, actualisé 2020)", "https://www.has-sante.fr")
LOI = ("Loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti), Code de la santé publique L1110-5-2", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[141], theme={141: "geriatrie"}, icone={141: "care"}, etiquette={141: "Sédation et demandes de mort"})
C = LOT.cartes.append

C(Carte("sedx-distinction", "141-01", "sante-publique", "Sédation et euthanasie", "match", 2,
    "Associez chaque pratique à son intention.",
    ["Euthanasie → provoquer délibérément la mort"],
    ["Sédation", "Suicide assisté"],
    "Intention et moyen",
    "Sédation pour détresse : diminuer la vigilance pour soulager une souffrance réfractaire ; la mort survient du fait de la maladie. Sédation profonde et continue maintenue jusqu’au décès (SPCMJD, loi de 2016) : altération de la conscience maintenue, associée à l’analgésie et à l’arrêt des traitements de maintien en vie. Euthanasie : acte d’un tiers provoquant délibérément la mort à la demande du patient (interdite en France, qualifiée pénalement d’homicide ou d’empoisonnement). Suicide assisté : le patient s’administre lui-même un produit létal fourni par un tiers (interdit en France). Divergence : une proposition de loi sur l’« aide à mourir » est en débat au Parlement depuis 2025 ; le référentiel EDN suit le droit en vigueur.",
    LOI, saisie=appariement(("Sédation pour détresse", "Soulager une souffrance réfractaire"), ("Euthanasie", "Provoquer la mort par un tiers"), ("Suicide assisté", "Le patient s’administre le produit"), ("Arrêt de l’obstination déraisonnable", "Ne pas prolonger artificiellement la vie"))))
C(Carte("sedx-legal", "141-01", "sante-publique", "Statut légal en France", "truefalse", 2,
    "Vrai ou faux sur le droit français de la fin de vie ?",
    ["La SPCMJD est un droit encadré"],
    ["Loi de 2016", "Loi de 2026"],
    "Claeys-Leonetti",
    "La sédation profonde et continue maintenue jusqu’au décès (loi Claeys-Leonetti de 2016) est un droit du patient, sous conditions, après procédure collégiale : son intention est de soulager, non de faire mourir. La loi du 19 août 2026 crée en plus un droit à l’aide à mourir, sous cinq conditions ; son application attend les décrets. Hors de ce cadre, donner la mort reste interdit.",
    LOI, saisie=vrai_faux("V La SPCMJD est un droit encadré | La SPCMJD est interdite en France", "V Une loi de 2026 crée un droit à l’aide à mourir | L’aide à mourir n’est prévue par aucune loi", "F Une souffrance psychologique seule ouvre l’aide à mourir | Une souffrance psychologique seule n’ouvre pas l’aide à mourir", "F La sédation a pour but de provoquer la mort | La sédation a pour but de soulager")))
C(Carte("sedx-ancien", "141-01", "sante-publique", "Loi Leonetti 2005 et Claeys-Leonetti 2016", "sort", 3,
    "Directives anticipées et sédation : ancienne règle ou règle actuelle ?",
    ["Actuelle : directives anticipées contraignantes"],
    ["2005", "2016"],
    "Loi de 2016",
    "Loi Leonetti (2005) : interdiction de l’obstination déraisonnable, directives anticipées valables 3 ans et seulement consultatives, pas de droit à la sédation profonde. Loi Claeys-Leonetti (2016, règle actuelle) : directives anticipées sans limite de durée, révisables, s’imposant au médecin (sauf urgence vitale le temps de l’évaluation ou si manifestement inappropriées, après procédure collégiale) ; droit à la SPCMJD ; nutrition et hydratation artificielles reconnues comme des traitements pouvant être arrêtés ; avis de la personne de confiance prévalant sur tout autre témoignage.",
    LOI, saisie=tri("Ancienne règle", "Règle actuelle", a=["Directives anticipées valables 3 ans", "Directives seulement consultatives"], b=["Directives sans limite de durée", "Directives s’imposant au médecin", "Droit à la sédation profonde et continue", "Nutrition artificielle = traitement"])))
C(Carte("sedx-indications", "141-02", "prises-en-charge", "Indications de la SPCMJD", "multi", 3,
    "Indications de la sédation profonde et continue jusqu’au décès ?",
    ["Souffrance réfractaire, pronostic à court terme"],
    ["Volonté du patient", "Incapacité à s’exprimer"],
    "Trois situations",
    "SPCMJD (art. L1110-5-2) : 1) patient atteint d’une affection grave et incurable, pronostic vital engagé à court terme (heures à quelques jours), avec souffrance réfractaire aux traitements ; 2) patient demandant l’arrêt d’un traitement, cet arrêt engageant son pronostic vital à court terme et risquant d’entraîner une souffrance insupportable ; 3) patient hors d’état d’exprimer sa volonté, au titre du refus de l’obstination déraisonnable, en cas d’arrêt des traitements de maintien en vie. Les sédations proportionnées, transitoires ou intermittentes (crise hémorragique, détresse respiratoire asphyxique) restent possibles hors de ce cadre.",
    SFAP, saisie=multiple("+Souffrance réfractaire, pronostic à court terme", "+Arrêt d’un traitement vital demandé par le patient", "+Arrêt des traitements chez un patient hors d’état de s’exprimer", "Dépression sans maladie grave", "Pronostic de plusieurs mois")))
C(Carte("sedx-midazolam", "141-02", "medicaments", "Médicament de la sédation", "single", 2,
    "Molécule de première intention pour la sédation en phase terminale ?",
    ["Midazolam"],
    ["Benzodiazépine", "Titration"],
    "Hypnotique",
    "Le midazolam (benzodiazépine à demi-vie courte, voie intraveineuse ou sous-cutanée, titration puis entretien) est la molécule de référence ; alternatives en cas d’échec : neuroleptiques sédatifs (lévomépromazine), propofol à l’hôpital. Les opioïdes ne sont pas des agents de sédation : ils traitent la douleur et la dyspnée et sont poursuivis. Le midazolam peut être prescrit et dispensé en ville pour une SPCMJD à domicile. Surveillance par une échelle de vigilance (Richmond, RASS).",
    SFAP, saisie=unique("+Midazolam", "Morphine", "Halopéridol", "Chlorure de potassium")))
C(Carte("sedx-euthanasie", "141-03", "prises-en-charge", "Demande d’euthanasie", "multi", 2,
    "Attitude devant une demande d’euthanasie ?",
    ["Écouter et explorer la demande"],
    ["Demande à décoder", "Ne pas répondre par l’acte"],
    "Accueillir",
    "Repères : accueillir la demande sans jugement ni banalisation, l’explorer (souffrance physique non soulagée, dépression, sentiment d’être un fardeau, peur de l’agonie, perte de sens), réévaluer et traiter les symptômes, rechercher un trouble dépressif, informer du cadre légal (euthanasie interdite, droit au refus de traitement, SPCMJD sous conditions, directives anticipées, personne de confiance), garantir le non-abandon, faire appel à l’équipe de soins palliatifs, réévaluer régulièrement : les demandes fluctuent.",
    SFAP, saisie=multiple("+Explorer la souffrance sous-jacente", "+Rechercher une dépression", "+Informer du cadre légal", "Refuser d’en parler", "Prescrire un produit létal")))
C(Carte("sedx-suicide", "141-04", "prises-en-charge", "Demande de suicide assisté", "multi", 3,
    "Repères devant une demande de suicide assisté ?",
    ["Évaluer le risque suicidaire"],
    ["Interdit en France", "Dépression"],
    "Sécurité et écoute",
    "Devant une demande de suicide assisté : écoute, exploration des motifs, évaluation du risque suicidaire et recherche d’un trouble psychiatrique curable, réévaluation des symptômes, information sur le cadre légal (assistance au suicide interdite en France ; en Suisse, l’assistance au suicide sans motif égoïste n’est pas punissable ; d’autres pays l’encadrent), sur les alternatives (refus de traitement, SPCMJD si conditions remplies), maintien du lien. Le médecin ne peut ni fournir le produit ni en faciliter l’accès.",
    SFAP, saisie=multiple("+Évaluer le risque suicidaire", "+Proposer les alternatives légales", "+Maintenir le lien de soin", "Prescrire un barbiturique à dose létale", "Rompre le suivi")))
C(Carte("sedx-demande", "141-05", "prises-en-charge", "Demande de sédation", "order", 3,
    "Ordonnez la démarche devant une demande de SPCMJD.",
    ["Vérifier les conditions légales"],
    ["Procédure collégiale", "Traçabilité"],
    "Collégialité",
    "Demande de SPCMJD : vérifier les conditions légales (maladie grave et incurable, pronostic à court terme, souffrance réfractaire ou arrêt de traitement vital), s’assurer du caractère libre, éclairé et réitéré de la demande, procédure collégiale (médecin, équipe, avis motivé d’au moins un médecin consultant extérieur sans lien hiérarchique), information du patient et des proches, décision motivée inscrite au dossier, mise en œuvre avec analgésie et arrêt des traitements de maintien en vie, accompagnement des proches.",
    SFAP, saisie=ordre("Vérifier les conditions légales", "Procédure collégiale", "Décision motivée au dossier", "Sédation avec analgésie", "Accompagnement des proches")))
C(Carte("sedx-ressources", "141-06", "prises-en-charge", "Équipes ressources en soins palliatifs", "match", 2,
    "Associez chaque ressource palliative à son rôle.",
    ["EMSP → conseil aux équipes hospitalières"],
    ["USP", "LISP"],
    "Gradation",
    "Gradation des soins palliatifs : niveau 1, soins dans tout service ou à domicile par les équipes habituelles ; lits identifiés de soins palliatifs (LISP) dans les services confrontés à des fins de vie fréquentes ; unités de soins palliatifs (USP) pour les situations les plus complexes ; équipes mobiles de soins palliatifs (EMSP, conseil et soutien, sans prescription) ; réseaux et équipes d’appui, hospitalisation à domicile (HAD) ; équipes ressources régionales de soins palliatifs pédiatriques. Bénévoles d’accompagnement formés.",
    SFAP, saisie=appariement(("EMSP", "Conseil aux équipes, sans prescrire"), ("USP", "Situations les plus complexes"), ("LISP", "Lits dans un service non dédié"), ("HAD", "Soins techniques au domicile"))))
C(Carte("sedx-collegiale", "141-07", "methodologie", "Procédure collégiale", "multi", 3,
    "Caractéristiques de la procédure collégiale ?",
    ["Avis d’un médecin consultant extérieur"],
    ["Soignants", "Responsabilité médicale"],
    "Délibération",
    "Procédure collégiale (art. R4127-37-2) : concertation avec l’équipe de soins et avis motivé d’au moins un médecin appelé comme consultant, sans lien hiérarchique avec le médecin en charge ; recueil des directives anticipées, à défaut du témoignage de la personne de confiance, à défaut de la famille ou des proches. La décision finale revient au médecin en charge du patient, elle est motivée et inscrite dans le dossier, et la personne de confiance ou les proches en sont informés. Délibération éthique : finalité, proportionnalité, respect de l’autonomie.",
    LOI, saisie=multiple("+Avis d’un médecin consultant extérieur", "+Concertation avec l’équipe soignante", "+Décision motivée dans le dossier", "Vote à la majorité de la famille", "Accord du juge")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "sedx-indications": "edn-141-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("sedx-i-rec1", "141-06", "prises-en-charge", "Ressources palliatives", "match", 4,
    "Ressource palliative et rôle : appariez.",
    ["Appariement"],
    ["Recours", "Niveaux"],
    "Ressources",
    "EMSP : intervient sans prescription, conseille les équipes, ne prescrit pas. LISP : lits identifiés dans les services confrontés à des fins de vie fréquentes (niveau 2). USP : unité de soins palliatifs, situations les plus complexes (niveau 3). Bénévoles d’accompagnement formés.",
    SFAP, saisie=appariement(("EMSP", "Conseil aux équipes"), ("LISP", "Services à fins de vie fréquentes"), ("USP", "Situations les plus complexes"), ("Bénévoles", "Accompagnement formé"))))
C(Carte("sedx-i-rec2", "141-06", "prises-en-charge", "Soins palliatifs : niveaux", "order", 4,
    "Soins palliatifs : niveaux de recours ?",
    ["Service sans lit dédié", "Lits identifiés", "Unité de soins palliatifs"],
    ["Complexité", "Gradation"],
    "Gradation",
    "Niveau 1 : service sans lit dédié, avec recours possible à l’EMSP. Niveau 2 : lits identifiés de soins palliatifs (LISP) dans les services confrontés à des fins de vie fréquentes. Niveau 3 : unité de soins palliatifs (USP) pour les situations les plus complexes.",
    SFAP, saisie=ordre("Service sans lit dédié", "Lits identifiés", "Unité de soins palliatifs")))
C(Carte("sedx-i-rec3", "141-06", "prises-en-charge", "EMSP", "vrai_faux", 4,
    "Équipe mobile de soins palliatifs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Conseil", "Transversal"],
    "EMSP",
    "L’EMSP intervient à la demande des équipes, sans prescription médicale nécessaire, en conseil et soutien ; elle ne se substitue pas à l’équipe référente et ne prescrit pas.",
    SFAP, saisie=vrai_faux("V Intervention possible sans prescription | Intervention sur prescription exclusive", "F L’EMSP prescrit à la place du référent | L’EMSP conseille l’équipe référente", "V Soutien des soignants | Pas de soutien des soignants")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("sedx-l-col1", "141-07", "sante-publique", "Décision de sédation", "truefalse", 4,
    "Procédure collégiale avant sédation : vrai ou faux ?",
    ["Évaluer"],
    ["Fin de vie", "R4127-37-2"],
    "Procédure",
    "Procédure collégiale (R4127-37-2) : concertation avec l’équipe et avis motivé d’au moins un médecin consultant sans lien hiérarchique avec le médecin en charge ; recueil des directives anticipées, à défaut du témoignage de la personne de confiance, à défaut de la famille. La décision finale revient au médecin en charge du patient ; elle est motivée et tracée.",
    SFAP, saisie=vrai_faux("V Décision finale au médecin en charge | Décision finale au vote de l’équipe", "V Consultant sans lien hiérarchique | Consultant choisi par la famille", "V Décision tracée dans le dossier | Décision orale non tracée")))
C(Carte("sedx-l-eut1", "141-03", "sante-publique", "Demande d’euthanasie", "multiple", 3,
    "Demande d’euthanasie : conduite ?",
    ["Accueillir sans jugement", "Faire appel à l’équipe de soins palliatifs", "Rappeler le droit au refus de traitement"],
    ["Fin de vie", "Écoute"],
    "Conduite",
    "Accueillir la demande sans jugement ni banalisation, en explorer les motifs (souffrance physique non soulagée, sentiment d’être un fardeau, peur de l’agonie, dépression), faire appel à l’équipe de soins palliatifs, rappeler les droits (refus de traitement, sédation profonde et continue dans son cadre). L’euthanasie reste illégale en France.",
    SFAP, saisie=multiple("+Accueillir sans jugement", "+Faire appel à l’équipe de soins palliatifs", "+Rappeler le droit au refus de traitement", "Prescrire un barbiturique létal", "Clore la discussion")))
C(Carte("sedx-l-dem1", "141-05", "sante-publique", "Demande de SPCMJD", "truefalse", 4,
    "Demande de sédation profonde par le patient : vrai ou faux ?",
    ["Évaluer"],
    ["Fin de vie", "Détresse"],
    "Repères",
    "Demande de SPCMJD : s’assurer du caractère libre et éclairé de la demande, vérifier les critères légaux (pronostic à court terme, souffrance réfractaire ou arrêt de traitement vital), procédure collégiale avec avis motivé d’au moins un médecin consultant extérieur sans lien hiérarchique ; mise en œuvre avec analgésie et arrêt des traitements de maintien en vie.",
    LOI, saisie=vrai_faux("V Vérifier le caractère libre de la demande | Accepter sans vérifier la demande", "V Analgésie associée | Analgésie arrêtée", "V Pronostic vital à court terme requis | Pronostic de plusieurs années suffisant")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("sedx-a-sui1", "141-04", "sante-publique", "Demande de suicide assisté", "multiple", 3,
    "Demande de suicide assisté : attitude du médecin ?",
    ["Explorer les motifs", "Rechercher un trouble psychiatrique curable", "Informer sur le cadre légal"],
    ["Fin de vie", "Souffrance"],
    "Repères",
    "Le médecin explore les motifs (douleur, peur, sentiment d’être un fardeau), recherche un trouble psychiatrique curable (dépression), renforce les soins palliatifs, informe sur le cadre légal (sédation profonde et continue maintenue jusqu’au décès si conditions remplies). En France, il ne peut ni fournir le produit ni en faciliter l’accès.",
    SFAP, saisie=multiple("+Explorer les motifs", "+Rechercher un trouble psychiatrique curable", "+Informer sur le cadre légal", "Fournir le produit létal", "Refuser d’en parler")))
C(Carte("sedx-a-sui2", "141-04", "sante-publique", "Cadre légal comparé", "truefalse", 3,
    "Aide à mourir et sédation : vrai ou faux ?",
    ["Évaluer"],
    ["Suisse", "France"],
    "Cadre légal",
    "Loi du 19 août 2026 : la personne s’administre elle-même la substance létale ; un médecin ou un infirmier ne le fait que si elle en est physiquement incapable. Chaque soignant peut invoquer sa clause de conscience. La sédation profonde et continue (loi de 2016) reste un soin distinct, sous conditions. En Suisse, l’assistance au suicide sans motif égoïste n’est pas punissable.",
    ("Loi du 19 août 2026 relative au droit à l’aide à mourir", "https://www.info.gouv.fr/actualite/aide-a-mourir-ce-que-dit-la-loi"), saisie=vrai_faux("V Auto-administration en principe (loi de 2026) | Injection par un médecin dans tous les cas (loi de 2026)", "V Suisse : assistance sans motif égoïste tolérée | Suisse : assistance interdite", "V Sédation profonde sous conditions | Sédation profonde à la demande sans condition")))
C(Carte("sedx-a-sui3", "141-04", "maladies", "Dépression et demande de mort", "unique", 3,
    "Demande de mort persistante : trouble curable à rechercher ?",
    ["Épisode dépressif"],
    ["Psychiatrie", "Souffrance"],
    "Repères",
    "Une demande de mort peut traduire un épisode dépressif caractérisé, traitable : il faut le rechercher systématiquement avec l’avis d’un psychiatre si besoin.",
    SFAP, saisie=unique("+Épisode dépressif", "Trouble obsessionnel", "Démence frontotemporale", "Trouble de l’attention")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("sedx-y2-spc1", "141-02", "sante-publique", "Sédation profonde et continue", "truefalse", 2,
    "Sédation profonde et continue jusqu’au décès : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fin de vie", "Loi"],
    "Claeys-Leonetti",
    "Loi Claeys-Leonetti 2016 : SPCMJD à la demande du patient atteint d’une affection grave et incurable, pronostic vital engagé à court terme, souffrance réfractaire ; ou si l’arrêt d’un traitement risque d’entraîner une souffrance insupportable ; ou patient hors d’état de s’exprimer au titre du refus de l’obstination déraisonnable. Procédure collégiale. Midazolam dispensé en ville pour une SPCMJD à domicile. Des sédations proportionnées restent possibles hors de ce cadre.",
    LOI, saisie=vrai_faux("V Procédure collégiale | Décision d’un médecin isolé", "V Possible à domicile | Réservée à l’hôpital", "V Souffrance réfractaire | Simple anxiété ponctuelle")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("sedx-e3-loi1", "141-03", "methodologie", "Euthanasie : cadre légal", "truefalse", 2,
    "Ce que prévoit la loi Claeys-Leonetti de 2016 : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fin de vie", "Droit"],
    "Cadre légal",
    "La loi Claeys-Leonetti de 2016 n’autorise ni l’euthanasie ni le suicide assisté (l’aide à mourir relève d’une autre loi, celle du 19 août 2026) ; elle permet le refus de l’obstination déraisonnable, l’arrêt des traitements, la sédation profonde et continue maintenue jusqu’au décès dans des conditions définies. Une demande d’euthanasie doit être accueillie, explorée (souffrance, dépression, peur) et accompagnée.",
    LOI, saisie=vrai_faux("V Elle n’autorise pas l’euthanasie | Elle autorise l’euthanasie", "V Sédation profonde et continue possible sous conditions | Sédation profonde interdite", "F Demande ignorée sans exploration | Demande accueillie et explorée")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-141-01", "141-02", "sante-publique", "Sédation", "unique", 7,
    "SPCMJD : quel pronostic vital exige-t-on ?",
    ["Court terme, quelques jours"],
    ["Souffrance réfractaire", "Procédure collégiale"],
    "Santé publique",
    "Hydratation arrêtée.",
    ("SFAP · Référentiel de soins palliatifs (item 141) ; HAS · Sédation profonde et continue maintenue jusqu’au décès (2018, actualisé 2020)", "https://www.has-sante.fr"), saisie=unique("+Court terme, quelques jours", "Trois mois", "Un an", "Aucun critère")))
C(Carte("v70-141-02", "141-07", "signes", "Sédation", "unique", 7,
    "Sédation : quelle échelle mesure la profondeur ?",
    ["Richmond (RASS)"],
    ["−5 à +4", "Cible −4 à −5 si profonde"],
    "Évaluation",
    "Surveillance toutes les 15 minutes au début.",
    ("Loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti), Code de la santé publique L1110-5-2", "https://www.legifrance.gouv.fr"), saisie=unique("+Richmond (RASS)", "Glasgow néonatal", "Braden", "Karnofsky")))
