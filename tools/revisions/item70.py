"""Item 70 · Troubles psychiques du sujet âgé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr")
HAS = ("HAS · Maladie d’Alzheimer et maladies apparentées : prise en charge des troubles du comportement perturbateurs (2009)", "https://www.has-sante.fr")

LOT = Lot(items=[70], theme={70: "psy"}, icone={70: "mind"}, etiquette={70: "Troubles psychiques du sujet âgé"})
C = LOT.cartes.append

C(Carte("psag-definition", "70-01", "maladies", "Troubles psychiatriques du sujet âgé", "sort", 2,
    "Trouble psychiatrique à début tardif ou vieilli ?",
    ["Schizophrénie débutée à 25 ans : vieilli"],
    ["Début tardif", "Vieillissement"],
    "Début",
    "Les troubles psychiatriques du sujet âgé (65 ans ou plus) comprennent les troubles débutés tôt et ayant vieilli (schizophrénie, trouble bipolaire, troubles anxieux chroniques) et les troubles à début tardif (dépression, trouble délirant tardif, troubles anxieux, addictions, notamment aux benzodiazépines et à l’alcool), ainsi que les symptômes psycho-comportementaux des troubles neurocognitifs. Un trouble psychiatrique à début tardif impose de rechercher une cause organique (neurologique, médicamenteuse, métabolique).",
    CNUP, saisie=tri("Début tardif", "Vieilli", a=["Dépression débutant à 75 ans", "Délire de persécution débutant à 80 ans"], b=["Schizophrénie débutée à 25 ans", "Trouble bipolaire depuis 30 ans"])))
C(Carte("psag-prevalence", "70-02", "sante-publique", "Prévalence des troubles psychiatriques", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie des troubles psychiques du sujet âgé ?",
    ["Taux de suicide le plus élevé chez l’homme âgé"],
    ["Dépression", "Mortalité"],
    "Suicide",
    "La dépression touche environ 10 à 15 % des sujets âgés vivant à domicile (davantage en EHPAD, jusqu’à 40 %) ; les troubles anxieux sont fréquents ; l’usage chronique de benzodiazépines concerne une large part des plus de 65 ans. Le taux de suicide le plus élevé s’observe chez les hommes de plus de 75 ans, avec des moyens très létaux et peu de tentatives préalables (ratio tentatives/décès bas). La dépression du sujet âgé est sous-diagnostiquée et sous-traitée.",
    CNUP, saisie=vrai_faux("V Le suicide est le plus fréquent chez l’homme âgé | Le suicide est le plus fréquent chez la femme jeune", "V La dépression est sous-diagnostiquée | La dépression est surdiagnostiquée", "F Les tentatives de suicide sont plus nombreuses que chez le jeune | Les tentatives de suicide sont moins nombreuses que chez le jeune", "F La dépression est rare en EHPAD | La dépression est fréquente en EHPAD")))
C(Carte("psag-scpd-prevalence", "70-03", "sante-publique", "Fréquence des symptômes psycho-comportementaux", "single", 3,
    "Proportion des patients déments présentant des symptômes psycho-comportementaux au cours de l’évolution ?",
    ["Plus de 80 %"],
    ["Apathie", "Évolution"],
    "Quasi constants",
    "Les symptômes psycho-comportementaux des démences (SPCD) surviennent chez plus de 80 % des patients au cours de l’évolution. Le plus fréquent est l’apathie, puis la dépression, l’anxiété, l’irritabilité, l’agitation, les troubles du sommeil, les idées délirantes et les hallucinations (fréquentes dans la maladie à corps de Lewy). Ils sont une cause majeure d’épuisement des aidants et d’entrée en institution.",
    HAS, saisie=unique("+Plus de 80 %", "Environ 10 %", "Environ 30 %", "Moins de 5 %")))
C(Carte("psag-specificites", "70-04", "etiologies", "Facteurs de risque et pronostic", "multi", 3,
    "Facteurs de risque spécifiques des troubles psychiatriques du sujet âgé ?",
    ["Isolement social"],
    ["Deuil", "Santé physique"],
    "Pertes",
    "Facteurs de risque spécifiques : pertes (veuvage, deuils, retraite, perte d’autonomie, entrée en institution), isolement social, comorbidités somatiques et douleurs chroniques, déficits sensoriels, polymédication, lésions vasculaires cérébrales (dépression vasculaire), troubles neurocognitifs débutants. Pronostic : rechutes et chronicisation plus fréquentes, risque suicidaire élevé, perte d’autonomie, surmortalité ; une dépression tardive peut précéder ou révéler un trouble neurocognitif.",
    CNUP, saisie=multiple("+Isolement social", "+Veuvage", "+Comorbidités somatiques", "+Déficits sensoriels", "Niveau d’études élevé", "Bonne audition")))
C(Carte("psag-semiologie", "70-05", "signes", "Sémiologie particulière chez le sujet âgé", "truefalse", 2,
    "Vrai ou faux sur la dépression du sujet âgé ?",
    ["Plaintes somatiques au premier plan"],
    ["Masquée", "Pseudo-démence"],
    "Atypique",
    "Spécificités sémiologiques : dépression souvent masquée par des plaintes somatiques (douleurs, fatigue, troubles digestifs), anxiété au premier plan, irritabilité, tristesse moins exprimée, plaintes mnésiques et troubles cognitifs (« pseudo-démence » dépressive, réversible avec le traitement), apathie, idées délirantes congruentes plus fréquentes (ruine, préjudice, incurabilité, syndrome de Cotard), refus alimentaire. Le vieillissement n’explique pas une tristesse persistante.",
    CNUP, saisie=vrai_faux("V Les plaintes somatiques peuvent masquer la dépression | Les plaintes somatiques excluent une dépression", "V Des troubles cognitifs dépressifs peuvent régresser | Les troubles cognitifs dépressifs sont irréversibles", "F La tristesse est au premier plan par définition | La tristesse peut manquer", "F La dépression est normale avec l’âge | La dépression n’est pas normale avec l’âge")))
C(Carte("psag-scpd", "70-06", "signes", "Symptômes psycho-comportementaux des démences", "sort", 2,
    "Symptôme psycho-comportemental productif ou déficitaire ?",
    ["Apathie : déficitaire"],
    ["Agitation", "Repli"],
    "Deux pôles",
    "Symptômes psycho-comportementaux des démences (inventaire neuropsychiatrique NPI) : productifs ou perturbateurs (agitation, agressivité, déambulation, cris, idées délirantes de préjudice ou de vol, hallucinations, désinhibition, troubles du sommeil, opposition) et déficitaires (apathie, repli, perte d’intérêt). Toujours rechercher un facteur déclenchant : douleur, fécalome, rétention urinaire, infection, iatrogénie, changement d’environnement, attitude inadaptée de l’entourage.",
    HAS, saisie=tri("Productif", "Déficitaire", a=["Agitation", "Déambulation", "Idées délirantes de vol"], b=["Apathie", "Repli sur soi", "Perte d’intérêt"])))
C(Carte("psag-differentiel", "70-07", "maladies", "Diagnostic différentiel et comorbide", "multi", 2,
    "Causes à éliminer devant un trouble psychique d’apparition récente chez le sujet âgé ?",
    ["Syndrome confusionnel"],
    ["Ordonnance", "Trouble neurocognitif"],
    "Organique",
    "Devant un trouble psychique récent du sujet âgé, éliminer : un syndrome confusionnel (début brutal, fluctuations, troubles de vigilance et d’attention, cause somatique à rechercher), une iatrogénie (anticholinergiques, corticoïdes, dopaminergiques, benzodiazépines, opioïdes), un trouble neurocognitif débutant (Alzheimer, corps de Lewy, dégénérescence frontotemporale), une lésion cérébrale (AVC, hématome sous-dural, tumeur), une cause endocrinienne ou métabolique (hypothyroïdie, hypercalcémie, hyponatrémie, carence en B12), un sevrage (alcool, benzodiazépines). Les comorbidités somatiques et psychiatriques sont la règle.",
    CNUP, saisie=multiple("+Syndrome confusionnel", "+Iatrogénie anticholinergique", "+Hématome sous-dural", "+Hyponatrémie", "Presbytie", "Arthrose du genou")))
C(Carte("psag-bilan", "70-08", "biologie", "Bilan spécifique du sujet âgé", "multi", 2,
    "Bilan d’un premier trouble psychiatrique après 65 ans ?",
    ["Imagerie cérébrale"],
    ["Cause endocrinienne", "Trouble neurocognitif débutant"],
    "Bilan",
    "Bilan : examen clinique complet (neurologique, recherche de douleur, de fécalome, de globe), évaluation cognitive (MMSE ou MoCA), évaluation de l’autonomie et de l’état nutritionnel, revue des médicaments, biologie (hémogramme, ionogramme avec natrémie et calcémie, glycémie, fonction rénale, bilan hépatique, TSH, vitamine B12 et folates, CRP), ECG (avant psychotrope, QT), imagerie cérébrale (IRM de préférence) en cas de premier épisode tardif, de symptômes atypiques ou de signes neurologiques. Évaluation gériatrique standardisée.",
    CNUP, saisie=multiple("+Imagerie cérébrale", "+TSH", "+Natrémie et calcémie", "+Évaluation cognitive", "Ponction lombaire", "Électromyogramme")))
C(Carte("psag-benzo", "70-09", "medicaments", "Anxiolytiques et hypnotiques chez le sujet âgé", "truefalse", 1,
    "Vrai ou faux sur les benzodiazépines chez le sujet âgé ?",
    ["Demi-vie courte, dose réduite, durée limitée"],
    ["Chutes", "Sevrage"],
    "Prudence",
    "Benzodiazépines et apparentés chez le sujet âgé : risques de chutes et fractures, sédation, troubles cognitifs et confusion, dépendance, dépression respiratoire. Si nécessaires : molécule à demi-vie courte sans métabolite actif (oxazépam, lorazépam), demi-dose, durée la plus courte possible (4 à 12 semaines au maximum), réévaluation, éviter les molécules à demi-vie longue (diazépam, bromazépam, prazépam). Privilégier les mesures non médicamenteuses (hygiène du sommeil, thérapie cognitivo-comportementale de l’insomnie). Arrêt progressif sur plusieurs semaines chez les usagers chroniques.",
    CNUP, saisie=vrai_faux("V L’oxazépam est préféré au diazépam", "V Les benzodiazépines favorisent les chutes | Les benzodiazépines réduisent les chutes", "F Le diazépam est le meilleur choix", "F L’arrêt chez un usager chronique doit être brutal | L’arrêt chez un usager chronique est progressif")))
C(Carte("psag-psychotropes", "70-10", "medicaments", "Psychotropes chez le sujet âgé", "multi", 2,
    "Règles de prescription des psychotropes chez le sujet âgé ?",
    ["Commencer à faible dose et augmenter lentement"],
    ["Anticholinergiques", "Hyponatrémie"],
    "Start low, go slow",
    "Psychotropes chez le sujet âgé : commencer à faible dose et augmenter lentement, durée suffisante (antidépresseurs efficaces mais d’action plus lente), surveillance de la tolérance. Antidépresseurs : ISRS en première intention (surveillance de la natrémie, hyponatrémie par SIADH, et du risque hémorragique), éviter les tricycliques (effets anticholinergiques, hypotension, troubles de conduction) ; électroconvulsivothérapie efficace et bien tolérée dans les dépressions sévères. Antipsychotiques : risque accru d’AVC et de mortalité chez le patient dément, faible dose, durée courte, réévaluation ; neuroleptiques contre-indiqués dans la maladie à corps de Lewy (sensibilité extrême). Lithium : surveillance rapprochée (fonction rénale, interactions).",
    CNUP, saisie=multiple("+Commencer à faible dose", "+Surveiller la natrémie sous ISRS", "+Éviter les tricycliques", "+Antipsychotique à faible dose et durée courte", "Neuroleptique classique dans la démence à corps de Lewy", "Doses d’adulte jeune d’emblée")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "psag-definition": "edn-070-01-v58",
    "psag-prevalence": "edn-070-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 16) ---
C(Carte("psag-r-spc1", "070-06", "signes", "SPCD : facteurs déclenchants", "multiple", 5,
    "Agitation d’un patient dément : facteurs déclenchants à rechercher ?",
    ["Rétention urinaire", "Fécalome", "Douleur", "Attitude inadaptée de l’entourage"],
    ["NPI", "Somatique"],
    "Symptômes psycho-comportementaux",
    "Symptômes psycho-comportementaux des démences (apathie, agitation, agressivité, hallucinations, troubles du sommeil), évalués par l’inventaire neuropsychiatrique NPI ; rechercher un facteur déclenchant : douleur, rétention urinaire, fécalome, infection, médicament, changement d’environnement, attitude inadaptée de l’entourage.",
    HAS, saisie=multiple("+Rétention urinaire", "+Fécalome", "+Douleur", "+Attitude inadaptée de l’entourage", "Âge", "Niveau d’études")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("psag-i-bzd1", "070-09", "medicaments", "Anxiolytiques chez le sujet âgé", "multiple", 3,
    "Sujet âgé : règles de prescription d’un anxiolytique ou hypnotique ?",
    ["Mesures non médicamenteuses d’abord", "Demi-vie courte sans métabolite actif", "Durée de 4 à 12 semaines au maximum"],
    ["Chute", "Accumulation"],
    "Règles",
    "Privilégier les mesures non médicamenteuses (thérapie cognitivo-comportementale de l’insomnie, hygiène du sommeil) ; si besoin, molécule à demi-vie courte sans métabolite actif (oxazépam, lorazépam), dose réduite, 4 à 12 semaines au maximum ; éviter les molécules à demi-vie longue ; prudence aussi avec les apparentés (Z-drugs) chez le sujet âgé.",
    HAS, saisie=multiple("+Mesures non médicamenteuses d’abord", "+Demi-vie courte sans métabolite actif", "+Durée de 4 à 12 semaines au maximum", "Demi-vie longue préférée", "Doses adultes d’emblée")))
C(Carte("psag-i-bzd2", "070-09", "medicaments", "Benzodiazépine adaptée au sujet âgé", "unique", 3,
    "Benzodiazépine préférée chez le sujet âgé ?",
    ["Oxazépam"],
    ["Métabolite", "Demi-vie"],
    "Choix",
    "Préférer une benzodiazépine à demi-vie courte sans métabolite actif (oxazépam) ; éviter diazépam, prazépam, bromazépam (demi-vie longue, accumulation, chutes).",
    HAS, saisie=unique("+Oxazépam", "Diazépam", "Prazépam", "Clorazépate")))
C(Carte("psag-i-sem1", "070-05", "signes", "Psychiatrie du sujet âgé : sémiologie", "truefalse", 4,
    "Dépression et délire du sujet âgé : vrai ou faux ?",
    ["Évaluer"],
    ["Pseudo-démence", "Cotard"],
    "Sémiologie",
    "Le vieillissement n’explique pas une tristesse persistante. Dépression du sujet âgé : plaintes somatiques, idées délirantes congruentes plus fréquentes (syndrome de Cotard), « pseudo-démence » dépressive avec troubles cognitifs réversibles avec le traitement.",
    CNUP, saisie=vrai_faux("V Pseudo-démence réversible avec le traitement | Pseudo-démence irréversible", "V Délire congruent plus fréquent | Délire congruent exceptionnel", "V Tristesse persistante anormale | Tristesse persistante liée à l’âge")))
C(Carte("psag-i-sem2", "070-05", "signes", "Syndrome de Cotard", "unique", 4,
    "Mélancolie du sujet âgé avec idées de négation d’organes : syndrome ?",
    ["Syndrome de Cotard"],
    ["Négation", "Délire"],
    "Délire",
    "Syndrome de Cotard : délire de négation (organes, corps, mort) et d’immortalité, au cours d’une mélancolie délirante, plus fréquent chez le sujet âgé ; urgence (risque suicidaire, refus alimentaire).",
    CNUP, saisie=unique("+Syndrome de Cotard", "Syndrome de Capgras", "Syndrome de Korsakoff", "Syndrome de Diogène")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("psag-l-dif1", "070-07", "signes", "Trouble psychique récent du sujet âgé", "multiple", 3,
    "Sujet âgé, trouble psychique récent : à rechercher ?",
    ["Cause somatique", "Confusion", "Trouble neurocognitif débutant"],
    ["Gériatrie", "Différentiel"],
    "Démarche",
    "Devant un trouble psychique récent du sujet âgé : cause somatique à rechercher (iatrogénie, métabolique, neurologique), confusion (début brutal, fluctuations, troubles de vigilance), trouble neurocognitif débutant (hallucinations visuelles : corps de Lewy).",
    CNUP, saisie=multiple("+Cause somatique", "+Confusion", "+Trouble neurocognitif débutant", "Trouble du neurodéveloppement", "Schizophrénie de début infantile")))
C(Carte("psag-l-dif2", "070-07", "signes", "Hallucinations visuelles du sujet âgé", "unique", 4,
    "Sujet âgé, hallucinations visuelles et fluctuations : diagnostic à évoquer ?",
    ["Maladie à corps de Lewy"],
    ["Gériatrie", "Différentiel"],
    "Diagnostic",
    "Hallucinations visuelles bien construites, fluctuations cognitives et syndrome parkinsonien évoquent une maladie à corps de Lewy (hypersensibilité aux neuroleptiques). Début brutal avec troubles de vigilance : confusion.",
    HAS, saisie=unique("+Maladie à corps de Lewy", "Maladie d’Alzheimer", "Trouble délirant persistant", "Trouble panique")))
C(Carte("psag-l-def1", "070-01", "maladies", "Troubles psychiatriques du sujet âgé", "truefalse", 3,
    "Psychiatrie du sujet âgé : vrai ou faux ?",
    ["Évaluer"],
    ["Gériatrie", "Benzodiazépines"],
    "Définition",
    "Les troubles psychiatriques du sujet âgé (≥ 65 ans) comprennent les troubles débutant tardivement, ceux ayant vieilli avec le patient (troubles anxieux chroniques, troubles bipolaires, schizophrénie), les addictions (notamment aux benzodiazépines et à l’alcool) ainsi que les symptômes psycho-comportementaux des troubles neurocognitifs ; une cause neurologique est à éliminer.",
    CNUP, saisie=vrai_faux("V Inclut les addictions aux benzodiazépines | Ignore les addictions", "V Seuil de 65 ans | Seuil de 85 ans", "V Inclut les troubles vieillis avec le patient | Inclut les troubles débutant après 65 ans, sans les autres")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("psag-a-bil1", "070-08", "biologie", "Bilan psychiatrique du sujet âgé", "multiple", 3,
    "Trouble psychiatrique du sujet âgé : bilan ?",
    ["Revue des médicaments", "Évaluation cognitive", "État nutritionnel"],
    ["Gériatrie", "Somatique"],
    "Bilan",
    "Bilan : examen clinique complet, recherche de douleur, évaluation de l’état nutritionnel, évaluation cognitive, revue des médicaments, biologie (ionogramme, calcémie, TSH, B12), imagerie cérébrale en cas de premier épisode tardif ; évaluation gériatrique standardisée.",
    HAS, saisie=multiple("+Revue des médicaments", "+Évaluation cognitive", "+État nutritionnel", "Électroencéphalogramme", "Ponction lombaire")))
C(Carte("psag-a-bil2", "070-08", "imagerie", "Premier épisode tardif", "unique", 3,
    "Premier épisode psychiatrique après 65 ans : examen à ajouter ?",
    ["Imagerie cérébrale"],
    ["Tardif", "Organique"],
    "Bilan",
    "Un premier épisode tardif impose de rechercher une cause organique : imagerie cérébrale (IRM), en plus du bilan biologique et de la revue des traitements.",
    HAS, saisie=unique("+Imagerie cérébrale", "Coronarographie", "Fibroscopie gastrique", "Scintigraphie osseuse")))
C(Carte("psag-a-bil3", "070-08", "biologie", "Biologie du sujet âgé", "multiple", 3,
    "Dépression tardive : biologie utile ?",
    ["Natrémie", "TSH", "Vitamine B12"],
    ["Cause", "Somatique"],
    "Biologie",
    "Biologie de base : NFS, ionogramme (hyponatrémie), calcémie, glycémie, TSH, vitamine B12 et folates, fonction rénale (adaptation des doses).",
    HAS, saisie=multiple("+Natrémie", "+TSH", "+Vitamine B12", "Troponine", "PSA")))
C(Carte("psag-a-psy1", "070-10", "medicaments", "Psychotropes chez le sujet âgé", "truefalse", 3,
    "Psychotropes chez le sujet âgé : vrai ou faux ?",
    ["Évaluer"],
    ["Lewy", "Sodium"],
    "Psychotropes",
    "ISRS en première intention, avec surveillance de l’hyponatrémie par SIADH et du risque hémorragique ; antidépresseurs efficaces mais d’action plus lente. L’électroconvulsivothérapie est bien tolérée dans les dépressions sévères. Neuroleptiques contre-indiqués dans la maladie à corps de Lewy.",
    HAS, saisie=vrai_faux("V ISRS en première intention | Tricycliques en première intention", "V Hyponatrémie à surveiller | Hypernatrémie à surveiller", "V Électroconvulsivothérapie bien tolérée | Électroconvulsivothérapie interdite après 75 ans")))
C(Carte("psag-a-psy2", "070-10", "medicaments", "Corps de Lewy", "unique", 3,
    "Maladie à corps de Lewy : psychotrope à éviter ?",
    ["Neuroleptiques"],
    ["Hallucinations", "Sensibilité"],
    "Contre-indication",
    "Dans la maladie à corps de Lewy, l’hypersensibilité aux neuroleptiques (syndrome parkinsonien sévère, syndrome malin) les contre-indique.",
    HAS, saisie=unique("+Neuroleptiques", "ISRS", "Inhibiteurs de cholinestérase", "Mélatonine")))
C(Carte("psag-a-ev1", "070-04", "complications", "Spécificités chez le sujet âgé", "truefalse", 3,
    "Troubles psychiatriques du sujet âgé : vrai ou faux ?",
    ["Évaluer"],
    ["Vasculaire", "Autonomie"],
    "Évolution",
    "Facteurs spécifiques : lésions vasculaires cérébrales, troubles neurocognitifs débutants, deuils, perte d’autonomie, isolement. Une dépression tardive peut précéder une maladie neurodégénérative. Le risque suicidaire est élevé, surtout chez l’homme âgé.",
    HAS, saisie=vrai_faux("V Risque suicidaire élevé | Risque suicidaire faible", "V Dépression tardive parfois prodromique | Dépression tardive sans lien cognitif", "V Lésions vasculaires favorisantes | Lésions vasculaires protectrices")))
C(Carte("psag-a-ev2", "070-04", "etiologies", "Dépression tardive", "multiple", 3,
    "Dépression du sujet âgé : facteurs de risque spécifiques ?",
    ["Lésions vasculaires cérébrales", "Perte d’autonomie", "Troubles neurocognitifs débutants"],
    ["Tardive", "Vieillissement"],
    "Facteurs",
    "Facteurs spécifiques : lésions vasculaires cérébrales (dépression vasculaire), troubles neurocognitifs débutants, perte d’autonomie, deuils, isolement, douleurs chroniques.",
    HAS, saisie=multiple("+Lésions vasculaires cérébrales", "+Perte d’autonomie", "+Troubles neurocognitifs débutants", "Activité bénévole", "Vie en couple")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("psag-c-spc1", "070-03", "sante-publique", "Symptômes psycho-comportementaux", "truefalse", 3,
    "Symptômes psycho-comportementaux des démences : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aidants", "Démence"],
    "Épidémiologie",
    "Très fréquents au cours des démences : le plus fréquent est l’apathie, puis la dépression, l’anxiété, les troubles du sommeil ; hallucinations fréquentes dans la maladie à corps de Lewy ; cause majeure d’épuisement des aidants et d’institutionnalisation.",
    CNUP, saisie=vrai_faux("V Apathie la plus fréquente | Agressivité la plus fréquente", "V Hallucinations fréquentes dans la démence à corps de Lewy | Hallucinations rares dans la démence à corps de Lewy", "V Épuisement des aidants | Soulagement des aidants")))
C(Carte("psag-c-spc2", "070-03", "signes", "SPCD le plus fréquent", "unique", 2,
    "Démence : symptôme psycho-comportemental le plus fréquent ?",
    ["Apathie"],
    ["Démence", "Comportement"],
    "Fréquence",
    "L’apathie est le plus fréquent des symptômes psycho-comportementaux des démences, puis la dépression et l’anxiété.",
    CNUP, saisie=unique("+Apathie", "Agressivité physique", "Désinhibition sexuelle", "Hallucinations")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("psag-x2-spc1", "070-06", "signes", "Symptômes psycho-comportementaux des démences", "truefalse", 2,
    "Démence avec troubles du comportement, évaluation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Démence", "Comportement"],
    "Déclencheur",
    "Symptômes psycho-comportementaux : apathie, agitation, agressivité, idées délirantes, hallucinations, troubles du sommeil, déambulation ; évalués par l’inventaire neuropsychiatrique (NPI). Rechercher un facteur déclenchant : douleur, infection, iatrogénie, changement d’environnement.",
    HAS, saisie=vrai_faux("V Évaluation par le NPI | Évaluation par le MMSE", "V Rechercher un facteur déclenchant | Facteur déclenchant non recherché", "V Changement d’environnement déclencheur | Changement d’environnement protecteur")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("psag-e3-ddx1", "070-07", "maladies", "Sujet âgé : trouble psychique récent", "multiple", 2,
    "Sujet âgé, trouble psychique récent : causes à éliminer ?",
    ["Syndrome confusionnel", "Hématome sous-dural", "Iatrogénie anticholinergique"],
    ["Sujet âgé", "Psychiatrie"],
    "Causes",
    "Trouble psychique d’apparition récente chez le sujet âgé : éliminer un syndrome confusionnel (cause somatique : infection, rétention, fécalome, déshydratation, hyponatrémie, iatrogénie anticholinergique), une démence débutante (corps de Lewy : hallucinations visuelles et fluctuations ; DFT : troubles du comportement), une lésion cérébrale (tumeur, hématome sous-dural).",
    CNUP, saisie=multiple("+Syndrome confusionnel", "+Hématome sous-dural", "+Iatrogénie anticholinergique", "Schizophrénie à début tardif d’emblée", "Cataracte")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("psag-k3-scpd1", "070-06", "signes", "Symptômes psycho-comportementaux des démences", "multiple", 2,
    "Démence : symptômes psycho-comportementaux ?",
    ["Idées délirantes de préjudice", "Apathie", "Troubles du sommeil"],
    ["Démence", "Comportement"],
    "SPCD",
    "Symptômes psycho-comportementaux des démences, évalués par l’inventaire neuropsychiatrique NPI : apathie (le plus fréquent), dépression, anxiété, idées délirantes de préjudice, hallucinations, agitation et agressivité (perturbateurs), désinhibition, troubles du sommeil ; facteurs déclenchants : douleur, iatrogénie, attitude inadaptée de l’entourage.",
    HAS, saisie=multiple("+Idées délirantes de préjudice", "+Apathie", "+Troubles du sommeil", "Hyperthermie maligne", "Crises convulsives")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("psag-u3-dep1", "070-02", "sante-publique", "Sujet âgé : dépression", "unique", 2,
    "Dépression du sujet âgé : particularité épidémiologique ?",
    ["Fréquente et sous-diagnostiquée"],
    ["Âge", "Humeur"],
    "Épidémiologie",
    "Troubles psychiatriques du sujet âgé : dépression fréquente (≈ 15 % de symptômes dépressifs en population âgée) et sous-diagnostiquée ; taux de suicide le plus élevé chez l’homme âgé ; troubles anxieux fréquents ; consommation élevée de benzodiazépines.",
    CNUP, saisie=unique("+Fréquente et sous-diagnostiquée", "Exceptionnelle après 75 ans", "Toujours liée à une démence", "Moins suicidogène qu’à 30 ans chez l’homme")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-070-01", "070-05", "sante-publique", "Sujet âgé", "unique", 7,
    "Dépression du sujet âgé : quelle échelle utiliser ?",
    ["GDS"],
    ["15 ou 30 items", "Seuil : 5 sur 15"],
    "Évaluation",
    "Cornell si démence.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+GDS", "MMSE", "NPI", "Norton")))
C(Carte("v70-070-02", "070-06", "medicaments", "Sujet âgé", "unique", 7,
    "Démence agitée : quel neuroleptique a l’AMM, en cure courte ?",
    ["Rispéridone"],
    ["Agressivité persistante", "Risque d’AVC"],
    "Traitement",
    "Six semaines au plus.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : prise en charge des troubles du comportement perturbateurs (2009)", "https://www.has-sante.fr"), saisie=unique("+Rispéridone", "Halopéridol au long cours", "Clozapine", "Lévomépromazine")))
C(Carte("v70-070-03", "070-09", "complications", "Sujet âgé", "unique", 7,
    "Benzodiazépine du sujet âgé : quel accident surveiller ?",
    ["Chute"],
    ["Confusion", "Demi-vie courte"],
    "Complication",
    "Fracture du fémur.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : prise en charge des troubles du comportement perturbateurs (2009)", "https://www.has-sante.fr"), saisie=unique("+Chute", "Embolie", "Hémorragie", "Cirrhose")))
C(Carte("v71-070-01", "070-10", "complications", "Antipsychotique et démence", "unique", 6,
    "Antipsychotique chez un patient dément : quel risque vasculaire augmente ?",
    ["AVC"],
    ["Mortalité accrue", "Six semaines au plus"],
    "Sécurité",
    "AVC et mortalité augmentent : réserver aux troubles sévères, après échec des mesures non médicamenteuses, à petite dose et pour une durée courte.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : prise en charge des troubles du comportement perturbateurs (2009)", "https://www.has-sante.fr"), saisie=unique("+AVC", "Infarctus mésentérique", "Anévrisme aortique", "Artérite des membres")))
C(Carte("v71-070-02", "070-10", "medicaments", "Antidépresseurs et anticholinergiques", "unique", 5,
    "Dépression du sujet âgé : quelle classe d’antidépresseurs éviter en première intention ?",
    ["Tricycliques"],
    ["Effet anticholinergique", "Confusion"],
    "Choix",
    "Confusion, rétention urinaire, hypotension, troubles conductifs : préférer un ISRS, en surveillant la natrémie.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : prise en charge des troubles du comportement perturbateurs (2009)", "https://www.has-sante.fr"), saisie=unique("+Tricycliques", "ISRS", "IRSN", "Alpha-2-bloquants")))
C(Carte("v71-070-03", "070-05", "signes", "Syndrome de Diogène", "unique", 6,
    "Sujet âgé, logement insalubre, accumulation, refus d’aide : quel syndrome ?",
    ["Syndrome de Diogène"],
    ["Négligence extrême", "Absence de honte"],
    "Syndrome",
    "Chercher une démence frontotemporale, une psychose, un trouble de personnalité ; intervention médicosociale progressive.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome de Diogène", "Syndrome de Cotard", "Syndrome de Capgras", "Syndrome de glissement")))
C(Carte("v71-070-04", "070-05", "signes", "Syndrome de glissement", "unique", 6,
    "Sujet âgé qui refuse de manger et de bouger après une maladie aiguë : quel tableau ?",
    ["Syndrome de glissement"],
    ["Désir de mort", "Quelques jours"],
    "Syndrome",
    "Détérioration rapide après un intervalle libre : anorexie, repli, déshydratation. À traiter comme une dépression mélancolique, après recherche d’une cause organique.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome de glissement", "Syndrome de Diogène", "Démence débutante", "Syndrome de Charles Bonnet")))
C(Carte("v71-070-05", "070-05", "maladies", "Dépression tardive", "unique", 7,
    "Dépression résistante et mélancolique du sujet âgé : quel traitement est très efficace ?",
    ["Électroconvulsivothérapie"],
    ["Refus alimentaire", "Sous anesthésie générale"],
    "Traitement",
    "L’âge n’est pas une contre-indication. Elle est proposée en première ligne si le pronostic vital est en jeu.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+Électroconvulsivothérapie", "Luminothérapie seule", "Benzodiazépines", "Phytothérapie")))
C(Carte("v71-070-06", "070-05", "maladies", "Déjà mort, dit-il", "unique", 2,
    "« Je n’ai plus d’intestins, je suis déjà mort » : quel tableau mélancolique ?",
    ["Syndrome de Cotard"],
    ["Idées d’immortalité douloureuse", "Risque suicidaire majeur"],
    "Tableau",
    "Il impose une hospitalisation.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome de Cotard", "Syndrome de Diogène", "Syndrome de Capgras", "Syndrome d’Ekbom")))
C(Carte("v71-070-07", "070-05", "maladies", "Derrière la porte", "unique", 2,
    "Appartement encombré jusqu’au plafond, aucune demande d’aide : quel tableau ?",
    ["Syndrome de Diogène"],
    ["Négligence corporelle extrême", "Signalé par les voisins"],
    "Tableau",
    "Il faut chercher une démence frontale ou un trouble psychotique.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome de Diogène", "Syndrome de Cotard", "Syndrome de Korsakoff", "Syndrome de Münchhausen")))
C(Carte("v71-070-08", "070-05", "maladies", "Tourné vers le mur", "unique", 2,
    "Renoncement à vivre après une infection guérie : quel tableau gériatrique ?",
    ["Syndrome de glissement"],
    ["Intervalle libre de quelques jours", "Adipsie, anorexie, clinophilie"],
    "Tableau",
    "Une dépression traitable doit toujours être recherchée.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome de glissement", "Syndrome parkinsonien", "Syndrome confusionnel", "Syndrome de Cotard")))
C(Carte("v71-070-09", "070-05", "prises-en-charge", "Sous anesthésie, plusieurs séances", "unique", 2,
    "Mélancolie stuporeuse du grand âge : quel traitement agit le plus vite ?",
    ["Électroconvulsivothérapie"],
    ["Anesthésie brève et curarisation", "6 à 12 séances"],
    "Traitement",
    "L’âge n’est pas une contre-indication.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+Électroconvulsivothérapie", "Psychanalyse", "Luminothérapie", "Lithium seul")))
C(Carte("v71-070-10", "070-09", "complications", "Le lever de trois heures", "unique", 7,
    "Quel accident explique les fractures du col sous somnifère ?",
    ["Chute"],
    ["Sujet âgé", "Lever nocturne"],
    "Accident",
    "Le risque est maximal les premiers jours du traitement.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : prise en charge des troubles du comportement perturbateurs (2009)", "https://www.has-sante.fr"), saisie=unique("+Chute", "Fausse route", "Brûlure", "Noyade")))
C(Carte("v71-070-11", "070-06", "medicaments", "Un quart de milligramme", "unique", 7,
    "Alzheimer agressif : quelle molécule débuter à 0,25 mg deux fois par jour ?",
    ["Rispéridone"],
    ["Six semaines au plus", "Risque d’AVC"],
    "Molécule",
    "On la réserve à l’échec des mesures non médicamenteuses.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : prise en charge des troubles du comportement perturbateurs (2009)", "https://www.has-sante.fr"), saisie=unique("+Rispéridone", "Halopéridol", "Clozapine", "Lévomépromazine")))
C(Carte("v71-070-12", "070-01", "signes", "Triste pour la première fois", "unique", 3,
    "Quel trouble psychiatrique est à début tardif, et non simplement vieilli ?",
    ["Dépression débutant à 75 ans"],
    ["Plaintes somatiques", "Risque suicidaire élevé"],
    "Trouble",
    "Une schizophrénie débutée à 25 ans est dite vieillie, pas tardive.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 70 Troubles psychiques du sujet âgé", "https://www.asso-aesp.fr"), saisie=unique("+Dépression débutant à 75 ans", "Schizophrénie débutée à 25 ans", "Trouble bipolaire depuis 30 ans", "TDAH de l’enfance")))
