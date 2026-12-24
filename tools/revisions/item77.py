"""Item 77 · Addiction aux médicaments psychotropes (benzodiazépines et apparentés)."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUNEA = ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr")
HAS = ("HAS · Arrêt des benzodiazépines et médicaments apparentés : démarche du médecin traitant en ambulatoire (2015)", "https://www.has-sante.fr")
ANSM = ("ANSM · État des lieux de la consommation des benzodiazépines en France (2017)", "https://ansm.sante.fr")

LOT = Lot(items=[77], theme={77: "psy"}, icone={77: "drug"}, etiquette={77: "Benzodiazépines"})
C = LOT.cartes.append

C(Carte("abzd-definition", "77-01", "maladies", "Addiction aux benzodiazépines", "truefalse", 2,
    "Addiction aux benzodiazépines : vrai ou faux ?",
    ["Trouble de l’usage, critères DSM-5"],
    ["Tolérance", "Prescription"],
    "Définition",
    "L’addiction aux benzodiazépines et apparentés (zolpidem, zopiclone) correspond au trouble de l’usage des sédatifs, hypnotiques ou anxiolytiques du DSM-5 : au moins 2 critères sur 11 en 12 mois (perte de contrôle, craving, temps passé, abandon d’activités, poursuite malgré les conséquences…). Sous prescription médicale bien conduite, la tolérance et le sevrage seuls ne suffisent pas à affirmer une addiction. Une dépendance physique peut apparaître à dose thérapeutique après quelques semaines.",
    CUNEA, saisie=vrai_faux("V Les apparentés comme le zolpidem sont concernés | Les apparentés comme le zolpidem sont exclus", "V Deux critères sur 12 mois suffisent | Six critères sur 12 mois sont nécessaires", "V Une dépendance physique existe à dose thérapeutique | La dépendance physique n’existe pas à dose thérapeutique", "F Tolérance et sevrage sous prescription suffisent | Tolérance et sevrage sous prescription ne sont pas comptés", "F Le craving ne fait pas partie des critères | Le craving fait partie des critères")))
C(Carte("abzd-intoxication", "77-02", "signes", "Intoxication aiguë aux benzodiazépines", "multi", 1,
    "Signes d’intoxication aiguë aux benzodiazépines ?",
    ["Somnolence, ataxie, dysarthrie, coma calme hypotonique"],
    ["Conscience", "Flumazénil"],
    "Intoxication",
    "Intoxication aiguë : somnolence, confusion, dysarthrie, ataxie, hypotonie, puis coma calme hypotonique sans signe de localisation, dépression respiratoire (surtout en association à l’alcool ou aux opioïdes, et chez le sujet âgé ou insuffisant respiratoire). Antidote : flumazénil, d’usage diagnostique ou en cas de coma, non systématique et prudent (contre-indiqué si co-intoxication proconvulsivante comme les tricycliques ou chez l’épileptique : risque de convulsions et de sevrage brutal). Rechercher toujours des co-ingestions.",
    CUNEA, saisie=multiple("+Coma calme hypotonique", "+Dysarthrie", "+Ataxie", "+Dépression respiratoire avec l’alcool", "Mydriase et hyperthermie", "Convulsions précoces typiques")))
C(Carte("abzd-mesusage", "77-03", "maladies", "Mésusage des benzodiazépines", "match", 2,
    "Associez chaque mode d’usage à son exemple.",
    ["Usage à risque → hypnotique avec alcool"],
    ["Risque", "Nocif"],
    "Mésusage",
    "Usage à risque : pas encore de dommage mais risque (durée de prescription dépassée, doses augmentées, association à l’alcool ou aux opioïdes, conduite automobile, grossesse, sujet âgé). Usage nocif : dommages avérés (chutes, troubles mnésiques, accidents, amnésie antérograde avec comportements automatiques). Dépendance (addiction) : perte de contrôle, craving, nomadisme médical, falsification d’ordonnances, voie détournée (injection, sniff), recherche d’effet euphorisant.",
    CUNEA, saisie=appariement(("Usage à risque", "Hypnotique associé à l’alcool"), ("Usage nocif", "Chutes répétées liées au traitement"), ("Dépendance", "Nomadisme médical et ordonnances falsifiées"))))
C(Carte("abzd-sevrage", "77-04", "complications", "Syndrome de sevrage", "multi", 1,
    "Signes et complications du sevrage en benzodiazépines ?",
    ["Anxiété, insomnie, tremblements, convulsions"],
    ["Arrêt brutal", "Demi-vie"],
    "Sevrage",
    "À l’arrêt brutal : phénomène de rebond (retour majoré de l’anxiété ou de l’insomnie), rechute du trouble initial, et syndrome de sevrage : anxiété, irritabilité, insomnie, tremblements, sueurs, céphalées, troubles digestifs, hyperesthésie sensorielle (hyperacousie, photophobie), dépersonnalisation. Complications graves : convulsions, confusion ou delirium, hallucinations. Plus précoce et plus intense avec les molécules à demi-vie courte (1 à 3 jours) qu’à demi-vie longue (jusqu’à 10 jours).",
    HAS, saisie=multiple("+Rebond d’insomnie", "+Hyperacousie", "+Convulsions", "+Confusion", "Hypersomnie et apathie", "Myosis serré")))
C(Carte("abzd-comorbidites", "77-05", "maladies", "Comorbidités", "multi", 2,
    "Comorbidités fréquentes de l’addiction aux benzodiazépines ?",
    ["Alcool, opioïdes, anxiété, dépression"],
    ["Psychiatrie", "Addictions"],
    "Comorbidités",
    "Comorbidités psychiatriques : troubles anxieux, épisodes dépressifs (risque suicidaire, intoxications volontaires), insomnie chronique, troubles de la personnalité (borderline). Comorbidités addictives : alcool (tolérance croisée, potentialisation de la dépression respiratoire), opioïdes (dont patients sous traitement de substitution : risque de décès par surdose), cannabis, stimulants. Les rechercher systématiquement.",
    CUNEA, saisie=multiple("+Trouble de l’usage d’alcool", "+Usage d’opioïdes", "+Trouble anxieux", "+Épisode dépressif", "Maladie de Parkinson", "Hypothyroïdie")))
C(Carte("abzd-epidemio", "77-06", "sante-publique", "Épidémiologie", "truefalse", 3,
    "Consommation de benzodiazépines en France : vrai ou faux ?",
    ["Forte consommation, surtout femmes âgées"],
    ["Europe", "Durée"],
    "Épidémiologie",
    "La France est parmi les plus gros consommateurs de benzodiazépines en Europe : environ 13 % de la population en a consommé au moins une fois dans l’année (ANSM 2017), surtout des femmes et des personnes âgées, souvent bien au-delà des durées recommandées (plusieurs années chez de nombreux utilisateurs). Les anxiolytiques sont les plus consommés, suivis des hypnotiques. Le mésusage concerne aussi des usagers de drogues (clonazépam, détournés).",
    ANSM, saisie=vrai_faux("V Environ 13 % des Français en consomment dans l’année | Environ 1 % des Français en consomment dans l’année", "V Les femmes âgées sont surreprésentées | Les hommes jeunes sont surreprésentés", "V Les durées recommandées sont souvent dépassées | Les durées recommandées sont généralement respectées", "F La France est un faible consommateur européen | La France est un fort consommateur européen", "F Les hypnotiques sont plus consommés que les anxiolytiques | Les anxiolytiques sont plus consommés que les hypnotiques")))
C(Carte("abzd-prevention", "77-07", "prises-en-charge", "Prévention de la pharmacodépendance", "multi", 1,
    "Règles de prescription pour prévenir la dépendance aux benzodiazépines ?",
    ["Durée limitée, plus faible dose, arrêt annoncé"],
    ["Durée limitée", "Hypnotiques"],
    "Prévention",
    "Prévention : indication validée, plus faible dose efficace, une seule benzodiazépine, durée maximale (anxiolytiques 12 semaines, hypnotiques 4 semaines, réduction progressive incluse), informer dès l’initiation de la durée limitée et des modalités d’arrêt progressif, réévaluer régulièrement, éviter les molécules à demi-vie longue chez le sujet âgé, privilégier les alternatives (TCC, antidépresseurs dans les troubles anxieux, hygiène du sommeil). Zolpidem et clonazépam : ordonnance sécurisée.",
    HAS, saisie=multiple("+Hypnotiques limités à 4 semaines", "+Anxiolytiques limités à 12 semaines", "+Annoncer l’arrêt dès la prescription", "+Une seule benzodiazépine", "Associer deux benzodiazépines", "Renouvellement sans réévaluation")))
C(Carte("abzd-rdr", "77-08", "prises-en-charge", "Réduction des risques et des dommages", "multi", 3,
    "Mesures de réduction des risques chez un usager dépendant aux benzodiazépines ?",
    ["Un prescripteur, délivrance fractionnée, éviter alcool"],
    ["Délivrance", "Surdose"],
    "RdRD",
    "Réduction des risques et des dommages : un seul prescripteur et un seul pharmacien désignés, délivrance fractionnée, ordonnances sécurisées, éviter les associations dangereuses (alcool, opioïdes : informer sur le risque de surdose, naloxone si opioïdes associés), éviter la conduite automobile, prévenir l’injection (formes détournées), stabiliser à une dose fixe avant un sevrage ultérieur.",
    CUNEA, saisie=multiple("+Un seul prescripteur", "+Délivrance fractionnée en pharmacie", "+Information sur l’association avec l’alcool", "+Stabilisation de la dose", "Arrêt brutal imposé", "Multiplier les prescripteurs")))
C(Carte("abzd-sevrage-pec", "77-09", "prises-en-charge", "Prise en charge du sevrage", "multi", 2,
    "Modalités du sevrage en benzodiazépines ?",
    ["Arrêt progressif sur 4 à 10 semaines"],
    ["Progressif", "Risque convulsif"],
    "Sevrage",
    "Arrêt progressif, jamais brutal, sur 4 à 10 semaines en général (plusieurs mois pour les fortes doses ou les traitements très anciens), avec un calendrier négocié, en ambulatoire par le médecin traitant le plus souvent ; soutien psychologique et TCC (insomnie, anxiété). Substitution par une molécule à demi-vie longue (diazépam) possible chez certains. Sevrage hospitalier si fortes doses, antécédents de convulsions ou de sevrage compliqué, alcoolodépendance ou comorbidité psychiatrique sévère, échecs répétés.",
    HAS, saisie=multiple("+Diminution progressive sur 4 à 10 semaines", "+Calendrier négocié avec le patient", "+Hospitalisation si antécédent de convulsions", "+Thérapie cognitivo-comportementale associée", "Arrêt brutal en ambulatoire", "Substitution par la buprénorphine")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "abzd-definition": "edn-077-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("abzd-w-prev", "77-07", "prises-en-charge", "Prévention de la pharmacodépendance", "single", 6,
    "Durée maximale de prescription d’une benzodiazépine anxiolytique ?",
    ["12 semaines"],
    ["Réglementation", "Sevrage inclus", "Réévaluation"],
    "Limite légale",
    "Durée maximale : 12 semaines pour les anxiolytiques (sevrage compris), 4 semaines pour les hypnotiques. Informer d’emblée de la durée limitée, réévaluer, plus faible dose efficace.",
    HAS, saisie=unique("+12 semaines", "4 jours renouvelables", "6 mois", "Un an renouvelable par le médecin traitant")))
C(Carte("abzd-w-intox", "77-02", "signes", "Intoxication aux benzodiazépines", "single", 6,
    "Coma calme hypotonique, sans signe de focalisation, après prise d’anxiolytiques : diagnostic ?",
    ["Intoxication aux benzodiazépines"],
    ["Hypotonie", "Antidote disponible", "Coma calme"],
    "Toxique sédatif",
    "Intoxication aux benzodiazépines : coma calme hypotonique, hyporéflexique, sans signe de focalisation, dépression respiratoire surtout si co-ingestion (alcool, opioïdes). Flumazénil à visée diagnostique, prudence si épilepsie ou tricycliques.",
    CUNEA, saisie=unique("+Intoxication aux benzodiazépines", "Intoxication aux tricycliques", "Syndrome sérotoninergique", "Intoxication aux amphétamines")))
C(Carte("abzd-w-mes", "77-03", "maladies", "Mésusage des benzodiazépines", "single", 6,
    "Prise de benzodiazépine sans dommage mais avant de conduire : type d’usage ?",
    ["Usage à risque"],
    ["Danger potentiel", "Pas de dommage", "Contexte"],
    "Situation dangereuse",
    "Usage à risque : consommation sans dommage actuel mais dans un contexte dangereux (conduite, grossesse, association). Usage nocif : dommages avérés sans dépendance. Dépendance : critères DSM.",
    CUNEA, saisie=unique("+Usage à risque", "Usage simple occasionnel", "Dépendance", "Usage nocif avec complications médicales")))
C(Carte("abzd-w-sev", "77-04", "complications", "Sevrage en benzodiazépines", "single", 6,
    "Arrêt brutal d’une benzodiazépine à forte dose : complication grave à craindre ?",
    ["Crise convulsive"],
    ["Sevrage", "Neurologique", "Arrêt brutal"],
    "Complication neurologique",
    "Sevrage brutal : rebond anxieux, insomnie, tremblements, troubles perceptifs, confusion, crises convulsives et délire. D’où une décroissance progressive sur plusieurs semaines.",
    CUNEA, saisie=unique("+Crise convulsive", "Hypoglycémie", "Bradycardie", "Coma calme")))
C(Carte("abzd-w-def", "77-01", "maladies", "Définition de l’addiction aux benzodiazépines", "single", 6,
    "Benzodiazépine prise au long cours, prescrite, sans escalade : forme de dépendance la plus fréquente ?",
    ["Dépendance à dose thérapeutique"],
    ["Usage prolongé", "Sans mésusage", "Personne âgée"],
    "Posologie stable",
    "La forme la plus fréquente est la dépendance à dose thérapeutique, sans escalade, chez des patients âgés traités au long cours ; plus rarement, usage à hautes doses ou récréatif.",
    CUNEA, saisie=unique("+Dépendance à dose thérapeutique", "Dépendance par escalade de dose", "Usage à visée de soumission", "Escalade injectable")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("abzd-s-flu1", "077-02", "medicaments", "Flumazénil", "single", 5,
    "Coma toxique : contre-indication du flumazénil ?",
    ["Co-intoxication aux tricycliques"],
    ["Convulsions", "Proconvulsivant", "ECG"],
    "Antidote",
    "Le flumazénil, antagoniste des benzodiazépines, a un usage surtout diagnostique (courte durée d’action) ; il est contre-indiqué si co-intoxication proconvulsivante (antidépresseurs tricycliques : QRS larges) ou épilepsie, par risque de convulsions.",
    CUNEA, saisie=unique("+Co-intoxication aux tricycliques", "Âge > 65 ans", "Grossesse", "Diabète")))
C(Carte("abzd-s-flu2", "077-02", "signes", "Intoxication aux benzodiazépines", "truefalse", 5,
    "Intoxication aiguë aux benzodiazépines : vrai ou faux ?",
    ["Coma calme, hypotonique, sans focalisation"],
    ["Vigilance", "Ataxie", "Respiration"],
    "Clinique",
    "Intoxication aux benzodiazépines : somnolence, ataxie, dysarthrie, coma calme hypotonique sans signe de focalisation ; dépression respiratoire surtout en association (alcool, opioïdes) ; flumazénil à visée diagnostique, attention à la resédation et aux convulsions.",
    ANSM, saisie=vrai_faux("V Le coma est calme et hypotonique | Le coma est agité avec hypertonie",
                           "V L’alcool majore la dépression respiratoire | L’alcool protège de la dépression respiratoire",
                           "V Une resédation est possible après flumazénil | La resédation ne survient pas après flumazénil")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("abzd-q-sev1", "077-04", "signes", "Sevrage : rebond", "single", 4,
    "Arrêt brutal de benzodiazépine : retour majoré des symptômes initiaux ?",
    ["Phénomène de rebond"],
    ["Anxiété", "Insomnie", "Transitoire"],
    "Sevrage",
    "Sevrage en benzodiazépines : rebond (retour majoré de l’anxiété ou de l’insomnie), syndrome de sevrage (tremblements, irritabilité, troubles perceptifs) et complications graves (convulsions, confusion), plus intense avec les molécules à demi-vie courte ; d’où une décroissance progressive sur plusieurs semaines.",
    HAS, saisie=unique("+Phénomène de rebond", "Rechute dépressive majeure", "Tolérance pharmacologique", "Effet paradoxal")))
C(Carte("abzd-q-sev2", "077-04", "mecanismes", "Demi-vie courte", "single", 5,
    "Benzodiazépines : sevrage plus intense avec quelles molécules ?",
    ["Demi-vie courte"],
    ["Pharmacocinétique", "Élimination", "Rapidité"],
    "Facteur",
    "Le syndrome de sevrage est plus précoce et plus intense avec les benzodiazépines à demi-vie courte (alprazolam, lorazépam, oxazépam).",
    ANSM, saisie=unique("+Demi-vie courte", "Demi-vie longue", "Forme buvable en gouttes", "Prise unique le soir")))
C(Carte("abzd-q-pre1", "077-07", "seuils", "Durée hypnotique", "single", 4,
    "Durée maximale de prescription d’une benzodiazépine hypnotique ?",
    ["4 semaines"],
    ["Insomnie", "Arrêt inclus", "Réglementaire"],
    "Durée",
    "Durées maximales, réduction progressive incluse : 4 semaines pour les hypnotiques, 12 semaines pour les anxiolytiques ; préférer la plus faible dose efficace, annoncer d’emblée les modalités d’arrêt progressif, éviter les molécules à demi-vie longue chez le sujet âgé.",
    ANSM, saisie=unique("+4 semaines", "2 mois", "6 mois", "1 an")))
C(Carte("abzd-q-pre2", "077-07", "medicaments", "Sujet âgé", "single", 5,
    "Sujet âgé : benzodiazépines à éviter en priorité ?",
    ["Demi-vie longue"],
    ["Accumulation", "Chutes", "Confusion"],
    "Gériatrie",
    "Chez le sujet âgé, les benzodiazépines à demi-vie longue (diazépam, prazépam) s’accumulent et augmentent le risque de chutes et de confusion ; préférer une molécule à demi-vie courte, à faible dose, sur une durée limitée.",
    HAS, saisie=unique("+Demi-vie longue", "Demi-vie courte", "Forme orodispersible", "Prise matinale unique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("abzd-g-mes1", "077-03", "maladies", "Benzodiazépines : dépendance", "truefalse", 5,
    "Mésusage des benzodiazépines : vrai ou faux ?",
    ["Dépendance possible aux doses thérapeutiques"],
    ["Tolérance", "Sevrage"],
    "Diagnostic",
    "Usage à risque : sans dommage actuel mais dans un contexte dangereux (conduite, alcool). Usage nocif : dommages (chutes, amnésie antérograde avec comportements automatiques). Dépendance : tolérance, sevrage, perte de contrôle, possible même aux doses thérapeutiques.",
    HAS, saisie=vrai_faux("V Un syndrome de sevrage signe la dépendance physique | Un syndrome de sevrage oriente contre la dépendance",
                          "V Les chutes du sujet âgé relèvent d’un usage nocif | Les chutes du sujet âgé relèvent d’un usage simple",
                          "F La dépendance suppose des doses supra-thérapeutiques | La dépendance existe aux doses thérapeutiques")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("abzd-r-rdr1", "077-08", "prises-en-charge", "Benzodiazépines : réduction des risques", "multiple", 5,
    "Mésusage de benzodiazépines : réduction des risques ?",
    ["Stabiliser à une dose fixe", "Ordonnances sécurisées", "Éviter la conduite", "Naloxone si opioïdes associés"],
    ["Injection", "Prescripteur"],
    "Réduction des risques",
    "Stabiliser à une dose fixe avant un sevrage ultérieur, un seul prescripteur et un seul pharmacien, ordonnances sécurisées, délivrance fractionnée, prévenir l’injection, éviter la conduite automobile et l’alcool, naloxone si opioïdes associés.",
    HAS, saisie=multiple("+Stabiliser à une dose fixe", "+Ordonnances sécurisées", "+Éviter la conduite", "+Naloxone si opioïdes associés", "Arrêt brutal", "Plusieurs prescripteurs")))
C(Carte("abzd-r-sev1", "077-09", "prises-en-charge", "Sevrage en benzodiazépines", "truefalse", 4,
    "Sevrage en benzodiazépines : vrai ou faux ?",
    ["Évaluer"],
    ["Demi-vie", "Ambulatoire"],
    "Sevrage",
    "Diminution progressive sur plusieurs semaines, plusieurs mois pour les fortes doses et les traitements très anciens ; en ambulatoire par le médecin traitant le plus souvent ; substitution par une molécule à demi-vie longue possible ; hospitalisation si fortes doses, comorbidité psychiatrique sévère, antécédent de convulsions ; soutien psychologique.",
    HAS, saisie=vrai_faux("V Ambulatoire le plus souvent | Hospitalisation dans la majorité des cas", "V Plusieurs mois si fortes doses | Arrêt en 3 jours si fortes doses", "V Relais par une molécule à demi-vie longue possible | Relais par une molécule à demi-vie courte recommandé")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("abzd-t-com1", "077-05", "complications", "Benzodiazépines et opioïdes", "single", 4,
    "Benzodiazépines + opioïdes : danger ?",
    ["Dépression respiratoire"],
    ["Surdose", "Potentialisation"],
    "Comorbidités addictives",
    "Association benzodiazépines + opioïdes ou alcool : potentialisation de la dépression respiratoire, risque de décès par surdose.",
    ANSM, saisie=unique("+Dépression respiratoire", "Hypertension", "Hyperthermie", "Convulsions")))
C(Carte("abzd-t-com2", "077-05", "maladies", "Comorbidités du mésusage des BZD", "multiple", 4,
    "Mésusage de benzodiazépines : comorbidités à rechercher ?",
    ["Troubles anxieux", "Dépression", "Insomnie chronique", "Autre addiction"],
    ["Suicide", "Intoxication"],
    "Comorbidités",
    "Comorbidités psychiatriques : troubles anxieux, dépression, insomnie chronique, risque suicidaire, intoxications volontaires ; addictives : alcool, opioïdes.",
    CUNEA, saisie=multiple("+Troubles anxieux", "+Dépression", "+Insomnie chronique", "+Autre addiction", "Hypothyroïdie", "Psoriasis")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("abzd-i-def1", "077-01", "maladies", "Addiction aux benzodiazépines", "truefalse", 4,
    "Benzodiazépines : tolérance et dépendance, vrai ou faux ?",
    ["Évaluer"],
    ["Dépendance", "Perte de contrôle"],
    "Définition",
    "L’addiction aux benzodiazépines associe perte de contrôle, usage à hautes doses, poursuite malgré les conséquences, nomadisme médical. Sous prescription médicale bien conduite, on observe plutôt une dépendance physique (sevrage) sans addiction, surtout chez des patients âgés traités au long cours.",
    HAS, saisie=vrai_faux("V Perte de contrôle | Contrôle conservé", "V Dépendance physique possible sans addiction | Dépendance physique égale addiction", "V Usage à hautes doses | Usage aux doses prescrites")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("abzd-c-pre1", "077-07", "medicaments", "Prévenir la dépendance aux benzodiazépines", "multiple", 3,
    "Benzodiazépines : mesures de prévention de la dépendance ?",
    ["Annoncer l’arrêt dès le début", "Durée la plus courte", "Indication validée"],
    ["Hypnotiques", "Prescription"],
    "Prévention",
    "Indication validée, durée la plus courte (≤ 4 semaines hypnotiques, ≤ 12 semaines anxiolytiques, réduction progressive incluse), annoncer d’emblée les modalités d’arrêt progressif, réévaluer ; préférer les antidépresseurs dans les troubles anxieux chroniques.",
    HAS, saisie=multiple("+Annoncer l’arrêt dès le début", "+Durée la plus courte", "+Indication validée", "Associer deux benzodiazépines", "Renouveler sans consultation")))
C(Carte("abzd-c-pre2", "077-07", "medicaments", "Durées de prescription des benzodiazépines", "match", 3,
    "Indication et durée maximale : appariez.",
    ["Appariement"],
    ["Hypnotiques", "Limite"],
    "Durées",
    "Hypnotiques : 4 semaines maximum ; anxiolytiques : 12 semaines maximum, réduction progressive incluse.",
    ANSM, saisie=appariement(("Hypnotique", "4 semaines"), ("Anxiolytique", "12 semaines"), ("Trouble anxieux chronique", "Antidépresseur préféré"))))
C(Carte("abzd-c-pre3", "077-07", "medicaments", "Benzodiazépines chez l’âgé", "truefalse", 3,
    "Benzodiazépines chez le sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âgé", "Iatrogénie"],
    "Âgé",
    "Chez l’âgé, préférer une molécule à demi-vie courte, à demi-dose ; elles augmentent le risque de chutes, de confusion et de troubles cognitifs.",
    HAS, saisie=vrai_faux("V Demi-vie courte préférée | Demi-vie longue préférée", "V Risque de chutes accru | Risque de chutes diminué", "V Demi-dose chez l’âgé | Double dose chez l’âgé")))
C(Carte("abzd-c-sev1", "077-04", "signes", "Sevrage ou rebond ou rechute", "match", 4,
    "Phénomène à l’arrêt des benzodiazépines : appariez.",
    ["Appariement"],
    ["Arrêt", "Anxiolytique"],
    "Distinction",
    "Sevrage : symptômes nouveaux (tremblements, troubles digestifs, confusion, convulsions), plus précoce avec les molécules à demi-vie courte. Rebond : retour majoré et transitoire de l’anxiété ou de l’insomnie. Rechute : réapparition durable du trouble initial.",
    HAS, saisie=appariement(("Sevrage", "Symptômes nouveaux"), ("Rebond", "Retour majoré et transitoire"), ("Rechute", "Retour du trouble initial"))))
C(Carte("abzd-c-sev2", "077-04", "complications", "Arrêt brutal des benzodiazépines", "multiple", 3,
    "Arrêt brutal d’une benzodiazépine : complications graves ?",
    ["Convulsions", "Confusion", "Délire"],
    ["Arrêt", "Dépendance"],
    "Complications",
    "À l’arrêt brutal : convulsions, confusion, délire, hallucinations ; d’où une décroissance progressive sur plusieurs semaines ; le syndrome est plus précoce avec les molécules à demi-vie courte.",
    HAS, saisie=multiple("+Convulsions", "+Confusion", "+Délire", "Bradycardie extrême", "Hypoglycémie")))
C(Carte("abzd-c-sev3", "077-04", "medicaments", "Délai du sevrage", "unique", 3,
    "Sevrage en benzodiazépine plus précoce avec quelle molécule ?",
    ["Demi-vie courte"],
    ["Pharmacocinétique", "Arrêt"],
    "Délai",
    "Le syndrome de sevrage est plus précoce avec les molécules à demi-vie courte (oxazépam, alprazolam) et plus tardif avec celles à demi-vie longue (diazépam).",
    HAS, saisie=unique("+Demi-vie courte", "Demi-vie longue", "Forme injectable", "Faible dose")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("abzd-s2-mes1", "077-03", "maladies", "Mésusage des benzodiazépines", "match", 3,
    "Associer chaque situation au type de mésusage de benzodiazépines.",
    ["Appariement"],
    ["Anxiolytique", "Hypnotique"],
    "Mésusage",
    "Usage à risque : consommation sans dommage actuel mais dans un contexte dangereux (conduite automobile, grossesse) ou durée de prescription dépassée. Usage nocif : dommages avérés sans dépendance (amnésie antérograde avec comportements automatiques, chutes). Dépendance : perte de contrôle, tolérance, sevrage ; recherche d’effet euphorisant dans l’usage détourné.",
    HAS, saisie=appariement(("Conduite sous benzodiazépine", "Usage à risque"), ("Chutes répétées sans dépendance", "Usage nocif"), ("Perte de contrôle et sevrage", "Dépendance"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("abzd-b3-reb1", "077-04", "complications", "Sevrage en benzodiazépines : rebond", "match", 2,
    "Associer chaque phénomène à l’arrêt des benzodiazépines à sa définition.",
    ["Appariement"],
    ["Sevrage", "Anxiolytique"],
    "Phénomènes",
    "À l’arrêt brutal : rebond (retour majoré des symptômes initiaux), sevrage (anxiété, insomnie, tremblements, hyperesthésie sensorielle ; complications graves : convulsions, confusion), rechute (retour des symptômes initiaux à l’identique). Sevrage plus précoce avec les molécules à demi-vie courte et plus tardif avec celles à demi-vie longue. D’où une décroissance progressive sur plusieurs semaines.",
    ANSM, saisie=appariement(("Rebond", "Retour majoré des symptômes initiaux"), ("Rechute", "Retour des symptômes initiaux à l’identique"), ("Sevrage", "Signes nouveaux liés à l’arrêt"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("abzd-c3-mes1", "077-03", "signes", "Benzodiazépines : usage nocif", "match", 2,
    "Mésusage des benzodiazépines et exemple : appariez.",
    ["Appariement"],
    ["Benzodiazépines", "Mésusage"],
    "Usages",
    "Usage à risque : consommation sans dommage actuel mais dans un contexte dangereux (conduite, association à l’alcool) ; usage nocif : dommages avérés sans dépendance (chutes, troubles mnésiques, amnésie antérograde avec comportements automatiques) ; dépendance : possible aux doses thérapeutiques, durée de prescription dépassée ; recherche d’effet euphorisant dans l’usage détourné.",
    CUNEA, saisie=appariement(("Usage à risque", "Avant de conduire"), ("Usage nocif", "Chutes répétées"), ("Usage détourné", "Recherche d’euphorie"))))
C(Carte("abzd-c3-prev1", "077-07", "prises-en-charge", "Benzodiazépines : prévention de la dépendance", "multiple", 2,
    "Prescription de benzodiazépine : mesures préventives de la dépendance ?",
    ["Annoncer l’arrêt dès le début", "Réévaluer régulièrement", "Privilégier les alternatives"],
    ["Benzodiazépines", "Prescription"],
    "Prévention",
    "Prévention de la pharmacodépendance : durée limitée (12 semaines pour l’anxiété, 4 semaines pour l’insomnie, réduction progressive incluse), annoncer d’emblée les modalités d’arrêt progressif, réévaluer régulièrement, privilégier les alternatives (TCC, hygiène du sommeil), éviter les demi-vies longues chez le sujet âgé ; ordonnance sécurisée pour certaines molécules (clonazépam).",
    HAS, saisie=multiple("+Annoncer l’arrêt dès le début", "+Réévaluer régulièrement", "+Privilégier les alternatives", "Renouveler par téléphone", "Prescription sans durée limitée")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 42) ---
C(Carte("abzd-j3-comor1", "077-05", "complications", "Benzodiazépines : comorbidités", "truefalse", 2,
    "Risques d’un mésusage des benzodiazépines : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sédatif", "Dépendance"],
    "Comorbidités",
    "Comorbidités psychiatriques (anxiété, dépression avec risque suicidaire, intoxications volontaires) et addictives (alcool : tolérance croisée ; opioïdes, dont patients sous traitement de substitution) ; association benzodiazépines + opioïdes : potentialisation de la dépression respiratoire et risque de décès par surdose.",
    ANSM, saisie=vrai_faux("V Tolérance croisée avec l’alcool | Effet antagoniste de l’alcool", "V Risque de surdose avec les opioïdes | Protection contre la surdose d’opioïdes", "F Risque suicidaire diminué | Risque suicidaire à évaluer")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("abzd-k3-rdr1", "077-08", "prises-en-charge", "Réduction des risques", "truefalse", 2,
    "Réduction des risques et des dommages : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Usage", "Prévention"],
    "RDRD",
    "Réduction des risques et des dommages : accepter l’usage sans exiger l’abstinence, informer sur le risque de surdose (naloxone), matériel stérile, prévenir l’injection et les formes détournées, dépistage VIH/VHC ; pour les benzodiazépines : stabiliser à une dose fixe avant un sevrage ultérieur.",
    CUNEA, saisie=vrai_faux("V Sans exiger l’abstinence | Conditionnée à l’abstinence", "V Informer sur la surdose | Éviter de parler de la surdose", "F Matériel stérile déconseillé | Matériel stérile fourni")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("abzd-u3-epi1", "077-06", "sante-publique", "Benzodiazépines : durée", "unique", 2,
    "Benzodiazépines en France : problème épidémiologique principal ?",
    ["Durées prolongées au-delà des recommandations"],
    ["Durée", "Anxiolytique"],
    "Problème",
    "Épidémiologie : la France est parmi les plus gros consommateurs européens ; environ 13 % de la population a au moins un remboursement annuel ; consommateurs plus souvent femmes et âgés ; durées de traitement souvent bien au-delà des durées recommandées (12 semaines anxiolytiques, 4 semaines hypnotiques), source de dépendance.",
    ANSM, saisie=unique("+Durées prolongées au-delà des recommandations", "Consommation marginale", "Usage surtout chez l’enfant", "Prescriptions trop courtes chez les personnes âgées")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-077-01", "077-01", "medicaments", "Benzodiazépines", "unique", 5,
    "Arrêter une benzodiazépine prise depuis 10 ans : comment ?",
    ["Par paliers progressifs"],
    ["Baisse de 10 à 25 %", "Plusieurs semaines"],
    "Traitement",
    "Réduction progressive sur plusieurs semaines à mois pour éviter anxiété rebond, insomnie et convulsions.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Par paliers progressifs", "D’un seul coup", "En doublant puis arrêtant", "Par relais opioïde")))
C(Carte("v70-077-02", "077-02", "prises-en-charge", "Benzodiazépines", "unique", 5,
    "Coma aux benzodiazépines pures : principal traitement ?",
    ["Assistance respiratoire"],
    ["Surveillance", "Flumazénil parfois"],
    "Prise en charge",
    "La prise en charge est symptomatique : libération des voies aériennes et ventilation si besoin.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Assistance respiratoire", "Hémodialyse", "Charbon répété", "Bicarbonates")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-077-03", "077-02", "complications", "Benzodiazépines", "unique", 5,
    "Sujet âgé plus agité après une benzodiazépine : quel effet ?",
    ["Effet paradoxal"],
    ["Désinhibition", "Juste après la prise"],
    "Complication",
    "Agitation, agressivité et désinhibition : arrêter le produit plutôt qu’augmenter la dose.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Effet paradoxal", "Syndrome sérotoninergique", "Syndrome malin", "Effet nocebo")))
C(Carte("v70-077-04", "077-03", "scores", "Benzodiazépines", "unique", 7,
    "Échelle d’attachement aux benzodiazépines : laquelle ?",
    ["ECAB"],
    ["Dix affirmations", "Seuil à 6"],
    "Évaluation",
    "Un score supérieur ou égal à 6 évoque une dépendance.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+ECAB", "AUDIT", "CAST", "Fagerström")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-077-05", "077-01", "mecanismes", "Benzodiazépines", "unique", 7,
    "Zolpidem : quelle prise détournée signale une addiction ?",
    ["Forte dose le jour"],
    ["Recherche d’euphorie", "Ordonnance sécurisée"],
    "Mécanisme",
    "Il exige une ordonnance sécurisée en France.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Forte dose le jour", "Dose unique le soir", "Prise à jeun", "Un demi-comprimé")))
C(Carte("v70-077-06", "077-09", "medicaments", "Benzodiazépines", "unique", 7,
    "Sevrage des benzodiazépines : quelle vitesse de baisse par palier ?",
    ["10 à 25 %"],
    ["Toutes les 1 à 2 semaines", "Ralentir en fin"],
    "Proportion",
    "Maintenir la dose si des signes réapparaissent.",
    ("HAS · Arrêt des benzodiazépines et médicaments apparentés : démarche du médecin traitant en ambulatoire (2015)", "https://www.has-sante.fr"), saisie=unique("+10 à 25 %", "50 à 75 %", "60 %", "100 %")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-077-07", "077-03", "signes", "Benzodiazépines", "unique", 7,
    "Pharmacodépendance : quel comportement de prescription alerte ?",
    ["Nomadisme médical"],
    ["Plusieurs prescripteurs", "Ordonnances perdues"],
    "Sémiologie",
    "Protocole de soins avec un seul médecin.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Nomadisme médical", "Observance parfaite", "Refus d’ordonnance", "Lecture de la notice")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-077-08", "077-01", "sante-publique", "Benzodiazépines", "unique", 7,
    "Benzodiazépines : après combien de temps la dépendance physique apparaît-elle ?",
    ["Quelques semaines"],
    ["D’où la limite réglementaire", "Même à dose usuelle"],
    "Santé publique",
    "Rebond d’anxiété à l’arrêt.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Quelques semaines", "Une seule prise", "5 ans", "10 ans")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-077-09", "077-06", "medicaments", "Benzodiazépines", "unique", 7,
    "Sujet âgé, prise depuis des années : quelle vitesse d’arrêt ?",
    ["Sur plusieurs semaines ou mois"],
    ["Baisse de 25 % par palier", "Risque de convulsions"],
    "Traitement",
    "Lettre au patient efficace.",
    ("ANSM · État des lieux de la consommation des benzodiazépines en France (2017)", "https://ansm.sante.fr"), saisie=unique("+Sur plusieurs semaines ou mois", "En 24 heures", "En 3 jours", "Jamais")))
C(Carte("v71-077-01", "077-08", "sante-publique", "Matériel stérile", "unique", 6,
    "Matériel d’injection vendu en pharmacie : quel nom porte la trousse ?",
    ["Stéribox"],
    ["Prix modique", "Prévention du VIH et du VHC"],
    "Trousse",
    "Elle contient seringues, eau, filtre, cupule et préservatif. Les CAARUD en distribuent gratuitement.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Stéribox", "Naloxone", "Prenoxad", "Diabox")))
C(Carte("v71-077-02", "077-08", "sante-publique", "Matériel stérile", "unique", 5,
    "Que contient la trousse vendue ou donnée aux personnes qui s’injectent des drogues ?",
    ["Stéribox"],
    ["Deux seringues, eau, filtres", "Prévention du VIH"],
    "Trousse",
    "Elle ne contient pas d’antidote. Les CAARUD en distribuent gratuitement.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Stéribox", "Naloxone", "Méthadone", "Kit de prélèvement")))
C(Carte("v71-077-03", "077-03", "sante-publique", "Somnifère et apéritif", "unique", 4,
    "Somnifère pris avec de l’alcool, sans dommage encore : quel usage ?",
    ["Usage à risque"],
    ["Conduite, machine, grossesse", "Rien n’est encore arrivé"],
    "Usage",
    "Le dommage possible suffit, même sans conséquence.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Usage à risque", "Usage thérapeutique", "Usage nocif", "Usage ponctuel")))
C(Carte("v71-077-04", "077-03", "sante-publique", "Plusieurs prescripteurs", "unique", 4,
    "Comment nomme-t-on le fait de cumuler les médecins pour un même produit ?",
    ["Nomadisme médical"],
    ["Ordonnances qui se chevauchent", "Repérable par l’Assurance maladie"],
    "Nom",
    "Il fait évoquer une dépendance ou un trafic.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Nomadisme médical", "Automédication", "Mauvaise observance", "Refus de soins")))
C(Carte("v71-077-05", "077-01", "prises-en-charge", "Éviter les convulsions", "unique", 1,
    "Bromazépam pris depuis des années : comment éviter les convulsions d’arrêt ?",
    ["Par paliers progressifs"],
    ["Sur plusieurs semaines à mois", "Rythme selon la tolérance"],
    "Méthode",
    "On réduit d’environ un quart à la fois, ou moins.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Par paliers progressifs", "Par arrêt brutal hospitalier", "Par relais aux neuroleptiques", "Par une cure de sommeil")))
C(Carte("v71-077-06", "077-04", "complications", "Le cerveau désinhibé", "unique", 1,
    "Boîte entière d’alprazolam par jour, stoppée net il y a deux jours : que redouter ?",
    ["Crise convulsive"],
    ["Demi-vie courte", "Décroissance lente"],
    "Complication",
    "Une décroissance lente la prévient.",
    ("HAS · Arrêt des benzodiazépines et médicaments apparentés : démarche du médecin traitant en ambulatoire (2015)", "https://www.has-sante.fr"), saisie=unique("+Crise convulsive", "Hémorragie digestive", "Coma hypothyroïdien", "Pancréatite")))
C(Carte("v71-077-07", "077-05", "complications", "Deux calmants, un silence", "unique", 1,
    "Diazépam avalé avec de la méthadone : quel accident mortel craindre ?",
    ["Dépression respiratoire"],
    ["Sédation additionnée", "Bradypnée"],
    "Accident",
    "Les effets sédatifs s’additionnent.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Dépression respiratoire", "Crise hypertensive", "Hépatite fulminante", "Insuffisance rénale")))
C(Carte("v71-077-08", "077-02", "maladies", "Endormi, mais pupilles et réflexes calmes", "unique", 1,
    "Quelle intoxication donne un coma calme, hypotonique, à ECG normal ?",
    ["Intoxication aux benzodiazépines"],
    ["Réflexes diminués", "Dépression respiratoire modérée"],
    "Intoxication",
    "Le pronostic est bon si la ventilation est assurée.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Intoxication aux benzodiazépines", "Intoxication à la cocaïne", "Intoxication aux tricycliques", "Intoxication au méthanol")))
C(Carte("v71-077-09", "077-02", "medicaments", "L’antidote qui fait convulser", "unique", 3,
    "Pourquoi rechercher des QRS larges avant d’injecter du flumazénil ?",
    ["Co-intoxication aux tricycliques"],
    ["Risque de convulsions", "Tachycardie et bouche sèche"],
    "Raison",
    "Le flumazénil lève l’effet protecteur contre les convulsions.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Co-intoxication aux tricycliques", "Allergie au soja", "Grossesse débutante", "Insuffisance surrénale")))
C(Carte("v71-077-10", "077-02", "prises-en-charge", "Attendre en sécurité", "unique", 1,
    "Traitement symptomatique, réveil spontané en heures : quelle prise en charge ?",
    ["Assistance respiratoire"],
    ["Traitement symptomatique", "Réveil spontané en heures"],
    "Traitement",
    "Le flumazénil n’est pas utilisé de façon systématique.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Assistance respiratoire", "Lavage gastrique", "Dialyse", "Diurèse forcée")))
C(Carte("v71-077-11", "077-02", "medicaments", "L’inverse du but recherché", "unique", 2,
    "Agressivité et excitation après du clorazépate chez un aîné : quel effet ?",
    ["Effet paradoxal"],
    ["Désinhibition", "Ne pas augmenter la dose"],
    "Effet",
    "Il faut arrêter le produit et non augmenter la dose.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Effet paradoxal", "Effet rebond", "Effet placebo", "Effet antabuse")))
C(Carte("v71-077-12", "077-07", "medicaments", "Elle s’accumule la nuit", "unique", 1,
    "Quelles benzodiazépines font le plus chuter après 75 ans ?",
    ["Demi-vie longue"],
    ["Accumulation", "Diazépam par exemple"],
    "Caractéristique",
    "Même les plus courtes augmentent le risque de chute et de confusion.",
    ("HAS · Arrêt des benzodiazépines et médicaments apparentés : démarche du médecin traitant en ambulatoire (2015)", "https://www.has-sante.fr"), saisie=unique("+Demi-vie longue", "Forme orodispersible", "Prix élevé", "Nom générique")))
C(Carte("v71-077-13", "077-08", "prises-en-charge", "Accepter celui qui consomme", "unique", 2,
    "Réduction des risques et des dommages : quelle exigence n’est pas posée ?",
    ["L’abstinence"],
    ["CAARUD", "Sans jugement"],
    "Exigence",
    "On informe aussi sur la surdose et on fournit du matériel stérile.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+L’abstinence", "Le respect d’autrui", "La récupération des seringues", "L’information")))
C(Carte("v71-077-14", "077-08", "prises-en-charge", "Une plaquette à la fois", "unique", 2,
    "Dépendance aux benzodiazépines : quelle modalité de délivrance réduit les risques ?",
    ["Délivrance fractionnée en pharmacie"],
    ["Sept jours", "Officine unique"],
    "Modalité",
    "Un seul prescripteur et une dose stabilisée complètent le cadre.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Délivrance fractionnée en pharmacie", "Délivrance de trois mois", "Délivrance sans ordonnance", "Délivrance par correspondance")))
C(Carte("v71-077-15", "077-08", "prises-en-charge", "Toujours la même quantité", "unique", 3,
    "Mésusage de benzodiazépines sans projet d’arrêt : que viser en premier ?",
    ["Stabiliser à une dose fixe"],
    ["Demi-vie longue", "Pas de pics"],
    "Objectif",
    "L’association à un opioïde fait remettre de la naloxone.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Stabiliser à une dose fixe", "Arrêter tout le jour même", "Doubler en cas d’angoisse", "Alterner trois molécules")))
C(Carte("v71-077-16", "077-09", "seuils", "Doucement, par marches", "unique", 6,
    "Diazépam pris depuis six ans : de combien réduire à chaque étape ?",
    ["10 à 25 %"],
    ["Une à deux semaines", "Rebond anxieux"],
    "Réduction",
    "Un arrêt brutal expose aux convulsions.",
    ("HAS · Arrêt des benzodiazépines et médicaments apparentés : démarche du médecin traitant en ambulatoire (2015)", "https://www.has-sante.fr"), saisie=unique("+10 à 25 %", "1 à 2 %", "40 à 50 %", "75 à 80 %")))
C(Carte("v71-077-17", "077-01", "sante-publique", "Pourquoi une ordonnance sécurisée", "unique", 7,
    "Quel usage du zolpidem a conduit à l’ordonnance sécurisée en 2017 ?",
    ["Forte dose le jour"],
    ["Effet stimulant paradoxal", "Nomadisme"],
    "Usage",
    "La recherche d’euphorie remplace celle du sommeil.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Forte dose le jour", "Demi-dose le soir", "Prise un soir sur trois", "Dose unique en avion")))
C(Carte("v71-077-18", "077-01", "seuils", "Le rebond guette vite", "unique", 7,
    "Somnifère quotidien : après combien de temps craindre un rebond à l’arrêt ?",
    ["Quelques semaines"],
    ["Tolérance", "Ordonnance de 28 jours"],
    "Délai",
    "D’où des durées de prescription courtes.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+Quelques semaines", "Quelques heures", "Quelques années", "Une dizaine d’années")))
C(Carte("v71-077-19", "077-03", "scores", "Six sur dix", "unique", 7,
    "Score d’au moins 6 sur 10 : quelle échelle signe la dépendance aux tranquillisants ?",
    ["ECAB"],
    ["Vrai ou faux", "Attachement cognitif"],
    "Échelle",
    "Elle mesure les croyances sur le médicament.",
    ("CUNEA · Référentiel d’addictologie, item 77 Addiction aux benzodiazépines et apparentés", "https://www.cunea.fr"), saisie=unique("+ECAB", "CAST", "FACE", "DETA")))
