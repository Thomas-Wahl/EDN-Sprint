"""Item 8 · Les discriminations."""

from outils import Carte, Lot, appariement, multiple, tri, unique, vrai_faux

COLL = ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr")
DDD = ("Défenseur des droits · Discriminations et refus de soins, rapports 2019-2024", "https://www.defenseurdesdroits.fr")
CP = ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[8], theme={8: "prevention"}, icone={8: "ethics"}, etiquette={8: "Discriminations"})
C = LOT.cartes.append

C(Carte("discr-def", "8-01", "sante-publique", "Définition juridique de la discrimination", "single", 1,
    "Qu’est-ce qu’une discrimination au sens juridique ?",
    ["Traitement défavorable fondé sur un critère prohibé"],
    ["Liste fixée par la loi", "Situation comparable"],
    "Définition",
    "Une discrimination est un traitement défavorable d’une personne par rapport à une autre placée dans une situation comparable, fondé sur un critère prohibé par la loi (plus de 25 critères en France) et dans un domaine visé par la loi (emploi, logement, accès aux biens et services, dont les soins). Le simple préjugé (attitude) ou le stéréotype (croyance) ne suffisent pas : la discrimination est un acte.",
    CP, saisie=unique("+Traitement défavorable sur critère prohibé", "Préjugé négatif envers un groupe", "Inégalité de revenus entre deux groupes", "Différence de traitement")))
C(Carte("discr-chaine", "8-01", "mecanismes", "Stéréotype, préjugé, discrimination", "match", 1,
    "Associe chaque notion à sa nature.",
    ["Stéréotype : croyance ; préjugé : attitude ; discrimination : acte"],
    ["Croyance", "Acte"],
    "Trois niveaux",
    "Le stéréotype est une croyance généralisante sur un groupe (cognitif), le préjugé un jugement ou une émotion (souvent négative) envers ce groupe (affectif), la discrimination le comportement qui en découle (traitement défavorable). Seule la discrimination est sanctionnée par la loi.",
    COLL, saisie=appariement(("Stéréotype", "Croyance généralisante"), ("Préjugé", "Attitude ou jugement"), ("Discrimination", "Acte défavorable"))))
C(Carte("discr-directe", "8-01", "mecanismes", "Discrimination directe et indirecte", "sort", 2,
    "Directe ou indirecte ?",
    ["Directe : critère explicite ; indirecte : règle neutre aux effets défavorables"],
    ["Règle neutre", "Effet disproportionné"],
    "Formes",
    "Discrimination directe : un critère prohibé est explicitement utilisé (refuser un patient parce qu’il bénéficie de l’AME). Discrimination indirecte : une disposition apparemment neutre désavantage particulièrement un groupe protégé, sans justification objective (exiger une adresse fixe, exiger un rendez-vous uniquement en ligne). La discrimination systémique résulte de l’accumulation de pratiques et d’organisations sans intention individuelle ; l’intersectionnalité désigne le cumul de plusieurs critères (femme, migrante, handicapée).",
    COLL, saisie=tri("Directe", "Indirecte", a=["Refus d’un patient bénéficiaire de l’AME", "Refus d’un patient en raison de son origine", "Refus d’embaucher une femme enceinte"], b=["Prise de rendez-vous uniquement en ligne", "Exigence d’une adresse fixe", "Taille minimale non justifiée pour un emploi"])))
C(Carte("discr-criteres", "8-01", "sante-publique", "Critères prohibés", "multi", 2,
    "Lesquels sont des critères de discrimination prohibés en France ?",
    ["Origine, état de santé, handicap, lieu de résidence, vulnérabilité économique"],
    ["Plus de 25 critères", "Article 225-1"],
    "Critères légaux",
    "L’article 225-1 du Code pénal liste plus de 25 critères : origine, sexe, situation de famille, grossesse, apparence physique, particulière vulnérabilité résultant de la situation économique, patronyme, lieu de résidence, état de santé, perte d’autonomie, handicap, caractéristiques génétiques, mœurs, orientation sexuelle, identité de genre, âge, opinions politiques, activités syndicales, langue, appartenance vraie ou supposée à une ethnie, une nation, une prétendue race ou une religion… Le niveau de diplôme et la profession exercée ne figurent pas dans la liste.",
    CP, saisie=multiple("+Origine", "+État de santé", "+Lieu de résidence", "+Vulnérabilité économique", "+Handicap", "Niveau de diplôme")))
C(Carte("discr-effets", "8-02", "sante-publique", "Effets des discriminations sur la santé", "multi", 2,
    "Quels effets des discriminations sur la santé sont démontrés ?",
    ["Stress chronique, renoncement aux soins, retard diagnostique, pire santé mentale"],
    ["Charge allostatique", "Accès aux soins"],
    "Inégalités de santé",
    "Les discriminations agissent par plusieurs voies : stress psychosocial chronique (charge allostatique, HTA, troubles anxiodépressifs, conduites addictives), moindre accès aux ressources (emploi, logement, revenus) qui alimente le gradient social, renoncement aux soins et méfiance envers le système, retards diagnostiques et moindre qualité de prise en charge. Elles creusent donc à la fois les inégalités sociales et les inégalités sociales de santé. Elles ne protègent pas par un effet de « résilience » collective.",
    COLL, saisie=multiple("+Stress psychosocial chronique", "+Renoncement aux soins", "+Retard diagnostique", "+Altération de la santé mentale", "Amélioration du recours aux soins préventifs", "Baisse du stress chronique")))
