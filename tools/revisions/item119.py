"""Item 119 · Soins et accompagnement dans la maladie chronique et le handicap."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SHS = ("Collège des enseignants de SHS en santé · Référentiel, item 119 Soins et accompagnement dans la maladie chronique et le handicap", "https://www.cdshs.fr")
LOI = ("Loi n° 2005-102 pour l’égalité des droits et des chances ; OMS · Classification internationale du fonctionnement (CIF, 2001)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[119], theme={119: "prevention"}, icone={119: "family"}, etiquette={119: "Maladie chronique et handicap"})
C = LOT.cartes.append

C(Carte("mchr-vecu", "119-01", "sante-publique", "Vécu de la maladie chronique", "multi", 2,
    "Dimensions du vécu d’une personne avec maladie chronique ?",
    ["Remaniement de l’identité"],
    ["Avenir", "Travail quotidien de gestion"],
    "Biographie bouleversée",
    "Vécu : rupture biographique (remaniement de l’identité et des projets), incertitude sur l’évolution, travail quotidien de gestion de la maladie (traitements, surveillance, organisation de la vie), retentissement social et professionnel, stigmatisation, fluctuation entre phases de stabilité et de crise. Le patient développe des savoirs expérientiels (sur son corps, ses traitements, l’adaptation au quotidien) complémentaires des savoirs médicaux, valorisés par les patients partenaires et pairs aidants.",
    SHS, saisie=multiple("+Remaniement de l’identité", "+Incertitude sur l’avenir", "+Savoirs expérientiels", "Vécu identique d’un patient à l’autre", "Perte de la capacité de décider")))
C(Carte("mchr-handicap", "119-01", "sante-publique", "Définition du handicap", "single", 2,
    "Handicap : quelle définition retient la loi de 2005 ?",
    ["Limitation d’activité ou de participation sociale"],
    ["Environnement", "Altération durable"],
    "Situation de handicap",
    "Loi du 11 février 2005 : constitue un handicap toute limitation d’activité ou restriction de participation à la vie en société subie dans son environnement par une personne en raison d’une altération substantielle, durable ou définitive d’une ou plusieurs fonctions physiques, sensorielles, mentales, cognitives ou psychiques, d’un polyhandicap ou d’un trouble de santé invalidant. Modèle de la CIF (OMS) : interaction entre déficience, activités, participation et facteurs environnementaux et personnels (modèle biopsychosocial).",
    LOI, saisie=unique("+Limitation d’activité ou participation", "Maladie aiguë invalidante temporaire", "Seulement une déficience motrice", "Incapacité au travail")))
C(Carte("mchr-aidants", "119-01", "sante-publique", "Les aidants", "multi", 2,
    "Ce qu’il faut savoir des proches aidants ?",
    ["Risque d’épuisement"],
    ["Pauses", "Repérage"],
    "Aider l’aidant",
    "Proche aidant : personne qui vient en aide de manière régulière et non professionnelle à un proche malade, âgé ou handicapé (≈ 9 à 11 millions en France). Risques : épuisement, troubles anxio-dépressifs, isolement, pathologies somatiques négligées, difficultés professionnelles et financières. Ressources : repérage par le médecin traitant (échelle de Zarit), solutions de répit (accueil de jour, hébergement temporaire, plateformes d’accompagnement et de répit), congé de proche aidant indemnisé, formation, associations.",
    SHS, saisie=multiple("+Risque d’épuisement", "+Solutions de répit", "+Congé de proche aidant", "Pas de dispositif de soutien", "Aidant forcément professionnel")))
C(Carte("mchr-soin", "119-02", "prises-en-charge", "Travail de soin et d’accompagnement", "multi", 3,
    "Principes du soin dans la maladie chronique ?",
    ["Décision médicale partagée"],
    ["Autonomie du patient", "Parcours"],
    "Prendre soin",
    "Dans la maladie chronique, l’objectif est moins la guérison que la qualité de vie et l’autonomie : relation de partenariat, décision médicale partagée, prise en compte des priorités et valeurs du patient, éducation thérapeutique (compétences d’autosoins et d’adaptation), coordination pluriprofessionnelle (médecin traitant, infirmier de pratique avancée, dispositifs d’appui à la coordination), continuité dans le temps, reconnaissance des difficultés des soignants (usure, sentiment d’impuissance). Le « prendre soin » (care) complète le « guérir » (cure).",
    SHS, saisie=multiple("+Décision médicale partagée", "+Éducation thérapeutique", "+Coordination pluriprofessionnelle", "Guérison comme objectif principal", "Décisions prises sans le patient")))
C(Carte("mchr-droits", "119-02", "sante-publique", "Dispositifs de compensation", "match", 3,
    "Associez chaque dispositif à sa fonction.",
    ["MDPH → guichet unique du handicap"],
    ["PCH", "ALD"],
    "Compensation",
    "MDPH : guichet unique (évaluation, orientation, attribution des droits par la CDAPH). Prestation de compensation du handicap (PCH) : aides humaines, techniques, aménagement du logement. Allocation aux adultes handicapés (AAH) : revenu minimum. Reconnaissance de la qualité de travailleur handicapé (RQTH) : emploi. Affection de longue durée (ALD) : prise en charge à 100 % des soins liés, sur protocole du médecin traitant. Allocation personnalisée d’autonomie (APA) : personnes âgées de 60 ans et plus.",
    LOI, saisie=appariement(("MDPH", "Guichet unique du handicap"), ("PCH", "Aides humaines et techniques"), ("RQTH", "Maintien et accès à l’emploi"), ("ALD", "Prise en charge à 100 % des soins"), ("APA", "Perte d’autonomie après 60 ans"))))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 13) ---
C(Carte("mchr-b-def1", "119-01", "maladies", "Handicap (loi 2005)", "single", 4,
    "Handicap (loi du 11 février 2005) : définition ?",
    ["Restriction de participation subie dans son environnement"],
    ["Altération", "Société"],
    "Définition",
    "Handicap (loi du 11 février 2005) : toute limitation d’activité ou restriction de participation à la vie en société subie dans son environnement par une personne en raison d’une altération substantielle, durable ou définitive d’une ou plusieurs fonctions. Aidant : personne qui vient en aide de manière régulière, à titre non professionnel (≈ 9 à 11 millions en France). La maladie chronique implique un travail quotidien de gestion de la maladie, une fluctuation entre phases de stabilité et de crise ; les savoirs expérientiels sont complémentaires des savoirs médicaux.",
    LOI, saisie=unique("+Restriction de participation subie dans son environnement", "Taux d’incapacité ≥ 80 %", "Reconnaissance par un médecin expert", "Inaptitude au travail")))
C(Carte("mchr-b-def2", "119-01", "sante-publique", "Aidants", "single", 5,
    "Proches aidants en France : estimation ?",
    ["≈ 9 à 11 millions"],
    ["Non professionnel", "Régulier"],
    "Effectif",
    "≈ 9 à 11 millions d’aidants viennent en aide de manière régulière à un proche, à titre non professionnel.",
    SHS, saisie=unique("+≈ 9 à 11 millions", "≈ 100 000", "≈ 30 millions", "≈ 1 million")))
C(Carte("mchr-b-def3", "119-01", "maladies", "Savoirs expérientiels", "single", 5,
    "Savoirs expérientiels des patients : place ?",
    ["Complémentaires des savoirs médicaux"],
    ["Vécu", "Pair"],
    "Statut",
    "Les savoirs issus du vécu de la maladie sont complémentaires des savoirs médicaux (patients partenaires, pair-aidance).",
    SHS, saisie=unique("+Complémentaires des savoirs médicaux", "Opposés aux savoirs médicaux", "Sans intérêt clinique", "Remplacent l’avis médical")))
C(Carte("mchr-b-def4", "119-01", "maladies", "Maladie chronique : vécu", "truefalse", 5,
    "Vivre avec une maladie chronique : vrai ou faux ?",
    ["Gestion quotidienne, fluctuations"],
    ["Travail", "Phases"],
    "Vécu",
    "La maladie chronique implique un travail quotidien de gestion (traitements, surveillance, adaptations), avec des fluctuations entre phases de stabilité et de crise.",
    SHS, saisie=vrai_faux(
        "V Elle demande un travail quotidien de gestion | Elle demande peu d’efforts au quotidien",
        "V L’évolution fluctue entre stabilité et crises | L’évolution est linéaire et prévisible",
        "V Le patient développe des savoirs propres | Le savoir du patient sur sa maladie est inutile aux soignants")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("mchr-i-acc1", "119-02", "prises-en-charge", "Maladie chronique : accompagnement", "multiple", 4,
    "Maladie chronique : principes de l’accompagnement ?",
    ["Prise en compte des priorités du patient", "Qualité de vie comme objectif", "Coordination des intervenants", "Reconnaissance des difficultés des soignants"],
    ["Parcours", "Long cours"],
    "Chronicité",
    "Dans la maladie chronique, l’objectif est moins la guérison que la qualité de vie : prise en compte des priorités du patient, éducation thérapeutique, coordination (dispositifs d’appui à la coordination, infirmier de pratique avancée), aides sociales (RQTH), reconnaissance des difficultés des soignants.",
    SHS, saisie=multiple("+Prise en compte des priorités du patient", "+Qualité de vie comme objectif", "+Coordination des intervenants", "+Reconnaissance des difficultés des soignants", "Guérison comme objectif premier", "Décision par le médecin référent")))
C(Carte("mchr-i-acc2", "119-02", "sante-publique", "Maladie chronique et emploi", "unique", 4,
    "Maladie chronique, maintien dans l’emploi : statut à demander ?",
    ["RQTH"],
    ["MDPH", "Travail"],
    "Emploi",
    "La reconnaissance de la qualité de travailleur handicapé (RQTH), demandée à la MDPH, ouvre l’accès à des aménagements de poste, à l’obligation d’emploi et aux aides de l’Agefiph.",
    LOI, saisie=unique("+RQTH", "ALD 30", "APA", "Invalidité catégorie 3")))
C(Carte("mchr-i-acc3", "119-02", "prises-en-charge", "Coordination du parcours", "multiple", 4,
    "Parcours complexe en ville : ressources de coordination ?",
    ["Dispositif d’appui à la coordination", "Infirmier de pratique avancée", "Médecin traitant", "Éducation thérapeutique"],
    ["Parcours", "Complexité"],
    "Coordination",
    "Ressources : médecin traitant (pivot), dispositifs d’appui à la coordination (DAC, fusion des réseaux, MAIA, PTA), infirmier de pratique avancée, programmes d’éducation thérapeutique, CPTS.",
    LOI, saisie=multiple("+Dispositif d’appui à la coordination", "+Infirmier de pratique avancée", "+Médecin traitant", "+Éducation thérapeutique", "Service des urgences en premier recours", "Médecine du travail en pivot")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("mchr-e3-aid1", "119-01", "sante-publique", "Proches aidants", "multiple", 2,
    "Proches aidants : risques et dispositifs ?",
    ["Risque d’épuisement", "Congé de proche aidant", "Solutions de répit"],
    ["Famille", "Handicap"],
    "Soutien",
    "Proches aidants : ≈ 9 à 11 millions en France ; risques : épuisement, isolement, dépression, troubles du sommeil, renoncement aux soins, difficultés professionnelles ; dispositifs : congé de proche aidant, solutions de répit (accueil de jour, hébergement temporaire), plateformes d’accompagnement et de répit, formation des aidants.",
    LOI, saisie=multiple("+Risque d’épuisement", "+Congé de proche aidant", "+Solutions de répit", "Interdiction de travailler", "Rémunération automatique par l’employeur")))
C(Carte("mchr-e3-disp1", "119-02", "prises-en-charge", "Maladie chronique : dispositifs", "match", 2,
    "Dispositif et fonction : appariez.",
    ["Appariement"],
    ["Chronique", "Organisation"],
    "Dispositifs",
    "Accompagnement de la maladie chronique et du handicap : MDPH (guichet unique du handicap : AAH, PCH, RQTH, orientation), RQTH (reconnaissance de la qualité de travailleur handicapé : maintien dans l’emploi), DAC (dispositif d’appui à la coordination des parcours complexes), ALD (prise en charge à 100 %), éducation thérapeutique.",
    LOI, saisie=appariement(("MDPH", "Guichet unique du handicap"), ("RQTH", "Maintien dans l’emploi"), ("DAC", "Coordination des parcours complexes"), ("ALD", "Prise en charge à 100 %"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("mchr-j3-hand1", "119-01", "sante-publique", "Handicap et aidants : définitions", "truefalse", 2,
    "Handicap et aidants : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Handicap", "Famille"],
    "Loi 2005",
    "Loi du 11 février 2005 : constitue un handicap toute limitation d’activité ou restriction de participation à la vie en société subie dans son environnement par une personne en raison d’une altération substantielle, durable ou définitive d’une ou plusieurs fonctions physiques, sensorielles, mentales, cognitives ou psychiques, ou d’un trouble de santé invalidant ; l’aidant est une personne non professionnelle qui vient en aide de manière régulière à un proche (≈ 9 à 11 millions en France).",
    LOI, saisie=vrai_faux("V Loi du 11 février 2005 | Loi du 4 mars 2002", "V Aidant non professionnel | Aidant salarié du médico-social", "F Environ 1 million d’aidants | Environ 9 à 11 millions d’aidants")))
C(Carte("v71-119-01", "119-01", "sante-publique", "Ce que l’environnement empêche", "unique", 2,
    "Subie dans son environnement, altération durable d’une fonction : quelle limitation ?",
    ["Limitation d’activité"],
    ["Dans son environnement", "Altération durable"],
    "Limitation",
    "Elle est subie dans un environnement donné.",
    ("Collège des enseignants de SHS en santé · Référentiel, item 119 Soins et accompagnement dans la maladie chronique et le handicap", "https://www.cdshs.fr"), saisie=unique("+Limitation d’activité", "Limitation de revenus", "Limitation de vitesse", "Limitation de séjour")))
C(Carte("v71-119-02", "119-01", "sante-publique", "Le malade qui sait", "unique", 2,
    "Patient expert dans une équipe soignante : comment situer son savoir d’expérience ?",
    ["Complémentaire des savoirs médicaux"],
    ["Vécu de la maladie", "Éducation thérapeutique"],
    "Place",
    "Il nourrit l’éducation thérapeutique.",
    ("Collège des enseignants de SHS en santé · Référentiel, item 119 Soins et accompagnement dans la maladie chronique et le handicap", "https://www.cdshs.fr"), saisie=unique("+Complémentaire des savoirs médicaux", "Supérieur aux savoirs médicaux", "Sans valeur pour l’équipe", "Réservé aux associations")))
C(Carte("v71-119-03", "119-02", "sante-publique", "Garder son emploi", "unique", 1,
    "Sclérose en plaques et bureau à aménager : quelle reconnaissance demander ?",
    ["RQTH"],
    ["MDPH", "Obligation d’emploi de 6 %"],
    "Statut",
    "Le salarié n’est pas obligé d’en informer son employeur.",
    ("Loi n° 2005-102 pour l’égalité des droits et des chances ; OMS · Classification internationale du fonctionnement (CIF, 2001)", "https://www.legifrance.gouv.fr"), saisie=unique("+RQTH", "CMU", "AGIRC", "RTT")))
