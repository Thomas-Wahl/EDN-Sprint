"""Item 158 · Sepsis et choc septique de l’enfant et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

SSC = ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y")
SEP3 = ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287")
PF = ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr")
PILLY = ("CMIT · E. Pilly, sepsis", "https://www.infectiologie.com")

LOT = Lot(items=[158], theme={158: "infectio"}, icone={158: "microbe"}, etiquette={158: "Sepsis et choc septique"})
C = LOT.cartes.append

C(Carte("sep3-def", "158-01", "maladies", "Sepsis", "sort", 3,
    "Range chaque critère : sepsis ou choc septique ?",
    ["Sepsis : infection + défaillance d’organe ; choc : vasopresseurs et lactates > 2"],
    ["Consensus 2016", "SOFA ≥ 2"],
    "Sepsis-3",
    "Sepsis : dysfonction d’organe (hausse du SOFA ≥ 2) due à une réponse dérégulée à l’infection ; choc septique : vasopresseurs pour PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré le remplissage.",
    SEP3, saisie=tri("Sepsis", "Choc septique", a=["Infection avec hausse du SOFA ≥ 2", "Confusion et polypnée sur pneumonie"],
                     b=["Noradrénaline nécessaire malgré le remplissage", "Lactates > 2 mmol/L après remplissage"])))
C(Carte("sep3-qsofa", "158-03", "scores", "qSOFA", "multi", 2,
    "Critères du qSOFA, score de repérage au lit ?",
    ["FR ≥ 22, PAS ≤ 100 mmHg, confusion"],
    ["Deux critères sur trois", "Hors réanimation"],
    "Trois critères",
    "Le qSOFA (FR ≥ 22/min, PAS ≤ 100 mmHg, altération de la conscience) repère, s’il est ≥ 2, un patient infecté à risque de mauvaise évolution.",
    SEP3, saisie=multiple("+Fréquence respiratoire ≥ 22/min", "+PAS ≤ 100 mmHg", "+Altération de la conscience", "Fièvre > 39 °C", "Leucocytes > 12 G/L")))
C(Carte("sep3-risque", "158-02", "etiologies", "Terrains à risque de sepsis", "multi", 2,
    "Terrains à risque de sepsis grave ?",
    ["Âges extrêmes, immunodépression, asplénie, neutropénie, diabète, cirrhose, dispositifs invasifs"],
    ["Seuil de vigilance bas", "Signes atténués"],
    "Terrain",
    "Âges extrêmes, immunodépression (chimiothérapie, corticoïdes, VIH), asplénie, neutropénie, diabète, cirrhose, alcoolisme, insuffisance rénale, cathéters et dispositifs invasifs.",
    SSC, saisie=multiple("+Splénectomie", "+Neutropénie post-chimiothérapie", "+Cirrhose", "Hypothyroïdie traitée", "Hypertension isolée", "Migraine")))
C(Carte("sep3-asplenie", "158-02", "germes", "Germe de l’asplénique", "recall", 3,
    "Germe responsable des infections fulminantes chez le splénectomisé ?",
    ["Pneumocoque", "Streptococcus pneumoniae"],
    ["Bactéries encapsulées", "Vaccination", "Antibioprophylaxie"],
    "Encapsulé",
    "L’asplénique est exposé aux infections fulminantes à bactéries encapsulées (pneumocoque surtout, méningocoque, Haemophilus) : vaccinations et éducation.",
    PILLY))
C(Carte("sep3-signes", "158-03", "signes", "Signes de choc", "multi", 2,
    "Signes cliniques d’hypoperfusion d’un choc septique ?",
    ["Marbrures, TRC allongé, oligurie, confusion, hypotension, tachycardie"],
    ["Peau, rein, cerveau", "Lactates"],
    "Hypoperfusion",
    "Marbrures, temps de recoloration > 3 s, extrémités froides, oligurie, confusion, hypotension, tachycardie et polypnée traduisent l’hypoperfusion.",
    SSC, saisie=multiple("+Marbrures", "+Temps de recoloration allongé", "Polyurie", "+Confusion", "Bradycardie", "Hypertension")))
C(Carte("sep3-enfant", "158-03", "signes", "Choc septique de l’enfant", "truefalse", 3,
    "Choc septique de l’enfant : vrai ou faux ?",
    ["Tachycardie et TRC allongé précèdent l’hypotension, tardive"],
    ["Compensation prolongée", "Bolus 10-20 mL/kg"],
    "Hypotension tardive",
    "Chez l’enfant, la tachycardie, le temps de recoloration allongé et les troubles de conscience précèdent l’hypotension, qui est tardive et de mauvais pronostic.",
    SSC, saisie=vrai_faux("V L’hypotension est un signe tardif | L’hypotension est un signe précoce", "V Un TRC > 3 secondes est un signe précoce | Un TRC > 3 secondes est un signe tardif", "F La pression artérielle est le meilleur signe précoce | La pression artérielle est un signe tardif",
                          "V Les bolus de remplissage sont de 10 à 20 mL/kg | Les bolus de remplissage sont de 60 mL/kg chacun")))
C(Carte("sep3-pf", "158-04", "maladies", "Purpura fulminans", "diagnosis", 1,
    "Fièvre et purpura extensif avec au moins une tache nécrotique > 3 mm ?",
    ["Purpura fulminans", "Purpura fulminans méningococcique"],
    ["Ne s’efface pas à la vitropression", "Méningocoque", "Urgence absolue"],
    "Purpura nécrotique",
    "Tout purpura fébrile avec au moins un élément nécrotique ou ecchymotique > 3 mm est un purpura fulminans jusqu’à preuve du contraire.",
    PF, precisions=[P("Test du verre : le purpura s’efface-t-il ?", saisie=unique("+Non", "Oui"))]))
C(Carte("sep3-pf-cause", "158-12", "germes", "Causes du purpura fulminans", "recall", 2,
    "Germe principal du purpura fulminans ?",
    ["Méningocoque", "Neisseria meningitidis"],
    ["Pneumocoque chez l’asplénique", "Déclaration obligatoire", "Chimioprophylaxie des contacts"],
    "Diplocoque",
    "Le méningocoque cause la grande majorité des purpuras fulminans ; le pneumocoque chez l’asplénique ; déclaration obligatoire et prophylaxie des contacts.",
    PF, precisions=[P("Antibiotique de la chimioprophylaxie des contacts ?", ["Rifampicine", "Ciprofloxacine"])]))
C(Carte("sep3-pf-tt", "158-13", "medicaments", "C3G du purpura fulminans", "treatment", 1,
    "Antibiotique à injecter immédiatement devant un purpura fulminans, au domicile ?",
    ["Ceftriaxone", "C3G", "Céfotaxime"],
    ["IV, sinon IM", "Avant tout examen", "Puis appel du 15"],
    "Sans délai",
    "Purpura fulminans : ceftriaxone 1 g chez l’adulte (50 mg/kg chez l’enfant) IV ou IM immédiatement, puis transfert médicalisé ; sinon amoxicilline.",
    PF, saisie=None, precisions=[P("Dose de ceftriaxone chez l’enfant ?", saisie=unique("+50 mg/kg", "5 mg/kg", "200 mg/kg"))]))
C(Carte("sep3-pf-ordre", "158-13", "prises-en-charge", "Conduite devant un purpura fulminans", "order", 2,
    "Ordonne la conduite devant un purpura fulminans au cabinet",
    ["C3G, appel du 15, remplissage, transfert en réanimation"],
    ["Ne pas attendre", "Pas de ponction lombaire"],
    "Urgence",
    "Injection immédiate de C3G, appel du SAMU, remplissage, transfert en réanimation ; pas de ponction lombaire en phase de choc.",
    PF, saisie=ordre("Injecter une C3G", "Appeler le SAMU", "Débuter le remplissage", "Transférer en réanimation")))
C(Carte("sep3-site", "158-05", "signes", "Recherche de la porte d’entrée", "match", 3,
    "Associe chaque signe à son site infectieux probable",
    ["Appariement signes et site infectieux"],
    ["Examen complet", "Imagerie ciblée"],
    "Porte d’entrée",
    "Le foyer se cherche par l’examen : poumons, urines, abdomen, peau, cathéters, méninges, valves.",
    PILLY, saisie=appariement(("Toux et crépitants", "Pulmonaire"), ("Douleur lombaire et brûlures mictionnelles", "Urinaire"),
                              ("Ictère fébrile avec douleur de l’hypocondre droit", "Biliaire"), ("Érythème autour du point de ponction", "Cathéter"))))
C(Carte("sep3-lactate", "158-06", "biologie", "Lactatémie", "exam", 2,
    "Dosage qui évalue l’hypoperfusion et guide la réanimation du choc septique ?",
    ["Lactates", "Lactatémie", "Lactate"],
    ["> 2 mmol/L : critère de choc", "> 4 mmol/L : grave", "À recontrôler"],
    "Perfusion",
    "La lactatémie (> 2 mmol/L) témoigne de l’hypoperfusion ; sa décroissance guide le remplissage.",
    SSC, precisions=[P("Seuil de lactates du choc septique ?", saisie=unique("+2 mmol/L", "4 mmol/L", "1 mmol/L"))]))
C(Carte("sep3-diag-choc", "158-06", "seuils", "PAM cible", "range", 2,
    "Pression artérielle moyenne cible initiale du choc septique ?",
    ["65 mmHg"],
    ["Noradrénaline", "Remplissage préalable", "Plus si HTA chronique"],
    "PAM",
    "La cible initiale est une PAM ≥ 65 mmHg, obtenue par remplissage puis noradrénaline.",
    SSC, saisie=curseur("PAM", 65, 40, 100, 5, "mmHg")))
C(Carte("sep3-hemoc", "158-07", "biologie", "Hémocultures", "exam", 1,
    "Prélèvements à faire avant la première dose d’antibiotique d’un sepsis ?",
    ["Hémocultures", "Deux paires d’hémocultures"],
    ["Ne pas retarder l’antibiothérapie", "Prélèvements du site", "Une ponction, plusieurs flacons"],
    "Avant antibiotiques",
    "Au moins deux paires d’hémocultures (40-60 mL) et les prélèvements du site présumé avant les antibiotiques, sans retarder ceux-ci au-delà d’une heure en cas de choc.",
    SSC))
C(Carte("sep3-prel-site", "158-08", "biologie", "Prélèvements selon le site", "match", 4,
    "Associe chaque site au prélèvement microbiologique adapté",
    ["Appariement site et prélèvement"],
    ["Selon la suspicion", "Avant antibiotiques si possible"],
    "Prélèvements",
    "Urinaire : ECBU ; pulmonaire : ECBC, antigénuries ; méningé : ponction lombaire ; cutané nécrosant : prélèvements peropératoires ; cathéter : hémocultures différentielles.",
    PILLY, saisie=appariement(("Pyélonéphrite", "ECBU"), ("Pneumonie grave", "Antigénuries légionelle et pneumocoque"), ("Méningite", "Ponction lombaire"),
                              ("Cathéter central suspect", "Hémocultures différentielles"))))
C(Carte("sep3-complic", "158-09", "biologie", "Bilan des défaillances", "multi", 3,
    "Examens qui recherchent les défaillances d’organe du choc septique ?",
    ["Lactates, gaz du sang, créatinine, bilirubine, plaquettes, TP, fibrinogène"],
    ["Score SOFA", "CIVD"],
    "Défaillances",
    "Lactates, gaz du sang, créatinine, bilirubine, plaquettes, TP, fibrinogène (CIVD), troponine ; ils composent le SOFA.",
    SSC, saisie=multiple("+Créatinine", "+Plaquettes", "+Bilirubine", "Lipasémie", "Ferritine", "TSH")))
C(Carte("sep3-pct", "158-10", "biologie", "CRP et procalcitonine", "truefalse", 3,
    "CRP et procalcitonine dans le sepsis : vrai ou faux ?",
    ["Aucune ne retarde l’antibiothérapie ; la PCT aide à raccourcir le traitement"],
    ["Ni sensibles ni spécifiques", "Cinétique"],
    "Biomarqueurs",
    "CRP et PCT ne doivent jamais retarder l’antibiothérapie d’un sepsis ; la PCT aide à décider l’arrêt des antibiotiques en réanimation.",
    SSC, saisie=vrai_faux("F Une PCT normale permet de ne pas traiter un choc septique | Une PCT normale ne dispense pas de traiter un choc septique", "V La PCT peut guider l’arrêt de l’antibiothérapie | La PCT ne guide pas l’arrêt de l’antibiothérapie",
                          "F La CRP est spécifique d’une infection bactérienne | La CRP n’est pas spécifique d’une infection bactérienne", "V L’antibiothérapie ne doit pas attendre leurs résultats | L’antibiothérapie attend leurs résultats")))
C(Carte("sep3-causes", "158-11", "etiologies", "Foyers infectieux du sepsis", "recall", 3,
    "Premier foyer infectieux responsable de choc septique chez l’adulte ?",
    ["Pulmonaire", "Pneumonie", "Poumon"],
    ["Puis abdominal et urinaire", "Enfant : méningocoque, pneumocoque", "Peau"],
    "Fréquence",
    "Chez l’adulte : pulmonaire, puis abdominal, urinaire, cutané ; chez l’enfant : méningocoque, pneumocoque, streptocoque A, et infections néonatales (streptocoque B, E. coli).",
    SSC))
C(Carte("sep3-bundle", "158-14", "prises-en-charge", "Prise en charge de la première heure", "order", 2,
    "Ordonne les mesures de la première heure d’un choc septique",
    ["Lactates, hémocultures, antibiotiques, remplissage, noradrénaline"],
    ["Bundle de la première heure", "Simultanées en pratique"],
    "Première heure",
    "Première heure : lactates, hémocultures, antibiothérapie probabiliste large, remplissage par cristalloïdes 30 mL/kg, noradrénaline si PAM < 65 mmHg.",
    SSC, saisie=ordre("Doser les lactates", "Prélever les hémocultures", "Administrer les antibiotiques", "Remplir par cristalloïdes", "Débuter la noradrénaline si besoin")))
C(Carte("sep3-remplissage", "158-14", "seuils", "Volume de remplissage initial", "range", 3,
    "Volume de cristalloïdes recommandé dans les 3 premières heures du choc septique de l’adulte ?",
    ["30 mL/kg"],
    ["Cristalloïdes balancés", "Réévaluer la réponse", "Pas d’hydroxyéthylamidon"],
    "Remplissage",
    "Remplissage initial de 30 mL/kg de cristalloïdes dans les 3 premières heures, réévalué selon la réponse hémodynamique ; noradrénaline si hypotension persistante.",
    SSC, saisie=curseur("Volume", 30, 10, 60, 5, "mL/kg")))
C(Carte("sep3-nad", "158-14", "medicaments", "Noradrénaline", "treatment", 2,
    "Vasopresseur de première intention du choc septique ?",
    ["Noradrénaline", "Norépinéphrine"],
    ["Après ou pendant le remplissage", "Voie veineuse centrale idéalement", "Hydrocortisone si doses élevées"],
    "Vasopresseur",
    "La noradrénaline est le vasopresseur de référence ; l’hydrocortisone s’ajoute si le choc nécessite des doses croissantes.",
    SSC))
C(Carte("sep3-atb-delai", "158-15", "seuils", "Délai de l’antibiothérapie", "range", 2,
    "Délai maximal d’administration des antibiotiques dans un choc septique ?",
    ["1 heure", "Une heure"],
    ["Probabiliste", "Large spectre", "Chaque heure compte"],
    "Délai",
    "L’antibiothérapie probabiliste est administrée dans l’heure en cas de choc septique ; chaque heure de retard augmente la mortalité.",
    SSC, saisie=curseur("Délai", 1, 1, 6, 1, "heure(s)")))
C(Carte("sep3-atb-choix", "158-15", "medicaments", "Antibiothérapie probabiliste", "match", 3,
    "Associe chaque sepsis communautaire à son antibiothérapie probabiliste",
    ["Appariement foyer et antibiothérapie"],
    ["Bactéricide, IV", "Adapter secondairement"],
    "Probabiliste",
    "Pneumonie grave : C3G + macrolide ; pyélonéphrite grave : C3G + amikacine ; péritonite communautaire : C3G + métronidazole ; purpura : C3G.",
    PILLY, saisie=appariement(("Pneumonie communautaire grave", "C3G et spiramycine"), ("Pyélonéphrite avec choc", "C3G et amikacine"),
                              ("Péritonite communautaire", "C3G et métronidazole"))))
C(Carte("sep3-source", "158-16", "prises-en-charge", "Contrôle de la source", "multi", 3,
    "Gestes de contrôle de la source infectieuse ?",
    ["Drainage d’abcès, dérivation urinaire, ablation de cathéter, chirurgie de nécrose"],
    ["Le plus tôt possible", "Antibiotiques seuls insuffisants"],
    "Source",
    "Contrôle de la source précoce : drainage d’un abcès, dérivation d’une pyélonéphrite obstructive, ablation d’un cathéter infecté, chirurgie d’une péritonite ou d’une fasciite.",
    SSC, saisie=multiple("+Dérivation d’une pyélonéphrite obstructive", "+Ablation d’un cathéter infecté", "Antipyrétique en continu",
                         "+Drainage d’un abcès", "Corticothérapie à forte dose", "Antipyrétiques")))
C(Carte("sep3-nosoc", "158-17", "medicaments", "Sepsis associé aux soins", "treatment", 4,
    "Choc septique nosocomial sous ventilation mécanique : antibiothérapie probabiliste ?",
    ["Bêtalactamine antipyocyanique et amikacine", "Pipéracilline-tazobactam et amikacine", "Céfépime et amikacine"],
    ["Pseudomonas, entérobactéries résistantes", "Écologie du service", "Désescalade"],
    "Associé aux soins",
    "Un sepsis associé aux soins impose de couvrir Pseudomonas et les BMR selon l’écologie (pipéracilline-tazobactam ou céfépime, ou carbapénème si BLSE, + amikacine ± anti-SARM), puis désescalade.",
    PILLY))
C(Carte("sep3-pronostic", "158-18", "complications", "Mortalité du choc septique", "range", 4,
    "Mortalité hospitalière approximative du choc septique ?",
    ["40 %", "30 à 50 %"],
    ["Défaillances multiviscérales", "Âge, comorbidités", "Séquelles chez les survivants"],
    "Pronostic",
    "La mortalité du choc septique avoisine 40 % ; les survivants gardent souvent faiblesse, troubles cognitifs et psychiques.",
    SEP3, saisie=curseur("Mortalité", 40, 0, 100, 10, "%")))

LOT.combos += [
    ("Reconnaître", ["sep3-risque", "sep3-qsofa", "sep3-signes", "sep3-def", "sep3-lactate"]),
    ("Première heure", ["sep3-bundle", "sep3-hemoc", "sep3-atb-delai", "sep3-remplissage", "sep3-nad", "sep3-diag-choc"]),
    ("Purpura fulminans", ["sep3-pf", "sep3-pf-tt", "sep3-pf-ordre", "sep3-pf-cause"]),
]

# --- variantes 2026-12 ---
C(Carte("sep3-v-pf", "158-04", "prises-en-charge", "Purpura fulminans", "single", 5,
    "Fièvre et purpura avec une tache nécrotique, au domicile. Premier geste ?",
    ["Ceftriaxone immédiate"],
    ["Méningocoque", "Avant transfert", "Injection"],
    "Sans attendre",
    "Purpura fulminans : fièvre et purpura extensif avec au moins un élément nécrotique ou ecchymotique ≥ 3 mm. Urgence absolue : céphalosporine de 3e génération (ceftriaxone) IV ou IM dès le domicile, appel du 15, transfert en réanimation. Ne pas retarder par une ponction lombaire.",
    PF, saisie=unique("+Ceftriaxone immédiate", "Ponction lombaire d’abord", "Hémocultures puis attente", "Paracétamol et surveillance")))
C(Carte("sep3-v-hemoc", "158-07", "biologie", "Prélèvements avant antibiotique", "truefalse", 5,
    "Prélèvements microbiologiques du sepsis : vrai ou faux ?",
    ["Hémocultures avant, sans retarder"],
    ["Flacons", "Une heure", "Porte d’entrée"],
    "Avant la première dose",
    "Avant la première dose d’antibiotique : hémocultures (2 paires, volume suffisant) et prélèvements de la porte d’entrée présumée, sans retarder l’antibiothérapie (dans l’heure en cas de choc septique).",
    SSC, saisie=vrai_faux("V Les hémocultures précèdent l’antibiotique | Les hémocultures suivent l’antibiotique",
                          "V Dans le choc, on ne retarde pas l’antibiotique | Dans le choc, on retarde l’antibiotique pour prélever",
                          "F Une paire d’hémocultures suffit | Deux paires d’hémocultures sont recommandées")))
C(Carte("sep3-v-crp", "158-10", "biologie", "CRP et PCT dans le sepsis", "single", 6,
    "Sepsis clinique avec CRP normale. Conduite ?",
    ["Antibiothérapie sans attendre"],
    ["Précocité", "Biomarqueur", "Clinique"],
    "La clinique décide",
    "CRP et procalcitonine ne doivent pas retarder l’antibiothérapie d’un sepsis : la décision est clinique. Une CRP normale précoce n’élimine pas une infection. La procalcitonine peut aider à raccourcir la durée du traitement.",
    SSC, saisie=unique("+Antibiothérapie sans attendre", "Attendre une CRP de contrôle", "Renoncer à l’antibiotique", "Doser la procalcitonine d’abord")))
C(Carte("sep3-v-asplen", "158-02", "prises-en-charge", "Patient à risque", "single", 6,
    "Splénectomisé, fièvre à 39 °C depuis 2 heures. Conduite ?",
    ["Antibiothérapie en urgence"],
    ["Pneumocoque", "Fulminant", "Amoxicilline"],
    "Asplénie",
    "Terrains à risque de sepsis grave : âges extrêmes, immunodépression, asplénie, neutropénie, diabète, cirrhose, dispositifs invasifs. Chez l’aspléniques, toute fièvre impose une antibiothérapie immédiate (risque d’infection fulminante à pneumocoque), en plus des vaccinations et de l’éducation.",
    PILLY, saisie=unique("+Antibiothérapie en urgence", "Surveillance pendant 48 h", "Paracétamol et contrôle demain", "Antibiotique après résultat des cultures")))
C(Carte("sep3-v-def", "158-01", "maladies", "Choc septique", "single", 6,
    "Sepsis nécessitant des vasopresseurs pour une PAM ≥ 65, lactates > 2 mmol/L ?",
    ["Choc septique"],
    ["Sepsis-3", "Hypoperfusion", "Noradrénaline"],
    "Malgré remplissage",
    "Sepsis : infection avec dysfonction d’organe (hausse du SOFA ≥ 2). Choc septique : sepsis avec besoin de vasopresseurs pour maintenir une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat. Chez l’enfant, critères adaptés à l’âge (score de Phoenix).",
    SSC, saisie=unique("+Choc septique", "Sepsis sévère", "Bactériémie", "Syndrome inflammatoire systémique")))
C(Carte("sep3-w-pf-def", "158-04", "signes", "Purpura fulminans", "single", 6,
    "Critère clinique définissant un purpura fulminans ?",
    ["Élément nécrotique de plus de 3 mm"],
    ["Extensif", "Taille", "Peau"],
    "Lésion purpurique",
    "Purpura fulminans : fièvre avec purpura extensif comportant au moins un élément nécrotique ou ecchymotique > 3 mm. Il impose une antibiothérapie immédiate (C3G) et l’appel du SAMU.",
    PF, saisie=unique("+Élément nécrotique de plus de 3 mm", "Pétéchies isolées", "Purpura ne s’effaçant pas", "Fièvre élevée persistante depuis plus de 48 heures")))
C(Carte("sep3-w-pf-vf", "158-04", "prises-en-charge", "Purpura fulminans", "truefalse", 6,
    "Purpura fébrile chez un enfant à domicile : vrai ou faux ?",
    ["Ceftriaxone immédiate, puis transfert"],
    ["Délai", "SAMU", "Méningocoque"],
    "Urgence absolue",
    "Devant un purpura fébrile, rechercher un élément > 3 mm ; purpura fulminans : C3G immédiate (ceftriaxone 50-100 mg/kg chez l’enfant, 1-2 g chez l’adulte), appel du 15, transfert médicalisé.",
    PF, saisie=vrai_faux("V L’antibiotique est injecté avant le transfert | L’antibiotique est injecté après l’arrivée à l’hôpital",
                         "V Le patient est déshabillé pour chercher un purpura | Le purpura est cherché sur le visage",
                         "V Le méningocoque est le germe le plus fréquent | Le staphylocoque est le germe le plus fréquent")))
C(Carte("sep3-w-hemoc-nombre", "158-07", "methodologie", "Prélèvements avant antibiotique", "single", 6,
    "Sepsis : nombre de flacons d’hémocultures à prélever chez l’adulte ?",
    ["4 à 6 flacons"],
    ["Aérobie", "Anaérobie", "Volume"],
    "Ponction unique",
    "Hémocultures : 4 à 6 flacons (40 à 60 mL) en une ponction avant antibiothérapie, sans retarder celle-ci au-delà d’une heure en cas de sepsis ; prélèvement du site infectieux.",
    SSC, saisie=unique("+4 à 6 flacons", "1 flacon", "2 flacons sur 3 jours", "12 flacons répartis sur 24 heures en cas de fièvre")))
C(Carte("sep3-w-hemoc-site", "158-07", "methodologie", "Prélèvements avant antibiotique", "single", 6,
    "Sepsis à point de départ urinaire : prélèvement associé aux hémocultures ?",
    ["ECBU"],
    ["Urines", "Bandelette", "Antibiogramme"],
    "Site infectieux",
    "En plus des hémocultures, prélever le site suspecté : ECBU (urinaire), ECBC ou antigénuries (pulmonaire), ponction lombaire (méningé), ponction d’abcès.",
    SSC, saisie=unique("+ECBU", "Coproculture", "Ponction lombaire", "Prélèvement de gorge pour streptocoque")))
C(Carte("sep3-w-pct-arret", "158-10", "biologie", "Procalcitonine", "single", 6,
    "Procalcitonine dans le sepsis : intérêt démontré ?",
    ["Aider à arrêter l’antibiotique"],
    ["Cinétique", "Durée", "Décroissance"],
    "Désescalade",
    "La CRP et la PCT ne doivent jamais retarder l’antibiothérapie d’un sepsis ; la décroissance de la PCT peut aider à raccourcir la durée de traitement.",
    SSC, saisie=unique("+Aider à arrêter l’antibiotique", "Poser le diagnostic", "Choisir l’antibiotique", "Remplacer les hémocultures chez le patient instable")))
C(Carte("sep3-w-crp-delai", "158-10", "biologie", "CRP dans le sepsis", "single", 6,
    "Sepsis suspecté : faut-il attendre la CRP avant l’antibiotique ?",
    ["Non"],
    ["Délai", "Heure", "Clinique"],
    "Pas de retard",
    "Le diagnostic de sepsis est clinique ; aucun marqueur biologique ne doit retarder l’antibiothérapie, administrée dans l’heure en cas de choc ou de forte probabilité.",
    SSC, saisie=unique("+Non", "Oui", "Oui si fièvre absente", "Non, sauf chez le sujet âgé")))
C(Carte("sep3-w-risque-neutro", "158-02", "maladies", "Terrain à risque", "single", 6,
    "Fièvre à 38,5 °C, polynucléaires à 0,3 G/L sous chimiothérapie : conduite ?",
    ["Antibiothérapie IV urgente"],
    ["Neutropénie", "Bêtalactamine", "Hospitalisation"],
    "Neutropénie fébrile",
    "La neutropénie fébrile (PNN < 0,5 G/L) est une urgence : hémocultures puis antibiothérapie IV à large spectre dans l’heure (bêtalactamine antipyocyanique).",
    PILLY, saisie=unique("+Antibiothérapie IV urgente", "Paracétamol et surveillance", "Antibiotique oral à domicile", "Facteur de croissance sans antibiotique")))
C(Carte("sep3-w-def-sofa", "158-01", "scores", "Définition du sepsis", "single", 6,
    "Sepsis-3 : variation du score SOFA définissant la dysfonction d’organe ?",
    ["2 points ou plus"],
    ["Défaillance", "Score", "Augmentation"],
    "Seuil",
    "Sepsis = infection avec dysfonction d’organe, définie par une augmentation aiguë du SOFA ≥ 2 points. Choc septique = vasopresseurs pour PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré remplissage.",
    SSC, saisie=unique("+2 points ou plus", "1 point", "5 points", "10 points sur une échelle de 24")))
C(Carte("sep3-w-pf-dose", "158-13", "medicaments", "Purpura fulminans", "single", 6,
    "Purpura fulminans de l’enfant : dose de ceftriaxone ?",
    ["50 à 100 mg/kg"],
    ["Poids", "IV ou IM", "Enfant"],
    "Posologie pédiatrique",
    "Purpura fulminans : ceftriaxone 50 à 100 mg/kg chez l’enfant (sans dépasser 1 g), 1 à 2 g chez l’adulte, IV ou à défaut IM, ou céfotaxime ; puis transfert médicalisé.",
    PF, saisie=unique("+50 à 100 mg/kg", "5 mg/kg", "500 mg/kg", "1 mg/kg en intramusculaire")))
C(Carte("sep3-w-pf-voie", "158-13", "medicaments", "Purpura fulminans", "single", 6,
    "Purpura fulminans, pas de voie veineuse : voie de la C3G ?",
    ["Intramusculaire"],
    ["Pas d’attente", "Injection", "Alternative"],
    "Sans délai",
    "Si une voie veineuse ne peut être posée immédiatement, la ceftriaxone est injectée par voie intramusculaire, sans retarder le traitement.",
    PF, saisie=unique("+Intramusculaire", "Orale", "Sous-cutanée", "Attendre la voie veineuse à l’hôpital")))
C(Carte("sep3-w-diag-lact", "158-06", "biologie", "Diagnostic du choc septique", "single", 6,
    "Seuil de lactates définissant le choc septique avec vasopresseurs ?",
    ["Plus de 2 mmol/L"],
    ["Hypoperfusion", "Lactatémie", "Sepsis-3"],
    "Seuil",
    "Choc septique : besoin de vasopresseurs pour maintenir une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat.",
    SSC, saisie=unique("+Plus de 2 mmol/L", "Plus de 10 mmol/L", "Plus de 0,5 mmol/L", "Pas de seuil défini dans les recommandations")))
C(Carte("sep3-w-diag-marb", "158-06", "signes", "Diagnostic du choc septique", "single", 6,
    "Signe cutané d’hypoperfusion du choc septique ?",
    ["Marbrures"],
    ["Genoux", "Peau", "Score"],
    "Microcirculation",
    "Signes d’hypoperfusion : marbrures (score de marbrures), temps de recoloration cutanée allongé, oligurie, confusion, lactates élevés.",
    SSC, saisie=unique("+Marbrures", "Érythème", "Ictère", "Purpura pétéchial des jambes")))
C(Carte("sep3-w-pec-nad", "158-14", "medicaments", "Choc septique", "single", 6,
    "Choc septique : objectif de PAM sous noradrénaline ?",
    ["65 mmHg"],
    ["Pression moyenne", "Perfusion", "Cible"],
    "Cible initiale",
    "Choc septique : remplissage par cristalloïdes, antibiothérapie dans l’heure, noradrénaline pour une PAM ≥ 65 mmHg, contrôle de la source, réévaluation des lactates.",
    SSC, saisie=unique("+65 mmHg", "45 mmHg", "100 mmHg", "120 mmHg chez le sujet âgé")))
C(Carte("sep3-w-source", "158-16", "prises-en-charge", "Contrôle de la source", "single", 6,
    "Choc septique sur pyélonéphrite obstructive : geste urgent ?",
    ["Dérivation des urines"],
    ["Sonde JJ", "Néphrostomie", "Obstacle"],
    "Drainage",
    "Le contrôle de la source est urgent : dérivation des urines (sonde JJ, néphrostomie), drainage d’abcès, ablation d’un cathéter infecté, chirurgie d’une péritonite.",
    SSC, saisie=unique("+Dérivation des urines", "Lithotritie extracorporelle", "Surveillance", "Changement d’antibiotique sans geste")))
C(Carte("sep3-w-nosoc", "158-17", "medicaments", "Infections non communautaires", "single", 6,
    "Choc septique nosocomial : antibiotique ajouté si risque de SARM ?",
    ["Vancomycine"],
    ["Glycopeptide", "Staphylocoque", "Résistance"],
    "Couverture du SARM",
    "Choc septique associé aux soins : bêtalactamine antipyocyanique + amikacine, avec vancomycine si risque de SARM (cathéter, colonisation) ; adaptation à l’écologie locale.",
    SSC, saisie=unique("+Vancomycine", "Amoxicilline", "Cloxacilline", "Métronidazole par voie orale")))
C(Carte("sep3-w-site", "158-05", "signes", "Orientation vers le site infectieux", "single", 6,
    "Sepsis avec érythème et pus au point d’insertion d’un cathéter : site infectieux ?",
    ["Infection de cathéter"],
    ["Insertion", "Matériel", "Ablation"],
    "Dispositif intravasculaire",
    "L’examen recherche le site : poumon (toux, crépitants), urine (signes fonctionnels, lombes), peau, abdomen, méninges, matériel (cathéter : inflammation, pus au point d’insertion).",
    SSC, saisie=unique("+Infection de cathéter", "Pneumonie", "Méningite", "Pyélonéphrite aiguë obstructive")))
C(Carte("sep3-w-qsofa", "158-03", "scores", "Repérage du sepsis", "single", 6,
    "qSOFA : seuil de fréquence respiratoire ?",
    ["22/min ou plus"],
    ["Polypnée", "Respiration", "Critère"],
    "Repérage",
    "qSOFA (≥ 2 critères = risque élevé) : FR ≥ 22/min, PAS ≤ 100 mmHg, altération de la conscience. C’est un outil de repérage, pas une définition.",
    SSC, saisie=unique("+22/min ou plus", "12/min", "40/min", "30/min chez l’adulte jeune")))
C(Carte("sep3-w-prel-pulm", "158-08", "biologie", "Prélèvements adaptés", "single", 6,
    "Pneumonie grave en réanimation : examen urinaire microbiologique utile ?",
    ["Antigénuries"],
    ["Légionelle", "Pneumocoque", "Urines"],
    "Diagnostic rapide",
    "Pneumonie grave : hémocultures, antigénuries pneumocoque et légionelle, prélèvement respiratoire (ECBC, aspiration, LBA), PCR multiplex.",
    SSC, saisie=unique("+Antigénuries", "ECBU", "Cytologie urinaire", "Protéinurie des 24 heures")))
C(Carte("sep3-w-complic", "158-09", "biologie", "Défaillances d’organe", "single", 6,
    "Choc septique : examen recherchant une coagulation intravasculaire disséminée ?",
    ["Hémostase avec fibrinogène"],
    ["Plaquettes", "D-dimères", "TP"],
    "Consommation",
    "Bilan des défaillances : lactates, gaz du sang, créatinine, bilirubine, transaminases, plaquettes, hémostase (TP, fibrinogène, D-dimères) à la recherche d’une CIVD.",
    SSC, saisie=unique("+Hémostase avec fibrinogène", "Ferritine", "TSH", "Électrophorèse des protéines")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("sep3-x-as1", "158-02", "germes", "Asplénie et sepsis", "multi", 4,
    "Splénectomisé : bactéries responsables d’infections fulminantes ?",
    ["Pneumocoque", "Méningocoque", "Haemophilus influenzae"],
    ["Capsule", "Rate", "Vaccins"],
    "Encapsulées",
    "L’asplénique est exposé aux infections fulminantes à bactéries encapsulées : pneumocoque surtout, méningocoque, Haemophilus influenzae b. Vaccination et antibiothérapie en urgence devant toute fièvre.",
    SSC, saisie=multiple("+Pneumocoque", "+Méningocoque", "+Haemophilus influenzae", "Listeria", "Pseudomonas aeruginosa", "Clostridioides difficile")))
C(Carte("sep3-x-as2", "158-02", "prises-en-charge", "Fièvre de l’asplénique", "truefalse", 5,
    "Fièvre chez un splénectomisé : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Capsule", "Prévention"],
    "Purpura fulminans",
    "Toute fièvre chez l’asplénique est une urgence : antibiothérapie (céfotaxime ou ceftriaxone) sans attendre les résultats, après hémocultures. Prévention : vaccins pneumocoque, méningocoques, Haemophilus, grippe.",
    SSC, saisie=vrai_faux("V L’antibiothérapie n’attend pas les résultats | L’antibiothérapie attend la documentation bactériologique",
                         "V Le pneumocoque est le germe le plus fréquent | Le staphylocoque est le germe le plus fréquent",
                         "V La vaccination antipneumococcique est recommandée | La vaccination antipneumococcique est contre-indiquée")))
C(Carte("sep3-x-ne1", "158-02", "seuils", "Neutropénie fébrile", "range", 4,
    "Seuil de polynucléaires neutrophiles définissant la neutropénie à risque infectieux (G/L) ?",
    ["0,5"],
    ["Chimiothérapie", "Fièvre", "Aplasie"],
    "Profonde",
    "Neutropénie fébrile : PNN < 0,5 G/L (ou attendus sous ce seuil) et fièvre ≥ 38,3 °C ou ≥ 38 °C prolongée. Urgence : hémocultures puis bêtalactamine antipyocyanique IV dans l’heure.",
    SSC, saisie=curseur("PNN (G/L)", 0.5, 0, 2, 0.1, "G/L")))
C(Carte("sep3-x-ne2", "158-02", "medicaments", "Neutropénie fébrile", "single", 5,
    "Neutropénie fébrile : classe d’antibiotique probabiliste de première intention ?",
    ["Bêtalactamine antipyocyanique"],
    ["Pseudomonas", "Large spectre", "IV"],
    "Bacilles à Gram négatif",
    "Neutropénie fébrile : antibiothérapie IV à large spectre dans l’heure, bêtalactamine active sur Pseudomonas (pipéracilline-tazobactam, céfépime) ; ajout selon gravité et point d’appel.",
    SSC, saisie=unique("+Bêtalactamine antipyocyanique", "Macrolide per os en monothérapie", "Amoxicilline per os", "Fluoroquinolone per os au domicile")))
C(Carte("sep3-x-tr1", "158-02", "signes", "Terrains à risque de sepsis", "multi", 4,
    "Terrains exposant à un sepsis grave ?",
    ["Cirrhose", "Alcoolisme", "Corticothérapie au long cours", "Cathéter veineux central"],
    ["Immunité", "Dispositif", "Comorbidités"],
    "Terrain",
    "Terrains à risque de sepsis grave : âges extrêmes, immunodépression (corticoïdes, chimiothérapie, VIH), asplénie, neutropénie, diabète, cirrhose, alcoolisme, insuffisance rénale, dispositifs invasifs (cathéters, sondes).",
    SSC, saisie=multiple("+Cirrhose", "+Alcoolisme", "Contraception orale", "+Cathéter veineux central", "Hypertension artérielle contrôlée", "Myopie forte")))
C(Carte("sep3-x-tr2", "158-02", "prises-en-charge", "Sepsis à haut risque", "single", 5,
    "Sepsis probable avec choc : délai d’administration de l’antibiothérapie ?",
    ["Dans l’heure"],
    ["Hémocultures", "Retard", "Mortalité"],
    "Urgence",
    "Choc septique ou sepsis probable à haut risque : antibiothérapie IV à large spectre dans l’heure, après hémocultures, sans retarder le traitement.",
    SSC, saisie=unique("+Dans l’heure", "Dans les 6 heures", "Après le scanner", "Après les résultats des hémocultures")))
C(Carte("sep3-x-tr3", "158-02", "signes", "Terrain immunodéprimé", "truefalse", 5,
    "Patient immunodéprimé et infection : vrai ou faux ?",
    ["Vrai"],
    ["Fièvre", "Corticoïdes", "Signes"],
    "Piège",
    "Chez l’immunodéprimé et sous corticoïdes, la fièvre et les signes locaux peuvent être atténués : un sepsis grave peut se présenter de façon trompeuse. Le seuil d’hospitalisation est plus bas.",
    SSC, saisie=vrai_faux("V Les corticoïdes peuvent masquer la fièvre | Les corticoïdes majorent la fièvre",
                         "V L’insuffisance rénale chronique augmente le risque | L’insuffisance rénale chronique protège du sepsis",
                         "V Le sujet âgé peut être apyrétique | Le sujet âgé a une fièvre plus élevée")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("sep3-y-ch1", "158-06", "seuils", "Définition du choc septique", "truefalse", 4,
    "Définition du choc septique (Sepsis-3) : vrai ou faux ?",
    ["Vrai"],
    ["Vasopresseur", "Lactates", "Remplissage"],
    "Sepsis-3",
    "Choc septique : sepsis avec besoin de vasopresseurs (noradrénaline) pour maintenir une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat.",
    SEP3, saisie=vrai_faux("V Il nécessite des vasopresseurs pour une PAM ≥ 65 mmHg | Il nécessite des vasopresseurs pour une PAM ≥ 90 mmHg",
                          "V Les lactates dépassent 2 mmol/L | Les lactates dépassent 10 mmol/L",
                          "V Les critères s’apprécient après remplissage adéquat | Les critères s’apprécient avant le remplissage")))
C(Carte("sep3-y-ch2", "158-06", "signes", "Signes d’hypoperfusion", "multi", 4,
    "Choc septique : signes cliniques d’hypoperfusion ?",
    ["Marbrures", "Temps de recoloration allongé", "Oligurie", "Confusion"],
    ["Peau", "Rein", "Cerveau"],
    "Hypoperfusion",
    "Hypoperfusion tissulaire : marbrures, temps de recoloration cutanée allongé (> 3 s), extrémités froides, oligurie, confusion ; lactates élevés.",
    SSC, saisie=multiple("+Marbrures", "+Temps de recoloration allongé", "+Oligurie", "Hypertension artérielle", "Bradycardie", "Polyurie")))
C(Carte("sep3-y-ch3", "158-06", "biologie", "Lactates", "single", 5,
    "Choc septique : intérêt de doser les lactates à répétition ?",
    ["Guider le remplissage"],
    ["Décroissance", "Perfusion", "Clairance"],
    "Suivi",
    "Les lactates témoignent de l’hypoperfusion ; leur décroissance guide le remplissage et la réanimation.",
    SSC, saisie=unique("+Guider le remplissage", "Choisir l’antibiotique", "Identifier le germe", "Dépister une CIVD")))
C(Carte("sep3-y-pf1", "158-13", "prises-en-charge", "Purpura fulminans : voie et dose", "truefalse", 5,
    "Purpura fulminans au domicile : vrai ou faux ?",
    ["Vrai"],
    ["Voie", "Adulte", "Ponction"],
    "Première injection",
    "Injection immédiate de C3G : ceftriaxone 1 g chez l’adulte, 50 à 100 mg/kg chez l’enfant sans dépasser 1 g, IV ou IM si une voie veineuse ne peut être posée immédiatement (sinon céfotaxime, à défaut amoxicilline), sans retarder le traitement ; pas de ponction lombaire en phase de choc ; transfert médicalisé.",
    PF, saisie=vrai_faux("V La voie IM est possible sans voie veineuse | La voie IM est contre-indiquée",
                        "V La dose chez l’enfant ne dépasse pas 1 g | La dose chez l’enfant atteint 4 g",
                        "V Pas de ponction lombaire en phase de choc | Ponction lombaire avant l’injection")))
C(Carte("sep3-y-pf2", "158-13", "medicaments", "Purpura fulminans : alternative", "single", 6,
    "Purpura fulminans, aucune C3G disponible au cabinet : antibiotique de recours ?",
    ["Amoxicilline"],
    ["Pénicilline", "Recours", "Injectable"],
    "Alternative",
    "Purpura fulminans : ceftriaxone ou céfotaxime ; à défaut amoxicilline, sans retarder le traitement.",
    PF, saisie=unique("+Amoxicilline", "Vancomycine", "Gentamicine", "Métronidazole")))
C(Carte("sep3-y-tt1", "158-14", "medicaments", "Hydrocortisone", "single", 5,
    "Choc septique nécessitant des doses croissantes de noradrénaline : traitement ajouté ?",
    ["Hydrocortisone"],
    ["Surrénale", "Corticoïde", "Vasopresseur"],
    "Réfractaire",
    "L’hydrocortisone s’ajoute si le choc nécessite des doses croissantes de vasopresseurs.",
    SSC, saisie=unique("+Hydrocortisone", "Dexaméthasone", "Fludrocortisone isolée", "Prednisone orale")))
C(Carte("sep3-y-tt2", "158-14", "prises-en-charge", "Contrôle de la source", "truefalse", 5,
    "Prise en charge du choc septique : vrai ou faux ?",
    ["Vrai"],
    ["Source", "Réévaluation", "Spectre"],
    "Bases",
    "Première heure : lactates, hémocultures, antibiothérapie probabiliste large, remplissage réévalué selon la réponse hémodynamique, noradrénaline si hypotension persistante ; contrôle de la source (drainage, ablation de matériel) le plus tôt possible.",
    SSC, saisie=vrai_faux("V Le contrôle de la source est urgent | Le contrôle de la source attend la guérison",
                         "V Le remplissage est réévalué selon la réponse | Le remplissage se poursuit sans réévaluation",
                         "V L’antibiothérapie est probabiliste large | L’antibiothérapie attend l’antibiogramme")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("sep3-u-qsofa", "158-03", "scores", "qSOFA", "multi", 5,
    "qSOFA : critères ?",
    ["FR ≥ 22/min", "PAS ≤ 100 mmHg", "Altération de la conscience"],
    ["Polypnée", "Pression", "Vigilance"],
    "Repérage",
    "Le qSOFA repère un patient infecté à risque de mauvaise évolution : fréquence respiratoire ≥ 22/min, PAS ≤ 100 mmHg, altération de la conscience ; ≥ 2 critères = risque élevé.",
    SEP3, saisie=multiple("+FR ≥ 22/min", "+PAS ≤ 100 mmHg", "+Altération de la conscience", "Température ≥ 38,3 °C", "Leucocytes > 12 G/L")))
C(Carte("sep3-u-enf", "158-03", "signes", "Choc septique de l’enfant", "single", 5,
    "Enfant fébrile : signe précoce d’hypoperfusion ?",
    ["Temps de recoloration allongé"],
    ["Extrémités", "Perfusion", "Tachycardie"],
    "Pédiatrie",
    "Chez l’enfant, l’hypotension est tardive et de mauvais pronostic ; les signes précoces sont la tachycardie, le temps de recoloration allongé, les extrémités froides, la polypnée, qui traduisent l’hypoperfusion.",
    SSC, saisie=unique("+Temps de recoloration allongé", "Hypotension artérielle", "Bradycardie", "Hypertension artérielle systolique")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("sep3-q-pf1", "158-04", "medicaments", "Ceftriaxone : dose enfant", "single", 6,
    "Purpura fulminans de l’enfant : dose de ceftriaxone ?",
    ["50 à 100 mg/kg"],
    ["Pédiatrie", "IV ou IM", "Poids"],
    "Dose",
    "Purpura fulminans (fièvre + purpura extensif avec au moins un élément nécrotique > 3 mm) : urgence absolue, ceftriaxone immédiate IV ou IM (enfant 50 à 100 mg/kg, adulte 1-2 g), appel du 15, ne pas retarder par une ponction lombaire.",
    PF, saisie=unique("+50 à 100 mg/kg", "1 à 2 mg/kg", "5 mg/kg", "500 mg/kg en une prise")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("sep3-j-def1", "158-01", "mecanismes", "Sepsis : définition", "single", 4,
    "Sepsis-3 : définition ?",
    ["Dysfonction d’organe liée à l’infection"],
    ["Réponse dérégulée", "SOFA", "Hôte"],
    "Définition",
    "Sepsis : dysfonction d’organe menaçant le pronostic vital, due à une réponse dérégulée de l’hôte à l’infection (hausse du SOFA ≥ 2 points) ; choc septique : sepsis avec besoin de vasopresseurs pour maintenir une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat.",
    SEP3, saisie=unique("+Dysfonction d’organe liée à l’infection", "Fièvre avec hémocultures positives", "Hyperleucocytose avec fièvre", "Bactériémie asymptomatique isolée en ville")))
C(Carte("sep3-j-def2", "158-01", "scores", "qSOFA", "multi", 5,
    "Critères du qSOFA ?",
    ["FR ≥ 22/min", "PAS ≤ 100 mmHg", "Confusion"],
    ["Lit du malade", "Repérage", "Trois items"],
    "Score",
    "Le qSOFA (≥ 2 critères sur 3 : fréquence respiratoire ≥ 22/min, PAS ≤ 100 mmHg, altération de la conscience) repère au lit les patients infectés à risque de mauvaise évolution.",
    SSC, saisie=multiple("+FR ≥ 22/min", "+PAS ≤ 100 mmHg", "+Confusion", "Température > 39 °C", "Leucocytes > 12 G/L")))
C(Carte("sep3-j-pct1", "158-10", "biologie", "Sepsis clinique", "truefalse", 4,
    "Biomarqueurs et sepsis : vrai ou faux ?",
    ["Diagnostic clinique"],
    ["Antibiotique", "Délai"],
    "Principe",
    "Le diagnostic de sepsis est clinique ; ni la CRP ni la PCT ne doivent retarder l’antibiothérapie, administrée dans l’heure en cas de choc ; la PCT aide surtout à raccourcir la durée de l’antibiothérapie.",
    SSC, saisie=vrai_faux("V Une CRP normale n’élimine pas un sepsis | Une CRP normale élimine un sepsis",
                          "V L’antibiotique est donné dans l’heure en cas de choc | L’antibiotique attend le résultat de la PCT en cas de choc",
                          "F La PCT sert à retarder l’antibiotique | La PCT aide à raccourcir l’antibiothérapie")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("sep3-f-noso1", "158-17", "germes", "Sepsis associé aux soins : germe", "single", 6,
    "Sepsis associé aux soins : bacille à couvrir dans l’antibiothérapie probabiliste ?",
    ["Pseudomonas aeruginosa"],
    ["Hospitalier", "Bacille"],
    "Spectre",
    "Choc septique associé aux soins : bêtalactamine à activité antipyocyanique (pipéracilline-tazobactam, céfépime, carbapénème selon risque de BLSE) + amikacine ± anti-SARM (vancomycine) ; adapter à l’écologie et aux colonisations ; réévaluation à 48-72 h.",
    SSC, saisie=unique("+Pseudomonas aeruginosa", "Streptococcus pneumoniae", "Listeria monocytogenes", "Neisseria meningitidis")))
C(Carte("sep3-f-hem1", "158-07", "seuils", "Choc septique : délai", "single", 5,
    "Choc septique : délai maximal de l’antibiothérapie après le diagnostic ?",
    ["1 heure"],
    ["Prélèvements", "Retard"],
    "Délai",
    "Avant la première dose d’antibiotique : hémocultures (4 à 6 flacons) et prélèvements de la porte d’entrée présumée, sans retarder l’antibiothérapie au-delà d’une heure en cas de choc.",
    SSC, saisie=unique("+1 heure", "6 heures", "24 heures", "3 heures")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("sep3-e-site1", "158-05", "signes", "Sepsis : site méningé", "single", 4,
    "Sepsis avec céphalées et raideur de nuque : site infectieux ?",
    ["Méninges"],
    ["Ponction lombaire", "Purpura", "Photophobie"],
    "Site",
    "Le foyer se cherche par l’anamnèse et l’examen : poumon (toux, crépitants), urines (brûlures, lombalgie), méninges (raideur de nuque), peau, cathéter, abdomen.",
    SEP3, saisie=unique("+Méninges", "Poumon", "Urines", "Endocarde")))
C(Carte("sep3-e-pneu1", "158-15", "medicaments", "Pneumonie grave : probabiliste", "single", 5,
    "Pneumonie communautaire grave en réanimation : antibiothérapie probabiliste ?",
    ["C3G + macrolide"],
    ["Légionelle", "Pneumocoque", "Association"],
    "Association",
    "Pneumonie grave : C3G (céfotaxime ou ceftriaxone) + macrolide ou fluoroquinolone antipneumococcique (couverture de Legionella) ; antibiotiques dans l’heure, chaque heure de retard augmente la mortalité.",
    PILLY, saisie=unique("+C3G + macrolide", "Amoxicilline", "Vancomycine + aminoside", "Métronidazole")))
C(Carte("sep3-e-retard1", "158-15", "prises-en-charge", "Retard d’antibiotiques", "single", 4,
    "Choc septique : effet de chaque heure de retard aux antibiotiques ?",
    ["Hausse de la mortalité"],
    ["Délai", "Première heure", "Survie"],
    "Effet",
    "Dans le choc septique, chaque heure de retard dans l’administration des antibiotiques augmente la mortalité : antibiotiques dans l’heure, après hémocultures.",
    SSC, saisie=unique("+Hausse de la mortalité", "Pas d’effet", "Baisse des résistances", "Meilleure documentation")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("sep3-d-src2", "158-16", "prises-en-charge", "Fasciite nécrosante", "single", 5,
    "Fasciite nécrosante : geste urgent ?",
    ["Débridement chirurgical"],
    ["Nécrose", "Bloc opératoire"],
    "Source",
    "Dermohypodermite nécrosante : chirurgie d’excision en urgence, en plus de l’antibiothérapie.",
    SSC, saisie=unique("+Débridement chirurgical", "Antibiotique local", "Surélévation du membre", "Pansement occlusif")))
C(Carte("sep3-d-src3", "158-16", "prises-en-charge", "Cathéter infecté", "single", 5,
    "Choc septique sur cathéter veineux central : mesure de contrôle de la source ?",
    ["Retrait du cathéter"],
    ["Corps étranger", "Ligne"],
    "Matériel",
    "Un dispositif intravasculaire suspect est retiré une fois un autre accès obtenu.",
    SSC, saisie=unique("+Retrait du cathéter", "Verrou d’héparine", "Rinçage du cathéter", "Changement du pansement")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("sep3-b-pf1", "158-12", "etiologies", "Purpura fulminans de l’asplénique", "single", 4,
    "Purpura fulminans chez un asplénique : germe à évoquer ?",
    ["Pneumocoque"],
    ["Encapsulé", "Rate"],
    "Germe",
    "Purpura fulminans : méningocoque surtout ; pneumocoque chez l’asplénique ; plus rarement streptocoque A, Haemophilus. Les infections invasives à méningocoque sont à déclaration obligatoire, avec prophylaxie des contacts.",
    PF, saisie=unique("+Pneumocoque", "Escherichia coli", "Listeria", "Pseudomonas")))
C(Carte("sep3-b-pf2", "158-12", "sante-publique", "Purpura fulminans à méningocoque", "multiple", 4,
    "Purpura fulminans à méningocoque : mesures de santé publique ?",
    ["Déclaration obligatoire", "Prophylaxie des contacts"],
    ["ARS", "Ciprofloxacine"],
    "Mesures",
    "L’infection invasive à méningocoque est à déclaration obligatoire (ARS) ; antibioprophylaxie des contacts proches (ciprofloxacine ou rifampicine) et vaccination selon le sérogroupe.",
    PF, saisie=multiple("+Déclaration obligatoire", "+Prophylaxie des contacts", "Isolement des contacts 3 semaines", "Sérologie des contacts")))
C(Carte("sep3-b-cpl2", "158-09", "biologie", "CIVD", "single", 5,
    "Choc septique : bilan d’une CIVD ?",
    ["TP, fibrinogène, D-dimères"],
    ["Consommation", "Plaquettes"],
    "Hémostase",
    "CIVD : thrombopénie, TP abaissé, fibrinogène bas, D-dimères élevés (score ISTH).",
    SSC, saisie=unique("+TP, fibrinogène, D-dimères", "Facteur VIII", "Temps de saignement", "Électrophorèse des protides")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("sep3-n-inf1", "158-11", "etiologies", "Foyers du sepsis de l’adulte", "order", 5,
    "Adulte : classer les foyers de sepsis du plus fréquent",
    ["Ordre"],
    ["Fréquence", "Origine"],
    "Fréquence",
    "Chez l’adulte : pulmonaire d’abord, puis abdominal, puis urinaire, puis cutané. Chez l’enfant : méningocoque, pneumocoque, streptocoque A, infections néonatales (streptocoque B, E. coli).",
    SSC, saisie=ordre("Pulmonaire", "Abdominal", "Urinaire", "Cutané")))
C(Carte("sep3-n-inf2", "158-11", "germes", "Sepsis de l’enfant", "multiple", 5,
    "Choc septique de l’enfant : germes à évoquer ?",
    ["Méningocoque", "Streptocoque A", "Pneumocoque"],
    ["Purpura", "Toxinique"],
    "Germes",
    "Enfant : méningocoque (purpura fulminans), pneumocoque, streptocoque A (choc toxique), S. aureus ; nouveau-né : streptocoque B, E. coli.",
    PF, saisie=multiple("+Méningocoque", "+Streptocoque A", "+Pneumocoque", "Mycoplasma pneumoniae", "Bordetella pertussis")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("sep3-m-pre1", "158-08", "biologie", "Prélèvements selon le foyer", "match", 5,
    "Sepsis : associer foyer et prélèvement",
    ["Associer"],
    ["Documentation", "Hémocultures"],
    "Prélèvements",
    "Hémocultures dans tous les cas, avant antibiotique sans le retarder ; urinaire : ECBU ; pulmonaire : aspiration ou prélèvement bronchique protégé, antigénuries, PCR multiplex ; méningé : PL ; cutané nécrosant : prélèvements chirurgicaux profonds ; abdominal : prélèvement peropératoire ou ponction.",
    SSC, saisie=appariement(("Urinaire", "ECBU"), ("Pulmonaire intubé", "Aspiration trachéale"), ("Cutané nécrosant", "Prélèvement chirurgical"), ("Méningé", "Ponction lombaire"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("sep3-r-pro1", "158-18", "complications", "Après un choc septique", "multiple", 4,
    "Survivants d’un choc septique : séquelles fréquentes ?",
    ["Faiblesse musculaire", "Troubles cognitifs", "Troubles psychiques"],
    ["Réanimation", "Mortalité"],
    "Pronostic",
    "Mortalité du choc septique ≈ 40 % ; les survivants gardent souvent faiblesse (neuromyopathie), troubles cognitifs et psychiques (anxiété, dépression, stress post-traumatique) : syndrome post-réanimation.",
    SSC, saisie=multiple("+Faiblesse musculaire", "+Troubles cognitifs", "+Troubles psychiques", "Polyglobulie", "Hypertension artérielle maligne")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("sep3-q2-soin1", "158-17", "medicaments", "Choc septique associé aux soins", "multiple", 4,
    "Choc septique associé aux soins : principes de l’antibiothérapie probabiliste ?",
    ["Bêta-lactamine à large spectre", "Amikacine associée", "Adaptation à l’écologie locale", "Réévaluation à 48-72 h"],
    ["Sepsis", "Hôpital"],
    "Probabiliste",
    "Choc septique associé aux soins : bêta-lactamine à large spectre anti-Pseudomonas (pipéracilline-tazobactam, céfépime, carbapénème selon risque de BLSE) + amikacine ± anti-SARM, adaptation à l’écologie locale et aux colonisations, réévaluation à 48-72 h puis désescalade.",
    SSC, saisie=multiple("+Bêta-lactamine à large spectre", "+Amikacine associée", "+Adaptation à l’écologie locale", "+Réévaluation à 48-72 h", "Amoxicilline en monothérapie", "Attente de l’antibiogramme")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("sep3-r2-def1", "158-01", "seuils", "Sepsis et choc septique", "truefalse", 2,
    "Définitions Sepsis-3 : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Infection", "Défaillance"],
    "Sepsis-3",
    "Sepsis : dysfonction d’organe menaçant le pronostic vital due à une réponse dérégulée de l’hôte à l’infection (hausse du SOFA ≥ 2). Choc septique : sepsis avec besoin de vasopresseurs pour maintenir une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré remplissage. Le qSOFA (FR ≥ 22/min, confusion, PAS ≤ 100 mmHg) repère au lit les patients à risque ; critères adaptés à l’âge chez l’enfant.",
    SEP3, saisie=vrai_faux("V Choc : vasopresseurs pour PAM ≥ 65 | Choc : vasopresseurs pour PAM ≥ 90", "V qSOFA : FR ≥ 22/min | qSOFA : FR ≥ 30/min", "V Choc : lactates > 2 mmol/L | Choc : lactates > 8 mmol/L")))
C(Carte("sep3-r2-sit1", "158-05", "signes", "Sepsis : chercher le site", "match", 2,
    "Associer le signe d’orientation au site infectieux probable.",
    ["Appariement"],
    ["Fièvre", "Examen"],
    "Foyer",
    "Le foyer se cherche par l’anamnèse et l’examen complet : signes fonctionnels, raideur de nuque (méningite), toux et crépitants (pneumonie), brûlures mictionnelles et lombalgie (pyélonéphrite), inflammation cutanée, matériel (cathéter, prothèse), défense abdominale.",
    PILLY, saisie=appariement(("Raideur de nuque", "Méninges"), ("Lombalgie fébrile", "Rein"), ("Rougeur au point de cathéter", "Voie veineuse"), ("Défense abdominale", "Péritoine"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("sep3-ov2-pf1", "158-12", "germes", "Purpura fulminans : bactérie probable", "unique", 2,
    "Étudiant, fièvre, purpura nécrotique extensif et choc : bactérie la plus probable ?",
    ["Méningocoque"],
    ["Peau", "Sepsis"],
    "Bactérie",
    "Purpura fulminans : méningocoque dans la grande majorité des cas, plus rarement pneumocoque (asplénie), Haemophilus ou streptocoque A ; ceftriaxone dès le domicile, puis antibioprophylaxie des contacts proches et vaccination selon le sérogroupe.",
    PF, saisie=unique("+Méningocoque", "Pneumocoque", "Staphylocoque doré", "Listeria monocytogenes")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("sep3-u2-pf2", "158-13", "medicaments", "Purpura fulminans : premier geste", "unique", 2,
    "Purpura fulminans à domicile, pas de voie veineuse : premier geste ?",
    ["Ceftriaxone intramusculaire"],
    ["Purpura", "Choc"],
    "Sans délai",
    "Purpura fulminans : ceftriaxone 1 g IV (50 mg/kg chez l’enfant), sans retarder le traitement : si une voie veineuse ne peut être posée immédiatement, injection intramusculaire ; puis transfert médicalisé (SAMU) vers un service de réanimation.",
    PF, saisie=unique("+Ceftriaxone intramusculaire", "Ceftriaxone orale", "Transfert avant traitement", "Hémocultures avant antibiotique")))
C(Carte("sep3-u2-src1", "158-16", "prises-en-charge", "Contrôle de la source infectieuse", "match", 3,
    "Associer chaque foyer à son geste de contrôle de la source.",
    ["Appariement"],
    ["Sepsis", "Foyer"],
    "Geste",
    "Contrôle de la source précoce, en plus de l’antibiothérapie : chirurgie d’excision en urgence d’une fasciite nécrosante, drainage d’un abcès, néphrostomie ou sonde JJ d’une pyélonéphrite obstructive, drainage biliaire d’une angiocholite. Un dispositif intravasculaire suspect est retiré une fois un autre accès obtenu.",
    SSC, saisie=appariement(("Pyélonéphrite obstructive", "Dérivation des urines"), ("Fasciite nécrosante", "Débridement chirurgical"), ("Angiocholite", "Drainage biliaire"), ("Cathéter infecté", "Ablation"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("sep3-w2-atb1", "158-15", "medicaments", "Antibiothérapie probabiliste du sepsis", "match", 3,
    "Choc septique : associer chaque foyer à l’antibiothérapie probabiliste.",
    ["Appariement"],
    ["Sepsis", "Foyer"],
    "Probabiliste",
    "Antibiothérapie dans l’heure, après hémocultures. Pneumonie communautaire grave : céfotaxime ou ceftriaxone + macrolide (couverture de Legionella). Infection urinaire : C3G + amikacine. Péritonite communautaire : C3G + métronidazole (ou amoxicilline-clavulanate). Purpura fulminans : ceftriaxone.",
    SSC, saisie=appariement(("Pneumonie grave", "C3G et macrolide"), ("Pyélonéphrite avec choc", "C3G et amikacine"), ("Péritonite communautaire", "C3G et métronidazole"))))
C(Carte("sep3-w2-def1", "158-09", "biologie", "Bilan des défaillances du choc", "match", 3,
    "Associer chaque défaillance d’organe à son marqueur biologique.",
    ["Appariement"],
    ["SOFA", "Organe"],
    "Défaillances",
    "Bilan des défaillances : gaz du sang et lactates, créatinine (rein), bilirubine et transaminases (foie), plaquettes, TP, fibrinogène à la recherche d’une CIVD (score ISTH), troponine (cœur) ; PaO2/FiO2, plaquettes, bilirubine, créatinine, PA et Glasgow : ils composent le SOFA.",
    SEP3, saisie=appariement(("Rein", "Créatinine"), ("Foie", "Bilirubine"), ("Coagulation", "Plaquettes et fibrinogène"), ("Perfusion tissulaire", "Lactates"))))
C(Carte("sep3-w2-inf1", "158-11", "germes", "Infections causes de sepsis", "match", 3,
    "Associer chaque terrain à l’infection responsable de sepsis.",
    ["Appariement"],
    ["Bactériémie", "Terrain"],
    "Étiologies",
    "Adulte : pneumonies (première cause), infections intra-abdominales, urinaires, cutanées. Enfant : purpura fulminans, choc toxique (staphylocoque, streptocoque), et infections néonatales (streptocoque B, E. coli). Splénectomisé : pneumocoque.",
    SEP3, saisie=appariement(("Adulte", "Pneumonie"), ("Nouveau-né", "Streptocoque B"), ("Asplénie", "Pneumocoque"), ("Tampon hygiénique", "Choc toxique staphylococcique"))))
C(Carte("sep3-w2-pro1", "158-18", "complications", "Pronostic du choc septique", "multiple", 2,
    "Séquelles après un choc septique ?",
    ["Neuromyopathie de réanimation", "Troubles cognitifs", "Stress post-traumatique", "Dépression"],
    ["Sepsis", "Survivant"],
    "Séquelles",
    "Choc septique : mortalité élevée (≈ 30-40 %). Chez les survivants, syndrome post-réanimation : neuromyopathie, troubles cognitifs, dépression, stress post-traumatique, insuffisance rénale chronique, réhospitalisations fréquentes, surmortalité à un an.",
    SEP3, saisie=multiple("+Neuromyopathie de réanimation", "+Troubles cognitifs", "+Stress post-traumatique", "+Dépression", "Hyperthyroïdie", "Hypertrichose")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("sep3-z2-pf1", "158-13", "prises-en-charge", "Purpura fulminans : transfert", "truefalse", 2,
    "Purpura fulminans : voie, moment et transport, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Purpura", "Méningocoque"],
    "Urgence",
    "Purpura fulminans : ceftriaxone dès la reconnaissance, par voie IV ou IM si une voie veineuse ne peut être posée immédiatement, sans retarder le traitement ; appel du SAMU puis transfert médicalisé en réanimation ; remplissage vasculaire.",
    SSC, saisie=vrai_faux("V Antibiotique avant le transfert | Antibiotique après le transfert", "V Voie IM si pas de voie veineuse | Attendre une voie veineuse", "V Transfert médicalisé | Transport personnel")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("sep3-a3-qs1", "158-03", "scores", "qSOFA : seuil de positivité", "unique", 2,
    "qSOFA : nombre de critères définissant un risque élevé ?",
    ["2 critères"],
    ["Sepsis", "Repérage"],
    "Seuil",
    "Le qSOFA repère un patient infecté à risque de mauvaise évolution (FR ≥ 22/min, PAS ≤ 100 mmHg, confusion) ; ≥ 2 critères = risque élevé. C’est un outil de repérage, pas de diagnostic. Marbrures, TRC allongé, oligurie, extrémités froides, polypnée traduisent l’hypoperfusion.",
    SEP3, saisie=unique("+2 critères", "1 critère", "3 critères", "4 critères")))
C(Carte("sep3-a3-pf1", "158-04", "prises-en-charge", "Purpura fulminans : pas de ponction lombaire", "truefalse", 2,
    "Purpura fulminans : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Nécrose"],
    "Urgence",
    "Purpura fulminans : urgence absolue, C3G immédiate (ceftriaxone 1-2 g chez l’adulte, 50-100 mg/kg chez l’enfant) et appel du SAMU ; ne pas retarder par une ponction lombaire ni par des examens.",
    PILLY, saisie=vrai_faux("V Ne pas retarder par une ponction lombaire | Ponction lombaire avant l’antibiotique", "V Adulte : 1 à 2 g de ceftriaxone | Adulte : 250 mg de ceftriaxone", "V Appel du SAMU après l’injection | Injection après l’arrivée à l’hôpital")))
C(Carte("sep3-a3-hc1", "158-07", "biologie", "Hémocultures du sepsis : volume", "truefalse", 2,
    "Hémocultures d’un sepsis : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prélèvements", "Antibiotique"],
    "Modalités",
    "Avant la première dose d’antibiotique, sans la retarder : hémocultures (4 à 6 flacons, volume suffisant, ≈ 10 mL par flacon) et prélèvement du site infectieux suspecté (ECBU, prélèvement de la porte d’entrée présumée) ; antibiothérapie dans l’heure en cas de choc.",
    SSC, saisie=vrai_faux("V Volume de sang suffisant | Volume sans importance", "V Prélever le site suspecté | Hémocultures seules suffisantes", "V Sans retarder l’antibiotique | Antibiotique après résultats")))
C(Carte("sep3-ov2-drep", "158-02", "germes", "Drépanocytose : asplénie fonctionnelle", "unique", 3,
    "Drépanocytose homozygote : mécanisme du risque d’infection fulminante à pneumocoque ?",
    ["Asplénie fonctionnelle"],
    ["Hémoglobine S", "Enfant"],
    "Mécanisme",
    "La drépanocytose entraîne dès l’enfance une asplénie fonctionnelle (infarctus spléniques répétés) : risque d’infection fulminante à bactéries encapsulées (pneumocoque surtout, méningocoque, Haemophilus), d’où vaccinations, pénicilline V prophylactique chez l’enfant et prise en charge urgente de toute fièvre.",
    PILLY, saisie=unique("+Asplénie fonctionnelle", "Neutropénie", "Hypogammaglobulinémie", "Déficit en complément")))

# --- couverture 2026-12 (vague 34) ---

# --- couverture 2026-12 (vague 35) ---
C(Carte("sep3-c3-foy1", "158-05", "signes", "Sepsis : recherche du foyer", "match", 2,
    "Signe d’orientation et site infectieux : appariez.",
    ["Appariement"],
    ["Sepsis", "Foyer"],
    "Foyer",
    "Le foyer se cherche par l’interrogatoire et l’examen complet : signes fonctionnels (toux, brûlures mictionnelles, diarrhée), inflammation cutanée, point de ponction d’un cathéter, raideur de nuque, souffle cardiaque, défense abdominale.",
    SSC, saisie=appariement(("Pus au point de cathéter", "Infection de cathéter"), ("Défense abdominale", "Péritonite"), ("Raideur de nuque", "Méningite"), ("Nouveau souffle", "Endocardite"))))
C(Carte("sep3-c3-pf1", "158-12", "prises-en-charge", "Purpura fulminans : santé publique", "multiple", 2,
    "Purpura fulminans à méningocoque : mesures autour du cas ?",
    ["Déclaration obligatoire", "Antibioprophylaxie des contacts", "Vaccination selon le sérogroupe"],
    ["Méningocoque", "Entourage"],
    "Sujets",
    "Purpura fulminans : méningocoque surtout, pneumocoque (asplénique), plus rarement streptocoque A ; ceftriaxone immédiate ; méningocoque : déclaration obligatoire, antibioprophylaxie des contacts proches (rifampicine ou ciprofloxacine) et vaccination selon le sérogroupe.",
    PF, saisie=multiple("+Déclaration obligatoire", "+Antibioprophylaxie des contacts", "+Vaccination selon le sérogroupe", "Fermeture de l’établissement scolaire", "Antibioprophylaxie de toute la commune")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("sep3-d3-src1", "158-16", "prises-en-charge", "Contrôle de la source", "match", 1,
    "Foyer infectieux et geste de contrôle : appariez.",
    ["Appariement"],
    ["Sepsis", "Source"],
    "Gestes",
    "Contrôle de la source précoce, en plus de l’antibiothérapie : drainage d’abcès, dérivation des urines (néphrostomie, sonde JJ) sur obstacle, débridement chirurgical d’une fasciite nécrosante, retrait d’un cathéter ou dispositif intravasculaire suspect une fois un autre accès obtenu, chirurgie d’une péritonite.",
    SSC, saisie=appariement(("Pyélonéphrite obstructive", "Dérivation des urines"), ("Fasciite nécrosante", "Débridement chirurgical"), ("Cathéter infecté", "Retrait du cathéter"), ("Péritonite", "Laparotomie"))))
C(Carte("sep3-d3-asp1", "158-11", "germes", "Sepsis du splénectomisé", "unique", 2,
    "Splénectomisé, sepsis fulminant : germe principal ?",
    ["Pneumocoque"],
    ["Rate", "Sepsis"],
    "Germe",
    "Principales infections responsables de sepsis chez l’adulte : pulmonaires (première cause), intra-abdominales, urinaires, cutanées ; chez l’enfant : méningocoque (purpura fulminans), pneumocoque et infections néonatales ; chez le splénectomisé : pneumocoque (OPSI), méningocoque, Haemophilus.",
    PILLY, saisie=unique("+Pneumocoque", "Escherichia coli producteur de BLSE", "Staphylocoque blanc", "Pseudomonas aeruginosa")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("sep3-e3-prn1", "158-18", "seuils", "Choc septique : lactates", "unique", 2,
    "Choc septique : taux de lactates de la définition Sepsis-3 ?",
    ["Supérieurs à 2 mmol/L"],
    ["Choc", "Sang"],
    "Seuil",
    "Choc septique (Sepsis-3) : sepsis avec besoin de vasopresseurs pour PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat ; mortalité hospitalière ≈ 40 % ; séquelles des survivants : faiblesse acquise en réanimation, troubles cognitifs, stress post-traumatique, réhospitalisations.",
    SSC, saisie=unique("+Supérieurs à 2 mmol/L", "Supérieurs à 10 mmol/L après remplissage", "Inférieurs à 1 mmol/L", "Supérieurs à 0,5 mmol/L")))
C(Carte("sep3-e3-prn2", "158-18", "complications", "Après choc septique : séquelles", "multiple", 2,
    "Survivants d’un choc septique : séquelles à long terme ?",
    ["Troubles cognitifs", "Stress post-traumatique", "Réhospitalisations"],
    ["Choc", "Séquelles"],
    "Séquelles",
    "Pronostic du choc septique : mortalité ≈ 40 % ; chez les survivants : syndrome post-réanimation (faiblesse musculaire acquise, troubles cognitifs, anxiété, dépression, stress post-traumatique), insuffisance rénale chronique, réhospitalisations fréquentes, surmortalité à 1 an.",
    SEP3, saisie=multiple("+Troubles cognitifs", "+Stress post-traumatique", "+Réhospitalisations", "Immunité définitive contre le sepsis", "Polyglobulie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("sep3-g3-dur1", "158-17", "prises-en-charge", "Sepsis : réévaluation de l’antibiothérapie", "unique", 2,
    "Antibiothérapie probabiliste d’un sepsis : délai de réévaluation ?",
    ["48 à 72 heures"],
    ["Sepsis", "Antibiotique"],
    "Réévaluation",
    "Antibiothérapie du sepsis : probabiliste, large, dans l’heure (choc septique), puis réévaluation à 48-72 h avec les résultats microbiologiques : désescalade vers le spectre le plus étroit, durée courte (souvent 7 jours), arrêt si infection non confirmée.",
    PILLY, saisie=unique("+48 à 72 heures", "12 heures", "7 jours", "Fin du traitement")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("sep3-h3-qsofa1", "158-03", "scores", "qSOFA : rôle", "truefalse", 2,
    "Score qSOFA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sepsis", "Score"],
    "qSOFA",
    "Le qSOFA repère un patient infecté à risque de mauvaise évolution : c’est un outil de repérage, pas une définition ; ≥ 2 critères (polypnée ≥ 22, PAS ≤ 100, confusion) = risque élevé ; marbrures, extrémités froides et polypnée traduisent l’hypoperfusion.",
    SEP3, saisie=vrai_faux("V C’est un outil de repérage | C’est la définition du sepsis", "V Repère un risque de mauvaise évolution | Sert à confirmer l’infection bactérienne", "F Moins de 2 critères définit le choc | Au moins 2 critères définit un risque élevé")))
C(Carte("sep3-h3-lact1", "158-06", "biologie", "Choc septique : lactates", "multiple", 2,
    "Choc septique : rôle des lactates ?",
    ["Témoignent de l’hypoperfusion tissulaire", "Leur décroissance guide le remplissage"],
    ["Sepsis", "Lactates"],
    "Lactates",
    "Choc septique : hypoperfusion tissulaire (marbrures, extrémités froides, temps de recoloration > 3 s) ; les lactates témoignent de l’hypoperfusion et leur décroissance guide le remplissage ; vasopresseur : noradrénaline.",
    SSC, saisie=multiple("+Témoignent de l’hypoperfusion tissulaire", "+Leur décroissance guide le remplissage", "Leur hausse impose l’arrêt du remplissage", "Remplacent la mesure de la pression artérielle")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("sep3-i3-pf1", "158-12", "germes", "Purpura fulminans : causes", "multiple", 2,
    "Purpura fulminans : germes et conduite ?",
    ["Pneumocoque chez l’asplénique", "Ceftriaxone immédiate", "Antibioprophylaxie des contacts proches"],
    ["Purpura", "Choc"],
    "Germes",
    "Purpura fulminans : méningocoque surtout, le pneumocoque chez l’asplénique, plus rarement streptocoque A, Haemophilus ; ceftriaxone immédiate dès la suspicion ; antibioprophylaxie des contacts proches (rifampicine ou ciprofloxacine) en cas de méningocoque.",
    PF, saisie=multiple("+Pneumocoque chez l’asplénique", "+Ceftriaxone immédiate", "+Antibioprophylaxie des contacts proches", "Listeria du nouveau-né", "Attendre l’hémoculture avant antibiotique")))
C(Carte("sep3-i3-foy1", "158-05", "signes", "Sepsis : recherche du foyer", "multiple", 2,
    "Sepsis : éléments orientant vers le foyer infectieux ?",
    ["Brûlures mictionnelles", "Souffle cardiaque nouveau", "Cathéter en place"],
    ["Fièvre", "Examen"],
    "Foyer",
    "Le foyer se cherche par l’interrogatoire (signes fonctionnels : toux, brûlures mictionnelles, douleur abdominale) et l’examen complet : inflammation cutanée, souffle cardiaque (endocardite), matériel (cathéter, prothèse), syndrome méningé, plaies.",
    SSC, saisie=multiple("+Brûlures mictionnelles", "+Souffle cardiaque nouveau", "+Cathéter en place", "Groupe sanguin", "Couleur des yeux")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("sep3-j3-cau1", "158-11", "etiologies", "Sepsis : infections en cause", "match", 3,
    "Associer chaque terrain à l’infection redoutée",
    ["Appariement"],
    ["Infection", "Choc"],
    "Sepsis",
    "Principales infections responsables de sepsis chez l’adulte : pulmonaire (première cause) puis abdominal et urinaire ; chez l’enfant : purpura fulminans (méningocoque), infections néonatales (streptocoque B, E. coli) ; splénectomisé : pneumocoque, Haemophilus, méningocoque ; infections intra-abdominales en postopératoire.",
    SSC, saisie=appariement(("Adulte en réanimation", "Pneumonie"), ("Splénectomisé", "Pneumocoque"), ("Nouveau-né", "Streptocoque B"), ("Enfant avec purpura extensif", "Méningocoque"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("sep3-m3-atb1", "158-17", "medicaments", "Sepsis : antibiothérapie", "truefalse", 2,
    "Antibiothérapie d’un sepsis : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sepsis", "Antibiotique"],
    "Antibiothérapie",
    "Sepsis communautaire : bêta-lactamine (C3G) adaptée au foyer ; sepsis associé aux soins : couvrir Pseudomonas par une bêta-lactamine à large spectre anti-Pseudomonas + amikacine ± anti-SARM (vancomycine), carbapénème selon risque de BLSE ; puis désescalade vers le spectre le plus étroit selon l’antibiogramme à 48-72 h ; arrêt si infection non confirmée.",
    SSC, saisie=vrai_faux("V Associé aux soins : couvrir Pseudomonas | Associé aux soins : amoxicilline", "V Désescalade à 48-72 h | Élargissement du spectre à 48-72 h", "F Poursuite si infection non confirmée | Arrêt si infection non confirmée")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("sep3-n3-pf1", "158-12", "etiologies", "Purpura fulminans : causes", "unique", 2,
    "Purpura fulminans : germe le plus fréquent ?",
    ["Neisseria meningitidis"],
    ["Purpura", "Sepsis"],
    "Germes",
    "Purpura fulminans : méningocoque surtout, plus rarement pneumocoque (aspléniques), streptocoque A, Haemophilus ; ceftriaxone immédiate dès la suspicion, avant tout examen ; déclaration obligatoire ; antibioprophylaxie des contacts (ciprofloxacine ou rifampicine) et vaccination selon le sérogroupe.",
    PF, saisie=unique("+Neisseria meningitidis", "Streptococcus pneumoniae", "Escherichia coli K1", "Staphylococcus aureus")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("sep3-p3-ger1", "158-12", "etiologies", "Purpura fulminans : germes et prophylaxie", "match", 2,
    "Purpura fulminans : relier chaque situation au germe ou à la mesure",
    ["Appariement"],
    ["Purpura", "Choc"],
    "Causes",
    "Purpura fulminans : méningocoque (Neisseria meningitidis) le plus souvent, pneumocoque surtout chez l’asplénique, plus rarement streptocoque A, Haemophilus ; ceftriaxone immédiate dès la suspicion ; autour d’un cas de méningocoque : déclaration obligatoire, antibioprophylaxie des contacts (rifampicine ou ciprofloxacine) et vaccination selon le sérogroupe.",
    PF, saisie=appariement(("Cause la plus fréquente", "Méningocoque"), ("Patient splénectomisé", "Pneumocoque"), ("Cause plus rare", "Streptocoque A"), ("Contacts d’un cas méningococcique", "Rifampicine ou ciprofloxacine"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("sep3-r3-asp1", "158-02", "etiologies", "Asplénique fébrile : germe", "unique", 2,
    "Asplénique fébrile : bactérie la plus redoutée ?",
    ["Pneumocoque"],
    ["Rate", "Infection"],
    "Germe",
    "Patients à risque de sepsis grave : l’asplénique est exposé aux infections fulminantes à bactéries encapsulées (pneumocoque surtout, méningocoque, Haemophilus) : céphalosporine de 3e génération en urgence ; le neutropénique (fièvre ≥ 38,3 °C) : bêtalactamine active sur Pseudomonas en urgence ; chez l’immunodéprimé, un sepsis grave peut se présenter de façon trompeuse.",
    PILLY, saisie=unique("+Pneumocoque", "Pseudomonas", "Candida", "Legionella")))
C(Carte("sep3-r3-src1", "158-14", "prises-en-charge", "Choc septique : contrôle de la source", "multiple", 2,
    "Choc septique : mesures de contrôle de la source ?",
    ["Drainage d’un abcès", "Ablation de matériel infecté", "Levée d’un obstacle urinaire"],
    ["Infection", "Chirurgie"],
    "Source",
    "Choc septique : première heure : hémocultures, lactates, antibiothérapie probabiliste, cristalloïdes 30 mL/kg, noradrénaline si hypotension persistante (PAM ≥ 65 mmHg) ; contrôle de la source le plus tôt possible : drainage d’un abcès, ablation de matériel infecté, dérivation d’un obstacle urinaire, chirurgie d’une péritonite.",
    SSC, saisie=multiple("+Drainage d’un abcès", "+Ablation de matériel infecté", "+Levée d’un obstacle urinaire", "Corticothérapie à forte dose", "Transfusion de plaquettes")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("sep3-s3-pf1", "158-04", "prises-en-charge", "Purpura fulminans : délai", "unique", 2,
    "Purpura fulminans : moment de l’injection de l’antibiotique ?",
    ["Immédiatement, avant tout transfert"],
    ["Purpura", "Urgence"],
    "Délai",
    "Purpura fulminans : urgence absolue ; injection immédiate d’une céphalosporine de 3e génération (ceftriaxone ou céfotaxime), IV ou à défaut IM dès le domicile, avant tout transfert et sans attendre de prélèvement ; appel du SAMU et transfert médicalisé en réanimation.",
    PF, saisie=unique("+Immédiatement, avant tout transfert", "Après les hémocultures et le bilan réalisés à l’hôpital", "Après la ponction lombaire", "Dans les 6 heures")))
C(Carte("sep3-s3-lac1", "158-06", "biologie", "Choc septique : critère biologique", "unique", 2,
    "Choc septique (Sepsis-3) : critère biologique de la définition ?",
    ["Lactates > 2 mmol/L malgré remplissage"],
    ["Sepsis", "Biologie"],
    "Définition",
    "Choc septique (Sepsis-3) : sepsis nécessitant des vasopresseurs pour maintenir une PAM ≥ 65 mmHg et avec des lactates > 2 mmol/L malgré un remplissage adéquat ; signes d’hypoperfusion : marbrures, extrémités froides, oligurie, confusion ; prise en charge en réanimation, noradrénaline.",
    SEP3, saisie=unique("+Lactates > 2 mmol/L malgré remplissage", "Hyperleucocytose > 12 G/L ou < 4 G/L persistante", "CRP > 100 mg/L", "Procalcitonine > 2 ng/mL")))
C(Carte("sep3-s3-pct1", "158-10", "biologie", "Procalcitonine : usage", "unique", 2,
    "Procalcitonine en réanimation : usage le mieux validé ?",
    ["Aider à arrêter l’antibiothérapie"],
    ["Biomarqueur", "Antibiotique"],
    "Usage",
    "CRP et procalcitonine dans le sepsis : ni l’une ni l’autre ne doit retarder l’antibiothérapie devant un sepsis clinique ; une valeur normale n’élimine pas une infection ; la procalcitonine aide surtout à raccourcir ou arrêter l’antibiothérapie ; intérêt limité en dehors d’une situation de forte probabilité.",
    SSC, saisie=unique("+Aider à arrêter l’antibiothérapie", "Décision de ne jamais traiter un sepsis grave", "Diagnostic de méningite virale", "Mesurer la gravité")))

# --- couverture 2026-12 (vague 52) ---

# --- surapprentissage 2026-12 (S3) ---
C(Carte("sep-ov3-qsofa1", "158-03", "scores", "Calcul du qSOFA", "unique", 4,
    "Pneumonie, FR {22-32}/min, PAS {85-100} mmHg, confusion : score qSOFA ?",
    ["3"],
    ["FR ≥ 22/min", "PAS ≤ 100 mmHg"],
    "Altération de la conscience",
    "qSOFA (1 point chacun) : fréquence respiratoire ≥ 22/min, PAS ≤ 100 mmHg, altération de la conscience (Glasgow < 15) ; un score ≥ 2 chez un patient infecté identifie un risque élevé de mortalité et doit faire rechercher une dysfonction d’organe (SOFA).",
    SEP3, saisie=unique("+3", "2", "1", "0")))
C(Carte("sep-ov3-choc1", "158-01", "maladies", "Définir le choc septique", "unique", 6,
    "{Pyélonéphrite|Pneumonie}, noradrénaline pour PAM 65 mmHg, lactates {3-6} mmol/L : stade ?",
    ["Choc septique"],
    ["Vasopresseurs", "Lactates > 2 mmol/L"],
    "Malgré un remplissage adapté",
    "Sepsis-3 : sepsis = dysfonction d’organe (SOFA ≥ 2) causée par une réponse inappropriée à l’infection ; choc septique = sepsis avec vasopresseurs nécessaires pour une PAM ≥ 65 mmHg et lactates > 2 mmol/L malgré un remplissage adéquat (mortalité > 40 %).",
    SEP3, saisie=unique("+Choc septique", "Sepsis", "Choc cardiogénique", "Bactériémie")))
C(Carte("sep-ov3-nad1", "158-14", "medicaments", "Vasopresseur du choc septique", "unique", 5,
    "Choc septique, PAM {50-60} mmHg malgré le remplissage : traitement ?",
    ["Noradrénaline"],
    ["Vasopresseur", "PAM cible 65 mmHg"],
    "Vasoplégie",
    "Choc septique avec hypotension persistante malgré le remplissage : noradrénaline en première intention (voie veineuse centrale dès que possible, débutable en périphérique), objectif PAM ≥ 65 mmHg ; dobutamine en cas de dysfonction cardiaque associée ; dopamine non recommandée.",
    SSC, saisie=unique("+Noradrénaline", "Dobutamine", "Adrénaline", "Dopamine")))
C(Carte("sep-ov3-hemoc1", "158-07", "prises-en-charge", "Hémocultures avant l’antibiotique", "unique", 7,
    "Fièvre, frissons, PA {80-90}/{45-55}, sans foyer évident : avant l’antibiotique ?",
    ["Hémocultures"],
    ["2 à 3 paires", "Sans retarder le traitement"],
    "Prélèvement microbiologique",
    "Sepsis : hémocultures (2 à 3 paires, soit 4 à 6 flacons) avant la première dose d’antibiotique, sans retarder celui-ci (dans l’heure en cas de choc) ; prélèvements orientés par le foyer (ECBU, prélèvement respiratoire, ponction) ; la PCT ne doit pas retarder le traitement.",
    SSC, saisie=unique("+Hémocultures", "Procalcitonine", "Échocardiographie", "Radiographie thoracique")))
C(Carte("sep-ov3-lact1", "158-06", "biologie", "Hyperlactatémie du sepsis", "unique", 6,
    "Sepsis, PA normale, marbrures, lactates {3,0-6,0} mmol/L : signification ?",
    ["Hypoperfusion tissulaire"],
    ["Contrôle à 2-4 h", "Clairance des lactates"],
    "Métabolisme anaérobie",
    "Hyperlactatémie > 2 mmol/L au cours d’un sepsis : marqueur d’hypoperfusion tissulaire et de gravité, même si la pression artérielle est normale (choc « cryptique ») → remplissage et réévaluation, contrôle des lactates à 2-4 h pour guider la réanimation.",
    SSC, saisie=unique("+Hypoperfusion tissulaire", "Insuffisance hépatique isolée", "Prélèvement mal conservé", "Acidose respiratoire")))
C(Carte("sep-ov3-pct1", "158-10", "prises-en-charge", "PCT normale et choc septique", "unique", 7,
    "Choc septique, PCT normale : conduite ?",
    ["Antibiothérapie sans attendre"],
    ["Dans l’heure", "PCT pour arrêter, pas pour débuter"],
    "Diagnostic clinique",
    "La PCT ne doit ni retarder ni faire renoncer à l’antibiothérapie d’un sepsis ou d’un choc septique (antibiotique dans l’heure) ; son intérêt démontré est d’aider à raccourcir ou arrêter l’antibiothérapie ; la CRP n’a pas de valeur décisionnelle.",
    SSC, saisie=unique("+Antibiothérapie sans attendre", "Attendre un second dosage", "Pas d’antibiotique", "Antibiothérapie si CRP élevée")))
C(Carte("sep-ov3-src1", "158-16", "prises-en-charge", "Pyélonéphrite obstructive : dériver", "unique", 6,
    "Fièvre, colique néphrétique, calcul urétéral, PA {75-90}/{40-50} : urgence ?",
    ["Dérivation des urines"],
    ["Sonde JJ ou néphrostomie", "Contrôle de la source"],
    "Obstacle infecté",
    "Pyélonéphrite obstructive (colique néphrétique fébrile) avec sepsis ou choc : drainage urgent des urines (sonde JJ ou néphrostomie percutanée) associé à l’antibiothérapie ; le traitement du calcul (lithotritie, urétéroscopie) est différé après guérison de l’infection.",
    PILLY, saisie=unique("+Dérivation des urines", "Lithotritie extracorporelle", "Urétéroscopie immédiate", "Antibiothérapie et surveillance")))
C(Carte("sep-ov3-site1", "158-05", "maladies", "Sepsis d’origine biliaire", "unique", 4,
    "Sepsis, ictère, douleur de l’hypochondre droit : site infectieux ?",
    ["Angiocholite"],
    ["Triade de Charcot", "Lithiase de la voie biliaire principale"],
    "Fièvre, douleur puis ictère",
    "Fièvre, douleur de l’hypochondre droit et ictère (triade de Charcot) : angiocholite, le plus souvent sur lithiase de la voie biliaire principale → hémocultures, antibiothérapie (C3G + métronidazole) et drainage biliaire (CPRE) en urgence si sepsis grave ; la cholécystite donne rarement un ictère.",
    PILLY, saisie=unique("+Angiocholite", "Cholécystite aiguë", "Pyélonéphrite", "Pneumonie de la base droite")))
C(Carte("sep-ov3-rem1", "158-14", "prises-en-charge", "Remplissage initial du choc septique", "unique", 5,
    "Choc septique, 70 kg : remplissage initial ?",
    ["2 100 mL de cristalloïdes"],
    ["30 mL/kg", "Dans les 3 premières heures"],
    "Hypovolémie relative",
    "Choc septique : remplissage initial par cristalloïdes (Ringer lactate ou sérum salé isotonique), environ 30 mL/kg dans les 3 premières heures (≈ 2 L pour 70 kg), réévalué selon la réponse hémodynamique ; pas d’hydroxyéthylamidon (toxicité rénale) ; albumine en complément seulement en cas de besoins importants.",
    SSC, saisie=unique("+2 100 mL de cristalloïdes", "700 mL de cristalloïdes", "2 100 mL d’albumine", "500 mL d’hydroxyéthylamidon")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-158-01", "158-03", "signes", "Sepsis", "unique", 5,
    "Définition du sepsis en 2016 : infection et ?",
    ["Défaillance d’organe"],
    ["SOFA ≥ 2", "Réponse dérégulée"],
    "Sémiologie",
    "Sepsis-3 : dysfonction d’organe menaçant le pronostic par réponse dérégulée à l’infection.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Défaillance d’organe", "Hémoculture positive", "Bactériémie", "Frissons")))
C(Carte("v70-158-02", "158-04", "signes", "Purpura", "unique", 4,
    "Comment savoir si une tache rouge est purpurique ?",
    ["Vitropression"],
    ["Ne s’efface pas", "Verre"],
    "Sémiologie",
    "Le purpura ne s’efface pas à la vitropression.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Vitropression", "Grattage", "Froid", "Lampe de Wood")))
C(Carte("v70-158-03", "158-04", "mecanismes", "Purpura", "unique", 5,
    "Purpura fulminans : mécanisme des nécroses ?",
    ["CIVD avec thromboses"],
    ["Endotoxine", "Protéine C consommée"],
    "Repère",
    "L’endotoxine déclenche une CIVD avec thromboses des petits vaisseaux cutanés.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+CIVD avec thromboses", "Fragilité capillaire", "Thrombopénie isolée", "Carence en vitamine C")))
C(Carte("v70-158-04", "158-04", "prises-en-charge", "Purpura", "unique", 5,
    "Enfant fébrile vu au téléphone : que demander aux parents pour la peau ?",
    ["Chercher des taches rouges"],
    ["Déshabiller complètement", "Appel du 15"],
    "Prise en charge",
    "Devant toute fièvre de l’enfant, faire déshabiller et chercher un purpura.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Chercher des taches rouges", "Mesurer la peau", "Appliquer une crème", "Attendre")))
C(Carte("v70-158-05", "158-07", "prises-en-charge", "Sepsis", "unique", 5,
    "Sepsis : combien de paires d’hémocultures avant l’antibiotique ?",
    ["2 à 3"],
    ["En un seul temps possible", "40 à 60 mL"],
    "Nombre",
    "Deux à trois paires, éventuellement en une seule ponction si volume suffisant.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+2 à 3", "4 par heure", "1", "10")))
C(Carte("v70-158-06", "158-07", "prises-en-charge", "Sepsis", "unique", 5,
    "Sepsis sans foyer évident, voie centrale en place : que prélever de plus ?",
    ["Hémoculture sur cathéter"],
    ["Délai différentiel de 2 h", "Porteur de chambre implantable"],
    "Prise en charge",
    "Positivité du cathéter ≥ 2 h avant le sang périphérique : infection liée au cathéter.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Hémoculture sur cathéter", "Lavage alvéolaire", "Biopsie de peau", "Selles")))
C(Carte("v70-158-07", "158-08", "biologie", "Sepsis", "unique", 5,
    "Infection pulmonaire grave hospitalisée : quels antigènes urinaires demander ?",
    ["Légionelle et pneumocoque"],
    ["Urines", "Réponse rapide"],
    "Biologie",
    "Les deux antigènes urinaires sont demandés en cas de pneumonie grave.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Légionelle et pneumocoque", "Mycoplasme et grippe", "Staphylocoque", "Chlamydia")))
C(Carte("v70-158-08", "158-10", "biologie", "Sepsis", "unique", 5,
    "Marqueur qui reflète la gravité et le débit dans le sepsis ?",
    ["Lactate"],
    ["> 2 mmol/L", "Clairance"],
    "Biologie",
    "Le lactate traduit l’hypoperfusion ; sa baisse guide la réanimation.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Lactate", "CRP", "Ferritine", "VS")))
C(Carte("v70-158-09", "158-10", "biologie", "Sepsis", "unique", 5,
    "Procalcitonine élevée sans infection : dans quelle situation ?",
    ["Chirurgie lourde"],
    ["Polytraumatisme, brûlures", "Faux positif"],
    "Biologie",
    "Traumatisme, brûlures, chirurgie majeure, choc cardiogénique élèvent la procalcitonine.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Chirurgie lourde", "Allergie saisonnière", "Constipation", "Migraine")))
C(Carte("v70-158-10", "158-13", "medicaments", "Purpura fulminans", "unique", 5,
    "Purpura fulminans : l’allergie à la pénicilline interdit-elle la ceftriaxone ?",
    ["Non, sauf choc aux céphalosporines"],
    ["Urgence vitale", "Allergie croisée rare"],
    "Principe",
    "L’allergie croisée est rare (< 2 %) : le bénéfice vital l’emporte.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Non, sauf choc aux céphalosporines", "Non, si un test cutané est fait", "Oui, toujours", "Oui, chez l’enfant")))
C(Carte("v70-158-11", "158-13", "sante-publique", "Purpura fulminans", "unique", 5,
    "Purpura fulminans : signalement sanitaire ?",
    ["Sans délai à l’ARS"],
    ["Déclaration obligatoire", "Contacts à traiter"],
    "Santé publique",
    "L’infection invasive à méningocoque se déclare sans délai pour traiter les contacts.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Sans délai à l’ARS", "Aucun", "Dans le mois", "Seulement si décès")))
C(Carte("v70-158-12", "158-14", "medicaments", "Choc septique", "unique", 5,
    "Remplissage initial du choc septique : quel volume ?",
    ["30 mL/kg"],
    ["Cristalloïdes", "3 heures"],
    "Seuil",
    "30 mL/kg de cristalloïdes dans les 3 premières heures, à réévaluer.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+30 mL/kg", "5 mL/kg", "100 mL/kg", "200 mL au total")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-158-13", "158-04", "complications", "Purpura fulminans", "unique", 5,
    "Survivant d’un purpura fulminans : quelle séquelle redouter aux membres ?",
    ["Amputation"],
    ["Nécrose distale", "Thrombose des petits vaisseaux"],
    "Complication",
    "Les nécroses imposent greffes et amputations chez une part importante des survivants.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Amputation", "Lymphœdème", "Paralysie flasque", "Arthrose précoce")))
C(Carte("v70-158-14", "158-14", "medicaments", "Choc septique", "unique", 5,
    "Choc septique : quel soluté de remplissage est proscrit ?",
    ["Amidons"],
    ["Risque rénal", "Colloïdes"],
    "Traitement",
    "Les hydroxyéthylamidons augmentent la dialyse et la mortalité.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Amidons", "Ringer lactate", "Sérum salé isotonique", "Plasma-Lyte")))
C(Carte("v70-158-15", "158-14", "medicaments", "Choc septique", "unique", 7,
    "Choc septique : quelle hormone ajouter si la noradrénaline ne suffit pas ?",
    ["Vasopressine"],
    ["Récepteurs V1", "Épargne de catécholamines"],
    "Traitement",
    "L’adrénaline est l’alternative si le cœur est défaillant.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Vasopressine", "Dobutamine", "Dopamine", "Isoprénaline")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-158-16", "158-03", "signes", "Choc septique", "unique", 6,
    "Choc septique au début : comment sont les extrémités ?",
    ["Chaudes"],
    ["Vasodilatation", "Pression diastolique basse"],
    "Sémiologie",
    "Elles deviennent froides ensuite, avec les marbrures.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Chaudes", "Cyanosées et froides", "Gonflées", "Paralysées")))
C(Carte("v70-158-17", "158-03", "signes", "Choc septique", "unique", 7,
    "Choc septique : que devient la pression diastolique ?",
    ["Elle s’effondre"],
    ["Vasoplégie", "Pincement absent"],
    "Sémiologie",
    "Dans le choc hémorragique, la différentielle se pince.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Elle s’effondre", "Elle monte", "Elle reste stable", "Elle dépasse la systolique")))
C(Carte("v70-158-18", "158-04", "etiologies", "Purpura fulminans", "unique", 7,
    "Purpura fulminans après morsure de chien, sans rate : quel germe ?",
    ["Capnocytophaga"],
    ["Asplénie, alcool", "Flore buccale canine"],
    "Microbiologie",
    "La prophylaxie par amoxicilline-acide clavulanique est systématique.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Capnocytophaga", "Pasteurella", "Bartonella", "Brucella")))
C(Carte("v70-158-19", "158-06", "signes", "Choc septique", "unique", 7,
    "Choc septique : quel seuil de diurèse signe l’hypoperfusion ?",
    ["< 0,5 mL/kg/h"],
    ["Sondage", "Surveillance horaire"],
    "Repère",
    "Chez l’enfant : moins de 1 mL/kg/h.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+< 0,5 mL/kg/h", "< 5 mL/kg/h", "< 10 mL/kg/h", "< 3 mL/kg/h")))
C(Carte("v70-158-20", "158-06", "biologie", "Choc septique", "unique", 7,
    "Sepsis : quel paramètre de coagulation compte dans le SOFA ?",
    ["Plaquettes"],
    ["Moins de 150 G/L", "Un point"],
    "Biologie",
    "Bilirubine, créatinine, PaO2/FiO2 complètent le score.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Plaquettes", "Fibrinogène", "TCA", "D-dimères")))
C(Carte("v70-158-21", "158-10", "mecanismes", "Biomarqueurs", "unique", 7,
    "CRP : où est-elle fabriquée ?",
    ["Foie"],
    ["Stimulée par l’IL-6", "Pic à 48 heures"],
    "Mécanisme",
    "Une cirrhose grave en limite la production.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Foie", "Moelle osseuse", "Rein", "Rate")))
C(Carte("v70-158-22", "158-10", "seuils", "Biomarqueurs", "unique", 7,
    "Procalcitonine en réanimation : quelle baisse permet l’arrêt des antibiotiques ?",
    ["80 %"],
    ["Par rapport au pic", "Ou valeur < 0,5 µg/L"],
    "Proportion",
    "Amélioration clinique indispensable.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+80 %", "5 %", "20 %", "40 %")))
C(Carte("v70-158-23", "158-13", "prises-en-charge", "Purpura fulminans", "unique", 6,
    "Purpura fulminans au cabinet : par quel transport partir ?",
    ["SMUR"],
    ["Réanimation d’emblée", "Appel du 15"],
    "Prise en charge",
    "Le choc peut survenir pendant le trajet.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+SMUR", "Taxi", "Voiture familiale", "Ambulance simple")))
C(Carte("v70-158-24", "158-13", "sante-publique", "Purpura fulminans", "unique", 7,
    "Méningocoque : quels contacts reçoivent la rifampicine ?",
    ["Proches à moins d’un mètre"],
    ["Dans les dix jours avant", "Plus d’une heure"],
    "Santé publique",
    "La ciprofloxacine en dose unique est l’alternative.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Proches à moins d’un mètre", "Tout le quartier", "Tous les soignants", "Aucun")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-158-25", "158-01", "scores", "Sepsis", "unique", 8,
    "Sepsis de l’enfant : quel score le définit depuis 2024 ?",
    ["Phoenix"],
    ["Quatre fonctions", "Au moins 2 points"],
    "Évaluation",
    "Respiratoire, cardiovasculaire, coagulation, neurologique.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Phoenix", "Apgar", "Silverman", "CURB-65")))
C(Carte("v70-158-26", "158-01", "signes", "Sepsis", "unique", 7,
    "Choc septique de l’enfant : quel signe est tardif ?",
    ["Hypotension"],
    ["Vasoconstriction efficace", "Pré-arrêt"],
    "Sémiologie",
    "Ne pas l’attendre pour remplir.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Hypotension", "Tachycardie", "Marbrures", "Temps de recoloration long")))
C(Carte("v70-158-27", "158-07", "biologie", "Sepsis", "unique", 7,
    "Prélèvement à l’ailette : quel flacon d’hémoculture remplir en premier ?",
    ["Aérobie"],
    ["Air de la tubulure", "Puis l’autre"],
    "Exploration",
    "Avec une aiguille et seringue, l’ordre s’inverse.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Aérobie", "Anaérobie", "Citraté", "Fluoré")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-158-28", "158-02", "sante-publique", "Sepsis", "unique", 7,
    "Patient splénectomisé : quel objet emporter toujours avec lui ?",
    ["Carte et antibiotique de réserve"],
    ["Fièvre : première prise immédiate", "Amoxicilline"],
    "Santé publique",
    "Consultation dans la foulée, même si la fièvre cède.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Carte et antibiotique de réserve", "Oxymètre", "Stylo d’adrénaline", "Bandelette urinaire")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-158-29", "158-06", "biologie", "Choc septique", "unique", 7,
    "Choc septique : quelle saturation veineuse reflète l’extraction d’oxygène ?",
    ["ScvO2"],
    ["Cathéter jugulaire interne", "Valeur basse : débit insuffisant"],
    "Biologie",
    "Normale autour de 70 %.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+ScvO2", "PaCO2", "HbCO", "Méthémoglobine")))
C(Carte("v70-158-30", "158-10", "biologie", "Sepsis", "unique", 7,
    "CRP : à quoi sert sa répétition pendant le traitement ?",
    ["Suivre la réponse"],
    ["Baisse attendue après 48 à 72 heures", "Sinon chercher un abcès"],
    "Biologie",
    "Un seul dosage renseigne peu.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Suivre la réponse", "Choisir la molécule", "Identifier le germe", "Prouver le choc")))
C(Carte("v70-158-31", "158-10", "biologie", "Sepsis", "unique", 7,
    "Procalcitonine : dans quelle infection reste-t-elle souvent basse ?",
    ["Virale"],
    ["Freinée par l’interféron", "Seuil 0,25 µg/L"],
    "Biologie",
    "Aide dans les infections respiratoires.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Virale", "Bactérienne invasive", "Paludisme grave", "Pyélonéphrite")))
C(Carte("v70-158-32", "158-14", "medicaments", "Choc septique", "unique", 7,
    "Choc septique : par quelle voie passer la noradrénaline en attendant le cathéter central ?",
    ["Veine périphérique"],
    ["Gros calibre, surveillance", "Quelques heures"],
    "Traitement",
    "Ne pas retarder le vasopresseur.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Veine périphérique", "Voie sous-cutanée", "Voie orale", "Voie rectale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-158-33", "158-09", "biologie", "Sepsis", "unique", 7,
    "Sepsis : quel score chiffre la défaillance d’organes ?",
    ["SOFA"],
    ["Hausse de 2 points", "Six organes"],
    "Évaluation",
    "qSOFA : tri au lit.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+SOFA", "CURB-65", "GCS", "MELD")))
C(Carte("v70-158-34", "158-17", "medicaments", "Sepsis", "unique", 7,
    "Choc septique chez un porteur de BLSE : quelle classe ?",
    ["Carbapénème"],
    ["Méropénem, imipénem", "Désescalade ensuite"],
    "Traitement",
    "Portage connu dans les 3 à 6 mois.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Carbapénème", "Macrolide", "Pénicilline M", "Céphalosporine de 1re génération")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-158-35", "158-03", "signes", "Choc septique", "unique", 7,
    "Sepsis débutant : quel trouble respiratoire précoce sans pneumonie ?",
    ["Polypnée"],
    ["Compense l’acidose", "Critère du qSOFA"],
    "Sémiologie",
    "Souvent le premier signe négligé.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Polypnée", "Apnées", "Anxiété", "Wheezing")))
C(Carte("v70-158-36", "158-04", "maladies", "Purpura fébrile", "unique", 7,
    "Enfant fébrile, pétéchies seulement au visage et au cou, bon état : quelle cause ?",
    ["Toux ou vomissements"],
    ["Territoire cave supérieur", "Pas d’élément nécrotique"],
    "Diagnostic",
    "Surveiller l’apparition d’autres lésions.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Toux ou vomissements", "Méningocoque", "Hémophilie", "Scorbut")))
C(Carte("v70-158-37", "158-07", "biologie", "Sepsis", "unique", 7,
    "Sepsis : quel dosage répéter toutes les deux heures ?",
    ["Lactate artériel"],
    ["Reflet de la perfusion", "Guide le remplissage"],
    "Biologie",
    "Une baisse témoigne d’une réanimation efficace.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Lactate artériel", "Procalcitonine", "D-dimères", "Troponine")))
C(Carte("v70-158-38", "158-07", "signes", "Bactériémie sur cathéter", "unique", 8,
    "Hémocultures sur cathéter et en périphérie : quel écart de temps accuse le cathéter ?",
    ["Plus de 2 heures"],
    ["Flacons prélevés ensemble", "Temps de pousse comparés"],
    "Durée",
    "Le flacon du cathéter pousse en premier.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Plus de 2 heures", "Plus de 12 heures", "Plus de 48 heures", "Moins de 30 minutes")))
C(Carte("v70-158-39", "158-13", "biologie", "Purpura fulminans", "unique", 7,
    "Quel prélèvement cutané peut encore identifier le méningocoque après la ceftriaxone ?",
    ["Biopsie d’une lésion purpurique"],
    ["Culture et PCR", "Reste positif plusieurs heures"],
    "Exploration",
    "La PCR sanguine aide aussi.",
    ("Ministère de la santé · Purpura fulminans", "https://sante.gouv.fr"), saisie=unique("+Biopsie d’une lésion purpurique", "Grattage d’un ongle", "Écouvillon d’aisselle", "Test épicutané")))
C(Carte("v71-158-01", "158-14", "medicaments", "Corticoïde du choc", "unique", 5,
    "Quel corticoïde donne-t-on si la noradrénaline augmente sans effet ?",
    ["Hydrocortisone"],
    ["200 mg par jour", "Choc réfractaire"],
    "Corticoïde",
    "La fludrocortisone lui est souvent associée.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Hydrocortisone", "Dexaméthasone", "Prednisone", "Bétaméthasone")))
C(Carte("v71-158-02", "158-14", "seuils", "Trente fois le poids", "unique", 3,
    "Quel volume de cristalloïdes par kilo au début d’un choc septique ?",
    ["30 mL/kg"],
    ["Trois premières heures", "Réévaluer"],
    "Volume",
    "Balancés plutôt que sérum salé seul.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+30 mL/kg", "3 mL/kg", "100 mL/kg", "250 mL/kg")))
C(Carte("v71-158-03", "158-14", "medicaments", "Soluté banni", "unique", 5,
    "Quel soluté abîme le rein dans le choc septique ?",
    ["Amidon"],
    ["Hydroxyéthylamidon", "Suspendu en Europe"],
    "Soluté",
    "L’albumine se discute après de gros volumes de cristalloïdes.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Amidon", "Ringer", "Sérum salé isotonique", "Bicarbonate isotonique")))
C(Carte("v71-158-04", "158-14", "medicaments", "Hormone et choc", "unique", 5,
    "Quelle hormone post-hypophysaire aide à remonter la PAM dans un choc ?",
    ["Vasopressine"],
    ["0,03 UI/min", "Épargne de noradrénaline"],
    "Hormone",
    "Elle retient aussi l’eau par les récepteurs V2.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Vasopressine", "Ocytocine", "Aldostérone", "Cortisol")))
C(Carte("v71-158-05", "158-01", "mecanismes", "Infection qui déraille", "unique", 4,
    "Qu’est-ce qui sépare un sepsis d’une simple infection ?",
    ["Dysfonction d’organe"],
    ["SOFA augmenté de 2 points", "Réponse dérégulée"],
    "Critère",
    "On n’utilise plus le SIRS pour le définir.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Dysfonction d’organe", "Fièvre élevée", "Hémoculture positive", "Leucocytes élevés")))
C(Carte("v71-158-06", "158-01", "scores", "Score de l’enfant", "unique", 6,
    "Sepsis pédiatrique : quel score a remplacé les anciens critères en 2024 ?",
    ["Phoenix"],
    ["Quatre systèmes", "Deux points suffisent"],
    "Score",
    "Il compte respiration, circulation, coagulation et conscience.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Phoenix", "Apgar", "Glasgow", "PRISM")))
C(Carte("v71-158-07", "158-02", "seuils", "Sous quel chiffre ?", "unique", 2,
    "Après chimiothérapie : sous combien de neutrophiles (G/L) craindre une infection grave ?",
    ["0,5"],
    ["Agranulocytose", "Antibiotique en urgence"],
    "Seuil",
    "Le risque croît encore sous 0,1 G/L.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+0,5", "1,5", "5", "2")))
C(Carte("v71-158-08", "158-02", "medicaments", "Sans attendre les cultures", "unique", 3,
    "À quelle famille appartient la pipéracilline-tazobactam ?",
    ["Bêtalactamine antipyocyanique"],
    ["Pipéracilline-tazobactam ou céfépime", "Hémocultures avant"],
    "Famille",
    "Un aminoside s’ajoute en cas de choc.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Bêtalactamine antipyocyanique", "Macrolide oral", "Glycopeptide seul", "Fluoroquinolone en monothérapie intraveineuse")))
C(Carte("v71-158-09", "158-02", "seuils", "Soixante minutes", "unique", 2,
    "Sepsis avec lactate à 5 : quand injecter l’antibiotique ?",
    ["Dans l’heure"],
    ["Hémocultures avant", "Remplissage en parallèle"],
    "Délai",
    "Chaque heure de retard augmente la mortalité.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Dans l’heure", "Dans les 12 heures", "Dans la journée", "Dans la minute, avant toute perfusion")))
C(Carte("v71-158-10", "158-02", "mecanismes", "Une rate qui a disparu", "unique", 3,
    "Drépanocytaire : pourquoi la pénicilline V chaque jour ?",
    ["Asplénie fonctionnelle"],
    ["Infarctus spléniques répétés", "Germes encapsulés"],
    "Mécanisme",
    "Les infarctus répétés détruisent la rate avant 5 ans.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Asplénie fonctionnelle", "Neutropénie chronique", "Déficit en IgA", "Lymphopénie T")))
C(Carte("v71-158-11", "158-02", "prises-en-charge", "Dans son portefeuille", "unique", 3,
    "Rate retirée après un accident : que remettre au patient à la sortie ?",
    ["Carte et antibiotique de réserve"],
    ["Fièvre : prise immédiate", "Vaccins à jour"],
    "Objet",
    "La fièvre impose une prise immédiate puis les urgences.",
    ("Surviving Sepsis Campaign 2021", "https://doi.org/10.1007/s00134-021-06506-y"), saisie=unique("+Carte et antibiotique de réserve", "Stylo d’adrénaline et corticoïde", "Carnet de transfusion et fer", "Bracelet et anticoagulant")))
C(Carte("v71-158-12", "158-03", "scores", "Le minimum pour s’alarmer", "unique", 2,
    "qSOFA : à partir de combien d’items présents faut-il s’inquiéter ?",
    ["2 critères"],
    ["Trois items en tout", "Score de lit"],
    "Nombre",
    "Fréquence respiratoire, conscience et pression systolique.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+2 critères", "1 critère", "4 critères", "5 critères")))
C(Carte("v71-158-13", "158-03", "mecanismes", "L’infection ne suffit pas", "unique", 3,
    "Angine fébrile sans retentissement : que manque-t-il pour parler de sepsis ?",
    ["Défaillance d’organe"],
    ["SOFA d’au moins 2 points", "Réponse dérégulée"],
    "Critère",
    "La définition ne demande pas d’hémoculture positive.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Défaillance d’organe", "Hémoculture positive", "Fièvre supérieure à 40 °C", "Hyperleucocytose")))
C(Carte("v71-158-14", "158-03", "signes", "Trompeusement bien perfusé", "unique", 4,
    "Vasoplégie débutante d’origine infectieuse : que sent-on en touchant les mains ?",
    ["Mains chaudes"],
    ["Vasodilatation", "Pouls bondissant"],
    "Signe",
    "Les marbrures signent une phase plus tardive.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Mains chaudes", "Mains froides et marbrées", "Mains moites et cyanosées", "Mains raides")))
C(Carte("v71-158-15", "158-03", "signes", "L’écart se creuse", "unique", 4,
    "Vasoplégie d’origine infectieuse, pouls bondissant : comment évolue la pression diastolique ?",
    ["Elle s’effondre"],
    ["Tonus des artérioles", "Pression différentielle large"],
    "Évolution",
    "Elle reflète le tonus des artérioles.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Elle s’effondre", "Elle s’élève la première", "Elle reste stable", "Elle rejoint la systolique")))
C(Carte("v71-158-16", "158-03", "signes", "Des poumons innocents", "unique", 4,
    "Infection urinaire grave, auscultation claire : quel trouble respiratoire précède le choc ?",
    ["Polypnée"],
    ["Compensation de l’acidose lactique", "≥ 22/min"],
    "Trouble",
    "Elle compense l’acidose lactique débutante.",
    ("Sepsis-3 (JAMA 2016)", "https://doi.org/10.1001/jama.2016.0287"), saisie=unique("+Polypnée", "Bradypnée", "Stridor", "Wheezing")))
