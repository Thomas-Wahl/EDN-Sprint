"""Item 78 · Addiction au cannabis, à la cocaïne, aux amphétamines, aux opiacés, aux drogues de synthèse."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUNEA = ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr")
HAS = ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr")
OFDT = ("OFDT · Drogues et addictions, chiffres clés", "https://www.ofdt.fr")

LOT = Lot(items=[78], theme={78: "psy"}, icone={78: "mind"}, etiquette={78: "Drogues illicites"})
C = LOT.cartes.append

C(Carte("adro-definition", "78-01", "maladies", "Définition de l’addiction", "multi", 2,
    "Quels éléments définissent une addiction ?",
    ["Perte de contrôle, poursuite malgré dommages"],
    ["Envie irrépressible", "Usage compulsif"],
    "Addiction",
    "L’addiction est un processus par lequel un comportement de consommation, procurant plaisir ou soulagement, est répété malgré la connaissance de ses conséquences négatives, avec perte de contrôle et envie irrépressible (craving). Le DSM-5 parle de « trouble de l’usage de substance » (11 critères, léger 2-3, modéré 4-5, sévère ≥ 6). La tolérance et le sevrage physique ne sont ni nécessaires ni suffisants : un patient sous morphine au long cours peut avoir tolérance et sevrage sans addiction.",
    CUNEA, saisie=multiple("+Perte de contrôle de la consommation", "+Craving", "+Poursuite malgré les conséquences négatives", "Présence d’un syndrome de sevrage physique", "Consommation quotidienne")))
C(Carte("adro-principes", "78-02", "medicaments", "Principes actifs des drogues", "match", 1,
    "Associez chaque drogue à son principe actif.",
    ["Cannabis → THC"],
    ["THC", "MDMA"],
    "Principes actifs",
    "Cannabis : Δ9-tétrahydrocannabinol (THC), agoniste des récepteurs CB1 ; le cannabidiol (CBD) n’est pas psychotrope au sens addictif. Cocaïne : alcaloïde de la coca, inhibe la recapture de la dopamine, noradrénaline et sérotonine. Ecstasy : MDMA (3,4-méthylènedioxy-méthamphétamine), libération massive de sérotonine. Héroïne : diacétylmorphine, agoniste des récepteurs opioïdes µ. Drogues de synthèse : cathinones (méphédrone, « chemsex »), cannabinoïdes de synthèse.",
    CUNEA, saisie=appariement(("Cannabis", "THC"), ("Ecstasy", "MDMA"), ("Héroïne", "Diacétylmorphine"), ("Cocaïne", "Alcaloïde de la coca"), ("Méphédrone", "Cathinone de synthèse"))))
C(Carte("adro-effets", "78-03", "signes", "Effets recherchés selon la drogue", "match", 2,
    "Associez chaque drogue à son effet psychique principal recherché.",
    ["Cocaïne → euphorie, stimulation"],
    ["Stimulant", "Dépresseur"],
    "Modes de consommation et effets",
    "Stimulants (cocaïne, amphétamines, MDMA, cathinones) : euphorie, hypervigilance, désinhibition, diminution de la fatigue et de l’appétit ; la MDMA ajoute un effet entactogène (empathie, proximité). Opioïdes : apaisement, « flash » puis somnolence, analgésie. Cannabis : relaxation, euphorie légère, distorsion perceptive. Les modes de consommation vont de l’usage festif occasionnel à l’usage autothérapeutique (anxiolyse, sommeil) et à l’usage en contexte sexuel (chemsex).",
    CUNEA, saisie=appariement(("Cocaïne", "Euphorie et stimulation"), ("Héroïne", "Apaisement et somnolence"), ("MDMA", "Empathie et proximité"), ("Cannabis", "Relaxation et distorsion perceptive"))))
C(Carte("adro-voies", "78-04", "prises-en-charge", "Voies d’administration et risques", "multi", 2,
    "Quelles voies d’administration exposent au risque de transmission VHC ?",
    ["Injection, sniff avec paille partagée"],
    ["Réduction des risques", "Voie nasale"],
    "Voies d’administration",
    "Voies : fumée (cannabis, crack = cocaïne base), inhalation de vapeur (« chasser le dragon » pour l’héroïne), voie nasale ou sniff (cocaïne, héroïne), injection intraveineuse (héroïne, cocaïne, cathinones), voie orale (MDMA, amphétamines), voie rectale (plug). Le VHC se transmet par le partage du matériel d’injection mais aussi de la paille de sniff (micro-saignements nasaux) et de la pipe à crack (lésions labiales). D’où la réduction des risques : kits d’injection, roule-ta-paille, kits base.",
    CUNEA, saisie=multiple("+Injection intraveineuse avec matériel partagé", "+Sniff avec paille partagée", "+Pipe à crack partagée", "Voie orale en comprimé", "Cannabis fumé en joint non partagé")))
C(Carte("adro-prevalence", "78-05", "sante-publique", "Prévalence des drogues illicites", "order", 2,
    "Classez ces drogues illicites de la plus expérimentée à la moins expérimentée en France.",
    ["Cannabis, cocaïne, MDMA, héroïne"],
    ["Expérimentation", "Adultes"],
    "Prévalence",
    "En France (OFDT, adultes 18-64 ans), le cannabis est de loin la drogue illicite la plus expérimentée (environ un adulte sur deux) et la plus consommée régulièrement, à un niveau parmi les plus élevés d’Europe. La cocaïne arrive deuxième (environ 1 adulte sur 10 l’a expérimentée, en forte hausse), devant la MDMA/ecstasy, puis l’héroïne (environ 1 %). Les chiffres exacts varient selon les enquêtes : l’ordre est l’élément stable à retenir.",
    OFDT, saisie=ordre("Cannabis", "Cocaïne", "MDMA/ecstasy", "Héroïne")))
C(Carte("adro-intox-opio", "78-06", "signes", "Intoxication aiguë aux opioïdes", "multi", 1,
    "Quels signes évoquent une intoxication aiguë aux opioïdes ?",
    ["Myosis serré, bradypnée, troubles de conscience"],
    ["Pupilles", "Fréquence respiratoire"],
    "Intoxication aiguë",
    "L’intoxication aiguë est un état transitoire consécutif à la prise d’une substance, avec perturbations de la conscience, de la cognition, de la perception, du comportement ou des fonctions physiologiques. Opioïdes : triade myosis serré bilatéral, bradypnée (voire apnée), troubles de la conscience jusqu’au coma. Stimulants : mydriase, tachycardie, HTA, hyperthermie, agitation. Cannabis : hyperhémie conjonctivale, tachycardie, sécheresse buccale, attaque de panique possible.",
    CUNEA, saisie=multiple("+Myosis serré", "+Bradypnée", "+Somnolence ou coma", "Mydriase", "Hyperthermie avec agitation")))
C(Carte("adro-comorbidites", "78-07", "maladies", "Comorbidités des addictions", "multi", 2,
    "Quelles comorbidités sont fréquemment associées aux addictions aux drogues illicites ?",
    ["Troubles anxieux, dépression, TDAH, psychose"],
    ["Psychiatrique", "Polyconsommation"],
    "Comorbidités",
    "Les comorbidités psychiatriques sont la règle : troubles anxieux, épisode dépressif caractérisé, trouble bipolaire, TDAH, troubles de la personnalité (antisociale, borderline), troubles psychotiques (le cannabis augmente le risque de schizophrénie et en aggrave le pronostic). Les comorbidités addictives sont aussi la règle : tabac (> 80 %), alcool, polyconsommation. Il faut rechercher et traiter conjointement (prise en charge intégrée).",
    CUNEA, saisie=multiple("+Troubles anxieux", "+Dépression", "+TDAH", "+Tabagisme", "+Schizophrénie", "Maladie de Parkinson")))
C(Carte("adro-chronique-cannabis", "78-08", "signes", "Intoxication chronique au cannabis", "multi", 2,
    "Quels signes évoquent une intoxication chronique au cannabis ?",
    ["Syndrome amotivationnel, troubles mnésiques"],
    ["Cognition", "Motivation"],
    "Intoxication chronique",
    "L’intoxication chronique au cannabis associe : troubles cognitifs (mémoire de travail, attention), syndrome amotivationnel (désinvestissement scolaire ou professionnel, apathie), troubles anxio-dépressifs, risque psychotique, symptômes respiratoires (toux, bronchite chronique). Le syndrome d’hyperémèse cannabinoïde associe vomissements incoercibles cycliques et soulagement par les douches chaudes, chez un usager quotidien de longue date.",
    CUNEA, saisie=multiple("+Troubles de la mémoire", "+Syndrome amotivationnel", "+Vomissements cycliques soulagés par douches chaudes", "Myosis permanent", "Hypersialorrhée")))
C(Carte("adro-sevrage-opio", "78-09", "signes", "Syndrome de sevrage aux opioïdes", "multi", 1,
    "Quels signes évoquent un sevrage aux opioïdes ?",
    ["Mydriase, rhinorrhée, bâillements, diarrhée"],
    ["Signes pupillaires", "Signes neurovégétatifs"],
    "Syndrome de sevrage",
    "Le sevrage aux opioïdes débute 6 à 12 h après la dernière prise d’héroïne (plus tard pour la méthadone). Signes : anxiété, craving, bâillements, larmoiement, rhinorrhée, mydriase, piloérection (chair de poule), sueurs, crampes et myalgies, douleurs abdominales, diarrhée, nausées, vomissements, tachycardie. Il est très inconfortable mais n’engage pas le pronostic vital (sauf déshydratation), contrairement au sevrage alcoolique ou benzodiazépinique. Sevrage cocaïne : « crash » avec hypersomnie, dysphorie, risque suicidaire.",
    CUNEA, saisie=multiple("+Mydriase", "+Rhinorrhée et larmoiement", "+Bâillements", "+Diarrhée", "Myosis serré", "Bradypnée")))
C(Carte("adro-usage-risque", "78-10", "maladies", "Usage à risque", "single", 2,
    "Usage sans dommage, mais au volant : quel type d’usage ?",
    ["Usage à risque"],
    ["Situation", "Pas de dommage"],
    "Danger potentiel",
    "Les usages se classent en : usage simple (sans risque ni dommage, notion discutée pour les drogues illicites), usage à risque (pas encore de dommage mais risque lié à la situation : conduite, grossesse, travail, mineur, association de produits, ou à la quantité), usage nocif ou abus (dommages physiques, psychiques ou sociaux sans dépendance) et dépendance. Le DSM-5 regroupe abus et dépendance dans le « trouble de l’usage » gradué.",
    CUNEA, saisie=unique("+Usage à risque", "Usage simple", "Usage nocif", "Dépendance")))
C(Carte("adro-cim-dsm", "78-11", "methodologie", "Usage nocif et dépendance", "sort", 2,
    "Classez chaque critère : usage nocif ou dépendance ?",
    ["Craving → dépendance"],
    ["CIM", "Dommage"],
    "Usage nocif et dépendance",
    "Usage nocif (CIM-10) : consommation responsable de dommages somatiques ou psychiques (et sociaux pour l’abus du DSM-IV), sans critères de dépendance. Dépendance (CIM-10, au moins 3 critères sur 12 mois) : désir puissant (craving), difficulté à contrôler la consommation, sevrage, tolérance, abandon des autres activités, poursuite malgré les conséquences. Le DSM-5 fusionne les deux en « trouble de l’usage » ; le DSM-5 ajoute le craving et retire les problèmes judiciaires.",
    CUNEA, saisie=tri("Usage nocif", "Dépendance",
        a=["Hépatite liée à l’injection sans perte de contrôle", "Épisode dépressif induit, consommation maîtrisée"],
        b=["Craving", "Tolérance", "Abandon des autres activités", "Échec des tentatives d’arrêt"])))
C(Carte("adro-cocaine-sca", "78-12", "complications", "Complications de la cocaïne", "multi", 1,
    "Quelles complications aiguës sont typiques de la cocaïne ?",
    ["SCA, AVC, perforation de la cloison nasale"],
    ["Vasoconstriction", "Nez"],
    "Principales complications",
    "Cocaïne : vasoconstriction et effet prothrombotique : syndrome coronarien aigu (y compris chez le jeune, ECG systématique devant une douleur thoracique), AVC ischémique ou hémorragique, dissection aortique, troubles du rythme, convulsions, perforation de la cloison nasale (sniff), « crack lung ». À l’arrêt : dépression avec risque suicidaire. Bêtabloquants à éviter dans le SCA à la cocaïne (privilégier benzodiazépines, dérivés nitrés). Opioïdes : overdose, infections (endocardite, VIH, VHC). MDMA : hyperthermie, hyponatrémie, rhabdomyolyse.",
    CUNEA, saisie=multiple("+Syndrome coronarien aigu", "+AVC", "+Perforation de la cloison nasale", "+Convulsions", "Hypothermie", "Myosis serré")))
C(Carte("adro-depistage", "78-13", "biologie", "Bilan biologique de l’usager", "multi", 2,
    "Quels examens proposer à un usager de drogues injectables ?",
    ["Sérologies VIH, VHC, VHB"],
    ["Infections virales", "Vaccination"],
    "Examens biologiques",
    "Chez tout usager de drogues, surtout par injection ou sniff : sérologies VIH, VHC (puis ARN VHC si positive), VHB (pour vacciner si non immun), syphilis ; bilan hépatique ; test de grossesse si besoin. Les dosages urinaires de toxiques (immunoessais) servent au diagnostic d’intoxication aiguë dans certains contextes et au suivi des TSO ; ils ne sont pas un outil de contrôle punitif et ne mesurent pas la sévérité de l’addiction. Le THC urinaire reste positif plusieurs semaines chez un fumeur régulier.",
    CUNEA, saisie=multiple("+Sérologie VIH", "+Sérologie VHC", "+Sérologie VHB", "+Bilan hépatique", "Dosage de la morphinémie", "Dosage de la ferritine")))
C(Carte("adro-principes-pec", "78-14", "prises-en-charge", "Principes de prise en charge", "multi", 1,
    "Quels principes guident la prise en charge d’une addiction aux drogues ?",
    ["Prise en charge globale, réduction des risques"],
    ["Pluridisciplinaire", "CSAPA"],
    "Principes généraux",
    "Prise en charge au long cours, médico-psycho-sociale et pluridisciplinaire, centrée sur le patient et ses objectifs (abstinence ou réduction des consommations), fondée sur l’entretien motivationnel. Elle associe réduction des risques et des dommages (CAARUD : matériel stérile, naloxone, dépistage), traitement des comorbidités psychiatriques et somatiques, psychothérapies (TCC), accompagnement social. Structures : médecin généraliste, CSAPA, ELSA à l’hôpital. L’injonction ou la menace ne sont pas des outils thérapeutiques.",
    CUNEA, saisie=multiple("+Approche médico-psycho-sociale", "+Entretien motivationnel", "+Réduction des risques et des dommages", "+Traitement des comorbidités", "Abstinence exigée avant l’aide", "Prise en charge uniquement répressive")))
C(Carte("adro-naloxone", "78-15", "medicaments", "Overdose aux opioïdes", "single", 1,
    "Coma, myosis, bradypnée chez un héroïnomane : antidote ?",
    ["Naloxone"],
    ["Antagoniste", "Titration"],
    "Traitement de l’intoxication aiguë",
    "L’overdose aux opioïdes se traite par libération des voies aériennes, ventilation au masque, et naloxone (antagoniste opioïde) IV en titration (0,4 mg… jusqu’à FR ≥ 12/min) ou intranasale. Sa durée d’action (30 à 60 min) est plus courte que celle de nombreux opioïdes, surtout la méthadone : surveillance prolongée et relais en perfusion si besoin, risque de re-sédation. Titrer pour éviter un sevrage brutal. Naloxone prête à l’emploi (spray nasal) à remettre aux usagers et à leur entourage. Stimulants : benzodiazépines contre l’agitation, refroidissement.",
    CUNEA, saisie=unique("+Naloxone", "Flumazénil", "Naltrexone", "N-acétylcystéine")))
C(Carte("adro-sevrage-ttt", "78-16", "prises-en-charge", "Traiter le sevrage aux opioïdes", "multi", 2,
    "Quels traitements soulagent un sevrage aux opioïdes ?",
    ["Agonistes opioïdes (TSO), symptomatiques"],
    ["Symptomatique", "Antispasmodique"],
    "Traitement du sevrage",
    "Le sevrage aux opioïdes se traite au mieux par un agoniste opioïde (buprénorphine ou méthadone), qui peut ensuite servir de TSO. À défaut, traitement symptomatique : antispasmodiques (phloroglucinol), antidiarrhéiques (lopéramide), antiémétiques, antalgiques non opioïdes, hydratation ; anxiolyse prudente. La clonidine (hors AMM) atténue les signes adrénergiques. Le sevrage « sec » expose à la rechute et, après perte de tolérance, à l’overdose : informer et remettre de la naloxone.",
    CUNEA, saisie=multiple("+Buprénorphine ou méthadone", "+Phloroglucinol", "+Lopéramide", "+Hydratation", "Naloxone en continu", "Arrêt de toute hydratation")))
C(Carte("adro-dependance-ttt", "78-17", "prises-en-charge", "Traiter la dépendance selon le produit", "sort", 3,
    "Existe-t-il un traitement médicamenteux de la dépendance validé ?",
    ["Opioïdes → oui (TSO)"],
    ["Substitution", "Psychothérapie"],
    "Traitement de la dépendance",
    "Opioïdes : seule addiction aux drogues illicites disposant de traitements de substitution validés (méthadone, buprénorphine), qui réduisent mortalité, overdoses, injections et transmission virale. Cocaïne, amphétamines, cannabis et cathinones : aucun traitement médicamenteux validé à ce jour ; la prise en charge repose sur les psychothérapies (TCC, entretien motivationnel, gestion des contingences), le traitement des comorbidités et la réduction des risques.",
    CUNEA, saisie=tri("Traitement validé", "Pas de traitement validé",
        a=["Héroïne", "Morphiniques détournés", "Oxycodone"],
        b=["Cocaïne", "Cannabis", "Amphétamines", "Cathinones"])))
C(Carte("adro-tso", "78-18", "medicaments", "Prescription des TSO", "sort", 2,
    "Classez chaque modalité : buprénorphine ou méthadone ?",
    ["Initiation en CSAPA → méthadone"],
    ["Primo-prescription", "ECG"],
    "TSO",
    "Buprénorphine haut dosage (agoniste partiel) : primo-prescription par tout médecin, ordonnance sécurisée, 28 jours maximum, délivrance fractionnée par 7 jours sauf mention contraire, pharmacien nommé ; débuter seulement aux premiers signes de sevrage (sinon sevrage précipité) ; effet plafond respiratoire mais danger avec benzodiazépines et alcool. Méthadone (agoniste complet) : initiation en CSAPA ou à l’hôpital (relais possible en ville), sirop ou gélule (gélule après 1 an), 14 jours maximum, ECG (allongement du QT), risque d’overdose plus élevé à l’initiation.",
    HAS, saisie=tri("Buprénorphine", "Méthadone",
        a=["Primo-prescription par tout médecin", "Débuter aux premiers signes de sevrage", "Prescription jusqu’à 28 jours"],
        b=["Initiation en CSAPA ou à l’hôpital", "ECG pour le QT", "Prescription jusqu’à 14 jours"])))


# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "adro-definition": "edn-078-01-v58",
    "adro-intox-opio": "edn-078-06-v58",
    "adro-principes": "lot-078-02",
    "adro-effets": "lot-078-03",
    "adro-voies": "lot-078-04",
    "adro-prevalence": "lot-078-05",
    "adro-comorbidites": "lot-078-07",
    "adro-chronique-cannabis": "lot-078-08",
    "adro-sevrage-opio": "lot-078-09",
    "adro-usage-risque": "lot-078-10",
    "adro-cim-dsm": "lot-078-11",
    "adro-cocaine-sca": "lot-078-12",
    "adro-depistage": "lot-078-13",
    "adro-principes-pec": "lot-078-14",
    "adro-naloxone": "lot-078-15",
    "adro-sevrage-ttt": "lot-078-16",
    "adro-dependance-ttt": "lot-078-17",
    "adro-tso": "lot-078-18"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("adro-w-pec", "78-14", "prises-en-charge", "Principes de prise en charge", "single", 6,
    "Héroïnomane dépendant, demande d’aide : médicament de substitution de première intention ?",
    ["Buprénorphine haut dosage"],
    ["Agoniste partiel", "Ville", "TSO"],
    "Agoniste partiel",
    "Traitement de substitution aux opioïdes : buprénorphine haut dosage (primo-prescription en ville) ou méthadone (primo-prescription en CSAPA ou à l’hôpital). Associer suivi psychosocial et réduction des risques.",
    HAS, saisie=unique("+Buprénorphine haut dosage", "Naltrexone", "Diazépam", "Naloxone en spray nasal en traitement de fond")))
C(Carte("adro-w-chron", "78-08", "signes", "Intoxication chronique", "single", 6,
    "Usager régulier de cannabis, démotivation, troubles de la mémoire : syndrome évoqué ?",
    ["Syndrome amotivationnel"],
    ["Retrait", "Apathie", "Usage chronique"],
    "Perte d’élan",
    "Intoxication chronique au cannabis : troubles cognitifs (mémoire, attention), syndrome amotivationnel, risque psychotique, complications respiratoires, syndrome d’hyperémèse cannabinoïde.",
    CUNEA, saisie=unique("+Syndrome amotivationnel", "Syndrome malin", "Syndrome de sevrage", "Syndrome sérotoninergique avec hyperthermie")))
C(Carte("adro-w-sev", "78-09", "signes", "Syndrome de sevrage", "single", 6,
    "Sevrage aux opioïdes : aspect des pupilles ?",
    ["Mydriase"],
    ["Œil", "Opposé de l’intoxication", "Hyperactivité sympathique"],
    "Signe oculaire",
    "Sevrage aux opioïdes : mydriase, rhinorrhée, larmoiement, bâillements, piloérection, douleurs, diarrhée, anxiété ; inconfortable mais rarement grave. L’intoxication donne un myosis serré.",
    CUNEA, saisie=unique("+Mydriase", "Myosis serré", "Anisocorie", "Pupilles intermédiaires réactives sans modification")))
C(Carte("adro-w-risque", "78-10", "maladies", "Usage à risque", "single", 6,
    "Cannabis occasionnel chez une femme enceinte, sans dommage : type d’usage ?",
    ["Usage à risque"],
    ["Grossesse", "Pas de dommage", "Contexte"],
    "Situation particulière",
    "Usage à risque : pas de dommage actuel mais contexte qui expose (grossesse, conduite, travail sur machine, mineur, association). À repérer pour une intervention brève.",
    CUNEA, saisie=unique("+Usage à risque", "Usage simple", "Dépendance", "Usage nocif avec dommages psychiques constatés")))
C(Carte("adro-w-dep", "78-11", "maladies", "Usage nocif et dépendance", "single", 6,
    "Critère distinguant la dépendance de l’usage nocif ?",
    ["Craving"],
    ["Envie irrépressible", "DSM-5", "Perte de contrôle"],
    "Envie impérieuse",
    "Dépendance (trouble de l’usage modéré à sévère, DSM-5) : perte de contrôle, craving, tolérance, sevrage, temps consacré, poursuite malgré les dommages. Usage nocif : dommages sans ces critères.",
    CUNEA, saisie=unique("+Craving", "Usage festif", "Dommage somatique", "Consommation occasionnelle le week-end entre amis")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("adro-f-dia1", "078-11", "methodologie", "DSM-5 : trouble de l’usage", "single", 5,
    "DSM-5 : nombre minimal de critères sur 12 mois pour un trouble de l’usage ?",
    ["2"],
    ["Seuil", "Gravité"],
    "Classification",
    "Le DSM-5 fusionne usage nocif et dépendance en « trouble de l’usage » (2 critères sur 11 en 12 mois ; léger 2-3, modéré 4-5, sévère ≥ 6) ; la CIM distingue l’usage nocif (dommages somatiques ou psychiques) et la dépendance (≥ 3 critères sur 12 mois).",
    CUNEA, saisie=unique("+2", "3", "5", "6")))
C(Carte("adro-f-pec1", "078-14", "methodologie", "Addiction : posture", "single", 5,
    "Prise en charge d’une addiction : attitude contre-productive ?",
    ["Menace ou culpabilisation"],
    ["Alliance", "Relation"],
    "Posture",
    "Principes : prise en charge globale (médicale, psychologique, sociale), alliance thérapeutique, entretien motivationnel, réduction des risques, traitement de substitution aux opioïdes (primo-prescription possible en ville pour la buprénorphine) ; la menace et la culpabilisation ne sont pas des outils thérapeutiques.",
    HAS, saisie=unique("+Menace ou culpabilisation", "Entretien motivationnel", "Réduction des risques", "Suivi pluridisciplinaire")))
C(Carte("adro-f-sev1", "078-09", "signes", "Sevrage opioïdes : délai", "single", 5,
    "Sevrage à l’héroïne : délai d’apparition après la dernière prise ?",
    ["6 à 12 heures"],
    ["Demi-vie", "Début"],
    "Délai",
    "Sevrage aux opioïdes : débute 6 à 12 h après la dernière prise d’héroïne (plus tard pour la méthadone) ; mydriase, rhinorrhée, larmoiement, bâillements, diarrhée, douleurs, anxiété ; très inconfortable sans engager le pronostic vital ; l’intoxication donne un myosis serré.",
    CUNEA, saisie=unique("+6 à 12 heures", "1 heure", "3 à 5 jours", "2 semaines")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("adro-e-chr1", "078-08", "complications", "Cannabis chronique : psychiatrie", "single", 4,
    "Cannabis quotidien au long cours : complications psychiatriques fréquentes ?",
    ["Troubles anxio-dépressifs"],
    ["Usage régulier", "Comorbidité", "Humeur"],
    "Complication",
    "Intoxication chronique au cannabis chez un usager quotidien de longue date : syndrome amotivationnel, troubles mnésiques et attentionnels, troubles anxio-dépressifs, décompensation psychotique.",
    OFDT, saisie=unique("+Troubles anxio-dépressifs", "Démence", "Épilepsie", "Polyneuropathie")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("adro-n-int1", "078-06", "signes", "Intoxication au cannabis", "multiple", 4,
    "Intoxication aiguë au cannabis : signes ?",
    ["Hyperhémie conjonctivale", "Sécheresse buccale", "Tachycardie", "Attaque de panique"],
    ["Yeux rouges", "Transitoire"],
    "Signes",
    "L’intoxication aiguë est un état transitoire consécutif à la prise d’une substance, perturbant conscience, cognition, perception, comportement ou fonctions physiologiques. Cannabis : hyperhémie conjonctivale, sécheresse buccale, tachycardie, augmentation de l’appétit, attaque de panique possible. Opiacés : myosis, dépression respiratoire voire apnée.",
    CUNEA, saisie=multiple("+Hyperhémie conjonctivale", "+Sécheresse buccale", "+Tachycardie", "+Attaque de panique", "Myosis serré", "Bradypnée")))
C(Carte("adro-n-int2", "078-06", "signes", "Intoxication aux opiacés", "single", 4,
    "Intoxication aux opiacés : risque vital ?",
    ["Apnée"],
    ["Myosis", "Naloxone"],
    "Risque",
    "Intoxication aux opiacés : myosis, somnolence, dépression respiratoire voire apnée ; antidote : naloxone.",
    CUNEA, saisie=unique("+Apnée", "Hyperthermie", "Convulsions", "Hypertension")))
C(Carte("adro-n-cpl1", "078-12", "complications", "SCA et cocaïne", "single", 4,
    "SCA sous cocaïne : classe à éviter ?",
    ["Bêtabloquants"],
    ["Vasospasme", "Alpha"],
    "Piège",
    "Complications de la cocaïne : SCA y compris chez le jeune (vasospasme, effet prothrombotique), dissection aortique, AVC, troubles du rythme ; ECG systématique devant une douleur thoracique ; bêtabloquants à éviter dans le SCA à la cocaïne. Complications psychiatriques : dépression avec risque suicidaire à l’arrêt, psychose.",
    HAS, saisie=unique("+Bêtabloquants", "Benzodiazépines", "Dérivés nitrés", "Aspirine")))
C(Carte("adro-n-cpl2", "078-12", "complications", "Complications cardiovasculaires de la cocaïne", "multiple", 4,
    "Complications cardiovasculaires de la cocaïne ?",
    ["SCA", "Dissection aortique", "AVC"],
    ["Vasospasme", "Jeune"],
    "Complications",
    "SCA (même chez le jeune), dissection aortique, AVC, troubles du rythme, par vasospasme et effet prothrombotique.",
    OFDT, saisie=multiple("+SCA", "+Dissection aortique", "+AVC", "Rétrécissement mitral", "Péricardite constrictive")))
C(Carte("adro-n-add1", "078-01", "maladies", "Trouble de l’usage", "single", 4,
    "DSM-5 : 4 critères de trouble de l’usage, sévérité ?",
    ["Modéré"],
    ["Gradué", "Critères"],
    "Sévérité",
    "Le DSM-5 parle de « trouble de l’usage de substance » gradué : léger 2-3 critères, modéré 4-5, sévère ≥ 6. Tolérance et sevrage physique ne sont ni nécessaires ni suffisants : un patient sous morphine au long cours peut avoir tolérance et sevrage sans addiction.",
    CUNEA, saisie=unique("+Modéré", "Léger", "Sévère", "Absent")))
C(Carte("adro-n-add2", "078-01", "maladies", "Tolérance sans addiction", "single", 5,
    "Patient sous morphine au long cours avec tolérance : addiction ?",
    ["Pas forcément"],
    ["Sevrage physique", "Critères"],
    "Interprétation",
    "Tolérance et sevrage physique ne suffisent pas : sous morphine au long cours, ils sont attendus sans addiction.",
    HAS, saisie=unique("+Pas forcément", "Oui, par définition", "Oui, si plus de 3 mois", "Oui, dès la tolérance")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("adrog-m-voi1", "078-04", "medicaments", "Voies d’administration des drogues", "match", 5,
    "Associer pratique et voie",
    ["Associer"],
    ["Consommation", "Risques"],
    "Voies",
    "Voies : orale, nasale (sniff de cocaïne, micro-saignements nasaux et partage de paille : VHC), inhalation de vapeur (crack = cocaïne base fumée, « chasser le dragon » pour l’héroïne), injection intraveineuse (VIH, VHC, abcès), fumée (cannabis).",
    CUNEA, saisie=appariement(("Crack", "Fumé"), ("Chasser le dragon", "Inhalation de vapeur"), ("Sniff", "Nasale"), ("Shoot", "Intraveineuse"))))
C(Carte("adrog-m-voi2", "078-04", "germes", "Sniff et hépatite C", "single", 5,
    "Cocaïne sniffée : risque infectieux du partage de paille ?",
    ["VHC"],
    ["Micro-saignements", "Nasal"],
    "Risque",
    "Le partage de paille expose au VHC par micro-saignements nasaux : matériel personnel (réduction des risques).",
    CUNEA, saisie=unique("+VHC", "Tétanos", "Paludisme", "Légionellose")))
C(Carte("adrog-m-com1", "078-07", "maladies", "Comorbidités et addictions", "truefalse", 5,
    "Comorbidités addictives : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Psychiatrie", "Intégrée"],
    "Notions",
    "Les comorbidités psychiatriques sont la règle (épisode dépressif caractérisé, troubles anxieux, trouble bipolaire, TDAH) et en aggravent le pronostic ; le cannabis augmente le risque de schizophrénie ; il faut les traiter conjointement, en prise en charge intégrée.",
    HAS, saisie=vrai_faux("V Le cannabis augmente le risque de schizophrénie | Le cannabis protège de la schizophrénie", "V Les comorbidités psychiatriques sont fréquentes | Les comorbidités psychiatriques sont exceptionnelles", "V Il faut traiter les deux troubles conjointement | Il faut traiter l’addiction avant la comorbidité")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("adro-r-pa1", "078-02", "mecanismes", "Drogues : principes actifs", "match", 5,
    "Associer drogue et mécanisme",
    ["Associer"],
    ["Neurotransmetteur", "Cible"],
    "Principes actifs",
    "Cannabis : Δ9-tétrahydrocannabinol (THC), le cannabidiol n’est pas psychotrope au sens addictif ; cocaïne : inhibe la recapture de la dopamine ; MDMA (3,4-méthylènedioxy-méthamphétamine) : libération massive de sérotonine ; héroïne : agoniste des récepteurs opioïdes µ.",
    CUNEA, saisie=appariement(("Cocaïne", "Inhibe la recapture de dopamine"), ("MDMA", "Libération de sérotonine"), ("Héroïne", "Agoniste µ"), ("Cannabis", "THC"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("adro-t-mod1", "078-03", "medicaments", "Effets des psychostimulants", "multiple", 3,
    "Amphétamines, cathinones : effets recherchés ?",
    ["Hypervigilance", "Diminution de la fatigue", "Euphorie"],
    ["Stimulants", "Festif"],
    "Effets",
    "Psychostimulants (cocaïne, amphétamines, MDMA, cathinones) : euphorie, hypervigilance, diminution de la fatigue et de la faim, désinhibition, augmentation de la libido.",
    CUNEA, saisie=multiple("+Hypervigilance", "+Diminution de la fatigue", "+Euphorie", "Somnolence", "Myosis serré")))
C(Carte("adro-t-mod2", "078-03", "medicaments", "Chemsex", "single", 4,
    "Cathinones lors de rapports sexuels : terme ?",
    ["Chemsex"],
    ["Contexte", "Usage"],
    "Modes de consommation",
    "Les modes de consommation vont de l’usage festif occasionnel à l’usage autothérapeutique et à l’usage en contexte sexuel (chemsex : cathinones, GHB/GBL, méthamphétamine).",
    OFDT, saisie=unique("+Chemsex", "Binge drinking", "Craving intense", "Flashback")))
C(Carte("adro-t-mod3", "078-03", "medicaments", "Modes de consommation", "match", 4,
    "Mode de consommation : définition ?",
    ["Appariement"],
    ["Usage", "Effet"],
    "Modes",
    "Usage festif : recherche de plaisir en contexte social. Autothérapeutique : soulager anxiété, fatigue, douleur. Contexte sexuel : chemsex.",
    OFDT, saisie=appariement(("Usage festif", "Soirée, plaisir"), ("Autothérapeutique", "Soulager un symptôme"), ("Chemsex", "Rapports sexuels"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("adro-i-od1", "078-15", "prises-en-charge", "Overdose aux opioïdes", "order", 4,
    "Overdose aux opioïdes : prise en charge ?",
    ["Libérer les voies aériennes", "Ventiler", "Naloxone titrée", "Relais en perfusion si besoin"],
    ["Bradypnée", "Myosis"],
    "Overdose",
    "Libération des voies aériennes, ventilation au masque, naloxone titrée (0,4 mg… jusqu’à FR ≥ 12/min) pour éviter un sevrage brutal ; sa durée d’action est plus courte que celle de nombreux opioïdes : surveillance et relais en perfusion si besoin. Naloxone prête à l’emploi (nasale) à remettre aux usagers.",
    HAS, saisie=ordre("Libérer les voies aériennes", "Ventiler", "Naloxone titrée", "Relais en perfusion si besoin")))
C(Carte("adro-i-od2", "078-15", "medicaments", "Naloxone : durée d’action", "unique", 4,
    "Naloxone : pourquoi surveiller après réveil ?",
    ["Action plus courte que l’opioïde"],
    ["Remorphinisation", "Méthadone"],
    "Pharmacologie",
    "La durée d’action de la naloxone (≈ 30-90 min) est plus courte que celle de nombreux opioïdes (méthadone) : risque de récidive de la dépression respiratoire, d’où surveillance et relais en perfusion.",
    HAS, saisie=unique("+Action plus courte que l’opioïde", "Risque d’hypertension maligne", "Risque d’hypoglycémie", "Risque d’allergie retardée")))
C(Carte("adro-i-tox1", "078-13", "biologie", "Dosages urinaires de toxiques", "truefalse", 3,
    "Dosages urinaires de toxiques : vrai ou faux ?",
    ["Évaluer"],
    ["Cannabis", "Contrôle"],
    "Interprétation",
    "Les dosages urinaires servent au diagnostic d’intoxication aiguë dans certains contextes et à l’évaluation initiale ; ils ne sont pas un outil de contrôle punitif et ne mesurent pas la sévérité de l’addiction. Le THC urinaire reste positif plusieurs semaines chez un fumeur régulier. Test de grossesse si besoin.",
    OFDT, saisie=vrai_faux("V THC positif plusieurs semaines si usage régulier | THC négatif après 24 h", "V Pas de mesure de sévérité | Mesure fiable de la sévérité", "V Pas un outil punitif | Outil de sanction")))
C(Carte("adro-i-dep1", "078-17", "prises-en-charge", "Traitement des addictions aux drogues", "multiple", 4,
    "Addiction aux psychostimulants : approches validées ?",
    ["Entretien motivationnel", "TCC", "Gestion des contingences"],
    ["Substitution", "Psychothérapie"],
    "Traitement",
    "L’addiction aux opioïdes est la seule addiction aux drogues illicites disposant de traitements de substitution validés (qui réduisent mortalité et transmission virale). Pour les psychostimulants et le cannabis, la prise en charge repose sur les psychothérapies : entretien motivationnel, TCC, gestion des contingences.",
    HAS, saisie=multiple("+Entretien motivationnel", "+TCC", "+Gestion des contingences", "Méthadone", "Buprénorphine")))
C(Carte("adro-i-tso1", "078-18", "medicaments", "Buprénorphine et méthadone", "match", 4,
    "Caractéristique et TSO : appariez.",
    ["Appariement"],
    ["Substitution", "Initiation"],
    "TSO",
    "Buprénorphine haut dosage : primo-prescription par tout médecin, initiation à distance de la dernière prise (sinon sevrage précipité), effet plafond respiratoire mais danger avec benzodiazépines. Méthadone : initiation en CSAPA ou à l’hôpital, relais possible en ville, risque d’overdose plus élevé à l’initiation, QT. Délivrance fractionnée par 7 jours sauf mention contraire.",
    HAS, saisie=appariement(("Effet plafond respiratoire", "Buprénorphine"), ("Initiation en CSAPA", "Méthadone"), ("Sevrage précipité si trop tôt", "Buprénorphine haut dosage"), ("Allongement du QT", "Méthadone sirop"))))
C(Carte("adro-i-pre1", "078-05", "sante-publique", "Drogues illicites les plus consommées", "order", 3,
    "Drogues illicites expérimentées par les adultes : de la plus à la moins fréquente ?",
    ["Cannabis", "Cocaïne", "MDMA", "Héroïne"],
    ["OFDT", "Expérimentation"],
    "Prévalence",
    "Adultes 18-64 ans : cannabis de loin le plus consommé, à un niveau parmi les plus élevés d’Europe ; la cocaïne arrive deuxième (environ 1 adulte sur 10 l’a expérimentée), puis MDMA/ecstasy, puis héroïne. Les chiffres exacts varient selon les enquêtes : l’ordre est l’élément stable à retenir.",
    OFDT, saisie=ordre("Cannabis", "Cocaïne", "MDMA", "Héroïne")))
C(Carte("adro-i-pre2", "078-05", "seuils", "Expérimentation de la cocaïne", "unique", 3,
    "Adultes ayant expérimenté la cocaïne en France ?",
    ["≈ 1 sur 10"],
    ["OFDT", "Deuxième"],
    "Cocaïne",
    "La cocaïne est la deuxième drogue illicite la plus expérimentée : environ 1 adulte de 18-64 ans sur 10 l’a expérimentée.",
    OFDT, saisie=unique("+≈ 1 sur 10", "≈ 1 sur 1 000", "≈ 1 sur 2", "≈ 1 sur 100")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("adro-l-sev1", "078-16", "prises-en-charge", "Sevrage en opioïdes", "truefalse", 4,
    "Syndrome de sevrage aux opioïdes : vrai ou faux ?",
    ["Évaluer"],
    ["Héroïne", "Tolérance"],
    "Traitement",
    "Le sevrage « sec » expose à la rechute et à l’overdose après perte de tolérance. On privilégie la buprénorphine ou la méthadone, qui peut ensuite servir de TSO ; traitement symptomatique : clonidine (atténue les signes adrénergiques), antispasmodiques, anxiolyse prudente. Remettre de la naloxone à la sortie.",
    HAS, saisie=vrai_faux("V Overdose après perte de tolérance | Tolérance conservée après sevrage", "V Naloxone remise à la sortie | Naloxone réservée aux urgences", "V Clonidine sur les signes adrénergiques | Clonidine aggrave les signes adrénergiques")))
C(Carte("adro-l-sev2", "078-16", "prises-en-charge", "Après le sevrage", "unique", 4,
    "Sortie après sevrage en opioïdes : quoi remettre ?",
    ["Naloxone"],
    ["Tolérance", "Surdose"],
    "Prévention",
    "Après un sevrage, la perte de tolérance expose à l’overdose en cas de reprise : remettre de la naloxone (nasale) et informer le patient et l’entourage.",
    HAS, saisie=unique("+Naloxone", "Flumazénil", "Naltrexone en libre accès", "Clonazépam")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("adro-n2-tso1", "078-14", "medicaments", "Traitements de substitution aux opioïdes", "match", 3,
    "TSO et règle de primo-prescription : appariez.",
    ["Appariement"],
    ["Opioïdes", "Substitution"],
    "Encadrement",
    "Buprénorphine : primo-prescription possible en ville. Méthadone : primo-prescription en CSAPA ou établissement de santé (relais en ville ensuite). Associer suivi psychosocial et réduction des risques (matériel stérile, naloxone) ; la sanction et la menace ne sont pas des outils thérapeutiques.",
    HAS, saisie=appariement(("Buprénorphine", "Primo-prescription en ville"), ("Méthadone", "Primo-prescription en CSAPA"), ("Naloxone", "Antidote du surdosage"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("adro-r2-sev1", "078-09", "signes", "Sevrage aux opioïdes", "match", 3,
    "Opioïdes et signe : appariez.",
    ["Appariement"],
    ["Opioïdes", "Pupilles"],
    "Sevrage ou intoxication",
    "Sevrage aux opioïdes : mydriase, bâillements, rhinorrhée, larmoiement, piloérection, douleurs, diarrhée ; très inconfortable mais rarement grave (contrairement au sevrage alcoolique). Intoxication : myosis serré, bradypnée, coma.",
    CUNEA, saisie=appariement(("Sevrage", "Mydriase"), ("Intoxication", "Myosis serré"), ("Sevrage alcoolique", "Delirium tremens"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("adro-s2-dsm1", "078-11", "maladies", "Trouble de l’usage : DSM-5", "truefalse", 3,
    "Trouble de l’usage d’une substance (DSM-5) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Addiction", "Critères"],
    "DSM-5",
    "Le DSM-5 fusionne abus et dépendance du DSM-IV en « trouble de l’usage » (11 critères sur 12 mois) : léger 2-3, modéré 4-5, sévère ≥ 6 ; il ajoute le craving et retire les problèmes judiciaires. La CIM garde l’usage nocif : consommation responsable de dommages somatiques ou psychiques sans dépendance.",
    CUNEA, saisie=vrai_faux("V Craving ajouté | Craving retiré", "V Sévère dès 6 critères | Sévère dès 2 critères", "V Abus et dépendance fusionnés | Abus et dépendance séparés")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("adro-u2-coc1", "078-12", "complications", "Complications de la cocaïne", "multiple", 3,
    "Complications de la consommation de cocaïne ?",
    ["Infarctus du myocarde, même chez le jeune", "Troubles du rythme", "Pneumopathie (« crack lung »)", "Dépression avec risque suicidaire à l’arrêt"],
    ["Vasoconstriction", "Stimulant"],
    "Psychostimulant",
    "Cocaïne : vasoconstriction et effet prothrombotique (infarctus y compris chez le jeune : ECG systématique devant une douleur thoracique, AVC), troubles du rythme, HTA, « crack lung », perforation de la cloison nasale, complications psychiatriques (paranoïa, dépression avec risque suicidaire à l’arrêt).",
    HAS, saisie=multiple("+Infarctus du myocarde, même chez le jeune", "+Troubles du rythme", "+Pneumopathie (« crack lung »)", "+Dépression avec risque suicidaire à l’arrêt", "Bradycardie avec hypotension", "Hypotension orthostatique isolée")))
C(Carte("adro-u2-us1", "078-10", "methodologie", "Usage à risque", "match", 2,
    "Associer chaque niveau d’usage à sa définition.",
    ["Appariement"],
    ["Substance", "DSM-5"],
    "Classification",
    "Les usages se classent en usage simple (sans dommage), usage à risque (pas de dommage actuel mais contexte qui expose : quantité, situation, terrain ; notion discutée pour les drogues illicites ; à repérer pour une intervention brève), usage nocif (dommages) et dépendance. Le DSM-5 regroupe abus et dépendance dans le « trouble de l’usage » gradué.",
    HAS, saisie=appariement(("Usage à risque", "Contexte exposant sans dommage"), ("Usage nocif", "Dommages présents"), ("Dépendance", "Perte de contrôle"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("adro-w2-add1", "078-01", "maladies", "Définition de l’addiction", "truefalse", 3,
    "Addiction et trouble de l’usage (DSM-5) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Substance", "Dépendance"],
    "Définition",
    "L’addiction est un processus par lequel un comportement de consommation procurant plaisir ou soulagement est poursuivi malgré ses conséquences négatives, avec perte de contrôle. Le DSM-5 parle de « trouble de l’usage de substance » gradué : léger 2-3 critères, modéré 4-5, sévère ≥ 6 sur 11. La tolérance et le sevrage physique ne sont ni nécessaires ni suffisants : un patient sous morphine au long cours peut avoir tolérance et sevrage sans addiction.",
    HAS, saisie=vrai_faux("V Léger : 2-3 critères | Léger : 1 critère", "V Tolérance ni nécessaire ni suffisante | Tolérance indispensable au diagnostic", "V Poursuite malgré les conséquences | Arrêt dès les premières conséquences")))
C(Carte("adro-w2-can1", "078-08", "complications", "Intoxication chronique au cannabis", "multiple", 2,
    "Usage quotidien prolongé de cannabis : manifestations ?",
    ["Syndrome amotivationnel", "Troubles cognitifs", "Risque psychotique", "Bronchite chronique"],
    ["Cannabis", "Usager"],
    "Consommation",
    "L’intoxication chronique au cannabis associe syndrome amotivationnel, désinvestissement scolaire ou professionnel, troubles cognitifs (mémoire, attention), risque psychotique (schizophrénie), anxiété et dépression, symptômes respiratoires (bronchite chronique), syndrome d’hyperémèse cannabique.",
    HAS, saisie=multiple("+Syndrome amotivationnel", "+Troubles cognitifs", "+Risque psychotique", "+Bronchite chronique", "Hypersalivation", "Myosis")))
C(Carte("adro-w2-aig1", "078-06", "signes", "Intoxications aiguës", "match", 3,
    "Associer chaque intoxication aiguë à son signe typique.",
    ["Appariement"],
    ["Toxique", "Urgence"],
    "Toxidromes",
    "L’intoxication aiguë est un état transitoire consécutif à la prise d’une substance, avec perturbation de la conscience, de la cognition, de la perception, du comportement ou des fonctions physiologiques. Opiacés : myosis serré, dépression respiratoire voire apnée. Cannabis : hyperhémie conjonctivale, augmentation de l’appétit, tachycardie. Cocaïne : mydriase, HTA, tachycardie, douleur thoracique.",
    HAS, saisie=appariement(("Opiacés", "Myosis serré"), ("Cannabis", "Hyperhémie conjonctivale"), ("Cocaïne", "Mydriase et tachycardie"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("adro-x2-pa1", "078-02", "medicaments", "Principes actifs des drogues", "match", 2,
    "Associer chaque substance à son principe actif.",
    ["Appariement"],
    ["Drogue", "Pharmacologie"],
    "Molécules",
    "Cannabis : Δ9-tétrahydrocannabinol (le cannabidiol n’est pas psychotrope au sens addictif). Ecstasy : MDMA (3,4-méthylènedioxy-méthamphétamine). Héroïne : agoniste des récepteurs opioïdes µ. Cocaïne : inhibe la recapture de dopamine et noradrénaline.",
    CUNEA, saisie=appariement(("Cannabis", "Δ9-tétrahydrocannabinol"), ("Ecstasy", "MDMA"), ("Héroïne", "Agoniste µ"), ("Cocaïne", "Inhibition de la recapture de dopamine"))))
C(Carte("adro-x2-sub1", "078-17", "medicaments", "Traitements de substitution", "truefalse", 2,
    "Traitement de la dépendance aux drogues : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Drogue", "Addiction"],
    "Substitution",
    "L’addiction aux opioïdes est la seule addiction aux drogues illicites disposant de traitements de substitution validés (méthadone, buprénorphine), qui réduisent mortalité, transmission virale et délinquance ; pour les autres drogues, la prise en charge repose sur les psychothérapies et la réduction des risques.",
    CUNEA, saisie=vrai_faux("V Substitution validée pour les opioïdes | Substitution validée pour la cocaïne", "V Méthadone : substitution | Méthadone : antagoniste", "V Réduction de la mortalité | Hausse de la mortalité")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("adro-y2-nal1", "078-15", "medicaments", "Naloxone dans l’intoxication opioïde", "truefalse", 2,
    "Intoxication aiguë aux opioïdes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Opioïde", "Overdose"],
    "Antidote",
    "Naloxone IV en titration (0,04 à 0,4 mg… jusqu’à FR ≥ 12/min), à titrer pour éviter un sevrage brutal ; demi-vie courte : risque de récidive de la dépression respiratoire, surveillance prolongée ou perfusion. Naloxone prête à l’emploi (nasale) remise aux usagers et à l’entourage.",
    CUNEA, saisie=vrai_faux("V Titration jusqu’à FR ≥ 12/min | Bolus massif jusqu’au réveil complet", "V Récidive possible de la dépression respiratoire | Une dose suffit en règle", "V Naloxone nasale remise aux usagers | Naloxone réservée à l’hôpital")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("adro-a3-rdr1", "078-14", "prises-en-charge", "Réduction des risques chez l’usager de drogues", "multiple", 2,
    "Usager de drogues injectables : mesures de réduction des risques ?",
    ["Matériel stérile", "Naloxone", "Dépistage VIH et VHC"],
    ["Injection", "Usager"],
    "Risques",
    "Prise en charge globale : médecin généraliste, CSAPA, CAARUD ; réduction des risques (matériel stérile, naloxone, dépistage VIH-VHC, vaccination VHB) ; TSO (buprénorphine en ville, méthadone primo-prescrite en CSAPA ou à l’hôpital puis relais en ville) ; associer suivi psychosocial ; la culpabilisation et la menace ne sont pas des outils thérapeutiques.",
    CUNEA, saisie=multiple("+Matériel stérile", "+Naloxone", "+Dépistage VIH et VHC", "Sevrage imposé avant tout soin", "Signalement à la police")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("adro-b3-sev1", "078-09", "signes", "Sevrage opioïde : gravité", "truefalse", 2,
    "Sevrage aux opioïdes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Héroïne", "Manque"],
    "Sevrage",
    "Sevrage aux opioïdes : mydriase, rhinorrhée, larmoiement, bâillements, chair de poule, douleurs abdominales, diarrhée, myalgies, agitation ; début 6 à 12 h après l’héroïne, plus tard pour la méthadone ; très inconfortable mais n’engage pas le pronostic vital sauf déshydratation.",
    CUNEA, saisie=vrai_faux("V Mydriase | Myosis serré", "V Rarement grave | Souvent mortel", "V Plus tardif avec la méthadone | Plus précoce avec la méthadone")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("adro-c3-usg1", "078-10", "signes", "Usage à risque : situations", "multiple", 2,
    "Usage à risque d’une substance : situations ?",
    ["Travail sur machine", "Grossesse", "Association de produits"],
    ["Addiction", "Risque"],
    "Situations",
    "Les usages se classent en usage simple, usage à risque, usage nocif et dépendance (le DSM-5 regroupe abus et dépendance en trouble de l’usage) ; usage à risque : sans dommage actuel mais situation dangereuse : conduite, travail sur machine, grossesse, association de produits, notion discutée pour les drogues illicites ; à repérer pour une intervention brève.",
    CUNEA, saisie=multiple("+Travail sur machine", "+Grossesse", "+Association de produits", "Consommation festive annuelle d’un verre", "Abstinence totale")))
C(Carte("adro-c3-coc1", "078-12", "complications", "Cocaïne : traitement du SCA", "multiple", 3,
    "SCA sous cocaïne : traitements à privilégier ?",
    ["Benzodiazépines", "Dérivés nitrés", "Inhibiteurs calciques"],
    ["Cocaïne", "Cœur"],
    "Traitement",
    "Complications de la cocaïne : cardiovasculaires (SCA même chez le jeune, vasospasme, effet prothrombotique, dissection, AVC ; ECG systématique devant une douleur thoracique), perforation de la cloison nasale, convulsions, hyperthermie ; SCA sous cocaïne : privilégier benzodiazépines, dérivés nitrés, inhibiteurs calciques ; éviter les bêtabloquants. Complications psychiatriques : psychose, dépression.",
    CUNEA, saisie=multiple("+Benzodiazépines", "+Dérivés nitrés", "+Inhibiteurs calciques", "Bêtabloquants", "Adrénaline IV")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("adro-d3-mode1", "078-03", "sante-publique", "Usages festifs", "multiple", 2,
    "Usage de drogues en contexte festif : effets recherchés ?",
    ["Désinhibition", "Euphorie", "Augmentation de la libido"],
    ["Drogue", "Fête"],
    "Effets",
    "Modes de consommation : usage récréatif (recherche de plaisir en contexte social : désinhibition, euphorie, empathie avec MDMA), auto-thérapeutique, chemsex (cathinones, GHB lors de rapports sexuels : augmentation de la libido, endurance), dopant ; risques spécifiques selon le mode.",
    OFDT, saisie=multiple("+Désinhibition", "+Euphorie", "+Augmentation de la libido", "Sédation profonde", "Ralentissement psychomoteur recherché")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("adro-f3-tso1", "078-14", "medicaments", "Méthadone : primo-prescription", "unique", 2,
    "Méthadone : qui peut faire la primo-prescription ?",
    ["Médecin de CSAPA ou hospitalier"],
    ["Opiacés", "Substitution"],
    "Prescription",
    "Traitements de substitution aux opiacés : buprénorphine haute dose (primo-prescription par tout médecin, ordonnance sécurisée, 28 jours) et méthadone (primo-prescription en CSAPA ou par un médecin hospitalier, relais possible en ville ; sirop 14 jours, gélules après 1 an de sirop) ; réduction des risques, prise en charge globale médico-psycho-sociale, naloxone.",
    OFDT, saisie=unique("+Médecin de CSAPA ou hospitalier", "Tout pharmacien d’officine", "Tout infirmier libéral après formation", "Psychologue scolaire")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("adro-i3-coc1", "078-12", "complications", "Cocaïne : complications", "multiple", 2,
    "Cocaïne : complications cardiovasculaires et psychiatriques ?",
    ["Syndrome coronarien aigu", "AVC ischémique", "Dépression avec risque suicidaire à l’arrêt"],
    ["Drogue", "Cœur"],
    "Complications",
    "Complications de la cocaïne : vasoconstriction et effet prothrombotique (syndrome coronarien aigu, AVC ischémique, dissection aortique) : ECG systématique devant une douleur thoracique ; complications psychiatriques : psychose, attaques de panique, dépression avec risque suicidaire à l’arrêt.",
    CUNEA, saisie=multiple("+Syndrome coronarien aigu", "+AVC ischémique", "+Dépression avec risque suicidaire à l’arrêt", "Bradycardie sinusale isolée", "Hypotension orthostatique")))
C(Carte("adro-i3-sev1", "078-09", "signes", "Sevrage aux opioïdes", "truefalse", 2,
    "Héroïne arrêtée depuis 8 heures, délai et signes du manque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Héroïne", "Manque"],
    "Sevrage",
    "Le sevrage aux opioïdes débute 6 à 12 h après la dernière prise d’héroïne : bâillements, rhinorrhée, larmoiement, mydriase, piloérection (chair de poule), douleurs abdominales, diarrhée ; très inconfortable mais n’engage pas le pronostic vital sauf déshydratation ; sevrage en psychostimulants : « crash » avec hypersomnie, risque suicidaire.",
    CUNEA, saisie=vrai_faux("V Début 6 à 12 h après l’héroïne | Début 6 à 12 jours après l’héroïne", "V Mydriase | Myosis", "F Pronostic vital engagé de règle | Pronostic vital rarement engagé")))
C(Carte("adro-i3-usg1", "078-10", "methodologie", "Usages de substances : niveaux", "match", 2,
    "Usage à risque, nocif ou trouble de l’usage : associer chaque terme",
    ["Appariement"],
    ["Addiction", "Repérage"],
    "Usages",
    "Usages : usage simple ; usage à risque (pas de dommage actuel mais contexte qui expose : conduite, grossesse, quantité), à repérer pour une intervention brève ; usage nocif (dommages) ; dépendance ; le DSM-5 regroupe abus et dépendance dans le « trouble de l’usage » gradué.",
    CUNEA, saisie=appariement(("Usage à risque", "Sans dommage, contexte qui expose"), ("Usage nocif", "Dommages présents"), ("Trouble de l’usage", "Regroupe abus et dépendance"))))
C(Carte("adro-i3-mod1", "078-03", "maladies", "Modes de consommation", "match", 2,
    "Associer chaque substance à son effet recherché",
    ["Appariement"],
    ["Drogue", "Usage"],
    "Modes",
    "Les modes de consommation vont de l’usage festif occasionnel (recherche de plaisir en contexte social) à l’usage autothérapeutique (soulager anxiété, douleur) ; stimulants (cocaïne, amphétamines, cathinones) : euphorie, énergie ; MDMA : ajoute un effet entactogène ; opioïdes : apaisement ; risques spécifiques selon le mode (injection, sniff, inhalation).",
    CUNEA, saisie=appariement(("MDMA", "Effet entactogène"), ("Opioïdes", "Apaisement"), ("Cocaïne", "Euphorie stimulante"), ("Usage autothérapeutique", "Soulager une souffrance"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("adro-j3-chr1", "078-08", "signes", "Cannabis : intoxication chronique", "multiple", 2,
    "Usage quotidien prolongé de cannabis : manifestations chroniques ?",
    ["Désinvestissement scolaire", "Vomissements incoercibles cycliques", "Troubles anxio-dépressifs"],
    ["Usage", "Adolescent"],
    "Chronique",
    "Intoxication chronique au cannabis chez un usager quotidien de longue date : syndrome amotivationnel, désinvestissement scolaire ou professionnel, troubles mnésiques, troubles anxio-dépressifs, symptômes et complications respiratoires, syndrome d’hyperémèse cannabinoïde (vomissements incoercibles cycliques soulagés par les douches chaudes).",
    CUNEA, saisie=multiple("+Désinvestissement scolaire", "+Vomissements incoercibles cycliques", "+Troubles anxio-dépressifs", "Hypersalivation", "Myosis serré")))
C(Carte("adro-j3-aig1", "078-06", "signes", "Intoxication aiguë : signes selon le produit", "match", 3,
    "Associer chaque produit à un signe d’intoxication aiguë",
    ["Appariement"],
    ["Usage", "Urgence"],
    "Aiguë",
    "L’intoxication aiguë est un état transitoire consécutif à la prise d’une substance, avec perturbation de la conscience, de la cognition, du comportement et des fonctions physiologiques : opioïdes (dépression respiratoire voire apnée, myosis), cannabis (augmentation de l’appétit, attaque de panique possible), cocaïne (douleur thoracique), alcool (troubles de la conscience jusqu’au coma).",
    CUNEA, saisie=appariement(("Opioïdes", "Apnée et myosis"), ("Cannabis", "Augmentation de l’appétit"), ("Cocaïne", "Douleur thoracique"), ("Alcool à forte dose", "Coma"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("adro-m3-tso1", "078-14", "medicaments", "Substitution aux opioïdes", "truefalse", 2,
    "Traitement de substitution aux opioïdes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Opioïde", "Substitution"],
    "TSO",
    "Prise en charge globale médico-psycho-sociale ; traitement de substitution aux opioïdes : buprénorphine haute dose (primo-prescription possible en ville) ou méthadone (initiation en CSAPA ou établissement de santé, sirop puis gélules après 1 an de sirop, relais en ville ensuite) ; associer suivi psychosocial, réduction des risques (matériel stérile, naloxone) ; la contrainte et la menace ne sont pas des outils thérapeutiques.",
    HAS, saisie=vrai_faux("V Buprénorphine : primo-prescription en ville | Buprénorphine : primo-prescription hospitalière seulement", "V Méthadone : gélules après 1 an de sirop | Méthadone : gélules d’emblée", "F Menace utile pour l’adhésion | Contrainte non thérapeutique")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("adro-n3-coc1", "078-12", "complications", "Cocaïne : complications", "match", 2,
    "Associer chaque complication de la cocaïne à son mécanisme ou sa conduite",
    ["Appariement"],
    ["Cocaïne", "Toxique"],
    "Complications",
    "Complications de la cocaïne : cardiovasculaires (vasoconstriction et effet prothrombotique : SCA, AVC, dissection aortique, troubles du rythme ; ECG systématique devant une douleur thoracique ; bêtabloquants à éviter dans le SCA à la cocaïne), perforation de la cloison nasale (sniff), complications psychiatriques (attaques de panique, épisodes délirants paranoïdes, dépression au sevrage), hyperthermie, convulsions.",
    CUNEA, saisie=appariement(("Douleur thoracique après prise", "ECG en urgence"), ("Prise nasale répétée", "Perforation de la cloison"), ("SCA à la cocaïne", "Éviter les bêtabloquants"), ("Arrêt brutal", "Dépression"))))
C(Carte("adro-n3-sev1", "078-09", "signes", "Sevrage aux opioïdes", "truefalse", 2,
    "Manque à l’héroïne : délai, signes et gravité, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Opioïdes", "Manque"],
    "Sevrage",
    "Le sevrage aux opioïdes débute 6 à 12 h après la dernière prise d’héroïne (plus tard pour la méthadone) : mydriase, rhinorrhée, larmoiement, bâillements, chair de poule, douleurs abdominales, diarrhée, myalgies, anxiété ; très inconfortable mais il n’engage pas le pronostic vital sauf déshydratation, contrairement au sevrage alcoolique ; le sevrage en cocaïne donne un « crash » avec hypersomnie et risque suicidaire.",
    CUNEA, saisie=vrai_faux("V Mydriase | Myosis", "V Début 6 à 12 h après l’héroïne | Début 1 semaine après l’héroïne", "F Pronostic vital engagé comme l’alcool | Pronostic vital rarement engagé")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("adro-p3-sev1", "078-09", "signes", "Sevrages : signes par produit", "match", 2,
    "Relier chaque produit aux signes de son sevrage",
    ["Appariement"],
    ["Addiction", "Arrêt"],
    "Sevrage",
    "Syndrome de sevrage : opioïdes (débute 6 à 12 h après la dernière prise d’héroïne : bâillements, rhinorrhée, mydriase, piloérection ou chair de poule, douleurs abdominales, diarrhée ; très inconfortable mais n’engage pas le pronostic vital sauf déshydratation, contrairement au sevrage alcoolique) ; cocaïne : « crash » avec hypersomnie, humeur dépressive, risque suicidaire ; alcool : tremblements, sueurs, risque de convulsions et de délirium tremens ; tabac : irritabilité, prise de poids.",
    CUNEA, saisie=appariement(("Héroïne", "Piloérection, rhinorrhée, mydriase"), ("Cocaïne", "Hypersomnie et humeur dépressive"), ("Alcool", "Tremblements et risque de convulsions"), ("Tabac", "Irritabilité et prise de poids"))))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-078-01", "078-07", "signes", "Cannabis", "unique", 5,
    "Fumeur quotidien de cannabis sans envie ni projet : quel syndrome ?",
    ["Amotivationnel"],
    ["Désintérêt scolaire", "Réversible à l’arrêt"],
    "Sémiologie",
    "Apathie, repli et baisse des résultats, à distinguer d’une dépression ou d’une psychose débutante.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Amotivationnel", "Syndrome confusionnel", "Syndrome dissociatif", "Syndrome maniaque")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-078-02", "078-11", "signes", "Addiction", "unique", 7,
    "DSM-5 : quels deux signes physiques évoquent une dépendance ?",
    ["Tolérance et sevrage"],
    ["Besoin d’augmenter les doses", "Manque"],
    "Sémiologie",
    "Ils ne suffisent pas toujours : le craving et la perte de contrôle comptent.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Tolérance et sevrage", "Fièvre et toux", "Vertige et surdité", "Prurit et ictère")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-078-03", "078-02", "mecanismes", "Cannabis", "unique", 7,
    "Cannabis : sur quels récepteurs agit le THC ?",
    ["CB1 et CB2"],
    ["Système endocannabinoïde", "Cortex, hippocampe"],
    "Mécanisme",
    "Effet psychoactif : récepteur central.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+CB1 et CB2", "Récepteurs µ", "Récepteurs GABA-A", "Récepteurs NMDA")))
C(Carte("v70-078-04", "078-02", "maladies", "Cannabis", "unique", 7,
    "Quel extrait du chanvre n’a pas d’effet stupéfiant ?",
    ["Cannabidiol"],
    ["Vendu en boutique", "Interactions médicamenteuses"],
    "Diagnostic",
    "HHC classé stupéfiant en 2023.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Cannabidiol", "Tétrahydrocannabinol", "Hexahydrocannabinol", "Spice")))
C(Carte("v70-078-05", "078-02", "mecanismes", "Cocaïne", "unique", 7,
    "Alcool et cocaïne : quel métabolite toxique se forme ?",
    ["Cocaéthylène"],
    ["Foie", "Cardiotoxicité accrue"],
    "Mécanisme",
    "Demi-vie plus longue.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Cocaéthylène", "Benzoylecgonine", "Acétaldéhyde seul", "Norcocaïne")))
C(Carte("v70-078-06", "078-04", "complications", "Drogues", "unique", 7,
    "Injection d’héroïne : quel nettoyage prévient les abcès ?",
    ["Désinfecter la peau"],
    ["Alcool à usage unique", "Kit stérile"],
    "Complication",
    "Filtre stérile contre les poussières.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Désinfecter la peau", "Lécher l’aiguille", "Souffler dans la seringue", "Chauffer la veine")))
C(Carte("v70-078-07", "078-07", "maladies", "Cannabis", "unique", 7,
    "Usage de cannabis précoce : quel trouble psychotique en augmente la fréquence ?",
    ["Schizophrénie"],
    ["Avant 15 ans", "Effet dose"],
    "Diagnostic",
    "Risque multiplié par deux environ.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Schizophrénie", "Paranoïa sénile", "Hystérie", "Syndrome de Gilles de la Tourette")))
C(Carte("v70-078-08", "078-07", "maladies", "Cocaïne", "unique", 7,
    "Cocaïne : quel trouble psychotique peut-elle induire ?",
    ["Délire de persécution"],
    ["Hallucinations cutanées", "Résolution à l’arrêt"],
    "Diagnostic",
    "Sensation d’insectes sous la peau.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Délire de persécution", "Mutisme akinétique", "Délire de Cotard", "Dépersonnalisation chronique")))
C(Carte("v70-078-09", "078-07", "sante-publique", "Addictions", "unique", 7,
    "Addiction et trouble psychiatrique associés : comment les traiter ?",
    ["En même temps"],
    ["Prise en charge intégrée", "Même équipe si possible"],
    "Santé publique",
    "On parle de double diagnostic.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+En même temps", "L’addiction d’abord", "Le trouble psychique d’abord", "Dans deux villes")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-078-10", "078-01", "sante-publique", "Opioïdes", "unique", 7,
    "Trouble de l’usage : à partir de combien de critères est-il sévère ?",
    ["6"],
    ["Sur onze", "DSM-5"],
    "Nombre",
    "Modéré : 4 à 5.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+6", "1", "2", "12")))
C(Carte("v70-078-11", "078-18", "medicaments", "Opioïdes", "unique", 7,
    "Buprénorphine : quel délai après la dernière prise d’héroïne ?",
    ["Au moins 6 à 8 heures"],
    ["Signes de sevrage présents", "Agoniste partiel"],
    "Échéance",
    "Méthadone : 24 h.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Au moins 6 à 8 heures", "Immédiatement", "1 mois", "3 semaines")))
C(Carte("v70-078-12", "078-18", "sante-publique", "Opioïdes", "unique", 7,
    "Méthadone sirop : quelle durée maximale de prescription ?",
    ["14 jours"],
    ["Ordonnance sécurisée", "Délivrance par 7 jours"],
    "Repère",
    "Buprénorphine : 28 jours.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+14 jours", "3 jours", "6 mois", "90 jours")))
C(Carte("v71-078-01", "078-18", "biologie", "Méthadone et QT", "unique", 7,
    "Méthadone à forte dose : quel examen complémentaire surveille son principal risque cardiaque ?",
    ["Électrocardiogramme"],
    ["QT long", "Hypokaliémie à corriger"],
    "Examen",
    "La méthadone allonge l’intervalle QT de façon dose-dépendante, avec un risque de torsades de pointes.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Électrocardiogramme", "Épreuve d’effort", "Coronarographie", "Holter tensionnel")))
C(Carte("v71-078-02", "078-16", "scores", "Sevrage aux opioïdes", "unique", 9,
    "Quelle échelle cote l’intensité d’un sevrage aux opioïdes ?",
    ["COWS"],
    ["Pouls, sueurs, mydriase", "Suivi répété"],
    "Échelle",
    "La Clinical Opiate Withdrawal Scale guide le moment de la première prise de buprénorphine. L’échelle CIWA concerne l’alcool.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+COWS", "CIWA", "AUDIT", "Fagerström")))
C(Carte("v71-078-03", "078-16", "complications", "Buprénorphine", "unique", 8,
    "Buprénorphine prise deux heures après de l’héroïne : quel risque ?",
    ["Sevrage précipité"],
    ["Agoniste partiel", "Forte affinité"],
    "Risque",
    "Elle déplace l’héroïne des récepteurs sans l’égaler. On attend les premiers signes de manque avant la première prise.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Sevrage précipité", "Arrêt respiratoire", "Convulsions", "Syndrome sérotoninergique")))
C(Carte("v71-078-04", "078-16", "imagerie", "Méthadone", "unique", 6,
    "Méthadone : quel examen avant de l’introduire chez un patient à risque ?",
    ["ECG"],
    ["Intervalle QT", "Torsades de pointes"],
    "Examen",
    "La méthadone allonge le QT, surtout à forte dose ou associée à d’autres médicaments.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+ECG", "EEG", "Fibroscopie", "Scanner cérébral")))
C(Carte("v71-078-05", "078-16", "prises-en-charge", "Trousse de sortie", "unique", 5,
    "Overdose évitable après un sevrage : quel antidote confier au patient et à ses proches ?",
    ["Naloxone"],
    ["Tolérance perdue", "Spray nasal"],
    "Antidote",
    "Une dose autrefois supportée peut tuer après sevrage. L’entourage apprend à s’en servir.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Naloxone", "Flumazénil", "Atropine", "Hydroxocobalamine")))
C(Carte("v71-078-06", "078-16", "scores", "Coter le manque", "unique", 7,
    "Pouls, sueurs, pupilles, bâillements : quelle échelle de sevrage aux opioïdes ?",
    ["COWS"],
    ["11 items", "Avant la buprénorphine"],
    "Échelle",
    "Au-dessus de 8 à 12 points, on peut donner la première dose de buprénorphine.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+COWS", "CIWA", "AUDIT", "Fagerström")))
C(Carte("v71-078-07", "078-16", "medicaments", "Introduction trop tôt", "unique", 7,
    "Buprénorphine donnée à un patient encore sous héroïne : quel incident ?",
    ["Sevrage précipité"],
    ["Agoniste partiel", "Attendre les premiers signes"],
    "Incident",
    "Elle chasse l’héroïne des récepteurs sans la remplacer pleinement.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Sevrage précipité", "Arrêt respiratoire", "Allergie", "Syndrome sérotoninergique")))
C(Carte("v71-078-08", "078-16", "imagerie", "Cœur et méthadone", "unique", 6,
    "Méthadone et antécédent de syncope : quel intervalle vérifier ?",
    ["Intervalle QT"],
    ["ECG", "Torsades de pointes"],
    "Intervalle",
    "On répète l’ECG au-delà de 120 mg par jour ou en cas d’association à risque.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Intervalle QT", "Intervalle PR", "Durée du QRS", "Intervalle RR")))
C(Carte("v71-078-09", "078-18", "medicaments", "Attendre avant de commencer", "unique", 7,
    "Combien d’heures sans héroïne avant le premier comprimé de buprénorphine ?",
    ["6 à 8 heures"],
    ["Premiers signes de manque", "Agoniste partiel"],
    "Heures",
    "Prise trop tôt, elle chasse l’héroïne et déclenche un sevrage brutal.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+6 à 8 heures", "30 minutes", "3 à 4 jours", "2 semaines")))
C(Carte("v71-078-10", "078-18", "biologie", "Cœur et méthadone", "unique", 5,
    "Que surveiller sur le plan cardiaque sous forte dose de méthadone ?",
    ["ECG"],
    ["QT long", "Plus de 120 mg"],
    "Examen",
    "On le demande aussi avec tout autre médicament allongeant le QT.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+ECG", "Échographie cardiaque", "Troponine", "Holter tensionnel")))
C(Carte("v71-078-11", "078-16", "imagerie", "Cœur et méthadone", "unique", 5,
    "Quel examen fait-on avant et pendant un traitement par méthadone à forte dose ?",
    ["ECG"],
    ["Intervalle QT", "Torsades de pointes"],
    "Examen",
    "La buprénorphine allonge peu cet intervalle.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+ECG", "EEG", "Spirométrie", "Échographie du foie")))
C(Carte("v71-078-12", "078-18", "imagerie", "QT sous méthadone", "unique", 4,
    "Quel examen mesure l’allongement du QT ?",
    ["Électrocardiogramme"],
    ["Avant et pendant le traitement", "Kaliémie associée"],
    "Examen",
    "Au-delà de 500 ms, le risque de torsade de pointes est élevé.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Électrocardiogramme", "Échocardiographie", "Holter tensionnel", "Électroencéphalogramme")))
C(Carte("v71-078-13", "078-16", "biologie", "Trois médicaments, un tracé", "unique", 5,
    "Que prolongent hydroxyzine, citalopram et méthadone ?",
    ["Intervalle QT"],
    ["Torsade de pointes", "Kaliémie à corriger"],
    "Paramètre",
    "On évite d’associer deux médicaments de cette liste.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Intervalle QT", "Intervalle PR", "Segment ST", "Onde P")))
C(Carte("v71-078-14", "078-03", "sante-publique", "Drogues et sexualité", "unique", 2,
    "3-MMC et GHB pendant une soirée sexuelle entre hommes : comment nomme-t-on cette pratique ?",
    ["Chemsex"],
    ["Slam en injection", "Réduction des risques"],
    "Pratique",
    "L’injection du produit s’appelle « slam ».",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Chemsex", "Binge drinking", "Doping", "Slow sex")))
C(Carte("v71-078-15", "078-14", "medicaments", "Un comprimé sous la langue", "unique", 1,
    "Dépendance à l’héroïne en médecine générale : quelle substitution prescrire ?",
    ["Buprénorphine haut dosage"],
    ["Agoniste partiel", "Plafond de dépression respiratoire"],
    "Médicament",
    "Elle peut être débutée en ville.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Buprénorphine haut dosage", "Méthadone en sirop", "Naltrexone", "Tramadol")))
C(Carte("v71-078-16", "078-14", "prises-en-charge", "Ni juge ni sauveur", "unique", 1,
    "Entretien motivationnel : quelle attitude éviter ?",
    ["Menace ou culpabilisation"],
    ["Alliance", "Ambivalence normale"],
    "Attitude",
    "Elle augmente la résistance au changement.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Menace ou culpabilisation", "Reformulation des propos", "Questions ouvertes", "Valorisation des efforts")))
C(Carte("v71-078-17", "078-14", "sante-publique", "Première ordonnance encadrée", "unique", 2,
    "Méthadone : à quel type de prescripteur revient l’initiation ?",
    ["Médecin de CSAPA ou hospitalier"],
    ["Relais en ville ensuite", "ECG"],
    "Prescripteur",
    "Le relais en ville est possible après stabilisation.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Médecin de CSAPA ou hospitalier", "Généraliste installé", "Pharmacien", "Infirmier libéral")))
C(Carte("v71-078-18", "078-12", "medicaments", "Un spasme de plus", "unique", 2,
    "Douleur thoracique après cocaïne : quels médicaments aggraveraient le spasme coronaire ?",
    ["Bêtabloquants"],
    ["Effet alpha non opposé", "HTA paradoxale"],
    "Classe",
    "L’effet alpha de la drogue n’est plus opposé.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Bêtabloquants", "Inhibiteurs calciques", "Dérivés nitrés", "Benzodiazépines")))
C(Carte("v71-078-19", "078-02", "mecanismes", "Les serrures du cerveau", "unique", 2,
    "Endocannabinoïdes : à quelles cibles se fixent-ils ?",
    ["CB1 et CB2"],
    ["Cerveau et cellules immunitaires", "Protéines G"],
    "Récepteurs",
    "L’un domine dans le cerveau, l’autre dans l’immunité.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+CB1 et CB2", "Mu et kappa", "GABA-A et GABA-B", "D1 et D2")))
C(Carte("v71-078-20", "078-02", "medicaments", "L’huile des boutiques", "unique", 1,
    "Huile de chanvre en vente libre : quelle molécule non euphorisante contient-elle ?",
    ["Cannabidiol"],
    ["Épilepsies rares", "Interactions hépatiques"],
    "Molécule",
    "Une forme purifiée traite des épilepsies rares de l’enfant.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Cannabidiol", "Tétrahydrocannabinol", "Nabilone", "Psilocybine")))
C(Carte("v71-078-21", "078-02", "mecanismes", "Un mélange explosif", "unique", 2,
    "Mélange alcool et « coke » : quel composé cardiotoxique le foie fabrique-t-il ?",
    ["Cocaéthylène"],
    ["Demi-vie plus longue", "Risque coronaire"],
    "Composé",
    "Il prolonge l’euphorie et augmente le risque de mort subite.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Cocaéthylène", "Benzoylecgonine", "Acétaldéhyde", "Méthylecgonine")))
C(Carte("v71-078-22", "078-04", "prises-en-charge", "Trente secondes d’alcool", "unique", 1,
    "Usager injecteur : que faire au pli du coude avant de piquer pour éviter les abcès ?",
    ["Désinfecter la peau"],
    ["Alcool puis séchage", "Kit stérile"],
    "Geste",
    "On laisse ensuite sécher.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Désinfecter la peau", "Masser avec une pommade", "Garrotter dix minutes", "Réchauffer à la bougie")))
C(Carte("v71-078-23", "078-11", "seuils", "Le trouble commence tôt", "unique", 2,
    "Onze critères du DSM-5 sur un an : combien suffisent pour parler de trouble ?",
    ["2"],
    ["Trouble léger", "Sur 12 mois"],
    "Nombre",
    "De 2 à 3 critères, le trouble est léger.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+2", "1", "5", "8")))
C(Carte("v71-078-24", "078-11", "signes", "Le corps s’est habitué", "unique", 2,
    "Critères pharmacologiques du DSM-5 : quels deux signes traduisent l’adaptation du corps ?",
    ["Tolérance et sevrage"],
    ["Non comptés si opioïde prescrit", "Doses croissantes"],
    "Signes",
    "Ils ne comptent pas si le produit est prescrit et bien suivi.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Tolérance et sevrage", "Craving et isolement", "Euphorie et honte", "Retards et mensonges")))
C(Carte("v71-078-25", "078-01", "scores", "Au milieu de l’échelle", "unique", 2,
    "Cinq critères sur onze réunis pour le cannabis : quelle sévérité ?",
    ["Modéré"],
    ["4 à 5 critères", "DSM-5"],
    "Sévérité",
    "Léger pour 2 à 3, sévère dès 6.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Modéré", "Léger", "Sévère", "Absent")))
C(Carte("v71-078-26", "078-01", "signes", "Habituée, mais pas accro", "unique", 2,
    "Tolérance sous opioïde antalgique bien suivi : trouble de l’usage certain ?",
    ["Pas forcément"],
    ["Critères physiques exclus", "Chercher le craving"],
    "Interprétation",
    "Le DSM-5 exclut ces critères sous prescription.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Pas forcément", "Oui, dès le premier mois", "Oui, si la dose augmente", "Oui, si le produit est fort")))
C(Carte("v71-078-27", "078-01", "scores", "La case de trop", "unique", 2,
    "DSM-5, trouble modéré qui devient sévère : à quel nombre de critères ?",
    ["6"],
    ["Onze critères au total", "Sur 12 mois"],
    "Nombre",
    "On compte onze critères au total.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+6", "3", "9", "11")))
C(Carte("v71-078-28", "078-09", "signes", "La nuit d’après", "unique", 1,
    "Dernière injection d’héroïne à minuit : quand commence le manque ?",
    ["6 à 12 heures"],
    ["Bâillements, larmoiement", "Pic à 48 heures"],
    "Délai",
    "Avec la méthadone, le manque commence plus tard, vers 24 à 48 heures.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+6 à 12 heures", "30 à 60 minutes", "5 à 7 jours", "3 à 4 semaines")))
C(Carte("v71-078-29", "078-16", "medicaments", "Remplacer pour stabiliser", "unique", 1,
    "Sevrage aux opioïdes : par quoi remplacer l’héroïne ?",
    ["Buprénorphine ou méthadone"],
    ["Sublinguale", "Sirop ou gélule"],
    "Traitements",
    "Le lopéramide et l’hydratation soulagent les symptômes.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Buprénorphine ou méthadone", "Naloxone ou naltrexone", "Diazépam ou baclofène", "Varénicline ou bupropion")))
C(Carte("v71-078-30", "078-16", "complications", "La dose d’avant", "unique", 1,
    "Syndrome de sevrage aux opioïdes passé : quel danger en cas de reprise ?",
    ["Overdose après perte de tolérance"],
    ["Sortie de prison", "Naloxone"],
    "Danger",
    "Un kit de naloxone est remis à la sortie.",
    ("HAS · Stratégies thérapeutiques pour les personnes dépendantes des opiacés : place des traitements de substitution (2004)", "https://www.has-sante.fr"), saisie=unique("+Overdose après perte de tolérance", "Hépatite après jeûne", "Épilepsie après sommeil", "Allergie après repos")))
C(Carte("v71-078-31", "078-07", "complications", "Fumer à quinze ans", "unique", 7,
    "Adolescent vulnérable : quelle psychose chronique le THC précipite-t-il ?",
    ["Schizophrénie"],
    ["Dose et précocité", "Vulnérabilité génétique"],
    "Trouble",
    "Le risque croît avec la fréquence et la teneur en THC.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Schizophrénie", "Paranoïa du sujet âgé", "Trouble obsessionnel", "Psychose puerpérale")))
C(Carte("v71-078-32", "078-07", "complications", "Quand la poudre parle", "unique", 7,
    "Crack et méfiance extrême : quelle manifestation psychotique ?",
    ["Délire de persécution"],
    ["Régresse à distance des prises", "Hallucinations cutanées possibles"],
    "Manifestation",
    "On surveille l’agitation et le risque de violence.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Délire de persécution", "Délire de grandeur", "Délire de jalousie", "Délire mystique")))
C(Carte("v71-078-33", "078-07", "prises-en-charge", "Un seul projet de soins", "unique", 7,
    "Dépression et alcoolodépendance : quand soigner l’une et l’autre ?",
    ["En même temps"],
    ["Équipes coordonnées", "Pronostic lié"],
    "Moment",
    "L’un des troubles non traité fait rechuter l’autre.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+En même temps", "L’alcool en premier", "La dépression en premier", "À un an d’intervalle")))
C(Carte("v71-078-34", "078-10", "sante-publique", "Une scie devant lui", "unique", 3,
    "Cannabis sans dépendance ni dommage : quelle activité en fait un usage à risque ?",
    ["Travailler sur une machine"],
    ["Accident possible", "Prévenir"],
    "Activité",
    "Conduire ou être enceinte place dans la même catégorie.",
    ("Collège universitaire national des enseignants d’addictologie (CUNEA) · Référentiel d’addictologie, item 78", "https://www.cunea.fr"), saisie=unique("+Travailler sur une machine", "Regarder un film", "Faire les courses", "Dormir seul")))