C(Carte("discr-cumul", "8-02", "mecanismes", "Intersectionnalité", "single", 2,
    "Comment nomme-t-on le cumul de plusieurs critères de discrimination ?",
    ["Intersectionnalité"],
    ["Cumul", "Plusieurs critères"],
    "Concept",
    "L’intersectionnalité décrit l’effet combiné, non simplement additif, de plusieurs appartenances discriminées (sexe, origine, handicap, précarité). Une femme migrante en situation de handicap cumule des risques que l’analyse d’un seul critère ne révèle pas. La discrimination systémique, elle, désigne des inégalités produites par le fonctionnement ordinaire des institutions.",
    COLL, saisie=unique("+Intersectionnalité", "Discrimination systémique", "Discrimination indirecte", "Stigmatisation")))
C(Carte("discr-refus", "8-03", "sante-publique", "Refus de soins discriminatoire", "truefalse", 1,
    "Refus de soins et système de santé : vrai ou faux ?",
    ["Refuser un patient AME ou CSS est illégal"],
    ["Article L1110-3", "Testing"],
    "Refus de soins",
    "L’article L1110-3 du Code de la santé publique interdit de refuser des soins pour un motif discriminatoire, notamment parce que le patient bénéficie de la Complémentaire santé solidaire (CSS) ou de l’Aide médicale de l’État (AME). Les tests de situation (testing) commandés par le Défenseur des droits montrent des refus explicites ou déguisés (délais allongés, réorientation) fréquents chez certains spécialistes et dentistes. Un médecin peut refuser des soins pour des raisons professionnelles ou personnelles hors urgence, à condition d’assurer la continuité des soins, jamais pour un motif discriminatoire. Le patient peut saisir le conseil de l’ordre, la CPAM ou le Défenseur des droits.",
    DDD, saisie=vrai_faux("V Refuser un patient bénéficiaire de l’AME est une discrimination | Refuser un patient bénéficiaire de l’AME est autorisé", "V Les tests de situation montrent des refus de soins fréquents | Les refus de soins sont exceptionnels", "V Le Défenseur des droits peut être saisi | Le Défenseur des droits ne peut pas être saisi", "F Un médecin peut refuser un patient CSS si son agenda est plein de patients CSS | Un médecin ne peut pas refuser un patient au motif qu’il bénéficie de la CSS", "F Le refus de soins discriminatoire n’est sanctionné que par l’ordre | Le refus de soins discriminatoire peut être sanctionné pénalement")))
C(Carte("discr-formes-sante", "8-03", "sante-publique", "Formes des discriminations en santé", "multi", 2,
    "Quelles formes prennent les discriminations dans le système de santé ?",
    ["Refus de soins, délais allongés, moindre prise en charge de la douleur, propos stigmatisants"],
    ["Biais implicites", "Douleur sous-traitée"],
    "Formes en santé",
    "Dans le soin, les discriminations prennent la forme de refus explicites, de refus déguisés (délais, dépassements, réorientation abusive), de biais implicites dans la décision (moindre prise en charge de la douleur chez les patients perçus comme étrangers, « syndrome méditerranéen »), de propos stigmatisants (obésité, troubles psychiatriques, VIH, usage de drogues) et d’obstacles organisationnels (absence d’interprétariat, accessibilité pour le handicap). L’interprétariat professionnel fait partie des remèdes, non des discriminations.",
    COLL, saisie=multiple("+Refus de soins déguisé par des délais", "+Douleur moins prise en charge selon l’origine perçue", "+Propos stigmatisants", "+Absence d’accessibilité pour le handicap", "Recours à un interprète professionnel", "Consultation sans dépassement d’honoraires")))


# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "discr-def": "lot-008-01",
    "discr-effets": "lot-008-02",
    "discr-refus": "lot-008-03"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("discr-v-indir", "008-01", "sante-publique", "Discrimination indirecte", "single", 6,
    "Règle en apparence neutre qui désavantage un groupe protégé ?",
    ["Discrimination indirecte"],
    ["Effet", "Neutralité", "Motif"],
    "Conséquence",
    "Discrimination : traitement défavorable fondé sur un critère prohibé par la loi (origine, sexe, état de santé, handicap, âge, orientation sexuelle, situation économique…). Directe : critère explicite. Indirecte : règle neutre en apparence aux effets discriminants. Stéréotype (croyance), préjugé (attitude), discrimination (acte).",
    CP, saisie=unique("+Discrimination indirecte", "Discrimination directe", "Stéréotype", "Préjugé")))
C(Carte("discr-v-refus", "008-01", "sante-publique", "Mécanismes des discriminations", "truefalse", 6,
    "Discriminations en santé : vrai ou faux ?",
    ["Traitement défavorable sur critère prohibé"],
    ["Loi", "Attitude", "Motif"],
    "Définition",
    "Le refus de soins discriminatoire (patient bénéficiaire de l’AME ou de la complémentaire santé solidaire, handicap, origine) est interdit. Mécanisme : stéréotype (croyance) → préjugé (attitude) → discrimination (comportement). L’état de santé est un critère prohibé.",
    DDD, saisie=vrai_faux("V Refuser un patient bénéficiaire de l’AME est discriminatoire | Refuser un patient bénéficiaire de l’AME est autorisé",
                          "V Le préjugé est une attitude | Le préjugé est un comportement",
                          "F L’état de santé n’est pas un critère prohibé | L’état de santé est un critère prohibé")))
