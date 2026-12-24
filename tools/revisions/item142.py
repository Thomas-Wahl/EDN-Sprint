"""Item 142 · Soins palliatifs en pédiatrie et périnatalité."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFAP = ("SFAP · Référentiel de soins palliatifs, item 142 Soins palliatifs pédiatriques et périnataux ; SFN · Soins palliatifs en néonatalogie", "https://www.sfap.org")
LEGI = ("Code civil art. 79-1 (acte d’enfant sans vie) ; loi du 6 décembre 2021 (nom et prénom de l’enfant sans vie)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[142], theme={142: "ped"}, icone={142: "child"}, etiquette={142: "Soins palliatifs périnataux"})
C = LOT.cartes.append

C(Carte("pped-antenatal", "142-01", "prises-en-charge", "Soins palliatifs en anténatal", "multi", 3,
    "Options devant une pathologie fœtale létale diagnostiquée en anténatal ?",
    ["Interruption médicale de grossesse"],
    ["Soins de confort", "CPDPN"],
    "Parents décideurs",
    "Devant une pathologie fœtale d’une particulière gravité, incurable (attestée par un centre pluridisciplinaire de diagnostic prénatal, CPDPN), le couple peut demander une interruption médicale de grossesse à tout terme, ou poursuivre la grossesse avec un projet d’accompagnement palliatif à la naissance : soins de confort, absence d’acharnement, présence des parents, rituels, élaboré avec l’équipe obstétricale, néonatale et l’équipe ressource régionale de soins palliatifs pédiatriques. La décision appartient au couple, informé de façon loyale.",
    SFAP, saisie=multiple("+Interruption médicale de grossesse", "+Accompagnement palliatif à la naissance", "+Décision du couple informé", "Réanimation maximale imposée", "Décision de l’équipe médicale")))
C(Carte("pped-neonat", "142-01", "prises-en-charge", "Limitation en réanimation néonatale", "multi", 3,
    "Spécificités des décisions de limitation en réanimation néonatale ?",
    ["Procédure collégiale"],
    ["Parents associés", "Obstination déraisonnable"],
    "Loi de 2016",
    "En réanimation néonatale (grande prématurité, encéphalopathie anoxo-ischémique sévère, malformations graves), la loi Claeys-Leonetti s’applique : refus de l’obstination déraisonnable, décision de limitation ou d’arrêt des traitements prise par le médecin après procédure collégiale, en recueillant l’avis des titulaires de l’autorité parentale (sans faire peser la décision sur eux), avec soins de confort (analgésie, sédation), présence des parents, peau à peau. Zone grise : naissance à 23-25 SA.",
    SFAP, saisie=multiple("+Procédure collégiale", "+Avis des parents recueilli", "+Analgésie et soins de confort", "Décision confiée aux parents", "Arrêt de l’analgésie")))
C(Carte("pped-deuil", "142-02", "sante-publique", "Deuil périnatal", "multi", 2,
    "Caractéristiques du deuil périnatal ?",
    ["Peu reconnu socialement"],
    ["Sentiments", "Avenir"],
    "Deuil invisible",
    "Le deuil périnatal (fausse couche tardive, mort fœtale in utero, IMG, décès néonatal) est souvent peu reconnu par l’entourage, marqué par la culpabilité (surtout maternelle), la perte de projets et d’une identité parentale ; risque de deuil compliqué, de dépression, de stress post-traumatique, de difficultés de couple, d’anxiété lors de la grossesse suivante (« enfant de remplacement »), et impact sur la fratrie. Accompagnement : voir et porter l’enfant si les parents le souhaitent, souvenirs (photos, empreintes), suivi psychologique, associations.",
    SFAP, saisie=multiple("+Peu reconnu par l’entourage", "+Culpabilité fréquente", "+Anxiété lors de la grossesse suivante", "Moins intense qu’un autre deuil", "Ne concerne que la mère")))
C(Carte("pped-enfant-sans-vie", "142-02", "sante-publique", "Acte d’enfant sans vie", "single", 3,
    "Ce que permet l’acte d’enfant sans vie ?",
    ["Prénom, nom et livret de famille"],
    ["Certificat d’accouchement", "Funérailles"],
    "Reconnaissance",
    "Un acte d’enfant sans vie peut être établi par l’officier d’état civil sur présentation d’un certificat médical d’accouchement (quel que soit le terme, à partir d’environ 14-15 SA selon la pratique), à la demande des parents, sans condition de poids ni de terme minimal légal : il permet d’inscrire l’enfant sur le livret de famille, de lui donner un ou des prénoms et, depuis la loi de 2021, un nom, et d’organiser des obsèques. Il ne crée pas de filiation ni de personnalité juridique.",
    LEGI, saisie=unique("+Prénom, nom et livret de famille", "Personnalité juridique complète", "Droit à l’héritage", "Obligation d’autopsie")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 20) ---
C(Carte("pped-l-per1", "142-01", "sante-publique", "Soins palliatifs périnatals", "truefalse", 4,
    "Soins palliatifs en périnatalité : vrai ou faux ?",
    ["Évaluer"],
    ["Naissance", "Fœtus"],
    "Spécificités",
    "Devant une pathologie fœtale d’une particulière gravité attestée par un centre pluridisciplinaire de diagnostic prénatal, les parents peuvent choisir une IMG ou la poursuite de la grossesse avec un accompagnement palliatif à la naissance, élaboré avec l’équipe obstétricale et néonatale ; appui de l’équipe ressource régionale de soins palliatifs pédiatriques. En réanimation néonatale (encéphalopathie anoxo-ischémique sévère), décision d’arrêt des traitements prise par le médecin après procédure collégiale.",
    SFAP, saisie=vrai_faux("V Attestation par un CPDPN | Attestation par le médecin traitant", "V Équipe ressource régionale pédiatrique | Équipe ressource limitée à l’adulte", "V Décision d’arrêt après procédure collégiale | Décision d’arrêt par les parents en autonomie")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pped-a-acs1", "142-02", "sante-publique", "Acte d’enfant sans vie", "truefalse", 3,
    "Acte d’enfant sans vie : vrai ou faux ?",
    ["Évaluer"],
    ["État civil", "Certificat"],
    "Cadre légal",
    "Un acte d’enfant sans vie peut être établi par l’officier d’état civil sur présentation d’un certificat médical d’accouchement, sans condition de poids ni de terme minimal légal (en pratique à partir d’environ 14-15 SA). Il ne crée pas de filiation ni de personnalité juridique ; il permet d’inscrire un prénom et d’organiser des obsèques.",
    LEGI, saisie=vrai_faux("V Sans seuil de poids légal | Seuil légal de 500 g", "V Pas de personnalité juridique | Crée une personnalité juridique", "V Certificat médical d’accouchement | Certificat de décès néonatal")))
C(Carte("pped-a-acs2", "142-02", "sante-publique", "Document pour l’état civil", "unique", 3,
    "Acte d’enfant sans vie : document médical requis ?",
    ["Certificat médical d’accouchement"],
    ["Officier", "Mairie"],
    "Démarche",
    "L’officier d’état civil établit l’acte d’enfant sans vie sur présentation d’un certificat médical d’accouchement.",
    LEGI, saisie=unique("+Certificat médical d’accouchement", "Certificat de décès", "Déclaration de grossesse à la CPAM", "Acte de naissance")))
C(Carte("pped-a-acs3", "142-02", "prises-en-charge", "Accompagnement du deuil périnatal", "multiple", 3,
    "Deuil périnatal : accompagnement des parents ?",
    ["Voir l’enfant s’ils le souhaitent", "Porter l’enfant", "Recueillir des souvenirs"],
    ["Rituels", "Parents"],
    "Accompagnement",
    "Proposer sans imposer : voir et porter l’enfant si les parents le souhaitent, recueillir des souvenirs (photos, empreintes), nommer l’enfant, organiser des obsèques ; soutien psychologique, y compris après une fausse couche tardive.",
    SFAP, saisie=multiple("+Voir l’enfant s’ils le souhaitent", "+Porter l’enfant", "+Recueillir des souvenirs", "Éviter d’évoquer l’enfant", "Imposer la présentation du corps")))
C(Carte("pped-a-acs4", "142-02", "sante-publique", "Filiation et enfant sans vie", "unique", 3,
    "Acte d’enfant sans vie : effet juridique ?",
    ["Pas de filiation"],
    ["Prénom", "Obsèques"],
    "Cadre légal",
    "L’acte d’enfant sans vie ne crée ni filiation ni personnalité juridique ; il permet d’inscrire un prénom sur le livret de famille et d’organiser des obsèques.",
    LEGI, saisie=unique("+Pas de filiation", "Filiation établie", "Droits successoraux", "Numéro de sécurité sociale")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pped-e3-dec1", "142-02", "sante-publique", "Deuil périnatal : seuil", "unique", 2,
    "Enfant né sans vie : seuil OMS de viabilité ?",
    ["22 SA ou 500 g"],
    ["Grossesse", "Naissance"],
    "Seuil",
    "Deuil périnatal : souvent peu reconnu socialement ; seuil OMS : 22 SA ou 500 g ; un acte d’enfant sans vie peut être établi sur certificat médical d’accouchement, sans condition de terme depuis 2008 (permet prénom, nom, livret de famille, sans filiation) ; accompagnement : voir l’enfant, souvenirs, rituels, suivi du deuil.",
    LEGI, saisie=unique("+22 SA ou 500 g", "28 SA ou 1 000 g", "15 SA ou 200 g", "32 SA ou 1 500 g")))
C(Carte("v71-142-01", "142-02", "sante-publique", "Ce que l’acte n’apporte pas", "unique", 3,
    "Pas de personnalité juridique, loi de 2021 : quelle limite de l’acte ?",
    ["Pas de filiation"],
    ["Pas de personnalité juridique", "Loi de 2021"],
    "Effet",
    "Les obsèques restent possibles à la demande des parents.",
    ("Code civil art. 79-1 (acte d’enfant sans vie) ; loi du 6 décembre 2021 (nom et prénom de l’enfant sans vie)", "https://www.legifrance.gouv.fr"), saisie=unique("+Pas de filiation", "Pas d’obsèques possibles", "Pas de congé maternité possible", "Pas de prénom possible")))
C(Carte("v71-142-02", "142-02", "seuils", "Une limite internationale", "unique", 2,
    "OMS : quel terme ou quel poids définit la viabilité ?",
    ["22 SA ou 500 g"],
    ["Statistiques de mortalité périnatale", "Certificat"],
    "Seuil",
    "Ce n’est pas un seuil de réanimation.",
    ("Code civil art. 79-1 (acte d’enfant sans vie) ; loi du 6 décembre 2021 (nom et prénom de l’enfant sans vie)", "https://www.legifrance.gouv.fr"), saisie=unique("+22 SA ou 500 g", "15 SA ou 100 g", "28 SA ou 1 000 g", "32 SA ou 1 500 g")))
C(Carte("v71-142-03", "142-02", "sante-publique", "Une trace officielle", "unique", 2,
    "Fausse couche tardive à 17 SA : que peut-on faire inscrire à l’état civil ?",
    ["Prénom, nom et livret de famille"],
    ["Certificat d’accouchement", "Démarche facultative"],
    "Droits",
    "La mention du nom est possible depuis 2021.",
    ("Code civil art. 79-1 (acte d’enfant sans vie) ; loi du 6 décembre 2021 (nom et prénom de l’enfant sans vie)", "https://www.legifrance.gouv.fr"), saisie=unique("+Prénom, nom et livret de famille", "Héritage et nationalité", "Droit de vote", "Pension d’orphelin")))
