"""Item 181 · La sécurité sanitaire des produits destinés à l’homme. La veille sanitaire."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CSP = ("Collège universitaire des enseignants de santé publique · Référentiel, item 181 Sécurité sanitaire", "https://www.cuesp.fr")
ANSM = ("ANSM · Les vigilances et la déclaration des effets indésirables", "https://ansm.sante.fr")
ANSES = ("Anses · Cosmétovigilance et tatouvigilance, missions reprises le 1er janvier 2024", "https://www.anses.fr/fr/actualite/nouvelles-missions-securite-sanitaire-produits-cosmetiques-tatouage")
HAS = ("HAS · Événements indésirables graves associés aux soins, déclaration et accréditation", "https://www.has-sante.fr")

LOT = Lot(items=[181], theme={181: "prevention"}, icone={181: "shield"}, etiquette={181: "Sécurité sanitaire et vigilances"})
C = LOT.cartes.append

def V(cid, obj, notion, enonce, ans, signes, disc, corr, src, choix, diff=2, case="sante-publique"):
    C(Carte(cid, obj, case, notion, "single", diff, enonce, [ans], signes, disc, corr, src, saisie=unique("+" + ans, *choix)))

C(Carte("secs-definition", "181-01", "sante-publique", "Définition de la sécurité sanitaire", "single", 2,
    "Définition de la sécurité sanitaire ?",
    ["Protection contre les risques liés aux soins et produits"],
    ["Médicaments", "État"],
    "Protection",
    "La sécurité sanitaire est la protection de la santé de la population contre les risques liés aux activités de prévention, de diagnostic et de soins, à l’utilisation des produits de santé et des produits destinés à l’homme (aliments, cosmétiques), et aux facteurs environnementaux. Elle relève de la responsabilité de l’État, appuyé par des agences (ANSM, Anses, Santé publique France, Agence de la biomédecine) créées après les crises du sang contaminé, de l’hormone de croissance, de la vache folle et du Mediator.",
    CSP, saisie=unique("+Prévention des risques liés aux soins", "Assurance des professionnels de santé", "Gestion financière des hôpitaux", "Accès universel aux soins")))
C(Carte("secs-crise", "181-02", "sante-publique", "Définition de la crise sanitaire", "truefalse", 2,
    "Vrai ou faux sur la crise sanitaire ?",
    ["Événement dépassant les capacités habituelles de réponse"],
    ["Ampleur", "ORSAN"],
    "Dépassement",
    "Crise sanitaire : événement, souvent brutal et inattendu, touchant ou menaçant la santé d’un grand nombre de personnes, qui dépasse les capacités habituelles de réponse du système de santé et nécessite une organisation exceptionnelle (dispositif ORSAN, plans blancs des établissements, cellules de crise de l’ARS et du ministère). Elle comporte une dimension médiatique, sociale et politique. Exemples : canicule de 2003, pandémie de COVID-19, attentats.",
    CSP, saisie=vrai_faux("V Elle dépasse les capacités habituelles de réponse | Elle reste dans les capacités habituelles de réponse", "V Les établissements disposent d’un plan blanc | Les établissements n’ont pas de plan prévu", "F Elle concerne un patient isolé", "F Elle se gère sans organisation particulière | Elle exige une organisation particulière")))
C(Carte("secs-veille-vigilance", "181-03", "sante-publique", "Veille et vigilance sanitaires", "match", 2,
    "Associez chaque notion à sa définition.",
    ["Vigilance → surveillance des effets indésirables d’un produit"],
    ["Signal", "Produit"],
    "Veille et vigilance",
    "Veille sanitaire : recueil, analyse et interprétation continus de données et de signaux (sanitaires, environnementaux) pour détecter précocement une menace et alerter les pouvoirs publics (Santé publique France). Vigilance sanitaire : surveillance des événements indésirables liés à l’utilisation d’un produit ou d’une pratique de santé, après sa mise sur le marché ou en pratique courante, reposant sur la déclaration par les professionnels et les usagers, avec évaluation et mesures correctrices. Alerte : signal validé appelant une réponse.",
    CSP, saisie=appariement(("Veille sanitaire", "Détection précoce des menaces"), ("Vigilance", "Événements indésirables d’un produit"), ("Alerte", "Signal validé appelant une réponse"))))
C(Carte("secs-produits", "181-04", "medicaments", "Produits de santé destinés à l’homme", "multi", 2,
    "Produits de santé relevant de l’ANSM ?",
    ["Médicaments"],
    ["Large champ de compétence", "Hors aliments"],
    "Produits de santé",
    "Produits de santé destinés à l’homme (compétence de l’ANSM) : médicaments, produits biologiques (vaccins, médicaments dérivés du sang), produits sanguins labiles (pour l’hémovigilance), dispositifs médicaux et dispositifs médicaux de diagnostic in vitro, produits cellulaires et de thérapie génique, matières premières pharmaceutiques. Les cosmétiques et les produits de tatouage relèvent depuis 2024 de l’Anses (vigilance) et de la DGCCRF (contrôle), comme les aliments et compléments alimentaires ; les organes et tissus de l’Agence de la biomédecine.",
    ANSM, saisie=multiple("+Médicaments", "+Dispositifs médicaux", "+Réactifs de diagnostic in vitro", "+Produits sanguins labiles", "Produits cosmétiques", "Compléments alimentaires")))
V("secs-evaluation", "181-05", "Principe d’évaluation", "Principe de sécurité sanitaire fondé sur l’analyse bénéfice-risque d’un produit ?",
  "Principe d’évaluation", ["Bénéfice-risque", "Expertise"], "Évaluation",
  "Principe d’évaluation : toute décision de sécurité sanitaire repose sur une évaluation scientifique du rapport bénéfice-risque, par une expertise indépendante et pluridisciplinaire, réévaluée tout au long de la vie du produit (de l’autorisation à la surveillance après commercialisation). Il est complété par les principes de précaution, d’impartialité et de transparence, et par la séparation entre évaluation et gestion du risque.",
  CSP, ["Principe de précaution", "Principe de transparence", "Principe d’impartialité"], diff=3, case="methodologie")
V("secs-precaution", "181-06", "Principe de précaution", "Agir sans attendre la certitude scientifique d’un risque grave : quel principe ?",
  "Principe de précaution", ["Risque non démontré", "Constitution"], "Incertitude",
  "Principe de précaution (Charte de l’environnement, inscrit dans la Constitution en 2005) : lorsqu’un dommage grave et irréversible est possible, l’absence de certitude scientifique ne doit pas retarder l’adoption de mesures effectives et proportionnées, provisoires et révisables, accompagnées de recherches pour réduire l’incertitude. À distinguer de la prévention, qui porte sur un risque avéré et connu.",
  CSP, ["Principe de prévention", "Principe d’évaluation", "Principe de transparence"])
V("secs-impartialite", "181-07", "Principe d’impartialité", "Principe imposant aux experts une déclaration publique d’intérêts ?",
  "Principe d’impartialité", ["Liens d’intérêts", "Indépendance"], "DPI",
  "Principe d’impartialité : les décisions et expertises doivent être indépendantes de tout intérêt économique ou politique. Les experts des agences remplissent une déclaration publique d’intérêts (DPI), rendue publique sur le site unique DPI-Santé ; un expert en conflit d’intérêts ne participe pas aux travaux concernés. Renforcé par la loi Bertrand de 2011 (après le Mediator), avec la base Transparence-Santé des liens entre industriels et professionnels.",
  CSP, ["Principe de précaution", "Principe de proportionnalité", "Principe d’évaluation"], diff=3, case="methodologie")
V("secs-transparence", "181-08", "Principe de transparence", "Principe imposant de rendre publiques les décisions et leurs motifs ?",
  "Principe de transparence", ["Publication", "Confiance"], "Publicité",
  "Principe de transparence : les données, avis, décisions des agences sanitaires et leurs motifs, ainsi que les liens d’intérêts des experts, sont rendus publics (publication des avis, comptes rendus de commissions, base Transparence-Santé), afin de permettre le débat et de restaurer la confiance du public. Il s’accompagne d’une information claire des professionnels et des usagers sur les risques.",
  CSP, ["Principe d’impartialité", "Principe de précaution", "Principe d’évaluation"], diff=3, case="methodologie")
C(Carte("secs-pharmacovigilance", "181-09", "medicaments", "Pharmacovigilance", "truefalse", 1,
    "Vrai ou faux sur la pharmacovigilance ?",
    ["Tout professionnel peut déclarer un effet indésirable"],
    ["Réseau régional", "Patients"],
    "CRPV",
    "Pharmacovigilance : surveillance, évaluation et prévention des effets indésirables des médicaments, y compris en cas de mésusage, d’erreur médicamenteuse, de surdosage ou d’abus. Déclaration obligatoire par les médecins, chirurgiens-dentistes, sages-femmes et pharmaciens de tout effet indésirable suspecté (en particulier grave ou inattendu), ouverte aux autres professionnels et aux patients, au centre régional de pharmacovigilance (CRPV) ou sur le portail national des signalements. L’ANSM coordonne et prend les mesures (modification du RCP, suspension, retrait).",
    ANSM, saisie=vrai_faux("V Les patients peuvent déclarer eux-mêmes | Les médecins sont les déclarants exclusifs", "V La déclaration se fait au CRPV ou sur le portail national | La déclaration se fait à l’Ordre des médecins", "F Les effets connus sont les seuls à déclarer | Les effets inattendus doivent aussi être déclarés", "F Le mésusage est exclu du champ | Le mésusage entre dans le champ")))
C(Carte("secs-addictovigilance", "181-10", "medicaments", "Addictovigilance", "single", 2,
    "Structure régionale de l’addictovigilance ?",
    ["CEIP-A"],
    ["Abus", "Dépendance"],
    "Centres d’évaluation régionaux",
    "Addictovigilance (pharmacodépendance) : surveillance des cas d’abus, de dépendance et d’usage détourné des substances psychoactives, médicamenteuses ou non (hors alcool et tabac). Elle repose sur les centres d’évaluation et d’information sur la pharmacodépendance-addictovigilance (CEIP-A), coordonnés par l’ANSM, avec des outils comme les ordonnances suspectes (OSIAP) et les enquêtes de soumission chimique. Déclaration obligatoire par les professionnels de santé.",
    ANSM, saisie=unique("+CEIP-A", "CRPV", "CPias", "CPP")))
C(Carte("secs-hemovigilance", "181-11", "biologie", "Hémovigilance", "truefalse", 1,
    "Vrai ou faux sur l’hémovigilance ?",
    ["De la collecte jusqu’au suivi du receveur"],
    ["Traçabilité", "Donneur"],
    "Toute la chaîne",
    "Hémovigilance : surveillance de l’ensemble de la chaîne transfusionnelle, de la collecte du sang chez le donneur jusqu’au suivi des receveurs : effets indésirables chez les receveurs et les donneurs, incidents graves de la chaîne, informations post-don. Elle impose la traçabilité de chaque produit sanguin labile. Organisation : correspondants d’hémovigilance des établissements et de l’EFS, coordonnateurs régionaux (ARS), ANSM. Déclaration de tout effet indésirable sur e-FIT.",
    ANSM, saisie=vrai_faux("V Elle inclut les effets indésirables chez le donneur | Elle exclut les effets indésirables chez le donneur", "V Elle impose la traçabilité des produits sanguins | La traçabilité des produits sanguins est facultative", "F Elle ne concerne que les médicaments dérivés du sang | Elle concerne les produits sanguins labiles", "F La déclaration est facultative | La déclaration est obligatoire")))
V("secs-materiovigilance", "181-12", "Matériovigilance", "Vigilance des incidents liés aux dispositifs médicaux ?",
  "Matériovigilance", ["Dispositif médical", "Incident"], "Dispositifs",
  "Matériovigilance : surveillance des incidents ou risques d’incidents résultant de l’utilisation des dispositifs médicaux (pompes, prothèses, stimulateurs, implants mammaires). Déclaration obligatoire et sans délai à l’ANSM des incidents graves par les professionnels et les fabricants, via le correspondant local de matériovigilance de l’établissement. Traçabilité des dispositifs implantables.",
  ANSM, ["Réactovigilance", "Biovigilance", "Pharmacovigilance"])
V("secs-reactovigilance", "181-13", "Réactovigilance", "Vigilance des dispositifs médicaux de diagnostic in vitro (réactifs) ?",
  "Réactovigilance", ["Diagnostic in vitro", "Laboratoire"], "Réactifs",
  "Réactovigilance : surveillance des incidents et risques d’incidents liés aux dispositifs médicaux de diagnostic in vitro (réactifs, automates, autotests), par exemple un faux négatif d’un test de dépistage. Déclaration à l’ANSM par les utilisateurs (laboratoires) et les fabricants, via le correspondant local de réactovigilance.",
  ANSM, ["Matériovigilance", "Hémovigilance", "Toxicovigilance"], diff=3)
V("secs-cosmetovigilance", "181-14", "Cosmétovigilance", "Vigilance des effets indésirables des produits cosmétiques ?",
  "Cosmétovigilance", ["Cosmétique", "Allergie"], "Cosmétiques",
  "Cosmétovigilance : surveillance des effets indésirables liés à l’utilisation des produits cosmétiques (dermatite de contact allergique, brûlures par colorations capillaires). Déclaration des effets indésirables graves par les professionnels de santé, et possible par les consommateurs, à l’Anses depuis 2024 (auparavant à l’ANSM), via le portail national des signalements.",
  ANSES, ["Matériovigilance", "Nutrivigilance", "Biovigilance"], diff=3)
V("secs-tatouage", "181-15", "Vigilance des produits de tatouage", "Agence en charge de la vigilance des produits de tatouage ?",
  "Anses", ["Tatouage", "Encres"], "Produits de santé et assimilés",
  "La vigilance des produits de tatouage (encres) est assurée depuis le 1er janvier 2024 par l’Anses (auparavant par l’ANSM) : surveillance des effets indésirables (réactions allergiques, granulomes, infections, réactions à l’IRM) déclarés par les professionnels de santé et les usagers. Le contrôle de la composition des encres (substances interdites) revient à la DGCCRF.",
  ANSES, ["ANSM", "Agence de la biomédecine", "Santé publique France"], diff=3)
C(Carte("secs-identitovigilance", "181-16", "methodologie", "Identitovigilance", "truefalse", 1,
    "Vrai ou faux sur l’identitovigilance ?",
    ["Vérifier l’identité à chaque étape du soin"],
    ["INS", "Bracelet"],
    "Bon patient",
    "Identitovigilance : système de surveillance et de prévention des erreurs et risques liés à l’identification des patients, pour garantir le bon soin au bon patient. Mesures : identité nationale de santé (INS), recueil de l’identité sur pièce justificative, questions ouvertes au patient (« quels sont vos nom, prénom et date de naissance ? »), bracelet d’identification, vérification à chaque acte (prélèvement, transfusion, chirurgie, administration de médicaments), déclaration des erreurs. Les erreurs d’identité sont une cause majeure d’événements indésirables graves.",
    HAS, saisie=vrai_faux("V L’identité est vérifiée par une question ouverte | L’identité est vérifiée par une question fermée", "V L’identité nationale de santé fiabilise l’identification | L’identité nationale de santé fragilise l’identification", "F Demander « êtes-vous monsieur X ? » suffit", "F Elle ne concerne que la transfusion | Elle concerne toutes les étapes du soin")))
C(Carte("secs-infectiovigilance", "181-17", "germes", "Infectiovigilance", "single", 2,
    "Infection associée aux soins à signaler à l’ARS et au CPias ?",
    ["Infection nosocomiale grave ou inhabituelle"],
    ["Signalement", "Signalement électronique"],
    "e-SIN",
    "Infectiovigilance : surveillance et prévention des infections associées aux soins. Les établissements doivent signaler sans délai à l’ARS et au centre d’appui pour la prévention des infections associées aux soins (CPias), via le portail e-SIN, les infections nosocomiales rares ou particulières (germe inhabituel, résistance, localisation), graves (décès), liées à un dispositif ou un produit contaminé, ou survenant en cas groupés (épidémie). Organisation locale : équipe opérationnelle d’hygiène.",
    CSP, saisie=unique("+Infection nosocomiale grave ou inhabituelle", "Infection urinaire sur sonde", "Colonisation à staphylocoque sensible", "Fièvre postopératoire")))
V("secs-toxicovigilance", "181-18", "Toxicovigilance", "Structures assurant la toxicovigilance ?",
  "Centres antipoison", ["Intoxication", "Coordination nationale"], "Réponse téléphonique d’urgence",
  "Toxicovigilance : surveillance des effets toxiques pour l’homme d’un produit, d’une substance ou d’une pollution (produits ménagers, plantes, champignons, monoxyde de carbone, produits industriels), en vue de mener des actions d’alerte, de prévention et de formation. Elle repose sur les centres antipoison et de toxicovigilance (réponse téléphonique à l’urgence), coordonnés par l’Anses.",
  CSP, ["CRPV", "CEIP-A", "Correspondants d’hémovigilance"], diff=3)
V("secs-nutrivigilance", "181-19", "Nutrivigilance", "Agence chargée de la nutrivigilance (compléments alimentaires) ?",
  "Anses", ["Compléments alimentaires", "Aliments enrichis"], "Agence de l’alimentation",
  "Nutrivigilance : surveillance des effets indésirables liés à la consommation de compléments alimentaires, d’aliments enrichis, de nouveaux aliments et de denrées destinées à une alimentation particulière (boissons énergisantes, produits de musculation, plantes). Elle est confiée à l’Anses (Agence nationale de sécurité sanitaire de l’alimentation, de l’environnement et du travail) ; déclaration par les professionnels de santé.",
  CSP, ["ANSM", "Santé publique France", "HAS"], diff=3)
V("secs-biovigilance", "181-20", "Biovigilance", "Vigilance des organes, tissus et cellules à usage thérapeutique ?",
  "Biovigilance", ["Greffe", "Donneur"], "Éléments du corps humain",
  "Biovigilance : surveillance des incidents et effets indésirables liés aux organes, tissus, cellules et lait maternel à finalité thérapeutique, du prélèvement à la greffe et au suivi des receveurs et des donneurs vivants (transmission d’une infection ou d’un cancer par le greffon). Elle est assurée par l’Agence de la biomédecine (anciennement par l’ANSM pour les tissus et cellules).",
  CSP, ["Hémovigilance", "Matériovigilance", "Infectiovigilance"], diff=3)
C(Carte("secs-ansm", "181-21", "medicaments", "Missions de l’ANSM", "multi", 3,
    "Missions de l’ANSM ?",
    ["Autoriser et surveiller les produits de santé"],
    ["AMM", "Contrôle"],
    "Produits de santé",
    "Agence nationale de sécurité du médicament et des produits de santé (ANSM, 2012, ex-Afssaps) : évaluation et autorisation (autorisations d’accès précoce et compassionnel, essais cliniques, AMM nationales), surveillance des produits de santé tout au long de leur vie (pilotage des vigilances), contrôle en laboratoire, inspection des sites de fabrication, information des professionnels et du public, mesures de police sanitaire (suspension, retrait, rappel de lots). Établissement public sous tutelle du ministère de la Santé. Le prix et le remboursement ne relèvent pas de l’ANSM.",
    ANSM, saisie=multiple("+Autorisation des essais cliniques", "+Pilotage des vigilances", "+Inspection des sites de fabrication", "+Retrait de lots", "Fixation du prix des médicaments", "Certification des hôpitaux")))
V("secs-anses", "181-22", "Anses", "Agence de sécurité sanitaire de l’alimentation, de l’environnement et du travail ?",
  "Anses", ["Alimentation", "Environnement"], "Trois champs",
  "Anses : évalue les risques sanitaires liés à l’alimentation, à l’environnement (air, eau, ondes, substances chimiques) et au travail, ainsi qu’à la santé et au bien-être animal et végétal ; délivre les autorisations des produits phytopharmaceutiques, biocides et médicaments vétérinaires ; coordonne la nutrivigilance, la toxicovigilance (centres antipoison) et la pharmacovigilance vétérinaire.",
  CSP, ["ANSM", "Santé publique France", "HAS"], diff=3)
C(Carte("secs-abm", "181-23", "sante-publique", "Agence de la biomédecine", "multi", 3,
    "Domaines de compétence de l’Agence de la biomédecine ?",
    ["Prélèvement et greffe d’organes"],
    ["AMP", "ADN"],
    "Quatre domaines",
    "L’Agence de la biomédecine (2004) intervient dans quatre domaines : prélèvement et greffe d’organes, de tissus et de cellules (gestion de la liste nationale d’attente, registre des refus, répartition des greffons), assistance médicale à la procréation, diagnostic prénatal et préimplantatoire, génétique humaine. Elle assure la biovigilance et l’AMP vigilance, et encadre la recherche sur l’embryon.",
    CSP, saisie=multiple("+Greffe d’organes", "+Assistance médicale à la procréation", "+Diagnostic préimplantatoire", "+Génétique humaine", "Transfusion sanguine", "Pharmacovigilance")))
C(Carte("secs-has-eig", "181-24", "methodologie", "Déclaration des événements indésirables graves", "truefalse", 3,
    "Vrai ou faux sur la déclaration des événements indésirables graves associés aux soins ?",
    ["Déclaration obligatoire à l’ARS"],
    ["Événement grave lié aux soins", "Analyse"],
    "EIGS",
    "Événement indésirable grave associé aux soins (EIGS) : événement inattendu au regard de l’état de santé du patient, dont les conséquences sont le décès, la mise en jeu du pronostic vital ou un déficit fonctionnel permanent. Déclaration obligatoire par tout professionnel ou établissement à l’ARS (portail national des signalements), en deux temps : déclaration initiale sans délai, puis analyse approfondie des causes dans les 3 mois. La HAS analyse les déclarations au niveau national. Les médecins de spécialités à risque peuvent déclarer des événements porteurs de risque dans le cadre de l’accréditation.",
    HAS, saisie=vrai_faux("V La déclaration se fait à l’ARS | La déclaration se fait au CRPV", "V Une analyse des causes suit la déclaration initiale | La déclaration n’est pas suivie d’une analyse des causes", "F Les décès sont les seuls concernés | Les mises en jeu du pronostic vital sont aussi concernées", "F La déclaration est anonyme et facultative | La déclaration est obligatoire")))
C(Carte("secs-has-missions", "181-25", "methodologie", "Missions de la HAS dans la qualité des soins", "multi", 3,
    "Missions de la HAS en qualité et sécurité des soins ?",
    ["Certification des établissements de santé"],
    ["Mesure", "Spécialités à risque"],
    "Qualité",
    "Haute Autorité de santé (2004), autorité publique indépendante : certification des établissements de santé (tous les 4 ans), accréditation des médecins des spécialités à risque, indicateurs de qualité et de sécurité des soins (IQSS), recommandations de bonne pratique, évaluation des médicaments, dispositifs et actes (avis sur le remboursement), analyse nationale des EIGS, développement professionnel continu et évaluation des pratiques.",
    HAS, saisie=multiple("+Certification des établissements", "+Accréditation des médecins à risque", "+Indicateurs de qualité", "+Recommandations de bonne pratique", "Inspection des usines de médicaments", "Remboursement des soins")))
C(Carte("secs-spf-cnr", "181-26", "sante-publique", "Santé publique France et CNR", "truefalse", 3,
    "Vrai ou faux sur Santé publique France et les centres nationaux de référence ?",
    ["Les CNR sont désignés sur proposition de Santé publique France"],
    ["Surveillance", "Expertise microbiologique"],
    "Veille",
    "Santé publique France (2016, fusion de l’InVS, de l’Inpes et de l’Eprus) : observation épidémiologique et surveillance, veille et alerte sanitaire, promotion de la santé et prévention, préparation et réponse aux crises (réserve sanitaire). Les centres nationaux de référence (CNR), laboratoires experts désignés pour 5 ans par le ministre sur proposition de Santé publique France, assurent l’expertise microbiologique, la surveillance et l’alerte pour un agent pathogène.",
    CSP, saisie=vrai_faux("V Les CNR apportent l’expertise microbiologique | Les CNR n’apportent pas d’expertise microbiologique", "V Santé publique France gère la réserve sanitaire | La réserve sanitaire dépend de l’Ordre des médecins", "F Santé publique France délivre les AMM | L’ANSM délivre les AMM nationales", "F Les CNR soignent les patients infectés | Les CNR ne soignent pas les patients")))
C(Carte("secs-never-events", "181-27", "methodologie", "Événements qui ne devraient jamais arriver", "multi", 2,
    "Exemples d’« événements qui ne devraient jamais arriver » (never events) liés aux médicaments ?",
    ["Erreur d’administration de potassium injectable"],
    ["Événements évitables graves", "Évitables"],
    "Never events",
    "L’ANSM a établi une liste de 12 événements qui ne devraient jamais arriver (never events), erreurs médicamenteuses graves et évitables, par exemple : erreur d’administration de potassium injectable, erreur de voie d’administration (injection intrathécale au lieu d’intraveineuse, vincristine), surdosage en méthotrexate oral (prise quotidienne au lieu d’hebdomadaire), erreur de débit d’administration, erreur de dose ou de produit avec les anticoagulants, l’insuline, la morphine, les anticancéreux, administration d’un médicament à un patient allergique connu.",
    ANSM, saisie=multiple("+Potassium injectable mal administré", "+Méthotrexate oral pris tous les jours", "+Vincristine injectée en intrathécal", "+Erreur de dose d’insuline", "Céphalée sous paracétamol", "Nausées sous antibiotique")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "secs-evaluation": "lot-181-05",
    "secs-precaution": "lot-181-06",
    "secs-impartialite": "lot-181-07",
    "secs-transparence": "lot-181-08",
    "secs-materiovigilance": "lot-181-12",
    "secs-reactovigilance": "lot-181-13",
    "secs-cosmetovigilance": "lot-181-14",
    "secs-tatouage": "lot-181-15",
    "secs-toxicovigilance": "lot-181-18",
    "secs-nutrivigilance": "lot-181-19",
    "secs-biovigilance": "lot-181-20",
    "secs-anses": "lot-181-22",
    "secs-definition": "edn-181-01-v58",
    "secs-crise": "edn-181-02-v58",
    "secs-veille-vigilance": "lot-181-03",
    "secs-produits": "lot-181-04",
    "secs-pharmacovigilance": "lot-181-09",
    "secs-addictovigilance": "lot-181-10",
    "secs-hemovigilance": "lot-181-11",
    "secs-identitovigilance": "lot-181-16",
    "secs-infectiovigilance": "lot-181-17",
    "secs-ansm": "lot-181-21",
    "secs-abm": "lot-181-23",
    "secs-has-eig": "lot-181-24",
    "secs-has-missions": "lot-181-25",
    "secs-spf-cnr": "lot-181-26",
    "secs-never-events": "lot-181-27"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("secs-i-inf1", "181-17", "sante-publique", "Infectiovigilance", "multiple", 4,
    "Infection associée aux soins à signaler sans délai à l’ARS ?",
    ["Liée à un dispositif médical", "Due à un produit contaminé", "Survenant en cas groupés", "Décès lié à l’infection"],
    ["EOH", "e-SIN"],
    "Signalement",
    "Les établissements doivent signaler sans délai à l’ARS (et au CPias, via e-SIN) les infections associées aux soins rares ou particulières : liées à un dispositif ou un produit contaminé, survenant en cas groupés, ayant entraîné un décès, à germe inhabituel ou BHRe. Organisation locale : CLIN et équipe opérationnelle d’hygiène.",
    CSP, saisie=multiple("+Liée à un dispositif médical", "+Due à un produit contaminé", "+Survenant en cas groupés", "+Décès lié à l’infection", "Cystite isolée sur sonde", "Colonisation cutanée banale")))
C(Carte("secs-i-inf2", "181-17", "sante-publique", "Infectiovigilance : acteurs", "match", 4,
    "Acteur et rôle en infectiovigilance : appariez.",
    ["Appariement"],
    ["Hôpital", "Région"],
    "Organisation",
    "EOH (équipe opérationnelle d’hygiène) : prévention et investigation locale. CLIN ou commission : politique de l’établissement. ARS : destinataire des signalements. CPias : appui régional. Santé publique France : niveau national.",
    CSP, saisie=appariement(("EOH", "Investigation locale"), ("ARS", "Réception des signalements"), ("CPias", "Appui régional"), ("Santé publique France", "Niveau national"))))
C(Carte("secs-i-add1", "181-10", "sante-publique", "Addictovigilance", "multiple", 4,
    "Addictovigilance : caractéristiques ?",
    ["CEIP-A", "Déclaration obligatoire par les professionnels", "Ordonnances suspectes", "Enquêtes de soumission chimique"],
    ["Psychoactif", "Usage détourné"],
    "Pharmacodépendance",
    "L’addictovigilance surveille les cas d’abus, de dépendance et d’usage détourné des substances psychoactives (médicaments ou non). Elle repose sur les centres d’évaluation et d’information sur la pharmacodépendance-addictovigilance (CEIP-A), avec des outils comme les ordonnances suspectes (OSIAP) et les enquêtes de soumission chimique. Déclaration obligatoire par les professionnels de santé.",
    ANSM, saisie=multiple("+CEIP-A", "+Déclaration obligatoire par les professionnels", "+Ordonnances suspectes", "+Enquêtes de soumission chimique", "Centres régionaux de pharmacovigilance", "Signalement aux douanes")))
C(Carte("secs-i-add2", "181-10", "sante-publique", "Vigilance et structure", "match", 4,
    "Vigilance et structure régionale : appariez.",
    ["Appariement"],
    ["Signalement", "Région"],
    "Vigilances",
    "Pharmacovigilance : CRPV. Addictovigilance : CEIP-A. Toxicovigilance : centres antipoison. Hémovigilance : correspondants d’hémovigilance et coordonnateurs régionaux.",
    ANSM, saisie=appariement(("Pharmacovigilance", "CRPV"), ("Addictovigilance", "CEIP-A"), ("Toxicovigilance", "Centre antipoison"))))
C(Carte("secs-i-add3", "181-10", "sante-publique", "Soumission chimique", "unique", 4,
    "Suspicion de soumission chimique : réseau mobilisé ?",
    ["Addictovigilance"],
    ["CEIP-A", "Enquête"],
    "Vigilance",
    "Les enquêtes de soumission chimique et l’analyse des ordonnances suspectes relèvent de l’addictovigilance (réseau des CEIP-A, ANSM).",
    ANSM, saisie=unique("+Addictovigilance", "Hémovigilance", "Matériovigilance", "Identitovigilance")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("secs-l-def1", "181-01", "sante-publique", "Sécurité sanitaire", "truefalse", 3,
    "Sécurité sanitaire : vrai ou faux ?",
    ["Évaluer"],
    ["État", "Agences"],
    "Définition",
    "La sécurité sanitaire vise à protéger la population contre les risques liés aux soins, à l’utilisation des produits de santé et des produits destinés à l’homme, aux maladies transmissibles et aux facteurs environnementaux. Elle relève de la responsabilité de l’État, appuyé par des agences créées après les crises du sang contaminé (ANSM, Santé publique France, Agence de la biomédecine, Anses).",
    CSP, saisie=vrai_faux("V Responsabilité de l’État | Responsabilité des industriels avant l’État", "V Agences créées après le sang contaminé | Agences créées après la Seconde Guerre mondiale", "V Inclut les facteurs environnementaux | Ignore l’environnement")))
C(Carte("secs-l-def2", "181-01", "sante-publique", "Agences de sécurité sanitaire", "match", 3,
    "Agence et champ : appariez.",
    ["Appariement"],
    ["État", "Crises"],
    "Agences",
    "ANSM : produits de santé. Santé publique France : surveillance, alerte, prévention. Agence de la biomédecine : greffes, procréation, génétique. Anses : alimentation, environnement, travail (dont compléments alimentaires).",
    CSP, saisie=appariement(("ANSM", "Produits de santé"), ("Santé publique France", "Surveillance et alerte"), ("Agence de la biomédecine", "Greffes et procréation"), ("Anses", "Alimentation et environnement"))))
C(Carte("secs-l-vei1", "181-03", "sante-publique", "Veille et vigilance", "match", 3,
    "Notion et définition : appariez.",
    ["Appariement"],
    ["Surveillance", "Déclaration"],
    "Définitions",
    "Veille sanitaire : recueil, analyse et interprétation continus de données pour alerter les pouvoirs publics (Santé publique France). Vigilance : surveillance des effets indésirables d’un produit ou d’une pratique de santé après sa mise sur le marché, reposant sur la déclaration par les professionnels (pharmacovigilance, matériovigilance, hémovigilance).",
    CSP, saisie=appariement(("Veille sanitaire", "Alerter les pouvoirs publics"), ("Pharmacovigilance", "Effets d’un médicament commercialisé"), ("Matériovigilance", "Incidents des dispositifs médicaux"))))
C(Carte("secs-l-pro1", "181-04", "sante-publique", "Produits de santé", "multiple", 3,
    "Produits relevant de l’ANSM plutôt que d’une autre agence ?",
    ["Médicaments dérivés du sang", "Matières premières pharmaceutiques", "Dispositifs médicaux"],
    ["Agence", "Champ"],
    "Champ",
    "Produits de compétence de l’ANSM : médicaments (dont dérivés du sang), matières premières pharmaceutiques, dispositifs médicaux et de diagnostic in vitro, produits sanguins labiles. Les organes et tissus relèvent de l’Agence de la biomédecine ; les compléments alimentaires et, depuis 2024, les cosmétiques relèvent de l’Anses.",
    ANSM, saisie=multiple("+Médicaments dérivés du sang", "+Matières premières pharmaceutiques", "+Dispositifs médicaux", "Compléments alimentaires", "Greffons d’organes")))
C(Carte("secs-l-cri1", "181-02", "sante-publique", "Crise sanitaire", "truefalse", 3,
    "Crise sanitaire : organisation et médias, vrai ou faux ?",
    ["Évaluer"],
    ["Urgence", "Organisation"],
    "Définition",
    "Une crise sanitaire est un événement menaçant la santé d’un grand nombre de personnes, qui nécessite une organisation exceptionnelle (plans blancs des établissements, plan ORSAN, cellule de crise) ; elle comporte une dimension médiatique et politique (canicule 2003, pandémie de COVID-19).",
    CSP, saisie=vrai_faux("V Organisation exceptionnelle | Organisation habituelle suffisante", "V Dimension médiatique | Sans dimension médiatique", "V Plans blancs des établissements | Plans blancs des entreprises privées")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("secs-a-nev1", "181-27", "sante-publique", "Never events", "truefalse", 3,
    "Never events de l’ANSM : vrai ou faux ?",
    ["Évaluer"],
    ["Évitables", "Liste"],
    "Never events",
    "L’ANSM a établi une liste de 12 événements qui ne devraient jamais arriver (never events), graves et évitables : erreur de voie d’administration, prise quotidienne au lieu d’hebdomadaire du méthotrexate oral, erreur de produit avec les anticoagulants, surdosage en morphine, en potassium injectable, en insuline…",
    ANSM, saisie=vrai_faux("V Événements évitables | Événements inévitables", "V Méthotrexate quotidien au lieu d’hebdomadaire | Méthotrexate hebdomadaire au lieu de quotidien", "V Liste établie par l’ANSM | Liste établie par l’OMS")))
C(Carte("secs-a-nev2", "181-27", "medicaments", "Médicaments des never events", "multiple", 3,
    "Never events : médicaments concernés ?",
    ["Méthotrexate oral", "Potassium injectable", "Morphine"],
    ["Erreur", "Surdosage"],
    "Médicaments",
    "Exemples : méthotrexate oral pris quotidiennement au lieu d’hebdomadairement, potassium injectable, morphine et opioïdes, anticoagulants, insuline, colchicine, injection intrathécale de vinca-alcaloïdes.",
    ANSM, saisie=multiple("+Méthotrexate oral", "+Potassium injectable", "+Morphine", "Paracétamol à dose usuelle", "Sérum physiologique")))
C(Carte("secs-a-hem1", "181-11", "sante-publique", "Hémovigilance", "truefalse", 3,
    "Transfusion et vigilance : vrai ou faux ?",
    ["Évaluer"],
    ["Transfusion", "Donneur"],
    "Organisation",
    "L’hémovigilance assure la surveillance de l’ensemble de la chaîne transfusionnelle, du donneur au receveur : effets indésirables chez les receveurs et les donneurs, incidents graves de la chaîne, informations post-don. Organisation : correspondants d’hémovigilance des établissements et de l’EFS, coordonnateurs régionaux, ANSM.",
    ANSM, saisie=vrai_faux("V Couvre aussi les donneurs | Ignore les donneurs", "V Informations post-don incluses | Informations post-don exclues", "V Coordonnateurs régionaux | Pas d’échelon régional")))
C(Carte("secs-a-idv1", "181-16", "sante-publique", "Identitovigilance", "multiple", 2,
    "Identitovigilance : bonnes pratiques ?",
    ["Identité vérifiée sur pièce justificative", "Question ouverte : nom, date de naissance", "Bracelet d’identification"],
    ["Erreur", "Patient"],
    "Identitovigilance",
    "L’identitovigilance est un système de surveillance et de prévention des erreurs et risques liés à l’identification des patients : recueil de l’identité sur pièce justificative (INS), question ouverte (« quels sont vos nom, prénom, date de naissance ? »), bracelet. Les erreurs d’identité sont une cause majeure d’événements indésirables graves.",
    HAS, saisie=multiple("+Identité vérifiée sur pièce justificative", "+Question ouverte : nom, date de naissance", "+Bracelet d’identification", "Question fermée « Vous êtes bien M. X ? »", "Identification par le numéro de chambre")))
C(Carte("secs-a-pre1", "181-06", "sante-publique", "Principe de précaution", "truefalse", 3,
    "Principe de précaution : vrai ou faux ?",
    ["Évaluer"],
    ["Constitution", "Incertitude"],
    "Précaution",
    "Lorsqu’un dommage grave et irréversible est possible, l’absence de certitude scientifique ne doit pas retarder l’adoption de mesures effectives et proportionnées, accompagnées de recherches pour réduire l’incertitude. Inscrit dans la Constitution en 2005 (Charte de l’environnement). À distinguer de la prévention, qui porte sur un risque avéré.",
    CSP, saisie=vrai_faux("V Risque incertain | Risque avéré", "V Mesures proportionnées | Mesures maximales quel que soit le risque", "V Constitution depuis 2005 | Constitution depuis 1958")))
C(Carte("secs-a-pre2", "181-06", "sante-publique", "Précaution ou prévention", "match", 3,
    "Principe et risque visé : appariez.",
    ["Appariement"],
    ["Incertitude", "Sécurité"],
    "Distinction",
    "Précaution : risque potentiel, incertain scientifiquement. Prévention : risque avéré, connu. Charte de l’environnement : texte constitutionnel du principe de précaution (2005).",
    CSP, saisie=appariement(("Précaution", "Risque incertain"), ("Prévention", "Risque avéré"), ("Charte de l’environnement", "Valeur constitutionnelle"))))
C(Carte("secs-a-pre3", "181-06", "sante-publique", "Précaution : texte", "unique", 3,
    "Principe de précaution : texte constitutionnel ?",
    ["Charte de l’environnement"],
    ["2005", "Dommage"],
    "Précaution",
    "Le principe de précaution figure à l’article 5 de la Charte de l’environnement, adossée à la Constitution en 2005.",
    CSP, saisie=unique("+Charte de l’environnement", "Code de déontologie", "Loi Kouchner", "Traité de Rome")))
C(Carte("secs-a-imp1", "181-07", "sante-publique", "Principe d’impartialité", "multiple", 3,
    "Impartialité de l’expertise sanitaire : outils ?",
    ["Déclaration publique d’intérêts", "Exclusion de l’expert en conflit", "Base Transparence-Santé"],
    ["Experts", "Agences"],
    "Impartialité",
    "Les expertises doivent être indépendantes de tout intérêt économique : les experts des agences remplissent une déclaration publique d’intérêts, rendue publique sur le site unique DPI-Santé ; un expert en conflit d’intérêts ne participe pas aux travaux concernés ; croisement avec la base Transparence-Santé des liens entre industriels et professionnels. Renforcé par la loi Bertrand de 2011.",
    CSP, saisie=multiple("+Déclaration publique d’intérêts", "+Exclusion de l’expert en conflit", "+Base Transparence-Santé", "Expertise rémunérée par l’industriel", "Anonymat des experts")))
C(Carte("secs-a-imp2", "181-07", "sante-publique", "Loi Bertrand", "unique", 3,
    "Loi renforçant l’impartialité de l’expertise après le Mediator : année ?",
    ["2011"],
    ["Conflits", "Experts"],
    "Impartialité",
    "La loi Bertrand du 29 décembre 2011 renforce la sécurité sanitaire : déclaration publique d’intérêts, Transparence-Santé, création de l’ANSM.",
    CSP, saisie=unique("+2011", "1998", "2002", "2016")))
C(Carte("secs-a-imp3", "181-07", "sante-publique", "Site des déclarations", "unique", 3,
    "Déclarations publiques d’intérêts des experts : site ?",
    ["DPI-Santé"],
    ["Experts", "Publication"],
    "Impartialité",
    "Les déclarations publiques d’intérêts des experts sont publiées sur le site unique DPI-Santé ; les avantages versés par les industriels figurent sur Transparence-Santé.",
    CSP, saisie=unique("+DPI-Santé", "Ameli", "Légifrance", "Data.gouv")))
C(Carte("secs-a-tra1", "181-08", "sante-publique", "Principe de transparence", "truefalse", 3,
    "Principe de transparence : vrai ou faux ?",
    ["Évaluer"],
    ["Agences", "Débat"],
    "Transparence",
    "La transparence impose la publication des décisions des agences sanitaires, des comptes rendus de commissions, ainsi que les liens d’intérêts des experts (base Transparence-Santé), afin de permettre le débat. Il s’accompagne d’une information claire des professionnels et du public.",
    CSP, saisie=vrai_faux("V Comptes rendus de commissions publiés | Comptes rendus confidentiels", "V Liens d’intérêts publiés | Liens d’intérêts secrets", "V Information du public | Information réservée aux experts")))
C(Carte("secs-a-tra2", "181-08", "sante-publique", "Transparence : objectif", "unique", 3,
    "Principe de transparence en sécurité sanitaire : finalité ?",
    ["Permettre le débat public"],
    ["Décisions", "Publication"],
    "Transparence",
    "La publication des décisions, avis et liens d’intérêts vise à permettre le débat et la confiance du public.",
    CSP, saisie=unique("+Permettre le débat public", "Protéger le secret industriel", "Réduire le nombre d’experts", "Accélérer les AMM")))
C(Carte("secs-a-tra3", "181-08", "sante-publique", "Transparence : contenus", "multiple", 3,
    "Transparence : éléments publiés ?",
    ["Décisions des agences", "Comptes rendus de commissions", "Liens d’intérêts des experts"],
    ["Public", "État"],
    "Transparence",
    "Sont rendus publics les décisions des agences sanitaires, les comptes rendus de commissions et les liens d’intérêts des experts.",
    CSP, saisie=multiple("+Décisions des agences", "+Comptes rendus de commissions", "+Liens d’intérêts des experts", "Dossiers médicaux des patients", "Secrets de fabrication")))
C(Carte("secs-a-cos1", "181-14", "sante-publique", "Cosmétovigilance", "truefalse", 3,
    "Cosmétovigilance : vrai ou faux ?",
    ["Évaluer"],
    ["Cosmétique", "Signalement"],
    "Cosmétovigilance",
    "Déclaration des effets indésirables graves par les professionnels de santé (obligatoire) et possible par les consommateurs, à l’Anses depuis 2024, via le portail national des signalements. Exemples : dermatite de contact allergique, brûlures par colorations capillaires.",
    ANSES, saisie=vrai_faux("V Déclaration possible par les consommateurs | Déclaration interdite aux consommateurs", "V Portail national des signalements | Courrier au fabricant", "V Brûlures par colorations capillaires | Effets des cosmétiques non surveillés")))
C(Carte("secs-a-cos2", "181-14", "sante-publique", "Cosmétique : agence", "unique", 3,
    "Effet indésirable grave d’un cosmétique : à qui déclarer ?",
    ["Anses"],
    ["Portail", "Allergie"],
    "Cosmétovigilance",
    "Les effets indésirables graves des produits cosmétiques sont déclarés à l’Anses depuis le 1er janvier 2024 (auparavant à l’ANSM), via le portail national des signalements.",
    ANSES, saisie=unique("+Anses", "ANSM", "Agence de la biomédecine", "Ordre des pharmaciens")))
C(Carte("secs-a-cos3", "181-14", "complications", "Effets des cosmétiques", "multiple", 3,
    "Cosmétovigilance : effets typiquement déclarés ?",
    ["Dermatite de contact allergique", "Brûlure par coloration capillaire", "Œdème du visage"],
    ["Cosmétique", "Peau"],
    "Effets",
    "Effets typiques : dermatite de contact allergique (paraphénylènediamine des teintures), brûlures par colorations capillaires, œdème du visage.",
    ANSES, saisie=multiple("+Dermatite de contact allergique", "+Brûlure par coloration capillaire", "+Œdème du visage", "Hépatite virale", "Fracture")))
C(Carte("secs-a-tat1", "181-15", "sante-publique", "Vigilance des tatouages", "truefalse", 3,
    "Vigilance des produits de tatouage : vrai ou faux ?",
    ["Évaluer"],
    ["Encres", "Anses"],
    "Tatouage",
    "La vigilance des produits de tatouage (Anses depuis 2024) repose sur la surveillance des effets indésirables déclarés par les professionnels de santé ; la DGCCRF contrôle la composition des encres. Effets : réactions allergiques (encre rouge), infections, réactions à l’IRM (brûlures, pigments métalliques).",
    ANSES, saisie=vrai_faux("V Composition des encres contrôlée | Encres sans contrôle", "V Réactions possibles à l’IRM | Interaction avec l’IRM inconnue", "V Déclaration par les professionnels de santé | Déclaration réservée aux tatoueurs")))
C(Carte("secs-a-tat2", "181-15", "complications", "Complications des tatouages", "multiple", 3,
    "Tatouage : effets indésirables surveillés ?",
    ["Réactions allergiques", "Infections", "Réactions à l’IRM"],
    ["Encre", "Pigments"],
    "Tatouage",
    "Effets surveillés : réactions allergiques (surtout encre rouge), infections, granulomes, réactions à l’IRM (sensation de brûlure liée aux pigments métalliques).",
    ANSES, saisie=multiple("+Réactions allergiques", "+Infections", "+Réactions à l’IRM", "Hypoglycémie", "Fractures")))
C(Carte("secs-a-tat3", "181-15", "sante-publique", "Tatouage : autorité", "unique", 3,
    "Vigilance des produits de tatouage : autorité ?",
    ["Anses"],
    ["Encres", "Signalement"],
    "Tatouage",
    "L’Anses assure la vigilance des produits de tatouage depuis le 1er janvier 2024 (auparavant l’ANSM) ; la DGCCRF contrôle la composition des encres.",
    ANSES, saisie=unique("+Anses", "Agence de la biomédecine", "ANSM", "HAS")))
C(Carte("secs-a-tox1", "181-18", "sante-publique", "Toxicovigilance", "truefalse", 3,
    "Toxicovigilance : vrai ou faux ?",
    ["Évaluer"],
    ["Antipoison", "Alerte"],
    "Toxicovigilance",
    "La toxicovigilance est la surveillance des effets toxiques pour l’homme d’un produit, naturel ou de synthèse, en vue de mener des actions d’alerte, de prévention et de formation. Elle s’appuie sur les centres antipoison (réponse téléphonique à l’urgence) et concerne produits ménagers, industriels, monoxyde de carbone, plantes, champignons.",
    CSP, saisie=vrai_faux("V Centres antipoison impliqués | Centres antipoison exclus", "V Produits ménagers surveillés | Produits ménagers hors champ", "V Actions d’alerte et de prévention | Actions limitées au recensement")))
C(Carte("secs-a-tox2", "181-18", "sante-publique", "Centres antipoison", "unique", 2,
    "Toxicovigilance : structures de réponse téléphonique à l’urgence ?",
    ["Centres antipoison"],
    ["Toxique", "Appel"],
    "Toxicovigilance",
    "Les centres antipoison assurent la réponse téléphonique à l’urgence toxicologique et alimentent la toxicovigilance, coordonnée par l’Anses.",
    CSP, saisie=unique("+Centres antipoison", "SAMU social", "CPAM", "Centres de référence maladies rares")))
C(Carte("secs-a-tox3", "181-18", "sante-publique", "Champ de la toxicovigilance", "multiple", 3,
    "Toxicovigilance : produits surveillés ?",
    ["Produits ménagers", "Monoxyde de carbone", "Produits industriels"],
    ["Intoxication", "Exposition"],
    "Champ",
    "Le champ couvre les produits non médicamenteux : produits ménagers, industriels, monoxyde de carbone, plantes, champignons, substances illicites.",
    CSP, saisie=multiple("+Produits ménagers", "+Monoxyde de carbone", "+Produits industriels", "Dispositifs implantables", "Produits sanguins labiles")))
C(Carte("secs-a-nut1", "181-19", "sante-publique", "Nutrivigilance", "truefalse", 3,
    "Nutrivigilance : vrai ou faux ?",
    ["Évaluer"],
    ["Compléments", "Anses"],
    "Nutrivigilance",
    "La nutrivigilance assure la surveillance des effets indésirables liés à la consommation de compléments alimentaires, d’aliments enrichis, de nouveaux aliments et de denrées destinées à une alimentation particulière. Elle est coordonnée par l’Anses (Agence nationale de sécurité sanitaire de l’alimentation), avec déclaration par les professionnels de santé.",
    CSP, saisie=vrai_faux("V Coordonnée par l’Anses | Coordonnée par l’ANSM", "V Compléments alimentaires inclus | Compléments alimentaires exclus", "V Nouveaux aliments inclus | Nouveaux aliments exclus")))
C(Carte("secs-a-nut2", "181-19", "sante-publique", "Nutrivigilance : agence", "unique", 3,
    "Hépatite après un complément alimentaire : agence de vigilance ?",
    ["Anses"],
    ["Compléments", "Déclaration"],
    "Nutrivigilance",
    "Les effets indésirables des compléments alimentaires relèvent de la nutrivigilance de l’Anses ; ceux des médicaments, de la pharmacovigilance de l’ANSM.",
    CSP, saisie=unique("+Anses", "ANSM", "Agence de la biomédecine", "HAS")))
C(Carte("secs-a-nut3", "181-19", "sante-publique", "Produits de la nutrivigilance", "multiple", 3,
    "Nutrivigilance : produits concernés ?",
    ["Compléments alimentaires", "Aliments enrichis", "Nouveaux aliments"],
    ["Anses", "Alimentation"],
    "Champ",
    "Compléments alimentaires, aliments enrichis, nouveaux aliments et denrées destinées à une alimentation particulière.",
    CSP, saisie=multiple("+Compléments alimentaires", "+Aliments enrichis", "+Nouveaux aliments", "Médicaments génériques", "Dispositifs médicaux")))
C(Carte("secs-a-bio1", "181-20", "sante-publique", "Biovigilance", "truefalse", 3,
    "Biovigilance : vrai ou faux ?",
    ["Évaluer"],
    ["Greffe", "Prélèvement"],
    "Biovigilance",
    "La biovigilance est la surveillance des incidents et effets indésirables liés aux organes, tissus, cellules et lait maternel à finalité thérapeutique, du prélèvement à la greffe. Elle est assurée par l’Agence de la biomédecine (anciennement par l’ANSM pour les tissus et cellules).",
    CSP, saisie=vrai_faux("V Assurée par l’Agence de la biomédecine | Assurée par l’Anses", "V Lait maternel thérapeutique inclus | Lait maternel exclu", "V Du prélèvement à la greffe | Limitée au suivi après greffe")))
C(Carte("secs-a-bio2", "181-20", "sante-publique", "Biovigilance : agence", "unique", 3,
    "Biovigilance : agence responsable ?",
    ["Agence de la biomédecine"],
    ["Organes", "Tissus"],
    "Biovigilance",
    "La biovigilance (organes, tissus, cellules, lait maternel à usage thérapeutique) est assurée par l’Agence de la biomédecine.",
    CSP, saisie=unique("+Agence de la biomédecine", "ANSM", "Anses", "Santé publique France")))
C(Carte("secs-a-bio3", "181-20", "sante-publique", "Champ de la biovigilance", "multiple", 3,
    "Biovigilance : produits concernés ?",
    ["Organes", "Tissus", "Lait maternel thérapeutique"],
    ["Greffe", "Surveillance"],
    "Champ",
    "Organes, tissus, cellules et lait maternel à finalité thérapeutique ; les produits sanguins labiles relèvent de l’hémovigilance.",
    CSP, saisie=multiple("+Organes", "+Tissus", "+Lait maternel thérapeutique", "Produits sanguins labiles", "Compléments alimentaires")))
C(Carte("secs-a-eva1", "181-05", "sante-publique", "Principe d’évaluation", "truefalse", 3,
    "Principe d’évaluation en sécurité sanitaire : vrai ou faux ?",
    ["Évaluer"],
    ["Produit", "Expertise"],
    "Évaluation",
    "La balance bénéfice-risque d’un produit est évaluée par une expertise indépendante et pluridisciplinaire, de l’autorisation à la surveillance après commercialisation, et réévaluée tout au long de la vie du produit ; l’évaluation est distincte de la gestion du risque. Il est complété par les principes de précaution, d’impartialité et de transparence.",
    ANSM, saisie=vrai_faux("V Réévaluation tout au long de la vie du produit | Évaluation unique à l’AMM", "V Expertise pluridisciplinaire | Expertise par l’industriel", "V Évaluation distincte de la gestion | Évaluation confondue avec la gestion")))
C(Carte("secs-a-ansm1", "181-21", "sante-publique", "ANSM", "multiple", 3,
    "Agence du médicament : compétences ?",
    ["Autorisations d’accès précoce", "Contrôle en laboratoire", "Mesures de police sanitaire"],
    ["Médicament", "Tutelle"],
    "ANSM",
    "L’ANSM, établissement public sous tutelle du ministère de la Santé, évalue et autorise les produits de santé (AMM nationales, essais cliniques, autorisations d’accès précoce et compassionnel), assure les vigilances, le contrôle en laboratoire, l’inspection et des mesures de police sanitaire. Le prix et le remboursement ne relèvent pas de l’ANSM.",
    ANSM, saisie=multiple("+Autorisations d’accès précoce", "+Contrôle en laboratoire", "+Mesures de police sanitaire", "Fixation du prix", "Décision de remboursement")))
C(Carte("secs-a-has1", "181-25", "sante-publique", "HAS et sécurité des soins", "multiple", 3,
    "Haute Autorité de santé : rôle en sécurité des soins ?",
    ["Analyse nationale des EIGS", "Certification des établissements", "Développement professionnel continu"],
    ["Autorité", "Qualité"],
    "HAS",
    "La HAS, autorité publique indépendante, certifie les établissements, analyse au niveau national les déclarations d’événements indésirables graves associés aux soins (EIGS), accrédite les médecins de spécialités à risque, participe au développement professionnel continu, publie des indicateurs de qualité et de sécurité des soins et évalue les médicaments.",
    HAS, saisie=multiple("+Analyse nationale des EIGS", "+Certification des établissements", "+Développement professionnel continu", "Délivrance des AMM", "Contrôle des encres de tatouage")))
C(Carte("secs-a-mat1", "181-12", "sante-publique", "Matériovigilance", "truefalse", 3,
    "Matériovigilance : vrai ou faux ?",
    ["Évaluer"],
    ["Dispositifs", "Correspondant"],
    "Matériovigilance",
    "La matériovigilance surveille les incidents et risques d’incidents résultant de l’utilisation des dispositifs médicaux (implants mammaires, pompes, prothèses). Déclaration sans délai à l’ANSM des incidents graves par les professionnels, via le correspondant local de matériovigilance de l’établissement. Traçabilité des dispositifs implantables.",
    ANSM, saisie=vrai_faux("V Déclaration sans délai des incidents graves | Déclaration annuelle groupée", "V Correspondant local en établissement | Pas de correspondant local", "V Traçabilité des implants | Traçabilité facultative des implants")))
C(Carte("secs-a-mat2", "181-12", "sante-publique", "Matériovigilance : exemple", "unique", 3,
    "Rupture d’un implant mammaire : vigilance ?",
    ["Matériovigilance"],
    ["Dispositif", "ANSM"],
    "Vigilances",
    "Les incidents liés aux dispositifs médicaux (implants mammaires, prothèses, pompes) relèvent de la matériovigilance, déclarés à l’ANSM.",
    ANSM, saisie=unique("+Matériovigilance", "Pharmacovigilance", "Réactovigilance", "Biovigilance")))
C(Carte("secs-a-mat3", "181-12", "sante-publique", "Correspondant de matériovigilance", "unique", 3,
    "Incident grave avec une pompe à perfusion à l’hôpital : circuit de déclaration ?",
    ["Correspondant local puis ANSM"],
    ["Dispositif", "Établissement"],
    "Circuit",
    "Le professionnel déclare l’incident sans délai via le correspondant local de matériovigilance de l’établissement, qui transmet à l’ANSM.",
    ANSM, saisie=unique("+Correspondant local puis ANSM", "Fabricant directement, sans intermédiaire", "CPAM", "Agence de la biomédecine")))
C(Carte("secs-a-rea1", "181-13", "sante-publique", "Réactovigilance", "truefalse", 3,
    "Réactovigilance : vrai ou faux ?",
    ["Évaluer"],
    ["Laboratoire", "Réactifs"],
    "Réactovigilance",
    "La réactovigilance surveille les incidents et risques d’incidents liés aux dispositifs médicaux de diagnostic in vitro (réactifs, automates), par exemple un faux négatif d’un test de dépistage. Déclaration à l’ANSM par les utilisateurs via le correspondant local de réactovigilance.",
    ANSM, saisie=vrai_faux("V Dispositifs de diagnostic in vitro | Dispositifs implantables", "V Faux négatif de dépistage déclaré | Faux négatif non déclarable", "V Correspondant local de réactovigilance | Déclaration au fabricant")))
C(Carte("secs-a-rea2", "181-13", "sante-publique", "Réactovigilance : exemple", "unique", 3,
    "Test de dépistage VIH donnant un faux négatif lié au réactif : vigilance ?",
    ["Réactovigilance"],
    ["Laboratoire", "Diagnostic"],
    "Vigilances",
    "Un incident lié à un dispositif médical de diagnostic in vitro (réactif, automate) relève de la réactovigilance.",
    ANSM, saisie=unique("+Réactovigilance", "Matériovigilance", "Hémovigilance", "Toxicovigilance")))
C(Carte("secs-a-rea3", "181-13", "sante-publique", "Vigilances et produits", "match", 3,
    "Vigilance et produit : appariez.",
    ["Appariement"],
    ["ANSM", "Surveillance"],
    "Vigilances",
    "Réactovigilance : réactifs de diagnostic in vitro. Matériovigilance : dispositifs médicaux. Hémovigilance : produits sanguins labiles. Biovigilance : organes, tissus, cellules.",
    ANSM, saisie=appariement(("Réactovigilance", "Diagnostic in vitro"), ("Matériovigilance", "Dispositifs médicaux"), ("Hémovigilance", "Produits sanguins labiles"), ("Biovigilance", "Organes et tissus"))))
C(Carte("secs-a-anses1", "181-22", "sante-publique", "Anses", "multiple", 3,
    "Anses : missions ?",
    ["Risques liés à l’alimentation", "Autorisation des phytopharmaceutiques", "Médicaments vétérinaires"],
    ["Environnement", "Travail"],
    "Anses",
    "L’Anses évalue les risques sanitaires liés à l’alimentation, à l’environnement, au travail, à la santé et au bien-être animal, aux substances chimiques ; elle délivre les autorisations des produits phytopharmaceutiques et des médicaments vétérinaires, et coordonne la nutrivigilance et la toxicovigilance.",
    CSP, saisie=multiple("+Risques liés à l’alimentation", "+Autorisation des phytopharmaceutiques", "+Médicaments vétérinaires", "AMM des médicaments humains", "Certification des hôpitaux")))
C(Carte("secs-a-anses2", "181-22", "sante-publique", "Anses ou ANSM", "match", 3,
    "Produit et agence d’autorisation : appariez.",
    ["Appariement"],
    ["Agences", "Mission"],
    "Agences",
    "Médicament humain : ANSM (ou EMA). Médicament vétérinaire : Anses. Produit phytopharmaceutique (pesticide) : Anses. Organes et greffes : Agence de la biomédecine.",
    CSP, saisie=appariement(("Médicament humain", "ANSM"), ("Médicament vétérinaire", "Anses"), ("Pesticide", "Autorisation par l’Anses"), ("Greffe", "Agence de la biomédecine"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("secs-c-abm2", "181-23", "sante-publique", "Registre des refus", "unique", 3,
    "Registre national des refus de prélèvement : géré par ?",
    ["Agence de la biomédecine"],
    ["Greffe", "Refus"],
    "Gestion",
    "L’Agence de la biomédecine gère le registre des refus et la liste nationale d’attente, et répartit les greffons.",
    CSP, saisie=unique("+Agence de la biomédecine", "ANSM", "Établissement français du sang", "CNIL")))
C(Carte("secs-c-eig1", "181-24", "sante-publique", "Déclaration d’un EIGS", "truefalse", 3,
    "Événement indésirable grave associé aux soins : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Signalement", "Analyse"],
    "EIGS",
    "Événement inattendu au regard de l’état de santé du patient, entraînant décès, mise en jeu du pronostic vital ou déficit fonctionnel permanent ; déclaration sur le portail national des signalements, puis analyse approfondie des causes dans les 3 mois. Les médecins de spécialités à risque peuvent déclarer des événements porteurs de risque dans le cadre de l’accréditation.",
    HAS, saisie=vrai_faux("V Analyse des causes dans les 3 mois | Analyse des causes dans les 3 ans", "V Événement inattendu | Évolution attendue de la maladie", "V Portail national des signalements | Courrier au conseil de l’Ordre")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("secs-e3-ansm1", "181-21", "sante-publique", "ANSM : statut", "truefalse", 2,
    "ANSM : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Agence"],
    "Statut",
    "ANSM (Agence nationale de sécurité du médicament et des produits de santé) : établissement public sous tutelle du ministère de la Santé ; missions : AMM nationales, autorisations d’accès précoce et compassionnel, essais cliniques, vigilances (pharmacovigilance, matériovigilance), inspection, contrôle qualité, information.",
    ANSM, saisie=vrai_faux("V Sous tutelle du ministère de la Santé | Sous tutelle de l’Assurance maladie", "V Autorise les essais cliniques | N’intervient pas dans les essais cliniques", "F Fixe le prix des médicaments | Ne fixe pas le prix des médicaments")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("secs-k3-abm1", "181-23", "sante-publique", "Agence de la biomédecine", "multiple", 2,
    "Agence de la biomédecine : missions ?",
    ["Gestion de la liste nationale d’attente", "Registre des refus", "Encadrement de la recherche sur l’embryon"],
    ["Greffe", "Procréation"],
    "ABM",
    "L’Agence de la biomédecine (créée en 2004) intervient dans quatre domaines : prélèvement et greffe d’organes, tissus et cellules (gestion de la liste nationale d’attente, répartition des greffons, registre des refus), assistance médicale à la procréation, diagnostic prénatal et génétique ; elle encadre la recherche sur l’embryon et assure la biovigilance.",
    CSP, saisie=multiple("+Gestion de la liste nationale d’attente", "+Registre des refus", "+Encadrement de la recherche sur l’embryon", "Autorisation de mise sur le marché des médicaments", "Pharmacovigilance")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("secs-u3-pv1", "181-09", "sante-publique", "Pharmacovigilance : obligation", "unique", 2,
    "Effet indésirable grave suspecté par un médecin : obligation ?",
    ["Déclaration au CRPV sans délai"],
    ["Médicament", "Déclaration"],
    "Obligation",
    "Pharmacovigilance : surveillance des effets indésirables des médicaments ; tout professionnel de santé doit déclarer sans délai un effet indésirable suspecté (notamment grave ou inattendu) au centre régional de pharmacovigilance (CRPV) ou sur le portail national ; les patients peuvent aussi déclarer ; l’ANSM coordonne.",
    ANSM, saisie=unique("+Déclaration au CRPV sans délai", "Aucune si l’effet est connu", "Déclaration au laboratoire seulement", "Attendre la confirmation par un second cas")))
C(Carte("secs-u3-spf1", "181-26", "sante-publique", "Santé publique France : missions", "multiple", 2,
    "Santé publique France : missions ?",
    ["Veille et alerte sanitaire", "Prévention et promotion de la santé", "Gestion de la réserve sanitaire"],
    ["Agence", "Nationale"],
    "Rôles",
    "Santé publique France : surveillance et observation épidémiologique, veille et alerte sanitaire, promotion de la santé et prévention, préparation et réponse aux menaces (gestion de la réserve sanitaire et des stocks stratégiques) ; les centres nationaux de référence (CNR) apportent l’expertise microbiologique et contribuent à la surveillance.",
    ANSM, saisie=multiple("+Veille et alerte sanitaire", "+Prévention et promotion de la santé", "+Gestion de la réserve sanitaire", "Autorisation de mise sur le marché", "Certification des hôpitaux")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-181-01", "181-10", "sante-publique", "Vigilances", "unique", 7,
    "Boîtes de prégabaline, ordonnances falsifiées : quel signalement ?",
    ["Addictovigilance"],
    ["Usage détourné", "Obligatoire si grave"],
    "Santé publique",
    "Enquête OSIAP.",
    ("ANSM · Les vigilances et la déclaration des effets indésirables", "https://ansm.sante.fr"), saisie=unique("+Addictovigilance", "Matériovigilance", "Hémovigilance", "Réactovigilance")))
C(Carte("v70-181-02", "181-16", "sante-publique", "Vigilances", "unique", 7,
    "Identité d’un patient : quels traits vérifier au minimum ?",
    ["Nom, prénom, date de naissance, sexe"],
    ["Question ouverte", "Bracelet"],
    "Santé publique",
    "INS qualifiée : plus de traits.",
    ("HAS · Événements indésirables graves associés aux soins, déclaration et accréditation", "https://www.has-sante.fr"), saisie=unique("+Nom, prénom, date de naissance, sexe", "Chambre et service", "Médecin traitant", "Adresse seule")))
C(Carte("v71-181-01", "181-06", "sante-publique", "Quand le doute persiste", "unique", 1,
    "OGM, ondes, nanoparticules : quel principe invoque-t-on face au doute scientifique ?",
    ["Principe de précaution"],
    ["Charte de l’environnement", "Mesures provisoires"],
    "Principe",
    "La prévention, elle, vise un risque avéré.",
    ("Collège universitaire des enseignants de santé publique · Référentiel, item 181 Sécurité sanitaire", "https://www.cuesp.fr"), saisie=unique("+Principe de précaution", "Principe du pollueur-payeur", "Principe de subsidiarité", "Principe d’équité")))