C(Carte("discr-w-def1", "008-01", "sante-publique", "Définition des discriminations", "single", 6,
    "Discrimination au sens juridique : éléments constitutifs ?",
    ["Critère prohibé et domaine visé"],
    ["Code pénal", "Traitement défavorable", "Article 225-1"],
    "Deux conditions",
    "Discrimination (art. 225-1 CP) : traitement défavorable d’une personne fondé sur un critère prohibé par la loi (origine, sexe, âge, handicap, état de santé, orientation sexuelle, vulnérabilité économique…) dans un domaine visé (accès à un bien, un service, un emploi, aux soins).",
    CP, saisie=unique("+Critère prohibé et domaine visé", "Intention de nuire prouvée", "Plainte de plusieurs victimes", "Préjudice chiffré")))
C(Carte("discr-w-def2", "008-01", "sante-publique", "Mécanismes des discriminations", "single", 6,
    "Règle neutre en apparence qui désavantage un groupe : type de discrimination ?",
    ["Indirecte"],
    ["Effet", "Apparence neutre", "Groupe"],
    "Mécanisme",
    "Discrimination directe : traitement moins favorable explicitement fondé sur un critère prohibé. Indirecte : disposition apparemment neutre qui désavantage particulièrement un groupe, sauf justification objective. Systémique : résultat de processus institutionnels cumulés.",
    DDD, saisie=unique("+Indirecte", "Directe", "Positive", "Voulue")))
C(Carte("discr-w-def3", "008-01", "sante-publique", "Mécanismes des discriminations", "single", 6,
    "Mécanisme cognitif inconscient à l’origine de discriminations par les soignants ?",
    ["Biais implicite"],
    ["Stéréotype", "Automatique", "Non intentionnel"],
    "Mécanisme psychologique",
    "Mécanismes : stéréotypes (croyances sur un groupe), préjugés (attitudes), biais implicites (associations automatiques non conscientes) conduisant à des comportements discriminatoires, parfois sans intention.",
    COLL, saisie=unique("+Biais implicite", "Effet placebo des soignants", "Biais de mesure", "Effet Hawthorne d’observation")))
C(Carte("discr-w-def4", "008-01", "sante-publique", "Mécanismes des discriminations", "single", 6,
    "Cumul de plusieurs critères de discrimination chez une même personne : notion ?",
    ["Intersectionnalité"],
    ["Cumul", "Interaction", "Plusieurs critères"],
    "Concept",
    "Intersectionnalité : les discriminations liées à plusieurs critères (sexe, origine, handicap, précarité) se combinent et produisent des effets spécifiques, supérieurs à leur simple addition.",
    COLL, saisie=unique("+Intersectionnalité", "Discrimination positive", "Stigmatisation", "Ségrégation résidentielle")))
C(Carte("discr-w-def5", "008-01", "sante-publique", "Définition des discriminations", "single", 6,
    "Nombre approximatif de critères de discrimination prohibés par la loi française ?",
    ["Plus de 25"],
    ["Liste", "Code pénal", "Code du travail"],
    "Ordre de grandeur",
    "La loi française prohibe plus de 25 critères (origine, sexe, situation de famille, grossesse, apparence physique, vulnérabilité économique, patronyme, lieu de résidence, état de santé, handicap, mœurs, orientation sexuelle, identité de genre, âge, opinions, activités syndicales, langue…).",
    CP, saisie=unique("+Plus de 25", "3", "10", "Cent")))
C(Carte("discr-w-eff1", "008-02", "sante-publique", "Effets sur la santé", "single", 6,
    "Effet démontré de la discrimination perçue sur la santé ?",
    ["Dégradation de la santé mentale"],
    ["Stress", "Dépression", "Anxiété"],
    "Effet direct",
    "Effets des discriminations : stress chronique, troubles anxio-dépressifs, comportements à risque, renoncement et retard aux soins, moindre qualité des soins reçus ; elles contribuent aux inégalités sociales de santé.",
    COLL, saisie=unique("+Dégradation de la santé mentale", "Amélioration du recours aux soins", "Baisse de la pression artérielle", "Augmentation de l’espérance de vie")))
C(Carte("discr-w-eff2", "008-02", "sante-publique", "Effets sur la santé", "single", 6,
    "Discrimination vécue dans le soin : conséquence fréquente ?",
    ["Renoncement aux soins"],
    ["Méfiance", "Retard", "Accès"],
    "Effet sur le parcours",
    "Les personnes ayant vécu une discrimination dans le soin renoncent plus souvent aux soins ou consultent plus tard, ce qui aggrave les inégalités de santé (diagnostics tardifs, complications).",
    DDD, saisie=unique("+Renoncement aux soins", "Surconsommation de soins", "Meilleure observance", "Hausse des dépistages organisés")))
C(Carte("discr-w-sys1", "008-03", "sante-publique", "Discriminations dans le système de santé", "single", 6,
    "Refus de soins discriminatoire fréquent mis en évidence par testing ?",
    ["Refus de patients à la C2S ou AME"],
    ["Couverture", "Rendez-vous", "Défenseur des droits"],
    "Forme documentée",
    "Formes dans le système de santé : refus de soins (patients à la C2S ou à l’AME), délais allongés, orientation abusive, différences de prise en charge de la douleur selon l’origine supposée, propos stigmatisants. Le refus de soins discriminatoire est interdit (CSP L1110-3).",
    DDD, saisie=unique("+Refus de patients à la C2S ou AME", "Refus d’un patient violent", "Refus hors compétence", "Orientation ailleurs")))
