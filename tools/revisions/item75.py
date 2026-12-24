"""Item 75 · Addiction au tabac."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CUNEA = ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr")
HAS = ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours")
SPF = ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac")
CIRC = ("CIRC 2018 · Cancers attribuables au mode de vie en France", "https://gco.iarc.fr/includes/PAF/PAF_FR_report.pdf")

LOT = Lot(items=[75], theme={75: "psy"}, icone={75: "lungs"}, etiquette={75: "Tabac"})
C = LOT.cartes.append

C(Carte("taba-risques", "75-01", "complications", "Tabagisme actif, passif et in utero", "sort", 2,
    "Range ces risques : tabagisme in utero ou tabagisme passif de l’enfant ?",
    ["In utero : RCIU, prématurité ; passif : asthme, otites, mort subite"],
    ["Hématome rétroplacentaire", "Bronchiolites"],
    "Exposition",
    "Tabagisme actif : cancers, maladies cardiovasculaires, BPCO. Tabagisme in utero : grossesse extra-utérine, fausse couche, retard de croissance intra-utérin, prématurité, hématome rétroplacentaire, mort fœtale, mort inattendue du nourrisson. Tabagisme passif : chez l’enfant asthme, bronchiolites, otites, mort inattendue du nourrisson ; chez l’adulte cancer du poumon et maladie coronarienne.",
    CUNEA, saisie=tri("Tabagisme in utero", "Tabagisme passif de l’enfant", a=["Retard de croissance intra-utérin", "Hématome rétroplacentaire", "Prématurité"], b=["Otites à répétition", "Exacerbations d’asthme", "Bronchiolites"])))
C(Carte("taba-dependance", "75-02", "scores", "Évaluer la dépendance au tabac", "multi", 2,
    "Éléments du test de Fagerström les plus prédictifs de la dépendance ?",
    ["Délai de la première cigarette et nombre de cigarettes par jour"],
    ["Dépendance physique et comportementale", "Score de 0 à 10"],
    "Fagerström",
    "Le tabac entraîne une dépendance pharmacologique (nicotine : tolérance, sevrage, craving), comportementale (gestes, situations) et psychologique (gestion du stress et des émotions). Le test de Fagerström (6 questions, score 0 à 10) évalue la dépendance physique ; sa version courte retient le délai entre le réveil et la première cigarette (moins de 30 min : dépendance forte) et le nombre de cigarettes par jour.",
    HAS, saisie=multiple("+Délai de la première cigarette après le réveil", "+Nombre de cigarettes par jour", "Âge du début", "Marque de cigarettes", "Nombre de tentatives d’arrêt")))
C(Carte("taba-ecig", "75-03", "medicaments", "Cigarette électronique", "truefalse", 2,
    "Cigarette électronique : vrai ou faux ?",
    ["Aérosol d’un liquide chauffé, sans combustion, avec ou sans nicotine"],
    ["Pas de monoxyde de carbone", "Réduction des risques"],
    "Sans combustion",
    "La cigarette électronique chauffe un liquide (propylène glycol, glycérol, arômes, avec ou sans nicotine) produisant un aérosol inhalé, sans combustion : pas de monoxyde de carbone ni de goudrons, d’où une toxicité bien moindre que le tabac fumé, sans être nulle. Elle peut aider à l’arrêt ou à la réduction des risques chez un fumeur ; l’objectif reste l’arrêt du tabac, et l’usage double prolongé est à éviter.",
    CUNEA, saisie=vrai_faux("V Il n’y a pas de combustion | Il y a combustion du tabac", "V Le liquide peut contenir de la nicotine | Le liquide ne contient pas de nicotine", "F Elle produit autant de monoxyde de carbone que la cigarette | Elle ne produit pas de monoxyde de carbone", "V Elle peut aider un fumeur à arrêter | Elle empêche l’arrêt du tabac")))
C(Carte("taba-toxiques", "75-04", "mecanismes", "Toxicité des composants du tabac", "match", 2,
    "Associe chaque composant de la fumée à sa toxicité principale.",
    ["Nicotine : dépendance ; goudrons : cancers ; CO : hypoxie ; irritants : BPCO"],
    ["Nicotine non cancérigène", "Combustion"],
    "Composants",
    "Nicotine : responsable de la dépendance, effets cardiovasculaires (tachycardie, vasoconstriction), non cancérigène. Goudrons (hydrocarbures aromatiques polycycliques, nitrosamines) : cancérigènes. Monoxyde de carbone : se fixe sur l’hémoglobine (carboxyhémoglobine), hypoxie tissulaire, athérogenèse. Irritants et oxydants : inflammation bronchique, BPCO. Particules fines et métaux lourds.",
    CUNEA, saisie=appariement(("Nicotine", "Dépendance"), ("Goudrons", "Cancers"), ("Monoxyde de carbone", "Hypoxie tissulaire"), ("Irritants", "Inflammation bronchique"))))
C(Carte("taba-arteres", "75-05", "mecanismes", "Tabac et atteinte artérielle", "multi", 3,
    "Mécanismes de l’atteinte artérielle liée au tabac ?",
    ["Dysfonction endothéliale, vasoconstriction, thrombogénicité, inflammation"],
    ["Spasme coronaire", "Effet rapidement réversible"],
    "Thrombose",
    "Le tabac altère l’endothélium (moins de NO), favorise la vasoconstriction et le spasme, augmente la thrombogénicité (activation plaquettaire, fibrinogène, polyglobulie par le CO), entretient une inflammation, abaisse le HDL et oxyde le LDL. L’effet thrombotique explique la baisse rapide du risque d’infarctus après l’arrêt.",
    CUNEA, saisie=multiple("+Dysfonction endothéliale", "+Vasoconstriction", "+Activation plaquettaire", "+Inflammation", "Hypercoagulabilité par thrombopénie", "Augmentation du HDL")))
C(Carte("taba-mortalite-mondiale", "75-06", "sante-publique", "Tabac : âge de début et mortalité", "truefalse", 2,
    "Tabagisme : vrai ou faux ?",
    ["Début vers 14 ans ; un fumeur sur deux meurt d’une maladie du tabac ; 8 millions de décès mondiaux"],
    ["75 000 décès en France", "Une vie raccourcie d’environ 10 ans"],
    "Un sur deux",
    "L’expérimentation débute en moyenne vers 14 ans. Un fumeur régulier sur deux meurt d’une maladie liée au tabac, avec une perte d’environ 10 ans d’espérance de vie. Le tabac tue plus de 8 millions de personnes par an dans le monde et environ 75 000 en France.",
    SPF, saisie=vrai_faux("V Un fumeur sur deux meurt d’une maladie liée au tabac | Un fumeur sur vingt meurt d’une maladie liée au tabac", "V L’expérimentation commence souvent vers 14 ans | L’expérimentation commence souvent vers 25 ans", "F Le tabac tue environ 7 500 personnes par an en France | Le tabac tue environ 75 000 personnes par an en France", "V Le tabac fait plus de 8 millions de morts par an dans le monde | Le tabac fait environ 800 000 morts par an dans le monde")))
C(Carte("taba-tendances", "75-07", "sante-publique", "Tendances du tabagisme", "truefalse", 2,
    "Évolution du tabagisme en France : vrai ou faux ?",
    ["Baisse nette depuis 2016 ; environ un quart des adultes fument encore"],
    ["Paquet neutre, prix", "Mois sans tabac"],
    "Baisse",
    "La prévalence du tabagisme quotidien a nettement baissé depuis 2016 (paquet neutre, hausse des prix jusqu’à environ 10 € le paquet, remboursement des substituts, Mois sans tabac), pour atteindre environ un quart des 18-75 ans. La baisse marque le pas dans certains groupes, et les inégalités sociales persistent.",
    SPF, saisie=vrai_faux("V La prévalence a baissé depuis 2016 | La prévalence a augmenté depuis 2016", "V La hausse des prix y contribue | La hausse des prix n’y contribue pas", "F Plus de la moitié des adultes fument chaque jour | Environ un adulte sur quatre fume chaque jour", "V Les inégalités sociales persistent | Les inégalités sociales ont disparu")))
C(Carte("taba-sexe", "75-08", "sante-publique", "Tabagisme selon le sexe", "truefalse", 2,
    "Tabagisme chez les hommes et les femmes : vrai ou faux ?",
    ["Hommes plus fumeurs ; écart réduit ; cancer du poumon en hausse chez la femme"],
    ["Mortalité féminine", "Décalage historique"],
    "Écart réduit",
    "Les hommes fument davantage que les femmes, mais l’écart s’est réduit. Le tabagisme féminin, qui a augmenté plus tardivement, explique la forte hausse de l’incidence et de la mortalité du cancer du poumon et de la BPCO chez la femme.",
    SPF, saisie=vrai_faux("V Les hommes fument davantage | Les femmes fument davantage", "V L’écart entre sexes s’est réduit | L’écart entre sexes s’est creusé", "F Le cancer du poumon baisse fortement chez la femme | Le cancer du poumon augmente chez la femme", "V La BPCO augmente chez la femme | La BPCO diminue chez la femme")))
C(Carte("taba-jeunes", "75-09", "sante-publique", "Tabagisme des jeunes", "truefalse", 2,
    "Tabagisme des adolescents : vrai ou faux ?",
    ["Fortement en baisse ; dépendance rapide ; vapotage en hausse"],
    ["Interdiction de vente aux mineurs", "Expérimentation"],
    "Adolescence",
    "Le tabagisme quotidien à 17 ans a fortement diminué (environ 15 % en 2022 contre plus de 30 % au début des années 2000), tandis que l’usage de la cigarette électronique progresse. La dépendance s’installe rapidement à l’adolescence ; un début précoce prédit une consommation plus forte et un arrêt plus difficile. La vente aux mineurs est interdite.",
    SPF, saisie=vrai_faux("V Le tabagisme quotidien à 17 ans a baissé | Le tabagisme quotidien à 17 ans a augmenté", "V Un début précoce prédit une forte dépendance | Un début précoce protège de la dépendance", "F La vente de tabac aux mineurs est autorisée | La vente de tabac aux mineurs est interdite", "V Le vapotage progresse chez les jeunes | Le vapotage recule chez les jeunes")))
C(Carte("taba-grossesse", "75-10", "sante-publique", "Tabagisme pendant la grossesse", "truefalse", 2,
    "Tabac et grossesse en France : vrai ou faux ?",
    ["Environ une femme sur huit fume au 3e trimestre ; parmi les taux les plus élevés d’Europe"],
    ["Arrêt à tout moment bénéfique", "Substituts autorisés"],
    "Grossesse",
    "En France, environ 12 % des femmes fument encore au troisième trimestre de grossesse, l’un des taux les plus élevés d’Europe. L’arrêt est bénéfique à tout moment de la grossesse ; les substituts nicotiniques sont autorisés et préférables à la poursuite du tabac.",
    SPF, saisie=vrai_faux("V Environ une femme sur huit fume au 3e trimestre | Environ une femme sur deux fume au 3e trimestre", "V L’arrêt est utile à tout moment | L’arrêt est inutile après le 1er trimestre", "F Les substituts nicotiniques sont contre-indiqués pendant la grossesse | Les substituts nicotiniques sont autorisés pendant la grossesse", "F Il vaut mieux réduire que tenter d’arrêter | L’arrêt complet est préférable à la réduction")))
C(Carte("taba-modes", "75-11", "sante-publique", "Modes de consommation du tabac", "match", 2,
    "Associe chaque mode de consommation à sa particularité.",
    ["Cigarette roulée, narguilé, tabac chauffé, tabac à mâcher"],
    ["Aucun mode sans risque", "Monoxyde de carbone"],
    "Modes",
    "Cigarette manufacturée : mode majoritaire. Tabac à rouler : aussi ou plus toxique, souvent sans filtre efficace. Narguilé (chicha) : une séance expose à autant de monoxyde de carbone que des dizaines de cigarettes. Tabac chauffé : moins de combustion mais toxiques présents, pas d’intérêt démontré pour l’arrêt. Tabac à mâcher ou à priser : cancers de la bouche. Cigare et pipe : cancers des VADS.",
    CUNEA, saisie=appariement(("Narguilé", "Forte exposition au monoxyde de carbone"), ("Tabac à mâcher", "Cancers de la cavité buccale"), ("Tabac à rouler", "Toxicité au moins égale à la cigarette"), ("Tabac chauffé", "Toxiques présents malgré l’absence de flamme"))))
C(Carte("taba-cancers", "75-12", "sante-publique", "Cancers attribuables au tabac", "interval", 2,
    "Nombre annuel de nouveaux cancers attribuables au tabac en France ?",
    ["Environ 68 000, soit un cancer sur cinq"],
    ["Poumon, VADS, vessie", "Première cause évitable de cancer"],
    "Un sur cinq",
    "Le tabac est la première cause évitable de cancer en France : environ 68 000 nouveaux cas par an (2015), soit près de 20 % des cancers. Il est en cause dans les cancers du poumon (plus de 80 %), des VADS, de l’œsophage, de la vessie, du rein, du pancréas, de l’estomac, du foie, du col utérin, du côlon et dans les leucémies myéloïdes.",
    CIRC, saisie=intervalle("Cancers attribuables", 60000, 75000, 10000, 150000, 5000, "cas par an")))
C(Carte("taba-part-deces", "75-13", "sante-publique", "Part du tabac dans la mortalité française", "interval", 2,
    "Part des décès attribuables au tabac en France ?",
    ["Environ 13 %"],
    ["Environ 75 000 décès par an", "Première cause de mortalité évitable"],
    "13 %",
    "Le tabac cause environ 75 000 décès par an en France, soit environ 13 % des décès : c’est la première cause de mortalité évitable, devant l’alcool. Ces décès sont surtout dus aux cancers, aux maladies cardiovasculaires et aux maladies respiratoires.",
    SPF, saisie=intervalle("Part des décès", 10, 15, 0, 50, 1, "%")))
C(Carte("taba-mortalite-active", "75-14", "sante-publique", "Mortalité du tabagisme actif", "multi", 2,
    "Principales causes de décès liées au tabagisme actif ?",
    ["Cancers, maladies cardiovasculaires, maladies respiratoires"],
    ["Oncologie", "Atteinte respiratoire"],
    "Première cause évitable",
    "Les décès attribuables au tabagisme actif sont dus surtout aux cancers (poumon en premier), puis aux maladies cardiovasculaires (infarctus, AVC, artériopathie) et aux maladies respiratoires (BPCO). Le risque augmente surtout avec la durée du tabagisme, plus encore qu’avec la quantité.",
    SPF, saisie=multiple("+Cancer du poumon", "+Infarctus du myocarde", "+BPCO", "+Artériopathie des membres inférieurs", "Maladie d’Alzheimer en premier", "Parkinson")))
C(Carte("taba-cardio", "75-15", "sante-publique", "Tabac et mortalité cardiovasculaire", "truefalse", 2,
    "Tabac et risque cardiovasculaire : vrai ou faux ?",
    ["Pas de seuil sans risque ; risque élevé chez le jeune ; baisse rapide à l’arrêt"],
    ["Quelques cigarettes suffisent", "Infarctus du sujet jeune"],
    "Pas de seuil",
    "Le risque cardiovasculaire augmente dès quelques cigarettes par jour, sans seuil sans danger : réduire n’annule pas le risque. Le tabac est le principal facteur de risque de l’infarctus avant 45 ans (risque multiplié par 5 environ). L’arrêt diminue le risque d’infarctus de moitié en un an environ.",
    CUNEA, saisie=vrai_faux("V Une à cinq cigarettes par jour augmentent le risque | Une à cinq cigarettes par jour sont sans risque", "V Le risque relatif est plus élevé chez le jeune | Le risque relatif est plus faible chez le jeune", "F Réduire de moitié annule le risque | Réduire de moitié n’annule pas le risque", "V Le risque baisse rapidement après l’arrêt | Le risque ne baisse qu’après 20 ans d’arrêt")))
C(Carte("taba-maladies", "75-16", "sante-publique", "Fractions attribuables au tabac", "match", 3,
    "Associe chaque maladie à la part attribuable au tabac.",
    ["Cancer du poumon plus de 80 %, BPCO environ 80 %, cancer de la vessie environ 50 %"],
    ["Fraction attribuable", "Épidémiologie"],
    "Fraction",
    "Part attribuable au tabac : plus de 80 % des cancers du poumon, environ 80 % des BPCO, environ la moitié des cancers de la vessie, la grande majorité des cancers des VADS (avec l’alcool), une part importante des infarctus du sujet jeune et des artériopathies des membres inférieurs.",
    CUNEA, saisie=appariement(("Cancer du poumon", "Plus de 80 %"), ("BPCO", "Environ 80 %"), ("Cancer de la vessie", "Environ 50 %"))))
C(Carte("taba-passif", "75-17", "sante-publique", "Sur-risque du tabagisme passif", "truefalse", 2,
    "Tabagisme passif chez l’adulte : vrai ou faux ?",
    ["Sur-risque d’environ 25 % de cancer du poumon et de maladie coronarienne"],
    ["Conjoint fumeur", "Interdiction dans les lieux publics"],
    "25 %",
    "Le tabagisme passif augmente d’environ 25 % le risque de cancer du poumon et d’environ 25 à 30 % le risque de maladie coronarienne chez l’adulte non fumeur exposé (conjoint fumeur, travail). L’interdiction de fumer dans les lieux publics a réduit les hospitalisations pour infarctus.",
    CUNEA, saisie=vrai_faux("V Le risque de cancer du poumon augmente d’environ 25 % | Le risque de cancer du poumon est multiplié par 10", "V Le risque coronarien augmente | Le risque coronarien est inchangé", "F Le tabagisme passif est sans risque cardiovasculaire | Le tabagisme passif augmente le risque cardiovasculaire", "V L’interdiction dans les lieux publics a réduit les infarctus | L’interdiction dans les lieux publics n’a pas réduit les infarctus")))
C(Carte("taba-csp", "75-18", "sante-publique", "Tabac et catégories socioprofessionnelles", "single", 2,
    "Groupe où la prévalence du tabagisme est la plus élevée en France ?",
    ["Personnes au chômage"],
    ["Ouvriers, faibles revenus", "Inégalités sociales de santé"],
    "Gradient social",
    "Le tabagisme suit un fort gradient social : il est plus fréquent chez les personnes au chômage (environ 4 sur 10), les ouvriers, les personnes aux revenus ou au niveau de diplôme les plus faibles. Il contribue largement aux inégalités sociales de santé.",
    SPF, saisie=unique("+Personnes au chômage", "Cadres", "Retraités", "Étudiants en santé")))
C(Carte("taba-depister", "75-19", "prises-en-charge", "Dépister le tabagisme", "truefalse", 1,
    "Dépistage du tabagisme : vrai ou faux ?",
    ["Demander systématiquement à chaque patient s’il fume, et le noter"],
    ["Conseil minimal", "CO expiré"],
    "Systématique",
    "Tout professionnel de santé doit demander systématiquement à chaque patient s’il fume (tabac et autres produits), le noter dans le dossier et le réévaluer régulièrement. Le conseil minimal suit : « Fumez-vous ? », puis « Souhaitez-vous arrêter ? ». La mesure du CO expiré objective et motive.",
    HAS, saisie=vrai_faux("V La question est posée à chaque patient | La question est réservée aux patients symptomatiques", "V Le statut est noté dans le dossier | Le statut n’est pas noté dans le dossier", "F On attend que le patient en parle | On pose la question sans attendre que le patient en parle", "V Le CO expiré peut être mesuré | Le CO expiré ne peut pas être mesuré en consultation")))
C(Carte("taba-diag-dependance", "75-20", "scores", "Diagnostic de la dépendance au tabac", "truefalse", 2,
    "Diagnostic de la dépendance au tabac : vrai ou faux ?",
    ["Critères CIM-11 ou DSM-5 ; sévérité par Fagerström"],
    ["Craving", "Échecs d’arrêt"],
    "Critères",
    "Le trouble de l’usage du tabac se diagnostique avec les critères CIM-11 (dépendance) ou DSM-5 (au moins 2 critères sur 11 : perte de contrôle, craving, échecs d’arrêt, tolérance, sevrage, poursuite malgré les dommages…). Le test de Fagerström en mesure l’intensité et guide la dose de substituts.",
    CUNEA, saisie=vrai_faux("V Le craving est un critère | Le craving est sans valeur diagnostique", "V Le Fagerström mesure l’intensité | Le Fagerström pose le diagnostic de BPCO", "F Le dosage de cotinine pose le diagnostic | Le diagnostic de dépendance est clinique", "V Des échecs d’arrêt répétés sont un critère | Des échecs d’arrêt répétés excluent une dépendance")))
C(Carte("taba-sevrage", "75-21", "signes", "Syndrome de sevrage tabagique", "multi", 1,
    "Signes du sevrage en tabac ?",
    ["Irritabilité, anxiété, humeur dépressive, insomnie, faim, craving"],
    ["Pic la première semaine", "Prise de poids"],
    "Sevrage",
    "Le sevrage nicotinique apparaît dans les 24 h : craving, irritabilité, anxiété, humeur dépressive, troubles de la concentration, agitation, insomnie, augmentation de l’appétit et prise de poids. Il culmine la première semaine et s’atténue en 2 à 4 semaines ; il est prévenu par des substituts à dose suffisante.",
    CUNEA, saisie=multiple("+Irritabilité", "+Augmentation de l’appétit", "+Troubles du sommeil", "+Craving", "Convulsions", "Hallucinations")))
C(Carte("taba-complications", "75-22", "complications", "Complications non psychiatriques du tabac", "multi", 2,
    "Complications médicales du tabagisme hors cancers et cardiovasculaire ?",
    ["BPCO, ulcère, maladie de Crohn, ostéoporose, infertilité, complications opératoires"],
    ["Parodontopathies", "Atteintes oculaires"],
    "Systémique",
    "Outre les cancers et les maladies cardiovasculaires : BPCO, aggravation de l’asthme, pneumothorax, ulcère gastroduodénal, maladie de Crohn (aggravation), ostéoporose, infertilité et dysfonction érectile, complications de grossesse, retards de cicatrisation et complications postopératoires, parodontopathies, DMLA et cataracte, vieillissement cutané, diabète de type 2.",
    CUNEA, saisie=multiple("+Maladie de Crohn aggravée", "+Dysfonction érectile", "+Complications postopératoires", "+DMLA", "Rectocolite hémorragique aggravée", "Hypertension intracrânienne")))
C(Carte("taba-comorbidites", "75-23", "maladies", "Comorbidités psychiatriques et addictives", "truefalse", 2,
    "Tabac et troubles psychiatriques : vrai ou faux ?",
    ["Tabagisme très fréquent dans la schizophrénie, la dépression, les autres addictions"],
    ["Arrêt possible et bénéfique", "Interactions avec la clozapine"],
    "Comorbidité",
    "Le tabagisme est beaucoup plus fréquent chez les personnes souffrant de schizophrénie (plus de la moitié), de trouble bipolaire, de dépression, de troubles anxieux et d’autres addictions (alcool, cannabis). L’arrêt n’aggrave pas le trouble psychiatrique et améliore l’humeur ; il modifie le métabolisme de certains psychotropes (clozapine, olanzapine : hausse des taux à l’arrêt).",
    CUNEA, saisie=vrai_faux("V Le tabagisme est très fréquent dans la schizophrénie | Le tabagisme est rare dans la schizophrénie", "F L’arrêt aggrave la dépression | L’arrêt n’aggrave pas la dépression", "V L’arrêt augmente les taux de clozapine | L’arrêt diminue les taux de clozapine", "V L’association à l’alcool est fréquente | L’association à l’alcool est rare")))
C(Carte("taba-conseil", "75-24", "prises-en-charge", "Proposer l’arrêt à chaque contact", "single", 1,
    "Quand proposer une aide à l’arrêt du tabac ?",
    ["À chaque contact avec un professionnel de santé"],
    ["Conseil minimal", "Pas d’attente de motivation"],
    "Opportunité systématique",
    "Une aide à l’arrêt doit être proposée à chaque contact avec un professionnel de santé, quelle que soit la motivation exprimée (conseil minimal), et particulièrement lors des moments favorables : grossesse, projet chirurgical, hospitalisation, événement cardiovasculaire ou respiratoire, diagnostic de cancer.",
    HAS, saisie=unique("+À chaque contact", "Seulement si le patient le demande", "Seulement après un infarctus", "Une fois par an")))
C(Carte("taba-prevention", "75-25", "sante-publique", "Prévention du tabagisme", "sort", 2,
    "Range ces mesures : prévention primaire ou secondaire ?",
    ["Primaire : prix, paquet neutre, mineurs ; secondaire : repérage et aide à l’arrêt"],
    ["Loi Évin", "Interdiction dans les lieux publics"],
    "Niveau",
    "Prévention primaire (éviter l’entrée dans le tabagisme) : hausse des prix, paquet neutre, interdiction de la publicité (loi Évin) et de la vente aux mineurs, interdiction de fumer dans les lieux publics, éducation et campagnes. Prévention secondaire : repérage précoce des fumeurs et aide à l’arrêt (conseil minimal, traitements, Mois sans tabac).",
    SPF, saisie=tri("Prévention primaire", "Prévention secondaire", a=["Hausse du prix du paquet", "Paquet neutre", "Interdiction de vente aux mineurs"], b=["Conseil minimal d’arrêt", "Prescription de substituts", "Consultation de tabacologie"])))
C(Carte("taba-tns", "75-26", "medicaments", "Substituts nicotiniques", "truefalse", 1,
    "Substituts nicotiniques : vrai ou faux ?",
    ["Patch + forme orale, dose adaptée au sevrage ; remboursés"],
    ["Sous-dosage fréquent", "Possibles en cas de cardiopathie"],
    "Dose suffisante",
    "Les substituts nicotiniques (patchs, gommes, comprimés, pastilles, inhaleur, spray) sont un traitement de première intention, remboursés sur prescription par médecins, sages-femmes, infirmiers, kinésithérapeutes et dentistes. Associer un patch et une forme orale est plus efficace ; la dose est adaptée aux signes de sous-dosage (craving) ou de surdosage, durée de 3 mois ou plus. Ils sont possibles chez le coronarien et la femme enceinte.",
    HAS, saisie=vrai_faux("V L’association patch et forme orale est plus efficace | Le patch est plus efficace que l’association", "V La dose s’adapte aux signes de sous-dosage | La dose est fixe quels que soient les symptômes", "F Ils sont contre-indiqués après un infarctus | Ils sont utilisables après un infarctus", "V Ils sont remboursés | Ils ne sont pas remboursés")))
C(Carte("taba-non-pharma", "75-26", "prises-en-charge", "Aides non médicamenteuses", "multi", 2,
    "Aides non médicamenteuses validées pour arrêter de fumer ?",
    ["Thérapie cognitivo-comportementale, entretien motivationnel, accompagnement"],
    ["Associées aux traitements", "Tabac info service"],
    "Soutien",
    "Les thérapies cognitivo-comportementales, l’entretien motivationnel et l’accompagnement individuel ou téléphonique (Tabac info service) augmentent les chances d’arrêt, surtout associés à un traitement pharmacologique. L’hypnose, l’acupuncture et l’auriculothérapie n’ont pas d’efficacité démontrée.",
    HAS, saisie=multiple("+Thérapie cognitivo-comportementale", "+Entretien motivationnel", "+Accompagnement téléphonique", "Acupuncture", "Hypnose")))
C(Carte("taba-tis", "75-27", "sante-publique", "Outils institutionnels d’aide à l’arrêt", "single", 1,
    "Numéro national de Tabac info service ?",
    ["39 89"],
    ["Tabacologues au téléphone", "Application, Mois sans tabac"],
    "Numéro à quatre chiffres",
    "Tabac info service : ligne téléphonique 39 89 (tabacologues, suivi personnalisé), site et application d’accompagnement. L’opération Mois sans tabac a lieu chaque année en novembre ; les substituts nicotiniques sont remboursés sur prescription.",
    SPF, saisie=unique("+39 89", "3114", "15", "119")))
C(Carte("taba-evenement-aigu", "75-28", "prises-en-charge", "Arrêt après un événement aigu", "truefalse", 2,
    "Fumeur hospitalisé pour infarctus : vrai ou faux ?",
    ["Arrêt complet immédiat, substituts possibles, réadaptation cardiaque"],
    ["Moment favorable", "Bénéfice majeur"],
    "Moment clé",
    "Après un infarctus ou une exacerbation de BPCO, l’arrêt complet du tabac est le traitement le plus efficace en prévention secondaire (réduction de la mortalité de l’ordre d’un tiers après infarctus). L’hospitalisation est un moment favorable : substituts nicotiniques à dose suffisante (non contre-indiqués), accompagnement, poursuite en réadaptation cardiaque ou respiratoire et consultation de tabacologie.",
    CUNEA, saisie=vrai_faux("V Les substituts nicotiniques sont possibles après infarctus | Les substituts nicotiniques sont contre-indiqués après infarctus", "V L’arrêt réduit fortement la mortalité | L’arrêt n’a pas d’effet sur la mortalité", "F Réduire de moitié suffit | Réduire de moitié ne suffit pas", "V La réadaptation cardiaque poursuit l’accompagnement | La réadaptation cardiaque ignore le tabac")))
C(Carte("taba-terrain", "75-29", "prises-en-charge", "Rechercher les comorbidités du fumeur", "multi", 2,
    "Comorbidités à rechercher chez un fumeur à 30 paquets-années ?",
    ["BPCO (spirométrie), risque cardiovasculaire, cancers des VADS, alcool"],
    ["Dépistage du cancer du poumon discuté", "VADS"],
    "Terrain",
    "Chez le fumeur, rechercher selon le terrain : BPCO (spirométrie), facteurs de risque et atteintes cardiovasculaires (pression artérielle, lipides, glycémie, IPS), lésions des VADS (examen buccal, ORL), consommation d’alcool et de cannabis, troubles anxieux ou dépressifs. Le dépistage du cancer du poumon par scanner faible dose est en cours d’évaluation en France.",
    CUNEA, saisie=multiple("+Spirométrie", "+Bilan lipidique et glycémie", "+Examen de la cavité buccale", "+Consommation d’alcool", "Coloscopie annuelle", "Échographie thyroïdienne")))
C(Carte("taba-rechute", "75-30", "prises-en-charge", "Rechutes et long terme", "truefalse", 2,
    "Arrêt du tabac à long terme : vrai ou faux ?",
    ["Rechutes fréquentes, plusieurs tentatives souvent nécessaires, reproposer l’aide"],
    ["Ne pas culpabiliser", "Prise de poids"],
    "Rechute",
    "Les rechutes sont la règle : plusieurs tentatives sont souvent nécessaires avant un arrêt durable. Il faut reproposer systématiquement une aide, analyser les circonstances de la rechute sans culpabiliser, prévenir la prise de poids (environ 4 à 5 kg en moyenne), suivre au moins 6 mois.",
    HAS, saisie=vrai_faux("V Les rechutes sont fréquentes | Les rechutes sont exceptionnelles", "V L’aide est reproposée après une rechute | L’aide n’est plus proposée après une rechute", "F Une rechute signe l’échec définitif | Une rechute fait partie du parcours d’arrêt", "V Une prise de poids modérée est fréquente | Une prise de poids est exceptionnelle")))
C(Carte("taba-varenicline", "75-31", "medicaments", "Médicaments autres que les substituts", "match", 2,
    "Associe chaque médicament d’aide à l’arrêt à son mécanisme ou sa contre-indication.",
    ["Varénicline : agoniste partiel nicotinique ; bupropion : contre-indiqué si épilepsie"],
    ["Deuxième intention en France", "Durée 12 semaines"],
    "Varénicline",
    "Varénicline : agoniste partiel des récepteurs nicotiniques α4β2, efficace (au moins autant que l’association de substituts), nausées fréquentes ; en France, la HAS (2014) la place en deuxième intention après les substituts, alors que plusieurs recommandations internationales la proposent en première intention. Bupropion : inhibiteur de la recapture de la dopamine et de la noradrénaline, troisième intention, contre-indiqué en cas d’épilepsie, de trouble bipolaire ou de trouble du comportement alimentaire.",
    HAS, saisie=appariement(("Varénicline", "Agoniste partiel nicotinique"), ("Bupropion", "Contre-indiqué en cas d’épilepsie"), ("Substituts nicotiniques", "Première intention en France"))))
C(Carte("taba-tabacologie", "75-32", "prises-en-charge", "Adresser en consultation de tabacologie", "multi", 2,
    "Indications d’une consultation de tabacologie ?",
    ["Échecs répétés, forte dépendance, comorbidités, grossesse"],
    ["Polyaddiction", "Maladie grave liée au tabac"],
    "Recours",
    "Adresser en tabacologie : échecs répétés malgré un traitement bien conduit, dépendance très forte, comorbidités psychiatriques ou autres addictions, grossesse, maladie grave liée au tabac (cancer, artériopathie, BPCO sévère), demande du patient.",
    HAS, saisie=multiple("+Échecs répétés malgré traitement", "+Comorbidité psychiatrique", "+Grossesse", "+Dépendance associée à l’alcool", "Premier conseil d’arrêt", "Consommation de 2 cigarettes par semaine")))
C(Carte("taba-ancien", "75-31", "medicaments", "Ancienne règle ou règle actuelle ?", "sort", 3,
    "Substituts nicotiniques : ancienne règle ou règle actuelle ?",
    ["Substituts désormais remboursés, associés, possibles en cas de grossesse et cardiopathie"],
    ["Forfait de 150 € remplacé", "Patch et forme orale"],
    "Évolution",
    "Évolutions à connaître : les substituts nicotiniques, autrefois couverts par un forfait annuel limité, sont remboursés comme des médicaments depuis 2019 ; l’association de plusieurs formes est désormais recommandée ; les substituts ne sont plus considérés comme contre-indiqués après infarctus ou pendant la grossesse ; la varénicline, retirée en 2021 pour une impureté, est de nouveau disponible (spécialité de référence et génériques).",
    HAS, saisie=tri("Ancienne règle", "Règle actuelle", a=["Forfait annuel limité pour les substituts", "Substituts contre-indiqués après infarctus"], b=["Substituts remboursés comme médicaments", "Association patch et forme orale", "Substituts possibles pendant la grossesse"])))

# Reprise de l’historique des anciennes cartes de l’item (retirées avant la révision).
HISTORIQUE = {
    "taba-ecig": "edn-075-03-v58",
    "taba-risques": "lot-075-01",
    "taba-dependance": "lot-075-02",
    "taba-toxiques": "lot-075-04",
    "taba-arteres": "lot-075-05",
    "taba-modes": "lot-075-11",
    "taba-mortalite-active": "lot-075-14",
    "taba-cardio": "lot-075-15",
    "taba-maladies": "lot-075-16",
    "taba-passif": "lot-075-17",
    "taba-depister": "lot-075-19",
    "taba-diag-dependance": "lot-075-20",
    "taba-sevrage": "lot-075-21",
    "taba-complications": "lot-075-22",
    "taba-comorbidites": "lot-075-23",
    "taba-conseil": "lot-075-24",
    "taba-prevention": "lot-075-25",
    "taba-tns": "lot-075-26",
    "taba-tis": "lot-075-27",
    "taba-evenement-aigu": "lot-075-28",
    "taba-terrain": "lot-075-29",
    "taba-rechute": "lot-075-30",
    "taba-varenicline": "lot-075-31"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("taba-w-contact", "75-24", "prises-en-charge", "Proposition d’aide à l’arrêt", "single", 6,
    "Conseil minimal d’aide à l’arrêt du tabac : question à poser au fumeur ?",
    ["Souhaitez-vous arrêter de fumer ?"],
    ["Intervention brève", "Chaque contact", "Documentation"],
    "Conseil minimal",
    "Conseil minimal : demander si le patient fume, puis s’il souhaite arrêter, et lui remettre une documentation ; à proposer à chaque contact avec un professionnel de santé, quel que soit le motif.",
    HAS, saisie=unique("+Souhaitez-vous arrêter de fumer ?", "Pourquoi fumez-vous ?", "Combien coûtent vos cigarettes ?", "Depuis quand vos parents fument-ils ?")))
C(Carte("taba-w-prev", "75-25", "sante-publique", "Prévention du tabagisme", "single", 6,
    "Prévention primaire du tabagisme : mesure la plus efficace à l’échelle d’une population ?",
    ["Augmentation du prix du tabac"],
    ["Taxes", "Jeunes", "Accessibilité"],
    "Mesure économique",
    "Prévention primaire : hausse des prix (mesure la plus efficace), interdiction de vente aux mineurs, paquet neutre, interdiction de fumer dans les lieux publics, campagnes. Secondaire : aide à l’arrêt précoce.",
    SPF, saisie=unique("+Augmentation du prix du tabac", "Substituts nicotiniques", "Dépistage du cancer", "Radiographie thoracique des fumeurs")))
C(Carte("taba-w-tis", "75-27", "sante-publique", "Tabac info service", "single", 6,
    "Tabac info service : prestation proposée ?",
    ["Accompagnement par un tabacologue"],
    ["Téléphone", "Application", "Gratuit"],
    "Outil institutionnel",
    "Tabac info service (39 89, site, application) : information et accompagnement gratuit par des tabacologues. Autres outils : Mois sans tabac (novembre), remboursement des substituts nicotiniques.",
    SPF, saisie=unique("+Accompagnement par un tabacologue", "Vente de substituts", "Prescription de varénicline", "Remboursement des cigarettes électroniques")))
C(Carte("taba-w-dep", "75-19", "signes", "Dépistage du tabagisme", "single", 6,
    "Dépistage du tabagisme : unité quantifiant la consommation cumulée ?",
    ["Paquets-années"],
    ["Cumul", "20 cigarettes", "Durée"],
    "Unité",
    "Dépistage systématique du tabagisme : demander à tout patient s’il fume, quantifier en paquets-années (nombre de paquets par jour × années), évaluer la dépendance (Fagerström) et la motivation.",
    HAS, saisie=unique("+Paquets-années", "Grammes par jour", "Unités d’alcool", "Milligrammes de nicotine par litre")))
C(Carte("taba-w-fag", "75-20", "scores", "Diagnostic de la dépendance", "single", 6,
    "Test de Fagerström simplifié : question la plus prédictive de la dépendance ?",
    ["Délai de la première cigarette au réveil"],
    ["Matin", "Minutes", "Besoin"],
    "Item clé",
    "Fagerström simplifié : délai entre le réveil et la première cigarette (< 5 min = forte dépendance) et nombre de cigarettes par jour. Dépendance : critères CIM-11 ou DSM-5 du trouble de l’usage.",
    CUNEA, saisie=unique("+Délai de la première cigarette au réveil", "Marque de cigarettes", "Âge de début", "Nombre de tentatives d’arrêt antérieures")))
C(Carte("taba-w-sevr", "75-21", "signes", "Sevrage en tabac", "single", 6,
    "Sevrage tabagique : symptôme fréquent ?",
    ["Irritabilité"],
    ["Manque", "Nicotine", "Humeur"],
    "Signe psychique",
    "Sevrage en nicotine : irritabilité, anxiété, humeur dépressive, troubles de la concentration, insomnie, augmentation de l’appétit (prise de poids), craving ; signes de sous-dosage en substituts.",
    CUNEA, saisie=unique("+Irritabilité", "Hypersomnie", "Perte d’appétit", "Diarrhée sanglante")))
C(Carte("taba-w-comp", "75-22", "complications", "Complications médicales du tabagisme", "single", 6,
    "Maladie inflammatoire intestinale aggravée par le tabac ?",
    ["Maladie de Crohn"],
    ["Iléon", "Récidive", "Protecteur pour la RCH"],
    "MICI",
    "Tabac : aggrave la maladie de Crohn (protège paradoxalement de la RCH) ; autres complications non cancéreuses non cardiovasculaires : BPCO, ulcère, ostéoporose, retard de cicatrisation, DMLA, cataracte.",
    CUNEA, saisie=unique("+Maladie de Crohn", "Rectocolite hémorragique", "Colite microscopique", "Maladie cœliaque de l’adulte")))
C(Carte("taba-w-utero", "75-01", "complications", "Tabagisme in utero", "single", 6,
    "Tabagisme pendant la grossesse : complication fœtale principale ?",
    ["Retard de croissance intra-utérin"],
    ["Hypotrophie", "Monoxyde de carbone", "Placenta"],
    "Développement fœtal",
    "Tabagisme in utero : RCIU, prématurité, hématome rétroplacentaire, placenta prævia, mort fœtale ; mort inattendue du nourrisson et asthme après la naissance.",
    CUNEA, saisie=unique("+Retard de croissance intra-utérin", "Macrosomie", "Hydramnios", "Malformation cardiaque conotroncale")))
C(Carte("taba-w-types", "75-02", "mecanismes", "Types de dépendance au tabac", "single", 6,
    "Dépendance au tabac : trois composantes ?",
    ["Pharmacologique, comportementale, psychologique"],
    ["Nicotine", "Habitudes", "Gestuelle"],
    "Composantes",
    "Dépendance tabagique : pharmacologique (nicotine), comportementale (gestes, situations associées) et psychologique (gestion du stress, plaisir) ; évaluée par le Fagerström et l’entretien.",
    CUNEA, saisie=unique("+Pharmacologique, comportementale, psychologique", "Génétique, hormonale, virale", "Respiratoire, cardiaque, digestive", "Familiale, scolaire, professionnelle et sociale")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("taba-q-sev1", "075-21", "signes", "Sevrage : délai", "single", 4,
    "Sevrage nicotinique : délai d’apparition après la dernière cigarette ?",
    ["Dans les 24 heures"],
    ["Précoce", "Nicotine", "Manque"],
    "Délai",
    "Le sevrage nicotinique apparaît dans les 24 h (irritabilité, anxiété, humeur dépressive, insomnie, augmentation de l’appétit, craving, difficultés de concentration), culmine les premiers jours et s’atténue en 2 à 4 semaines ; il est prévenu par des substituts à dose suffisante.",
    CUNEA, saisie=unique("+Dans les 24 heures", "Après une semaine", "Après un mois", "Après six mois d’arrêt")))
C(Carte("taba-q-sev2", "075-21", "signes", "Sevrage : durée", "single", 5,
    "Signes de sevrage tabagique : durée habituelle avant atténuation ?",
    ["2 à 4 semaines"],
    ["Évolution", "Décroissance", "Craving"],
    "Durée",
    "Les signes de sevrage nicotinique s’atténuent en 2 à 4 semaines ; la prise de poids et le craving peuvent persister plus longtemps.",
    CUNEA, saisie=unique("+2 à 4 semaines", "48 heures", "Environ six mois", "2 ans et demi")))
C(Carte("taba-q-tis1", "075-27", "methodologie", "Mois sans tabac", "single", 3,
    "Opération nationale « Mois sans tabac » : mois de l’année ?",
    ["Novembre"],
    ["Défi collectif", "Annuel", "Automne"],
    "Calendrier",
    "Mois sans tabac a lieu chaque année en novembre ; Tabac info service (39 89, site et application) propose un accompagnement gratuit par des tabacologues ; les substituts nicotiniques sont remboursés sur prescription.",
    SPF, saisie=unique("+Novembre", "Janvier", "Mai", "Juillet et août")))
C(Carte("taba-q-tis2", "075-27", "medicaments", "Substituts remboursés", "truefalse", 4,
    "Aide au sevrage tabagique en France : vrai ou faux ?",
    ["Outils institutionnels"],
    ["Prescription", "Gratuit"],
    "Ressources",
    "Les substituts nicotiniques sont remboursés sur prescription (médecin, sage-femme, infirmier, kinésithérapeute, dentiste) ; Tabac info service est gratuit.",
    SPF, saisie=vrai_faux("V Les substituts nicotiniques sont remboursés sur prescription | Les substituts nicotiniques ne sont pas remboursés",
                          "V Un infirmier peut prescrire des substituts nicotiniques | Un infirmier ne peut pas prescrire de substituts nicotiniques",
                          "F Tabac info service est un service payant | Tabac info service est gratuit")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("taba-j-tt1", "075-26", "medicaments", "Tabac : varénicline", "single", 5,
    "Sevrage tabagique : place de la varénicline ?",
    ["Possible en première intention"],
    ["Agoniste partiel", "Nicotinique"],
    "Traitement",
    "Substituts nicotiniques et varénicline sont des traitements de première intention, remboursés sur prescription ; bupropion en seconde intention. Associer un accompagnement (entretien motivationnel, TCC).",
    HAS, saisie=unique("+Possible en première intention", "Après échec du bupropion", "Réservée aux femmes enceintes", "Seulement en milieu hospitalier")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("taba-h-prev1", "075-25", "methodologie", "Tabac : prévention", "truefalse", 5,
    "Prévention du tabagisme : vrai ou faux ?",
    ["Paquet neutre relève de la prévention primaire"],
    ["Entrée", "Repérage"],
    "Niveaux",
    "Primaire (éviter l’entrée dans le tabagisme) : prix, paquet neutre, interdiction de vente aux mineurs, interdiction de fumer dans les lieux publics. Secondaire : repérage et aide à l’arrêt à chaque contact, quelle que soit la motivation.",
    HAS, saisie=vrai_faux("V L’interdiction de vente aux mineurs est une prévention primaire | L’interdiction de vente aux mineurs est une prévention tertiaire",
                          "V Le repérage du fumeur en consultation est une prévention secondaire | Le repérage du fumeur en consultation est une prévention primaire",
                          "F L’aide à l’arrêt se propose seulement aux fumeurs motivés | L’aide à l’arrêt se propose quelle que soit la motivation")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("taba-g-comp1", "075-22", "complications", "Tabac : os", "single", 5,
    "Complication osseuse favorisée par le tabagisme ?",
    ["Ostéoporose"],
    ["Fracture", "Densité"],
    "Complication",
    "Complications non cancéreuses et non cardiovasculaires du tabac : BPCO, infections respiratoires, ulcère, maladie de Crohn, ostéoporose, retard de cicatrisation, infertilité, complications de grossesse, DMLA, cataracte, vieillissement cutané.",
    SPF, saisie=unique("+Ostéoporose", "Ostéomalacie", "Maladie de Paget", "Ostéonécrose")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("taba-f-dep1", "075-19", "methodologie", "Dépistage tabac : conseil minimal", "single", 5,
    "Patient fumeur repéré en consultation : question du conseil minimal ?",
    ["Souhaitez-vous arrêter de fumer ?"],
    ["Motivation", "Intervention brève"],
    "Conseil",
    "Dépistage : demander à chaque patient s’il fume, noter le statut et le réévaluer régulièrement ; conseil minimal : « Fumez-vous ? » puis « Souhaitez-vous arrêter ? », remise d’une brochure, proposition d’aide ; quantifier en paquets-années.",
    HAS, saisie=unique("+Souhaitez-vous arrêter de fumer ?", "Combien coûtent vos cigarettes ?", "Depuis quand fumez-vous ?", "Fumez-vous le matin ?")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("taba-e-fag1", "075-02", "scores", "Fagerström : physique", "single", 3,
    "Test de Fagerström : quelle dépendance évalue-t-il ?",
    ["Physique"],
    ["Nicotine", "Score sur 10", "Réveil"],
    "Dépendance",
    "Le test de Fagerström (score 0 à 10) évalue la dépendance physique à la nicotine ; sa version courte retient le délai entre le réveil et la première cigarette et le nombre de cigarettes par jour.",
    HAS, saisie=unique("+Physique", "Psychologique", "Comportementale", "Sociale")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("add-m-dep1", "075-20", "scores", "Trouble de l’usage DSM-5", "multiple", 5,
    "Trouble de l’usage (DSM-5) : critères ?",
    ["Craving", "Perte de contrôle", "Tolérance", "Poursuite malgré les dommages"],
    ["Sévérité", "Sevrage"],
    "Critères",
    "Critères DSM-5 du trouble de l’usage (11 critères, sévérité selon le nombre) : perte de contrôle, craving, tolérance, sevrage, temps passé, abandon d’activités, poursuite malgré les dommages… Le test de Fagerström évalue la dépendance au tabac et guide la dose de substituts.",
    CUNEA, saisie=multiple("+Craving", "+Perte de contrôle", "+Tolérance", "+Poursuite malgré les dommages", "Consommation festive rare", "Âge de début")))
C(Carte("add-m-dep2", "075-20", "scores", "Test de Fagerström", "single", 5,
    "Test de Fagerström : utilité ?",
    ["Doser les substituts"],
    ["Nicotine", "Dépendance"],
    "Utilité",
    "Le test de Fagerström évalue la dépendance physique à la nicotine et guide la dose de substituts nicotiniques.",
    HAS, saisie=unique("+Doser les substituts", "Dépister le cancer", "Mesurer le CO expiré", "Évaluer l’anxiété")))

# --- couverture 2026-12 (vague 16) ---

# --- couverture 2026-12 (vague 17) ---
C(Carte("taba-t-ris1", "075-01", "complications", "Risques du tabagisme", "match", 3,
    "Tabagisme : risque typique ?",
    ["Appariement"],
    ["Exposition", "Passif"],
    "Risques",
    "Actif : chez l’adulte cancer du poumon, BPCO, maladies cardiovasculaires. Passif : maladie coronarienne, asthme, mort inattendue du nourrisson. In utero : fausse couche, RCIU, prématurité, asthme après la naissance.",
    CUNEA, saisie=appariement(("Fumeur actif", "Cancer du poumon"), ("Tabac in utero", "Fausse couche"), ("Nourrisson exposé", "Mort inattendue"))))
C(Carte("taba-t-ris2", "075-01", "complications", "Tabagisme passif", "multiple", 3,
    "Tabagisme passif : risques ?",
    ["Maladie coronarienne", "Asthme de l’enfant", "Mort inattendue du nourrisson"],
    ["Entourage", "Fumée"],
    "Risques",
    "Le tabagisme passif augmente le risque de maladie coronarienne, de cancer du poumon, d’asthme et d’infections respiratoires chez l’enfant, de mort inattendue du nourrisson.",
    CUNEA, saisie=multiple("+Maladie coronarienne", "+Asthme de l’enfant", "+Mort inattendue du nourrisson", "Diabète de type 1", "Myopie")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("taba-o-mor1", "075-13", "seuils", "Mortalité attribuable au tabac", "unique", 3,
    "Décès attribuables au tabac par an en France ?",
    ["≈ 75 000"],
    ["Mortalité évitable", "Cancers"],
    "Mortalité",
    "Le tabac cause ≈ 75 000 décès par an en France (≈ 13 % des décès), 1re cause de mortalité évitable : cancers surtout, puis maladies cardiovasculaires et respiratoires.",
    SPF, saisie=unique("+≈ 75 000", "≈ 7 500", "≈ 750 000", "≈ 750")))
C(Carte("taba-o-mor2", "075-13", "sante-publique", "Causes des décès liés au tabac", "order", 3,
    "Décès liés au tabac : causes de la plus à la moins fréquente ?",
    ["Cancers", "Maladies cardiovasculaires", "Maladies respiratoires"],
    ["Mortalité", "Évitable"],
    "Répartition",
    "Sur ≈ 75 000 décès annuels attribuables au tabac : surtout des cancers (près de la moitié), puis maladies cardiovasculaires, puis maladies respiratoires (BPCO).",
    SPF, saisie=ordre("Cancers", "Maladies cardiovasculaires", "Maladies respiratoires")))
C(Carte("taba-o-com1", "075-29", "prises-en-charge", "Fumeur : comorbidités à rechercher", "multiple", 3,
    "Fumeur : comorbidités à rechercher selon le terrain ?",
    ["Troubles anxieux et dépressifs", "Usage de cannabis", "HTA", "BPCO"],
    ["Terrain", "Dépistage"],
    "Comorbidités",
    "Rechercher selon le terrain : troubles anxieux et dépressifs, autres usages (cannabis, alcool), facteurs de risque cardiovasculaire (pression artérielle), BPCO (spirométrie). Le dépistage du cancer du poumon par scanner faible dose est en cours d’évaluation en France.",
    HAS, saisie=multiple("+Troubles anxieux et dépressifs", "+Usage de cannabis", "+HTA", "+BPCO", "Myopie", "Psoriasis du cuir chevelu")))
C(Carte("taba-o-can1", "075-12", "etiologies", "Cancers liés au tabac", "multiple", 3,
    "Cancers favorisés par le tabac ?",
    ["Poumon", "Pancréas", "Vessie", "Leucémie myéloïde"],
    ["CIRC", "Cancérogène"],
    "Cancers",
    "Le tabac est en cause dans les cancers du poumon (> 80 %), des VADS, de l’œsophage, de la vessie, du rein, du pancréas, de l’estomac, du col utérin et dans les leucémies myéloïdes ; ≈ 45 000 cancers par an lui sont attribuables en France (2015).",
    CIRC, saisie=multiple("+Poumon", "+Pancréas", "+Vessie", "+Leucémie myéloïde", "Mélanome", "Thyroïde")))
C(Carte("taba-o-epi1", "075-16", "sante-publique", "Part attribuable au tabac", "truefalse", 3,
    "Part attribuable au tabac : vrai ou faux ?",
    ["Évaluer"],
    ["Fraction", "Attribuable"],
    "Épidémiologie",
    "Le tabac explique la grande majorité des cancers du poumon et des VADS, une part importante des infarctus du sujet jeune, des artériopathies des membres inférieurs et des BPCO.",
    SPF, saisie=vrai_faux("V Grande majorité des cancers des VADS | Faible part des cancers des VADS", "V Part importante des infarctus du jeune | Part négligeable des infarctus du jeune", "V Majorité des artériopathies des membres inférieurs | Rôle mineur dans l’artériopathie")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("taba-i-aig1", "075-28", "prises-en-charge", "Tabac après un événement aigu", "truefalse", 3,
    "Sevrage tabagique après infarctus : vrai ou faux ?",
    ["Évaluer"],
    ["Prévention secondaire", "Hospitalisation"],
    "Après l’événement",
    "Après un infarctus ou une exacerbation de BPCO, l’arrêt complet du tabac est le traitement le plus efficace en prévention secondaire ; l’hospitalisation est un moment favorable ; substituts nicotiniques autorisés dès la phase aiguë coronarienne ; consultation de tabacologie et réadaptation.",
    HAS, saisie=vrai_faux("V Hospitalisation moment favorable | Hospitalisation moment à éviter", "V Substituts nicotiniques autorisés après infarctus | Substituts nicotiniques interdits après infarctus", "V Arrêt complet plus efficace que réduction | Réduction aussi efficace que l’arrêt")))
C(Carte("taba-i-aig2", "075-28", "prises-en-charge", "Prévention secondaire coronarienne", "unique", 3,
    "Après infarctus : mesure de prévention secondaire la plus efficace chez le fumeur ?",
    ["Arrêt complet du tabac"],
    ["Mortalité", "Coronaire"],
    "Efficacité",
    "Chez le coronarien fumeur, l’arrêt complet du tabac réduit la mortalité d’environ un tiers : c’est la mesure de prévention secondaire la plus efficace.",
    HAS, saisie=unique("+Arrêt complet du tabac", "Réduction à 5 cigarettes", "Passage à la pipe", "Cigarettes légères")))
C(Carte("taba-i-rec1", "075-30", "prises-en-charge", "Rechute tabagique", "truefalse", 3,
    "Rechutes après arrêt du tabac : vrai ou faux ?",
    ["Évaluer"],
    ["Culpabilité", "Suivi"],
    "Rechute",
    "Les rechutes sont la règle : analyser les circonstances de la rechute sans culpabiliser, reproposer l’arrêt ; suivre au moins 6 mois ; prise de poids d’environ 4 à 5 kg en moyenne, à anticiper.",
    HAS, saisie=vrai_faux("V Rechutes fréquentes | Rechutes exceptionnelles", "V Suivi d’au moins 6 mois | Suivi de 2 semaines", "V Prise de poids ≈ 4-5 kg | Prise de poids ≈ 20 kg")))
C(Carte("taba-i-rec2", "075-30", "seuils", "Prise de poids à l’arrêt du tabac", "unique", 3,
    "Prise de poids moyenne après arrêt du tabac ?",
    ["≈ 4 à 5 kg"],
    ["Sevrage", "Métabolisme"],
    "Poids",
    "La prise de poids moyenne est d’environ 4 à 5 kg ; elle est à anticiper (activité physique, diététique) sans retarder l’arrêt.",
    HAS, saisie=unique("+≈ 4 à 5 kg", "≈ 0,5 kg", "≈ 15 kg", "≈ 25 kg")))
C(Carte("taba-i-psy1", "075-23", "mecanismes", "Tabac et psychotropes", "unique", 4,
    "Patient sous olanzapine qui arrête de fumer : risque ?",
    ["Surdosage en olanzapine"],
    ["CYP1A2", "Induction"],
    "Interaction",
    "La fumée de tabac induit le CYP1A2 : elle modifie le métabolisme de certains psychotropes (olanzapine, clozapine) ; à l’arrêt, leurs concentrations augmentent (surdosage) : surveiller, adapter les doses.",
    CUNEA, saisie=unique("+Surdosage en olanzapine", "Sous-dosage en olanzapine", "Effet négligeable", "Syndrome sérotoninergique")))
C(Carte("taba-i-psy2", "075-23", "maladies", "Tabac et comorbidités psychiatriques", "multiple", 3,
    "Fumeur : comorbidités psychiatriques et addictives fréquentes ?",
    ["Schizophrénie", "Trouble bipolaire", "Troubles anxieux", "Usage de cannabis"],
    ["Dépistage", "Humeur"],
    "Comorbidités",
    "Le tabagisme est très fréquent dans la schizophrénie, le trouble bipolaire, la dépression et les troubles anxieux, et associé au cannabis et à l’alcool ; la nicotine améliore transitoirement l’humeur, ce qui entretient la consommation.",
    CUNEA, saisie=multiple("+Schizophrénie", "+Trouble bipolaire", "+Troubles anxieux", "+Usage de cannabis", "Myopie", "Psoriasis")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("taba-l-mod1", "075-11", "etiologies", "Modes de consommation du tabac", "match", 3,
    "Produit et caractéristique : appariez.",
    ["Appariement"],
    ["Fumée", "Combustion"],
    "Modes",
    "Cigarette manufacturée : mode majoritaire. Tabac à rouler : souvent sans filtre efficace, au moins aussi toxique. Chicha : une séance expose à autant de monoxyde de carbone que des dizaines de cigarettes. Tabac chauffé : exposition réduite mais pas d’intérêt démontré pour l’arrêt.",
    SPF, saisie=appariement(("Cigarette manufacturée", "Mode majoritaire"), ("Tabac à rouler", "Souvent sans filtre efficace"), ("Chicha", "CO de dizaines de cigarettes"), ("Tabac chauffé", "Aide à l’arrêt non démontrée"))))
C(Carte("taba-l-mor1", "075-14", "etiologies", "Durée ou quantité", "unique", 3,
    "Risque lié au tabac : facteur le plus déterminant ?",
    ["Durée du tabagisme"],
    ["Paquets-années", "Exposition"],
    "Déterminant",
    "Le risque augmente surtout avec la durée du tabagisme, plus encore qu’avec la quantité fumée : doubler la durée multiplie le risque de cancer bronchique bien plus que doubler la quantité. D’où l’intérêt d’un arrêt précoce. Perte d’environ 10 ans d’espérance de vie chez le fumeur régulier.",
    CUNEA, saisie=unique("+Durée du tabagisme", "Nombre de cigarettes par jour", "Marque de cigarettes", "Présence d’un filtre")))
C(Carte("taba-l-mor2", "075-06", "seuils", "Espérance de vie du fumeur", "unique", 3,
    "Fumeur régulier : perte d’espérance de vie ?",
    ["≈ 10 ans"],
    ["Mortalité", "Fumeur"],
    "Ordre de grandeur",
    "Un fumeur régulier perd en moyenne environ 10 ans d’espérance de vie ; la moitié des fumeurs réguliers meurt d’une maladie liée au tabac. ≈ 75 000 décès par an en France.",
    CUNEA, saisie=unique("+≈ 10 ans", "≈ 1 an", "≈ 25 ans", "≈ 3 mois")))
C(Carte("taba-l-fem1", "075-08", "etiologies", "Tabagisme féminin", "unique", 3,
    "Tabagisme féminin : conséquence épidémiologique récente ?",
    ["Hausse du cancer du poumon chez la femme"],
    ["Femmes", "Incidence"],
    "Conséquence",
    "La hausse du tabagisme féminin depuis les années 1970 explique la forte hausse de l’incidence et de la mortalité par cancer du poumon chez la femme, alors qu’elles baissent chez l’homme.",
    SPF, saisie=unique("+Hausse du cancer du poumon chez la femme", "Baisse de l’infarctus chez la femme de moins de 50 ans", "Baisse du cancer du sein", "Hausse du cancer de la prostate")))
C(Carte("taba-l-jeu1", "075-09", "seuils", "Tabagisme des jeunes", "truefalse", 3,
    "Tabac à 17 ans : tendances récentes, vrai ou faux ?",
    ["Évaluer"],
    ["Adolescents", "Tendance"],
    "Tendance",
    "Le tabagisme quotidien à 17 ans a fortement baissé : environ 15 % en 2022 contre plus de 30 % au début des années 2000, tandis que l’usage de la cigarette électronique progresse. Un début précoce entraîne une dépendance plus forte et un arrêt plus difficile.",
    SPF, saisie=vrai_faux("V ≈ 15 % de fumeurs quotidiens à 17 ans | ≈ 45 % de fumeurs quotidiens à 17 ans", "V Cigarette électronique en progression | Cigarette électronique en recul", "V Début précoce : arrêt plus difficile | Début précoce : arrêt plus facile")))
C(Carte("taba-l-enc1", "075-10", "seuils", "Tabac et grossesse", "unique", 3,
    "Femmes fumant au 3e trimestre de grossesse ?",
    ["≈ 12 %"],
    ["Grossesse", "Périnatalité"],
    "Ordre de grandeur",
    "En France, environ 12 % des femmes fument encore au troisième trimestre de grossesse (enquête nationale périnatale), l’une des proportions les plus élevées d’Europe.",
    SPF, saisie=unique("+≈ 12 %", "≈ 1 %", "≈ 35 %", "≈ 50 %")))
C(Carte("taba-l-cv1", "075-15", "etiologies", "Tabac et infarctus du sujet jeune", "truefalse", 3,
    "Tabac et infarctus avant 45 ans : vrai ou faux ?",
    ["Évaluer"],
    ["Coronaires", "Jeune"],
    "Risque",
    "Le tabac est le principal facteur de risque de l’infarctus avant 45 ans (risque multiplié par 5 environ) ; le conjoint fumeur expose à un sur-risque coronarien de ≈ 25-30 % par tabagisme passif.",
    CUNEA, saisie=vrai_faux("V Principal facteur avant 45 ans | Facteur mineur avant 45 ans", "V Risque multiplié par ≈ 5 | Risque multiplié par ≈ 1,1", "V Tabagisme passif : sur-risque coronarien | Tabagisme passif sans sur-risque coronarien")))
C(Carte("taba-l-pas1", "075-17", "etiologies", "Tabagisme passif", "unique", 3,
    "Conjoint fumeur : sur-risque de cancer du poumon ?",
    ["≈ + 25 %"],
    ["Passif", "Domicile"],
    "Sur-risque",
    "Vivre avec un conjoint fumeur augmente le risque de cancer du poumon d’environ 25 % et le risque coronarien d’environ 25-30 % ; chez l’enfant : asthme, infections ORL, mort inattendue du nourrisson.",
    CIRC, saisie=unique("+≈ + 25 %", "≈ + 1 %", "≈ × 10", "≈ × 20")))
C(Carte("taba-l-art1", "075-05", "mecanismes", "Mécanismes artériels du tabac", "multiple", 4,
    "Tabac et artères : mécanismes ?",
    ["Hausse du fibrinogène", "Polyglobulie par le CO", "Spasme artériel"],
    ["Thrombose", "Endothélium"],
    "Mécanismes",
    "Le tabac agit par thrombogénicité (activation plaquettaire, hausse du fibrinogène, polyglobulie par le CO), troubles de la vasomotricité (dysfonction endothéliale, spasme) et inflammation. L’effet thrombotique explique la baisse rapide du risque d’infarctus après l’arrêt.",
    CUNEA, saisie=multiple("+Hausse du fibrinogène", "+Polyglobulie par le CO", "+Spasme artériel", "Baisse de l’hématocrite", "Vasodilatation durable")))
C(Carte("taba-l-art2", "075-05", "mecanismes", "Arrêt du tabac et infarctus", "unique", 4,
    "Baisse rapide du risque d’infarctus après l’arrêt : mécanisme ?",
    ["Disparition de l’effet thrombotique"],
    ["Sevrage", "Coronaires"],
    "Mécanisme",
    "Le risque d’infarctus baisse rapidement après l’arrêt du tabac (dès les premiers mois) car l’effet thrombotique (plaquettes, fibrinogène, CO) est réversible, contrairement à l’athérome constitué.",
    CUNEA, saisie=unique("+Disparition de l’effet thrombotique", "Régression rapide des plaques", "Baisse du LDL-cholestérol", "Prise de poids")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("taba-a-csp1", "075-18", "sante-publique", "Tabac et catégories sociales", "truefalse", 3,
    "Tabagisme et statut social : vrai ou faux ?",
    ["Évaluer"],
    ["Gradient", "Inégalités"],
    "Épidémiologie",
    "Le tabagisme suit un fort gradient social : prévalence plus élevée chez les ouvriers (environ 4 sur 10), les chômeurs et les personnes de niveau de diplôme les plus faibles. Il contribue largement aux inégalités sociales de santé.",
    SPF, saisie=vrai_faux("V Plus fréquent chez les ouvriers | Plus fréquent chez les cadres", "V Gradient social marqué | Pas de gradient social", "V Contribue aux inégalités de santé | Réduit les inégalités de santé")))
C(Carte("taba-a-csp2", "075-18", "sante-publique", "Fumeurs ouvriers", "unique", 3,
    "Prévalence du tabagisme quotidien chez les ouvriers ?",
    ["Environ 4 sur 10"],
    ["Social", "Profession"],
    "Épidémiologie",
    "Environ 4 ouvriers sur 10 fument, contre environ 1 cadre sur 5 : le tabagisme suit un fort gradient social.",
    SPF, saisie=unique("+Environ 4 sur 10", "Environ 1 sur 20", "Environ 8 sur 10", "Environ 1 sur 100")))
C(Carte("taba-a-tox1", "075-04", "mecanismes", "Toxiques du tabac", "match", 3,
    "Composant et toxicité : appariez.",
    ["Appariement"],
    ["Fumée", "Combustion"],
    "Toxicité",
    "Nicotine : dépendance, effets cardiovasculaires (tachycardie, vasoconstriction). Goudrons (hydrocarbures aromatiques polycycliques) : cancérogènes. Monoxyde de carbone : se fixe sur l’hémoglobine (hypoxie). Particules fines et métaux lourds : inflammation.",
    CIRC, saisie=appariement(("Nicotine", "Dépendance"), ("Goudrons", "Cancérogènes"), ("Monoxyde de carbone", "Fixation sur l’hémoglobine"))))
C(Carte("taba-a-tox2", "075-04", "mecanismes", "Monoxyde de carbone", "unique", 3,
    "Monoxyde de carbone de la fumée : mécanisme toxique ?",
    ["Fixation sur l’hémoglobine"],
    ["Hypoxie", "Combustion"],
    "Toxicité",
    "Le monoxyde de carbone se fixe sur l’hémoglobine (carboxyhémoglobine), réduisant le transport d’oxygène et favorisant l’athérome ; la nicotine entraîne tachycardie et vasoconstriction.",
    CIRC, saisie=unique("+Fixation sur l’hémoglobine", "Inhibition de la cholinestérase", "Blocage des canaux sodiques", "Destruction des plaquettes")))
C(Carte("taba-a-tnd1", "075-07", "sante-publique", "Tendances du tabagisme", "multiple", 3,
    "Baisse récente du tabagisme en France : mesures associées ?",
    ["Paquet neutre", "Remboursement des substituts", "Mois sans tabac"],
    ["Prévalence", "Politique"],
    "Tendances",
    "Depuis 2016, le tabagisme quotidien a baissé pour atteindre environ un quart des 18-75 ans, avec le paquet neutre, le remboursement des substituts nicotiniques, le Mois sans tabac et les hausses de prix. La baisse marque le pas dans certains groupes.",
    SPF, saisie=multiple("+Paquet neutre", "+Remboursement des substituts", "+Mois sans tabac", "Baisse du prix du tabac", "Publicité autorisée")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("taba-p-sev1", "075-21", "signes", "Sevrage tabagique", "multiple", 3,
    "Syndrome de sevrage en nicotine : signes ?",
    ["Irritabilité", "Difficultés de concentration", "Augmentation de l’appétit", "Troubles du sommeil"],
    ["Tabac", "Arrêt"],
    "Sémiologie",
    "Irritabilité, anxiété, humeur dépressive, difficultés de concentration, troubles du sommeil, augmentation de l’appétit avec prise de poids, craving ; il culmine la première semaine ; prévenu par des substituts à dose suffisante (signes de sous-dosage).",
    HAS, saisie=multiple("+Irritabilité", "+Difficultés de concentration", "+Augmentation de l’appétit", "+Troubles du sommeil", "Hallucinations visuelles", "Fièvre élevée")))
C(Carte("taba-p-sev2", "075-21", "medicaments", "Sous-dosage en substituts", "truefalse", 3,
    "Sevrage tabagique sous substituts : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tabac", "Nicotine"],
    "Évolution",
    "Le syndrome de sevrage culmine la première semaine ; la prise de poids et le craving peuvent persister plus longtemps ; irritabilité et envie de fumer sous substituts sont des signes de sous-dosage.",
    HAS, saisie=vrai_faux("V Pic la première semaine | Pic au troisième mois", "V Envie de fumer : sous-dosage | Envie de fumer : surdosage", "V Craving prolongé possible | Craving disparu en 48 heures")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("taba-n2-ar1", "075-24", "prises-en-charge", "Proposer l’arrêt du tabac", "truefalse", 3,
    "Aide à l’arrêt du tabac : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tabac", "Repérage"],
    "Repérage",
    "Proposer l’aide à l’arrêt à chaque contact, quel que soit le motif et quelle que soit la motivation exprimée (conseil minimal), et particulièrement lors des moments favorables : grossesse, projet chirurgical, événement cardiovasculaire.",
    HAS, saisie=vrai_faux("V Quelle que soit la motivation | Seulement si le patient est motivé", "V Projet chirurgical : moment favorable | Projet chirurgical : différer l’arrêt", "V Conseil minimal à chaque contact | Conseil réservé au tabacologue")))
C(Carte("taba-n2-trt1", "075-26", "medicaments", "Traitements du tabagisme", "multiple", 3,
    "Arrêt du tabac : aides d’efficacité démontrée ?",
    ["Substituts nicotiniques", "Varénicline", "Thérapie cognitivo-comportementale", "Tabac info service"],
    ["Tabac", "Sevrage"],
    "Traitement",
    "Substituts nicotiniques (remboursés sur prescription par médecins et autres professionnels), varénicline, bupropion ; durée de 3 mois au moins ; TCC et entretien motivationnel augmentent les chances d’arrêt, surtout associés à un traitement pharmacologique ; Tabac info service. L’acupuncture et l’auriculothérapie n’ont pas d’efficacité démontrée.",
    HAS, saisie=multiple("+Substituts nicotiniques", "+Varénicline", "+Thérapie cognitivo-comportementale", "+Tabac info service", "Auriculothérapie", "Acupuncture")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("taba-r2-cpl1", "075-22", "complications", "Tabac : complications non cancéreuses", "multiple", 2,
    "Complications non cancéreuses du tabac ?",
    ["BPCO", "Infarctus du myocarde", "Retards de cicatrisation", "Diabète de type 2"],
    ["Tabac", "Organes"],
    "Complications",
    "Outre les cancers : BPCO, maladies cardiovasculaires (infarctus, AVC, AOMI), retards de cicatrisation et complications postopératoires, vieillissement cutané, diabète de type 2, ostéoporose, complications de la grossesse (RCIU, prématurité), dysfonction érectile.",
    HAS, saisie=multiple("+BPCO", "+Infarctus du myocarde", "+Retards de cicatrisation", "+Diabète de type 2", "Maladie de Parkinson", "Rectocolite hémorragique")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("taba-s2-fag1", "075-02", "scores", "Test de Fagerström", "truefalse", 2,
    "Test de Fagerström : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tabac", "Score"],
    "Dépendance",
    "Dépendance au tabac : physique (nicotine), psychologique (gestion du stress, plaisir) et comportementale (gestes, situations). Le test de Fagerström évalue la dépendance physique : 6 questions, score 0 à 10 ; sa version courte retient le délai entre le réveil et la première cigarette et le nombre de cigarettes par jour.",
    HAS, saisie=vrai_faux("V 6 questions | 20 questions", "V Score de 0 à 10 | Score de 0 à 100", "V Délai réveil-première cigarette | Âge de la première cigarette")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("taba-u2-dep1", "075-19", "prises-en-charge", "Conseil minimal tabac", "order", 2,
    "Ordonner les étapes du repérage et du conseil minimal tabac.",
    ["Ordre"],
    ["Fumeur", "Consultation"],
    "Étapes",
    "Repérage systématique : demander à chaque patient s’il fume (et les autres produits, cannabis, vapotage). Le conseil minimal suit : proposer une aide à l’arrêt, remettre une brochure, évaluer la dépendance (Fagerström) chez celui qui veut arrêter, puis le réévaluer régulièrement.",
    HAS, saisie=ordre("Demander si le patient fume", "Proposer une aide à l’arrêt", "Évaluer la dépendance", "Réévaluer lors des consultations suivantes")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("taba-x2-con1", "075-32", "prises-en-charge", "Orientation en tabacologie", "multiple", 2,
    "Indications d’adresser en tabacologie ?",
    ["Échecs répétés", "BPCO sévère", "Autres addictions"],
    ["Sevrage", "Fumeur"],
    "Spécialisé",
    "Adresser en tabacologie : échecs répétés, forte dépendance, maladie grave liée au tabac (BPCO sévère, artériopathie, cancer), grossesse, comorbidité psychiatrique, autres addictions.",
    HAS, saisie=multiple("+Échecs répétés", "+BPCO sévère", "+Autres addictions", "Premier essai motivé sans comorbidité", "Fumeur occasionnel")))
C(Carte("taba-x2-mor1", "075-13", "sante-publique", "Mortalité liée au tabac", "unique", 1,
    "Tabac en France : place dans la mortalité évitable ?",
    ["Première cause"],
    ["Sevrage", "Fumeur"],
    "Rang",
    "Le tabac est la première cause de mortalité évitable en France : ≈ 75 000 décès par an ; il tue près de la moitié de ses consommateurs réguliers.",
    SPF, saisie=unique("+Première cause", "Troisième cause", "Cause marginale", "Deuxième cause derrière l’alcool")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("taba-y2-com1", "075-29", "prises-en-charge", "Comorbidités du fumeur", "multiple", 2,
    "Fumeur : comorbidités à rechercher ?",
    ["Spirométrie", "Pression artérielle", "Autres addictions"],
    ["Tabac", "Dépistage"],
    "Terrain",
    "Rechercher selon le terrain : BPCO (spirométrie), facteurs de risque cardiovasculaire (pression artérielle, lipides, glycémie), artériopathie, cancers (ORL, poumon, vessie), troubles anxio-dépressifs, autres addictions. Le dépistage du cancer du poumon par scanner faible dose est en cours d’évaluation en France.",
    HAS, saisie=multiple("+Spirométrie", "+Pression artérielle", "+Autres addictions", "Densitométrie osseuse à 20 ans", "Audiogramme")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("taba-a3-occ1", "075-24", "prises-en-charge", "Moments propices à l’arrêt du tabac", "multiple", 2,
    "Moments particulièrement propices pour proposer l’arrêt du tabac ?",
    ["Grossesse", "Chirurgie programmée", "Diagnostic de cancer"],
    ["Fumeur", "Sevrage"],
    "Moments",
    "Proposer une aide à l’arrêt à chaque contact, quel que soit le motif ; moments propices : grossesse, événement cardiovasculaire, diagnostic de cancer, chirurgie programmée, hospitalisation. Conseil minimal : demander si le patient fume, s’il souhaite arrêter, et lui remettre une documentation.",
    HAS, saisie=multiple("+Grossesse", "+Chirurgie programmée", "+Diagnostic de cancer", "À partir de 75 ans", "Pendant un épisode grippal")))
C(Carte("taba-a3-inef1", "075-26", "prises-en-charge", "Aides au sevrage sans efficacité démontrée", "unique", 2,
    "Arrêt du tabac : méthode sans efficacité démontrée ?",
    ["Auriculothérapie"],
    ["Tabac", "Arrêt"],
    "Méthode",
    "Efficacité démontrée : substituts nicotiniques (remboursés sur prescription par médecins, sages-femmes, infirmiers, kinésithérapeutes), varénicline, TCC et entretien motivationnel surtout associés à un traitement pharmacologique ; bupropion en seconde intention ; l’acupuncture, l’hypnose et l’auriculothérapie n’ont pas d’efficacité démontrée.",
    HAS, saisie=unique("+Auriculothérapie", "Substituts nicotiniques combinés", "Varénicline", "Thérapie cognitivo-comportementale")))
C(Carte("taba-a3-tis1", "075-27", "sante-publique", "Tabac info service : prestations", "multiple", 2,
    "Tabac info service : prestations proposées ?",
    ["Entretiens téléphoniques", "Application de coaching", "Suivi personnalisé"],
    ["Sevrage", "Tabacologue"],
    "Outils",
    "Tabac info service : numéro 39 89, site et application, suivi personnalisé par un tabacologue ; Mois sans tabac en novembre ; substituts prescrits aussi par sages-femmes, infirmiers, kinésithérapeutes, chirurgiens-dentistes.",
    SPF, saisie=multiple("+Entretiens téléphoniques", "+Application de coaching", "+Suivi personnalisé", "Délivrance gratuite de varénicline", "Consultation hospitalière")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("taba-b3-crohn1", "075-22", "complications", "Tabac et MICI", "truefalse", 2,
    "Tabac et maladies digestives : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fumeur", "Intestin"],
    "Effets",
    "Outre les cancers et le cardiovasculaire : BPCO, infections respiratoires, ulcère gastroduodénal, aggravation de la maladie de Crohn (le tabac protège paradoxalement de la RCH), ostéoporose, vieillissement cutané, troubles de la fertilité, complications de grossesse.",
    CUNEA, saisie=vrai_faux("V Aggrave la maladie de Crohn | Protège de la maladie de Crohn", "V Protège paradoxalement de la RCH | Aggrave la RCH", "V Favorise l’ulcère gastroduodénal | Protège de l’ulcère")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("taba-d3-orien1", "075-32", "prises-en-charge", "Tabacologie : indications", "multiple", 2,
    "Adresser en consultation de tabacologie : situations ?",
    ["Échecs répétés", "Grossesse", "Comorbidité psychiatrique"],
    ["Tabac", "Sevrage"],
    "Situations",
    "Adresser en tabacologie : échecs répétés, forte dépendance, comorbidités psychiatriques ou addictives, grossesse, maladie grave liée au tabac (BPCO, artériopathie, cancer), demande du patient.",
    HAS, saisie=multiple("+Échecs répétés", "+Grossesse", "+Comorbidité psychiatrique", "Premier essai sans difficulté", "Fumeur occasionnel motivé")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("taba-e3-pas1", "075-17", "sante-publique", "Tabagisme passif : enfant", "multiple", 2,
    "Tabagisme passif de l’enfant : risques ?",
    ["Mort inattendue du nourrisson", "Otites à répétition", "Asthme"],
    ["Tabac", "Enfant"],
    "Risques",
    "Tabagisme passif : adulte : sur-risque d’environ 25 % de cancer du poumon et de maladie coronaire ; enfant : mort inattendue du nourrisson, infections respiratoires basses, otites, asthme (déclenchement et aggravation) ; grossesse : RCIU, prématurité ; interdiction de fumer dans les lieux publics et dans les véhicules en présence d’un mineur.",
    SPF, saisie=multiple("+Mort inattendue du nourrisson", "+Otites à répétition", "+Asthme", "Myopie", "Hypermétropie")))
C(Carte("taba-e3-mort1", "075-14", "sante-publique", "Tabac : mortalité", "truefalse", 2,
    "Mortalité liée au tabac en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tabac", "Mortalité"],
    "Mortalité",
    "Tabagisme actif : ≈ 75 000 décès par an en France, première cause de mortalité évitable ; un fumeur régulier sur deux meurt d’une maladie liée au tabac ; causes : cancers (poumon surtout), maladies cardiovasculaires, maladies respiratoires (BPCO) ; la durée du tabagisme pèse plus que la quantité.",
    SPF, saisie=vrai_faux("V Première cause de mortalité évitable | Troisième cause de mortalité évitable", "V Durée plus déterminante que la quantité | Quantité plus déterminante que la durée", "F Un fumeur sur dix en meurt | Un fumeur régulier sur deux en meurt")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("taba-g3-dose1", "075-26", "medicaments", "Substituts nicotiniques : surdosage", "multiple", 2,
    "Substituts nicotiniques : signes de surdosage ?",
    ["Nausées", "Palpitations", "Céphalées"],
    ["Tabac", "Sevrage"],
    "Surdosage",
    "Substituts nicotiniques : dose adaptée à la dépendance (Fagerström), association patch + forme orale ; sous-dosage : envie de fumer, irritabilité, troubles du sommeil, faim ; surdosage : nausées, céphalées, palpitations, bouche pâteuse, diarrhée → réduire la dose.",
    CUNEA, saisie=multiple("+Nausées", "+Palpitations", "+Céphalées", "Irritabilité et envie de fumer", "Envie de fumer")))
C(Carte("taba-g3-mst1", "075-27", "sante-publique", "Tabac : professionnels prescripteurs", "multiple", 3,
    "Substituts nicotiniques : professionnels autorisés à prescrire ?",
    ["Infirmiers", "Sages-femmes", "Masseurs-kinésithérapeutes"],
    ["Tabac", "Prescription"],
    "Prescripteurs",
    "Aide à l’arrêt du tabac : Tabac info service (39 89, application, site), Mois sans tabac (novembre) ; substituts nicotiniques remboursés sur prescription par médecins, sages-femmes, infirmiers, masseurs-kinésithérapeutes, chirurgiens-dentistes ; consultations de tabacologie.",
    SPF, saisie=multiple("+Infirmiers", "+Sages-femmes", "+Masseurs-kinésithérapeutes", "Préparateurs en pharmacie", "Secrétaires médicales")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("taba-h3-sev1", "075-21", "signes", "Sevrage nicotinique : chronologie", "truefalse", 2,
    "Sevrage nicotinique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tabac", "Sevrage"],
    "Chronologie",
    "Le sevrage nicotinique apparaît dans les 24 h, culmine les premiers jours et s’atténue en 2 à 4 semaines (irritabilité, anxiété, agitation, troubles du sommeil, augmentation de l’appétit) ; l’appétit et le craving peuvent persister plus longtemps ; il est prévenu par des substituts à dose suffisante.",
    CUNEA, saisie=vrai_faux("V Apparaît dans les 24 h | Apparaît après 2 semaines", "V Atténuation en 2 à 4 semaines | Atténuation en 2 à 4 jours", "F Craving disparu en 48 h | Craving parfois prolongé")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("taba-ov2-mor1", "075-13", "seuils", "Tabac : létalité chez les fumeurs", "unique", 2,
    "Fumeurs réguliers : proportion qui mourra d’une maladie liée au tabac ?",
    ["Environ un sur deux"],
    ["Mortalité", "Cigarette"],
    "Proportion",
    "Le tabac tue environ un fumeur régulier sur deux ; en France, environ 75 000 décès par an lui sont attribuables (≈ 13 % des décès), ce qui en fait la première cause de mortalité évitable.",
    SPF, saisie=unique("+Environ un sur deux", "Environ un sur dix", "Environ un sur cinq", "Environ neuf sur dix")))
C(Carte("taba-j3-cons1", "075-32", "prises-en-charge", "Consultation de tabacologie", "multiple", 2,
    "Quand adresser un fumeur en consultation de tabacologie ?",
    ["Échecs répétés malgré un traitement bien conduit", "Dépendance très forte", "Artériopathie"],
    ["Tabac", "Sevrage"],
    "Tabacologie",
    "Adresser en tabacologie : échecs répétés malgré un traitement bien conduit, dépendance très forte, comorbidités psychiatriques ou addictives, femme enceinte, maladie grave liée au tabac (cancer, artériopathie, BPCO sévère).",
    HAS, saisie=multiple("+Échecs répétés malgré un traitement bien conduit", "+Dépendance très forte", "+Artériopathie", "Premier essai d’arrêt sans difficulté", "Fumeur occasionnel")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("taba-k3-canc1", "075-12", "seuils", "Tabac et cancers", "truefalse", 2,
    "Tabac et cancer en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tabac", "Tumeur"],
    "Cancers",
    "Le tabac est la première cause évitable de cancer en France : ≈ 45 000 cancers par an lui sont attribuables (estimation 2015), dont le cancer du poumon (plus de 80 % liés au tabac), VADS, vessie, rein, pancréas, col.",
    CIRC, saisie=vrai_faux("V Première cause évitable de cancer | Cinquième cause évitable de cancer", "V Environ 45 000 cancers par an | Environ 4 500 cancers par an", "F Moins de 20 % des cancers du poumon | Plus de 80 % des cancers du poumon")))
C(Carte("taba-k3-comor1", "075-29", "prises-en-charge", "Fumeur : comorbidités à rechercher", "multiple", 2,
    "Patient fumeur : pathologies associées à dépister ?",
    ["BPCO", "Troubles anxio-dépressifs", "Facteurs de risque cardiovasculaire"],
    ["Tabac", "Terrain"],
    "Comorbidités",
    "Rechercher selon le terrain : BPCO (spirométrie), facteurs de risque cardiovasculaire, artériopathie, cancers (VADS, poumon, vessie), troubles anxio-dépressifs et autres addictions (alcool, cannabis) ; le dépistage du cancer du poumon par scanner faible dose est en cours d’évaluation en France.",
    HAS, saisie=multiple("+BPCO", "+Troubles anxio-dépressifs", "+Facteurs de risque cardiovasculaire", "Glaucome à angle fermé", "Myopie")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("taba-l3-trt1", "075-26", "prises-en-charge", "Tabac : traitements", "truefalse", 2,
    "Traitements de la dépendance au tabac : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tabac", "Sevrage"],
    "Traitements",
    "Substituts nicotiniques et varénicline sont des traitements de première intention (bupropion en seconde intention), remboursés sur prescription par médecins, sages-femmes, infirmiers, dentistes, kinésithérapeutes ; durée de traitement d’au moins 3 mois ; signes de surdosage en nicotine (nausées, palpitations, diarrhée) → réduire la dose ; TCC et entretien motivationnel augmentent les chances d’arrêt, surtout associés à un traitement pharmacologique.",
    HAS, saisie=vrai_faux("V Varénicline en première intention | Varénicline en dernier recours", "V Prescription par les sages-femmes | Prescription réservée au tabacologue", "F Durée de traitement de 2 semaines | Durée de traitement d’au moins 3 mois")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("taba-n3-sev1", "075-21", "signes", "Sevrage tabagique : signes", "multiple", 2,
    "Sevrage en nicotine : signes attendus ?",
    ["Irritabilité", "Augmentation de l’appétit", "Difficultés de concentration"],
    ["Nicotine", "Arrêt"],
    "Sevrage",
    "Le syndrome de sevrage nicotinique culmine les premiers jours puis régresse en quelques semaines : envie impérieuse de fumer (craving), irritabilité, agitation, anxiété, humeur dépressive, difficultés de concentration, troubles du sommeil, augmentation de l’appétit et prise de poids ; il est prévenu par des substituts à dose suffisante ; le craving peut persister plus longtemps.",
    CUNEA, saisie=multiple("+Irritabilité", "+Augmentation de l’appétit", "+Difficultés de concentration", "Bradycardie", "Tremblement intense avec hallucinations")))
C(Carte("taba-n3-mor1", "075-13", "sante-publique", "Tabac : mortalité en France", "truefalse", 2,
    "Tabac et mortalité en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tabac", "Décès"],
    "Mortalité",
    "Le tabac est la première cause de mortalité évitable en France (≈ 75 000 décès par an) ; il tue près de la moitié de ses consommateurs réguliers ; causes : cancers (poumon en tête) puis maladies cardiovasculaires puis maladies respiratoires (BPCO).",
    SPF, saisie=vrai_faux("V Première cause de mortalité évitable | Deuxième cause après l’alcool", "V Cancers en première cause de décès | Accidents en première cause de décès", "F Environ 7 500 décès par an | Environ 75 000 décès par an")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("taba-o3-tt1", "075-26", "medicaments", "Sevrage tabagique : traitements", "match", 2,
    "Associer chaque traitement du tabagisme à sa place ou son effet",
    ["Appariement"],
    ["Tabac", "Sevrage"],
    "Traitements",
    "Traitements : substituts nicotiniques (patch + forme orale, à dose suffisante ; signes de surdosage : nausées, palpitations, diarrhée → réduire la dose ; signes de sous-dosage : envie de fumer, irritabilité), remboursés sur prescription par médecins, sages-femmes, infirmiers, kinés ; varénicline en première intention (nausées, troubles du sommeil) ; bupropion en seconde intention ; TCC et entretien motivationnel augmentent les chances d’arrêt, surtout associés à un traitement pharmacologique ; substituts possibles chez la femme enceinte.",
    HAS, saisie=appariement(("Diarrhée et palpitations sous patch", "Surdosage nicotinique"), ("Envie de fumer persistante sous patch", "Sous-dosage"), ("Bupropion", "Seconde intention"), ("Femme enceinte fumeuse", "Substituts nicotiniques possibles"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("taba-u3-ec1", "075-03", "signes", "Cigarette électronique : définition", "unique", 2,
    "Cigarette électronique : principe de fonctionnement ?",
    ["Aérosol d’un liquide chauffé, sans combustion"],
    ["Vapeur", "Nicotine"],
    "Principe",
    "Cigarette électronique (vapoteuse) : dispositif qui chauffe un liquide (propylène glycol, glycérol, arômes, avec ou sans nicotine) pour produire un aérosol inhalé ; pas de combustion, donc pas de monoxyde de carbone ni de goudrons ; outil possible de réduction des risques et d’arrêt chez le fumeur.",
    HAS, saisie=unique("+Aérosol d’un liquide chauffé, sans combustion", "Combustion lente du tabac", "Tabac chauffé sans liquide", "Inhalation de nicotine en poudre sèche micronisée")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-075-01", "075-19", "seuils", "Tabac", "unique", 4,
    "Un paquet de cigarettes par jour pendant trois décennies : combien de paquets-années ?",
    ["30"],
    ["Un paquet par jour", "Durée en années"],
    "Nombre",
    "Paquets-années = nombre de paquets par jour × nombre d’années.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+30", "15", "60", "600")))
C(Carte("v70-075-02", "075-20", "scores", "Tabac", "unique", 5,
    "Test de Fagerström : score indiquant une dépendance forte ?",
    ["7 à 10"],
    ["Première cigarette au réveil", "Craving intense"],
    "Seuil",
    "0-2 : pas de dépendance ; 3-4 faible ; 5-6 moyenne ; 7-10 forte.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+7 à 10", "0 à 2", "3 à 4", "15 à 20")))
C(Carte("v70-075-03", "075-24", "mecanismes", "Tabac", "unique", 5,
    "Modèle des étapes du changement de comportement : quels auteurs ?",
    ["Prochaska et DiClemente"],
    ["Précontemplation", "Maintien, rechute"],
    "Mécanisme",
    "Précontemplation, contemplation, préparation, action, maintien : l’aide s’adapte au stade.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Prochaska et DiClemente", "Miller et Rollnick", "Kübler-Ross", "Beck et Ellis")))
C(Carte("v70-075-04", "075-25", "sante-publique", "Tabac", "unique", 5,
    "Mois sans tabac en France : quand a-t-il lieu ?",
    ["Novembre"],
    ["Campagne nationale depuis 2016", "30 jours d’arrêt"],
    "Santé publique",
    "Un mois d’arrêt multiplie par cinq les chances d’arrêt définitif.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Novembre", "Janvier", "Mai", "Septembre")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-075-05", "075-25", "sante-publique", "Tabac", "unique", 4,
    "Arrêt du tabac : en combien de temps le risque d’infarctus diminue-t-il de moitié ?",
    ["1 an"],
    ["Bénéfice rapide", "Coronaires"],
    "Durée",
    "Risque coronaire réduit de moitié à 1 an, AVC à 5 ans, cancer du poumon à 10 ans.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+1 an", "1 mois", "10 ans", "25 ans")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-075-06", "075-06", "sante-publique", "Tabagisme", "unique", 4,
    "France : âge moyen de la première cigarette ?",
    ["≈ 14 ans"],
    ["Collège et lycée", "Dépendance rapide"],
    "Santé publique",
    "L’essai précoce accroît la dépendance future : prévention dès le collège.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+≈ 14 ans", "≈ 8 ans", "≈ 18 ans", "≈ 21 ans")))
C(Carte("v70-075-07", "075-11", "sante-publique", "Consommation de tabac", "unique", 5,
    "Tabac humide à placer sous la lèvre, vente interdite en France : quel nom ?",
    ["Snus"],
    ["Suède", "Dépendance à la nicotine"],
    "Santé publique",
    "Sans combustion mais addictif, avec lésions gingivales.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Snus", "Chicha", "Bidi", "Kretek")))
C(Carte("v70-075-08", "075-15", "complications", "Tabac et cœur", "unique", 5,
    "Arrêt du tabac après un infarctus : quelle baisse de mortalité ?",
    ["≈ un tiers"],
    ["Prévention secondaire", "Bénéfice rapide"],
    "Complication",
    "Aucun médicament de prévention secondaire n’apporte un gain nettement supérieur.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+≈ un tiers", "Aucun bénéfice", "≈ 10 %", "≈ 90 %")))
C(Carte("v70-075-09", "075-19", "biologie", "Tabagisme", "unique", 4,
    "Métabolite urinaire de la nicotine, témoin du tabac des derniers jours : lequel ?",
    ["Cotinine"],
    ["Demi-vie d’environ 20 heures", "Tabagisme passif"],
    "Biologie",
    "Le CO expiré reflète les dernières heures, la cotinine les 3-4 derniers jours.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Cotinine", "Créatinine", "Carboxyhémoglobine", "Bilirubine")))
C(Carte("v70-075-10", "075-22", "complications", "Tabac chez la femme", "unique", 4,
    "Tabagisme féminin : quel effet sur l’âge de la ménopause ?",
    ["Plus précoce"],
    ["Environ un à deux ans", "Toxicité ovarienne"],
    "Complication",
    "La ménopause avance de 1 à 2 ans, avec plus d’ostéoporose.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Plus précoce", "Plus tardif", "Inchangé", "Variable selon la parité")))
C(Carte("v70-075-11", "075-24", "sante-publique", "Sevrage tabagique", "unique", 3,
    "Ligne nationale d’aide à l’arrêt du tabac : quel numéro ?",
    ["3989"],
    ["Tabac info service", "Suivi par tabacologue"],
    "Seuil",
    "Le 3989 propose un suivi téléphonique gratuit par un tabacologue.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+3989", "3977", "3114", "3018")))
C(Carte("v70-075-12", "075-25", "sante-publique", "Prévention du tabagisme", "unique", 3,
    "Emballage sans marque ni couleur imposé en 2017 : quel nom ?",
    ["Paquet neutre"],
    ["Moins attractif pour les jeunes", "Avertissements en images"],
    "Santé publique",
    "Avec le prix et l’interdiction de publicité, il réduit l’attrait du tabac.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Paquet neutre", "Paquet éthique", "Paquet blanc", "Paquet générique santé")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-075-13", "075-08", "sante-publique", "Tabagisme", "unique", 5,
    "France : combien d’adultes fument tous les jours ?",
    ["Un sur cinq"],
    ["En baisse récente", "Plus d’hommes"],
    "Proportion",
    "Environ 18 à 23 % selon les dernières enquêtes.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Un sur cinq", "Un sur vingt", "Un sur cinquante", "Deux sur trois")))
C(Carte("v70-075-14", "075-09", "sante-publique", "Tabagisme des jeunes", "unique", 5,
    "Vente de tabac en France : à partir de quel âge ?",
    ["18 ans"],
    ["Pièce d’identité", "Cigarettes électroniques aussi"],
    "Repère",
    "Les « puffs » jetables sont interdites depuis 2025.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+18 ans", "14 ans", "16 ans", "21 ans")))
C(Carte("v70-075-15", "075-10", "complications", "Tabac et grossesse", "unique", 5,
    "Tabac pendant la grossesse : quelle conséquence sur le poids de naissance ?",
    ["Diminution"],
    ["Effet dose", "≈ 200 g"],
    "Complication",
    "L’arrêt au 1er trimestre annule presque ce risque.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Diminution", "Augmentation", "Aucune", "Prise excessive")))
C(Carte("v70-075-16", "075-16", "sante-publique", "Tabagisme", "unique", 5,
    "France : combien de décès par an dus au tabac ?",
    ["≈ 70 000"],
    ["Première cause évitable", "13 % des décès"],
    "Santé publique",
    "Alcool : environ 41 000.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+≈ 70 000", "≈ 5 000", "≈ 20 000", "≈ 300 000")))
C(Carte("v70-075-17", "075-16", "sante-publique", "Tabagisme", "unique", 6,
    "Tabac : quelle part de fumeurs réguliers en mourra ?",
    ["Un sur deux"],
    ["Perte de 10 ans de vie", "Chiffre OMS"],
    "Proportion",
    "Cancers, maladies cardiovasculaires et BPCO.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Un sur deux", "Un sur dix", "Un sur vingt", "Un sur cinquante")))
C(Carte("v70-075-18", "075-20", "signes", "Dépendance au tabac", "unique", 5,
    "Fagerström court : combien de questions ?",
    ["2"],
    ["Délai après le réveil", "Nombre par jour"],
    "Nombre",
    "La version complète en compte six.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+2", "6", "10", "20")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-075-19", "075-01", "sante-publique", "Tabac", "unique", 6,
    "Tabac : quelle part des cancers bronchiques lui est due ?",
    ["Environ 80 à 90 %"],
    ["Dose et surtout durée", "Passif aussi"],
    "Proportion",
    "Le doublement de la durée multiplie le risque par vingt.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Environ 80 à 90 %", "Environ 10 %", "Environ 30 %", "Environ 50 %")))
C(Carte("v70-075-20", "075-02", "scores", "Tabac", "unique", 6,
    "Fagerström : quel délai avant la première cigarette cote le maximum ?",
    ["Moins de 5 minutes après le réveil"],
    ["Dépendance physique", "3 points"],
    "Délai",
    "Score élevé dès 7 sur 10.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Moins de 5 minutes après le réveil", "Après midi", "Après le dîner", "Une heure après le réveil")))
C(Carte("v70-075-21", "075-31", "medicaments", "Tabac", "unique", 6,
    "Varénicline : quel effet indésirable digestif prévenir ?",
    ["Nausées"],
    ["Prendre au repas", "Dose progressive"],
    "Pharmacologie",
    "Durée de 12 semaines, à débuter avant l’arrêt.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Nausées", "Constipation sévère", "Pancréatite", "Diarrhée noire")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-075-22", "075-24", "prises-en-charge", "Sevrage tabagique", "unique", 6,
    "Fumeur non prêt à arrêter : quelle approche adopter ?",
    ["Entretien motivationnel"],
    ["Balance décisionnelle", "Empathie"],
    "Prise en charge",
    "Proposer aussi de réduire avec des substituts.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Entretien motivationnel", "Injonction ferme", "Images chocs", "Silence sur le sujet")))
C(Carte("v70-075-23", "075-27", "prises-en-charge", "Tabac info service", "unique", 6,
    "Substituts nicotiniques : quel remboursement par l’assurance maladie ?",
    ["65 % sans plafond annuel"],
    ["Ordonnance nécessaire", "Patchs et formes orales"],
    "Proportion",
    "Avant 2018 : forfait annuel de 150 €.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+65 % sans plafond annuel", "Aucun remboursement", "100 € par vie", "15 % sur accord préalable")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-075-24", "075-01", "complications", "Tabac", "unique", 7,
    "Tabagisme et anesthésie : quel délai de sevrage idéal avant une opération ?",
    ["6 à 8 semaines"],
    ["Cicatrisation, infection", "Tout arrêt reste utile"],
    "Échéance",
    "Poursuivre après l’intervention.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+6 à 8 semaines", "24 heures", "2 jours", "1 an")))
C(Carte("v70-075-25", "075-02", "signes", "Tabac", "unique", 7,
    "Sevrage tabagique : quand les signes de manque sont-ils maximaux ?",
    ["Première semaine"],
    ["Irritabilité, insomnie, appétit", "Durée 2 à 4 semaines"],
    "Sémiologie",
    "Substituts à dose suffisante.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Première semaine", "Première heure", "Quinzième minute", "Troisième mois")))
C(Carte("v70-075-26", "075-19", "signes", "Tabac", "unique", 7,
    "Dépistage du tabagisme : quels patients interroger ?",
    ["Tous les patients"],
    ["Question à chaque consultation", "Dossier médical"],
    "Sémiologie",
    "Y compris la femme enceinte.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Tous les patients", "Les femmes seulement", "Les plus de 50 ans", "Les malades du cœur")))
C(Carte("v70-075-27", "075-19", "biologie", "Tabac", "unique", 7,
    "CO expiré : à partir de quelle valeur suspecter un fumeur ?",
    ["≥ 10 ppm"],
    ["Air expiré après apnée", "Effet immédiat à l’arrêt"],
    "Seuil",
    "Demi-vie d’environ quatre heures.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+≥ 10 ppm", "≥ 1 ppm", "≥ 50 ppm", "≥ 100 ppm")))
C(Carte("v70-075-28", "075-20", "signes", "Tabac", "unique", 7,
    "Fagerström : quel fumeur est le plus dépendant ?",
    ["Fume dès le réveil"],
    ["Moins de 5 minutes après le lever", "Nicotine nocturne basse"],
    "Sémiologie",
    "Deux items suffisent.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Fume dès le réveil", "Fume après 18 h", "Fume le week-end", "Fume un cigare annuel")))
C(Carte("v70-075-29", "075-22", "complications", "Tabac", "unique", 7,
    "Tabac : quelle artérite touche le jeune fumeur ?",
    ["Maladie de Buerger"],
    ["Membres, gangrène distale", "Arrêt total du tabac"],
    "Complication",
    "Thromboangéite oblitérante.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Maladie de Buerger", "Takayasu", "Horton", "Kawasaki")))
C(Carte("v70-075-30", "075-22", "complications", "Tabac", "unique", 7,
    "Tabac et grossesse : quel risque placentaire ?",
    ["Hématome rétroplacentaire"],
    ["Retard de croissance aussi", "Dose-dépendant"],
    "Complication",
    "Nicotine et CO.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Hématome rétroplacentaire", "Chorioamniotite", "Triploïdie", "Môle")))
C(Carte("v70-075-31", "075-25", "sante-publique", "Tabac", "unique", 7,
    "Mois sans tabac : par combien sont multipliées les chances d’arrêt après 30 jours ?",
    ["5"],
    ["Défi collectif", "Tabac info service 39 89"],
    "Nombre",
    "Argument de motivation.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+5", "2", "20", "50")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-075-32", "075-06", "sante-publique", "Tabac", "unique", 7,
    "Tabac : combien de morts par an dans le monde ?",
    ["Plus de 7 millions"],
    ["OMS", "Dont ≈ 1,3 million par exposition passive"],
    "Nombre",
    "France : ≈ 70 000.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Plus de 7 millions", "70 000", "500 000", "60 millions")))
C(Carte("v70-075-33", "075-09", "sante-publique", "Tabac", "unique", 7,
    "Quel risque pour un jeune qui vapote avec nicotine ?",
    ["Dépendance"],
    ["Passage au tabac fumé", "Puffs interdites"],
    "Santé publique",
    "Adolescent : cerveau vulnérable.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Dépendance", "Cirrhose", "Surdité", "Migraine à aura")))
C(Carte("v70-075-34", "075-11", "mecanismes", "Tabac", "unique", 7,
    "Cigarette : quel composé porte la dépendance ?",
    ["Nicotine"],
    ["Récepteurs α4β2", "Pic en 7 secondes"],
    "Mécanisme",
    "Goudrons : cancers.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Nicotine", "Goudrons", "Monoxyde de carbone", "Nitrosamines")))
C(Carte("v70-075-35", "075-23", "medicaments", "Tabac et psychiatrie", "unique", 7,
    "Arrêt du tabac : quel antipsychotique doser rapidement ?",
    ["Clozapine"],
    ["CYP1A2 moins induit", "Convulsions, sédation"],
    "Traitement",
    "Réduire la dose d’environ un tiers.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Clozapine", "Rispéridone", "Amisulpride", "Halopéridol")))
C(Carte("v70-075-36", "075-31", "medicaments", "Tabac", "unique", 7,
    "Bupropion : quel antécédent le contre-indique ?",
    ["Épilepsie"],
    ["Seuil convulsif", "Aussi boulimie, trouble bipolaire"],
    "Traitement",
    "Remboursé dans le sevrage : non en première ligne.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Épilepsie", "Lombalgie", "Eczéma", "Migraine")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-075-37", "075-07", "sante-publique", "Tabac", "unique", 7,
    "France : quelle part des adultes fume chaque jour, ces dernières années ?",
    ["≈ 18 à 25 %"],
    ["En baisse depuis 2016", "≈ 75 000 décès"],
    "Santé publique",
    "Hausse des prix, paquet neutre.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+≈ 18 à 25 %", "≈ 5 %", "≈ 50 %", "≈ 70 %")))
C(Carte("v71-075-01", "075-32", "prises-en-charge", "Jeunes consommateurs", "unique", 5,
    "Adolescent fumant tabac et cannabis : quel lieu d’accueil gratuit proposer ?",
    ["Consultation jeunes consommateurs"],
    ["Anonyme", "Parents reçus aussi"],
    "Orientation",
    "Rattachée aux CSAPA, elle accueille les 12-25 ans et leur entourage, sans condition.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Consultation jeunes consommateurs", "Centre de vaccination", "CeGIDD", "Médecine du travail")))
C(Carte("v71-075-02", "075-26", "mecanismes", "Varénicline", "unique", 7,
    "Varénicline : quelle action sur le récepteur nicotinique ?",
    ["Agoniste partiel"],
    ["Moins de plaisir à fumer", "Moins de manque"],
    "Action",
    "Elle soulage le manque et bloque l’effet de la cigarette. Les nausées sont l’effet indésirable principal.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Agoniste partiel", "Antagoniste complet", "Agoniste complet", "Inhibiteur enzymatique")))
C(Carte("v71-075-03", "075-26", "medicaments", "Médicaments du sevrage", "unique", 6,
    "Récepteur nicotinique alpha4-bêta2 : quel effet y a la varénicline ?",
    ["Agoniste partiel"],
    ["Manque réduit", "Plaisir diminué"],
    "Effet",
    "Elle stimule un peu, ce qui calme le manque, et occupe la place de la nicotine.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Agoniste partiel", "Agoniste complet", "Antagoniste pur", "Agoniste inverse")))
C(Carte("v71-075-04", "075-26", "prises-en-charge", "Méthodes non validées", "unique", 4,
    "Laser, acupuncture de l’oreille : que dire à un fumeur ?",
    ["Pas d’efficacité démontrée"],
    ["Études négatives", "Effet placebo"],
    "Information",
    "On ne les interdit pas, mais on les associe à une aide éprouvée.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Pas d’efficacité démontrée", "Première intention", "Efficacité supérieure aux patchs", "Remboursement intégral")))
C(Carte("v71-075-05", "075-32", "prises-en-charge", "Lieux d’aide gratuits", "unique", 4,
    "Lycéen qui fume du cannabis chaque jour : quelle consultation anonyme et gratuite ?",
    ["Consultation jeunes consommateurs"],
    ["CSAPA", "Famille reçue aussi"],
    "Lieu",
    "Elle est rattachée à un CSAPA et reçoit les 12-25 ans, avec ou sans leurs parents.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Consultation jeunes consommateurs", "Consultation de santé au travail", "Centre antipoison", "Centre médico-sportif")))
C(Carte("v71-075-06", "075-28", "prises-en-charge", "Après l’infarctus", "unique", 3,
    "Quel geste réduit le plus la mortalité d’un fumeur après son infarctus ?",
    ["Arrêt du tabac"],
    ["Mortalité réduite d’un tiers", "Dès l’hospitalisation"],
    "Geste",
    "Substituts nicotiniques possibles dès l’unité de soins intensifs.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Arrêt du tabac", "Régime sans sel", "Vitamine E", "Polyoméga-3")))
C(Carte("v71-075-07", "075-26", "medicaments", "Varénicline", "unique", 5,
    "À quel moment peut-on proposer la varénicline à un fumeur ?",
    ["Dès la première intention"],
    ["Remboursée", "Rêves agités, nausées"],
    "Moment",
    "Elle bloque et stimule partiellement les récepteurs nicotiniques. Elle augmente les chances d’arrêt.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Dès la première intention", "Après deux échecs", "À l’hôpital seulement", "Après 65 ans")))
C(Carte("v71-075-08", "075-26", "medicaments", "Oreille et tabac", "unique", 4,
    "Quelle valeur a l’acupuncture de l’oreille pour arrêter de fumer ?",
    ["Efficacité non démontrée"],
    ["Laser, hypnose aussi discutés", "Pas de remboursement"],
    "Valeur",
    "On n’interdit pas, mais on propose d’abord une aide qui a fait ses preuves.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Efficacité non démontrée", "Efficacité supérieure au patch", "Efficacité égale à la varénicline", "Efficacité prouvée chez la femme")))
C(Carte("v71-075-09", "075-26", "medicaments", "Points d’oreille", "unique", 5,
    "Arrêt du tabac : quelle méthode non validée stimule le pavillon de l’oreille ?",
    ["Auriculothérapie"],
    ["Aiguilles ou laser", "Efficacité non démontrée"],
    "Méthode",
    "Aucun essai solide ne montre un bénéfice supérieur au placebo.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Auriculothérapie", "Hypnose", "Sophrologie", "Ostéopathie")))
C(Carte("v71-075-10", "075-22", "complications", "Des os plus fragiles", "unique", 3,
    "Femme de 60 ans, un paquet par jour : quelle maladie du squelette chercher ?",
    ["Ostéoporose"],
    ["Ostéodensitométrie", "Baisse des œstrogènes"],
    "Maladie",
    "L’arrêt ralentit la perte osseuse.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Ostéoporose", "Maladie de Paget", "Ostéomalacie", "Rachitisme")))
C(Carte("v71-075-11", "075-22", "complications", "Deux ans d’avance", "unique", 3,
    "Fumeuse de 47 ans, bouffées de chaleur : comment le tabac décale-t-il la ménopause ?",
    ["Plus précoce"],
    ["Un à deux ans", "Toxicité ovarienne"],
    "Décalage",
    "L’écart est d’un à deux ans.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Plus précoce", "Plus tardive", "Inchangée", "Supprimée")))
C(Carte("v71-075-12", "075-22", "complications", "Les doigts de l’homme jeune", "unique", 3,
    "Homme de 32 ans, gros fumeur, ulcères des orteils et phlébites superficielles : quelle maladie ?",
    ["Maladie de Buerger"],
    ["Thromboangéite oblitérante", "Arrêt total indispensable"],
    "Maladie",
    "Seul l’arrêt total évite l’amputation.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Maladie de Buerger", "Maladie de Raynaud", "Maladie de Takayasu", "Maladie de Horton")))
C(Carte("v71-075-13", "075-22", "complications", "Saignement noir au troisième trimestre", "unique", 3,
    "Fumeuse enceinte de 34 SA : quel accident placentaire brutal est plus fréquent ?",
    ["Hématome rétroplacentaire"],
    ["Aussi placenta prævia", "Hypertonie utérine"],
    "Accident",
    "Le placenta prævia est aussi plus fréquent.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Hématome rétroplacentaire", "Placenta bilobé", "Placenta calcifié", "Môle hydatiforme")))
C(Carte("v71-075-14", "075-25", "sante-publique", "Loi de modernisation du système de santé", "unique", 2,
    "Loi de santé de 2016 : quelle mesure efface l’identité des marques de cigarettes ?",
    ["Paquet neutre"],
    ["Avertissements agrandis", "Couleur terne"],
    "Mesure",
    "Couleur unique, avertissements sur 65 % des faces.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Paquet neutre", "Paquet de dix", "Paquet familial", "Paquet rechargeable")))
C(Carte("v71-075-15", "075-20", "prises-en-charge", "À quoi sert le score ?", "unique", 2,
    "Connaître la dépendance nicotinique : à quoi cela sert-il en pratique ?",
    ["Doser les substituts"],
    ["Patch et formes orales", "Ajustement ensuite"],
    "Utilité",
    "Plus la dépendance est forte, plus la dose initiale l’est.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Doser les substituts", "Prédire un cancer", "Fixer la date d’arrêt", "Rembourser la consultation")))
C(Carte("v71-075-16", "075-20", "signes", "Patch et gommes ensemble", "unique", 2,
    "Quel comportement justifie d’associer patch et gommes dès le début ?",
    ["Fume dès le réveil"],
    ["Forte dépendance", "Se lève la nuit"],
    "Comportement",
    "Il lui faut une forme rapide pour les envies.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Fume dès le réveil", "Fume en soirée seulement", "Fume moins de cinq par jour", "Fume le week-end")))
C(Carte("v71-075-17", "075-25", "sante-publique", "Le portefeuille du fumeur", "unique", 1,
    "Quelle mesure fiscale fait le plus reculer le tabagisme des jeunes ?",
    ["Augmentation du prix du tabac"],
    ["Effet surtout chez les moins aisés", "Taxe dissuasive"],
    "Mesure",
    "L’effet est net si la hausse est forte et répétée.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Augmentation du prix du tabac", "Baisse de la TVA des patchs", "Taxe sur les cendriers", "Impôt sur les bureaux de presse")))
C(Carte("v71-075-18", "075-20", "signes", "Le premier geste du matin ?", "unique", 1,
    "Dépendance nicotinique : quelle information demander en priorité ?",
    ["Délai de la première cigarette"],
    ["Moins de 5 minutes : forte", "Test de Fagerström"],
    "Information",
    "Moins de cinq minutes signe une dépendance forte.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Délai de la première cigarette", "Âge de la première bouffée", "Marque habituelle", "Nombre de tentatives d’arrêt")))
C(Carte("v71-075-19", "075-02", "mecanismes", "Trois chaînes à la fois", "unique", 2,
    "Dépendance à la cigarette : quelles dimensions explorer avant un sevrage ?",
    ["Pharmacologique, comportementale, psychologique"],
    ["Nicotine, gestes, plaisir", "Aides différentes"],
    "Dimensions",
    "Chacune relève d’une aide différente.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Pharmacologique, comportementale, psychologique", "Génétique, sociale, religieuse", "Visuelle, auditive, tactile", "Digestive, cardiaque, pulmonaire")))
C(Carte("v71-075-20", "075-02", "scores", "Le matin au réveil", "unique", 1,
    "Heure de la première cigarette et nombre quotidien : quel type de dépendance chiffrent-ils ?",
    ["Physique"],
    ["Score de 0 à 10", "Guide la dose du patch"],
    "Type",
    "Son score guide la dose de substituts.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Physique", "Affective", "Sociale", "Gestuelle")))
C(Carte("v71-075-21", "075-02", "signes", "Le plus dur au début", "unique", 1,
    "Arrêt de la cigarette : à quel moment irritabilité et envies culminent-elles ?",
    ["Première semaine"],
    ["Déclin en un mois", "Substituts dès le premier jour"],
    "Moment",
    "Les symptômes déclinent ensuite en un mois.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Première semaine", "Troisième mois", "Sixième mois", "Première année")))
C(Carte("v71-075-22", "075-11", "medicaments", "Un sachet venu du Nord", "unique", 2,
    "Petit sachet glissé entre gencive et lèvre par un hockeyeur suédois : quel produit ?",
    ["Snus"],
    ["Interdit de vente hors Suède", "Nicotine élevée"],
    "Produit",
    "Seule la Suède peut le vendre dans l’Union européenne.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Snus", "Chicha", "Cigarillo", "Puff")))
C(Carte("v71-075-23", "075-11", "mecanismes", "Sept secondes jusqu’au cerveau", "unique", 1,
    "Quel alcaloïde du tabac atteint le cerveau en quelques secondes et libère de la dopamine ?",
    ["Nicotine"],
    ["Récepteurs cholinergiques", "Ne cause pas le cancer"],
    "Substance",
    "Elle n’est pas la cause des cancers.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Nicotine", "Goudron", "Monoxyde de carbone", "Benzène")))
C(Carte("v71-075-24", "075-01", "sante-publique", "Presque tous évitables", "unique", 1,
    "Cancers du poumon : quelle proportion disparaîtrait sans la cigarette ?",
    ["Environ 80 à 90 %"],
    ["Première cause évitable", "Durée plus que dose"],
    "Proportion",
    "La durée compte plus que la quantité fumée.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Environ 80 à 90 %", "Environ 10 à 20 %", "Environ 30 à 40 %", "Environ 50 %")))
C(Carte("v71-075-25", "075-01", "prises-en-charge", "Préparer le bloc", "unique", 2,
    "Prothèse de hanche programmée chez un fumeur : combien de temps avant arrêter ?",
    ["6 à 8 semaines"],
    ["Cicatrisation, infections", "Bénéfice même si plus tard"],
    "Délai",
    "Un arrêt plus tardif reste bénéfique.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+6 à 8 semaines", "2 à 3 jours", "La veille", "12 à 18 mois au moins")))
C(Carte("v71-075-26", "075-25", "sante-publique", "Trente jours ensemble", "unique", 1,
    "Défi collectif de trente jours sans cigarette : quel mois de l’année ?",
    ["Novembre"],
    ["Santé publique France", "Kit gratuit"],
    "Mois",
    "La journée mondiale sans tabac a lieu, elle, le 31 mai.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Novembre", "Janvier", "Mai", "Septembre")))
C(Carte("v71-075-27", "075-25", "seuils", "Le cœur respire", "unique", 1,
    "Sevrage tabagique : quand le danger coronaire est-il réduit de moitié ?",
    ["1 an"],
    ["Bénéfice rapide", "À tout âge"],
    "Délai",
    "Le risque de cancer du poumon baisse bien plus lentement.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+1 an", "1 semaine", "10 ans", "20 ans")))
C(Carte("v71-075-28", "075-25", "sante-publique", "Un mois qui compte", "unique", 2,
    "Trente jours sans fumer : quel multiplicateur de réussite définitive ?",
    ["5"],
    ["Argument de campagne", "Symptômes de manque passés"],
    "Multiplicateur",
    "Après un mois, le manque physique a presque disparu.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+5", "2", "20", "50")))
C(Carte("v71-075-29", "075-20", "seuils", "Le haut de l’échelle", "unique", 2,
    "Substituts combinés d’emblée : quelle plage de Fagerström les justifie ?",
    ["7 à 10"],
    ["Première cigarette au réveil", "Substituts combinés"],
    "Tranche",
    "On associe alors patchs et formes orales d’emblée.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+7 à 10", "0 à 2", "3 à 4", "5 à 6")))
C(Carte("v71-075-30", "075-20", "scores", "Un test en une minute", "unique", 1,
    "Version abrégée du Fagerström : combien d’éléments cote-t-on ?",
    ["2"],
    ["Délai après le réveil", "Nombre quotidien"],
    "Nombre",
    "Le délai après le réveil est l’élément le plus informatif.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+2", "6", "10", "4")))
C(Carte("v71-075-31", "075-22", "complications", "Un effet à double sens", "unique", 1,
    "Quelle MICI récidive davantage après chirurgie chez le fumeur ?",
    ["Maladie de Crohn"],
    ["Iléon terminal", "Sevrage très bénéfique"],
    "Maladie",
    "La rectocolite, à l’inverse, est moins fréquente chez le fumeur.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Maladie de Crohn", "Rectocolite hémorragique", "Maladie cœliaque", "Diverticulose colique")))
C(Carte("v71-075-32", "075-08", "sante-publique", "Un adulte dans chaque groupe", "unique", 2,
    "Enquête française : quelle part de fumeurs quotidiens parmi les adultes ?",
    ["Un sur cinq"],
    ["Gradient social marqué", "En recul depuis 2016"],
    "Part",
    "Le gradient social est très marqué.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Un sur cinq", "Un sur deux", "Un sur trente", "Deux sur trois")))
C(Carte("v71-075-33", "075-08", "sante-publique", "Rattraper les hommes, hélas", "unique", 1,
    "Générations de femmes fumeuses depuis les années 1970 : quel effet sur la mortalité ?",
    ["Hausse du cancer du poumon"],
    ["Mortalité proche ou au-dessus du cancer du sein", "Délai de vingt à trente ans"],
    "Conséquence",
    "L’effet suit la consommation de vingt à trente ans.",
    ("Santé publique France · Baromètre de Santé publique France, tabac", "https://www.santepubliquefrance.fr/determinants-de-sante/tabac"), saisie=unique("+Hausse du cancer du poumon", "Baisse des infarctus", "Baisse de l’espérance de vie des hommes", "Hausse des cancers du sang de l’enfant")))
C(Carte("v71-075-34", "075-17", "sante-publique", "La fumée des autres", "unique", 2,
    "Non-fumeuse mariée à un fumeur : de combien son cancer bronchique devient-il plus probable ?",
    ["≈ + 25 %"],
    ["Tabagisme passif", "Infarctus également majoré"],
    "Sur-risque",
    "Le risque d’infarctus augmente dans la même proportion.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+≈ + 25 %", "≈ + 2 %", "≈ + 150 %", "≈ + 400 %")))
C(Carte("v71-075-35", "075-19", "biologie", "La trace dans l’urine", "unique", 2,
    "Fumeur qui nie : quel dosage urinaire trahit le tabac des trois derniers jours ?",
    ["Cotinine"],
    ["Demi-vie plus longue que la nicotine", "Positif aussi sous patch"],
    "Dosage",
    "Un patch le positive aussi.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Cotinine", "Carboxyhémoglobine", "Créatinine", "Éthylglucuronide")))
C(Carte("v71-075-36", "075-19", "seuils", "Souffler dans l’appareil", "unique", 1,
    "Monoxyde de carbone expiré : quel seuil évoque un tabagisme ?",
    ["≥ 10 ppm"],
    ["Test des dernières heures", "Outil de motivation"],
    "Seuil",
    "Il reflète les dernières heures.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+≥ 10 ppm", "≥ 1 ppm", "≥ 50 ppm", "≥ 100 ppm")))
C(Carte("v71-075-37", "075-19", "prises-en-charge", "Une question suffit", "unique", 1,
    "Conseil minimal chez un fumeur : après « fumez-vous ? », que demander ?",
    ["Souhaitez-vous arrêter de fumer ?"],
    ["Moins de trois minutes", "Remise d’une brochure"],
    "Question",
    "Une brochure est ensuite remise.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Souhaitez-vous arrêter de fumer ?", "Combien dépensez-vous en tabac ?", "Quelle marque fumez-vous ?", "Vos parents fumaient-ils ?")))
C(Carte("v71-075-38", "075-19", "seuils", "Trente ans de fumée", "unique", 1,
    "Vingt cigarettes par jour de 18 à 48 ans : quelle consommation cumulée ?",
    ["30 paquets-années"],
    ["Paquets par jour fois années", "Un paquet, vingt cigarettes"],
    "Total",
    "On multiplie les paquets quotidiens par les années.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+30 paquets-années", "18 paquets-années", "48 paquets-années", "600 paquets-années")))
C(Carte("v71-075-39", "075-21", "signes", "Les premières heures sans tabac", "unique", 1,
    "Dernière cigarette hier matin : quand commencent les signes de manque ?",
    ["Dans les 24 heures"],
    ["Irritabilité, fringales", "Pic vers le troisième jour"],
    "Délai",
    "Un substitut nicotinique débuté le jour même les atténue.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+Dans les 24 heures", "Au bout d’une semaine", "Après un mois", "Dès la première minute")))
C(Carte("v71-075-40", "075-21", "signes", "Tenir un mois", "unique", 2,
    "Irritabilité et sommeil agité après l’arrêt du tabac : combien de temps cela dure-t-il ?",
    ["2 à 4 semaines"],
    ["Plus fort la première semaine", "Prise d’appétit plus durable"],
    "Durée",
    "L’envie de fumer, elle, peut resurgir par moments bien plus tard.",
    ("Collège universitaire national des enseignants d’addictologie · Référentiel", "https://www.cunea.fr"), saisie=unique("+2 à 4 semaines", "1 à 2 heures", "3 à 5 ans", "9 à 12 mois")))
C(Carte("v71-075-41", "075-29", "signes", "Fumer pour tenir", "unique", 2,
    "Fumeur dépendant : quelle comorbidité psychique fréquente rechercher ?",
    ["Des troubles anxio-dépressifs"],
    ["HAD", "Échec du sevrage"],
    "Comorbidité",
    "Leur traitement améliore les chances d’arrêt.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Des troubles anxio-dépressifs", "Des troubles psychotiques aigus", "Des troubles dissociatifs", "Des troubles factices")))
C(Carte("v71-075-42", "075-29", "signes", "Rien que du tabac ?", "unique", 2,
    "Tabagisme du jeune adulte : quel autre produit fumé rechercher ?",
    ["L’usage de cannabis"],
    ["Joint", "CAST"],
    "Produit",
    "On interroge aussi sur l’alcool.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+L’usage de cannabis", "L’usage de bétel", "L’usage de cacao", "L’usage de caféine")))
C(Carte("v71-075-43", "075-29", "imagerie", "Souffler dans l’appareil", "unique", 1,
    "Fumeur à 30 paquets-années : quel examen dépiste une obstruction bronchique ?",
    ["Une spirométrie"],
    ["VEMS/CV", "BPCO"],
    "Examen",
    "On examine aussi la bouche et on mesure la pression artérielle.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Une spirométrie", "Une oxymétrie d’effort", "Une fibroscopie", "Une radiographie du thorax")))
C(Carte("v71-075-44", "075-28", "medicaments", "Un patch sur un cœur malade ?", "unique", 2,
    "Substituts nicotiniques : que dire de leur usage chez un coronarien récent ?",
    ["Ils sont autorisés après infarctus"],
    ["Moins dangereux que la cigarette", "Dose suffisante"],
    "Avis",
    "Le patch libère la nicotine lentement, sans monoxyde de carbone.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+Ils sont autorisés après infarctus", "Ils sont interdits pendant un an", "Ils remplacent l’aspirine", "Ils imposent une coronarographie")))
C(Carte("v71-075-45", "075-28", "prises-en-charge", "J2 d’un stent", "unique", 1,
    "Fumeur au lit pour un infarctus : pourquoi lui parler d’arrêt dès maintenant ?",
    ["L’hospitalisation est un moment favorable"],
    ["Motivation", "Équipe de liaison"],
    "Raison",
    "L’arrêt complet vaut mieux que la réduction.",
    ("HAS 2014 · Arrêt de la consommation de tabac : du dépistage au maintien de l’abstinence", "https://www.has-sante.fr/jcms/c_1718021/fr/arret-de-la-consommation-de-tabac-du-depistage-individuel-au-maintien-de-l-abstinence-en-premier-recours"), saisie=unique("+L’hospitalisation est un moment favorable", "Le tabac calme la douleur", "Les patchs sont interdits ensuite", "La loi l’impose avant la sortie")))
