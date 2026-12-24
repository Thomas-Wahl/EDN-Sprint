"""Item 64 · Troubles bipolaires de l’adolescent et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

DSM = ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787")
CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr")
HAS = ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr")
ANSM = ("ANSM · Valproate et dérivés : conditions de prescription chez les filles et femmes", "https://ansm.sante.fr")
CANMAT = ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609")

LOT = Lot(items=[64], theme={64: "psy"}, icone={64: "mind"}, etiquette={64: "Bipolarité"})
C = LOT.cartes.append

C(Carte("bip-manie-def", "64-01", "scores", "Épisode maniaque", "multi", 1,
    "Critères d’un épisode maniaque selon le DSM-5 ?",
    ["Humeur élevée ou irritable et énergie accrue ≥ 1 semaine, altération marquée"],
    ["Ou hospitalisation", "Trois symptômes"],
    "Une semaine",
    "Épisode maniaque : période nette d’humeur élevée, expansive ou irritable et d’augmentation de l’activité ou de l’énergie, presque toute la journée, pendant au moins 1 semaine (ou toute durée si hospitalisation), avec au moins 3 symptômes (4 si humeur seulement irritable) : estime de soi augmentée, réduction du besoin de sommeil, logorrhée, fuite des idées, distractibilité, hyperactivité, conduites à risque. Altération marquée du fonctionnement, hospitalisation ou caractéristiques psychotiques.",
    DSM, saisie=multiple("+Durée d’au moins une semaine", "+Augmentation de l’énergie", "+Altération marquée du fonctionnement", "+Possibles caractéristiques psychotiques", "Durée minimale de deux semaines", "Absence de retentissement")))
C(Carte("bip-duree", "64-02", "seuils", "Durée de l’hypomanie", "slider", 1,
    "Durée minimale d’un épisode hypomaniaque selon le DSM-5 ?",
    ["4 jours"],
    ["Consécutifs", "Manie : 7 jours"],
    "Jours",
    "Épisode hypomaniaque : mêmes symptômes que la manie, pendant au moins 4 jours consécutifs, avec un changement net du fonctionnement observable par l’entourage, mais sans altération marquée, sans hospitalisation et sans caractéristique psychotique (sinon, c’est une manie). L’épisode maniaque dure au moins 7 jours.",
    DSM, saisie=curseur("Durée (jours)", 4, 1, 14, 1, "jours")))
C(Carte("bip-hypo-manie", "64-02", "maladies", "Manie ou hypomanie", "sort", 2,
    "Critère de manie ou d’hypomanie ?",
    ["Manie : psychose, hospitalisation, altération marquée ; hypomanie : changement observable"],
    ["Durée", "Gravité fonctionnelle"],
    "Retentissement",
    "La présence de caractéristiques psychotiques, la nécessité d’une hospitalisation ou une altération marquée du fonctionnement signent un épisode maniaque. L’hypomanie est un changement net et observable, d’au moins 4 jours, sans altération marquée.",
    DSM, saisie=tri("Manie", "Hypomanie", a=["Idées délirantes de grandeur", "Hospitalisation nécessaire", "Durée d’au moins 7 jours"], b=["Changement observable par l’entourage", "Pas d’altération marquée", "Durée d’au moins 4 jours"])))
C(Carte("bip-depression-def", "64-03", "scores", "Épisode dépressif bipolaire", "truefalse", 2,
    "Épisode dépressif d’un trouble bipolaire : vrai ou faux ?",
    ["Mêmes critères que l’EDC : 5 symptômes, 2 semaines"],
    ["Antécédent maniaque ou hypomaniaque", "Polarité"],
    "Critères",
    "L’épisode dépressif du trouble bipolaire répond aux mêmes critères que l’épisode dépressif caractérisé (au moins 5 symptômes dont humeur dépressive ou perte d’intérêt, presque tous les jours pendant au moins 2 semaines). C’est l’antécédent d’épisode maniaque ou hypomaniaque qui le rattache à un trouble bipolaire. Les épisodes dépressifs sont plus longs et plus fréquents que les épisodes maniaques.",
    DSM, saisie=vrai_faux("V Les critères sont ceux de l’épisode dépressif caractérisé | Les critères sont différents de ceux de l’épisode dépressif caractérisé", "V Il dure au moins deux semaines | Il dure au moins un mois", "F Il dure au moins une semaine | Une semaine suffit pour un épisode maniaque", "V Les phases dépressives dominent l’évolution | Les phases maniaques dominent l’évolution")))
C(Carte("bip-types", "64-04", "maladies", "Trouble bipolaire I ou II", "match", 2,
    "Associe chaque histoire au diagnostic.",
    ["Type I : au moins un épisode maniaque ; type II : hypomanie et dépression"],
    ["Cyclothymie", "Pas de manie dans le type II"],
    "Type",
    "Trouble bipolaire de type I : au moins un épisode maniaque (les épisodes dépressifs sont fréquents mais non nécessaires). Type II : au moins un épisode hypomaniaque et au moins un épisode dépressif caractérisé, sans épisode maniaque. Cyclothymie : au moins 2 ans de symptômes hypomaniaques et dépressifs ne remplissant pas les critères d’épisode.",
    DSM, saisie=appariement(("Un épisode maniaque isolé", "Trouble bipolaire de type I"), ("Hypomanie et épisode dépressif caractérisé", "Trouble bipolaire de type II"), ("Fluctuations infraliminaires depuis deux ans", "Cyclothymie"))))
C(Carte("bip-prevalence", "64-05", "sante-publique", "Prévalence", "slider", 2,
    "Prévalence vie entière des troubles bipolaires de type I et II ?",
    ["2 %"],
    ["Spectre plus large", "Sex-ratio proche de 1"],
    "Pourcentage",
    "La prévalence vie entière des troubles bipolaires de type I et II est d’environ 1 à 2 % (jusqu’à 4 à 5 % pour le spectre bipolaire). Le sex-ratio est proche de 1 pour le type I. Début typique entre 15 et 25 ans ; retard diagnostique moyen d’environ 8 à 10 ans.",
    HAS, saisie=curseur("Prévalence (%)", 2, 0, 10, 1, "%")))
C(Carte("bip-pronostic", "64-06", "complications", "Morbi-mortalité", "multi", 2,
    "Morbi-mortalité associée aux troubles bipolaires ?",
    ["Suicide, addictions, anxiété, maladies cardiovasculaires et métaboliques, espérance de vie réduite"],
    ["Retard diagnostique", "Comorbidités"],
    "Pronostic",
    "Les troubles bipolaires sont parmi les maladies les plus handicapantes : risque suicidaire très élevé (tentatives fréquentes, décès par suicide nettement plus fréquent que dans la population générale), comorbidités psychiatriques (troubles anxieux, addictions dont alcool et cannabis, TDAH), comorbidités somatiques (syndrome métabolique, maladies cardiovasculaires), retentissement social et professionnel, espérance de vie réduite d’environ 10 ans.",
    CNUP, saisie=multiple("+Risque suicidaire élevé", "+Addictions", "+Syndrome métabolique", "+Espérance de vie réduite", "Guérison spontanée habituelle", "Absence de récidive")))
C(Carte("bip-fdr", "64-06", "etiologies", "Facteurs de rechute", "multi", 2,
    "Facteurs favorisant une rechute thymique ?",
    ["Arrêt du traitement, privation de sommeil, substances, antidépresseur seul, post-partum"],
    ["Rythmes sociaux", "Observance"],
    "Rechute",
    "Facteurs de rechute : mauvaise observance ou arrêt brutal du thymorégulateur (lithium surtout), privation de sommeil et désynchronisation des rythmes (décalage horaire, travail de nuit), consommation de substances (alcool, cannabis, cocaïne), événements de vie stressants, antidépresseur sans thymorégulateur (virage maniaque), post-partum, corticoïdes, variations saisonnières.",
    CNUP, saisie=multiple("+Arrêt du lithium", "+Privation de sommeil", "+Antidépresseur en monothérapie", "+Post-partum", "Activité physique régulière", "Psychoéducation")))
C(Carte("bip-etiologie", "64-07", "mecanismes", "Étiologie multifactorielle", "truefalse", 2,
    "Étiologie des troubles bipolaires : vrai ou faux ?",
    ["Forte héritabilité, gènes multiples et facteurs environnementaux"],
    ["Apparentés au premier degré", "Traumatismes"],
    "Gènes et environnement",
    "L’étiologie est multifactorielle : composante génétique forte (héritabilité estimée entre 60 et 85 %, risque multiplié chez les apparentés du premier degré, déterminisme polygénique), facteurs environnementaux (traumatismes infantiles, stress, substances, perturbations des rythmes circadiens), interactions gène-environnement. Il n’existe pas de gène unique ni de test diagnostique.",
    CNUP, saisie=vrai_faux("V L’héritabilité est élevée | L’héritabilité est faible", "F Un gène unique est responsable | Aucun gène unique n’est responsable", "V Les traumatismes infantiles sont des facteurs de risque | Les traumatismes infantiles sont protecteurs", "F Un test génétique confirme le diagnostic | Aucun test génétique ne confirme le diagnostic")))
C(Carte("bip-manie-semio", "64-08", "signes", "Sémiologie maniaque", "multi", 1,
    "Signes du syndrome maniaque ?",
    ["Euphorie ou irritabilité, tachypsychie, logorrhée, hyperactivité, insomnie sans fatigue, désinhibition"],
    ["Tachypsychie", "Comportement"],
    "Accélération",
    "Syndrome maniaque : humeur euphorique, expansive ou irritable, labile, hyperesthésie affective ; accélération psychique (tachypsychie, fuite des idées, coq-à-l’âne, distractibilité, logorrhée) ; hyperactivité désordonnée et improductive, réduction du besoin de sommeil sans fatigue, désinhibition (dépenses, sexualité, familiarité), idées de grandeur pouvant devenir délirantes, signes physiques (amaigrissement, déshydratation).",
    CNUP, saisie=multiple("+Réduction du besoin de sommeil", "+Fuite des idées", "+Dépenses inconsidérées", "+Irritabilité", "Ralentissement psychomoteur", "Hypersomnie")))
C(Carte("bip-mixte", "64-08", "signes", "Caractéristiques mixtes", "single", 3,
    "Épisode maniaque avec tristesse, idées suicidaires et agitation : spécification ?",
    ["Caractéristiques mixtes"],
    ["Risque suicidaire majeur", "Pas d’antidépresseur"],
    "Spécification",
    "Un épisode maniaque, hypomaniaque ou dépressif peut présenter des caractéristiques mixtes (symptômes du pôle opposé). Ces états associent souvent agitation, anxiété, irritabilité et idées suicidaires : risque suicidaire majeur. Les antidépresseurs sont à éviter ; traitement par thymorégulateur ou antipsychotique.",
    DSM, saisie=unique("+Caractéristiques mixtes", "Caractéristiques mélancoliques", "Caractéristiques atypiques", "Cycles rapides")))
C(Carte("bip-depression-semio", "64-09", "signes", "Sémiologie dépressive", "multi", 1,
    "Symptômes du syndrome dépressif ?",
    ["Humeur triste, anhédonie, ralentissement, troubles du sommeil et de l’appétit, idées de mort"],
    ["Cinq symptômes", "Deux semaines"],
    "Neuf symptômes",
    "Syndrome dépressif : humeur dépressive, perte d’intérêt ou de plaisir (anhédonie), modification de l’appétit et du poids, insomnie ou hypersomnie, agitation ou ralentissement psychomoteur, fatigue, sentiment de dévalorisation ou de culpabilité, troubles de la concentration, idées de mort ou idées suicidaires.",
    DSM, saisie=multiple("+Anhédonie", "+Ralentissement psychomoteur", "+Culpabilité", "+Idées de mort", "Fuite des idées", "Euphorie")))
C(Carte("bip-depression-indices", "64-10", "signes", "Dépression évocatrice de bipolarité", "multi", 2,
    "Caractéristiques d’un épisode dépressif évocatrices d’un trouble bipolaire ?",
    ["Début précoce, hypersomnie, ralentissement, psychose, post-partum, virage sous antidépresseur, antécédents familiaux"],
    ["Rechercher l’hypomanie", "Résistance"],
    "Indices",
    "Évoquent une dépression bipolaire : début précoce (avant 25 ans), début brutal, caractéristiques atypiques (hypersomnie, hyperphagie), ralentissement psychomoteur marqué, caractéristiques psychotiques ou mixtes, survenue en post-partum, épisodes nombreux et récurrents, virage de l’humeur ou résistance sous antidépresseur, antécédents familiaux de trouble bipolaire. Toujours rechercher des antécédents d’hypomanie (interroger l’entourage).",
    HAS, saisie=multiple("+Début avant 25 ans", "+Hypersomnie", "+Virage sous antidépresseur", "+Antécédents familiaux de bipolarité", "Début après 70 ans", "Réponse rapide aux antidépresseurs")))
C(Carte("bip-diff", "64-11", "etiologies", "Diagnostics différentiels", "sort", 2,
    "Diagnostic différentiel psychiatrique ou non psychiatrique d’un état maniaque ?",
    ["Psychiatrique : schizophrénie, borderline, toxiques ; non psychiatrique : hyperthyroïdie, corticoïdes, tumeur frontale"],
    ["Premier épisode tardif", "Bilan organique"],
    "Différentiel",
    "Différentiels psychiatriques : trouble schizo-affectif, schizophrénie, trouble de personnalité borderline, TDAH, intoxication par psychostimulants (cocaïne, amphétamines). Causes non psychiatriques (manie secondaire, à évoquer surtout si premier épisode après 40 ans) : hyperthyroïdie, corticoïdes, lévodopa, lésions frontales (tumeur, AVC), épilepsie, sclérose en plaques, démence frontotemporale, neurosyphilis, VIH.",
    CNUP, saisie=tri("Psychiatrique", "Non psychiatrique", a=["Trouble schizo-affectif", "Personnalité borderline", "TDAH"], b=["Hyperthyroïdie", "Corticothérapie", "Tumeur frontale"])))
C(Carte("bip-principes", "64-12", "prises-en-charge", "Principes de prise en charge", "multi", 2,
    "Principes généraux de la prise en charge d’un trouble bipolaire ?",
    ["Hospitalisation si manie, thymorégulateur, psychoéducation, alliance, suivi somatique"],
    ["Long cours", "Entourage"],
    "Globale",
    "La prise en charge est globale et au long cours : évaluation du risque suicidaire et de la dangerosité, hospitalisation habituelle pour une manie (sans consentement si besoin), traitement de l’épisode aigu puis thymorégulateur de prévention, arrêt des antidépresseurs en cas de manie ou d’état mixte, psychoéducation du patient et de l’entourage, régularité des rythmes, prise en charge des comorbidités addictives et somatiques, coordination entre psychiatre et médecin généraliste, ALD.",
    CNUP, saisie=multiple("+Hospitalisation d’un épisode maniaque", "+Arrêt de l’antidépresseur en cas de manie", "+Psychoéducation", "+Suivi somatique", "Antidépresseur au long cours", "Prise en charge limitée à l’épisode aigu")))
C(Carte("bip-aigu", "64-13", "medicaments", "Traitement de l’épisode aigu", "sort", 2,
    "Traitement adapté à un épisode maniaque ou dépressif bipolaire ?",
    ["Manie : antipsychotique atypique, lithium ; dépression : quétiapine, lithium, lamotrigine"],
    ["Pas d’antidépresseur seul", "Électroconvulsivothérapie"],
    "Polarité",
    "Épisode maniaque : antipsychotique de deuxième génération (aripiprazole, olanzapine, rispéridone, quétiapine) ou lithium (ou valproate en dehors des femmes en âge de procréer), éventuellement benzodiazépine pour l’agitation, arrêt des antidépresseurs. Épisode dépressif bipolaire : quétiapine, lithium, lamotrigine ; un antidépresseur ne s’envisage qu’associé à un thymorégulateur, jamais seul. Électroconvulsivothérapie dans les formes sévères ou résistantes.",
    CANMAT, saisie=tri("Épisode maniaque", "Épisode dépressif bipolaire", a=["Olanzapine", "Rispéridone", "Benzodiazépine pour l’agitation"], b=["Lamotrigine", "Antidépresseur associé à un thymorégulateur", "Quétiapine en monothérapie"])))
C(Carte("bip-antidep", "64-13", "medicaments", "Antidépresseurs et bipolarité", "truefalse", 2,
    "Antidépresseurs dans le trouble bipolaire : vrai ou faux ?",
    ["Jamais seuls ; arrêt en cas de manie ou d’état mixte"],
    ["Virage maniaque", "Cycles rapides"],
    "Virage",
    "Les antidépresseurs en monothérapie exposent au virage maniaque, aux états mixtes et à l’accélération des cycles. Ils ne s’utilisent qu’en association à un thymorégulateur, pour des durées limitées, et sont arrêtés en cas de manie, d’hypomanie ou d’état mixte.",
    CANMAT, saisie=vrai_faux("F Un antidépresseur seul est le traitement de référence | Un antidépresseur seul est déconseillé", "V Ils exposent au virage maniaque | Ils n’exposent pas au virage maniaque", "V Ils sont arrêtés en cas d’état mixte | Ils sont poursuivis en cas d’état mixte", "V Ils peuvent accélérer les cycles | Ils ralentissent les cycles")))
C(Carte("bip-lithium", "64-14", "medicaments", "Lithium", "multi", 2,
    "Lithium : vrai pour quels éléments ?",
    ["Référence préventive, anti-suicide, lithiémie 0,5-0,8, surveillance rein et thyroïde"],
    ["Marge thérapeutique étroite", "Interaction"],
    "Référence",
    "Le lithium est le thymorégulateur de référence pour la prévention des récidives (effet anti-suicide démontré). Bilan préalable : créatinine, ionogramme, TSH, calcémie, ECG, βhCG. Lithiémie cible en prévention entre 0,5 et 0,8 mmol/L (jusqu’à 1,2 en phase aiguë). Surveillance : créatinine, TSH, calcémie. Interactions augmentant la lithiémie : AINS, IEC, sartans, diurétiques thiazidiques, déshydratation. Effets : tremblement, hypothyroïdie, diabète insipide néphrogénique, insuffisance rénale.",
    CANMAT, saisie=multiple("+Effet anti-suicide", "+Surveillance de la TSH", "+Surveillance de la créatinine", "+Interaction avec les AINS", "Lithiémie cible de 2 mmol/L", "Pas de surveillance biologique")))
C(Carte("bip-indications-fond", "64-14", "prises-en-charge", "Indications du traitement de fond", "truefalse", 3,
    "Traitement thymorégulateur au long cours : vrai ou faux ?",
    ["Indiqué dès le premier épisode maniaque, pour plusieurs années"],
    ["Valproate", "Lamotrigine"],
    "Long cours",
    "Un traitement de fond est indiqué dès le diagnostic de trouble bipolaire de type I (premier épisode maniaque) et dans le type II après plusieurs épisodes, pour plusieurs années voire à vie. Molécules : lithium (référence), antipsychotiques de deuxième génération (aripiprazole, quétiapine), lamotrigine (prévention des rechutes dépressives), valproate en dernier recours chez la femme en âge de procréer. Arrêt progressif seulement, sous surveillance.",
    CANMAT, saisie=vrai_faux("V Il est indiqué dès un premier épisode maniaque | Il est réservé aux patients ayant eu dix épisodes", "F Il s’arrête à la fin de l’épisode | Il se poursuit au long cours après l’épisode", "V La lamotrigine prévient surtout les rechutes dépressives | La lamotrigine prévient surtout les rechutes maniaques", "V L’arrêt doit être progressif | L’arrêt doit être brutal")))
C(Carte("bip-valproate-ancien", "64-14", "medicaments", "Valproate chez la femme", "sort", 3,
    "Valproate chez la femme en âge de procréer : ancienne règle ou règle actuelle ?",
    ["Actuel : contre-indiqué sauf échec des alternatives, programme de prévention des grossesses"],
    ["ANSM", "Tératogène"],
    "Valproate",
    "Ancienne pratique : valproate et divalproate utilisés en première intention quel que soit le sexe. Règle actuelle (ANSM, depuis 2015-2018) : chez les filles, adolescentes et femmes en âge de procréer, le valproate est contre-indiqué dans le trouble bipolaire sauf inefficacité ou intolérance des alternatives, avec programme de prévention des grossesses, accord de soins annuel signé et contraception efficace ; il est contre-indiqué pendant la grossesse dans le trouble bipolaire (malformations, troubles neurodéveloppementaux).",
    ANSM, saisie=tri("Ancienne règle", "Règle actuelle", a=["Valproate en première intention chez toute patiente", "Simple information orale sur le risque"], b=["Accord de soins annuel signé", "Contraception efficace obligatoire", "Contre-indiqué pendant la grossesse"])))
C(Carte("bip-non-pharmaco", "64-15", "prises-en-charge", "Traitements non pharmacologiques", "multi", 2,
    "Traitements non pharmacologiques au long cours du trouble bipolaire ?",
    ["Psychoéducation, TCC, thérapie interpersonnelle et des rythmes sociaux, thérapie familiale"],
    ["Prodromes", "Observance"],
    "Psychothérapies",
    "Au long cours, en association au traitement médicamenteux : psychoéducation individuelle ou en groupe (connaissance de la maladie, repérage des signes précurseurs de rechute, observance, hygiène de vie), thérapie cognitive et comportementale, thérapie interpersonnelle et d’aménagement des rythmes sociaux, thérapie familiale, remédiation cognitive, réhabilitation psychosociale, pair-aidance.",
    CNUP, saisie=multiple("+Psychoéducation", "+Thérapie des rythmes sociaux", "+Thérapie familiale", "+Repérage des signes précurseurs", "Psychanalyse en remplacement du traitement", "Privation de sommeil thérapeutique au long cours")))
C(Carte("bip-mg", "64-16", "prises-en-charge", "Rôle du médecin généraliste", "multi", 2,
    "Rôle du médecin généraliste chez un patient bipolaire sous lithium ?",
    ["Suivi somatique et métabolique, surveillance du lithium, interactions, repérage des rechutes"],
    ["Poids", "Tératogénicité"],
    "Somatique",
    "Le médecin généraliste assure le suivi somatique (poids, périmètre abdominal, pression artérielle, glycémie et bilan lipidique sous antipsychotiques, tabac), la surveillance du lithium (lithiémie, créatinine, TSH, calcémie), la vigilance sur les interactions (AINS, IEC, thiazidiques), la contraception et le projet de grossesse, le repérage précoce des rechutes et du risque suicidaire, en lien avec le psychiatre.",
    HAS, saisie=multiple("+Surveillance du syndrome métabolique", "+Éviter les AINS sous lithium", "+Contraception et projet de grossesse", "+Repérage des signes de rechute", "Arrêt du lithium en cas d’euthymie", "Antidépresseur en cas de tristesse")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "bip-manie-def": "episodes-maniaques",
    "bip-duree": "edn-064-02-v58",
    "bip-depression-def": "edn-064-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("bip-v-valpro", "064-12", "medicaments", "Thymorégulateur et grossesse", "single", 6,
    "Trouble bipolaire, femme en âge de procréer : thymorégulateur à éviter ?",
    ["Valproate"],
    ["Tératogène", "Spina bifida", "Neurodéveloppement"],
    "Contraception",
    "Prise en charge du trouble bipolaire : hospitalisation si manie ou risque suicidaire, thymorégulateur (lithium, valproate, antipsychotique atypique, lamotrigine pour la prévention dépressive), psychoéducation, hygiène de vie. Le valproate est contre-indiqué chez la femme en âge de procréer sauf exception (tératogène et neurodéveloppemental).",
    ANSM, saisie=unique("+Valproate", "Lithium", "Quétiapine", "Lamotrigine")))
C(Carte("bip-v-semio", "064-09", "signes", "Sémiologie dépressive", "truefalse", 5,
    "Sémiologie du syndrome dépressif : vrai ou faux ?",
    ["Tristesse, anhédonie, ralentissement, idées de mort"],
    ["Plaisir", "Durée", "Suicide"],
    "Épisode",
    "Syndrome dépressif : humeur triste ou anhédonie (au moins l’un des deux), avec troubles du sommeil et de l’appétit, ralentissement ou agitation, fatigue, culpabilité, troubles de concentration, idées de mort ou suicidaires ; au moins 5 symptômes pendant 2 semaines, avec retentissement.",
    DSM, saisie=vrai_faux("V L’anhédonie est un symptôme central | L’anhédonie est un symptôme accessoire",
                          "V Les symptômes durent au moins 2 semaines | Les symptômes durent au moins 2 jours",
                          "F Les idées de mort sont rares dans la dépression | Les idées de mort sont fréquentes dans la dépression")))
C(Carte("bip-v-virage", "064-10", "complications", "Dépression bipolaire", "single", 6,
    "Dépression évocatrice de bipolarité : risque d’un antidépresseur en monothérapie ?",
    ["Virage maniaque"],
    ["Inversion", "Euphorie", "Thymorégulateur"],
    "Changer de pôle",
    "Indices de dépression bipolaire : début précoce, début brutal, post-partum, hypersomnie et hyperphagie, ralentissement marqué, caractéristiques psychotiques, antécédents familiaux de bipolarité, virage sous antidépresseur. Un antidépresseur seul expose au virage maniaque et aux cycles rapides.",
    CANMAT, saisie=unique("+Virage maniaque", "Syndrome sérotoninergique", "Hypotension orthostatique", "Prise de poids")))
C(Carte("bip-v-duree", "064-01", "seuils", "Définition de l’épisode maniaque", "single", 6,
    "Durée minimale d’un épisode maniaque non hospitalisé selon le DSM-5 ?",
    ["7 jours"],
    ["Hypomanie", "Seuil", "DSM"],
    "Sauf hospitalisation",
    "Épisode maniaque (DSM-5) : humeur élevée, expansive ou irritable et augmentation de l’énergie pendant au moins 7 jours (ou toute durée si hospitalisation), avec au moins 3 symptômes (4 si irritable) et altération marquée du fonctionnement. Hypomanie : au moins 4 jours, sans altération marquée.",
    DSM, saisie=unique("+7 jours", "4 jours", "2 semaines", "1 mois")))
C(Carte("bip-v-depdef", "064-03", "maladies", "Épisode dépressif bipolaire", "truefalse", 6,
    "Épisode dépressif chez un patient bipolaire : vrai ou faux ?",
    ["Critères d’EDC, antécédent maniaque"],
    ["Cinq symptômes", "Polarité", "Histoire"],
    "Définition",
    "L’épisode dépressif bipolaire répond aux mêmes critères que l’épisode dépressif caractérisé (5 symptômes, 2 semaines). On parle de trouble bipolaire s’il existe un antécédent d’épisode maniaque (type 1) ou hypomaniaque (type 2).",
    DSM, saisie=vrai_faux("V Ses critères sont ceux de l’épisode dépressif caractérisé | Ses critères diffèrent de ceux de l’épisode dépressif caractérisé",
                          "V Un antécédent de manie fait parler de trouble bipolaire | Un antécédent de manie fait parler de dépression récurrente",
                          "F Un épisode dépressif suffit au diagnostic de bipolarité | Un antécédent maniaque ou hypomaniaque est requis")))
C(Carte("bip-w-pec-alliance", "064-12", "prises-en-charge", "Prise en charge du trouble bipolaire", "single", 6,
    "Trouble bipolaire : intervention non médicamenteuse réduisant les rechutes ?",
    ["Psychoéducation"],
    ["Prodromes", "Observance", "Groupe"],
    "Connaissance de la maladie",
    "La prise en charge associe thymorégulateur, psychoéducation (reconnaître les prodromes, observance, rythmes de vie), suivi régulier et prise en charge des comorbidités.",
    HAS, saisie=unique("+Psychoéducation", "Isolement social", "Privation de sommeil", "Arrêt progressif du traitement après un an")))
C(Carte("bip-w-dep-semio", "064-09", "signes", "Sémiologie dépressive", "single", 6,
    "Épisode dépressif caractérisé : durée minimale des symptômes ?",
    ["2 semaines"],
    ["Critères", "Quotidien", "DSM-5"],
    "Durée",
    "L’épisode dépressif caractérisé associe au moins 5 symptômes (dont humeur dépressive ou anhédonie) presque chaque jour pendant au moins 2 semaines, avec retentissement.",
    DSM, saisie=unique("+2 semaines", "2 jours", "6 mois", "1 an")))
C(Carte("bip-w-dep-bip", "064-10", "signes", "Dépression bipolaire", "single", 6,
    "Caractéristique évocatrice d’une dépression bipolaire ?",
    ["Début précoce avec hypersomnie"],
    ["Antécédents familiaux", "Ralentissement", "Post-partum"],
    "Arguments de bipolarité",
    "Évocateurs d’une dépression bipolaire : début précoce, hypersomnie, hyperphagie, ralentissement, caractéristiques psychotiques, post-partum, antécédents familiaux de bipolarité, virage sous antidépresseur.",
    HAS, saisie=unique("+Début précoce avec hypersomnie", "Début après 70 ans", "Insomnie isolée", "Anxiété généralisée")))
C(Carte("bip-w-ttt-ad", "064-13", "medicaments", "Traitement des épisodes aigus", "single", 6,
    "Dépression bipolaire : risque d’un antidépresseur en monothérapie ?",
    ["Virage maniaque"],
    ["Thymorégulateur", "Accélération", "Cycles"],
    "Inversion de l’humeur",
    "Un antidépresseur seul expose au virage maniaque et à l’accélération des cycles : il n’est prescrit qu’associé à un thymorégulateur, si nécessaire.",
    CANMAT, saisie=unique("+Virage maniaque", "Hypothyroïdie", "Insuffisance rénale", "Prise de poids isolée sans autre effet")))
C(Carte("bip-w-manie-sommeil", "064-08", "signes", "Syndrome maniaque", "single", 6,
    "Signe précoce fréquent annonçant un épisode maniaque ?",
    ["Réduction du besoin de sommeil"],
    ["Prodrome", "Nuit", "Énergie"],
    "Signe d’alerte",
    "Le syndrome maniaque associe humeur expansive ou irritable, hyperactivité, tachypsychie, logorrhée, réduction du besoin de sommeil (souvent premier signe), désinhibition, idées de grandeur ; hypomanie : moins sévère, ≥ 4 jours.",
    DSM, saisie=unique("+Réduction du besoin de sommeil", "Hypersomnie", "Ralentissement", "Perte d’intérêt")))
C(Carte("bip-w-prev", "064-05", "sante-publique", "Épidémiologie", "single", 6,
    "Prévalence vie entière des troubles bipolaires ?",
    ["Environ 1 à 2 %"],
    ["Population", "Fréquence", "Adulte jeune"],
    "Maladie fréquente",
    "Les troubles bipolaires touchent environ 1 à 2,5 % de la population, débutent souvent entre 15 et 25 ans et ont un retard diagnostique de plusieurs années ; risque suicidaire élevé.",
    CNUP, saisie=unique("+Environ 1 à 2 %", "Environ 20 %", "Moins de 0,01 %", "Environ 50 %")))
C(Carte("bip-w-ltt-tcc", "064-15", "prises-en-charge", "Traitement non pharmacologique", "single", 6,
    "Trouble bipolaire : approche visant à régulariser les rythmes de vie ?",
    ["Thérapie des rythmes sociaux"],
    ["Sommeil", "Horaires", "Régularité"],
    "Chronobiologie",
    "Au long cours : psychoéducation, thérapie interpersonnelle et des rythmes sociaux, TCC, implication de l’entourage, en association au thymorégulateur.",
    CANMAT, saisie=unique("+Thérapie des rythmes sociaux", "Sismothérapie", "Psychanalyse", "Privation de sommeil")))
C(Carte("bip-w-comorb-lith", "064-16", "biologie", "Suivi somatique sous lithium", "single", 6,
    "Patient sous lithium : surveillance biologique régulière ?",
    ["Créatinine et TSH"],
    ["Rein", "Thyroïde", "Lithémie"],
    "Effets au long cours",
    "Sous lithium : lithémie, créatinine, TSH et calcémie régulièrement ; le médecin généraliste surveille les comorbidités (syndrome métabolique, tabac, cardiovasculaire) et les interactions (AINS, IEC, diurétiques).",
    CNUP, saisie=unique("+Créatinine et TSH", "Lipase", "Troponine", "Ferritine")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("bip-y-ma1", "064-08", "signes", "Syndrome maniaque", "truefalse", 4,
    "Syndrome maniaque : vrai ou faux ?",
    ["Vrai"],
    ["Humeur", "Pensée", "Grandeur"],
    "Sémiologie",
    "Le syndrome maniaque associe humeur expansive (euphorie ou irritabilité), hyperesthésie affective, accélération psychique (tachypsychie, fuite des idées), logorrhée, hyperactivité, diminution du besoin de sommeil, idées de grandeur pouvant devenir délirantes, désinhibition.",
    CNUP, saisie=vrai_faux("V Les idées de grandeur peuvent devenir délirantes | Les idées de grandeur sont absentes",
                         "V Il existe une hyperesthésie affective | Il existe une anesthésie affective",
                         "V L’irritabilité peut remplacer l’euphorie | L’irritabilité élimine une manie")))
C(Carte("bip-y-ma2", "064-08", "signes", "Hypomanie ou manie", "match", 5,
    "Associez l’épisode à sa caractéristique (DSM-5).",
    ["Hypomanie : ≥ 4 jours, sans altération marquée", "Manie : ≥ 7 jours ou hospitalisation"],
    ["Durée", "Retentissement", "DSM-5"],
    "Intensité",
    "Épisode hypomaniaque : au moins 4 jours, sans altération marquée du fonctionnement ni caractéristique psychotique ni hospitalisation. Épisode maniaque : au moins 7 jours (ou hospitalisation), altération marquée, caractéristiques psychotiques possibles.",
    DSM, saisie=appariement(("Épisode hypomaniaque", "Au moins 4 jours sans altération marquée"), ("Épisode maniaque", "Au moins 7 jours ou hospitalisation"), ("Caractéristiques psychotiques", "Excluent l’hypomanie"))))
C(Carte("bip-y-ma3", "064-08", "signes", "États mixtes", "truefalse", 5,
    "Caractéristiques mixtes : vrai ou faux ?",
    ["Vrai"],
    ["Suicide", "Pôle", "Agitation"],
    "Mixte",
    "Un épisode maniaque avec caractéristiques mixtes comporte des symptômes du pôle opposé (tristesse, idées suicidaires) ; ces états associent souvent agitation et risque suicidaire majeur. Les antidépresseurs sont à éviter ; traitement par thymorégulateur.",
    CNUP, saisie=vrai_faux("V Le risque suicidaire est majeur | Le risque suicidaire est nul",
                         "V Les antidépresseurs sont à éviter | Les antidépresseurs sont le traitement de choix",
                         "V Des symptômes du pôle opposé coexistent | Les deux pôles ne peuvent pas coexister")))
C(Carte("bip-y-pc1", "064-12", "prises-en-charge", "Prise en charge globale du trouble bipolaire", "multi", 4,
    "Trouble bipolaire : composantes de la prise en charge ?",
    ["Évaluation du risque suicidaire", "Thymorégulateur au long cours", "Psychoéducation", "Prise en charge des addictions"],
    ["Suicide", "Rechutes", "Comorbidités"],
    "Globale",
    "La prise en charge est globale : traitement de l’épisode aigu (hospitalisation sans consentement si besoin), évaluation du risque suicidaire, thymorégulateur au long cours, psychoéducation, prise en charge des comorbidités addictives, hygiène de vie.",
    HAS, saisie=multiple("+Évaluation du risque suicidaire", "+Thymorégulateur au long cours", "+Psychoéducation", "+Prise en charge des addictions", "Antidépresseur en monothérapie au long cours", "Arrêt du traitement après chaque épisode")))
C(Carte("bip-y-pc2", "064-12", "medicaments", "Thymorégulateurs", "match", 5,
    "Associez le thymorégulateur à son usage ou sa limite.",
    ["Lithium : référence au long cours", "Lamotrigine : prévention dépressive", "Valproate : à éviter chez la femme en âge de procréer"],
    ["Rechute", "Grossesse", "Humeur"],
    "Choix",
    "Lithium : thymorégulateur de référence. Lamotrigine pour la prévention dépressive. Le valproate est contre-indiqué chez la femme en âge de procréer sauf exception.",
    CANMAT, saisie=appariement(("Lithium", "Référence au long cours"), ("Lamotrigine", "Prévention des rechutes dépressives"), ("Valproate", "Contre-indiqué chez la femme en âge de procréer"))))
C(Carte("bip-y-pc3", "064-12", "prises-en-charge", "Manie : hospitalisation", "single", 5,
    "Épisode maniaque avec dépenses inconsidérées et refus de soins : modalité d’hospitalisation ?",
    ["Soins sans consentement"],
    ["Tiers", "Péril", "Refus"],
    "Hospitalisation",
    "Un épisode maniaque impose souvent une hospitalisation, sans consentement si besoin (demande d’un tiers ou péril imminent), du fait de l’anosognosie.",
    HAS, saisie=unique("+Soins sans consentement", "Consultation programmée à 3 mois", "Téléconsultation hebdomadaire", "Hospitalisation de jour libre")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("bip-j-hyp1", "064-02", "signes", "Hypomanie : définition", "truefalse", 5,
    "Épisode hypomaniaque (DSM-5) : vrai ou faux ?",
    ["Changement observable par l’entourage"],
    ["4 jours", "Fonctionnement"],
    "Critères",
    "Hypomanie : humeur élevée ou irritable et activité accrue au moins 4 jours, changement observable par l’entourage, sans altération marquée du fonctionnement, sans symptôme psychotique ni hospitalisation. Sinon, épisode maniaque (≥ 7 jours ou hospitalisation).",
    DSM, saisie=vrai_faux("V Il dure au moins 4 jours consécutifs | Il dure au moins 2 semaines",
                          "V Des symptômes psychotiques en font un épisode maniaque | Des symptômes psychotiques restent compatibles avec l’hypomanie",
                          "F Une hospitalisation est compatible avec l’hypomanie | Une hospitalisation fait parler d’épisode maniaque")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("bip-g-man1", "064-01", "signes", "Épisode maniaque : signes", "multi", 5,
    "Signes d’un épisode maniaque ?",
    ["Réduction du besoin de sommeil", "Fuite des idées", "Distractibilité"],
    ["Humeur élevée", "Énergie"],
    "Critères",
    "Épisode maniaque (DSM-5) : humeur élevée, expansive ou irritable et énergie accrue ≥ 1 semaine (ou hospitalisation), avec estime de soi augmentée, réduction du besoin de sommeil, logorrhée, fuite des idées, distractibilité, hyperactivité, conduites à risque ; altération marquée du fonctionnement ou symptômes psychotiques.",
    DSM, saisie=multiple("+Réduction du besoin de sommeil", "+Fuite des idées", "+Distractibilité", "Ralentissement psychomoteur", "Hypersomnie")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("bip-b-dep1", "064-10", "signes", "Dépression bipolaire", "multi", 4,
    "Épisode dépressif : éléments évocateurs de bipolarité ?",
    ["Début précoce, caractéristiques atypiques, épisodes nombreux"],
    ["Hypomanie", "Entourage"],
    "Indices",
    "Dépression bipolaire évoquée devant : début précoce, épisodes nombreux et brefs, caractéristiques atypiques (hypersomnie, hyperphagie), ralentissement, caractéristiques psychotiques, post-partum, antécédents familiaux de bipolarité, virage sous antidépresseur. Rechercher des antécédents d’hypomanie (interroger l’entourage) ; risque de virage et aux cycles rapides sous antidépresseur seul.",
    CNUP, saisie=multiple("+Début précoce", "+Hypersomnie et hyperphagie", "+Antécédent familial de bipolarité", "Premier épisode à 70 ans", "Réponse durable à un ISRS")))
C(Carte("bip-b-dep2", "064-10", "signes", "Hypomanie passée", "single", 5,
    "Dépression : comment repérer une hypomanie passée ?",
    ["Interroger l’entourage"],
    ["Anosognosie", "Antécédents"],
    "Méthode",
    "Les épisodes hypomaniaques sont souvent méconnus du patient : interroger l’entourage.",
    CNUP, saisie=unique("+Interroger l’entourage", "Doser la lithiémie", "Réaliser un EEG", "Faire un scanner cérébral")))
C(Carte("bip-b-diff1", "064-11", "maladies", "Manie secondaire", "single", 4,
    "Premier épisode maniaque à 55 ans : démarche ?",
    ["Rechercher une cause organique"],
    ["Imagerie", "Toxiques"],
    "Démarche",
    "Diagnostics différentiels : manie secondaire (à évoquer surtout si premier épisode après 40 ans) : corticoïdes, intoxication par psychostimulants (cocaïne, amphétamines), hyperthyroïdie, tumeur ou AVC frontal, sclérose en plaques, démence frontotemporale, VIH ; psychiatriques : schizophrénie, trouble schizo-affectif, trouble de personnalité borderline, TDAH.",
    CNUP, saisie=unique("+Rechercher une cause organique", "Lithium sans bilan préalable", "Retenir un trouble bipolaire tardif", "Psychothérapie de soutien")))
C(Carte("bip-b-diff2", "064-11", "etiologies", "Causes de manie secondaire", "multi", 5,
    "Causes de manie secondaire ?",
    ["Corticoïdes, amphétamines, hyperthyroïdie, SEP, démence frontotemporale"],
    ["Iatrogène", "Neurologique"],
    "Causes",
    "Corticoïdes, psychostimulants (cocaïne, amphétamines), hyperthyroïdie, lésions frontales, sclérose en plaques, démence frontotemporale.",
    CNUP, saisie=multiple("+Corticoïdes", "+Amphétamines", "+Sclérose en plaques", "Hypothyroïdie", "Bêtabloquants")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("bip-n-def1", "064-03", "maladies", "Épisode dépressif bipolaire", "single", 4,
    "Épisode dépressif bipolaire : condition ?",
    ["Antécédent maniaque ou hypomaniaque"],
    ["Type 1", "Type 2"],
    "Définition",
    "Épisode dépressif bipolaire : critères d’épisode dépressif caractérisé (humeur dépressive ou perte d’intérêt ≥ 2 semaines, ≥ 5 symptômes) chez un patient ayant présenté au moins un épisode maniaque (bipolaire type 1) ou hypomaniaque (type 2).",
    DSM, saisie=unique("+Antécédent maniaque ou hypomaniaque", "Âge < 25 ans", "Symptômes psychotiques", "Résistance aux antidépresseurs")))
C(Carte("bip-n-def2", "064-03", "maladies", "Bipolaire type 2", "single", 5,
    "Dépression et antécédent d’hypomanie sans manie : diagnostic ?",
    ["Bipolaire type 2"],
    ["Hypomanie", "Épisode"],
    "Type",
    "Le trouble bipolaire de type 2 associe épisodes dépressifs et hypomaniaques, sans épisode maniaque.",
    DSM, saisie=unique("+Bipolaire type 2", "Bipolaire type 1", "Cyclothymie", "Dépression unipolaire")))
C(Carte("bip-n-epi1", "064-05", "maladies", "Retard diagnostique", "single", 4,
    "Trouble bipolaire : retard diagnostique moyen ?",
    ["8 à 10 ans"],
    ["Dépression inaugurale", "Années"],
    "Délai",
    "Prévalence du type I ≈ 1 %, jusqu’à 4 à 5 % pour le spectre bipolaire ; sex-ratio proche de 1 pour le type I ; début typique entre 15 et 25 ans ; retard diagnostique moyen d’environ 8 à 10 ans ; risque suicidaire élevé.",
    CNUP, saisie=unique("+8 à 10 ans", "6 mois", "1 an", "30 ans")))
C(Carte("bip-n-epi2", "064-05", "maladies", "Sex-ratio du type I", "single", 5,
    "Bipolaire type I : sex-ratio ?",
    ["Proche de 1"],
    ["Homme", "Femme"],
    "Épidémiologie",
    "Le sex-ratio est proche de 1 pour le type I (prédominance féminine pour le type II et les épisodes dépressifs).",
    CNUP, saisie=unique("+Proche de 1", "4 femmes pour 1 homme", "4 hommes pour 1 femme", "10 femmes pour 1 homme")))
C(Carte("bip-n-epi3", "064-05", "maladies", "Âge de début", "single", 4,
    "Trouble bipolaire : âge de début typique ?",
    ["15-25 ans"],
    ["Adulte jeune", "Adolescence"],
    "Âge",
    "Le début est typique entre 15 et 25 ans, souvent par un épisode dépressif, d’où le retard diagnostique.",
    HAS, saisie=unique("+15-25 ans", "40-50 ans", "Après 65 ans", "Avant 5 ans")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("bip-m-som1", "064-16", "prises-en-charge", "Suivi somatique du bipolaire", "multiple", 5,
    "Trouble bipolaire : surveillance somatique par le généraliste ?",
    ["Poids et périmètre abdominal", "Bilan lipidique", "Pression artérielle", "Calcémie sous lithium"],
    ["Métabolique", "Généraliste"],
    "Surveillance",
    "Le médecin généraliste, en lien avec le psychiatre, surveille le syndrome métabolique (poids, périmètre abdominal, pression artérielle, glycémie, bilan lipidique sous antipsychotiques), la fonction rénale, thyroïdienne et la calcémie régulièrement sous lithium, le tabac, et le risque suicidaire.",
    CANMAT, saisie=multiple("+Poids et périmètre abdominal", "+Bilan lipidique", "+Pression artérielle", "+Calcémie sous lithium", "Densitométrie annuelle", "Coloscopie annuelle")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("bip-r-edc1", "064-09", "signes", "Épisode dépressif caractérisé", "truefalse", 4,
    "EDC selon le DSM-5 : vrai ou faux ?",
    ["Évaluer"],
    ["Anhédonie", "Deux semaines"],
    "Critères",
    "Au moins 5 symptômes pendant au moins 2 semaines, dont humeur dépressive ou perte d’intérêt ; autres : perte ou gain de poids, insomnie ou hypersomnie, agitation ou ralentissement, fatigue, sentiment de dévalorisation ou de culpabilité, troubles de la concentration, idées de mort.",
    DSM, saisie=vrai_faux("V Au moins 5 symptômes | Au moins 3 symptômes", "V Durée d’au moins 2 semaines | Durée d’au moins 2 mois", "V Hypersomnie possible | Insomnie requise", "V Agitation possible | Ralentissement requis")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("bip-t-psy1", "064-15", "prises-en-charge", "Trouble bipolaire au long cours", "multiple", 4,
    "Trouble bipolaire : mesures non médicamenteuses ?",
    ["Psychoéducation", "Remédiation cognitive", "Pair-aidance", "Implication de l’entourage"],
    ["Association", "Long cours"],
    "Prise en charge",
    "Au long cours, en association au traitement médicamenteux : psychoéducation (connaissance de la maladie, signes de rechute), thérapies cognitivo-comportementales, thérapie interpersonnelle et des rythmes sociaux, remédiation cognitive, pair-aidance, implication de l’entourage.",
    HAS, saisie=multiple("+Psychoéducation", "+Remédiation cognitive", "+Pair-aidance", "+Implication de l’entourage", "Sismothérapie d’entretien d’emblée", "Isolement social")))
C(Carte("bip-t-def1", "064-04", "maladies", "Types de troubles bipolaires", "match", 4,
    "Trouble bipolaire : type ?",
    ["Appariement"],
    ["DSM-5", "Épisodes"],
    "Définition",
    "Type I : au moins un épisode maniaque. Type II : épisode(s) hypomaniaque(s) et dépressif(s) caractérisé(s), sans manie. Cyclothymie : au moins 2 ans de symptômes hypomaniaques et dépressifs sans épisode caractérisé.",
    DSM, saisie=appariement(("Au moins un épisode maniaque", "Type I"), ("Hypomanie et dépression", "Type II"), ("2 ans de fluctuations", "Cyclothymie"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("bip-o-eti1", "064-07", "etiologies", "Trouble bipolaire : étiologie", "truefalse", 4,
    "Étiologie du trouble bipolaire : vrai ou faux ?",
    ["Évaluer"],
    ["Héritabilité", "Polygénique"],
    "Multifactoriel",
    "Étiologie multifactorielle : héritabilité ≈ 60 à 85 %, déterminisme polygénique, risque multiplié chez les apparentés du 1er degré ; facteurs environnementaux (événements de vie, substances) et perturbations des rythmes circadiens.",
    CNUP, saisie=vrai_faux("V Héritabilité de 60 à 85 % | Héritabilité inférieure à 10 %", "V Déterminisme polygénique | Gène unique dominant", "V Rythmes circadiens impliqués | Sommeil sans rôle")))
C(Carte("bip-o-eti2", "064-07", "mecanismes", "Rythmes circadiens et bipolarité", "unique", 3,
    "Facteur déclenchant d’un épisode maniaque à surveiller ?",
    ["Privation de sommeil"],
    ["Circadien", "Rechute"],
    "Déclencheur",
    "La désynchronisation des rythmes (privation de sommeil, décalage horaire, travail de nuit) déclenche des épisodes, surtout maniaques ; la psychoéducation insiste sur la régularité du rythme veille-sommeil.",
    HAS, saisie=unique("+Privation de sommeil", "Activité physique régulière", "Régime méditerranéen", "Exposition au froid")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("bip-i-fond1", "064-14", "medicaments", "Trouble bipolaire : traitement de fond", "truefalse", 4,
    "Traitement de fond du trouble bipolaire : vrai ou faux ?",
    ["Évaluer"],
    ["Thymorégulateur", "Récidive"],
    "Traitement de fond",
    "Un traitement de fond est indiqué dès le diagnostic de trouble bipolaire de type I. Lithium : thymorégulateur de référence pour la prévention des récidives (lithémie 0,5-0,8 mmol/L, jusqu’à 1,2 en phase aiguë ; diabète insipide néphrogénique). Alternatives : antipsychotiques de deuxième génération, lamotrigine ; valproate et divalproate contre-indiqués chez la femme en âge de procréer.",
    HAS, saisie=vrai_faux("V Dès le diagnostic de type I | Après la troisième récidive", "V Lithium de référence | Lithium abandonné", "V Antipsychotique de 2e génération possible | Antipsychotique contre-indiqué")))
C(Carte("bip-i-pro1", "064-06", "complications", "Pronostic du trouble bipolaire", "multiple", 3,
    "Trouble bipolaire : morbi-mortalité ?",
    ["Suicide nettement plus fréquent", "Comorbidités anxieuses", "Addictions", "Comorbidités cardiovasculaires"],
    ["Rechute", "Mortalité"],
    "Pronostic",
    "Décès par suicide nettement plus fréquent que dans la population générale, tentatives fréquentes ; comorbidités psychiatriques (troubles anxieux, addictions, TDAH) et somatiques (syndrome métabolique, cardiovasculaires) ; rechutes favorisées par l’arrêt brutal du thymorégulateur, la privation de sommeil, les substances.",
    CNUP, saisie=multiple("+Suicide nettement plus fréquent", "+Comorbidités anxieuses", "+Addictions", "+Comorbidités cardiovasculaires", "Espérance de vie allongée", "Protection contre le diabète")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("bip-q2-man1", "064-01", "scores", "Épisode maniaque : critères", "truefalse", 3,
    "Épisode maniaque selon le DSM-5 : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Humeur", "Critères"],
    "DSM-5",
    "Humeur élevée, expansive ou irritable avec hausse de l’énergie, presque toute la journée, au moins 1 semaine (ou toute durée si hospitalisation), avec au moins 3 symptômes (4 si irritable) : estime de soi augmentée, baisse du besoin de sommeil, logorrhée, fuite des idées, distractibilité, agitation, conduites à risque.",
    DSM, saisie=vrai_faux("V Durée d’au moins 1 semaine | Durée d’au moins 1 mois", "V Hospitalisation : durée indifférente | Hospitalisation : durée de 2 semaines", "V Moins besoin de sommeil | Hypersomnie typique")))
C(Carte("bip-q2-pec1", "064-12", "prises-en-charge", "Trouble bipolaire : prise en charge", "multiple", 2,
    "Trouble bipolaire : éléments de la prise en charge au long cours ?",
    ["Thymorégulateur", "Psychoéducation", "Régularité des rythmes", "Repérage des prodromes"],
    ["Humeur", "Prévention"],
    "Long cours",
    "Traitement de l’épisode aigu puis prévention des rechutes : thymorégulateur, psychoéducation (reconnaître les prodromes, observance), régularité des rythmes de sommeil, éviction des toxiques, coordination entre psychiatre et médecin généraliste. Antidépresseur seul à éviter (virage, état mixte).",
    CNUP, saisie=multiple("+Thymorégulateur", "+Psychoéducation", "+Régularité des rythmes", "+Repérage des prodromes", "Antidépresseur en monothérapie prolongée", "Privation de sommeil")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("bip-w2-som1", "064-16", "prises-en-charge", "Suivi somatique sous lithium", "multiple", 3,
    "Patient bipolaire sous lithium : surveillance par le médecin généraliste ?",
    ["Lithiémie", "Fonction rénale", "TSH et calcémie", "Interactions avec AINS et thiazidiques"],
    ["Thymorégulateur", "Médecin traitant"],
    "Comorbidités",
    "Comorbidités non psychiatriques : syndrome métabolique (poids, glycémie, lipides sous antipsychotiques), tabac, risque cardiovasculaire. Sous lithium : lithiémie, fonction rénale, TSH, calcémie ; interactions (AINS, IEC, thiazidiques) qui augmentent la lithiémie. Évaluation du risque suicidaire, en lien avec le psychiatre.",
    HAS, saisie=multiple("+Lithiémie", "+Fonction rénale", "+TSH et calcémie", "+Interactions avec AINS et thiazidiques", "Échographie cardiaque annuelle", "Fond d’œil semestriel")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("bip-x2-dd1", "064-11", "maladies", "Différentiels d’un épisode maniaque", "multiple", 2,
    "Épisode maniaque : causes non psychiatriques à éliminer ?",
    ["Cocaïne", "Corticothérapie", "Hyperthyroïdie"],
    ["Humeur", "Exaltation"],
    "Secondaire",
    "Manie secondaire à évoquer surtout si premier épisode après 40 ans : intoxication par psychostimulants (cocaïne, amphétamines), corticoïdes, lévodopa, hyperthyroïdie, tumeur frontale, épilepsie, SEP, démence frontotemporale.",
    CNUP, saisie=multiple("+Cocaïne", "+Corticothérapie", "+Hyperthyroïdie", "Hypothyroïdie fruste", "Bêtabloquant")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("bip-b3-coord1", "064-12", "prises-en-charge", "Trouble bipolaire : coordination", "multiple", 2,
    "Trouble bipolaire : composantes du suivi au long cours ?",
    ["Psychoéducation", "Thymorégulateur", "Coordination avec le généraliste"],
    ["Humeur", "Rechute"],
    "Suivi",
    "Prise en charge : traitement de l’épisode aigu (hospitalisation si besoin, à la demande d’un tiers ou en péril imminent), thymorégulateur au long cours (lithium de référence ; valproate à éviter chez la femme en âge de procréer), psychoéducation, évaluation du risque suicidaire, coordination entre psychiatre et médecin généraliste.",
    CNUP, saisie=multiple("+Psychoéducation", "+Thymorégulateur", "+Coordination avec le généraliste", "Antidépresseur en monothérapie prolongée", "Benzodiazépine au long cours")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("bip-d3-man1", "064-01", "signes", "Épisode maniaque : symptômes", "multiple", 2,
    "Épisode maniaque : symptômes du critère B ?",
    ["Réduction du besoin de sommeil", "Fuite des idées", "Conduites à risque"],
    ["Humeur", "Manie"],
    "Symptômes",
    "Épisode maniaque (DSM-5) : humeur élevée, expansive ou irritable, avec énergie augmentée, presque toute la journée, au moins 1 semaine (ou hospitalisation), avec au moins 3 symptômes (4 si humeur irritable) : estime de soi augmentée, réduction du besoin de sommeil, logorrhée, fuite des idées, distractibilité, hyperactivité, conduites à risque ; retentissement marqué.",
    DSM, saisie=multiple("+Réduction du besoin de sommeil", "+Fuite des idées", "+Conduites à risque", "Ralentissement psychomoteur", "Hypersomnie")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("bip-e3-org1", "064-11", "etiologies", "Manie secondaire", "multiple", 2,
    "Épisode maniaque : causes organiques ou toxiques ?",
    ["Corticothérapie", "Hyperthyroïdie", "Démence frontotemporale"],
    ["Humeur", "Manie"],
    "Causes",
    "Diagnostic différentiel d’un état maniaque : psychiatriques (schizophrénie, trouble schizoaffectif, trouble de personnalité borderline, TDAH) ; non psychiatriques (manie secondaire) : corticoïdes, antidépresseurs, L-dopa, amphétamines, cocaïne, hyperthyroïdie, tumeur frontale, SEP, démence frontotemporale, épilepsie ; premier épisode après 50 ans : rechercher une cause organique (imagerie).",
    CNUP, saisie=multiple("+Corticothérapie", "+Hyperthyroïdie", "+Démence frontotemporale", "Hypothyroïdie", "Hypercholestérolémie")))
C(Carte("bip-e3-epi1", "064-05", "sante-publique", "Trouble bipolaire : épidémiologie", "truefalse", 2,
    "Épidémiologie du trouble bipolaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Humeur", "Épidémiologie"],
    "Épidémiologie",
    "Troubles bipolaires : prévalence vie entière ≈ 1 à 2 % (type I et II), sex-ratio proche de 1 (type I), début typique entre 15 et 25 ans, retard diagnostique moyen de 8 à 10 ans, risque suicidaire élevé (10 à 15 % de décès par suicide), fréquentes comorbidités addictives et anxieuses.",
    CANMAT, saisie=vrai_faux("V Début entre 15 et 25 ans | Début après 60 ans", "V Retard diagnostique de 8 à 10 ans | Diagnostic dès le premier épisode", "F Sex-ratio de 5 femmes pour 1 homme | Sex-ratio proche de 1")))
C(Carte("bip-e3-li1", "064-16", "prises-en-charge", "Lithium : surveillance", "match", 2,
    "Paramètre et fréquence de surveillance sous lithium : appariez.",
    ["Appariement"],
    ["Lithium", "Surveillance"],
    "Surveillance",
    "Surveillance du lithium par le médecin généraliste : lithiémie (12 h après la dernière prise, cible 0,5 à 0,8 mmol/L en entretien) hebdomadaire jusqu’à stabilisation puis tous les 3 mois ; créatinine et TSH tous les 6 mois à 1 an, calcémie annuelle ; poids, interactions (AINS, IEC, diurétiques thiazidiques), déshydratation.",
    ANSM, saisie=appariement(("Lithiémie à l’équilibre", "Trimestrielle"), ("TSH et créatinine", "Semestrielle à annuelle"), ("Calcémie", "Annuelle"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("bip-h3-pec1", "064-12", "prises-en-charge", "Trouble bipolaire : principes", "multiple", 2,
    "Trouble bipolaire : principes généraux de prise en charge ?",
    ["Évaluer la dangerosité", "Éviction des toxiques", "Soins sur demande d’un tiers si besoin"],
    ["Humeur", "Psychiatrie"],
    "Principes",
    "Trouble bipolaire : évaluer la dangerosité (risque suicidaire, hétéro-agressivité) ; traitement de l’épisode aigu (maniaque, dépressif ou d’état mixte) puis prévention des rechutes ; hospitalisation, au besoin sur demande d’un tiers ou en péril imminent ; éviction des toxiques et prise en charge des comorbidités addictives ; psychoéducation ; valproate contre-indiqué chez la femme en âge de procréer sauf exception.",
    HAS, saisie=multiple("+Évaluer la dangerosité", "+Éviction des toxiques", "+Soins sur demande d’un tiers si besoin", "Antidépresseur en monothérapie", "Psychanalyse en urgence")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("bip-i3-man1", "064-01", "signes", "Épisode maniaque : définition", "truefalse", 2,
    "Durée et nombre de symptômes d’un épisode maniaque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Humeur", "Excitation"],
    "Manie",
    "Épisode maniaque (DSM-5) : période nette d’humeur élevée, expansive ou irritable et d’augmentation de l’activité, presque toute la journée, au moins 1 semaine, avec au moins 3 symptômes (4 si humeur seulement irritable) : estime de soi augmentée, réduction du besoin de sommeil, logorrhée, fuite des idées, distractibilité, agitation, conduites à risque ; retentissement marqué.",
    DSM, saisie=vrai_faux("V Au moins 1 semaine | Au moins 1 jour", "V 4 symptômes si humeur seulement irritable | 2 symptômes si humeur seulement irritable", "F Besoin de sommeil augmenté | Besoin de sommeil réduit")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("bip-j3-dd1", "064-11", "maladies", "Manie : diagnostics différentiels", "multiple", 2,
    "Épisode maniaque : causes secondaires à évoquer ?",
    ["Intoxication par psychostimulants", "Lévodopa", "Hyperthyroïdie"],
    ["Humeur", "Cerveau"],
    "Secondaire",
    "Manie secondaire à évoquer surtout si premier épisode après 40-50 ans : intoxication par psychostimulants (cocaïne, amphétamines), corticoïdes, lévodopa, hyperthyroïdie, tumeur frontale, épilepsie, démence frontotemporale ; différentiels psychiatriques : trouble schizo-affectif, trouble de personnalité borderline, TDAH.",
    CNUP, saisie=multiple("+Intoxication par psychostimulants", "+Lévodopa", "+Hyperthyroïdie", "Hypothyroïdie fruste", "Bêtabloquant")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("bip-k3-hypo1", "064-02", "scores", "Épisode hypomaniaque", "truefalse", 2,
    "Épisode hypomaniaque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Humeur", "Énergie"],
    "Hypomanie",
    "Épisode hypomaniaque : humeur élevée, expansive ou irritable et activité accrue au moins 4 jours, avec au moins 3 symptômes maniaques ; sans altération marquée du fonctionnement ni hospitalisation ; la présence de caractéristiques psychotiques ou une altération marquée du fonctionnement signent un épisode maniaque.",
    DSM, saisie=vrai_faux("V Durée d’au moins 4 jours | Durée d’au moins 3 semaines", "V Humeur parfois irritable | Humeur triste par définition", "F Caractéristiques psychotiques compatibles | Caractéristiques psychotiques signant la manie")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("bip-m3-pec1", "064-12", "prises-en-charge", "Trouble bipolaire : principes", "truefalse", 2,
    "Prise en charge du trouble bipolaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Humeur", "Bipolaire"],
    "Principes",
    "Principes : traitement de l’épisode aigu (manie, dépression, état mixte) puis prévention des récidives par thymorégulateur (lithium, valproate, antipsychotiques atypiques) ; hospitalisation si péril imminent, risque suicidaire, hétéro-agressivité (soins sans consentement possibles) ; psychoéducation du patient et de l’entourage ; prise en charge des comorbidités addictives ; le valproate est contre-indiqué chez la femme en âge de procréer sauf exception (tératogène).",
    HAS, saisie=vrai_faux("V Psychoéducation de l’entourage | Entourage tenu à l’écart", "V Hospitalisation si péril imminent | Hospitalisation sans consentement interdite", "F Antidépresseur en monothérapie de première intention | Thymorégulateur au long cours")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("bip-n3-ddx1", "064-11", "etiologies", "État maniaque : diagnostics différentiels", "match", 2,
    "Associer chaque contexte à la cause d’état maniaque secondaire ou différentiel",
    ["Appariement"],
    ["Humeur", "Euphorie"],
    "Différentiels",
    "Diagnostic différentiel d’un état maniaque : manie secondaire à évoquer surtout si premier épisode après 40-50 ans : causes toxiques (cocaïne, amphétamines), médicamenteuses (corticoïdes, antidépresseurs, L-dopa), endocriniennes (hyperthyroïdie, Cushing), neurologiques (tumeur frontale, SEP, neurosyphilis, démence frontotemporale) ; psychiatriques : trouble schizo-affectif, schizophrénie, trouble de personnalité borderline, TDAH.",
    CNUP, saisie=appariement(("Corticothérapie à forte dose", "Manie induite"), ("Premier épisode à 60 ans, désinhibition", "Démence frontotemporale"), ("Sérologie TPHA positive", "Neurosyphilis"), ("Tachycardie, amaigrissement, TSH basse", "Hyperthyroïdie"))))

# --- couverture 2026-12 (vague 48) ---
C(Carte("bip-p3-bil1", "064-11", "biologie", "Manie : bilan d’une cause organique", "multiple", 2,
    "Premier état maniaque : examens pour éliminer une cause organique ou toxique ?",
    ["TSH", "Recherche de toxiques", "Imagerie cérébrale si début tardif", "EEG si suspicion d’épilepsie"],
    ["Humeur", "Bilan"],
    "Bilan",
    "Diagnostic différentiel d’un état maniaque : psychiatriques (trouble schizo-affectif, schizophrénie, personnalité borderline) et non psychiatriques : manie secondaire médicamenteuse (corticoïdes, antidépresseurs), toxique (cocaïne, amphétamines), endocrinienne (hyperthyroïdie), neurologique (épilepsie, tumeur, SEP, démence frontale) ; à évoquer surtout si premier épisode après 40-50 ans : TSH, toxiques, imagerie, EEG selon le contexte.",
    HAS, saisie=multiple("+TSH", "+Recherche de toxiques", "+Imagerie cérébrale si début tardif", "+EEG si suspicion d’épilepsie", "Dosage de la prolactine", "Électromyogramme")))

# --- questions nouvelles v69 ---
C(Carte("v69-064-01", "064-09", "signes", "Plus aucune émotion", "unique", 6,
    "Dépressif qui dit ne plus rien ressentir pour ses proches : quel terme ?",
    ["Anesthésie affective"],
    ["Douleur morale", "Forme sévère"],
    "Sentiments éteints",
    "L’anesthésie affective est la perte douloureuse des émotions, y compris pour les siens ; elle s’observe dans les dépressions sévères, surtout mélancoliques.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Anesthésie affective", "Labilité émotionnelle", "Ambivalence", "Euphorie")))
C(Carte("v69-064-02", "064-13", "medicaments", "Manie sous antidépresseur", "unique", 4,
    "Manie aiguë chez un patient sous antidépresseur : que faire de celui-ci ?",
    ["L’arrêter"],
    ["Virage de l’humeur", "Thymorégulateur"],
    "Il entretient l’excitation",
    "Un antidépresseur entretient l’état maniaque : il est arrêté, et un antipsychotique de 2e génération ou un thymorégulateur est débuté.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+L’arrêter", "L’augmenter", "Le garder tel quel", "Le passer en perfusion")))
C(Carte("v69-064-03", "064-13", "medicaments", "Dépression bipolaire", "unique", 7,
    "Dépression bipolaire : quel antipsychotique proposer en premier ?",
    ["Quétiapine"],
    ["Seconde génération", "Aussi actif dans la manie"],
    "Prise du soir, sédatif",
    "La quétiapine est un traitement de première intention de l’épisode dépressif bipolaire ; alternatives : lithium, lamotrigine. Un antidépresseur seul est évité.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Quétiapine", "Halopéridol", "Loxapine", "Clozapine")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-064-01", "064-02", "signes", "Hypomanie", "unique", 5,
    "Hypomanie : quel critère la sépare d’une manie ?",
    ["Pas d’altération marquée"],
    ["Entourage qui remarque un changement", "Quatre jours au moins"],
    "Sémiologie",
    "L’hypomanie dure au moins 4 jours, est visible par l’entourage mais n’altère pas nettement le fonctionnement, sans hospitalisation ni symptôme psychotique.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Pas d’altération marquée", "Durée de six mois", "Idées délirantes", "Hospitalisation nécessaire")))
C(Carte("v70-064-02", "064-02", "maladies", "Hypomanie", "unique", 5,
    "Patient exalté depuis 5 jours, hospitalisé pour cela : quel type d’épisode ?",
    ["Maniaque"],
    ["Retentissement sévère", "Hospitalisation"],
    "Diagnostic",
    "Toute hospitalisation ou tout symptôme psychotique fait porter le diagnostic de manie, quelle que soit la durée.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Maniaque", "Hypomaniaque", "Cyclothymique", "Dépressif")))
C(Carte("v70-064-03", "064-03", "mecanismes", "Dépression bipolaire", "unique", 5,
    "Trouble bipolaire de type 1 : combien de manies suffisent au diagnostic ?",
    ["Une seule"],
    ["Dépression non obligatoire", "Vie entière"],
    "Mécanisme",
    "Un seul épisode maniaque suffit pour le type 1 ; le type 2 exige une hypomanie et un épisode dépressif.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Une seule", "Deux", "Trois", "Six")))
C(Carte("v70-064-04", "064-03", "seuils", "Dépression bipolaire", "unique", 5,
    "Cycles rapides du trouble bipolaire : combien d’épisodes par an ?",
    ["4 ou plus"],
    ["Tous types d’épisodes", "Chercher une hypothyroïdie"],
    "Nombre",
    "Les cycles rapides sont définis par au moins 4 épisodes en 12 mois ; ils sont favorisés par les antidépresseurs et l’hypothyroïdie.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+4 ou plus", "2 ou plus", "10 ou plus", "12 ou plus")))
C(Carte("v70-064-05", "064-08", "signes", "Syndrome maniaque", "unique", 5,
    "Paroles rapides, intarissables, difficiles à interrompre : quel terme ?",
    ["Logorrhée"],
    ["Tachypsychie", "Coq-à-l’âne"],
    "Sémiologie",
    "La logorrhée accompagne la tachypsychie et la fuite des idées de l’accès maniaque.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Logorrhée", "Mutisme", "Écholalie", "Barrage")))
C(Carte("v70-064-06", "064-08", "signes", "Syndrome maniaque", "unique", 5,
    "Maniaque familier avec le médecin, plaisanteries sexuelles : quel symptôme ?",
    ["Désinhibition"],
    ["Perte des convenances", "Conduites à risque"],
    "Sémiologie",
    "La désinhibition expose aux dépenses, conduites sexuelles à risque et actes médico-légaux : elle justifie parfois une sauvegarde de justice.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Désinhibition", "Apragmatisme", "Ambivalence", "Retrait social")))
C(Carte("v70-064-07", "064-09", "signes", "Syndrome dépressif", "unique", 4,
    "Réveil à 4 h du matin avec angoisse maximale : quel type de dépression ?",
    ["Mélancolique"],
    ["Aggravation matinale", "Amaigrissement"],
    "Sémiologie",
    "L’insomnie du petit matin, l’humeur pire le matin, l’anorexie et le ralentissement majeur évoquent une mélancolie.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Mélancolique", "Atypique", "Saisonnière", "Réactionnelle")))
C(Carte("v70-064-08", "064-09", "signes", "Syndrome dépressif", "unique", 5,
    "Dépressif immobile, mutique, cireux : quelle forme rechercher ?",
    ["Catatonie"],
    ["Catalepsie", "Négativisme"],
    "Sémiologie",
    "La catatonie complique un trouble de l’humeur ou une schizophrénie : test au lorazépam, sinon électroconvulsivothérapie.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Catatonie", "Hypomanie", "Akathisie", "Aphasie")))
C(Carte("v70-064-09", "064-10", "etiologies", "Dépression bipolaire", "unique", 5,
    "Dépression dans quel contexte obstétrical fait suspecter une bipolarité ?",
    ["Post-partum"],
    ["Début brutal", "Symptômes psychotiques"],
    "Étiologie",
    "Une dépression ou une psychose du post-partum, un début précoce et des antécédents familiaux orientent vers un trouble bipolaire.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Post-partum", "Premier trimestre", "Ménopause", "Contraception")))
C(Carte("v70-064-10", "064-10", "signes", "Dépression bipolaire", "unique", 5,
    "Dépression : quel type de symptômes psychiques graves évoque une bipolarité ?",
    ["Psychotiques"],
    ["Idées délirantes", "Sujet jeune"],
    "Sémiologie",
    "Une dépression avec symptômes psychotiques chez un sujet jeune fait évoquer une bipolarité.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Psychotiques", "Obsessionnels", "Cognitifs", "Somatiques")))
C(Carte("v70-064-11", "064-13", "medicaments", "Trouble bipolaire", "unique", 5,
    "Lithium : lithiémie cible 12 h après la prise pour une forme standard ?",
    ["0,5 à 0,8 mmol/L"],
    ["Prélèvement le matin", "Marge étroite"],
    "Seuil",
    "Cible 0,5-0,8 mmol/L (forme immédiate, 12 h après) et 0,8-1,2 pour la forme LP mesurée le soir ; toxicité au-delà de 1,2-1,5.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+0,5 à 0,8 mmol/L", "0,1 à 0,3 mmol/L", "1,5 à 2 mmol/L", "2 à 3 mmol/L")))
C(Carte("v70-064-12", "064-13", "medicaments", "Trouble bipolaire", "unique", 5,
    "Agitation maniaque majeure : quelle association en urgence si la voie orale échoue ?",
    ["Antipsychotique IM"],
    ["Sédation", "Loxapine ou olanzapine"],
    "Traitement",
    "Après échec de la désescalade et de la voie orale : antipsychotique sédatif IM, avec surveillance.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Antipsychotique IM", "Antidépresseur IV", "Lithium IV", "Méthylphénidate oral")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-064-13", "064-10", "maladies", "Dépression", "unique", 4,
    "Dépression avec euphorie et agitation simultanées : quel qualificatif ?",
    ["Mixte"],
    ["Fuite des idées", "Bipolarité probable"],
    "Diagnostic",
    "Caractéristiques mixtes : symptômes maniaques pendant l’épisode dépressif.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Mixte", "Atypique", "Saisonnière", "Réactionnelle")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-064-14", "064-01", "signes", "Épisode maniaque", "unique", 3,
    "Manie : comment est le sommeil ?",
    ["Réduit, sans fatigue"],
    ["Énergie débordante", "Quelques heures par nuit"],
    "Sémiologie",
    "Le besoin de dormir diminue sans fatigue, à la différence de l’insomnie dépressive.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Réduit, sans fatigue", "Allongé, non réparateur", "Réduit, avec épuisement", "Normal, avec cauchemars")))
C(Carte("v70-064-15", "064-02", "signes", "Hypomanie", "unique", 5,
    "Exaltation ayant imposé une hospitalisation : peut-on parler d’hypomanie ?",
    ["Non, c’est une manie"],
    ["Retentissement majeur", "Critères DSM-5"],
    "Principe",
    "Hospitalisation ou signes psychotiques font passer au diagnostic de manie.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Non, c’est une manie", "Oui, si elle dure 4 jours", "Oui, sans délire", "Non, c’est un trouble anxieux")))
C(Carte("v70-064-16", "064-08", "signes", "Épisode maniaque", "unique", 4,
    "Délire d’un patient maniaque : quel thème est le plus typique ?",
    ["Grandeur"],
    ["Congruent à l’humeur", "Euphorie"],
    "Sémiologie",
    "Mission, puissance, richesse : le délire est congruent à l’humeur haute.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Grandeur", "Ruine", "Négation d’organes", "Jalousie")))
C(Carte("v70-064-17", "064-09", "signes", "Dépression", "unique", 4,
    "Dépression mélancolique : quel est le pire moment de la journée ?",
    ["Le matin"],
    ["Réveil précoce", "Amélioration vespérale"],
    "Sémiologie",
    "L’humeur est au plus bas au réveil et s’allège le soir.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Le matin", "L’après-midi", "Le soir", "La nuit tombée")))
C(Carte("v70-064-18", "064-10", "seuils", "Dépression bipolaire", "unique", 6,
    "Dépressions à répétition : dès combien d’épisodes évoquer une bipolarité ?",
    ["3"],
    ["Récurrence", "Début précoce"],
    "Nombre",
    "Au moins 3 épisodes, début avant 25 ans et antécédents familiaux doivent alerter.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+3", "1", "8", "10")))
C(Carte("v70-064-19", "064-13", "medicaments", "Épisode maniaque", "unique", 6,
    "Lithium débuté dans la manie : délai avant l’effet ?",
    ["5 à 10 jours"],
    ["Antipsychotique associé au début", "Dosages répétés"],
    "Échéance",
    "D’où l’association initiale à un antipsychotique ou à une benzodiazépine.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+5 à 10 jours", "1 heure", "24 heures", "3 mois")))
C(Carte("v70-064-20", "064-13", "prises-en-charge", "Épisode maniaque", "unique", 6,
    "Manie résistante aux médicaments : quel traitement non médicamenteux ?",
    ["Électroconvulsivothérapie"],
    ["Anesthésie générale", "Possible pendant la grossesse"],
    "Prise en charge",
    "La luminothérapie et la privation de sommeil risquent d’aggraver la manie.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Électroconvulsivothérapie", "Luminothérapie", "Privation de sommeil", "Acupuncture")))
C(Carte("v70-064-21", "064-15", "prises-en-charge", "Trouble bipolaire", "unique", 4,
    "Trouble bipolaire stabilisé : quel rythme de vie protéger en premier ?",
    ["Le sommeil"],
    ["Prévention des rechutes", "Horaires réguliers"],
    "Prise en charge",
    "La privation de sommeil est un déclencheur classique de virage maniaque.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Le sommeil", "Les repas festifs", "Les voyages", "Le travail de nuit")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-064-22", "064-03", "signes", "Dépression bipolaire", "unique", 7,
    "Dépression : quel âge de début oriente vers une bipolarité ?",
    ["Avant 25 ans"],
    ["Antécédents familiaux", "Hypersomnie"],
    "Repère",
    "Post-partum, début brutal et signes psychotiques orientent aussi.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Avant 25 ans", "Après 40 ans", "Après 60 ans", "Après 75 ans")))
C(Carte("v70-064-23", "064-04", "maladies", "Trouble bipolaire", "unique", 6,
    "Dépressions et hypomanies, jamais de manie : quel type de trouble bipolaire ?",
    ["Type II"],
    ["Pas d’hospitalisation pour l’excitation", "Souvent méconnu"],
    "Diagnostic",
    "Une seule manie suffit à basculer en type I.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Type II", "Type I", "Cyclothymie", "Trouble schizoaffectif")))
C(Carte("v70-064-24", "064-04", "maladies", "Trouble bipolaire", "unique", 5,
    "Quel épisode suffit, seul, au diagnostic de bipolarité de type I ?",
    ["Manie"],
    ["Une semaine au moins", "Hospitalisation fréquente"],
    "Repère",
    "La dépression n’est pas obligatoire.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Manie", "Hypomanie", "Dépression", "Cyclothymie")))
C(Carte("v70-064-25", "064-13", "medicaments", "Trouble bipolaire", "unique", 7,
    "Lamotrigine dans la bipolarité : quels épisodes prévient-elle surtout ?",
    ["Dépressifs"],
    ["Titration lente", "Risque de Lyell"],
    "Traitement",
    "Elle est inefficace dans la manie aiguë.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Dépressifs", "Maniaques", "Psychotiques", "Délirants")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-064-26", "064-08", "signes", "Manie", "unique", 6,
    "Hypomanie : qu’est-ce qui la distingue de la manie ?",
    ["Pas de retentissement sévère"],
    ["4 jours au moins", "Changement remarqué par l’entourage"],
    "Sémiologie",
    "Ni délire, ni hospitalisation, contrairement à la manie.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Pas de retentissement sévère", "Présence d’un délire", "Durée plus longue", "Hospitalisation nécessaire")))
C(Carte("v70-064-27", "064-09", "signes", "Dépression", "unique", 7,
    "Sujet âgé : quel type de plainte masque souvent une dépression ?",
    ["Somatique"],
    ["Douleurs, digestion", "Mémoire"],
    "Sémiologie",
    "La tristesse est souvent niée.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Somatique", "Délirante", "Juridique", "Visuelle")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-064-28", "064-10", "sante-publique", "Dépression", "unique", 6,
    "Premier épisode dépressif avant 25 ans : que faut-il suspecter ?",
    ["Trouble bipolaire"],
    ["Antécédents familiaux", "Virages"],
    "Santé publique",
    "Le premier épisode du trouble bipolaire est souvent dépressif.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Trouble bipolaire", "Trouble de l’adaptation", "Maladie d’Alzheimer", "Maladie de Parkinson")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-064-29", "064-09", "signes", "Dépression", "unique", 7,
    "Dépression atypique : quel trouble du sommeil et de l’appétit ?",
    ["Hypersomnie et hyperphagie"],
    ["Humeur réactive", "Sensibilité au rejet"],
    "Sémiologie",
    "Bras « de plomb ».",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Hypersomnie et hyperphagie", "Paralysie du sommeil et soif", "Somnambulisme et pica", "Cauchemars et dégoût")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-064-30", "064-01", "signes", "Trouble bipolaire", "unique", 7,
    "Épisode mixte : que retrouve-t-on ?",
    ["Symptômes maniaques et dépressifs"],
    ["Risque suicidaire majeur", "Présents ensemble"],
    "Sémiologie",
    "Agitation avec idées noires.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Symptômes maniaques et dépressifs", "Manie et démence", "Anxiété et tics", "Dépression et confusion")))
C(Carte("v70-064-31", "064-02", "maladies", "Trouble bipolaire", "unique", 7,
    "Phases légères hautes et basses depuis deux ans : quel trouble ?",
    ["Cyclothymie"],
    ["Fluctuations sous les seuils", "Deux ans chez l’adulte"],
    "Repère",
    "Un an chez l’adolescent.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Cyclothymie", "Bipolaire type I", "Schizophrénie", "Épilepsie")))
C(Carte("v70-064-32", "064-02", "medicaments", "Trouble bipolaire", "unique", 7,
    "Exaltation sous antidépresseur : comment la qualifier ?",
    ["Virage de l’humeur"],
    ["Première semaine de traitement", "Trouble bipolaire probable"],
    "Traitement",
    "Arrêter l’antidépresseur.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Virage de l’humeur", "Levée d’inhibition isolée", "Sevrage", "Syndrome sérotoninergique")))
C(Carte("v70-064-33", "064-03", "signes", "Dépression bipolaire", "unique", 7,
    "Dépression bipolaire : quel sommeil typique ?",
    ["Hypersomnie"],
    ["Ralentissement", "Hyperphagie possible"],
    "Sémiologie",
    "Atypicité en faveur du trouble bipolaire.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Hypersomnie", "Insomnie matinale pure", "Sommeil normal", "Sommeil polyphasique")))
C(Carte("v70-064-34", "064-03", "etiologies", "Dépression bipolaire", "unique", 7,
    "Dépression : quel antécédent familial fait craindre un virage maniaque ?",
    ["Parent bipolaire"],
    ["Premier degré", "Début précoce, récurrences"],
    "Étiologie",
    "Héritabilité ≈ 80 %.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Parent bipolaire", "Parent asthmatique", "Parent diabétique", "Parent goutteux")))
C(Carte("v70-064-35", "064-12", "medicaments", "Trouble bipolaire", "unique", 7,
    "Trouble bipolaire : quel antidépresseur en monothérapie est évité ?",
    ["Tous"],
    ["Virage maniaque", "Associer un thymorégulateur"],
    "Traitement",
    "Surtout dans le type I.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Tous", "Fluoxétine seule", "Sertraline seule", "Aucun")))
C(Carte("v70-064-36", "064-12", "sante-publique", "Trouble bipolaire", "unique", 7,
    "Trouble bipolaire : quelle règle de vie prévient les rechutes ?",
    ["Sommeil régulier"],
    ["Rythmes sociaux", "Agenda de l’humeur"],
    "Santé publique",
    "Travail de nuit déconseillé.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Sommeil régulier", "Régime hyperprotéiné", "Sieste longue", "Café du soir")))
C(Carte("v70-064-37", "064-13", "medicaments", "Trouble bipolaire", "unique", 7,
    "Accès maniaque chez une femme enceinte : quelle famille privilégier ?",
    ["Antipsychotiques atypiques"],
    ["Olanzapine, quétiapine", "Avis du CRAT"],
    "Traitement",
    "Valproate formellement écarté.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Antipsychotiques atypiques", "Inhibiteurs de la recapture", "Carbamazépine", "Benzodiazépines seules")))
C(Carte("v70-064-38", "064-13", "medicaments", "Trouble bipolaire", "unique", 7,
    "Lithium au long cours : quel électrocardiogramme anormal peut apparaître ?",
    ["Dysfonction sinusale"],
    ["Bradycardie", "Tracé avant traitement"],
    "Traitement",
    "Aplatissement de l’onde T aussi.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Dysfonction sinusale", "Onde Q inférieure", "Sus-décalage diffus", "Bloc bifasciculaire congénital")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-064-39", "064-05", "sante-publique", "Trouble bipolaire", "unique", 7,
    "Trouble bipolaire : quelle part des patients fait une tentative de suicide ?",
    ["Environ la moitié"],
    ["Surtout dépression et état mixte", "Lithium protecteur"],
    "Proportion",
    "Décès par suicide : environ 15 %.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Environ la moitié", "1 %", "5 %", "99 %")))
C(Carte("v70-064-40", "064-15", "sante-publique", "Trouble bipolaire", "unique", 7,
    "Trouble bipolaire : quel but de la psychoéducation ?",
    ["Repérer les prodromes de rechute"],
    ["Groupe, programmes structurés", "Observance"],
    "Santé publique",
    "Réduit les réhospitalisations.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Repérer les prodromes de rechute", "Remplacer le traitement", "Retrouver des souvenirs", "Interpréter les rêves")))
C(Carte("v70-064-41", "064-16", "complications", "Trouble bipolaire", "unique", 7,
    "Lithium : quelle endocrinopathie en premier ?",
    ["Hypothyroïdie"],
    ["TSH tous les 6 mois", "Substituer sans arrêter"],
    "Complication",
    "Hyperparathyroïdie également.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Hypothyroïdie", "Hyperthyroïdie", "Diabète de type 1", "Hypogonadisme")))
C(Carte("v71-064-01", "064-10", "medicaments", "Antidépresseur seul", "unique", 4,
    "Quel risque a un antidépresseur seul dans un trouble bipolaire ?",
    ["Virage maniaque"],
    ["Thymorégulateur d’abord", "Cycles rapides"],
    "Risque",
    "Les tricycliques et la venlafaxine y exposent le plus.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Virage maniaque", "Dépendance", "Démence", "Épilepsie")))
C(Carte("v71-064-02", "064-10", "prises-en-charge", "Demander au conjoint", "unique", 3,
    "Qui interroge-t-on pour retrouver une hypomanie passée ?",
    ["L’entourage"],
    ["Patient qui la minimise", "Questionnaire MDQ"],
    "Source",
    "Le patient garde de ces périodes un bon souvenir, pas une plainte.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+L’entourage", "Le pharmacien", "L’employeur", "Le patient seul")))
C(Carte("v71-064-03", "064-10", "maladies", "Rire et pleurer", "unique", 5,
    "Comment nomme-t-on un épisode qui mêle dépression et excitation ?",
    ["Épisode mixte"],
    ["Risque suicidaire élevé", "Agitation"],
    "Nom",
    "Pas d’antidépresseur : il aggraverait l’état.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Épisode mixte", "Épisode mélancolique", "Épisode réactionnel", "Épisode saisonnier")))
C(Carte("v71-064-04", "064-10", "etiologies", "Dépression après bébé", "unique", 4,
    "Quel trouble évoque une dépression du post-partum avec symptômes psychotiques ?",
    ["Trouble bipolaire"],
    ["Début brutal", "Hospitalisation mère-bébé"],
    "Trouble",
    "Antécédents familiaux et début jeune renforcent le soupçon.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Trouble bipolaire", "Trouble de l’adaptation", "Trouble phobique", "Personnalité dépendante")))
C(Carte("v71-064-05", "064-07", "mecanismes", "Vol long-courrier", "unique", 5,
    "Par quel mécanisme un voyage intercontinental déclenche-t-il un accès maniaque ?",
    ["Privation de sommeil"],
    ["Rythmes bouleversés", "Régularité à conseiller"],
    "Mécanisme",
    "Les nuits courtes sont aussi un signe précoce de rechute.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Privation de sommeil", "Déshydratation", "Baisse d’oxygène", "Changement d’alimentation")))
C(Carte("v71-064-06", "064-03", "signes", "Dépression atypique", "unique", 5,
    "Comment dort souvent un patient en phase dépressive de bipolarité ?",
    ["Hypersomnie"],
    ["Appétit augmenté", "Lourdeur des membres"],
    "Trouble",
    "Ces traits incitent à chercher un ancien accès d’euphorie.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Hypersomnie", "Insomnie du petit matin", "Somnambulisme", "Cauchemars")))
C(Carte("v71-064-07", "064-13", "medicaments", "Le traitement qui a mis le feu", "unique", 3,
    "Virage maniaque : que devient l’antidépresseur en cours ?",
    ["L’arrêter"],
    ["Thymorégulateur ou antipsychotique", "Avis spécialisé"],
    "Décision",
    "Un virage impose de revoir le diagnostic.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+L’arrêter", "Le doubler", "Le remplacer par un tricyclique", "Le garder à dose égale")))
C(Carte("v71-064-08", "064-13", "medicaments", "Creux de la bipolarité", "unique", 5,
    "Épisode dépressif d’un bipolaire : quelle molécule antipsychotique choisir ?",
    ["Quétiapine"],
    ["300 mg le soir", "Surveillance métabolique"],
    "Molécule",
    "Un antidépresseur seul expose au virage.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Quétiapine", "Halopéridol", "Loxapine", "Amisulpride")))
C(Carte("v71-064-09", "064-13", "medicaments", "En attendant le sel", "unique", 4,
    "Combien de temps met un sel de lithium à calmer un épisode maniaque ?",
    ["5 à 10 jours"],
    ["Relais par antipsychotique", "Bilan rénal d’abord"],
    "Délai",
    "C’est pourquoi on associe un traitement plus rapide.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+5 à 10 jours", "Quelques heures", "4 à 6 semaines", "2 à 3 mois")))
C(Carte("v71-064-10", "064-13", "prises-en-charge", "Sous anesthésie courte", "unique", 4,
    "Manie sévère ne répondant à rien : quel recours physique garder ?",
    ["Électroconvulsivothérapie"],
    ["Curare et anesthésie", "Deux à trois séances par semaine"],
    "Recours",
    "Elle est aussi indiquée dans la catatonie.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Électroconvulsivothérapie", "Luminothérapie", "Stimulation du nerf vague", "Psychochirurgie")))
C(Carte("v71-064-11", "064-13", "medicaments", "Un thymorégulateur du creux", "unique", 4,
    "Pour quel pôle de la bipolarité la lamotrigine est-elle la plus utile ?",
    ["Dépressifs"],
    ["Titration très lente", "Risque de syndrome de Lyell"],
    "Pôle",
    "Elle protège peu contre la manie.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Dépressifs", "Maniaques", "Mixtes", "Psychotiques")))
C(Carte("v71-064-12", "064-13", "complications", "Bradycardie du bipolaire", "unique", 5,
    "Quelle anomalie du rythme redoute-t-on sous lithium au long cours ?",
    ["Dysfonction sinusale"],
    ["Bradycardie", "ECG annuel après 40 ans"],
    "Anomalie",
    "Créatinine, TSH et calcémie sont surveillées en parallèle.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Dysfonction sinusale", "Fibrillation ventriculaire", "Préexcitation ventriculaire", "Flutter auriculaire")))
C(Carte("v71-064-13", "064-13", "seuils", "Prise de sang du matin", "unique", 4,
    "Sel de lithium à libération immédiate : dans quelle fourchette viser le dosage ?",
    ["0,5 à 0,8 mmol/L"],
    ["Douze heures après la prise", "Toxique au-delà de 1,2"],
    "Fourchette",
    "La forme à libération prolongée vise 0,8 à 1,2 mmol/L.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+0,5 à 0,8 mmol/L", "0,1 à 0,3 mmol/L", "1,2 à 1,5 mmol/L", "2 à 3 mmol/L")))
C(Carte("v71-064-14", "064-10", "signes", "Après la naissance", "unique", 3,
    "Épisode mélancolique délirant de l’accouchée : quel moment évoque un trouble bipolaire ?",
    ["Post-partum"],
    ["Risque de récidive élevé", "Psychose puerpérale"],
    "Moment",
    "Une psychose puerpérale évolue souvent vers une bipolarité.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Post-partum", "Ménopause", "Ovulation", "Premier trimestre de grossesse")))
C(Carte("v71-064-15", "064-10", "seuils", "Trois rechutes", "unique", 3,
    "EDC récurrents : quel nombre fait rechercher une hypomanie passée ?",
    ["3"],
    ["Âge de début avant 25 ans", "Réponse instable aux antidépresseurs"],
    "Nombre",
    "On interroge aussi l’entourage sur des phases d’excitation.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+3", "1", "6", "10")))
C(Carte("v71-064-16", "064-12", "medicaments", "Interdit avec un désir d’enfant", "unique", 1,
    "Femme bipolaire de 25 ans : quel thymorégulateur est interdit ?",
    ["Valproate"],
    ["Spina bifida, baisse du QI", "Accord de soins annuel"],
    "Médicament",
    "Il abaisse aussi le QI de l’enfant exposé.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Valproate", "Lamotrigine", "Quétiapine", "Aripiprazole")))
C(Carte("v71-064-17", "064-12", "sante-publique", "Il refuse tout", "unique", 1,
    "Accès maniaque, conduite dangereuse, déni : comment hospitaliser ?",
    ["Soins sans consentement"],
    ["À la demande d’un tiers", "Certificats médicaux"],
    "Modalité",
    "Un tiers signe la demande.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Soins sans consentement", "Hospitalisation libre", "Garde à vue", "Accueil de jour")))
C(Carte("v71-064-18", "064-12", "medicaments", "Jamais seul", "unique", 2,
    "Dépression bipolaire : quels antidépresseurs éviter sans thymorégulateur ?",
    ["Tous"],
    ["Virage maniaque", "Suicide à surveiller"],
    "Réponse",
    "Ils exposent au virage maniaque.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Tous", "Paroxétine", "Venlafaxine", "Clomipramine")))
C(Carte("v71-064-19", "064-12", "prises-en-charge", "Se coucher à la même heure", "unique", 1,
    "Patient bipolaire stabilisé : quelle habitude protège le mieux d’un accès maniaque ?",
    ["Sommeil régulier"],
    ["Réduire café et décalages", "Psychoéducation"],
    "Habitude",
    "Une nuit blanche peut déclencher une manie.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Sommeil régulier", "Sport tardif", "Sieste de trois heures", "Travail de nuit")))
C(Carte("v71-064-20", "064-10", "signes", "Quand l’humeur délire", "unique", 2,
    "Dépression du sujet jeune : quelles caractéristiques orientent vers un trouble bipolaire ?",
    ["Psychotiques"],
    ["Début avant 25 ans", "Antécédents familiaux"],
    "Caractéristiques",
    "Un début précoce et des antécédents familiaux y font aussi penser.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Psychotiques", "Somatiques", "Obsessionnelles", "Phobiques")))
C(Carte("v71-064-21", "064-05", "sante-publique", "Autant d’hommes que de femmes", "unique", 2,
    "Trouble bipolaire de type I : combien de femmes pour un homme ?",
    ["Proche de 1"],
    ["Contrairement à la dépression", "Début vers 20 ans"],
    "Rapport",
    "La dépression, elle, touche deux fois plus de femmes.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Proche de 1", "Proche de 4", "Proche de 9", "Proche de 0,2")))
C(Carte("v71-064-22", "064-05", "complications", "Un risque vital", "unique", 2,
    "Bipolarité : quelle proportion des malades attente un jour à sa vie ?",
    ["Environ la moitié"],
    ["Phases mixtes à risque", "Lithium protecteur"],
    "Proportion",
    "Le lithium réduit ce risque.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Environ la moitié", "Environ un sur cent", "Presque tous", "Environ un sur vingt")))
C(Carte("v71-064-23", "064-08", "signes", "Rire et pleurer ensemble", "unique", 2,
    "Énergie débordante et désespoir le même jour, risque suicidaire majeur : quel terme du DSM-5 ?",
    ["Caractéristiques mixtes"],
    ["Trois symptômes du pôle opposé", "Antidépresseur à éviter"],
    "Spécification",
    "Un antidépresseur l’aggraverait.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Caractéristiques mixtes", "Caractéristiques atypiques", "Caractéristiques mélancoliques", "Cycles rapides")))
C(Carte("v71-064-24", "064-08", "signes", "Impossible de placer un mot", "unique", 1,
    "Débit de parole continu, coq-à-l’âne, interlocuteur submergé : quel symptôme maniaque ?",
    ["Logorrhée"],
    ["Fuite des idées", "Accélération psychique"],
    "Terme",
    "Elle accompagne la fuite des idées.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Logorrhée", "Mutisme", "Écholalie", "Dysarthrie")))
C(Carte("v71-064-25", "064-08", "signes", "Sans filtre", "unique", 1,
    "Tenue provocante, propos crus, achats et conquêtes en série : quel symptôme maniaque ?",
    ["Désinhibition"],
    ["Familiarité", "Conséquences judiciaires et financières"],
    "Symptôme",
    "Elle a des conséquences familiales et judiciaires.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Désinhibition", "Apragmatisme", "Clinophilie", "Anhédonie")))
C(Carte("v71-064-26", "064-08", "signes", "Élu parmi les hommes", "unique", 1,
    "« Le président m’attend pour diriger le pays » : de quel thème est ce délire ?",
    ["Grandeur"],
    ["Congruent à l’humeur", "Mégalomanie, mission"],
    "Thème",
    "Il est congruent à l’humeur.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Grandeur", "Ruine", "Négation d’organe", "Jalousie")))
C(Carte("v71-064-27", "064-08", "scores", "Un cran en dessous", "unique", 2,
    "Quatre jours d’exaltation, travail maintenu, ni délire ni hospitalisation : que manque-t-il pour une manie ?",
    ["Pas de retentissement sévère"],
    ["Durée de quatre jours", "Trouble bipolaire de type II"],
    "Différence",
    "La durée minimale est aussi plus courte, quatre jours.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Pas de retentissement sévère", "Pas d’euphorie", "Pas d’insomnie", "Pas de changement visible")))
C(Carte("v71-064-28", "064-15", "prises-en-charge", "Se coucher à heure fixe", "unique", 1,
    "Nuits blanches et décalages horaires chez un bipolaire équilibré : que faut-il préserver ?",
    ["Le sommeil"],
    ["Une nuit blanche peut déclencher une manie", "Rythmes sociaux"],
    "Priorité",
    "Une nuit blanche peut déclencher une manie.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Le sommeil", "Le régime sans sel", "Le silence", "L’isolement")))
C(Carte("v71-064-29", "064-15", "prises-en-charge", "Apprendre à se connaître", "unique", 1,
    "Groupes d’information sur la maladie bipolaire : quelle compétence visent-ils ?",
    ["Repérer les prodromes de rechute"],
    ["Observance", "Plan d’action écrit"],
    "But",
    "Un plan d’action écrit complète la démarche.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Repérer les prodromes de rechute", "Arrêter seul le traitement", "Se passer de psychiatre", "Interpréter ses rêves")))
C(Carte("v71-064-30", "064-02", "seuils", "Plus court qu’une manie", "unique", 1,
    "Combien de temps l’exaltation doit-elle durer pour parler d’hypomanie ?",
    ["4 jours"],
    ["Retentissement modéré", "Entourage qui remarque"],
    "Durée",
    "Sans hospitalisation ni signe psychotique.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+4 jours", "1 jour", "14 jours", "30 jours")))
C(Carte("v71-064-31", "064-02", "signes", "Deux mots pour une même humeur", "unique", 2,
    "Exaltation avec hallucinations congruentes : le terme d’hypomanie convient-il ?",
    ["Non, c’est une manie"],
    ["Signe psychotique", "Retentissement marqué"],
    "Terme juste",
    "Un signe psychotique exclut la forme atténuée.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Non, c’est une manie", "Oui, si elle dure 4 jours", "Oui, si le patient travaille", "Oui, si elle est unique")))
C(Carte("v71-064-32", "064-02", "maladies", "Un caractère en dents de scie", "unique", 2,
    "Hauts et bas modérés pendant plus de deux ans, sans épisode complet : quel diagnostic ?",
    ["Cyclothymie"],
    ["Accalmies de moins de 2 mois", "Trouble bipolaire possible ensuite"],
    "Diagnostic",
    "Elle expose à un trouble bipolaire constitué.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Cyclothymie", "Dysthymie", "Trouble bipolaire de type 1", "Trouble borderline")))
C(Carte("v71-064-33", "064-02", "medicaments", "Trois semaines après l’ordonnance", "unique", 2,
    "Dépression traitée, puis euphorie et insomnie sans fatigue : que s’est-il produit ?",
    ["Virage de l’humeur"],
    ["Antidépresseur à arrêter", "Bipolarité à rechercher"],
    "Événement",
    "Il fait rechercher une bipolarité.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Virage de l’humeur", "Guérison rapide", "Syndrome de sevrage", "Syndrome sérotoninergique")))
C(Carte("v71-064-34", "064-02", "complications", "Une hospitalisation qui change le mot", "unique", 2,
    "Exaltation de 5 jours avec idées de grandeur délirantes : quel type d’épisode ?",
    ["Maniaque"],
    ["Hospitalisation nécessaire", "Durée alors indifférente"],
    "Type",
    "Dès qu’il y a délire ou hospitalisation, la durée ne compte plus.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Maniaque", "Hypomaniaque", "Dépressif", "Anxieux")))
C(Carte("v71-064-35", "064-09", "seuils", "Quatorze matins de suite", "unique", 1,
    "Tristesse et perte d’intérêt : à partir de quelle durée parler d’épisode dépressif ?",
    ["2 semaines"],
    ["Presque toute la journée", "Au moins 5 symptômes"],
    "Durée",
    "Il faut aussi un retentissement.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+2 semaines", "2 jours", "3 mois", "1 an")))
C(Carte("v71-064-36", "064-09", "signes", "« Je ne sens plus rien »", "unique", 2,
    "Mère mélancolique qui souffre de ne plus aimer ses enfants : quel symptôme ?",
    ["Anesthésie affective"],
    ["Douleur morale", "Culpabilité"],
    "Symptôme",
    "Cette perte de sentiments est elle-même douloureuse.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Anesthésie affective", "Anxiété anticipatoire", "Labilité émotionnelle", "Idée fixe")))
C(Carte("v71-064-37", "064-09", "signes", "L’aube est pire que le soir", "unique", 2,
    "Culpabilité délirante, ralentissement et réveils précoces : quel type de dépression ?",
    ["Mélancolique"],
    ["Risque suicidaire majeur", "Sismothérapie possible"],
    "Type",
    "L’hospitalisation est la règle.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Mélancolique", "Atypique", "Saisonnière", "Réactionnelle")))
C(Carte("v71-064-38", "064-09", "signes", "Une bougie fondue", "unique", 2,
    "Dépression avec stupeur, refus de manger et membres gardés en l’air : quelle forme ?",
    ["Catatonie"],
    ["Lorazépam", "Flexibilité cireuse"],
    "Forme",
    "Le lorazépam améliore souvent rapidement.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Catatonie", "Apathie", "Cataplexie", "Démence")))
C(Carte("v71-064-39", "064-09", "signes", "Une lente éclaircie jusqu’au soir", "unique", 1,
    "Tristesse mélancolique : à quel moment est-elle maximale ?",
    ["Le matin"],
    ["Amélioration vespérale", "Réveil précoce"],
    "Moment",
    "Le soir apporte un léger mieux.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Le matin", "Le soir", "Après le déjeuner", "En milieu de nuit")))
C(Carte("v71-064-40", "064-09", "signes", "« C’est mon ventre, docteur »", "unique", 1,
    "Dépression du sujet âgé : quel type de plaintes passe au premier plan ?",
    ["Somatique"],
    ["Douleurs, constipation, fatigue", "Tristesse niée"],
    "Plaintes",
    "La tristesse est souvent niée.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Somatique", "Amoureuse", "Financière", "Scolaire")))
C(Carte("v71-064-41", "064-09", "signes", "Trop dormir, trop manger", "unique", 2,
    "Dépression réactive aux événements agréables, bras de plomb : quels troubles associés ?",
    ["Hypersomnie et hyperphagie"],
    ["Sensibilité au rejet", "Femme jeune"],
    "Troubles",
    "Une bipolarité est à rechercher.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Hypersomnie et hyperphagie", "Insomnie et anorexie", "Insomnie et boulimie vomitive", "Somnambulisme et pica")))
C(Carte("v71-064-42", "064-16", "biologie", "Deux organes à ménager", "unique", 1,
    "Lithium : quels deux dosages complètent la lithiémie au long cours ?",
    ["Créatinine et TSH"],
    ["Rein et thyroïde", "Au moins tous les six mois"],
    "Dosages",
    "La calcémie est aussi contrôlée une fois par an.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Créatinine et TSH", "Ferritine et CRP", "Lipase et INR", "Troponine et BNP")))
C(Carte("v71-064-43", "064-16", "complications", "Frileuse et ralentie", "unique", 1,
    "Prise de poids, frilosité, ralentissement sous lithium : quelle complication ?",
    ["Hypothyroïdie"],
    ["TSH élevée", "Traitement poursuivi avec substitution"],
    "Complication",
    "On substitue sans arrêter le thymorégulateur.",
    ("HAS · Troubles bipolaires : repérage et diagnostic en premier recours, 2014", "https://www.has-sante.fr"), saisie=unique("+Hypothyroïdie", "Diabète de type 1", "Acromégalie", "Phéochromocytome")))
C(Carte("v71-064-44", "064-11", "prises-en-charge", "Un début bien tardif", "unique", 2,
    "Manie inaugurale après 50 ans : quel réflexe avant de parler de bipolarité ?",
    ["Rechercher une cause organique"],
    ["TSH, sérologies, IRM", "Corticoïdes parfois responsables"],
    "Réflexe",
    "La démence frontotemporale peut débuter par une désinhibition.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Rechercher une cause organique", "Débuter un antidépresseur", "Conclure à une schizophrénie", "Attendre un second accès")))
C(Carte("v71-064-45", "064-07", "etiologies", "Une enfance cabossée", "unique", 2,
    "Étiologie des troubles bipolaires : quel événement précoce est un facteur de risque ?",
    ["Les traumatismes infantiles"],
    ["Maltraitance", "Vulnérabilité"],
    "Facteur",
    "L’héritabilité reste élevée.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Les traumatismes infantiles", "Les vaccins du nourrisson", "Les otites répétées", "Les déménagements")))
C(Carte("v71-064-46", "064-07", "mecanismes", "Mille petits effets", "unique", 2,
    "Étiologie du trouble bipolaire : quel type de déterminisme ?",
    ["Polygénique"],
    ["Héritabilité de 60 à 85 %", "Pas de test"],
    "Type",
    "Les rythmes circadiens sont aussi impliqués.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 64", "https://www.asso-aesp.fr"), saisie=unique("+Polygénique", "Monogénique", "Mitochondrial", "Lié à l’X")))
C(Carte("v71-064-47", "064-01", "signes", "Deux humeurs à la fois", "unique", 7,
    "Pleurs, idées noires, mais agitation et logorrhée : quel tableau ?",
    ["Des symptômes maniaques et dépressifs mêlés"],
    ["Même période", "Risque suicidaire"],
    "Tableau",
    "Cet épisode mixte est à haut risque suicidaire.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Des symptômes maniaques et dépressifs mêlés", "Une anxiété généralisée", "Un épuisement professionnel", "Une simple cyclothymie")))
C(Carte("v71-064-48", "064-03", "etiologies", "Trop tôt pour être simple", "unique", 6,
    "Premier épisode mélancolique à 19 ans : pourquoi penser au trouble bipolaire ?",
    ["Début avant 25 ans"],
    ["Âge jeune", "Antécédent familial"],
    "Argument",
    "Récurrences nombreuses et formes psychotiques orientent aussi.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Début avant 25 ans", "Sexe masculin", "Absence d’antécédent", "Durée de deux semaines")))
C(Carte("v71-064-49", "064-01", "seuils", "Une semaine entière", "unique", 6,
    "Manie traitée à domicile : quelle durée retient le DSM-5 ?",
    ["7 jours"],
    ["Hypomanie : 4 jours", "Sans durée si hospitalisé"],
    "Durée",
    "Une hospitalisation suffit, quelle que soit la durée.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+7 jours", "1 jour", "14 jours", "30 jours")))
C(Carte("v71-064-50", "064-14", "medicaments", "Une alternative au sel", "unique", 4,
    "Traitement de fond du trouble bipolaire : quelle classe est possible sans lithium ?",
    ["Antipsychotique de 2e génération"],
    ["Quétiapine ou aripiprazole", "Poids et glycémie"],
    "Classe",
    "Un antidépresseur seul expose au virage maniaque.",
    ("CANMAT-ISBD · Recommandations sur le trouble bipolaire, Bipolar Disord 2018", "https://doi.org/10.1111/bdi.12609"), saisie=unique("+Antipsychotique de 2e génération", "Antidépresseur tricyclique", "Benzodiazépine à demi-vie longue", "Psychostimulant")))