C(Carte("discr-w-sys2", "008-03", "sante-publique", "Discriminations dans le système de santé", "single", 6,
    "Douleur sous-estimée selon l’origine supposée du patient : nom du stéréotype ?",
    ["Syndrome méditerranéen"],
    ["Douleur", "Préjugé", "Sous-traitement"],
    "Stéréotype médical",
    "Le « syndrome méditerranéen » désigne le préjugé selon lequel certains patients exagéreraient leur douleur du fait de leur origine ; il conduit à sous-évaluer et sous-traiter la douleur (retards diagnostiques graves documentés).",
    DDD, saisie=unique("+Syndrome méditerranéen", "Münchhausen", "Effet nocebo", "Syndrome de Diogène")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("discr-x-df1", "008-01", "sante-publique", "Définition des discriminations", "truefalse", 5,
    "Discrimination au sens juridique : vrai ou faux ?",
    ["Vrai"],
    ["Comparaison", "Code pénal", "Liste"],
    "Cadre légal",
    "Une discrimination est un traitement défavorable d’une personne par rapport à une autre placée dans une situation comparable, fondé sur un critère prohibé et dans un domaine visé. L’article 225-1 du Code pénal liste plus de 25 critères ; le niveau de diplôme ou la profession exercée n’y figurent pas.",
    CP, saisie=vrai_faux("V Elle suppose une comparaison avec une situation comparable | Elle se passe de comparaison",
                         "V Le niveau de diplôme n’est pas un critère légal | Le niveau de diplôme est un critère légal",
                         "V L’article 225-1 du Code pénal liste les critères | Le Code de la route liste les critères")))
C(Carte("discr-x-df2", "008-01", "sante-publique", "Critères de discrimination", "multi", 5,
    "Critères de discrimination prohibés par la loi ?",
    ["Particulière vulnérabilité économique", "Lieu de résidence", "Caractéristiques génétiques", "Identité de genre"],
    ["Code pénal", "Précarité", "Adresse"],
    "Liste légale",
    "Parmi les critères prohibés (article 225-1 du Code pénal) : origine, sexe, état de santé, handicap, âge, lieu de résidence, particulière vulnérabilité résultant de la situation économique, caractéristiques génétiques, orientation sexuelle, identité de genre, religion, patronyme. Le niveau de diplôme et la profession exercée ne figurent pas dans la liste.",
    CP, saisie=multiple("+Particulière vulnérabilité économique", "+Lieu de résidence", "+Caractéristiques génétiques", "+Identité de genre", "Niveau de diplôme", "Profession exercée")))
C(Carte("discr-x-df3", "008-01", "sante-publique", "Refus de soins discriminatoire", "single", 5,
    "Refus de recevoir un patient bénéficiaire de la complémentaire santé solidaire : qualification ?",
    ["Refus de soins discriminatoire"],
    ["Couverture sociale", "Illégal", "Précarité"],
    "Situation en santé",
    "Refuser un patient parce qu’il bénéficie de la complémentaire santé solidaire ou de l’aide médicale de l’État est un refus de soins discriminatoire, interdit par le Code de la santé publique et sanctionnable.",
    DDD, saisie=unique("+Refus de soins discriminatoire", "Clause de conscience", "Refus légitime", "Liberté d’installation")))
C(Carte("discr-x-df4", "008-01", "sante-publique", "Mécanismes des discriminations", "match", 5,
    "Associe chaque forme de discrimination à son mécanisme.",
    ["Systémique : processus institutionnels cumulés"],
    ["Intention", "Organisation", "Neutralité"],
    "Formes",
    "Discrimination directe : critère prohibé explicite. Indirecte : disposition apparemment neutre qui désavantage particulièrement un groupe protégé, sauf justification objective. Systémique : accumulation de pratiques d’organisations, sans intention individuelle, résultat de processus institutionnels cumulés. Biais implicites : associations automatiques non conscientes.",
    COLL, saisie=appariement(("Directe", "Critère prohibé explicite"), ("Indirecte", "Règle neutre aux effets défavorables"), ("Systémique", "Pratiques institutionnelles cumulées"), ("Biais implicite", "Association automatique non consciente"))))
C(Carte("discr-x-df5", "008-01", "sante-publique", "Discrimination indirecte", "single", 6,
    "Discrimination indirecte : ce qui peut l’écarter juridiquement ?",
    ["Justification objective"],
    ["But légitime", "Proportionné", "Nécessaire"],
    "Exception",
    "Une disposition apparemment neutre qui désavantage particulièrement un groupe protégé constitue une discrimination indirecte, sauf si elle est objectivement justifiée par un but légitime et que les moyens sont nécessaires et appropriés.",
    COLL, saisie=unique("+Justification objective", "Absence d’intention", "Accord du supérieur", "Peu de victimes")))
C(Carte("discr-x-ef1", "008-02", "sante-publique", "Effets des discriminations sur la santé", "multi", 5,
    "Voies par lesquelles les discriminations dégradent la santé ?",
    ["Stress chronique", "Méfiance envers le système de soins", "Moindre qualité des soins reçus", "Moindre accès aux ressources"],
    ["Psychisme", "Médecine", "Emploi"],
    "Mécanismes",
    "Les discriminations agissent par plusieurs voies : stress chronique, renoncement aux soins et méfiance envers le système, moindre qualité de prise en charge, moindre accès aux ressources (emploi, logement, revenus). Elles creusent à la fois les inégalités sociales et les inégalités sociales de santé.",
    COLL, saisie=multiple("+Stress chronique", "+Méfiance envers le système de soins", "+Moindre qualité des soins reçus", "+Moindre accès aux ressources", "Effet protecteur de résilience", "Meilleur suivi préventif")))
C(Carte("discr-x-ef2", "008-02", "sante-publique", "Intersectionnalité", "truefalse", 5,
    "Intersectionnalité et santé : vrai ou faux ?",
    ["Vrai"],
    ["Cumul", "Appartenances", "Analyse"],
    "Notion",
    "L’intersectionnalité décrit l’effet combiné de plusieurs appartenances discriminées, qui produisent des effets spécifiques : une femme migrante en situation de handicap cumule des risques que l’analyse d’un seul critère ne révèle pas. Les discriminations ne protègent pas par un effet de « résilience » collective.",
    COLL, saisie=vrai_faux("V Les effets combinés sont spécifiques | Les effets combinés s’annulent",
                         "V L’analyse d’un seul critère peut masquer le risque | L’analyse d’un critère isolé révèle l’ensemble du risque",
                         "F La discrimination protège par un effet de résilience | La discrimination ne protège pas par un effet de résilience")))
C(Carte("discr-x-ef3", "008-02", "sante-publique", "Inégalités sociales de santé", "single", 5,
    "Discriminations : contribution au gradient social de santé ?",
    ["Elles l’accentuent"],
    ["Inégalités", "Pente", "Position sociale"],
    "Effet populationnel",
    "En limitant l’accès aux ressources et aux soins, les discriminations alimentent le gradient social de santé et contribuent aux inégalités sociales de santé ; la discrimination systémique désigne des inégalités produites par le fonctionnement ordinaire des institutions.",
    COLL, saisie=unique("+Elles l’accentuent", "Elles l’annulent", "Elles l’inversent", "Nul")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("discr-y-df1", "008-01", "sante-publique", "Discrimination systémique", "single", 5,
    "Accumulation de pratiques d’organisations défavorables à un groupe, sans intention individuelle : notion ?",
    ["Discrimination systémique"],
    ["Institutions", "Structure", "Cumul"],
    "Mécanisme",
    "La discrimination systémique résulte de l’accumulation de pratiques d’organisations ou d’institutions, sans intention individuelle, qui produisent des effets défavorables envers un groupe.",
    DDD, saisie=unique("+Discrimination systémique", "Discrimination directe intentionnelle", "Harcèlement moral au travail", "Préjugé individuel conscient")))
C(Carte("discr-y-df2", "008-01", "sante-publique", "Intersectionnalité", "truefalse", 5,
    "Mécanismes et cadre légal des discriminations : vrai ou faux ?",
    ["Vrai"],
    ["Cumul", "Liste", "Soins"],
    "Notions",
    "L’intersectionnalité : le cumul de critères produit des effets spécifiques, supérieurs à leur simple addition. Le refus de soins discriminatoire est interdit par le Code de la santé publique. La profession exercée ne figure pas dans la liste des critères prohibés.",
    DDD, saisie=vrai_faux("V Le cumul de critères produit des effets spécifiques | Le cumul de critères se réduit à leur simple addition",
                          "V Le refus de soins discriminatoire est interdit par le Code de la santé publique | Le refus de soins discriminatoire est autorisé au médecin libéral",
                          "V La profession exercée ne figure pas dans la liste des critères | La profession exercée figure dans la liste des critères")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("discr-z-sa1", "008-03", "sante-publique", "Cadre du refus de soins", "truefalse", 5,
    "Refus de soins par un médecin : vrai ou faux ?",
    ["Vrai"],
    ["Code", "Continuité", "C2S"],
    "Droit",
    "L’article L1110-3 du Code de la santé publique interdit de refuser des soins pour un motif discriminatoire, notamment parce que le patient bénéficie de la Complémentaire santé solidaire ou de l’AME. Hors urgence, un refus pour motif personnel ou professionnel est possible à condition d’assurer la continuité des soins.",
    CP, saisie=vrai_faux("V Refuser un patient parce qu’il a la C2S est illégal | Refuser un patient parce qu’il a la C2S est autorisé",
                         "V Un refus non discriminatoire exige d’assurer la continuité des soins | Un refus non discriminatoire dispense de la continuité des soins",
                         "V Le Code de la santé publique encadre ce refus | Ce refus relève de la libre appréciation du médecin")))
C(Carte("discr-z-sa2", "008-03", "sante-publique", "Remèdes", "single", 5,
    "Patient allophone : outil qui réduit les inégalités de prise en charge ?",
    ["Interprétariat professionnel"],
    ["Langue", "Communication", "Tiers formé"],
    "Remède",
    "L’interprétariat professionnel fait partie des remèdes contre les discriminations en santé (retards diagnostiques graves documentés liés à la barrière linguistique et aux stéréotypes).",
    DDD, saisie=unique("+Interprétariat professionnel", "Traduction par un enfant de la famille", "Consultation sans échange verbal", "Report de la consultation sine die")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("discr-n2-eff1", "008-02", "sante-publique", "Intersectionnalité et discrimination systémique", "match", 4,
    "Notion et définition : appariez.",
    ["Appariement"],
    ["Inégalités", "Société"],
    "Concepts",
    "Intersectionnalité : cumul de critères (femme migrante en situation de handicap) que l’analyse d’un seul critère ne révèle pas. Discrimination systémique : inégalités produites par le fonctionnement ordinaire des institutions. Gradient social de santé : la santé s’améliore à chaque échelon de la hiérarchie sociale, et les discriminations l’alimentent.",
    COLL, saisie=appariement(("Intersectionnalité", "Cumul de plusieurs critères"), ("Discrimination systémique", "Fonctionnement ordinaire des institutions"), ("Gradient social de santé", "Santé liée à chaque échelon social"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("discr-a3-sm1", "008-03", "sante-publique", "Syndrome méditerranéen", "unique", 2,
    "« Syndrome méditerranéen » : de quoi s’agit-il ?",
    ["Préjugé : douleur jugée exagérée"],
    ["Stéréotype", "Origine"],
    "Biais",
    "Le « syndrome méditerranéen » désigne le préjugé selon lequel certains patients exagéreraient leur douleur selon leur origine supposée ; il expose à une sous-estimation de la douleur et à des retards diagnostiques. L’interprétariat professionnel fait partie des remèdes.",
    COLL, saisie=unique("+Préjugé : douleur jugée exagérée", "Maladie génétique du bassin méditerranéen", "Fièvre récurrente héréditaire autosomique", "Intolérance digestive au gluten méconnue")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("discr-r3-ame1", "008-03", "sante-publique", "AME : discrimination", "unique", 2,
    "Bénéficiaires de l’Aide médicale de l’État : discrimination documentée par testing ?",
    ["Refus de soins"],
    ["Testing", "Précarité"],
    "Constat",
    "Discriminations dans le système de santé : refus de soins des bénéficiaires de la complémentaire santé solidaire ou de l’Aide médicale de l’État (fréquents chez certains spécialistes, mis en évidence par testing), sous-estimation de la douleur (« syndrome méditerranéen »), retards diagnostiques graves documentés liés à la barrière linguistique ; l’interprétariat professionnel fait partie des remèdes contre les discriminations.",
    COLL, saisie=unique("+Refus de soins", "Sur-prescription", "Accès prioritaire", "Aucune")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-008-01", "008-01", "maladies", "Discrimination", "unique", 4,
    "Discrimination directe : quel mécanisme ?",
    ["Critère cité ouvertement"],
    ["Traitement moins favorable", "Intention visible"],
    "Diagnostic",
    "Directe : moins bien traité en raison d’un critère prohibé.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Critère cité ouvertement", "Règle neutre", "Hasard", "Effet collectif involontaire")))
C(Carte("v70-008-02", "008-01", "maladies", "Discrimination", "unique", 4,
    "Image simplifiée appliquée à tout un groupe : quel terme ?",
    ["Stéréotype"],
    ["Croyance", "Dimension cognitive"],
    "Diagnostic",
    "Stéréotype : croyance ; préjugé : attitude ; discrimination : acte.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Stéréotype", "Préjugé", "Discrimination", "Ségrégation")))
C(Carte("v70-008-03", "008-01", "maladies", "Discrimination", "unique", 4,
    "Jugement affectif négatif envers un groupe : quel terme ?",
    ["Préjugé"],
    ["Attitude", "Dimension émotionnelle"],
    "Diagnostic",
    "Préjugé : attitude ; il peut conduire à un acte.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Préjugé", "Stéréotype", "Discrimination", "Diagnostic")))
C(Carte("v70-008-04", "008-01", "maladies", "Discrimination", "unique", 5,
    "Marque sociale qui dévalorise une personne : quel concept de Goffman ?",
    ["Stigmate"],
    ["Maladie mentale, handicap", "Étiquette"],
    "Diagnostic",
    "Stigmate : attribut qui jette un discrédit.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Stigmate", "Habitus", "Anomie", "Charisme")))
C(Carte("v70-008-05", "008-01", "sante-publique", "Discrimination", "unique", 4,
    "Quelle autorité indépendante aide les victimes de discrimination ?",
    ["Défenseur des droits"],
    ["Saisine gratuite", "En ligne"],
    "Cadre légal",
    "Saisine gratuite par toute personne.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Défenseur des droits", "Cour des comptes", "ANSM", "Conseil constitutionnel")))
C(Carte("v70-008-06", "008-01", "maladies", "Discrimination", "unique", 5,
    "Menace du stéréotype : quel effet sur la personne visée ?",
    ["Performance réduite"],
    ["Peur de confirmer le cliché", "Test"],
    "Diagnostic",
    "La crainte de confirmer le cliché réduit la performance.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Performance réduite", "Performance accrue", "Mémoire améliorée", "Indifférence")))
C(Carte("v70-008-07", "008-01", "sante-publique", "Discrimination", "unique", 4,
    "Mesure favorable à un groupe défavorisé : quel nom ?",
    ["Action positive"],
    ["Compensation", "Handicap, 6 % d’emploi"],
    "Santé publique",
    "Action positive : compenser une inégalité, autorisée si proportionnée.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Action positive", "Discrimination directe", "Privilège illégal", "Harcèlement")))
C(Carte("v70-008-08", "008-01", "sante-publique", "Discrimination", "unique", 4,
    "Rampe ou interprète en langue des signes au cabinet : quelle notion juridique ?",
    ["Aménagement raisonnable"],
    ["Handicap", "Égalité d’accès"],
    "Santé publique",
    "Refuser un aménagement raisonnable est discriminatoire.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Aménagement raisonnable", "Faveur personnelle", "Discrimination positive illégale", "Soin de confort")))
