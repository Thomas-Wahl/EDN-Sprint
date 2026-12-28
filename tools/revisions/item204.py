"""Item 204 · Toux chez l’enfant et chez l’adulte."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEP = ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr")
SPLF = ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019")
ANSM = ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, toux de l’enfant", "https://www.sfpediatrie.com")

LOT = Lot(items=[204], theme={204: "pneumo"}, icone={204: "lungs"}, etiquette={204: "Toux"})
C = LOT.cartes.append

C(Carte("toux-def", "204-01", "signes", "Toux aiguë et chronique", "match", 1,
    "Associe chaque durée de toux à sa qualification.",
    ["Aiguë : moins de 3 semaines ; chronique : plus de 8 semaines chez l’adulte"],
    ["3 semaines", "8 semaines"],
    "Définition",
    "Chez l’adulte : toux aiguë de moins de 3 semaines, subaiguë de 3 à 8 semaines (souvent post-infectieuse), chronique au-delà de 8 semaines. Chez l’enfant, la toux est dite chronique au-delà de 4 semaines (3 à 4 selon les référentiels). La toux est un réflexe de défense, mais une toux chronique est toujours anormale et doit être explorée.",
    CEP, saisie=appariement(("Moins de 3 semaines", "Toux aiguë"), ("3 à 8 semaines chez l’adulte", "Toux subaiguë"), ("Plus de 8 semaines chez l’adulte", "Toux chronique de l’adulte"), ("Plus de 4 semaines chez l’enfant", "Toux chronique de l’enfant"))))
C(Carte("toux-reflexe", "204-02", "mecanismes", "Réflexe de toux", "order", 2,
    "Classe les phases mécaniques d’un effort de toux.",
    ["Inspiration, fermeture glottique, compression, ouverture et expulsion"],
    ["Nerf vague", "Centre bulbaire"],
    "Mécanisme",
    "Arc réflexe : récepteurs de l’épithélium (larynx, trachée, bronches, mais aussi conduit auditif, plèvre, œsophage), voie afférente par le nerf vague, centre de la toux dans le bulbe, voies efférentes (nerf phrénique, nerfs intercostaux, nerfs laryngés). Phases mécaniques : inspiration profonde, fermeture de la glotte, contraction des muscles expiratoires glotte fermée (compression), ouverture brutale de la glotte avec expulsion à haut débit.",
    CEP, saisie=ordre("Inspiration profonde", "Fermeture de la glotte", "Contraction des muscles expiratoires glotte fermée", "Ouverture brutale de la glotte et expulsion")))
C(Carte("toux-gravite", "204-03", "signes", "Signes de gravité d’une toux", "multi", 1,
    "Quels signes de gravité rechercher devant une toux ?",
    ["Détresse respiratoire, hémoptysie, altération de l’état général, apnées du nourrisson"],
    ["Sang", "Coqueluche"],
    "Gravité",
    "Signes de gravité : détresse respiratoire (polypnée, tirage, cyanose, SpO2 basse), hémoptysie, altération de l’état général et amaigrissement (cancer, tuberculose), fièvre persistante, syndrome de pénétration (corps étranger), et chez le nourrisson de moins de 3 mois, quintes asphyxiantes avec apnées, cyanose ou bradycardie (coqueluche maligne), difficultés alimentaires. Une toux sèche nocturne isolée chez un enfant en bon état général n’est pas un signe de gravité.",
    CEP, saisie=multiple("+Hémoptysie", "+Cyanose", "+Amaigrissement", "+Apnées après les quintes chez un nourrisson", "Toux sèche nocturne isolée", "Expectoration matinale du fumeur stable")))
C(Carte("toux-semio", "204-04", "signes", "Sémiologie de la toux", "match", 1,
    "Associe chaque caractéristique de la toux à l’hypothèse qu’elle évoque.",
    ["Quinteuse : coqueluche ; aboyante : laryngite ; décubitus : RGO ou insuffisance cardiaque"],
    ["Horaire", "Timbre"],
    "Sémiologie",
    "On précise : durée, caractère sec ou productif (aspect de l’expectoration), horaire et facteurs déclenchants (effort, froid, décubitus, repas), timbre et signes associés. Toux quinteuse émétisante avec reprise inspiratoire bruyante (chant du coq) : coqueluche. Toux rauque aboyante avec dyspnée inspiratoire : laryngite. Toux au décubitus : RGO, insuffisance cardiaque, écoulement nasal postérieur. Toux à l’effort ou au rire : asthme. Bronchorrhée matinale abondante purulente : dilatation des bronches.",
    CEP, saisie=appariement(("Quintes émétisantes avec chant du coq", "Coqueluche"), ("Toux rauque aboyante", "Laryngite"), ("Bronchorrhée matinale abondante", "Dilatation des bronches"), ("Toux à l’effort et au rire", "Asthme"))))
C(Carte("toux-aigue", "204-05", "etiologies", "Causes de toux aiguë", "multi", 1,
    "Quelles sont les principales causes de toux aiguë ?",
    ["Infections respiratoires, coqueluche, corps étranger, asthme, OAP, embolie"],
    ["Cause la plus fréquente", "Syndrome de pénétration"],
    "Toux aiguë",
    "La toux aiguë est surtout infectieuse (rhinopharyngite, laryngite, bronchite aiguë, bronchiolite, pneumonie, coqueluche). Il faut évoquer aussi : corps étranger inhalé (enfant, syndrome de pénétration), exacerbation d’asthme ou de BPCO, œdème pulmonaire, embolie pulmonaire, pneumothorax, inhalation de toxiques. La prise d’un IEC donne plutôt une toux qui se chronicise.",
    CEP, saisie=multiple("+Bronchite aiguë virale", "+Corps étranger inhalé", "+Coqueluche", "+Œdème aigu pulmonaire", "Dilatation des bronches", "Fibrose pulmonaire idiopathique")))
C(Carte("toux-chronique", "204-06", "etiologies", "Causes de toux chronique de l’adulte", "multi", 1,
    "Adulte non fumeur, radiographie normale, sans IEC : causes principales de toux chronique ?",
    ["Asthme, RGO, rhinosinusite chronique"],
    ["Trois causes", "Radiographie normale"],
    "Toux chronique",
    "Devant une toux chronique de l’adulte, on élimine d’abord un tabagisme (BPCO, cancer), la prise d’un IEC et une anomalie radiologique. À radiographie normale chez un non-fumeur sans IEC, trois causes dominent, souvent associées : asthme (toux équivalent d’asthme), reflux gastro-œsophagien, syndrome de toux d’origine des voies aériennes supérieures (rhinosinusite chronique, écoulement nasal postérieur). Autres : coqueluche, bronchite à éosinophiles, toux hypersensible. Le cancer bronchique s’évoque surtout chez le fumeur ou en cas de modification d’une toux ancienne.",
    SPLF, saisie=multiple("+Asthme", "+Reflux gastro-œsophagien", "+Rhinosinusite chronique", "Insuffisance mitrale", "Hypothyroïdie")))
C(Carte("toux-chronique-enfant", "204-06", "etiologies", "Toux chronique de l’enfant", "multi", 2,
    "Quelles causes évoquer devant une toux chronique de l’enfant ?",
    ["Asthme, coqueluche, corps étranger, mucoviscidose, dilatation des bronches"],
    ["Toux productive", "Syndrome de pénétration"],
    "Enfant",
    "Toux chronique de l’enfant : asthme, toux post-infectieuse et coqueluche, corps étranger méconnu (début brutal, syndrome de pénétration oublié), bronchite bactérienne persistante (toux humide), mucoviscidose (test de la sueur), dilatation des bronches, déficit immunitaire, dyskinésie ciliaire primitive, RGO, tabagisme passif. Une toux productive chronique de l’enfant n’est jamais banale. La toux psychogène est un diagnostic d’élimination.",
    PED, saisie=multiple("+Asthme", "+Corps étranger méconnu", "+Mucoviscidose", "+Coqueluche", "+Exposition au tabagisme passif", "Otite séromuqueuse")))
C(Carte("toux-rx", "204-07", "imagerie", "Radiographie d’un corps étranger", "single", 2,
    "Enfant, syndrome de pénétration : signe radiologique évocateur en expiration ?",
    ["Piégeage aérien unilatéral"],
    ["Radiographie en expiration", "Médiastin"],
    "Radiographie",
    "Un corps étranger bronchique est rarement radio-opaque. Le cliché en inspiration et en expiration montre un piégeage aérien du côté obstrué (hyperclarté unilatérale qui ne se vide pas, déviation du médiastin vers le côté sain en expiration) ou une atélectasie. Une radiographie normale n’élimine pas le diagnostic : devant un syndrome de pénétration, l’endoscopie bronchique (bronchoscopie rigide) s’impose. Autres clichés caractéristiques en cas de toux : opacité systématisée avec bronchogramme aérien (pneumonie), opacité hilaire (cancer), syndrome interstitiel, cardiomégalie avec œdème.",
    PED, saisie=unique("+Piégeage aérien unilatéral", "Pneumothorax bilatéral", "Épanchement pleural bilatéral", "Cardiomégalie")))
C(Carte("toux-rx-examples", "204-07", "imagerie", "Radiographies caractéristiques", "match", 2,
    "Associe chaque image radiographique au diagnostic évoqué.",
    ["Bronchogramme aérien : pneumonie ; lignes de Kerley : œdème ; opacité hilaire : cancer"],
    ["Bronchogramme", "Kerley"],
    "Radiographie",
    "Opacité alvéolaire systématisée avec bronchogramme aérien : pneumonie franche lobaire. Opacités alvéolaires bilatérales péri-hilaires, lignes de Kerley et cardiomégalie : œdème pulmonaire cardiogénique. Opacité hilaire unilatérale ou atélectasie chez un fumeur : cancer bronchique. Hyperclarté unilatérale en expiration : corps étranger. Opacités excavées des sommets : tuberculose.",
    CEP, saisie=appariement(("Opacité systématisée avec bronchogramme aérien", "Pneumonie"), ("Lignes de Kerley et cardiomégalie", "Œdème pulmonaire"), ("Opacité hilaire chez un fumeur", "Cancer bronchique"), ("Opacités excavées des sommets", "Tuberculose"))))
C(Carte("toux-imagerie", "204-08", "imagerie", "Indications de l’imagerie", "truefalse", 2,
    "Imagerie devant une toux : vrai ou faux ?",
    ["Radiographie pour toute toux chronique, pas pour une bronchite simple"],
    ["Toux chronique", "Scanner en 2e intention"],
    "Indications",
    "Une radiographie thoracique est indiquée devant toute toux chronique, et devant une toux aiguë avec signes de gravité, fièvre persistante, signes en foyer, terrain fragile ou suspicion de corps étranger. Elle n’est pas indiquée pour une bronchite aiguë simple de l’adulte sain. Le scanner thoracique vient en seconde intention : radiographie anormale, suspicion de dilatation des bronches, de pneumopathie interstitielle ou de cancer malgré une radiographie normale chez un fumeur.",
    CEP, saisie=vrai_faux("V Toute toux chronique justifie une radiographie thoracique | Une toux chronique ne justifie jamais de radiographie", "V Le scanner vient après une radiographie anormale ou une forte suspicion | Le scanner est fait en première intention devant une toux", "V Une suspicion de corps étranger justifie une radiographie | Une suspicion de corps étranger ne justifie pas de radiographie", "F Une bronchite aiguë simple de l’adulte sain justifie une radiographie | Une bronchite aiguë simple de l’adulte sain ne justifie pas de radiographie", "F Une radiographie normale élimine un corps étranger | Une radiographie normale n’élimine pas un corps étranger")))
C(Carte("toux-symptomatique", "204-09", "medicaments", "Traitement symptomatique de la toux", "truefalse", 1,
    "Traitement symptomatique de la toux : vrai ou faux ?",
    ["Antitussif seulement pour une toux sèche gênante, brièvement"],
    ["Toux productive", "Codéine"],
    "Traitement symptomatique",
    "Le traitement de la toux est d’abord étiologique. Un antitussif ne se discute que pour une toux sèche, gênante (insomnie), sur une courte durée ; il est contre-indiqué dans la toux productive (risque d’encombrement), l’insuffisance respiratoire et l’asthme. La codéine est contre-indiquée avant 12 ans et pendant l’allaitement ; les antitussifs opioïdes, antihistaminiques et les mucolytiques sont contre-indiqués avant 2 ans. Le miel peut soulager l’enfant de plus de 1 an.",
    ANSM, saisie=vrai_faux("V Un antitussif est contre-indiqué dans la toux productive | Un antitussif est recommandé dans la toux productive", "V La codéine est contre-indiquée avant 12 ans | La codéine est autorisée dès 2 ans", "V Les mucolytiques sont contre-indiqués avant 2 ans | Les mucolytiques sont recommandés avant 2 ans", "F Un antitussif est indiqué dans la toux de l’asthmatique | Un antitussif est déconseillé dans la toux de l’asthmatique", "F Le traitement symptomatique remplace la recherche de la cause | Le traitement symptomatique ne remplace pas la recherche de la cause")))
C(Carte("toux-ancien", "204-09", "medicaments", "Ancienne règle ou règle actuelle ?", "sort", 2,
    "Toux de l’enfant : ancienne règle ou règle actuelle ?",
    ["Ancienne : mucolytiques du nourrisson ; actuelle : contre-indiqués avant 2 ans"],
    ["ANSM 2010", "ANSM 2013"],
    "Évolution des règles",
    "Ancienne pratique : mucolytiques et fluidifiants chez le nourrisson, sirops à la codéine chez l’enfant, kinésithérapie respiratoire systématique de la bronchiolite. Règles actuelles : mucolytiques, mucofluidifiants et hélicidine contre-indiqués avant 2 ans (ANSM 2010, risque d’encombrement), codéine contre-indiquée avant 12 ans (ANSM 2013, dépression respiratoire chez les métaboliseurs ultrarapides), kinésithérapie respiratoire non recommandée dans la bronchiolite (HAS 2019).",
    ANSM, saisie=tri("Ancienne règle", "Règle actuelle", a=["Mucolytique chez un nourrisson de 1 an", "Sirop codéiné chez un enfant de 8 ans", "Kinésithérapie systématique de la bronchiolite"], b=["Mucolytiques contre-indiqués avant 2 ans", "Codéine contre-indiquée avant 12 ans", "Désobstruction nasale de la bronchiolite"])))
C(Carte("toux-etiologique", "204-10", "prises-en-charge", "Traitement étiologique de la toux", "match", 2,
    "Associe chaque cause de toux chronique à sa prise en charge.",
    ["IEC : arrêt ; asthme : corticoïde inhalé ; tabac : sevrage"],
    ["IEC", "Test thérapeutique"],
    "Prise en charge étiologique",
    "Toux sous IEC : arrêt et remplacement par un ARA2 ; la toux disparaît en 1 à 4 semaines (parfois jusqu’à 3 mois). Asthme : corticoïde inhalé, avec efficacité attendue en quelques semaines. Rhinosinusite chronique : lavages de nez et corticoïde nasal. RGO avec symptômes typiques : IPP 8 semaines. Tabac : sevrage, qui améliore la toux de la BPCO. Coqueluche : macrolide surtout pour limiter la contagion.",
    SPLF, saisie=appariement(("Toux sous IEC", "Remplacer par un ARA2"), ("Toux équivalent d’asthme", "Corticoïde inhalé"), ("Rhinosinusite chronique", "Corticoïde nasal et lavages"), ("Toux du fumeur", "Sevrage tabagique"))))
C(Carte("toux-iec", "204-10", "medicaments", "Toux sous IEC", "single", 2,
    "Toux sèche chronique sous IEC : conduite ?",
    ["Remplacer l’IEC par un ARA2"],
    ["Bradykinine", "Délai"],
    "Toux iatrogène",
    "Les IEC provoquent une toux sèche chez 5 à 20 % des patients, par accumulation de bradykinine, sans lien avec la dose et parfois des mois après l’introduction. La conduite est d’arrêter l’IEC et de le remplacer par un ARA2 (qui n’entraîne pas de toux) ; la disparition de la toux en quelques semaines confirme le diagnostic.",
    SPLF, saisie=unique("+Remplacer l’IEC par un ARA2", "Ajouter un antitussif", "Diminuer la dose d’IEC", "Ajouter un corticoïde inhalé")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "toux-def": "edn-204-duree",
    "toux-reflexe": "edn-204-vague",
    "toux-gravite": "edn-204-saturation",
    "toux-semio": "edn-204-productive",
    "toux-aigue": "edn-204-inhalation",
    "toux-chronique": "edn-204-iec",
    "toux-imagerie": "edn-204-radio",
    "toux-symptomatique": "edn-204-productive-soins",
    "toux-etiologique": "edn-204-asthme"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("toux-v-grav", "204-03", "signes", "Gravité d’une toux", "truefalse", 6,
    "Signes de gravité devant une toux : vrai ou faux ?",
    ["Détresse, hémoptysie, altération générale"],
    ["Respiration", "Sang", "Poids"],
    "Alarme",
    "Signes de gravité devant une toux : détresse respiratoire, hémoptysie, altération de l’état général, fièvre prolongée, dysphonie persistante, terrain (tabac, immunodépression), syncope de toux, quintes asphyxiantes chez le nourrisson (coqueluche).",
    CEP, saisie=vrai_faux("V Une hémoptysie est un signe d’alarme | Une hémoptysie est un signe rassurant",
                          "V Une perte de poids impose un bilan | Une perte de poids est sans intérêt",
                          "F Une quinte asphyxiante du nourrisson est banale | Une quinte asphyxiante du nourrisson est grave")))
C(Carte("toux-v-quinte", "204-04", "signes", "Sémiologie de la toux", "single", 6,
    "Toux en quintes avec reprise inspiratoire bruyante, nocturne, depuis 3 semaines ?",
    ["Coqueluche"],
    ["Chant du coq", "Bordetella", "Contage"],
    "Quinteuse",
    "Sémiologie : toux quinteuse avec reprise inspiratoire (coqueluche), aboyante (laryngite), productive (bronchite, DDB), sèche nocturne (asthme), au décubitus (reflux, insuffisance cardiaque), aux repas (fausses routes), brutale avec syndrome de pénétration (corps étranger).",
    CEP, saisie=unique("+Coqueluche", "Asthme", "Reflux gastro-œsophagien", "Laryngite")))
C(Carte("toux-v-ce", "204-05", "etiologies", "Causes de toux aiguë", "single", 6,
    "Jeune enfant, toux brutale après un accès de suffocation en jouant : diagnostic ?",
    ["Corps étranger inhalé"],
    ["Pénétration", "Bronchoscopie", "Cacahuète"],
    "Syndrome de pénétration",
    "Principales causes de toux aiguë : infections respiratoires (rhinopharyngite, bronchite, pneumonie), coqueluche, corps étranger (enfant, syndrome de pénétration : bronchoscopie), asthme, OAP, embolie pulmonaire, médicaments (IEC).",
    PED, saisie=unique("+Corps étranger inhalé", "Bronchiolite aiguë virale", "Laryngite sous-glottique", "Asthme")))
C(Carte("toux-w-grav", "204-03", "signes", "Signes de gravité", "single", 6,
    "Toux : signe de gravité respiratoire ?",
    ["Cyanose"],
    ["Hypoxémie", "Détresse", "Lèvres"],
    "Retentissement",
    "Signes de gravité devant une toux : détresse respiratoire (polypnée, tirage, cyanose), hémoptysie, altération de l’état général, fièvre élevée persistante, syndrome de pénétration chez l’enfant, et chez le fumeur une toux modifiée.",
    CEP, saisie=unique("+Cyanose", "Toux sèche", "Toux nocturne", "Rhinorrhée claire associée")))
C(Carte("toux-w-semio", "204-04", "signes", "Sémiologie de la toux", "single", 6,
    "Toux productive matinale chez un fumeur : signification ?",
    ["Bronchite chronique"],
    ["Expectoration", "Matin", "Tabac"],
    "Orientation",
    "Sémiologie : sèche ou productive, horaire (nocturne : asthme, RGO, insuffisance cardiaque ; matinale productive : bronchite chronique), facteurs déclenchants (décubitus, effort, repas), signes associés (fièvre, dyspnée, hémoptysie, pyrosis).",
    CEP, saisie=unique("+Bronchite chronique", "Asthme", "Reflux gastro-œsophagien", "Rhinosinusite chronique avec écoulement postérieur")))
C(Carte("toux-w-aig", "204-05", "etiologies", "Toux aiguë", "single", 6,
    "Toux aiguë de l’adulte : cause la plus fréquente ?",
    ["Infection virale des voies aériennes"],
    ["Rhinopharyngite", "Bronchite", "Évolution spontanée"],
    "Cause habituelle",
    "Toux aiguë (< 3 semaines) : infections virales des voies aériennes (rhinopharyngite, bronchite aiguë) de loin les plus fréquentes ; plus rarement pneumonie, coqueluche, corps étranger, embolie pulmonaire, insuffisance cardiaque.",
    CEP, saisie=unique("+Infection virale des voies aériennes", "Cancer bronchique", "Tuberculose", "Pneumonie bactérienne communautaire à pneumocoque")))
C(Carte("toux-w-def", "204-01", "seuils", "Définition", "single", 6,
    "Toux chronique de l’enfant : durée qui la définit ?",
    ["> 4 semaines"],
    ["Pédiatrie", "Persistance", "Seuil"],
    "Seuil pédiatrique",
    "Toux aiguë : < 3 semaines chez l’adulte. Toux chronique : > 8 semaines chez l’adulte, > 4 semaines chez l’enfant (entre les deux : subaiguë, souvent post-infectieuse).",
    PED, saisie=unique("+> 4 semaines", "> 1 semaine", "> 6 mois", "Plus de huit semaines comme chez l’adulte")))
C(Carte("toux-w-ttt", "204-09", "medicaments", "Traitement symptomatique", "single", 6,
    "Mucolytiques et mucofluidifiants : âge en dessous duquel ils sont contre-indiqués ?",
    ["2 ans"],
    ["Nourrisson", "Encombrement", "ANSM"],
    "Contre-indication pédiatrique",
    "Mucolytiques et mucofluidifiants contre-indiqués avant 2 ans (aggravation de l’encombrement). Antitussifs : seulement pour une toux sèche gênante, pas dans la toux productive ; codéine contre-indiquée avant 12 ans.",
    ANSM, saisie=unique("+2 ans", "6 mois", "12 ans", "Pas de limite d’âge pour ces produits")))
C(Carte("toux-w-chron", "204-06", "etiologies", "Toux chronique", "single", 6,
    "Toux chronique, radiographie normale, non fumeur : cause fréquente ?",
    ["Reflux gastro-œsophagien"],
    ["Pyrosis", "Décubitus", "Repas"],
    "Cause fréquente",
    "Toux chronique avec radiographie normale chez le non-fumeur sans IEC : syndrome d’écoulement nasal postérieur (rhinosinusite), asthme (toux équivalent d’asthme), reflux gastro-œsophagien. Enfant : asthme, infections récidivantes, corps étranger, mucoviscidose.",
    SPLF, saisie=unique("+Reflux gastro-œsophagien", "Cancer bronchique", "Tuberculose", "Pneumopathie interstitielle diffuse")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("toux-z-vas", "204-06", "maladies", "Rhinorrhée postérieure", "single", 5,
    "Toux chronique, raclements de gorge, sensation d’écoulement pharyngé : cause ?",
    ["Rhinorrhée postérieure"],
    ["Rhinosinusite", "Pharynx", "Voies aériennes supérieures"],
    "Origine haute",
    "Le syndrome de toux d’origine des voies aériennes supérieures (écoulement nasal postérieur, rhinosinusite chronique) est, avec l’asthme et le RGO, l’une des trois causes dominantes de toux chronique à radiographie normale chez le non-fumeur sans IEC.",
    CEP, saisie=unique("+Rhinorrhée postérieure", "Reflux gastro-œsophagien acide", "Asthme à forme de toux isolée", "Toux induite par un IEC")))
C(Carte("toux-z-prod", "204-06", "maladies", "Toux productive de l’enfant", "single", 5,
    "Enfant, toux grasse quotidienne depuis 2 mois : diagnostics à évoquer ?",
    ["Mucoviscidose ou DDB"],
    ["Sueur", "Expectoration", "Bronchorrhée"],
    "Toux grasse",
    "Une toux productive chronique de l’enfant n’est jamais banale : rechercher une suppuration bronchique (mucoviscidose par test de la sueur, dilatation des bronches, déficit immunitaire, dyskinésie ciliaire, corps étranger).",
    PED, saisie=unique("+Mucoviscidose ou DDB", "Toux psychogène de l’enfant scolarisé", "Asthme d’effort pur sans expectoration", "Toux post-virale banale à surveiller")))
C(Carte("toux-z-elim", "204-06", "maladies", "Démarche devant une toux chronique", "truefalse", 5,
    "Toux chronique de l’adulte : vrai ou faux ?",
    ["Éliminer tabac et IEC d’abord"],
    ["Radiographie", "Élimination", "Psychogène"],
    "Démarche",
    "Devant une toux chronique : on élimine d’abord un tabagisme et un IEC, on fait une radiographie thoracique ; à radiographie normale, trois causes dominent (asthme, RGO, écoulement nasal postérieur). La toux psychogène est un diagnostic d’élimination.",
    CEP, saisie=vrai_faux("V On recherche d’abord un tabagisme et un IEC | On recherche d’abord une toux psychogène",
                          "V La toux psychogène est un diagnostic d’élimination | La toux psychogène se pose dès la première consultation",
                          "V Une radiographie thoracique est faite d’emblée | La radiographie thoracique est réservée aux toux de plus d’un an")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("toux-u-grav1", "204-03", "signes", "Gravité d’une toux", "multi", 5,
    "Toux : signes de gravité ?",
    ["SpO2 basse", "Fièvre élevée persistante", "Hémoptysie", "Toux modifiée chez un fumeur"],
    ["Oxygène", "Infection", "Sang", "Tabac"],
    "Gravité",
    "Signes de gravité d’une toux : détresse respiratoire, SpO2 basse, fièvre élevée persistante, hémoptysie, altération de l’état général, chez le fumeur une toux modifiée, chez l’enfant un syndrome de pénétration, chez le nourrisson de moins de 3 mois (coqueluche, apnées).",
    CEP, saisie=multiple("+SpO2 basse", "+Fièvre élevée persistante", "Toux grasse banale", "+Toux modifiée chez un fumeur", "Toux sèche post-virale de 10 jours", "Rhinorrhée claire")))
C(Carte("toux-u-grav2", "204-03", "signes", "Toux du nourrisson", "single", 5,
    "Nourrisson de 6 semaines, quintes de toux avec apnées : orientation ?",
    ["Hospitalisation"],
    ["Coqueluche", "Âge", "Apnées"],
    "Terrain",
    "Une toux en quintes chez le nourrisson de moins de 3 mois fait craindre une coqueluche grave (apnées, cyanose, bradycardie) : hospitalisation.",
    PED, saisie=unique("+Hospitalisation", "Sirop antitussif à domicile", "Mucolytique et surveillance", "Consultation dans 15 jours")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("toux-g-rx1", "204-07", "imagerie", "Radiographie : épanchement", "single", 5,
    "Radiographie : opacité déclive à limite supérieure concave en haut et en dedans : diagnostic ?",
    ["Épanchement pleural liquidien"],
    ["Ligne de Damoiseau", "Déclive"],
    "Radiographie",
    "Radiographie thoracique : bronchogramme aérien (pneumonie), lignes de Kerley (œdème interstitiel), opacité déclive à limite concave (épanchement pleural), hyperclarté sans trame (pneumothorax), piégeage expiratoire unilatéral (corps étranger).",
    CEP, saisie=unique("+Épanchement pleural liquidien", "Pneumopathie lobaire", "Atélectasie lobaire", "Pneumothorax partiel apical droit")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("toux-f-sem1", "204-04", "etiologies", "Toux : écoulement postérieur", "single", 6,
    "Toux chronique avec raclements de gorge et sensation d’écoulement dans le pharynx : cause ?",
    ["Rhinorrhée postérieure"],
    ["Rhinosinusien", "Pharynx"],
    "Sémiologie",
    "Sémiologie de la toux : ancienneté, horaire, quinteuse (coqueluche), aboyante (laryngite), positionnelle (RGO, insuffisance cardiaque), brutale avec syndrome de pénétration (corps étranger), raclements (écoulement nasal postérieur), aspect de l’expectoration.",
    CEP, saisie=unique("+Rhinorrhée postérieure", "Coqueluche", "Asthme", "Bronchectasies")))
C(Carte("toux-f-aig1", "204-05", "medicaments", "Toux sous IEC", "single", 5,
    "Toux sèche persistante apparue sous ramipril : évolution habituelle ?",
    ["Se chronicise tant que le traitement continue"],
    ["Bradykinine", "Iatrogénie"],
    "Médicament",
    "Toux aiguë : infections virales surtout, coqueluche, corps étranger (syndrome de pénétration), asthme, OAP, embolie, inhalation de toxiques ; la toux des IEC (bradykinine) tend à se chroniciser et disparaît en quelques semaines après l’arrêt (relais par un ARA2).",
    ANSM, saisie=unique("+Se chronicise tant que le traitement continue", "Disparaît en 48 h", "S’aggrave en asthme", "Évolue vers la fibrose")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("toux-d-def1", "204-01", "signes", "Toux : durée", "single", 4,
    "Toux chronique de l’adulte : durée minimale ?",
    ["8 semaines"],
    ["Persistante", "Exploration"],
    "Seuil",
    "La toux est un réflexe de défense des voies aériennes. Toux aiguë : < 3 semaines, souvent infectieuse ; subaiguë : 3 à 8 semaines, souvent post-infectieuse ; chronique : > 8 semaines chez l’adulte (> 4 semaines chez l’enfant), elle doit être explorée (radiographie thoracique, EFR).",
    SPLF, saisie=unique("+8 semaines", "3 jours", "1 semaine", "1 an")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("toux-m-etio1", "204-10", "medicaments", "Toux sous IEC", "single", 5,
    "Toux sèche sous IEC : fréquence ?",
    ["5 à 20 %"],
    ["Bradykinine", "Arrêt"],
    "Fréquence",
    "Les IEC provoquent une toux sèche chez 5 à 20 % des patients ; après arrêt (relais ARA2), la toux disparaît en 1 à 4 semaines, ce qui confirme le diagnostic.",
    ANSM, saisie=unique("+5 à 20 %", "Moins de 0,1 %", "50 à 70 %", "Plus de 90 %")))
C(Carte("toux-m-etio2", "204-10", "prises-en-charge", "Traitement étiologique de la toux", "match", 5,
    "Toux chronique : associer cause et traitement",
    ["Associer"],
    ["Étiologique", "Semaines"],
    "Traitements",
    "Toux chronique : arrêt de l’IEC (disparition en quelques semaines), arrêt du tabac qui améliore la toux de la BPCO, corticoïdes inhalés dans l’asthme, IPP si RGO (efficacité attendue en quelques semaines), lavages et corticoïdes nasaux si écoulement postérieur ; coqueluche : macrolide surtout pour limiter la contagion.",
    SPLF, saisie=appariement(("IEC", "Relais par ARA2"), ("BPCO", "Arrêt du tabac"), ("Coqueluche", "Macrolide"), ("Asthme", "Corticoïde inhalé"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("toux-r-sym1", "204-09", "medicaments", "Toux : traitement symptomatique", "truefalse", 5,
    "Antitussifs : vrai ou faux ?",
    ["Évaluer"],
    ["Codéine", "Nourrisson"],
    "Symptomatique",
    "Traitement symptomatique seulement pour une toux sèche gênante, sur une courte durée ; antitussifs opioïdes contre-indiqués avant 12 ans, pendant l’allaitement, en cas d’insuffisance respiratoire (codéine : dépression respiratoire chez les métaboliseurs ultrarapides) ; mucolytiques contre-indiqués avant 2 ans (risque d’encombrement, ANSM 2010).",
    ANSM, saisie=vrai_faux("V Codéine contre-indiquée pendant l’allaitement | Codéine recommandée pendant l’allaitement", "V Mucolytiques contre-indiqués avant 2 ans | Mucolytiques recommandés avant 2 ans", "V Durée courte | Durée prolongée de plusieurs mois", "V Toux sèche gênante | Toux productive")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("toux-l-ref1", "204-02", "mecanismes", "Arc réflexe de la toux", "order", 3,
    "Réflexe de toux : trajet ?",
    ["Récepteurs de l’épithélium", "Nerf vague", "Centre bulbaire", "Nerfs phrénique et intercostaux"],
    ["Voies aériennes", "Réflexe"],
    "Arc réflexe",
    "Récepteurs de l’épithélium (larynx, trachée, bronches, mais aussi conduit auditif, plèvre, œsophage) → voie afférente par le nerf vague → centre de la toux dans le bulbe → voies efférentes (nerf phrénique, nerfs intercostaux, laryngé récurrent) vers les muscles respiratoires et la glotte.",
    CEP, saisie=ordre("Récepteurs de l’épithélium", "Nerf vague", "Centre bulbaire", "Nerfs phrénique et intercostaux")))
C(Carte("toux-l-ref2", "204-02", "mecanismes", "Toux d’origine auriculaire", "unique", 3,
    "Toux chronique : site extrapulmonaire de récepteurs ?",
    ["Conduit auditif externe"],
    ["Réflexe", "Vague"],
    "Récepteurs",
    "Les récepteurs de la toux siègent dans l’épithélium des voies aériennes mais aussi dans le conduit auditif externe (rameau d’Arnold du nerf vague : bouchon de cérumen), la plèvre et l’œsophage.",
    CEP, saisie=unique("+Conduit auditif externe", "Rétine", "Vessie", "Peau de l’abdomen")))
C(Carte("toux-l-img1", "204-08", "imagerie", "Imagerie devant une toux", "truefalse", 3,
    "Toux : quand demander un scanner, vrai ou faux ?",
    ["Évaluer"],
    ["Thorax", "Scanner"],
    "Indications",
    "Toux aiguë : radiographie si fièvre persistante, signes en foyer, terrain fragile ou signes de gravité. Toux chronique : radiographie thoracique systématique ; scanner en cas de suspicion de cancer malgré une radiographie normale chez un fumeur, de dilatations des bronches ou de pneumopathie interstitielle.",
    SPLF, saisie=vrai_faux("V Scanner si fumeur malgré radio normale | Pas de scanner chez le fumeur si radio normale", "V Radio si fièvre persistante | Radio pour une toux aiguë simple", "V Radio dans la toux chronique | Pas de radio dans la toux chronique")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("toux-n2-ce1", "204-07", "imagerie", "Corps étranger bronchique", "unique", 3,
    "Corps étranger bronchique : signe radiographique en expiration ?",
    ["Hyperclarté unilatérale persistante"],
    ["Inhalation", "Enfant"],
    "Expiration",
    "Le corps étranger est rarement radio-opaque. Clichés en inspiration et expiration : piégeage aérien avec hyperclarté unilatérale qui ne se vide pas et déviation du médiastin vers le côté sain en expiration ; ou atélectasie. Une radiographie normale n’élimine pas le diagnostic : endoscopie au moindre doute.",
    CEP, saisie=unique("+Hyperclarté unilatérale persistante", "Opacité ronde bien limitée", "Pneumothorax bilatéral", "Images en verre dépoli diffuses")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("toux-q2-aig1", "204-05", "etiologies", "Toux aiguë : causes", "truefalse", 2,
    "Toux aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bronches", "Durée"],
    "Étiologies",
    "Toux aiguë (< 3 semaines) : infections virales des voies aériennes de loin les plus fréquentes. Évoquer aussi un corps étranger (syndrome de pénétration), une inhalation de toxiques, un OAP, une EP. La prise d’un IEC donne plutôt une toux qui se chronicise et disparaît en quelques semaines après l’arrêt.",
    CEP, saisie=vrai_faux("V Moins de 3 semaines | Moins de 3 mois", "V Viroses de loin en tête | Asthme de loin en tête", "V Syndrome de pénétration : corps étranger | Syndrome de pénétration : coqueluche")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("toux-r2-sem1", "204-04", "signes", "Toux : sémiologie", "match", 3,
    "Associer le profil de toux à la cause évocatrice.",
    ["Appariement"],
    ["Bronches", "Orientation"],
    "Sémiologie",
    "Analyse sémiologique : ancienneté, horaire (sèche nocturne : asthme, reflux), facteurs déclenchants (repas : fausses routes), aspect de l’expectoration (purulente, hémoptoïque), mode de début (brutale avec syndrome de pénétration : corps étranger), terrain et médicaments (IEC).",
    CEP, saisie=appariement(("Brutale avec suffocation chez l’enfant", "Corps étranger"), ("Pendant les repas", "Fausses routes"), ("Sèche sous IEC", "Iatrogénie"), ("Nocturne sifflante", "Asthme"))))

# --- couverture 2026-12 (vague 27) ---

# --- couverture 2026-12 (vague 33) ---
C(Carte("toux-a3-ce1", "204-07", "imagerie", "Corps étranger bronchique : radiographie", "truefalse", 2,
    "Corps étranger bronchique de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Inhalation", "Enfant"],
    "Radiographie",
    "Un corps étranger bronchique est rarement radio-opaque ; signes indirects : piégeage avec hyperclarté unilatérale et déviation du médiastin vers le côté sain en expiration, atélectasie ; une radiographie normale n’élimine pas le diagnostic (endoscopie si syndrome de pénétration).",
    CEP, saisie=vrai_faux("V Rarement radio-opaque | Toujours visible à la radiographie", "V Cliché en expiration utile | Cliché en expiration inutile", "V Radiographie normale ne l’élimine pas | Radiographie normale l’élimine")))
C(Carte("toux-a3-sem1", "204-04", "signes", "Sémiologie de la toux", "multiple", 2,
    "Analyse sémiologique d’une toux : éléments à préciser ?",
    ["Mode de début", "Aspect de l’expectoration", "Facteurs déclenchants"],
    ["Toux", "Interrogatoire"],
    "Analyse",
    "Analyse sémiologique : mode de début (brutale avec syndrome de pénétration), ancienneté, caractère sec ou productif, aspect de l’expectoration, horaire, facteurs déclenchants (décubitus, effort, repas), signes associés, tabac, médicaments (IEC).",
    CEP, saisie=multiple("+Mode de début", "+Aspect de l’expectoration", "+Facteurs déclenchants", "Groupe sanguin", "Couleur des urines")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("toux-b3-nour1", "204-03", "signes", "Toux du nourrisson : gravité", "multiple", 2,
    "Toux chez un nourrisson : signes de gravité ?",
    ["Apnées", "Difficultés alimentaires", "Quintes cyanosantes"],
    ["Nourrisson", "Toux"],
    "Gravité",
    "Signes de gravité devant une toux : détresse respiratoire, cyanose, hémoptysie, altération de l’état général ; chez le nourrisson de moins de 3 mois : apnées, quintes cyanosantes (coqueluche maligne), difficultés alimentaires ; syndrome de pénétration chez l’enfant (corps étranger).",
    PED, saisie=multiple("+Apnées", "+Difficultés alimentaires", "+Quintes cyanosantes", "Toux sèche nocturne isolée", "Éternuements")))
C(Carte("toux-b3-cei1", "204-03", "etiologies", "Syndrome de pénétration", "unique", 1,
    "Enfant, toux brutale avec suffocation pendant un repas : diagnostic ?",
    ["Corps étranger inhalé"],
    ["Enfant", "Toux"],
    "Brutale",
    "Syndrome de pénétration : accès de suffocation brutal avec toux quinteuse chez un enfant jouant ou mangeant ; évoque un corps étranger inhalé ; endoscopie bronchique même si l’examen se normalise.",
    PED, saisie=unique("+Corps étranger inhalé", "Coqueluche", "Asthme à l’effort", "Laryngite sous-glottique virale")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("toux-c3-def1", "204-01", "signes", "Toux : durée et qualification", "match", 1,
    "Durée de toux de l’adulte et qualification : appariez.",
    ["Appariement"],
    ["Toux", "Adulte"],
    "Durée",
    "Chez l’adulte : toux aiguë < 3 semaines, subaiguë 3 à 8 semaines (souvent post-infectieuse), chronique > 8 semaines ; chez l’enfant, toux chronique > 4 semaines ; la toux est un réflexe de défense des voies aériennes ; une toux chronique doit être explorée (radiographie thoracique, EFR).",
    CEP, saisie=appariement(("Moins de 3 semaines", "Aiguë"), ("3 à 8 semaines", "Subaiguë"), ("Plus de 8 semaines", "Chronique"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("toux-e3-ref1", "204-02", "mecanismes", "Toux : arc réflexe", "order", 2,
    "Réflexe de toux : trajet de l’influx dans l’ordre ?",
    ["Ordre"],
    ["Toux", "Réflexe"],
    "Trajet",
    "Réflexe de toux : récepteurs (larynx, trachée, bronches, mais aussi conduit auditif, plèvre, œsophage) → afférences vagales → centre de la toux (tronc cérébral, bulbe) → efférences vers les muscles respiratoires et la glotte → toux : inspiration, fermeture glottique, compression, ouverture brutale et expulsion.",
    CEP, saisie=ordre("Récepteurs de l’épithélium", "Nerf vague afférent", "Centre bulbaire", "Muscles expiratoires")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("toux-h3-sem1", "204-04", "signes", "Toux : sémiologie", "multiple", 2,
    "Interroger un patient qui tousse : quels points préciser ?",
    ["Ancienneté", "Caractère sec ou productif", "Hémoptysie associée"],
    ["Poumon", "Interrogatoire"],
    "Sémiologie",
    "Analyse sémiologique d’une toux : ancienneté, caractère sec ou productif, horaire, facteurs déclenchants ; signes associés : hémoptysie, dyspnée, fièvre ; début brutal avec syndrome de pénétration = corps étranger.",
    CEP, saisie=multiple("+Ancienneté", "+Caractère sec ou productif", "+Hémoptysie associée", "Groupe sanguin", "Rang dans la fratrie")))
C(Carte("toux-h3-sem2", "204-04", "signes", "Toux : types évocateurs", "match", 2,
    "Associer chaque toux à son orientation",
    ["Appariement"],
    ["Poumon", "Enfant"],
    "Types",
    "Toux quinteuse émétisante avec reprise inspiratoire bruyante = coqueluche ; toux rauque aboyante avec dyspnée inspiratoire = laryngite ; toux brutale avec syndrome de pénétration = corps étranger.",
    CEP, saisie=appariement(("Toux quinteuse émétisante avec reprise bruyante", "Coqueluche"), ("Toux rauque aboyante", "Laryngite"), ("Toux brutale avec syndrome de pénétration", "Corps étranger"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("toux-i3-rx1", "204-07", "imagerie", "Radiographies caractéristiques", "match", 2,
    "Associer chaque image thoracique à son diagnostic",
    ["Appariement"],
    ["Poumon", "Radiographie"],
    "Clichés",
    "Pneumonie franche lobaire : opacité alvéolaire systématisée avec bronchogramme aérien ; OAP : opacités alvéolaires bilatérales péri-hilaires ; pleurésie : opacité déclive à limite concave (ligne de Damoiseau) ; corps étranger bronchique : le cliché en expiration montre un piégeage aérien du côté obstrué avec déviation du médiastin vers le côté sain ; endoscopie au moindre doute.",
    CEP, saisie=appariement(("Bronchogramme aérien systématisé", "Pneumonie franche lobaire"), ("Opacités péri-hilaires bilatérales", "Œdème pulmonaire"), ("Opacité déclive à limite concave", "Pleurésie"), ("Piégeage en expiration", "Corps étranger bronchique"))))

# --- couverture 2026-12 (vague 52) ---
C(Carte("toux-t3-endo1", "204-03", "prises-en-charge", "Syndrome de pénétration : suite", "unique", 2,
    "Syndrome de pénétration chez l’enfant, examen redevenu normal : conduite ?",
    ["Endoscopie bronchique"],
    ["Enfant", "Inhalation"],
    "Conduite",
    "Signes de gravité devant une toux : détresse respiratoire, hémoptysie, altération de l’état général, terrain (nourrisson de moins de 3 mois : coqueluche avec apnées) ; syndrome de pénétration (accès de suffocation brutal avec toux quinteuse chez un enfant jouant) : endoscopie bronchique même si l’examen se normalise.",
    PED, saisie=unique("+Endoscopie bronchique", "Surveillance simple à domicile", "Radiographie de thorax seule suffisante", "Antibiothérapie probabiliste")))
C(Carte("toux-t3-enc1", "204-09", "complications", "Antitussif et toux productive", "unique", 2,
    "Antitussif dans une toux productive : risque principal ?",
    ["Encombrement bronchique"],
    ["Toux", "Bronches"],
    "Risque",
    "Traitement symptomatique de la toux : traiter la cause ; antitussifs à éviter dans une toux productive (risque d’encombrement) et en cas d’insuffisance respiratoire ; codéine : dépression respiratoire chez les métaboliseurs ultrarapides ; mucolytiques contre-indiqués avant 2 ans (ANSM 2010).",
    ANSM, saisie=unique("+Encombrement bronchique", "Hémoptysie", "Pneumothorax", "Hypoglycémie sévère retardée")))
C(Carte("toux-t3-ana1", "204-05", "etiologies", "Toux aiguë : causes non virales", "multiple", 2,
    "Toux aiguë de l’adulte : causes possibles hors infection virale ?",
    ["Inhalation de toxiques", "Pneumonie", "Insuffisance cardiaque gauche"],
    ["Toux", "Adulte"],
    "Causes",
    "Toux aiguë (< 3 semaines) : infection virale des voies aériennes surtout, plus rarement pneumonie, inhalation de toxiques ou de corps étranger, insuffisance cardiaque gauche, embolie pulmonaire ; la prise d’un IEC donne plutôt une toux qui se chronicise et disparaît en quelques semaines après l’arrêt.",
    CEP, saisie=multiple("+Inhalation de toxiques", "+Pneumonie", "+Insuffisance cardiaque gauche", "Hypothyroïdie", "Anémie")))
C(Carte("toux-t3-ipp1", "204-06", "etiologies", "Toux chronique : reflux suspecté", "unique", 2,
    "Toux chronique, reflux suspecté sans signe d’alarme : démarche ?",
    ["Traitement d’épreuve par IPP"],
    ["Toux", "Chronicité"],
    "Démarche",
    "Toux chronique (> 8 semaines) : à radiographie normale chez un non-fumeur sans IEC, trois causes dominent : syndrome de toux d’origine des voies aériennes supérieures (rhinosinusite), asthme, reflux gastro-œsophagien (sans signe d’alarme : traitement d’épreuve par IPP plutôt qu’endoscopie ou pH-métrie) ; une toux productive chronique de l’enfant n’est jamais banale (corps étranger, mucoviscidose, dilatation des bronches).",
    CEP, saisie=unique("+Traitement d’épreuve par IPP", "Endoscopie digestive haute d’emblée", "pH-métrie de 24 heures d’emblée", "Fibroscopie bronchique")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-204-01", "204-01", "maladies", "Toux", "unique", 5,
    "Toux de l’adulte de 5 semaines : comment la qualifier ?",
    ["Subaiguë"],
    ["3 à 8 semaines", "Post-infectieuse"],
    "Diagnostic",
    "< 3 semaines aiguë, 3-8 subaiguë, > 8 chronique : souvent post-infectieuse, coqueluche.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Subaiguë", "Aiguë", "Chronique", "Psychogène")))
C(Carte("v70-204-02", "204-05", "etiologies", "Toux", "unique", 5,
    "Toux quinteuse nocturne, vomissements, 3 semaines : hypothèse ?",
    ["Coqueluche"],
    ["PCR", "Chant du coq"],
    "Étiologie",
    "Quintes émétisantes nocturnes : PCR dans les 3 premières semaines, macrolide.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Coqueluche", "Reflux", "Asthme", "Bronchite virale")))
C(Carte("v70-204-03", "204-09", "medicaments", "Toux", "unique", 5,
    "Toux de l’enfant de plus d’un an : remède simple recommandé ?",
    ["Miel"],
    ["Au coucher", "Jamais avant 1 an"],
    "Traitement",
    "Le miel soulage la toux après 1 an ; avant : risque de botulisme.",
    ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Miel", "Codéine", "Sirop d’ipéca", "Antihistaminique sédatif")))
C(Carte("v70-204-04", "204-09", "medicaments", "Toux", "unique", 5,
    "Codéine contre la toux : âge minimal ?",
    ["12 ans"],
    ["Dépression respiratoire", "Métaboliseurs rapides"],
    "Repère",
    "Contre-indiquée avant 12 ans, déconseillée de 12 à 18 ans si trouble respiratoire, et pendant l’allaitement.",
    ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+12 ans", "2 ans", "5 ans", "30 mois")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-204-05", "204-08", "imagerie", "Toux", "unique", 5,
    "Toux chronique isolée : quel examen en premier ?",
    ["Radiographie de thorax"],
    ["Face et profil", "Avant tout traitement d’épreuve"],
    "Exploration",
    "L’exploration fonctionnelle respiratoire vient ensuite.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Radiographie de thorax", "Scanner des sinus", "Fibroscopie bronchique", "TEP-scanner")))
C(Carte("v70-204-06", "204-08", "etiologies", "Toux", "unique", 5,
    "Toux sèche d’un hypertendu : quel médicament suspecter ?",
    ["IEC"],
    ["Bradykinine", "Arrêt d’épreuve"],
    "Étiologie",
    "Elle cède en 1 à 4 semaines ; un sartan est la solution.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+IEC", "Sartan", "Diurétique thiazidique", "Bêtabloquant")))
C(Carte("v70-204-07", "204-08", "etiologies", "Toux", "unique", 6,
    "Quintes nocturnes, vomissements, entourage qui tousse : quel examen ?",
    ["PCR coqueluche"],
    ["Moins de 3 semaines de toux", "Prélèvement nasopharyngé"],
    "Exploration",
    "Après 3 semaines, la PCR devient négative.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+PCR coqueluche", "Test de la sueur", "Dosage des IgE", "IGRA")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-204-08", "204-01", "mecanismes", "Toux", "unique", 6,
    "Toux : quel nerf transmet l’essentiel du réflexe ?",
    ["Vague"],
    ["Larynx, bronches, conduit auditif", "Centre bulbaire"],
    "Anatomie",
    "Un bouchon de cérumen peut ainsi faire tousser.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Vague", "Facial", "Trijumeau moteur", "Phrénique seul")))
C(Carte("v70-204-09", "204-05", "etiologies", "Toux aiguë", "unique", 7,
    "Toux aiguë avec crépitants des bases et orthopnée : quelle cause ?",
    ["Œdème pulmonaire"],
    ["Sujet âgé, HTA", "Mousse rosée"],
    "Étiologie",
    "Une radiographie et un BNP tranchent.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Œdème pulmonaire", "Bronchite virale", "Coqueluche", "Laryngite")))
C(Carte("v70-204-10", "204-06", "imagerie", "Toux chronique", "unique", 5,
    "Toux chronique : quel premier examen complémentaire ?",
    ["Radiographie thoracique"],
    ["De face", "Avant tout traitement d’épreuve"],
    "Exploration",
    "Puis exploration fonctionnelle respiratoire.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Radiographie thoracique", "Échographie cardiaque", "Scanner", "TEP")))
C(Carte("v70-204-11", "204-09", "complications", "Antitussifs", "unique", 6,
    "Codéine contre la toux : quel effet indésirable grave craindre ?",
    ["Dépression respiratoire"],
    ["Opiacé", "Prudence en cas de BPCO"],
    "Pharmacologie",
    "Risque de mésusage chez les adolescents : ordonnance obligatoire.",
    ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Dépression respiratoire", "Bronchospasme", "Pneumothorax", "Fibrose")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-204-12", "204-03", "signes", "Toux", "unique", 7,
    "Ictus laryngé : à quel moment survient la perte de connaissance ?",
    ["Après une quinte"],
    ["Gros fumeur", "Baisse du retour veineux"],
    "Sémiologie",
    "Perte brève, sans convulsion durable.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Après une quinte", "En se levant", "Pendant le sommeil", "À l’effort de course")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-204-13", "204-01", "etiologies", "Toux", "unique", 7,
    "Toux chronique de l’adulte non fumeur : quelles trois causes dominent ?",
    ["Asthme, reflux, rhinorrhée postérieure"],
    ["Radiographie normale", "Vérifier l’IEC"],
    "Étiologie",
    "Souvent associées.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Asthme, reflux, rhinorrhée postérieure", "Tuberculose, cancer, embolie", "Coqueluche, angine, otite", "Mucoviscidose, silicose, pleurésie")))
C(Carte("v70-204-14", "204-07", "imagerie", "Toux", "unique", 7,
    "Radiographie : opacité ronde avec niveau liquide chez un fébrile : quelle lésion ?",
    ["Abcès du poumon"],
    ["Haleine fétide", "Anaérobies"],
    "Imagerie",
    "Tuberculose : cavité sans niveau en général.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Abcès du poumon", "Atélectasie", "Pneumothorax", "Plaque pleurale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-204-15", "204-10", "medicaments", "Toux chronique", "unique", 7,
    "Toux par rhinorrhée postérieure : quel traitement d’épreuve ?",
    ["Lavage nasal et corticoïde nasal"],
    ["Plusieurs semaines", "Raclement de gorge"],
    "Repère",
    "Antihistaminique si allergie.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+Lavage nasal et corticoïde nasal", "Antibiotique", "Antitussif opiacé", "Bronchodilatateur seul")))
C(Carte("v71-204-01", "204-10", "seuils", "Toux sous IEC", "unique", 6,
    "Toux sous IEC : en combien de temps cède-t-elle à l’arrêt ?",
    ["1 à 4 semaines"],
    ["Bradykinine", "Test d’arrêt"],
    "Délai",
    "Une toux qui persiste après quelques semaines d’arrêt fait chercher une autre cause.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+1 à 4 semaines", "1 heure", "6 mois", "1 an")))
C(Carte("v71-204-02", "204-10", "medicaments", "Toux réfractaire", "unique", 11,
    "Toux chronique réfractaire et inexpliquée : quel neuromodulateur discuter ?",
    ["Gabapentine"],
    ["Hypersensibilité du réflexe", "Avis spécialisé"],
    "Médicament",
    "On y associe une rééducation par orthophoniste. Le bilan doit être complet avant.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+Gabapentine", "Dompéridone", "Terbinafine", "Furosémide")))
C(Carte("v71-204-03", "204-10", "medicaments", "Fréquence d’un effet", "unique", 5,
    "Sur cent patients sous IEC, combien toussent ?",
    ["5 à 20"],
    ["Bradykinine", "Femme, Asie"],
    "Nombre",
    "Le sartan ne donne pas cette toux.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+5 à 20", "Moins de 1", "40 à 50", "70 à 80")))
C(Carte("v71-204-04", "204-10", "medicaments", "Nez qui coule", "unique", 4,
    "Raclement de gorge, toux au coucher, mucus au pharynx : quel traitement d’épreuve ?",
    ["Lavage et corticoïde nasal"],
    ["Rhinorrhée postérieure", "Quelques semaines"],
    "Traitement",
    "L’amélioration confirme la cause. C’est l’une des trois grandes causes avec l’asthme et le reflux.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+Lavage et corticoïde nasal", "Antibiotique", "Codéine", "Oméprazole")))
C(Carte("v71-204-05", "204-10", "medicaments", "Arrêt et délai", "unique", 5,
    "Ramipril arrêté pour toux : quand juger si la toux en dépendait ?",
    ["1 à 4 semaines"],
    ["Jusqu’à trois mois parfois", "Relais par sartan"],
    "Délai",
    "On ne conclut pas trop vite : quelques patients toussent encore plusieurs semaines.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+1 à 4 semaines", "24 heures", "6 mois", "1 an")))
C(Carte("v71-204-06", "204-10", "medicaments", "Toux rebelle", "unique", 8,
    "Toux chronique réfractaire sans cause : quelle molécule antiépileptique essayer ?",
    ["Gabapentine"],
    ["Hypersensibilité des voies nerveuses", "Kinésithérapie"],
    "Molécule",
    "L’orthophonie et l’éducation à la suppression de la toux sont proposées en parallèle.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+Gabapentine", "Valproate", "Phénytoïne", "Éthosuximide")))
C(Carte("v71-204-07", "204-07", "imagerie", "Un poumon qui ne se vide pas", "unique", 4,
    "Cacahuète dans une bronche souche : que montre le cliché en expiration ?",
    ["Piégeage aérien unilatéral"],
    ["Médiastin refoulé du côté sain", "Comparer inspiration et expiration"],
    "Signe",
    "Un cliché normal n’exclut pas le diagnostic.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Piégeage aérien unilatéral", "Épanchement pleural de grande abondance", "Opacités alvéolaires bilatérales", "Pneumomédiastin isolé")))
C(Carte("v71-204-08", "204-07", "imagerie", "La courbe de Damoiseau", "unique", 3,
    "Courbe de Damoiseau sur une radiographie : quel diagnostic ?",
    ["Épanchement pleural liquidien"],
    ["Matité", "Mobile avec la position"],
    "Diagnostic",
    "Un petit épanchement comble seulement le cul-de-sac.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Épanchement pleural liquidien", "Atélectasie du lobe inférieur", "Pneumothorax complet compressif", "Pneumonie du lobe moyen")))
C(Carte("v71-204-09", "204-07", "imagerie", "Une clarté qui ne part pas", "unique", 4,
    "Jouet inhalé non opaque : quel aspect garde le poumon obstrué en expirant ?",
    ["Hyperclarté unilatérale persistante"],
    ["Diaphragme aplati", "Bronchoscopie rigide"],
    "Aspect",
    "La plupart des corps étrangers sont invisibles.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Hyperclarté unilatérale persistante", "Opacité rétractile du sommet", "Réticulation des deux bases", "Calcifications hilaires bilatérales")))
C(Carte("v71-204-10", "204-07", "imagerie", "Un niveau dans une boule", "unique", 3,
    "Cavité à paroi épaisse avec niveau hydroaérique chez un fébrile : quel diagnostic ?",
    ["Abcès du poumon"],
    ["Haleine fétide", "Anaérobies"],
    "Diagnostic",
    "On cherche inhalation et mauvais état dentaire.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Abcès du poumon", "Kyste bronchogénique", "Pneumatocèle", "Bulle d’emphysème")))
C(Carte("v71-204-11", "204-09", "seuils", "Pas de fluidifiant chez les tout-petits", "unique", 2,
    "Acétylcystéine en sirop : jusqu’à quel âge est-elle interdite ?",
    ["2 ans"],
    ["Retrait en 2010", "Surencombrement"],
    "Âge",
    "Le nourrisson ne sait pas cracher le mucus fluidifié.",
    ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+2 ans", "12 ans", "18 ans", "8 ans")))
C(Carte("v71-204-12", "204-09", "medicaments", "Une cuillère au coucher", "unique", 1,
    "Rhume de l’enfant de 4 ans : quel produit de cuisine calme la toux ?",
    ["Miel"],
    ["Interdit avant 1 an", "Botulisme infantile"],
    "Produit",
    "Avant un an, il expose au botulisme.",
    ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Miel", "Vinaigre", "Huile d’olive", "Jus de citron pur")))
C(Carte("v71-204-13", "204-09", "seuils", "Un opioïde chez l’enfant ?", "unique", 3,
    "Quel âge faut-il avoir pour recevoir de la codéine en France ?",
    ["12 ans"],
    ["Métaboliseurs rapides", "Ordonnance obligatoire"],
    "Âge",
    "Certains métabolisent la codéine trop vite en morphine.",
    ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+12 ans", "2 ans", "6 ans", "4 ans")))
C(Carte("v71-204-14", "204-09", "complications", "Morphine cachée", "unique", 3,
    "Métaboliseur ultrarapide sous codéine : quel accident ?",
    ["Dépression respiratoire"],
    ["CYP2D6", "Myosis et somnolence"],
    "Accident",
    "La naloxone est l’antidote.",
    ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Dépression respiratoire", "Hépatite fulminante", "Convulsions fébriles", "Surdité brutale")))
C(Carte("v71-204-15", "204-09", "complications", "Laisser tousser utile", "unique", 2,
    "Codéine chez un fumeur qui crache beaucoup : quelle conséquence redouter ?",
    ["Encombrement bronchique"],
    ["Sécrétions retenues", "Insuffisance respiratoire"],
    "Conséquence",
    "Les sécrétions stagnent et s’infectent.",
    ("ANSM · Contre-indication des mucolytiques avant 2 ans (2010) et de la codéine avant 12 ans (2013)", "https://ansm.sante.fr"), saisie=unique("+Encombrement bronchique", "Pneumothorax sous tension", "Hémoptysie massive", "Rhinite chronique")))
C(Carte("v71-204-16", "204-03", "prises-en-charge", "Trop petit pour rester chez lui", "unique", 1,
    "Coqueluche avant trois mois : quel lieu de prise en charge ?",
    ["Hospitalisation"],
    ["Monitoring cardiorespiratoire", "Risque de forme maligne"],
    "Orientation",
    "Apnées et bradycardies justifient une surveillance continue.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Hospitalisation", "Domicile avec visite quotidienne", "Cabinet du pédiatre", "Crèche")))
C(Carte("v71-204-17", "204-03", "etiologies", "Un seul poumon siffle", "unique", 1,
    "Toux et sibilants d’un seul côté chez un enfant de deux ans : quelle cause ?",
    ["Corps étranger inhalé"],
    ["Début brutal", "Cacahuète"],
    "Cause",
    "Un examen redevenu normal n’élimine pas le diagnostic.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Corps étranger inhalé", "Asthme du jeune enfant", "Laryngite", "Coqueluche")))
C(Carte("v71-204-18", "204-03", "prises-en-charge", "Retirer la cacahuète", "unique", 1,
    "Quel examen retire un fragment d’arachide coincé dans les voies aériennes ?",
    ["Endoscopie bronchique"],
    ["Anesthésie générale", "Pince"],
    "Examen",
    "Elle est faite même si l’enfant va mieux.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Endoscopie bronchique", "Scanner thoracique injecté", "Lavage gastrique", "Laryngoscopie")))
C(Carte("v71-204-19", "204-05", "etiologies", "Un rhume qui descend", "unique", 1,
    "Bronchite aiguë de l’adulte sain : quelle cause, et donc pas d’antibiotique ?",
    ["Infection virale des voies aériennes"],
    ["Guérison en trois semaines", "Pas d’antibiotique"],
    "Cause",
    "La toux peut durer deux à trois semaines.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Infection virale des voies aériennes", "Pneumocoque de sensibilité diminuée", "Mycoplasme", "Reflux gastrique")))
C(Carte("v71-204-20", "204-05", "maladies", "La toux des grands-parents", "unique", 1,
    "Quelle maladie, contractée auprès d’adultes, menace les nourrissons non vaccinés ?",
    ["Coqueluche"],
    ["Reprise inspiratoire", "Rappel à 25 ans"],
    "Maladie",
    "Le rappel de l’adulte protège le nourrisson.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Coqueluche", "Rougeole", "Bronchite à mycoplasme", "Diphtérie")))
C(Carte("v71-204-21", "204-05", "maladies", "Une mousse rosée", "unique", 1,
    "Crachats mousseux et rosés : quel diagnostic ?",
    ["Œdème pulmonaire"],
    ["Orthopnée", "Crépitants"],
    "Diagnostic",
    "Les diurétiques et les nitrés sont débutés sans attendre.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Œdème pulmonaire", "Dilatation des bronches", "Cancer bronchique", "Tuberculose")))
C(Carte("v71-204-22", "204-01", "mecanismes", "La voie du réflexe", "unique", 2,
    "Récepteurs du larynx et des bronches : quel nerf conduit l’information au bulbe ?",
    ["Vague"],
    ["Nerf X", "Rameau auriculaire"],
    "Nerf",
    "Son rameau auriculaire explique la toux du bouchon de cérumen.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Vague", "Phrénique", "Hypoglosse", "Récurrent sympathique")))
C(Carte("v71-204-23", "204-01", "etiologies", "Le trio de la toux", "unique", 1,
    "Toux de plus de huit semaines, radiographie normale, sans tabac : quelles causes chercher ?",
    ["Asthme, reflux, rhinorrhée postérieure"],
    ["Interrogatoire", "Arrêt d’un IEC avant tout"],
    "Causes",
    "On vérifie d’abord l’absence d’IEC.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Asthme, reflux, rhinorrhée postérieure", "Cancer, tuberculose, pneumonie", "BPCO, silicose, embolie", "Coqueluche, grippe, angine")))
C(Carte("v71-204-24", "204-08", "imagerie", "Deux mois de toux", "unique", 1,
    "Toux de plus de 8 semaines chez un fumeur : quelle imagerie demander d’emblée ?",
    ["Radiographie de thorax"],
    ["Cancer à ne pas manquer", "Avant les explorations fonctionnelles"],
    "Imagerie",
    "Un cancer peut se cacher derrière la « toux du fumeur ».",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Radiographie de thorax", "IRM des sinus", "Scintigraphie pulmonaire", "Échographie cardiaque")))
C(Carte("v71-204-25", "204-08", "biologie", "Une toux qui réveille", "unique", 2,
    "Toux par quintes chez un adulte depuis 15 jours : quel prélèvement nasopharyngé ?",
    ["PCR coqueluche"],
    ["Avant 3 semaines de toux", "Nourrisson dans l’entourage"],
    "Test",
    "Après trois semaines, ce test perd son intérêt.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+PCR coqueluche", "PCR tuberculose", "Test antigénique streptocoque", "Culture de champignons")))
C(Carte("v71-204-26", "204-10", "medicaments", "Changer de lettre", "unique", 1,
    "Toux chronique sous IEC : quel traitement en relais ?",
    ["Un ARA2"],
    ["Bradykinine", "Arrêt quatre semaines"],
    "Relais",
    "La toux disparaît en quelques semaines.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+Un ARA2", "Un autre IEC", "Un antitussif opiacé", "Un bêtabloquant inhalé")))
C(Carte("v71-204-27", "204-10", "medicaments", "Le spray de chaque jour", "unique", 2,
    "Toux chronique par asthme : quel traitement de fond ?",
    ["Un corticoïde inhalé"],
    ["Éosinophiles", "Test à la métacholine"],
    "Traitement",
    "Le rinçage de la bouche évite la candidose.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+Un corticoïde inhalé", "Un antihistaminique oral seul", "Un antibiotique", "Un sirop codéiné")))
C(Carte("v71-204-28", "204-10", "medicaments", "Le chant du coq", "unique", 2,
    "Toux par coqueluche vue tôt : quel traitement antibiotique ?",
    ["Un macrolide"],
    ["Contagiosité", "Trois premières semaines"],
    "Antibiotique",
    "Il réduit la contagion plus que la toux.",
    ("SPLF 2006 · Recommandations sur la prise en charge de la toux chronique de l’adulte ; ERS 2020 chronic cough guidelines", "https://doi.org/10.1183/13993003.01136-2019"), saisie=unique("+Un macrolide", "Une fluoroquinolone", "Une pénicilline", "Un aminoside")))
C(Carte("v71-204-29", "204-03", "signes", "Tousser jusqu’au noir", "unique", 6,
    "Syncope du fumeur robuste au comptoir : quel événement la précède ?",
    ["Une quinte de toux"],
    ["Ictus laryngé", "Hyperpression thoracique"],
    "Événement",
    "Le malaise est bref et guérit avec l’arrêt du tabac.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Une quinte de toux", "Une déglutition", "Une miction", "Un effort de levage")))
C(Carte("v71-204-30", "204-04", "etiologies", "Ça coule derrière", "unique", 6,
    "Rhinosinusite chronique et toux du coucher : quel mécanisme ?",
    ["Un écoulement nasal postérieur"],
    ["Aspect pavimenteux du pharynx", "Hemmage"],
    "Mécanisme",
    "Lavage nasal et corticoïde local sont le traitement d’épreuve.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Un écoulement nasal postérieur", "Un reflux alcalin", "Une hyperréactivité cutanée", "Une paralysie laryngée")))
C(Carte("v71-204-31", "204-04", "germes", "Le chant du coq", "unique", 6,
    "Reprise inspiratoire sonore après une série de secousses : quelle maladie ?",
    ["Une coqueluche"],
    ["PCR nasopharyngée", "Macrolide"],
    "Maladie",
    "L’éviction est de trois jours sous azithromycine.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Une coqueluche", "Une laryngite virale", "Un asthme d’effort", "Une trachéomalacie")))
C(Carte("v71-204-32", "204-04", "seuils", "Trois mois, deux ans", "unique", 6,
    "Expectoration trois mois par an, deux années de suite : quelle définition ?",
    ["Une bronchite chronique"],
    ["Tabac", "Spirométrie à faire"],
    "Définition",
    "Elle peut exister sans trouble ventilatoire obstructif.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Une bronchite chronique", "Un emphysème", "Une dilatation des bronches", "Une pneumonie organisée")))
C(Carte("v71-204-33", "204-06", "etiologies", "Trop longtemps grasse", "unique", 5,
    "Toux productive et hippocratisme chez l’enfant : quelles maladies ?",
    ["Mucoviscidose ou DDB"],
    ["Test de la sueur", "Scanner"],
    "Maladies",
    "Une dyskinésie ciliaire est à chercher ensuite.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Mucoviscidose ou DDB", "Asthme ou rhinite", "Reflux ou hernie hiatale", "Coqueluche ou bronchiolite")))
C(Carte("v71-204-34", "204-06", "etiologies", "Une toux venue d’en haut", "unique", 5,
    "Rhinosinusite chronique : par quel mécanisme fait-elle tousser ?",
    ["Écoulement nasal postérieur"],
    ["Hemmage", "Jetage au pharynx"],
    "Mécanisme",
    "Un essai de corticoïde nasal aide au diagnostic.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Écoulement nasal postérieur", "Reflux acide nocturne", "Compression de la trachée", "Paralysie du larynx")))
C(Carte("v71-204-35", "204-06", "imagerie", "La première image", "unique", 5,
    "Toux de plus de huit semaines : quelle imagerie d’emblée ?",
    ["Radiographie thoracique"],
    ["Face et profil", "Avec les EFR"],
    "Imagerie",
    "Un cliché normal n’exclut pas une cause bronchique.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Radiographie thoracique", "Scanner cérébral", "Échographie cervicale", "TEP-scanner")))
C(Carte("v71-204-36", "204-03", "signes", "Un nourrisson qui bleuit", "unique", 6,
    "Toux du nourrisson : quelle forme est un signe de gravité ?",
    ["La toux quinteuse asphyxiante"],
    ["Apnée", "Avant trois mois"],
    "Forme",
    "Elle fait évoquer une coqueluche et hospitaliser.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+La toux quinteuse asphyxiante", "La toux matinale grasse", "La toux du coucher", "La toux après le bain")))
C(Carte("v71-204-37", "204-03", "signes", "Du sang dans le mouchoir", "unique", 6,
    "Toux aiguë : quel signe d’alarme se voit dans les crachats ?",
    ["Une hémoptysie"],
    ["Rouge, aérée", "Radiographie rapide"],
    "Signe",
    "Une altération de l’état général est un autre signe d’alarme.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Une hémoptysie", "Un crachat mousseux de salive", "Un crachat clair", "Une odeur mentholée")))
C(Carte("v71-204-38", "204-04", "etiologies", "Le goutte-à-goutte de la gorge", "unique", 6,
    "Toux chronique au coucher, hemmage, nez bouché : quelle cause ORL ?",
    ["Rhinorrhée postérieure"],
    ["Mucus à l’arrière-gorge", "Lavages de nez, corticoïde nasal"],
    "Cause",
    "C’est une des trois grandes causes, avec l’asthme et le reflux.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+Rhinorrhée postérieure", "Otite séreuse", "Laryngocèle", "Hypertrophie des amygdales")))
C(Carte("v71-204-39", "204-03", "signes", "Le chant du coq manque", "unique", 6,
    "Nourrisson coqueluchoïde : quel type de toux impose l’hospitalisation ?",
    ["La toux quinteuse asphyxiante"],
    ["Avec cyanose ou apnée", "Avant 3 mois surtout"],
    "Toux",
    "Une coqueluche maligne est redoutée chez le tout-petit non vacciné.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 204 Toux", "https://www.splf.fr"), saisie=unique("+La toux quinteuse asphyxiante", "La toux du matin", "La toux grasse isolée", "La toux provoquée par le rire")))
