"""Item 186 · Hypersensibilités et allergies chez l’enfant et l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

ALLER = ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr")
EAACI = ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org")
OPHTA = ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr")

LOT = Lot(items=[186], theme={186: "infectio"}, icone={186: "immune"}, etiquette={186: "Allergies"})
C = LOT.cartes.append

C(Carte("allg-physio", "186-01", "mecanismes", "Hypersensibilité allergique ou non allergique", "sort", 2,
    "Range chaque réaction : hypersensibilité allergique ou non allergique ?",
    ["Allergique : mécanisme immunologique (IgE ou lymphocytes T) ; non allergique : sans mécanisme immunologique spécifique"],
    ["Gell et Coombs", "Histaminolibération"],
    "Physiopathologie",
    "L’hypersensibilité regroupe les symptômes reproductibles déclenchés par une exposition à une dose tolérée par les sujets normaux. Hypersensibilité allergique : mécanisme immunologique spécifique, IgE-dépendant (immédiat : anaphylaxie, urticaire, asthme allergique) ou non IgE-dépendant (lymphocytes T : eczéma de contact, toxidermies retardées). Hypersensibilité non allergique : sans mécanisme immunologique démontré (histaminolibération directe par les opiacés ou produits de contraste, intolérance à l’aspirine et aux AINS par inhibition de la cyclooxygénase).",
    ALLER, saisie=tri("Hypersensibilité allergique", "Hypersensibilité non allergique", a=["Anaphylaxie IgE-dépendante à l’arachide", "Eczéma de contact au nickel", "Rhinite aux pollens de graminées"], b=["Urticaire à la codéine par histaminolibération", "Asthme induit par l’aspirine", "Intolérance au lactose"])))
C(Carte("allg-venin-epid", "186-02", "sante-publique", "Épidémiologie de l’allergie aux hyménoptères", "truefalse", 3,
    "Piqûres d’hyménoptères et réactions systémiques : vrai ou faux ?",
    ["Réactions systémiques chez quelques % des adultes, décès rares mais réels"],
    ["Abeille, guêpe, frelon", "Apiculteurs"],
    "Épidémiologie",
    "Les réactions systémiques aux piqûres d’hyménoptères (abeille, guêpe, frelon) touchent environ 0,3 à 7,5 % des adultes en Europe, moins les enfants ; les grosses réactions locales sont plus fréquentes. On compte en France une à quelques dizaines de décès par an, surtout chez l’adulte âgé et cardiovasculaire. Les apiculteurs et leurs proches sont plus exposés. L’anaphylaxie aux venins est l’une des premières causes d’anaphylaxie grave de l’adulte.",
    EAACI, saisie=vrai_faux("V Les réactions systémiques touchent quelques pour cent des adultes | Les réactions systémiques touchent la moitié des adultes", "V Les apiculteurs sont plus exposés | Les apiculteurs sont moins exposés", "F Les décès ne sont pas rapportés en France | Des décès sont rapportés chaque année en France", "V Les grosses réactions locales sont plus fréquentes que les systémiques | Les réactions systémiques sont plus fréquentes que les grosses réactions locales")))
C(Carte("allg-alim-epid", "186-03", "sante-publique", "Épidémiologie de l’allergie alimentaire", "match", 2,
    "Associe chaque âge aux allergènes alimentaires dominants.",
    ["Nourrisson : lait, œuf ; enfant : arachide, fruits à coque ; adulte : fruits et légumes croisant avec les pollens, crustacés"],
    ["Prévalence", "Anaphylaxie"],
    "Épidémiologie",
    "L’allergie alimentaire touche environ 6 à 8 % des enfants et 2 à 4 % des adultes, en augmentation. Nourrisson : protéines du lait de vache, œuf. Enfant : arachide, fruits à coque, œuf, lait, poisson, sésame, blé. Adulte : fruits et légumes par allergie croisée avec les pollens, crustacés et mollusques, fruits à coque, arachide. Les décès sont rares mais l’alimentation est la première cause d’anaphylaxie chez l’enfant ; facteurs de risque de forme grave : asthme mal contrôlé, adolescence, arachide et fruits à coque, retard à l’adrénaline.",
    ALLER, saisie=appariement(("Nourrisson", "Lait de vache et œuf"), ("Enfant d’âge scolaire", "Arachide et fruits à coque"), ("Adulte avec rhinite au bouleau", "Fruits et légumes croisant avec les pollens"))))
C(Carte("allg-med-epid", "186-04", "sante-publique", "Épidémiologie de l’hypersensibilité médicamenteuse", "multi", 3,
    "Hypersensibilité médicamenteuse : affirmations exactes ?",
    ["Fréquemment alléguée, rarement confirmée ; bêtalactamines, AINS, curares fréquents"],
    ["Étiquette d’allergie", "Bilan allergologique"],
    "Épidémiologie",
    "Environ 10 % des patients se disent allergiques à un médicament (surtout aux pénicillines), mais l’allergie n’est confirmée que chez une minorité (moins de 10 à 20 %) après bilan allergologique ; une étiquette d’allergie non vérifiée conduit à des traitements de seconde ligne. Médicaments les plus souvent en cause : bêtalactamines, AINS (souvent hypersensibilité non allergique), produits de contraste iodés, curares et antibiotiques en anesthésie (anaphylaxie peranesthésique, mortalité de quelques %).",
    ALLER, saisie=multiple("+L’allergie à la pénicilline alléguée est souvent infirmée", "+Les bêtalactamines sont fréquemment en cause", "Les curares ne causent pas d’anaphylaxie", "+Les AINS donnent souvent des réactions non allergiques", "Une allergie alléguée est confirmée", "Les médicaments ne causent pas d’anaphylaxie mortelle")))
C(Carte("allg-venin-physio", "186-05", "mecanismes", "Physiopathologie de l’allergie au venin", "multi", 3,
    "Facteurs de risque de réaction grave à une piqûre d’hyménoptère ?",
    ["Mastocytose (tryptase basale élevée), âge, maladie cardiovasculaire, bêtabloquant, IEC, piqûres multiples"],
    ["IgE anti-venin", "Marqueur mastocytaire"],
    "Physiopathologie",
    "Les venins contiennent des allergènes (phospholipase A2 de l’abeille, antigène 5 des guêpes) qui induisent une sensibilisation IgE ; la réaction systémique résulte de la dégranulation des mastocytes et basophiles. Facteurs de risque de réaction sévère : mastocytose ou tryptase basale élevée, âge élevé, maladie cardiovasculaire, traitement par bêtabloquant ou IEC, réaction sévère antérieure, piqûres d’abeille, piqûres multiples. Des piqûres très nombreuses donnent une réaction toxique, non allergique.",
    EAACI, saisie=multiple("+Mastocytose", "+Tryptase basale élevée", "Traitement par paracétamol", "+Antécédent de réaction systémique sévère", "Jeune âge sans antécédent", "Grosse réaction locale isolée")))
C(Carte("allg-respi", "186-06", "prises-en-charge", "Diagnostic d’une allergie respiratoire", "order", 1,
    "Classe les étapes du diagnostic d’une allergie respiratoire.",
    ["Interrogatoire, prick-tests, IgE spécifiques si besoin, test de provocation exceptionnel"],
    ["Sensibilisation", "Concordance clinique"],
    "Allergie respiratoire",
    "Diagnostic : 1) interrogatoire (symptômes, chronologie saisonnière ou perannuelle, environnement domestique et professionnel, animaux, amélioration en vacances) ; 2) tests cutanés en prick pour les aéroallergènes suspects ; 3) dosage des IgE spécifiques en cas de discordance, de contre-indication aux tests ou de dermatose étendue ; 4) test de provocation (nasal, bronchique) exceptionnel. Une sensibilisation (test positif) n’a de valeur que si elle concorde avec la clinique.",
    ALLER, saisie=ordre("Interrogatoire et environnement", "Prick-tests aux aéroallergènes", "IgE spécifiques si discordance", "Test de provocation exceptionnel")))
C(Carte("allg-alim-allergenes", "186-07", "etiologies", "Principaux allergènes alimentaires IgE", "multi", 1,
    "Allergènes alimentaires fréquents de l’allergie IgE-dépendante ?",
    ["Lait, œuf, arachide, fruits à coque, poisson, crustacés, sésame, blé"],
    ["Étiquetage obligatoire", "14 allergènes"],
    "Allergènes",
    "Principaux allergènes des allergies alimentaires IgE-dépendantes : lait de vache, œuf, arachide, fruits à coque (noix, noisette, noix de cajou, pistache, amande), poisson, crustacés et mollusques, sésame, blé, soja, fruits et légumes (rosacées, kiwi, céleri), moutarde, lupin. La réglementation européenne impose l’étiquetage de 14 allergènes majeurs dans les aliments préemballés et en restauration.",
    ALLER, saisie=multiple("+Arachide", "+Œuf", "+Lait de vache", "Sucre glace", "Sel de table", "Sucre blanc")))
C(Carte("allg-arachide", "186-08", "prises-en-charge", "Allergie à l’arachide et aux fruits à coque", "multi", 2,
    "Prise en charge d’un enfant après anaphylaxie à l’arachide ?",
    ["Bilan allergologique, éviction, adrénaline auto-injectable, PAI, éducation"],
    ["Ara h 2", "Test de provocation"],
    "Arachide",
    "Diagnostic : histoire clinique, prick-test et IgE spécifiques à l’arachide et à ses composants moléculaires (Ara h 2, marqueur de risque de réaction sévère), test de provocation orale en milieu hospitalier en cas de doute. Traitement : éviction stricte de l’arachide (et des fruits à coque selon le bilan), lecture des étiquettes, prescription de deux stylos d’adrénaline auto-injectable, trousse d’urgence, projet d’accueil individualisé à l’école, éducation de l’enfant et de la famille ; contrôle de l’asthme ; induction de tolérance orale (immunothérapie orale) dans des centres spécialisés.",
    EAACI, saisie=multiple("+Éviction de l’arachide", "+Deux stylos d’adrénaline auto-injectable", "Certificat de sport", "+Bilan allergologique avec IgE anti-Ara h 2", "Réintroduction libre à domicile", "Antihistaminique comme traitement d’urgence")))
C(Carte("allg-croisee", "186-09", "maladies", "Allergie alimentaire croisée avec les pollens", "truefalse", 2,
    "Syndrome pollen-aliment : vrai ou faux ?",
    ["Syndrome oral (prurit buccal) aux fruits crus chez l’allergique au bouleau ; souvent toléré cuit"],
    ["PR-10", "Bet v 1"],
    "Allergie croisée",
    "Chez un patient allergique au pollen de bouleau (allergène Bet v 1, famille PR-10), la consommation de pommes, noisettes, cerises, carottes crues déclenche souvent un syndrome oral (prurit et œdème des lèvres et de la bouche) par réactivité croisée ; ces protéines sont thermolabiles, l’aliment cuit est souvent toléré. Les réactions sont en général bénignes, mais des formes systémiques existent (soja, LTP du pêcher). Diagnostic par prick-test aux aliments frais (prick-to-prick) et IgE recombinantes. Traitement : éviction de l’aliment cru, adrénaline si réaction systémique.",
    ALLER, saisie=vrai_faux("V Le prurit buccal aux pommes crues est typique chez l’allergique au bouleau | Le prurit buccal aux pommes crues évoque une allergie aux acariens", "V La pomme cuite est souvent tolérée | La pomme cuite déclenche les mêmes symptômes", "F Ce syndrome impose l’éviction des fruits cuits | Les fruits cuits sont le plus souvent tolérés", "F Il n’existe pas de forme systémique | Des formes systémiques sont possibles")))
C(Carte("allg-venin-diag", "186-10", "prises-en-charge", "Diagnostic et traitement de l’allergie au venin", "order", 3,
    "Classe les étapes du bilan après une réaction systémique à une piqûre de guêpe.",
    ["Grade de la réaction, tryptase basale, tests cutanés et IgE à 4-6 semaines, immunothérapie au venin"],
    ["Désensibilisation", "Trousse d’urgence"],
    "Venins",
    "Après une réaction systémique : préciser le grade (classification de Müller ou de Ring et Messmer) et l’insecte ; doser la tryptase basale (mastocytose) ; réaliser 4 à 6 semaines après la piqûre (période réfractaire) des tests cutanés (prick puis intradermoréactions aux venins) et le dosage des IgE spécifiques (dont recombinantes pour distinguer abeille et guêpe) ; prescrire une trousse avec adrénaline auto-injectable ; immunothérapie au venin (désensibilisation, 3 à 5 ans) en cas de réaction systémique sévère ou de sensibilisation prouvée, très efficace.",
    EAACI, saisie=ordre("Grader la réaction et identifier l’insecte", "Doser la tryptase basale", "Tests cutanés et IgE spécifiques à 4-6 semaines", "Immunothérapie au venin")))
C(Carte("allg-environnement", "186-11", "etiologies", "Allergènes de l’environnement", "match", 1,
    "Associe chaque environnement à son allergène typique.",
    ["Domestique : acariens ; extérieur : pollens ; professionnel : farine du boulanger, latex"],
    ["Asthme professionnel", "Pollinose"],
    "Environnement",
    "Environnement extérieur : pollens d’arbres (bouleau, cyprès), de graminées (mai-juillet) et d’herbacées (ambroisie en fin d’été), moisissures (Alternaria) ; la pollution aggrave les symptômes. Environnement domestique : acariens (literie, humidité), phanères d’animaux (chat, chien), blattes, moisissures. Environnement professionnel : farine (boulanger), latex (soignants), persulfates (coiffeurs), isocyanates (peintres), ammoniums quaternaires (nettoyage), animaux de laboratoire ; l’asthme professionnel peut être reconnu en maladie professionnelle.",
    ALLER, saisie=appariement(("Literie humide", "Acariens"), ("Asthme de fin d’été en vallée du Rhône", "Ambroisie"), ("Boulanger", "Farine"), ("Coiffeuse", "Persulfates"))))
C(Carte("allg-multitest", "186-12", "biologie", "Test multiallergénique : indication", "single", 2,
    "Rôle d’un test de dépistage IgE multiallergénique ?",
    ["Dépister une sensibilisation, sans identifier l’allergène"],
    ["Phadiatop", "Trophatop"],
    "Test multiallergénique",
    "Les tests de dépistage multiallergéniques (mélanges d’aéroallergènes ou de trophallergènes) répondent par oui ou non à la question d’une sensibilisation IgE, sans identifier l’allergène en cause. Ils sont utiles au médecin généraliste pour orienter devant des symptômes évoquant une allergie respiratoire quand les tests cutanés ne sont pas accessibles. Ils ne font pas le diagnostic d’allergie (sensibilisation sans symptôme possible) et ne remplacent pas le bilan allergologique.",
    ALLER, saisie=unique("+Dépister une sensibilisation", "Identifier l’allergène responsable", "Affirmer une allergie alimentaire", "Doser les IgE totales")))
C(Carte("allg-prick", "186-13", "prises-en-charge", "Réalisation des tests cutanés", "truefalse", 2,
    "Prick-tests : vrai ou faux ?",
    ["Lecture à 15-20 min, témoins positif et négatif, antihistaminiques arrêtés avant, possibles à tout âge"],
    ["Papule", "Sécurité"],
    "Tests cutanés",
    "Les prick-tests explorent l’hypersensibilité immédiate : piqûre épidermique à travers une goutte d’allergène, sur la face antérieure de l’avant-bras ou le dos, lecture à 15-20 minutes (papule et érythème comparés au témoin positif histamine et au témoin négatif). Arrêt des antihistaminiques 5 à 7 jours avant ; possibles dès le nourrisson ; réalisés par un médecin formé avec trousse d’urgence disponible. Intradermoréactions : venins, médicaments. Patch-tests (lecture à 48-72 heures) : hypersensibilité retardée (eczéma de contact).",
    ALLER, saisie=vrai_faux("V La lecture se fait à 15-20 minutes | La lecture se fait à 48 heures", "V Les antihistaminiques sont arrêtés quelques jours avant | Les antihistaminiques sont poursuivis", "F Les prick-tests sont interdits avant 6 ans | Les prick-tests sont possibles dès les premiers mois de vie", "F Les patch-tests explorent l’hypersensibilité immédiate | Les patch-tests explorent l’hypersensibilité retardée")))
C(Carte("allg-pai", "186-14", "prises-en-charge", "Éducation thérapeutique et PAI", "multi", 1,
    "Indications d’une adrénaline auto-injectable dans l’allergie alimentaire ?",
    ["Antécédent d’anaphylaxie, asthme associé, arachide ou fruits à coque, adolescent, éloignement des soins"],
    ["Deux stylos", "Cuisse"],
    "PAI et adrénaline",
    "Adrénaline auto-injectable indiquée en cas d’antécédent d’anaphylaxie, d’allergie alimentaire associée à un asthme (surtout non contrôlé), d’allergie à l’arachide ou aux fruits à coque, chez l’adolescent, en cas de réaction avec de très faibles quantités ou d’éloignement des soins. Éducation : reconnaître les signes, injecter à la face antérolatérale de la cuisse sans attendre, appeler le 15, porter deux stylos, vérifier la date de péremption. Le projet d’accueil individualisé (PAI) organise l’accueil à l’école (éviction, trousse d’urgence, protocole signé par le médecin).",
    EAACI, saisie=multiple("+Antécédent d’anaphylaxie alimentaire", "+Allergie alimentaire avec asthme non contrôlé", "Allergie au pollen isolée", "+Adolescent allergique", "Syndrome oral isolé aux pommes crues", "Intolérance au lactose")))
C(Carte("allg-conj-diag", "186-15", "signes", "Diagnostic d’une conjonctivite allergique", "multi", 1,
    "Signes évocateurs d’une conjonctivite allergique ?",
    ["Prurit oculaire, bilatérale, larmoiement, chémosis, papilles, rhinite associée"],
    ["Symptôme cardinal", "Saison pollinique"],
    "Conjonctivite allergique",
    "Conjonctivite allergique : prurit oculaire (signe majeur), atteinte bilatérale, larmoiement clair, rougeur conjonctivale, chémosis (œdème conjonctival), papilles sur la conjonctive tarsale, souvent associée à une rhinite (rhinoconjonctivite), saisonnière (pollens) ou perannuelle (acariens, animaux). Acuité visuelle normale, pas de douleur ni de photophobie. Le diagnostic est clinique, l’enquête allergologique précise l’allergène.",
    OPHTA, saisie=multiple("+Prurit oculaire", "+Atteinte bilatérale", "Sécrétions purulentes", "+Rhinite associée", "Baisse d’acuité visuelle", "Sécrétions purulentes unilatérales")))
C(Carte("allg-conj-ttt", "186-16", "prises-en-charge", "Traitement d’une conjonctivite allergique", "multi", 2,
    "Traitements de première intention d’une conjonctivite allergique saisonnière ?",
    ["Éviction, lavages au sérum physiologique, collyre antihistaminique ou antidégranulant, antihistaminique oral"],
    ["Pas de corticoïde en ville", "Kératoconjonctivite vernale"],
    "Traitement",
    "Traitement : éviction de l’allergène si possible, lavages oculaires au sérum physiologique, collyres antiallergiques (antihistaminiques, antidégranulants mastocytaires comme le cromoglycate), antihistaminique oral si rhinite associée ; immunothérapie allergénique dans les formes invalidantes. Les collyres corticoïdes sont réservés à l’ophtalmologiste (risque d’herpès, de glaucome, de cataracte). Spécificité pédiatrique : la kératoconjonctivite vernale (garçon, papilles géantes, ulcère cornéen) et la kératoconjonctivite atopique relèvent d’un suivi ophtalmologique.",
    OPHTA, saisie=multiple("+Lavages au sérum physiologique", "+Collyre antihistaminique", "Collyre mydriatique", "+Antihistaminique oral", "Collyre corticoïde prescrit en ville d’emblée", "Collyre antibiotique")))
C(Carte("allg-alim-mortalite", "186-17", "sante-publique", "Mortalité de l’allergie alimentaire", "multi", 2,
    "Facteurs de risque d’anaphylaxie alimentaire mortelle ?",
    ["Asthme mal contrôlé, adolescence, arachide et fruits à coque, retard à l’adrénaline"],
    ["Rare", "Effort, alcool, AINS"],
    "Mortalité",
    "Les décès par allergie alimentaire sont rares mais évitables. Facteurs de risque : asthme mal contrôlé, adolescence et adulte jeune (prises de risque), allergie à l’arachide, aux fruits à coque, au lait ou aux crustacés, antécédent de réaction sévère, retard ou absence d’injection d’adrénaline, position debout pendant la réaction. Cofacteurs : effort physique, alcool, AINS, infection, menstruations.",
    EAACI, saisie=multiple("+Asthme mal contrôlé", "Âge de 40 ans", "+Retard à l’injection d’adrénaline", "+Allergie aux fruits à coque", "Allergie au pollen de bouleau isolée", "Prise de paracétamol")))
C(Carte("allg-respi-epid", "186-18", "sante-publique", "Épidémiologie de l’allergie respiratoire", "truefalse", 2,
    "Allergie respiratoire en France : vrai ou faux ?",
    ["Rhinite allergique chez 25 à 30 % des adultes, asthme chez environ 7 % ; acariens et pollens"],
    ["Augmentation", "Morbidité"],
    "Épidémiologie",
    "La rhinite allergique touche environ 25 à 30 % des adultes en France et l’asthme environ 6 à 7 % des adultes et 10 % des enfants, avec une augmentation de prévalence au cours des dernières décennies. Les principaux allergènes sont les acariens et les pollens. La morbidité est importante (sommeil, scolarité, travail) ; l’asthme cause encore environ un millier de décès par an en France.",
    ALLER, saisie=vrai_faux("V La rhinite allergique touche environ un adulte sur quatre | La rhinite allergique touche un adulte sur cent", "V Les acariens sont un allergène majeur | Les acariens sont un allergène mineur", "F La prévalence diminue depuis 30 ans | La prévalence augmente depuis 30 ans", "V L’asthme cause encore des décès en France | L’asthme ne cause plus de décès en France")))
C(Carte("allg-multitest-indic", "186-19", "biologie", "Quand prescrire un test multiallergénique", "sort", 2,
    "Range chaque situation : test multiallergénique utile ou non ?",
    ["Utile : orientation d’une rhinite chronique en ville ; inutile : allergie déjà identifiée, diagnostic d’allergie alimentaire"],
    ["Orientation", "Pas de diagnostic"],
    "Indications",
    "Le test de dépistage multiallergénique aux aéroallergènes peut être prescrit en première intention par le médecin généraliste devant une rhinite ou un asthme dont l’origine allergique est suspectée, pour décider d’orienter vers l’allergologue. Il est inutile si l’allergène est déjà connu, si les prick-tests sont réalisables, et il ne permet pas de diagnostiquer une allergie alimentaire ni médicamenteuse (le test aux trophallergènes est peu performant). Les IgE totales n’ont pas d’intérêt diagnostique.",
    ALLER, saisie=tri("Test utile", "Test inutile", a=["Rhinite perannuelle d’origine incertaine en ville", "Asthme de l’adulte, suspicion d’allergie"], b=["Allergie aux pollens déjà prouvée par prick-tests", "Suspicion d’allergie à l’amoxicilline", "Anaphylaxie à l’arachide documentée"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "allg-environnement": "edn-186-11-v58",
    "allg-conj-ttt": "edn-186-16-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("allg-v-conj-ttt", "186-16", "medicaments", "Traitement de la conjonctivite allergique", "single", 6,
    "Conjonctivite allergique saisonnière : collyre de première intention ?",
    ["Antihistaminique"],
    ["Prurit", "Antidégranulant", "Local"],
    "Pas de corticoïde",
    "Conjonctivite allergique : éviction de l’allergène, lavages au sérum physiologique, collyres antihistaminiques ou antidégranulants, antihistaminique oral si rhinite associée. Pas de collyre corticoïde sans avis ophtalmologique. Immunothérapie allergénique si forme invalidante.",
    OPHTA, saisie=unique("+Antihistaminique", "Corticoïde en collyre", "Antibiotique local", "Collyre mydriatique")))
C(Carte("allg-v-prick", "186-06", "biologie", "Diagnostic des allergies respiratoires", "truefalse", 6,
    "Diagnostic d’une allergie respiratoire : vrai ou faux ?",
    ["Interrogatoire, prick-tests, IgE si besoin"],
    ["Peau", "Concordance", "Arrêt"],
    "Étapes",
    "Diagnostic : interrogatoire (chronologie, exposition), prick-tests cutanés en première intention (après arrêt des antihistaminiques), IgE spécifiques si discordance ou tests impossibles, test de provocation rarement. Un test positif n’a de valeur que concordant avec l’histoire clinique.",
    ALLER, saisie=vrai_faux("V Les prick-tests sont l’examen de première intention | Les IgE spécifiques sont l’examen de première intention",
                            "V Un test positif doit concorder avec l’histoire clinique | Un test positif suffit sans histoire clinique",
                            "F Les antihistaminiques n’influencent pas les prick-tests | Les antihistaminiques faussent les prick-tests")))
C(Carte("allg-v-alim", "186-07", "etiologies", "Allergènes alimentaires", "single", 6,
    "Allergène alimentaire le plus fréquent chez le nourrisson ?",
    ["Lait de vache"],
    ["Biberon", "Premiers mois", "Protéines"],
    "Avant 1 an",
    "Principaux allergènes alimentaires IgE-dépendants : lait de vache et œuf (nourrisson), arachide, fruits à coque, poisson, crustacés, blé, soja, sésame ; chez l’adulte, fruits et légumes (allergie croisée avec les pollens), crustacés.",
    EAACI, saisie=unique("+Lait de vache", "Fruits exotiques", "Crustacés", "Céleri")))
C(Carte("allg-v-conj-diag", "186-15", "maladies", "Diagnostic de conjonctivite allergique", "single", 6,
    "Yeux rouges des deux côtés, prurit intense, larmoiement, au printemps ?",
    ["Conjonctivite allergique"],
    ["Pollens", "Chémosis", "Rhinite"],
    "Saisonnier",
    "Conjonctivite allergique : prurit oculaire (signe majeur), atteinte bilatérale, larmoiement, chémosis, papilles conjonctivales, rhinite associée, caractère saisonnier (pollens) ou perannuel (acariens, animaux). Acuité visuelle normale.",
    OPHTA, saisie=unique("+Conjonctivite allergique", "Conjonctivite bactérienne", "Uvéite", "Glaucome")))
C(Carte("allg-w-conj-enf", "186-16", "medicaments", "Conjonctivite allergique de l’enfant", "single", 6,
    "Conjonctivite allergique saisonnière : symptôme dominant ?",
    ["Prurit oculaire"],
    ["Pollen", "Bilatéral", "Saison"],
    "Symptôme clé",
    "Conjonctivite allergique : prurit oculaire bilatéral dominant, larmoiement, hyperhémie, chémosis. Éviction de l’allergène, lavages, collyres antihistaminiques ou antidégranulants ; une douleur ou une baisse d’acuité doivent faire chercher autre chose.",
    OPHTA, saisie=unique("+Prurit oculaire", "Baisse d’acuité", "Photophobie intense", "Douleur profonde avec cercle périkératique")))
C(Carte("allg-w-multi", "186-19", "biologie", "Test multiallergénique", "single", 6,
    "Test IgE multiallergénique (type Phadiatop) : usage ?",
    ["Dépister une sensibilisation"],
    ["Orientation", "Sans identifier", "Médecin généraliste"],
    "Outil de dépistage",
    "Test multiallergénique (aéroallergènes ou trophallergènes) : dépistage d’une sensibilisation IgE quand l’allergie est douteuse et que les prick-tests ne sont pas accessibles ; il n’identifie pas l’allergène et ne remplace pas le bilan allergologique.",
    ALLER, saisie=unique("+Dépister une sensibilisation", "Identifier l’allergène", "Prouver une allergie", "Suivre l’efficacité d’une désensibilisation")))
C(Carte("allg-w-env", "186-11", "etiologies", "Environnement et allergie", "single", 6,
    "Rhinite perannuelle aggravée au lit : allergène domestique à évoquer ?",
    ["Acariens"],
    ["Literie", "Poussière", "Humidité"],
    "Allergène intérieur",
    "Allergènes : domestiques (acariens, animaux, blattes, moisissures), extérieurs (pollens saisonniers, moisissures), professionnels (farine, latex, isocyanates, ammoniums quaternaires). Pollution et tabac aggravent l’allergie respiratoire.",
    ALLER, saisie=unique("+Acariens", "Pollens de graminées", "Latex", "Pollen de bouleau au printemps")))
C(Carte("allg-w-pai", "186-14", "prises-en-charge", "Éducation dans l’allergie alimentaire", "single", 6,
    "Enfant allergique à l’arachide scolarisé : document à mettre en place ?",
    ["Projet d’accueil individualisé"],
    ["École", "Cantine", "Trousse d’urgence"],
    "Vie en collectivité",
    "Allergie alimentaire à risque : PAI (projet d’accueil individualisé) avec protocole d’urgence, éviction, trousse d’urgence avec adrénaline auto-injectable (deux stylos), éducation de l’enfant, des parents et des enseignants à reconnaître l’anaphylaxie.",
    EAACI, saisie=unique("+Projet d’accueil individualisé", "Certificat de non-contre-indication", "Carnet de vaccination", "Dossier de la maison départementale du handicap")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("allg-s-ttt1", "186-16", "medicaments", "Corticoïdes", "single", 5,
    "Conjonctivite allergique : qui prescrit un collyre corticoïde ?",
    ["L’ophtalmologiste"],
    ["Herpès", "Cataracte", "Pression oculaire"],
    "Prescription",
    "Conjonctivite allergique : éviction, lavages au sérum physiologique, collyres antihistaminiques ou antidégranulants mastocytaires (cromoglycate) ; collyres corticoïdes réservés à l’ophtalmologiste (risques : kératite herpétique, glaucome, cataracte) ; la kératoconjonctivite vernale et atopique relèvent d’un suivi spécialisé.",
    OPHTA, saisie=unique("+L’ophtalmologiste", "Le pharmacien sans ordonnance", "Le médecin scolaire", "Le patient en automédication")))
C(Carte("allg-s-ttt2", "186-16", "medicaments", "Antidégranulants", "single", 5,
    "Conjonctivite allergique : classe de collyre au cromoglycate ?",
    ["Antidégranulant mastocytaire"],
    ["Mastocyte", "Prévention", "Saison"],
    "Classe",
    "Le cromoglycate est un antidégranulant mastocytaire (traitement de fond en saison) ; les collyres antihistaminiques soulagent rapidement le prurit.",
    OPHTA, saisie=unique("+Antidégranulant mastocytaire", "Corticoïde", "Antibiotique à large spectre", "Mydriatique")))
C(Carte("allg-s-diag1", "186-15", "signes", "Signes d’alerte", "single", 5,
    "Œil rouge présumé allergique : signe imposant de chercher une autre cause ?",
    ["Baisse d’acuité visuelle"],
    ["Douleur", "Photophobie", "Cornée"],
    "Alerte",
    "La conjonctivite allergique est bilatérale, prurigineuse, sans douleur ni photophobie, avec acuité visuelle normale ; une baisse d’acuité, une douleur ou une photophobie doivent faire chercher autre chose (kératite, uvéite, glaucome) ; le diagnostic est clinique, l’enquête allergologique précise l’allergène.",
    OPHTA, saisie=unique("+Baisse d’acuité visuelle", "Prurit bilatéral", "Larmoiement clair et abondant", "Chémosis")))
C(Carte("allg-s-diag2", "186-15", "signes", "Conjonctivite allergique", "truefalse", 5,
    "Conjonctivite allergique : vrai ou faux ?",
    ["Clinique, bilatérale, prurigineuse"],
    ["Papilles", "Allergène", "Saison"],
    "Diagnostic",
    "Diagnostic clinique : prurit, larmoiement, rougeur bilatérale, chémosis, papilles ; contexte saisonnier ou atopique ; enquête allergologique pour préciser l’allergène et discuter une désensibilisation.",
    OPHTA, saisie=vrai_faux("V Le diagnostic est clinique | Le diagnostic impose un prélèvement conjonctival",
                            "V Les deux yeux sont habituellement touchés | L’atteinte est habituellement unilatérale",
                            "V Le prurit est le symptôme dominant | La douleur est le symptôme dominant")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("allg-q-al1", "186-07", "etiologies", "Syndrome oral", "single", 5,
    "Prurit buccal en mangeant une pomme crue, allergie au bouleau : mécanisme ?",
    ["Allergie croisée pollens-aliments"],
    ["Rosacées", "Bouleau", "Bouche"],
    "Mécanisme",
    "Principaux allergènes alimentaires : lait de vache (nourrisson), œuf, arachide, fruits à coque, poisson, crustacés, blé, soja, sésame, fruits (allergie croisée avec les pollens : syndrome oral) ; la réglementation européenne impose l’étiquetage de 14 allergènes majeurs dans les aliments préemballés.",
    EAACI, saisie=unique("+Allergie croisée pollens-aliments", "Intolérance au lactose", "Intoxication alimentaire", "Allergie au latex par contact buccal")))
C(Carte("allg-q-al2", "186-07", "seuils", "Étiquetage", "single", 5,
    "Union européenne : nombre d’allergènes majeurs à étiquetage obligatoire ?",
    ["14"],
    ["Préemballés", "Réglementation", "Liste"],
    "Réglementation",
    "La réglementation européenne impose l’étiquetage de 14 allergènes majeurs (gluten, crustacés, œuf, poisson, arachide, soja, lait, fruits à coque, céleri, moutarde, sésame, sulfites, lupin, mollusques).",
    EAACI, saisie=unique("+14", "3", "8", "50")))
C(Carte("allg-q-al3", "186-07", "etiologies", "Enfant plus grand", "single", 4,
    "Enfant d’âge scolaire : allergène alimentaire le plus fréquent ?",
    ["Arachide"],
    ["Cacahuète", "Persistant", "Anaphylaxie"],
    "Allergène",
    "Chez le nourrisson dominent le lait de vache et l’œuf, souvent transitoires ; chez l’enfant plus grand, l’arachide et les fruits à coque, plus persistants et pourvoyeurs d’anaphylaxie.",
    ALLER, saisie=unique("+Arachide", "Riz", "Pomme de terre", "Carotte")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("allg-h-env1", "186-11", "etiologies", "Allergie professionnelle", "truefalse", 5,
    "Environnement et allergie : vrai ou faux ?",
    ["Asthme professionnel reconnu en maladie professionnelle"],
    ["Boulanger", "Pollution"],
    "Environnement",
    "Domestique : acariens, animaux, moisissures, blattes. Extérieur : pollens, moisissures. Professionnel : farine (boulanger), latex, isocyanates, ammoniums quaternaires ; l’asthme professionnel peut être reconnu en maladie professionnelle. Pollution et tabac aggravent l’allergie respiratoire.",
    ALLER, saisie=vrai_faux("V Le tabagisme aggrave l’allergie respiratoire | Le tabagisme protège de l’allergie respiratoire",
                          "V Le latex est un allergène professionnel des soignants | Le latex est un allergène domestique des enfants",
                          "F Les acariens sont surtout un allergène extérieur | Les acariens sont surtout un allergène domestique")))
C(Carte("allg-h-mt1", "186-19", "biologie", "Test multiallergénique", "single", 5,
    "Rhinite chronique en ville : test biologique de première intention ?",
    ["Dépistage IgE multiallergénique"],
    ["Aéroallergènes", "Généraliste"],
    "Examens",
    "Le test de dépistage multiallergénique aux aéroallergènes peut être prescrit en première intention par le médecin généraliste devant une rhinite ou un asthme ; résultat qualitatif. Le test aux trophallergènes est peu performant. Les prick-tests restent l’examen de référence chez l’allergologue.",
    ALLER, saisie=unique("+Dépistage IgE multiallergénique", "IgE totales", "IgG spécifiques alimentaires", "Tryptase sérique de base répétée")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("allg-e-ah1", "186-06", "prises-en-charge", "Prick-tests et antihistaminiques", "single", 4,
    "Prick-tests : précaution concernant les antihistaminiques ?",
    ["Arrêt préalable"],
    ["Faux négatif", "Délai", "Peau"],
    "Précaution",
    "Prick-tests réalisés en l’absence de contre-indication, après arrêt des antihistaminiques (faux négatifs) ; l’interrogatoire précise la chronologie saisonnière ou perannuelle et l’environnement.",
    ALLER, saisie=unique("+Arrêt préalable", "Double dose", "Prise le matin même", "Relais par corticoïdes")))
C(Carte("allg-e-sais1", "186-06", "signes", "Rhinite saisonnière", "single", 3,
    "Rhinite allergique chaque printemps : allergène suspecté ?",
    ["Pollens"],
    ["Chronologie", "Saison", "Graminées"],
    "Allergène",
    "L’interrogatoire précise la chronologie : saisonnière (pollens d’arbres au printemps, graminées en mai-juin) ou perannuelle (acariens, animaux, moisissures).",
    ALLER, saisie=unique("+Pollens", "Acariens", "Chat", "Blattes")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("allg-d-edu1", "186-14", "prises-en-charge", "Stylo d’adrénaline", "single", 4,
    "Adrénaline auto-injectable : site d’injection ?",
    ["Face antérolatérale de la cuisse"],
    ["Intramusculaire", "Vêtement"],
    "Site",
    "Éducation dans l’allergie alimentaire : éviction, lecture des étiquettes, trousse d’urgence avec adrénaline auto-injectable (indiquée après anaphylaxie, asthme associé, réaction avec de très faibles quantités, arachide…), injecter à la face antérolatérale de la cuisse sans attendre, au besoin à travers le vêtement ; porter deux stylos, vérifier la date de péremption ; PAI qui organise l’accueil à l’école.",
    EAACI, saisie=unique("+Face antérolatérale de la cuisse", "Muscle deltoïde du bras", "Région fessière", "Abdomen en sous-cutané")))
C(Carte("allg-d-edu2", "186-14", "prises-en-charge", "Nombre de stylos", "single", 5,
    "Allergie alimentaire grave : nombre de stylos d’adrénaline à porter ?",
    ["Deux"],
    ["Seconde dose", "Péremption"],
    "Trousse",
    "Porter deux stylos (une 2e dose est parfois nécessaire après 5 à 15 min) et vérifier la date de péremption.",
    EAACI, saisie=unique("+Deux", "Un", "Quatre", "Six")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("alim-m-ara1", "186-08", "prises-en-charge", "Allergie à l’arachide", "order", 5,
    "Allergie à l’arachide : ordre de la démarche",
    ["Ordre"],
    ["IgE", "Tolérance"],
    "Démarche",
    "Histoire clinique, tests cutanés et IgE spécifiques (Ara h 2 : marqueur de risque de réaction sévère), test de provocation orale en milieu hospitalier en cas de doute, puis éviction de l’arachide et des fruits à coque selon le bilan, trousse d’urgence avec adrénaline, projet d’accueil individualisé à l’école ; induction de tolérance orale possible.",
    EAACI, saisie=ordre("Histoire clinique", "Tests cutanés et IgE", "Provocation orale si doute", "Éviction et trousse d’urgence")))
C(Carte("alim-m-ara2", "186-08", "biologie", "Ara h 2", "single", 5,
    "IgE anti-Ara h 2 élevées : signification ?",
    ["Risque de réaction sévère"],
    ["Arachide", "Recombinant"],
    "Valeur",
    "Les IgE anti-Ara h 2 (protéine de stockage) sont un marqueur de risque de réaction sévère à l’arachide.",
    EAACI, saisie=unique("+Risque de réaction sévère", "Allergie croisée au pollen", "Tolérance acquise", "Allergie au latex")))
C(Carte("alim-m-ara3", "186-08", "sante-publique", "Allergie alimentaire à l’école", "single", 4,
    "Enfant allergique à l’arachide à l’école : dispositif ?",
    ["PAI"],
    ["Accueil", "Urgence"],
    "Dispositif",
    "Le projet d’accueil individualisé (PAI) organise l’éviction et la conduite à tenir en urgence (adrénaline).",
    ALLER, saisie=unique("+PAI", "MDPH", "ALD", "PPS")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("allg-r-mult1", "186-12", "biologie", "Tests IgE multiallergéniques", "truefalse", 5,
    "Tests IgE multiallergéniques : vrai ou faux ?",
    ["Évaluer"],
    ["Mélanges", "Orientation"],
    "Dépistage",
    "Tests de dépistage sur mélanges d’aéroallergènes (Phadiatop) ou de trophallergènes : utiles au médecin généraliste pour orienter devant des symptômes évoquant une allergie respiratoire quand les tests cutanés ne sont pas accessibles ; ils ne font pas le diagnostic d’allergie (sensibilisation sans symptôme possible) et ne remplacent pas le bilan allergologique.",
    ALLER, saisie=vrai_faux("V Orientent sans faire le diagnostic | Font le diagnostic d’allergie", "V Sensibilisation sans symptôme possible | Positivité synonyme de maladie allergique", "V Ne remplacent pas le bilan allergologique | Remplacent le bilan allergologique")))
C(Carte("allg-r-hym1", "186-10", "biologie", "Allergie aux venins : étapes", "order", 5,
    "Allergie aux hyménoptères : ordonner la démarche",
    ["Ordonner"],
    ["Müller", "Désensibilisation"],
    "Diagnostic",
    "Gradation de la réaction (classification de Müller), trousse d’urgence avec adrénaline auto-injectable, bilan après une période réfractaire de 4-6 semaines : tests cutanés (prick puis intradermoréactions aux venins) et IgE spécifiques (dont recombinantes pour distinguer abeille et guêpe), puis immunothérapie (désensibilisation) pendant 3 à 5 ans si réaction systémique.",
    ALLER, saisie=ordre("Grader la réaction", "Adrénaline auto-injectable", "Tests après 4-6 semaines", "Désensibilisation")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("allg-t-fdr1", "186-17", "etiologies", "Anaphylaxie alimentaire sévère", "multiple", 4,
    "Allergie alimentaire : facteurs de gravité ?",
    ["Adolescent ou adulte jeune", "Asthme mal contrôlé", "Effort physique", "Antécédent de réaction sévère"],
    ["Mortalité", "Arachide"],
    "Épidémiologie",
    "Facteurs de risque de réaction sévère ou fatale : adolescent ou adulte jeune (prises de risque), asthme mal contrôlé, antécédent de réaction sévère, effort physique, alcool, AINS, retard à l’adrénaline, position debout pendant la réaction. Allergènes : arachide, fruits à coque, lait, œuf.",
    EAACI, saisie=multiple("+Adolescent ou adulte jeune", "+Asthme mal contrôlé", "+Effort physique", "+Antécédent de réaction sévère", "Position allongée jambes levées", "Adrénaline précoce")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("allg-l-epi1", "186-18", "seuils", "Épidémiologie de l’allergie respiratoire", "truefalse", 3,
    "Asthme de l’enfant et rhinite : tendances, vrai ou faux ?",
    ["Évaluer"],
    ["Rhinite", "Asthme"],
    "Épidémiologie",
    "La rhinite allergique touche ≈ 25-30 % des adultes et l’asthme ≈ 10 % des enfants, avec une augmentation de prévalence au cours des dernières décennies. La morbidité est importante (sommeil, scolarité, travail) ; allergènes principaux : acariens, pollens, phanères d’animaux, moisissures.",
    ALLER, saisie=vrai_faux("V Asthme ≈ 10 % des enfants | Asthme ≈ 0,5 % des enfants", "V Prévalence en hausse | Prévalence en baisse", "V Retentissement sur la scolarité | Sans retentissement scolaire")))
C(Carte("allg-l-tc1", "186-13", "prises-en-charge", "Tests cutanés", "truefalse", 3,
    "Prick-tests : préparation et sécurité, vrai ou faux ?",
    ["Évaluer"],
    ["Allergène", "Peau"],
    "Modalités",
    "Prick-test : piqûre épidermique à travers une goutte d’allergène sur la face antérieure de l’avant-bras, lecture à 15-20 min avec témoins positif (histamine) et négatif, réalisés par un médecin formé avec trousse d’urgence disponible. Arrêt des antihistaminiques 5 à 7 jours avant. Intradermoréactions pour les médicaments et venins ; patch-tests pour l’eczéma de contact.",
    EAACI, saisie=vrai_faux("V Arrêt des antihistaminiques 5 à 7 jours avant | Antihistaminiques poursuivis la veille", "V Trousse d’urgence disponible | Réalisable sans trousse d’urgence", "V Patch-tests pour l’eczéma de contact | Prick-tests pour l’eczéma de contact")))
C(Carte("allg-l-tc2", "186-13", "prises-en-charge", "Test et indication", "match", 3,
    "Test allergologique et indication : appariez.",
    ["Appariement"],
    ["Allergène", "Peau"],
    "Indications",
    "Prick-tests : hypersensibilité immédiate (pneumallergènes, aliments). Intradermoréactions : venins d’hyménoptères, médicaments. Patch-tests : hypersensibilité retardée, eczéma de contact.",
    EAACI, saisie=appariement(("Prick-test", "Pollens et acariens"), ("Intradermoréaction", "Venins d’hyménoptères"), ("Patch-test", "Eczéma de contact"))))
C(Carte("allg-l-pr10", "186-09", "maladies", "Allergie croisée pollen-aliments", "truefalse", 3,
    "Syndrome oral pollen-aliments : vrai ou faux ?",
    ["Évaluer"],
    ["Bouleau", "Fruits"],
    "Algorithme",
    "Allergie alimentaire par réactivité croisée avec les pollens (bouleau, protéines de la famille PR-10) : syndrome oral (prurit, œdème des lèvres) aux fruits crus (pomme, noisette). Les réactions sont en général bénignes ; diagnostic par prick-test aux aliments frais ; éviction des aliments crus, cuisson tolérée ; adrénaline si réaction systémique.",
    EAACI, saisie=vrai_faux("V Prick-test aux aliments frais | Prick-test aux extraits commerciaux suffisant", "V Réactions en général bénignes | Réactions en général anaphylactiques", "V Aliments cuits souvent tolérés | Aliments cuits plus allergisants")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("allg-a-hs1", "186-01", "mecanismes", "Hypersensibilité allergique ou non", "match", 3,
    "Réaction et mécanisme : appariez.",
    ["Appariement"],
    ["Immunologique", "Pharmacologique"],
    "Mécanismes",
    "L’hypersensibilité regroupe les symptômes reproductibles déclenchés par une exposition à une dose tolérée par les sujets normaux. Allergique immédiate : IgE (anaphylaxie). Allergique retardée : lymphocytes T (toxidermies retardées). Non allergique : histaminolibération directe par les opiacés ou les produits de contraste, intolérance aux AINS par inhibition de la cyclooxygénase.",
    ALLER, saisie=appariement(("Anaphylaxie aux bêtalactamines", "IgE"), ("Toxidermie retardée", "Lymphocytes T"), ("Urticaire aux opiacés", "Histaminolibération directe"), ("Intolérance aux AINS", "Inhibition de la cyclooxygénase"))))
C(Carte("allg-a-hs2", "186-01", "mecanismes", "Définition de l’hypersensibilité", "unique", 3,
    "Hypersensibilité : définition ?",
    ["Symptômes reproductibles à dose tolérée"],
    ["Exposition", "Sujet normal"],
    "Définition",
    "L’hypersensibilité regroupe les symptômes reproductibles déclenchés par une exposition à un stimulus défini, à une dose tolérée par les sujets normaux ; elle est allergique (immunologique) ou non allergique.",
    ALLER, saisie=unique("+Symptômes reproductibles à dose tolérée", "Toxicité dose-dépendante", "Effet secondaire attendu", "Surdosage")))
C(Carte("allg-a-ven1", "186-05", "mecanismes", "Venins d’hyménoptères", "truefalse", 3,
    "Allergie aux venins d’hyménoptères : vrai ou faux ?",
    ["Évaluer"],
    ["Abeille", "Guêpe"],
    "Mécanisme",
    "Les venins contiennent des allergènes (phospholipase A2 de l’abeille, antigène 5 des guêpes) qui induisent une sensibilisation IgE ; la réaction allergique implique mastocytes et basophiles. Des piqûres très nombreuses donnent une réaction toxique, même sans allergie.",
    ALLER, saisie=vrai_faux("V Phospholipase A2 de l’abeille | Antigène 5 de l’abeille", "V Piqûres multiples : réaction toxique possible | Piqûres multiples : réaction IgE obligée", "V Sensibilisation IgE | Sensibilisation IgA")))
C(Carte("allg-a-ven2", "186-05", "mecanismes", "Réaction toxique ou allergique", "unique", 3,
    "Dizaines de piqûres de guêpes sans antécédent allergique : mécanisme ?",
    ["Réaction toxique"],
    ["Venin", "Dose"],
    "Mécanisme",
    "Des piqûres très nombreuses (envenimation massive) entraînent une réaction toxique (rhabdomyolyse, hémolyse), indépendante d’une sensibilisation IgE.",
    ALLER, saisie=unique("+Réaction toxique", "Anaphylaxie IgE", "Maladie sérique", "Réaction retardée T")))
C(Carte("allg-a-ali1", "186-03", "sante-publique", "Allergie alimentaire : épidémiologie", "truefalse", 3,
    "Allergie alimentaire : vrai ou faux ?",
    ["Évaluer"],
    ["Prévalence", "Gravité"],
    "Épidémiologie",
    "Prévalence en augmentation : environ 4 à 8 % des enfants, 2 à 4 % des adultes. Les décès sont rares mais l’alimentation est la première cause d’anaphylaxie chez l’enfant. Facteurs de risque de forme grave : asthme mal contrôlé, adolescence, arachide et fruits à coque, retard à l’adrénaline.",
    ALLER, saisie=vrai_faux("V 1re cause d’anaphylaxie de l’enfant | Cause rare d’anaphylaxie de l’enfant", "V Asthme mal contrôlé aggravant | Asthme protecteur", "V Prévalence en augmentation | Prévalence en baisse")))
C(Carte("allg-a-ali2", "186-03", "complications", "Allergie alimentaire grave", "multiple", 3,
    "Anaphylaxie alimentaire : facteurs de gravité ?",
    ["Asthme mal contrôlé", "Retard à l’adrénaline", "Adolescence"],
    ["Décès", "Arachide"],
    "Gravité",
    "Facteurs de risque de forme grave : asthme mal contrôlé, retard à l’adrénaline, adolescence, arachide et fruits à coque, effort, alcool, bêtabloquants.",
    ALLER, saisie=multiple("+Asthme mal contrôlé", "+Retard à l’adrénaline", "+Adolescence", "Allergie au pollen de bouleau isolée", "Eczéma guéri")))
C(Carte("allg-a-med1", "186-04", "sante-publique", "Allergie médicamenteuse : épidémiologie", "truefalse", 3,
    "Allergie médicamenteuse : vrai ou faux ?",
    ["Évaluer"],
    ["Étiquette", "Bilan"],
    "Épidémiologie",
    "Moins de 10 à 20 % des allergies aux bêtalactamines déclarées sont confirmées après bilan allergologique ; une étiquette d’allergie non vérifiée conduit à des traitements de seconde ligne. Anaphylaxie peranesthésique : curares, antibiotiques en anesthésie, latex ; produits de contraste iodés.",
    ALLER, saisie=vrai_faux("V Minorité confirmée après bilan | Majorité confirmée après bilan", "V Étiquette non vérifiée délétère | Étiquette non vérifiée sans conséquence", "V Curares en anesthésie | Curares hors cause")))
C(Carte("allg-a-med2", "186-04", "medicaments", "Anaphylaxie peranesthésique", "multiple", 3,
    "Anaphylaxie peranesthésique : causes principales ?",
    ["Curares", "Antibiotiques", "Latex"],
    ["Bloc", "Bilan"],
    "Causes",
    "Les curares, les antibiotiques (céfazoline) et le latex sont les principales causes d’anaphylaxie peranesthésique ; bilan allergologique 4 à 6 semaines après.",
    ALLER, saisie=multiple("+Curares", "+Antibiotiques", "+Latex", "Oxygène", "Sérum physiologique")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("allg-c-cja1", "186-16", "medicaments", "Conjonctivite allergique de l’enfant", "truefalse", 3,
    "Conjonctivite allergique de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Collyre", "Pédiatrie"],
    "Traitement",
    "Éviction allergénique, lavages, antihistaminiques et antidégranulants locaux (traitement de fond en saison), immunothérapie allergénique dans les formes invalidantes ; corticoïdes locaux évités (risque d’herpès, glaucome) ; kératoconjonctivite vernale et atopique relèvent d’un suivi ophtalmologique ; une baisse d’acuité doit faire chercher autre chose.",
    ALLER, saisie=vrai_faux("V Antidégranulants en saison | Antidégranulants en une prise unique annuelle", "V Corticoïdes locaux évités | Corticoïdes locaux en première intention", "V Baisse d’acuité : autre diagnostic | Baisse d’acuité : typique")))
C(Carte("allg-c-cja2", "186-16", "maladies", "Kératoconjonctivite vernale", "unique", 4,
    "Garçon, conjonctivite allergique printanière avec papilles géantes : diagnostic ?",
    ["Kératoconjonctivite vernale"],
    ["Pédiatrie", "Saison"],
    "Forme sévère",
    "La kératoconjonctivite vernale (garçon prépubère, printemps, papilles géantes, atteinte cornéenne) et la kératoconjonctivite atopique relèvent d’un suivi ophtalmologique.",
    OPHTA, saisie=unique("+Kératoconjonctivite vernale", "Conjonctivite bactérienne aiguë", "Uvéite antérieure", "Kératite herpétique")))
C(Carte("allg-c-cja3", "186-16", "medicaments", "Immunothérapie allergénique", "unique", 3,
    "Conjonctivite allergique invalidante malgré le traitement : option ?",
    ["Immunothérapie allergénique"],
    ["Désensibilisation", "Pollen"],
    "Option",
    "L’immunothérapie allergénique est proposée dans les formes invalidantes malgré le traitement symptomatique, après identification de l’allergène.",
    EAACI, saisie=unique("+Immunothérapie allergénique", "Corticoïdes oraux au long cours", "Antibiotique local", "Chirurgie")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("allg-p-ali1", "186-07", "germes", "Allergènes alimentaires", "multiple", 3,
    "Allergie alimentaire IgE-dépendante : aliments pourvoyeurs d’anaphylaxie ?",
    ["Arachide", "Noix de cajou", "Pistache", "Noisette"],
    ["Aliments", "Anaphylaxie"],
    "Allergènes",
    "Chez le jeune enfant : lait de vache, œuf, arachide ; chez l’enfant plus grand et l’adulte : fruits à coque (noix de cajou, noisette, pistache), poissons, crustacés, fruits (syndrome oral par allergie croisée pollens), pourvoyeurs d’anaphylaxie pour l’arachide et les fruits à coque.",
    ALLER, saisie=multiple("+Arachide", "+Noix de cajou", "+Pistache", "+Noisette", "Riz blanc", "Huile d’olive")))
C(Carte("allg-p-ali2", "186-07", "signes", "Syndrome oral", "unique", 3,
    "Prurit buccal en croquant une pomme chez un allergique au bouleau : nom ?",
    ["Syndrome oral"],
    ["Aliments", "Pollens"],
    "Allergie croisée",
    "Le syndrome oral (prurit, œdème labial et oropharyngé) traduit une allergie croisée pollen-aliment (bouleau-pomme), protéines thermolabiles.",
    ALLER, saisie=unique("+Syndrome oral", "Choc anaphylactique", "Œdème de Quincke héréditaire", "Intolérance au lactose")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("allg-q2-dia1", "186-06", "biologie", "Allergie respiratoire : démarche", "order", 3,
    "Allergie respiratoire : ordonnez la démarche diagnostique.",
    ["Ordre"],
    ["Allergène", "Démarche"],
    "Démarche",
    "L’interrogatoire précise la chronologie (saisonnière : graminées en mai-juin ; amélioration en vacances), puis prick-tests (en l’absence de contre-indication : antihistaminiques, dermatose étendue), puis IgE spécifiques si discordance ou faux négatifs, test de provocation en dernier recours. Interpréter selon la concordance clinique.",
    EAACI, saisie=ordre("Interrogatoire", "Prick-tests", "IgE spécifiques si discordance", "Test de provocation")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("allg-r2-mul1", "186-19", "biologie", "Test IgE multiallergénique", "truefalse", 3,
    "Test de dépistage IgE multiallergénique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Allergie", "Dépistage"],
    "Phadiatop",
    "Le test multiallergénique aux aéroallergènes (type Phadiatop) dépiste une atopie respiratoire ; résultat qualitatif, il ne remplace pas le bilan allergologique (tests cutanés). Le test aux trophallergènes est peu performant. Les IgE totales n’ont pas d’intérêt diagnostique.",
    ALLER, saisie=vrai_faux("V Résultat qualitatif | Résultat identifiant l’allergène", "V Ne remplace pas les prick-tests | Remplace les prick-tests", "V Trophallergènes : peu performant | Trophallergènes : test de référence")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("allg-s2-pai1", "186-14", "prises-en-charge", "Allergie alimentaire : éducation", "truefalse", 3,
    "Éducation thérapeutique dans l’allergie alimentaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["École", "Enfant"],
    "PAI",
    "Le PAI (projet d’accueil individualisé) organise l’accueil à l’école ; trousse d’urgence avec adrénaline auto-injectable (indication : antécédent d’anaphylaxie, asthme associé, réaction avec de très faibles quantités, arachide, éloignement des soins) ; apprendre au patient, à la famille et aux enseignants à reconnaître l’anaphylaxie, à injecter à la face antérolatérale de la cuisse ; une 2e dose est parfois nécessaire après 5 à 15 min ; vérifier la date de péremption.",
    EAACI, saisie=vrai_faux("V 2e dose possible après 5-15 min | Une dose non renouvelable", "V PAI pour l’accueil à l’école | PAI réservé à la cantine privée", "V Faibles quantités réactogènes : stylo | Faibles quantités : stylo inutile")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("allg-z2-age1", "186-07", "maladies", "Allergènes alimentaires selon l’âge", "match", 2,
    "Associer chaque âge à son allergène alimentaire principal.",
    ["Appariement"],
    ["Aliment", "IgE"],
    "Âge",
    "Chez le jeune enfant : lait de vache, œuf ; chez l’enfant plus grand : arachide, fruits à coque ; chez l’adulte : fruits et légumes par allergie croisée avec les pollens (bouleau-pomme, protéines thermolabiles), crustacés. 14 allergènes à étiquetage obligatoire dans l’Union européenne.",
    ALLER, saisie=appariement(("Nourrisson", "Lait de vache"), ("Enfant d’âge scolaire", "Arachide"), ("Adulte pollinosique", "Fruits crus"))))
C(Carte("allg-z2-cnj1", "186-16", "prises-en-charge", "Conjonctivite allergique de l’enfant", "truefalse", 2,
    "Kératoconjonctivite vernale et corticoïdes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Prurit"],
    "Pédiatrie",
    "Spécificité pédiatrique : la kératoconjonctivite vernale (garçon, papilles géantes) et la kératoconjonctivite atopique relèvent d’un suivi ophtalmologique ; collyres antihistaminiques ou antidégranulants en traitement de fond en saison ; corticoïdes locaux seulement par l’ophtalmologiste (risque d’herpès, glaucome) ; immunothérapie après identification de l’allergène.",
    OPHTA, saisie=vrai_faux("V Vernale : suivi ophtalmologique | Vernale : suivi pédiatrique seul", "V Corticoïde local : risque d’herpès | Corticoïde local : sans risque", "V Immunothérapie après identification | Immunothérapie sans identification")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("allg-c3-vac1", "186-06", "signes", "Allergie : interrogatoire", "multiple", 2,
    "Allergie respiratoire : arguments d’interrogatoire ?",
    ["Amélioration en vacances", "Rythme saisonnier", "Symptômes au contact d’un animal"],
    ["Rhinite", "Interrogatoire"],
    "Arguments",
    "Diagnostic d’une allergie respiratoire : l’interrogatoire précise la chronologie (saisonnière : pollens, graminées en mai-juin ; perannuelle : acariens, animaux), l’amélioration en vacances ou loin du domicile, l’exposition professionnelle ; puis prick-tests (arrêt préalable des antihistaminiques, pas de dermatose étendue), IgE spécifiques si discordance.",
    ALLER, saisie=multiple("+Amélioration en vacances", "+Rythme saisonnier", "+Symptômes au contact d’un animal", "Fièvre élevée à chaque crise", "Symptômes identiques toute l’année quel que soit le lieu")))
C(Carte("allg-c3-prk1", "186-06", "biologie", "Prick-tests : limites", "multiple", 3,
    "Prick-tests : causes de faux négatifs ou de non-réalisation ?",
    ["Antihistaminiques", "Dermatose étendue", "Dermocorticoïde sur la zone"],
    ["Peau", "Test"],
    "Limites",
    "Prick-tests : réalisés en l’absence de contre-indication ; faux négatifs sous antihistaminiques (arrêt préalable de 5-7 jours), corticoïdes locaux sur la zone ; non réalisables en cas de dermatose étendue ou de dermographisme ; une positivité traduit une sensibilisation, à confronter à la clinique.",
    EAACI, saisie=multiple("+Antihistaminiques", "+Dermatose étendue", "+Dermocorticoïde sur la zone", "Prise de paracétamol", "Rhinite saisonnière en cours")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("allg-d3-pai1", "186-14", "prises-en-charge", "Adrénaline auto-injectable", "truefalse", 2,
    "Adrénaline auto-injectable (allergie alimentaire) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Allergie", "Urgence"],
    "Adrénaline",
    "Éducation thérapeutique dans l’allergie alimentaire : éviction de l’allergène (lecture des étiquettes), plan d’action écrit, projet d’accueil individualisé (PAI) à l’école ; adrénaline auto-injectable (antécédent d’anaphylaxie, asthme associé, arachide ou fruits à coque) : injection IM à la face antérolatérale de la cuisse, à travers les vêtements si besoin, deux stylos portés en permanence, appel du 15 après injection.",
    ALLER, saisie=vrai_faux("V Injection intramusculaire | Injection sous-cutanée", "V Face antérolatérale de la cuisse | Région deltoïdienne", "F Appel du 15 inutile | Appel du 15 après injection")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("allg-e3-arac1", "186-08", "biologie", "Allergie alimentaire : tests", "multiple", 2,
    "Suspicion d’allergie alimentaire IgE : explorations ?",
    ["Prick-tests", "IgE spécifiques", "Test de provocation orale hospitalier"],
    ["Aliment", "Allergie"],
    "Explorations",
    "Allergie alimentaire IgE-médiée : anamnèse, prick-tests cutanés, IgE spécifiques (dont recombinants : Ara h 2 pour l’arachide, prédictif de réaction sévère), test de provocation orale en milieu hospitalier (référence) ; puis éviction, trousse d’urgence avec adrénaline auto-injectable, PAI, éducation.",
    EAACI, saisie=multiple("+Prick-tests", "+IgE spécifiques", "+Test de provocation orale hospitalier", "IgG4 alimentaires", "Test de dégranulation des basophiles en première intention")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("allg-f3-lait1", "186-07", "maladies", "Allergie au lait : formes", "match", 3,
    "Forme d’allergie au lait de vache et caractéristique : appariez.",
    ["Appariement"],
    ["Nourrisson", "Lait"],
    "Formes",
    "Allergènes alimentaires IgE-dépendants : lait de vache et œuf (nourrisson), arachide, fruits à coque (enfant), fruits et légumes croisés avec les pollens (syndrome oral), crustacés et poissons (adulte) ; allergie au lait : IgE-médiée (urticaire, vomissements immédiats, anaphylaxie) ou non IgE-médiée (entéropathie, SEIPA : vomissements répétés 1 à 4 h après, rectocolite hémorragique du nourrisson).",
    EAACI, saisie=appariement(("Urticaire dans les minutes après le biberon", "Allergie IgE-médiée"), ("Vomissements incoercibles 2 h après", "Entérocolite induite par les protéines alimentaires"), ("Rectorragies d’un nourrisson en bon état", "Rectocolite allergique"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("allg-m3-all1", "186-07", "etiologies", "Allergie alimentaire : allergènes", "multiple", 2,
    "Allergènes alimentaires dont l’étiquetage est imposé en Europe ?",
    ["Moutarde", "Mollusques", "Lupin"],
    ["Aliment", "Allergie"],
    "Allergènes",
    "La réglementation européenne impose l’étiquetage de 14 allergènes majeurs dans les aliments préemballés : céréales contenant du gluten, crustacés, mollusques, œufs, poissons, arachide, soja, lait, fruits à coque, céleri, moutarde, sésame, lupin, sulfites ; allergies croisées : bouleau-pomme (rosacées), latex-fruits ; syndrome d’entérocolite : vomissements répétés 1 à 4 h après.",
    EAACI, saisie=multiple("+Moutarde", "+Mollusques", "+Lupin", "Fraise", "Tomate")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("allg-o3-ali1", "186-07", "etiologies", "Allergie alimentaire : allergènes", "match", 2,
    "Associer chaque allergène alimentaire à sa particularité",
    ["Appariement"],
    ["Aliment", "IgE"],
    "Réglementation",
    "Allergènes principaux : lait de vache et œuf chez le nourrisson (guérison fréquente), arachide et fruits à coque (persistance, anaphylaxie sévère), poissons, crustacés, céréales contenant du gluten, sésame ; allergie croisée pollen-aliment (bouleau-pomme : syndrome oral) ; SEIPA (vomissements répétés 1 à 4 h après, non IgE) ; la réglementation européenne impose l’étiquetage de 14 allergènes majeurs dans les aliments préemballés et en restauration.",
    ALLER, saisie=appariement(("Prurit buccal en croquant une pomme crue", "Allergie croisée au bouleau"), ("Anaphylaxie persistante à l’âge adulte", "Arachide"), ("Allergie du nourrisson souvent guérie à 3 ans", "Lait de vache"), ("Étiquetage obligatoire", "14 allergènes"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("allg-u3-hym1", "186-02", "sante-publique", "Hyménoptères : réaction systémique", "unique", 2,
    "Réactions systémiques aux piqûres d’hyménoptères en population générale : fréquence ?",
    ["Quelques %"],
    ["Venin", "Allergie"],
    "Fréquence",
    "Épidémiologie des allergies aux venins : réactions locales étendues fréquentes ; réactions systémiques chez quelques % de la population générale (davantage chez les apiculteurs) ; décès rares (quelques dizaines par an en France), souvent sous-estimés ; désensibilisation très efficace.",
    ALLER, saisie=unique("+Quelques %", "Plus de 50 %", "Exceptionnelle (< 1 sur 1 million)", "Environ 30 %")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-186-01", "186-11", "etiologies", "Allergènes", "unique", 5,
    "Conjonctivite et rhinite chaque printemps : quel pollen en avril ?",
    ["Bouleau"],
    ["Arbres", "Nord et Est"],
    "Étiologie",
    "Bouleau en mars-avril, graminées en mai-juillet, ambroisie en août-septembre.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Bouleau", "Ambroisie", "Graminées", "Armoise")))
C(Carte("v70-186-02", "186-15", "signes", "Conjonctivite allergique", "unique", 5,
    "Conjonctive palpébrale d’une conjonctivite allergique : aspect ?",
    ["Papilles"],
    ["Face interne de la paupière", "Chémosis"],
    "Sémiologie",
    "Papilles sous-tarsales, chémosis, sécrétions claires.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Papilles", "Ulcère", "Pus", "Fausses membranes")))
C(Carte("v70-186-03", "186-15", "medicaments", "Conjonctivite allergique", "unique", 5,
    "Conjonctivite allergique : traitement local ?",
    ["Collyre antihistaminique"],
    ["Lavage au sérum", "Sans conservateur"],
    "Repère",
    "Éviction, lavages, collyre anti-H1 ou stabilisateur mastocytaire ; pas de corticoïde sans ophtalmologiste.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Collyre antihistaminique", "Collyre corticoïde au long cours", "Atropine", "Anesthésique local")))
C(Carte("v70-186-04", "186-17", "sante-publique", "Allergie alimentaire", "unique", 5,
    "Trois allergènes alimentaires majeurs du jeune enfant ?",
    ["Lait, œuf, arachide"],
    ["Guérison fréquente pour les deux premiers", "Avant 3 ans"],
    "Nutrition",
    "Lait et œuf guérissent souvent avant 6 ans, l’arachide persiste.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+Lait, œuf, arachide", "Blé, riz, pomme", "Fraise, tomate, miel", "Porc, thé, sucre")))
C(Carte("v70-186-05", "186-18", "sante-publique", "Allergie respiratoire", "unique", 5,
    "Rhinite allergique : fréquence dans la population française ?",
    ["Environ 25 %"],
    ["Sous-diagnostiquée", "Facteur de risque d’asthme"],
    "Proportion",
    "Un Français sur quatre environ ; 80 % des asthmatiques ont une rhinite.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Environ 25 %", "Environ 1 %", "Environ 5 %", "Environ 80 %")))
C(Carte("v70-186-06", "186-19", "biologie", "Tests allergiques", "unique", 5,
    "Dépistage multiallergénique négatif : que rend-il peu probable ?",
    ["Atopie"],
    ["Test qualitatif", "Aéroallergènes courants"],
    "Biologie",
    "Un test négatif rend une allergie respiratoire peu probable (VPN élevée).",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Atopie", "Intolérance", "Toux tabagique", "Rhinite virale")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-186-07", "186-11", "mecanismes", "Allergie", "unique", 4,
    "Allergie au pollen de bouleau : quel fruit provoque des démangeaisons de bouche ?",
    ["Pomme"],
    ["Réaction croisée", "Syndrome oral"],
    "Mécanisme",
    "Bouleau-pomme : protéines PR-10.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Pomme", "Banane", "Raisin", "Orange")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-186-08", "186-10", "signes", "Allergie aux hyménoptères", "unique", 4,
    "Piqûre avec dard resté dans la peau : quel insecte ?",
    ["Abeille"],
    ["Une seule piqûre possible", "Retrait rapide"],
    "Sémiologie",
    "Identifier l’insecte oriente le venin à tester et à désensibiliser.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+Abeille", "Guêpe", "Frelon", "Bourdon")))
C(Carte("v70-186-09", "186-10", "biologie", "Allergie aux hyménoptères", "unique", 6,
    "Anaphylaxie à une piqûre de guêpe : quand faire les tests cutanés ?",
    ["4 à 6 semaines après"],
    ["Période réfractaire", "IgE spécifiques"],
    "Délai",
    "Trop tôt, les mastocytes vidés donnent des faux négatifs.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+4 à 6 semaines après", "Le jour même", "3 jours après", "5 ans après")))
C(Carte("v70-186-10", "186-10", "medicaments", "Allergie aux hyménoptères", "unique", 6,
    "Désensibilisation au venin d’hyménoptère : quelle efficacité ?",
    ["≈ 95 %"],
    ["Traitement de 3 à 5 ans", "Trousse d’adrénaline"],
    "Traitement",
    "La plus efficace des immunothérapies ; indiquée après toute réaction générale grave.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+≈ 95 %", "≈ 10 %", "≈ 30 %", "≈ 50 %")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-186-11", "186-09", "medicaments", "Allergie alimentaire", "unique", 7,
    "Allergie sévère à l’arachide : quel objet garder toujours sur soi ?",
    ["Stylo d’adrénaline"],
    ["Deux exemplaires", "Avant l’appel du 15"],
    "Traitement",
    "PAI à l’école.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Stylo d’adrénaline", "Corticoïde en crème", "Bronchodilatateur seul", "Charbon")))
C(Carte("v70-186-12", "186-15", "signes", "Conjonctivite allergique", "unique", 7,
    "Enfant, photophobie, pavés géants de la paupière : quelle forme ?",
    ["Vernale"],
    ["Garçon avant 10 ans", "Atteinte possible de la cornée"],
    "Sémiologie",
    "La cornée peut être atteinte.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Vernale", "Virale", "À chlamydia", "Gonococcique")))
C(Carte("v70-186-13", "186-19", "biologie", "Dépistage allergologique", "unique", 7,
    "IgE totales élevées seules : que prouvent-elles ?",
    ["Rien de précis"],
    ["Parasitose, tabac, atopie", "Peu utile"],
    "Biologie",
    "Les IgE spécifiques orientent bien mieux.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Rien de précis", "Une allergie au lait", "Un cancer", "Une infection virale")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-186-14", "186-12", "biologie", "Allergie", "unique", 7,
    "Dépistage multiallergénique négatif, symptômes typiques : quelle suite ?",
    ["Prick-tests"],
    ["Allergène absent du mélange", "Interrogatoire d’abord"],
    "Biologie",
    "Un test négatif n’exclut pas une allergie rare.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Prick-tests", "Dosage du complément", "Éosinophiles urinaires", "Tests de provocation à domicile")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-186-15", "186-11", "mecanismes", "Allergie", "unique", 7,
    "Allergie au latex : quel fruit peut déclencher une réaction croisée ?",
    ["Banane"],
    ["Avocat, kiwi, châtaigne", "Soignants"],
    "Mécanisme",
    "Prévoir un bloc opératoire sans latex.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Banane", "Pomme", "Fraise", "Raisin")))
C(Carte("v70-186-16", "186-19", "biologie", "Allergie", "unique", 6,
    "Suspicion d’allergie chez un eczémateux aux lésions étendues : quel test sanguin ?",
    ["IgE spécifiques"],
    ["Prick-tests impossibles", "Antihistaminiques non gênants"],
    "Exploration",
    "Un résultat positif ne vaut que s’il concorde avec la clinique.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+IgE spécifiques", "IgG4 alimentaires", "Complément C3", "Histamine urinaire")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-186-17", "186-11", "etiologies", "Allergie", "unique", 7,
    "Pic d’asthme aux urgences un soir d’orage : quel allergène ?",
    ["Pollen de graminées"],
    ["Grains fragmentés par l’humidité", "Juin"],
    "Étiologie",
    "« Asthme d’orage ».",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Pollen de graminées", "Acarien", "Blatte", "Poils de chat")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-186-18", "186-10", "medicaments", "Allergie aux venins", "unique", 7,
    "Désensibilisation au venin : combien d’années au minimum ?",
    ["3 à 5 ans"],
    ["Injections mensuelles", "Milieu hospitalier au début"],
    "Durée",
    "À vie si mastocytose.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+3 à 5 ans", "15 jours", "1 mois", "3 mois")))
C(Carte("v70-186-19", "186-10", "biologie", "Allergie aux venins", "unique", 7,
    "Choc à une piqûre d’hyménoptère : quel dosage de base garder ?",
    ["Tryptase"],
    ["Mastocytose", "À distance de 24 h"],
    "Biologie",
    "> 20 µg/L : explorer.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+Tryptase", "Histamine urinaire", "Éosinophiles", "IgE totales seules")))
C(Carte("v70-186-20", "186-13", "signes", "Tests cutanés", "unique", 7,
    "Prick-test : quel diamètre de papule est positif ?",
    ["≥ 3 mm"],
    ["Par rapport au témoin négatif", "Lecture à 15 min"],
    "Seuil",
    "Témoin : histamine.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+≥ 3 mm", "≥ 0,5 mm", "≥ 20 mm", "≥ 50 mm")))
C(Carte("v70-186-21", "186-13", "signes", "Tests cutanés", "unique", 7,
    "Patch-test : à quels temps le lire ?",
    ["48 et 72 heures"],
    ["Eczéma de contact", "Occlusion deux jours"],
    "Durée",
    "Relecture à J7 pour corticoïdes.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+48 et 72 heures", "15 et 20 minutes", "2 et 6 heures", "3 et 4 semaines")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-186-22", "186-03", "sante-publique", "Allergie alimentaire", "unique", 7,
    "Allergie au lait de vache : à quel âge guérit la plupart des enfants ?",
    ["Avant 3 à 5 ans"],
    ["Arachide : persistante", "Réintroduction encadrée"],
    "Repère",
    "IgE en baisse : bon signe.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Avant 3 à 5 ans", "Avant 3 mois", "Après 18 ans", "Jamais")))
C(Carte("v70-186-23", "186-04", "sante-publique", "Hypersensibilités", "unique", 7,
    "Choc allergique en anesthésie : quels produits en tête ?",
    ["Curares"],
    ["Suxaméthonium, rocuronium", "Tryptase"],
    "Santé publique",
    "Puis antibiotiques.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Curares", "Morphiniques", "Propofol", "Gaz halogénés")))
C(Carte("v70-186-24", "186-05", "medicaments", "Allergie aux venins", "unique", 7,
    "Choc à une piqûre de guêpe : quel traitement de fond ?",
    ["Désensibilisation au venin"],
    ["Efficacité > 90 %", "5 ans environ"],
    "Repère",
    "Plus trousse d’adrénaline.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Désensibilisation au venin", "Antihistaminique à vie", "Corticoïde au long cours", "Éviction seule")))
C(Carte("v71-186-01", "186-12", "biologie", "Tests multiallergéniques", "unique", 7,
    "Test multiallergénique positif : quel dosage demander ensuite ?",
    ["IgE spécifiques unitaires"],
    ["Allergène à identifier", "Interrogatoire"],
    "Dosage",
    "Le test de dépistage dit « oui » ou « non », sans nommer l’allergène. Les prick-tests sont l’autre voie.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+IgE spécifiques unitaires", "IgE totales", "IgA sériques", "Tryptase")))
C(Carte("v71-186-02", "186-11", "etiologies", "Allergène du lit", "unique", 2,
    "Quel allergène de poussière vit dans les matelas ?",
    ["Acariens"],
    ["Matelas, humidité", "Housses"],
    "Allergène",
    "Chaleur et humidité les favorisent. Laver à 60 °C les tue.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Acariens", "Pollen de graminées", "Venin de guêpe", "Latex")))
C(Carte("v71-186-03", "186-11", "etiologies", "Pollen d’arbre", "unique", 5,
    "Nez qui coule en avril dans l’est de la France : quel arbre ?",
    ["Bouleau"],
    ["Pomme, noisette", "Printemps"],
    "Arbre",
    "Le cyprès pollinise dès janvier dans le sud, l’olivier en mai et juin.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Bouleau", "Cyprès", "Olivier", "Chêne vert")))
C(Carte("v71-186-04", "186-11", "etiologies", "Bouche qui pique", "unique", 5,
    "Quel fruit partage un allergène avec le pollen de bouleau ?",
    ["Pomme"],
    ["Bouleau", "Cuite, elle est tolérée"],
    "Fruit",
    "La protéine PR-10 est détruite par la cuisson. Le syndrome oral est le plus souvent bénin.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Pomme", "Citron", "Raisin", "Fraise")))
C(Carte("v71-186-05", "186-11", "etiologies", "Latex et fruits", "unique", 6,
    "Quel fruit exotique croise avec le latex ?",
    ["Banane"],
    ["Avocat, kiwi, châtaigne", "Réaction croisée"],
    "Fruit",
    "Le bloc opératoire doit être sans latex. L’avocat et le kiwi sont aussi en cause.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Banane", "Pomme", "Poire", "Cerise")))
C(Carte("v71-186-06", "186-11", "etiologies", "Orage et asthme", "unique", 7,
    "Melbourne, 2016 : des milliers d’asthmes un soir d’orage. Quel pollen ?",
    ["Graminées"],
    ["Grains éclatés par l’humidité", "Juin"],
    "Pollen",
    "L’eau fait éclater les grains en particules assez fines pour atteindre les bronches.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Graminées", "Bouleau", "Cyprès", "Ambroisie")))
C(Carte("v71-186-07", "186-12", "biologie", "Test de débrouillage", "unique", 5,
    "À quoi sert un test sanguin d’IgE mêlant plusieurs allergènes ?",
    ["Dépister une sensibilisation"],
    ["Réponse oui ou non", "Médecin traitant"],
    "Rôle",
    "Une sensibilisation n’est pas une allergie : il faut des symptômes concordants.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Dépister une sensibilisation", "Doser la gravité", "Décider l’adrénaline", "Suivre la désensibilisation")))
C(Carte("v71-186-08", "186-12", "biologie", "Test cutané", "unique", 4,
    "Quel test d’allergie se lit sur l’avant-bras en quinze minutes ?",
    ["Prick-tests"],
    ["Papule d’au moins 3 mm", "Antihistaminiques arrêtés"],
    "Test",
    "On les fait en première intention, avec un témoin positif et un témoin négatif.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Prick-tests", "Patch-tests", "Intradermoréaction à la tuberculine", "Dosage des IgG")))
C(Carte("v71-186-09", "186-12", "biologie", "Allergène par allergène", "unique", 6,
    "Quel dosage sanguin identifie l’allergène précis ?",
    ["IgE spécifiques unitaires"],
    ["Après un mélange positif", "Orienté par l’histoire"],
    "Dosage",
    "On les choisit selon l’interrogatoire, sans multiplier les dosages.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+IgE spécifiques unitaires", "IgE totales", "Éosinophiles", "IgG4")))
C(Carte("v71-186-10", "186-19", "biologie", "IgE et preuve", "unique", 5,
    "Quelle information tirer d’IgE totales à 400 sans autre signe ?",
    ["Rien de précis"],
    ["Parasitose, atopie, tabac", "Peu utile"],
    "Valeur",
    "On leur préfère un test multiallergénique ou des IgE spécifiques.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Rien de précis", "Une allergie alimentaire", "Un asthme grave", "Une vascularite")))
C(Carte("v71-186-11", "186-19", "biologie", "Test en une prise", "unique", 4,
    "Quel test sanguin de ville dépiste une allergie respiratoire ?",
    ["IgE multiallergénique"],
    ["Positif ou négatif", "Phadiatop"],
    "Test",
    "Positif, il conduit aux tests cutanés chez l’allergologue.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+IgE multiallergénique", "IgE totales", "IgG4", "Histamine")))
C(Carte("v71-186-12", "186-19", "biologie", "Peau trop malade", "unique", 5,
    "Quel test remplace les prick-tests quand la peau est couverte d’eczéma ?",
    ["IgE spécifiques"],
    ["Prise de sang", "Antihistaminique permis"],
    "Test",
    "Elles se choisissent d’après l’interrogatoire.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+IgE spécifiques", "IgE totales", "Patch-tests du dos", "Biopsie de peau")))
C(Carte("v71-186-13", "186-19", "biologie", "Allergique ou pas ?", "unique", 3,
    "À quoi sert un Phadiatop ?",
    ["Dépister une sensibilisation"],
    ["Réponse positive ou négative", "Pas de liste d’allergènes"],
    "Usage",
    "Un test positif ne prouve pas la maladie allergique.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Dépister une sensibilisation", "Mesurer la gravité d’un asthme", "Prédire le risque d’anaphylaxie", "Choisir la dose d’antihistaminique")))
C(Carte("v71-186-14", "186-19", "biologie", "Un test qui rassure", "unique", 4,
    "Phadiatop négatif chez l’enfant siffleur : quel terrain devient improbable ?",
    ["Atopie"],
    ["IgE spécifiques absentes", "Bonne valeur prédictive négative"],
    "Terrain",
    "Un asthme non allergique reste possible.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Atopie", "Asthme viral", "Mucoviscidose", "Reflux gastro-œsophagien")))
C(Carte("v71-186-15", "186-16", "signes", "Il se frotte les yeux", "unique", 1,
    "Rhinite de printemps et yeux rouges : quel signe distingue l’allergie d’une infection ?",
    ["Prurit oculaire"],
    ["Bilatéral", "Larmoiement clair"],
    "Signe",
    "Sans lui, le diagnostic doit être revu.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Prurit oculaire", "Sécrétions jaunes", "Baisse d’acuité", "Douleur profonde")))
C(Carte("v71-186-16", "186-16", "sante-publique", "Un collyre surveillé", "unique", 1,
    "Dexaméthasone en gouttes pour un œil allergique : qui doit la prescrire ?",
    ["L’ophtalmologiste"],
    ["Glaucome, cataracte, herpès", "Lampe à fente"],
    "Prescripteur",
    "Il écarte un herpès avant.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+L’ophtalmologiste", "Le pharmacien", "L’opticien", "L’infirmier scolaire")))
C(Carte("v71-186-17", "186-16", "medicaments", "Bloquer la cellule avant", "unique", 2,
    "Cromoglycate en gouttes avant la saison : par quelle action prévient-il ?",
    ["Antidégranulant mastocytaire"],
    ["Usage préventif", "Sans corticoïde"],
    "Classe",
    "Il agit s’il est mis avant l’exposition.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Antidégranulant mastocytaire", "Antihistaminique H2", "Vasoconstricteur", "Anti-IgE")))
C(Carte("v71-186-18", "186-16", "maladies", "Des pavés sous la paupière", "unique", 2,
    "Garçon de huit ans, papilles en pavés, photophobie chaque été : quel diagnostic ?",
    ["Kératoconjonctivite vernale"],
    ["Climat chaud", "Ulcère de cornée"],
    "Diagnostic",
    "Un ulcère de cornée peut en découler.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Kératoconjonctivite vernale", "Trachome", "Conjonctivite à adénovirus", "Orgelet")))
C(Carte("v71-186-19", "186-16", "medicaments", "Rééduquer le système immunitaire", "unique", 2,
    "Conjonctivite aux graminées malgré antihistaminique et collyres : quel traitement de fond ?",
    ["Immunothérapie allergénique"],
    ["Tolérance au long cours", "Voie sublinguale"],
    "Traitement",
    "Elle dure au moins trois ans.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Immunothérapie allergénique", "Corticoïde oral continu", "Antibiotique local", "Chirurgie du canal lacrymal")))
C(Carte("v71-186-20", "186-15", "maladies", "Le printemps dans les yeux", "unique", 1,
    "Prurit oculaire bilatéral saisonnier et rhinite : quelle maladie de l’œil ?",
    ["Conjonctivite allergique"],
    ["Papilles", "Pollens"],
    "Maladie",
    "Les pollens en sont la cause la plus courante.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Conjonctivite allergique", "Kératite herpétique", "Uvéite antérieure", "Glaucome aigu")))
C(Carte("v71-186-21", "186-15", "signes", "Un signe qui n’en fait pas partie", "unique", 1,
    "Rougeur oculaire banale en apparence : quel symptôme impose l’ophtalmologue ?",
    ["Baisse d’acuité visuelle"],
    ["Cornée ou uvée", "Avis urgent"],
    "Alerte",
    "La cornée ou l’uvée sont alors suspectes.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Baisse d’acuité visuelle", "Prurit", "Larmoiement clair", "Paupières collées")))
C(Carte("v71-186-22", "186-15", "signes", "Un relief sous la paupière", "unique", 2,
    "Paupière retournée d’un allergique : quel relief voit-on ?",
    ["Papilles"],
    ["Aspect velouté", "Follicules : virus"],
    "Relief",
    "Les follicules orientent plutôt vers un virus.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Papilles", "Follicules", "Fausses membranes", "Verrues")))
C(Carte("v71-186-23", "186-15", "medicaments", "Une goutte contre le prurit", "unique", 1,
    "Yeux allergiques aux graminées : quel traitement local soulage ?",
    ["Collyre antihistaminique"],
    ["Lavage au sérum", "Sans conservateur"],
    "Traitement",
    "On le choisit sans conservateur.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Collyre antihistaminique", "Collyre antibiotique", "Collyre corticoïde au long cours", "Collyre anesthésique")))
C(Carte("v71-186-24", "186-15", "maladies", "Des pavés sous la paupière", "unique", 3,
    "Garçon de 8 ans, atteinte sévère du tarse chaque été : quelle kératoconjonctivite ?",
    ["Vernale"],
    ["Climat chaud", "Risque pour la cornée"],
    "Forme",
    "Elle touche surtout le garçon avant la puberté.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Conjonctivites allergiques", "https://www.sfo-online.fr"), saisie=unique("+Vernale", "Virale", "Bactérienne", "Sèche")))
C(Carte("v71-186-25", "186-05", "mecanismes", "Trop de venin d’un coup", "unique", 2,
    "Cent dards après la chute d’un nid, vomissements, hémolyse : quel mécanisme ?",
    ["Réaction toxique"],
    ["Dose de venin", "Rhabdomyolyse, insuffisance rénale"],
    "Mécanisme",
    "La quantité de venin suffit.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Réaction toxique", "Anaphylaxie à IgE", "Hypersensibilité retardée", "Crise d’angoisse")))
C(Carte("v71-186-26", "186-05", "medicaments", "Apprivoiser le venin", "unique", 2,
    "Collapsus après une seule guêpe, IgE spécifiques positives : que proposer pour plusieurs années ?",
    ["Désensibilisation au venin"],
    ["Trois à cinq ans", "Deux stylos d’adrénaline en attendant"],
    "Traitement",
    "Elle dure trois à cinq ans.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Désensibilisation au venin", "Antihistaminique à vie", "Corticoïde chaque été", "Vaccin antitétanique répété")))
C(Carte("v71-186-27", "186-03", "sante-publique", "Une allergie qui passe", "unique", 1,
    "Nourrisson allergique aux protéines du lait : quand peut-on espérer la guérison ?",
    ["Avant 3 à 5 ans"],
    ["Réintroduction en milieu hospitalier", "Taux d’IgE en baisse"],
    "Âge",
    "On réintroduit sous surveillance.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Avant 3 à 5 ans", "Après 18 ans", "Vers 12 ans", "Vers 30 ans")))
C(Carte("v71-186-28", "186-10", "etiologies", "Il reste dans la peau", "unique", 1,
    "Aiguillon barbelé laissé sur place : quel hyménoptère a piqué ?",
    ["Abeille"],
    ["Retirer sans presser le sac", "Venin sans phospholipase A1"],
    "Insecte",
    "On retire le dard en grattant, sans le pincer.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+Abeille", "Guêpe", "Frelon", "Fourmi rouge")))
C(Carte("v71-186-29", "186-10", "biologie", "Laisser les anticorps revenir", "unique", 3,
    "Période réfractaire, IgE spécifiques : quel délai pour les tests cutanés ?",
    ["4 à 6 semaines après"],
    ["Période réfractaire", "IgE spécifiques"],
    "Délai",
    "Trop tôt, les tests peuvent être faussement négatifs.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+4 à 6 semaines après", "Le lendemain", "3 à 4 jours après", "2 ans après")))
C(Carte("v71-186-30", "186-10", "sante-publique", "Presque tous protégés", "unique", 2,
    "Immunothérapie au venin de guêpe : quel taux de protection espérer ?",
    ["≈ 95 %"],
    ["Meilleur résultat de l’allergologie", "Réservée aux réactions générales"],
    "Taux",
    "C’est la désensibilisation la plus efficace.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+≈ 95 %", "≈ 10 %", "≈ 35 %", "≈ 50 %")))
C(Carte("v71-186-31", "186-10", "medicaments", "Un rendez-vous par mois, longtemps", "unique", 2,
    "Immunothérapie au venin : pendant combien de temps la poursuivre ?",
    ["3 à 5 ans"],
    ["Doses d’entretien mensuelles", "Plus longue en cas de mastocytose"],
    "Durée",
    "Elle peut être prolongée à vie en cas de mastocytose.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+3 à 5 ans", "3 à 5 jours", "2 à 3 mois", "15 à 20 ans")))
C(Carte("v71-186-32", "186-10", "biologie", "Un mastocyte trop nombreux ?", "unique", 3,
    "Après un choc à une guêpe, quel dosage de repos dépiste une mastocytose ?",
    ["Tryptase"],
    ["Au moins 24 heures après", "Plus de 20 µg/L"],
    "Dosage",
    "Un taux de base élevé alourdit le pronostic.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+Tryptase", "Histamine urinaire", "IgG4", "Bradykinine")))
C(Carte("v71-186-33", "186-07", "mecanismes", "La pomme et le bouleau", "unique", 1,
    "Pollinose et lèvres qui piquent avec une noisette : quel mécanisme ?",
    ["Allergie croisée pollens-aliments"],
    ["Protéines PR-10", "Cuit, il est toléré"],
    "Mécanisme",
    "Les symptômes sont pires pendant la saison des pollens.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Allergie croisée pollens-aliments", "Intolérance enzymatique", "Toxi-infection", "Histamine libérée directement")))
C(Carte("v71-186-34", "186-07", "sante-publique", "La liste du règlement", "unique", 1,
    "Arachide, lait, œuf, gluten, écrits en gras : combien en tout ?",
    ["14"],
    ["Arachide, lait, œuf, gluten", "Écrits en gras"],
    "Nombre",
    "Les restaurants doivent aussi les signaler par écrit.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+14", "3", "7", "30")))
C(Carte("v71-186-35", "186-07", "signes", "Seulement la bouche", "unique", 1,
    "Lèvres et palais qui démangent dix minutes après un kiwi cru : quel nom ?",
    ["Syndrome oral"],
    ["Pas de signe général", "Fruits crus"],
    "Nom",
    "Une extension à la peau ou aux bronches change tout : c’est une anaphylaxie.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Syndrome oral", "Syndrome de Lyell", "Œsophagite à éosinophiles", "Dermite périorale")))
C(Carte("v71-186-36", "186-11", "sante-publique", "La salle de bain humide", "unique", 1,
    "Environnement et allergie : quel allergène aime la literie humide ?",
    ["Les acariens"],
    ["Rhinite du réveil", "Housses"],
    "Allergène",
    "Laver à 60 °C et aérer réduisent l’exposition.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Les acariens", "Les pollens de graminées", "Le latex", "La farine")))
C(Carte("v71-186-37", "186-11", "sante-publique", "Fin août, dans le Rhône", "unique", 2,
    "Asthme de fin d’été en vallée du Rhône : quel allergène ?",
    ["L’ambroisie"],
    ["Août à octobre", "Terrains en friche"],
    "Allergène",
    "Des arrêtés imposent son arrachage.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+L’ambroisie", "Le bouleau", "Le cyprès", "Les acariens")))
C(Carte("v71-186-38", "186-11", "sante-publique", "Le gant du soignant", "unique", 1,
    "Allergie professionnelle des soignants : quel allergène ?",
    ["Le latex"],
    ["Gants", "Kiwi, banane"],
    "Allergène",
    "Les blocs opératoires utilisent désormais des gants sans cette matière.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Le latex", "La farine", "Les persulfates", "Les isocyanates")))
C(Carte("v71-186-39", "186-12", "biologie", "Une liste de couleurs, et après ?", "unique", 2,
    "Tests IgE multiallergéniques : que ne remplacent-ils pas ?",
    ["Le bilan allergologique"],
    ["Interrogatoire", "Prick-tests"],
    "Limite",
    "Ils orientent, mais une sensibilisation peut rester muette.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Le bilan allergologique", "La prise de sang", "Le carnet de vaccination", "Le bilan lipidique")))
C(Carte("v71-186-40", "186-06", "biologie", "La goutte et la papule", "unique", 6,
    "Diagnostic d’allergie respiratoire : que faut-il en plus d’un prick-test positif ?",
    ["Une histoire clinique concordante"],
    ["Sensibilisation", "Avril"],
    "Condition",
    "Les antihistaminiques s’arrêtent quelques jours avant.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Une histoire clinique concordante", "Une éosinophilie sanguine", "Un second prélèvement", "Une radiographie normale")))
C(Carte("v71-186-41", "186-09", "prises-en-charge", "Deux dans la poche", "unique", 6,
    "Trousse d’urgence d’un allergique ayant déjà fait un choc : quel contenu essentiel ?",
    ["Un stylo d’adrénaline"],
    ["PAI", "Face externe de cuisse"],
    "Contenu",
    "Il est conseillé d’avoir deux dispositifs.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Un stylo d’adrénaline", "Un collyre antiallergique", "Un sirop de corticoïde seul", "Un spray nasal décongestionnant")))
C(Carte("v71-186-42", "186-06", "biologie", "Une peau qui réagit pour rien", "unique", 6,
    "Prick-test positif au bouleau sans aucun symptôme : que manque-t-il pour parler d’allergie ?",
    ["Une histoire clinique concordante"],
    ["Sensibilisation", "Exposition"],
    "Élément manquant",
    "La sensibilisation seule ne se traite pas.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Une histoire clinique concordante", "Une biopsie nasale", "Une éosinophilie sanguine", "Un test de l’effort")))
C(Carte("v71-186-43", "186-06", "medicaments", "La peau rendue muette", "unique", 6,
    "Quels médicaments faut-il arrêter avant des prick-tests ?",
    ["Les antihistaminiques"],
    ["Trois à sept jours", "Témoin positif absent"],
    "Médicaments",
    "Le témoin à l’histamine vérifie leur élimination.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Les antihistaminiques", "Les antihypertenseurs", "Les statines", "Les contraceptifs")))
C(Carte("v71-186-44", "186-14", "sante-publique", "Un stylo dans la classe", "unique", 6,
    "Adrénaline laissée à l’école : quel document l’autorise ?",
    ["Projet d’accueil individualisé"],
    ["Demandé par la famille", "Signé avec le médecin scolaire"],
    "Document",
    "Il précise les symptômes et les gestes à faire.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+Projet d’accueil individualisé", "Certificat d’aptitude sportive", "Carnet de correspondance", "Dossier médical partagé")))
C(Carte("v71-186-45", "186-06", "biologie", "Un test, puis des questions", "unique", 6,
    "Allergie respiratoire : avec quoi un test cutané positif doit-il concorder ?",
    ["L’histoire clinique"],
    ["Sensibilisation sans maladie", "Saison des symptômes"],
    "Référence",
    "Un test positif seul définit une simple sensibilisation.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+L’histoire clinique", "Le taux d’éosinophiles", "Le dosage d’IgE totales", "La radiographie des sinus")))
C(Carte("v71-186-46", "186-13", "biologie", "Une règle sur l’avant-bras", "unique", 7,
    "Prick-test aux pollens : quelle taille compte, par rapport au témoin négatif ?",
    ["≥ 3 mm"],
    ["Lecture à quinze minutes", "Histamine"],
    "Taille",
    "La papule se mesure, pas la rougeur.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+≥ 3 mm", "≥ 10 mm", "≥ 0,5 mm", "≥ 15 mm")))
C(Carte("v71-186-47", "186-13", "biologie", "Un dos à revoir", "unique", 7,
    "Eczéma de contact : à quels moments relire les tests épicutanés ?",
    ["48 et 72 heures"],
    ["Pastilles retirées", "Hypersensibilité retardée"],
    "Moments",
    "Certains allergènes réagissent encore au septième jour.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+48 et 72 heures", "15 et 30 minutes", "6 et 12 heures", "14 et 21 jours")))
C(Carte("v71-186-48", "186-17", "signes", "Un passé qui compte", "unique", 4,
    "Allergie alimentaire : quel facteur de gravité trouve-t-on dans le passé ?",
    ["Antécédent de réaction sévère"],
    ["Stylos d’adrénaline", "Asthme associé"],
    "Facteur",
    "Un asthme mal contrôlé pèse autant.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+Antécédent de réaction sévère", "Eczéma du nourrisson", "Allaitement prolongé", "Vaccination incomplète")))
C(Carte("v71-186-49", "186-17", "etiologies", "Au goûter de la crèche", "unique", 5,
    "Avant trois ans : quels aliments déclenchent le plus d’allergies ?",
    ["Lait, œuf, arachide"],
    ["Diversification précoce", "Guérison fréquente"],
    "Aliments",
    "L’allergie aux protéines de vache guérit souvent avant trois ans.",
    ("EAACI · Guidelines food allergy 2021 ; venom immunotherapy 2018 ; anaphylaxis 2021", "https://www.eaaci.org"), saisie=unique("+Lait, œuf, arachide", "Riz, poulet, carotte", "Banane, poire, courgette", "Porc, dinde, haricot")))
C(Carte("v71-186-50", "186-18", "sante-publique", "Des mouchoirs au printemps", "unique", 5,
    "Pollens et acariens : quelle part des Français souffre d’une rhinite allergique ?",
    ["Environ 25 %"],
    ["En forte hausse", "Asthme associé"],
    "Fréquence",
    "La maladie est sous-traitée et retentit sur le sommeil.",
    ("Collège des enseignants d’allergologie (CEA/SFA) · Référentiel, item 186", "https://www.lefrancaisdesallergies.fr"), saisie=unique("+Environ 25 %", "Environ 2 %", "Environ 60 %", "Environ 8 %")))