C(Carte("v70-008-09", "008-01", "sante-publique", "Discrimination", "unique", 5,
    "Test qui envoie deux dossiers identiques sauf l’origine : quel nom ?",
    ["Testing"],
    ["Preuve admise", "Deux appels"],
    "Exploration",
    "Testing (test de situation) : preuve recevable.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Testing", "Audit clinique", "Randomisation", "Focus group")))
C(Carte("v70-008-10", "008-01", "maladies", "Discrimination", "unique", 4,
    "Discrimination fondée sur l’âge : quel terme ?",
    ["Âgisme"],
    ["Sujet âgé", "Soins moins proposés"],
    "Diagnostic",
    "Âgisme : sous-traitement lié au seul âge civil.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Âgisme", "Sexisme", "Validisme", "Sérophobie")))
C(Carte("v70-008-11", "008-01", "maladies", "Discrimination", "unique", 4,
    "Discrimination envers les personnes en situation de handicap : quel terme ?",
    ["Validisme"],
    ["Norme du corps valide", "Capacitisme"],
    "Diagnostic",
    "Validisme (capacitisme).",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Validisme", "Âgisme", "Sexisme", "Xénophobie")))
C(Carte("v70-008-12", "008-02", "sante-publique", "Discrimination", "unique", 4,
    "Discrimination vécue : quel comportement de santé induit-elle ?",
    ["Retard de recours"],
    ["Méfiance", "Urgences tardives"],
    "Santé publique",
    "Méfiance et retard de recours aux soins.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Retard de recours", "Dépistage accru", "Observance parfaite", "Vaccination précoce")))
C(Carte("v70-008-13", "008-02", "sante-publique", "Discrimination", "unique", 5,
    "Infarctus de la femme pris en charge plus tard : quel biais ?",
    ["Biais de genre"],
    ["Symptômes dits atypiques", "Stéréotype"],
    "Santé publique",
    "Maladie jugée « masculine » : retard diagnostique.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Biais de genre", "Biais d’avance", "Biais de mémoire", "Biais écologique")))
C(Carte("v70-008-14", "008-03", "sante-publique", "Discrimination", "unique", 4,
    "Patient bénéficiaire de la C2S : peut-on lui facturer un dépassement ?",
    ["Non, sauf exigence particulière"],
    ["Tarif opposable", "Tiers payant"],
    "Principe",
    "Dépassement interdit, sauf demande particulière (horaire).",
    ("Défenseur des droits · Discriminations et refus de soins, rapports 2019-2024", "https://www.defenseurdesdroits.fr"), saisie=unique("+Non, sauf exigence particulière", "Non, sauf en secteur 2", "Oui, avec un devis signé", "Oui, le week-end et la nuit")))
C(Carte("v70-008-15", "008-03", "sante-publique", "Discrimination", "unique", 4,
    "Patient allophone : pourquoi éviter l’enfant comme interprète ?",
    ["Exactitude et confidentialité"],
    ["Rôle inadapté", "Interprète professionnel"],
    "Santé publique",
    "Traduction incomplète, charge psychique, secret rompu.",
    ("Défenseur des droits · Discriminations et refus de soins, rapports 2019-2024", "https://www.defenseurdesdroits.fr"), saisie=unique("+Exactitude et confidentialité", "Coût et délai du rendez-vous", "Interdiction légale de parole", "Allongement du soin")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-008-16", "008-01", "sante-publique", "Discrimination", "unique", 5,
    "Loi française qui définit les discriminations directe et indirecte : quelle année ?",
    ["2008"],
    ["Transposition européenne", "Texte du 27 mai"],
    "Seuil",
    "La loi du 27 mai 2008 transpose les directives européennes et définit les deux formes.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+2008", "1978", "1994", "2002")))
C(Carte("v70-008-17", "008-02", "mecanismes", "Discriminations", "unique", 6,
    "Discrimination répétée et stress chronique : quel axe hormonal est suractivé ?",
    ["Corticotrope"],
    ["Charge allostatique", "Usure biologique"],
    "Mécanisme",
    "Le stress répété élève le cortisol : hypertension, obésité et diabète plus fréquents.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Corticotrope", "Parathyroïdien", "Gonadotrope", "Somatotrope")))
C(Carte("v70-008-18", "008-03", "sante-publique", "Discriminations en santé", "unique", 6,
    "Douleur thoracique d’un schizophrène attribuée à sa psychose : quel biais ?",
    ["Masquage diagnostique"],
    ["Maladie mentale connue", "Retard de prise en charge"],
    "Santé publique",
    "Le symptôme somatique est caché par l’étiquette psychiatrique : retard et surmortalité.",
    ("Défenseur des droits · Discriminations et refus de soins, rapports 2019-2024", "https://www.defenseurdesdroits.fr"), saisie=unique("+Masquage diagnostique", "Biais d’ancrage", "Biais de rappel", "Biais de disponibilité")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-008-19", "008-02", "mecanismes", "Discriminations", "unique", 7,
    "Craindre de confirmer un préjugé et échouer : quel phénomène ?",
    ["Menace du stéréotype"],
    ["Performance abaissée", "Groupe stigmatisé"],
    "Mécanisme",
    "Il est décrit chez les femmes en mathématiques et chez les âgés aux tests.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Menace du stéréotype", "Effet Pygmalion", "Effet de halo", "Biais d’ancrage")))
C(Carte("v70-008-20", "008-03", "sante-publique", "Discriminations", "unique", 5,
    "Toute plainte attribuée au poids sans examen : quelle discrimination ?",
    ["Grossophobie"],
    ["Retard au diagnostic", "Matériel inadapté"],
    "Exploration",
    "Elle conduit au renoncement aux soins.",
    ("Défenseur des droits · Discriminations et refus de soins, rapports 2019-2024", "https://www.defenseurdesdroits.fr"), saisie=unique("+Grossophobie", "Sexisme", "Âgisme", "Validisme")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-008-21", "008-02", "sante-publique", "Discriminations", "unique", 7,
    "Écarts de santé entre groupes sociaux : quel terme désigne des écarts évitables et injustes ?",
    ["Inégalités sociales de santé"],
    ["Gradient", "Logement, revenu, école"],
    "Repère",
    "Elles existent avant même le contact avec les soins.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Inégalités sociales de santé", "Variabilité biologique", "Aléa thérapeutique", "Transition épidémiologique")))
C(Carte("v70-008-22", "008-03", "methodologie", "Discriminations", "unique", 7,
    "Patient victime d’un refus de soins : quelle instance professionnelle saisir ?",
    ["Conseil départemental de l’Ordre"],
    ["Commission de conciliation", "Praticien libéral"],
    "Acteur",
    "La caisse d’assurance maladie peut aussi être saisie.",
    ("Défenseur des droits · Discriminations et refus de soins, rapports 2019-2024", "https://www.defenseurdesdroits.fr"), saisie=unique("+Conseil départemental de l’Ordre", "Tribunal de commerce", "Académie de médecine", "Agence du médicament")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-008-23", "008-01", "sante-publique", "Discriminations", "unique", 7,
    "Microagression : que désigne ce terme ?",
    ["Remarque blessante banalisée"],
    ["Souvent non intentionnelle", "Effet cumulatif"],
    "Santé publique",
    "Exemple : « vous parlez bien français ».",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Remarque blessante banalisée", "Coup porté sans lésion", "Insulte publique répétée", "Bousculade involontaire")))
C(Carte("v70-008-24", "008-01", "sante-publique", "Discriminations", "unique", 7,
    "Discrimination par association : qui en est victime ?",
    ["Le proche d’une personne visée"],
    ["Parent d’enfant handicapé", "Critère porté par un autre"],
    "Acteur",
    "Reconnue par la Cour de justice européenne.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Le proche d’une personne visée", "Le témoin de l’acte", "L’auteur de l’acte", "Le groupe majoritaire")))
C(Carte("v70-008-25", "008-01", "sante-publique", "Discriminations", "unique", 7,
    "Discrimination : comment la charge de la preuve est-elle aménagée au civil ?",
    ["Au défendeur de se justifier"],
    ["Faits laissant présumer", "Prud’hommes"],
    "Santé publique",
    "Au pénal, la charge reste classique.",
    ("Code pénal, article 225-1 · Code de la santé publique, article L1110-3", "https://www.legifrance.gouv.fr"), saisie=unique("+Au défendeur de se justifier", "À la victime de tout prouver", "Au témoin de démontrer", "Au juge de chercher seul")))
C(Carte("v71-008-01", "008-02", "mecanismes", "Prise en charge plus lente", "unique", 4,
    "Douleur thoracique d’une femme mise sur le compte du stress : quel biais ?",
    ["Biais de genre"],
    ["Retard au coronarographe", "Symptômes dits atypiques"],
    "Biais",
    "La maladie cardiovasculaire est leur première cause de décès.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Biais de genre", "Biais de sélection", "Biais de mémorisation", "Biais de publication")))
C(Carte("v71-008-02", "008-02", "complications", "Consulter trop tard", "unique", 3,
    "Patients qui craignent d’être mal reçus : quelle conséquence sur les soins ?",
    ["Retard de recours"],
    ["Diagnostics tardifs", "Renoncement"],
    "Conséquence",
    "Un accueil neutre et respectueux change la suite.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Retard de recours", "Consommation excessive de soins", "Meilleure observance", "Vaccination plus fréquente")))
C(Carte("v71-008-03", "008-02", "sante-publique", "Évitable et injuste", "unique", 3,
    "Ouvriers et cadres : six ans d’espérance de vie d’écart, quel terme ?",
    ["Inégalités sociales de santé"],
    ["Gradient à tous les échelons", "Déterminants sociaux"],
    "Terme",
    "Elles concernent toute l’échelle sociale, pas seulement les plus pauvres.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Inégalités sociales de santé", "Variations biologiques normales", "Aléas de l’échantillon", "Effets du climat")))
C(Carte("v71-008-04", "008-02", "mecanismes", "Peur de confirmer", "unique", 7,
    "Rappeler un préjugé avant un test baisse le score : quel phénomène ?",
    ["Menace du stéréotype"],
    ["Anxiété de performance", "Psychologie sociale"],
    "Phénomène",
    "On l’a montré sur les tests de mémoire des aînés.",
    ("Collège des enseignants de santé publique · Référentiel, item 8 Les discriminations", "https://www.cuesp.fr"), saisie=unique("+Menace du stéréotype", "Effet placebo", "Effet Hawthorne", "Effet de halo")))
