"""Item 104 · Sclérose en plaques."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

MCD = ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2")
CEN = ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr")
HAS = ("HAS · Guide ALD sclérose en plaques", "https://www.has-sante.fr")
OPH = ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr")

LOT = Lot(items=[104], theme={104: "neuro"}, icone={104: "brain"}, etiquette={104: "Sclérose en plaques"})
C = LOT.cartes.append

C(Carte("sep-epid", "104-01", "sante-publique", "Épidémiologie de la SEP", "truefalse", 3,
    "Épidémiologie de la sclérose en plaques : vrai ou faux ?",
    ["Femme jeune, gradient nord-sud, première cause de handicap non traumatique du jeune"],
    ["≈ 120 000 patients en France", "Début vers 30 ans"],
    "Terrain",
    "La SEP touche ≈ 120 000 personnes en France, surtout des femmes (sex-ratio ≈ 3), débute vers 30 ans, suit un gradient nord-sud ; c’est la 1re cause de handicap non traumatique du sujet jeune.",
    HAS, saisie=vrai_faux("V Elle touche plus souvent la femme | Elle touche plus souvent l’homme", "V L’âge moyen de début est autour de 30 ans | L’âge moyen de début est autour de 60 ans", "F Elle est plus fréquente près de l’équateur | Elle est plus fréquente loin de l’équateur",
                          "V C’est la première cause de handicap non traumatique du jeune | C’est une cause rare de handicap chez le jeune")))
C(Carte("sep-physio", "104-02", "mecanismes", "Physiopathologie de la SEP", "recall", 3,
    "Mécanisme lésionnel de la sclérose en plaques ?",
    ["Démyélinisation inflammatoire auto-immune", "Démyélinisation", "Inflammation auto-immune du SNC"],
    ["Lymphocytes T et B", "Substance blanche du SNC", "Neurodégénérescence axonale"],
    "Myéline",
    "La SEP est une maladie inflammatoire auto-immune du système nerveux central, avec démyélinisation multifocale et perte axonale progressive ; facteurs génétiques (HLA-DR15) et environnementaux (EBV, tabac, vitamine D).",
    CEN, precisions=[P("Virus le plus associé au risque de SEP ?", ["EBV", "Virus d’Epstein-Barr"])]))
C(Carte("sep-symptomes", "104-03", "signes", "Symptômes révélateurs de la SEP", "multi", 2,
    "Symptômes révélateurs fréquents d’une SEP ?",
    ["NORB, troubles sensitifs, déficit moteur, diplopie, ataxie, troubles urinaires"],
    ["Sujet jeune", "Installation en heures ou jours"],
    "Révélation",
    "Révélation fréquente : névrite optique, troubles sensitifs (paresthésies, signe de Lhermitte), déficit moteur, diplopie, vertige, ataxie, troubles vésico-sphinctériens.",
    CEN, saisie=multiple("+Névrite optique rétrobulbaire", "+Paresthésies d’un membre", "+Diplopie", "Signe de Lasègue",
                         "Crise d’épilepsie inaugurale fréquente", "Aphasie")))
C(Carte("sep-lhermitte", "104-03", "signes", "Signe de Lhermitte", "diagnosis", 3,
    "Décharge électrique le long du rachis à la flexion de la nuque ?",
    ["Signe de Lhermitte", "Lhermitte"],
    ["Atteinte cordonale postérieure cervicale", "SEP", "Non spécifique"],
    "Flexion de nuque",
    "Le signe de Lhermitte traduit une lésion des cordons postérieurs cervicaux, fréquente dans la SEP mais non spécifique.",
    CEN))
C(Carte("sep-uhthoff", "104-03", "signes", "Phénomène d’Uhthoff", "diagnosis", 4,
    "Aggravation transitoire des symptômes à la chaleur ou à l’effort chez une patiente SEP ?",
    ["Phénomène d’Uhthoff", "Uhthoff"],
    ["Bain chaud, fièvre", "Bloc de conduction", "Pas une poussée"],
    "Chaleur",
    "Le phénomène d’Uhthoff est une aggravation transitoire liée à la chaleur (bloc de conduction sur fibres démyélinisées) : ce n’est pas une poussée.",
    CEN))
C(Carte("sep-norb", "104-04", "signes", "Névrite optique rétrobulbaire", "diagnosis", 2,
    "Baisse visuelle unilatérale en quelques jours, douleur à la mobilisation oculaire, fond d’œil normal ?",
    ["Névrite optique rétrobulbaire", "NORB", "Neuropathie optique inflammatoire"],
    ["Femme jeune", "Dyschromatopsie d’axe rouge-vert", "Déficit pupillaire afférent relatif"],
    "Douleur oculaire",
    "La NORB associe baisse d’acuité unilatérale subaiguë, douleur à la mobilisation, dyschromatopsie rouge-vert, scotome central et déficit pupillaire afférent ; fond d’œil normal.",
    OPH, precisions=[P("Signe pupillaire caractéristique ?", ["Déficit pupillaire afférent relatif", "Marcus Gunn", "Signe de Marcus Gunn"])]))
C(Carte("sep-norb-fo", "104-04", "signes", "Sémiologie de la NORB", "truefalse", 3,
    "Névrite optique rétrobulbaire : vrai ou faux ?",
    ["Le patient ne voit rien, le médecin ne voit rien ; douleur et dyschromatopsie"],
    ["Fond d’œil normal", "Atrophie optique secondaire"],
    "Fond d’œil",
    "Dans la NORB, le fond d’œil est normal au début (le patient ne voit rien, le médecin non plus) ; une pâleur papillaire apparaît secondairement.",
    OPH, saisie=vrai_faux("V Le fond d’œil est normal au début | Le fond d’œil montre un œdème papillaire constant au début", "V La mobilisation du globe est douloureuse | La mobilisation du globe est indolore", "F Elle est le plus souvent bilatérale chez l’adulte | Elle est le plus souvent unilatérale chez l’adulte",
                          "F La dyschromatopsie est d’axe bleu-jaune | La dyschromatopsie est d’axe rouge-vert")))
C(Carte("sep-poussee", "104-05", "seuils", "Définition d’une poussée", "range", 2,
    "Durée minimale de symptômes neurologiques définissant une poussée de SEP ?",
    ["24 heures"],
    ["Nouveaux symptômes ou aggravation", "En l’absence de fièvre", "À plus de 30 jours d’une poussée précédente"],
    "Durée",
    "Une poussée : apparition ou aggravation de symptômes neurologiques durant au moins 24 heures, sans fièvre ni infection, à plus de 30 jours de la précédente.",
    MCD, saisie=curseur("Durée minimale", 24, 6, 72, 6, "heures")))
C(Carte("sep-diag", "104-06", "scores", "Critères diagnostiques de SEP", "recall", 2,
    "Deux principes du diagnostic de sclérose en plaques ?",
    ["Dissémination spatiale et temporelle", "Dissémination dans l’espace et le temps"],
    ["Absence de meilleure explication", "IRM", "Bandes oligoclonales"],
    "Critères de McDonald",
    "Le diagnostic repose sur la dissémination dans l’espace et dans le temps des lésions, et l’absence d’autre explication (critères de McDonald 2017).",
    MCD, precisions=[P("Nom des critères diagnostiques ?", ["McDonald", "Critères de McDonald"])]))
C(Carte("sep-dis", "104-14", "imagerie", "Dissémination spatiale et temporelle à l’IRM", "sort", 4,
    "Range chaque critère IRM : dissémination spatiale ou temporelle ?",
    ["Spatiale : lésions dans ≥ 2 zones typiques ; temporelle : lésions d’âges différents"],
    ["Zones : périventriculaire, juxtacorticale, sous-tentorielle, médullaire", "Bandes oligoclonales"],
    "Espace et temps",
    "Dissémination spatiale : ≥ 1 lésion T2 dans ≥ 2 des 4 zones typiques ; temporelle : lésions rehaussées et non rehaussées simultanées, nouvelle lésion au suivi, ou bandes oligoclonales.",
    MCD, saisie=tri("Spatiale", "Temporelle", a=["Lésion périventriculaire et médullaire", "Lésion juxtacorticale et sous-tentorielle"],
                    b=["Prise de gadolinium d’une seule lésion parmi d’autres", "Nouvelle lésion T2 sur l’IRM de suivi"])))
C(Carte("sep-irm", "104-13", "imagerie", "IRM encéphalique et médullaire", "imaging", 1,
    "Examen de première intention devant une suspicion de SEP ?",
    ["IRM cérébrale et médullaire", "IRM encéphalique", "IRM"],
    ["Séquences T2, FLAIR", "Injection de gadolinium", "Moelle cervicale"],
    "Examen clé",
    "L’IRM cérébrale et médullaire avec gadolinium montre les lésions de substance blanche et établit la dissémination ; c’est l’examen clé du diagnostic et du suivi.",
    MCD))
C(Carte("sep-irm-mm", "104-15", "imagerie", "IRM typique de SEP", "truefalse", 4,
    "IRM d’une SEP typique : vrai ou faux ?",
    ["Hypersignaux T2 ovoïdes périventriculaires perpendiculaires aux ventricules"],
    ["Orientation des lésions", "Corps calleux"],
    "Doigts de Dawson",
    "Hypersignaux T2/FLAIR ovoïdes périventriculaires, perpendiculaires aux ventricules (doigts de Dawson), juxtacorticaux, sous-tentoriels, médullaires ; prise de contraste des lésions actives.",
    MCD, saisie=vrai_faux("V Les lésions sont perpendiculaires aux ventricules | Les lésions sont parallèles aux ventricules", "V Le corps calleux est souvent atteint | Le corps calleux est épargné",
                          "F Les lésions actives ne prennent pas le gadolinium | Les lésions actives prennent le gadolinium", "F Une lésion unique suffit au diagnostic | Une lésion unique ne suffit pas au diagnostic")))
C(Carte("sep-pl", "104-10", "biologie", "Bandes oligoclonales", "exam", 3,
    "Anomalie du LCS en faveur d’une SEP ?",
    ["Bandes oligoclonales", "Synthèse intrathécale d’IgG", "Profil oligoclonal"],
    ["Absentes dans le sérum", "Index IgG élevé", "Cellularité < 50"],
    "Immunité locale",
    "La ponction lombaire montre une synthèse intrathécale d’IgG (bandes oligoclonales absentes du sérum) ; elle peut remplacer la dissémination temporelle et écarte d’autres diagnostics.",
    MCD))
C(Carte("sep-pev", "104-10", "imagerie", "Potentiels évoqués visuels", "exam", 4,
    "Examen qui montre une atteinte infraclinique du nerf optique ?",
    ["Potentiels évoqués visuels", "PEV"],
    ["Allongement de la latence P100", "Démyélinisation", "Bilan de NORB"],
    "Latence",
    "Les PEV montrent un allongement de la latence de l’onde P100, témoin d’une démyélinisation du nerf optique, même infraclinique.",
    OPH))
C(Carte("sep-bilan-norb", "104-17", "imagerie", "Bilan d’une NORB", "multi", 3,
    "Examens du bilan ophtalmologique d’une NORB ?",
    ["Acuité visuelle, vision des couleurs, champ visuel, fond d’œil, PEV, OCT"],
    ["Imagerie associée", "Scotome central"],
    "Bilan",
    "Bilan d’une NORB : acuité visuelle, vision des couleurs, réflexes pupillaires, fond d’œil, champ visuel (scotome central), OCT, PEV ; IRM orbitaire et cérébrale.",
    OPH, saisie=multiple("+Champ visuel", "Potentiels évoqués auditifs", "+Vision des couleurs", "+IRM cérébrale et des nerfs optiques",
                         "Angiographie coronaire", "Électromyogramme")))
C(Carte("sep-norb-urgence", "104-18", "prises-en-charge", "NORB : urgence diagnostique", "action", 2,
    "Délai de prise en charge d’une baisse visuelle évoquant une NORB ?",
    ["En urgence", "Avis ophtalmologique et neurologique urgent", "Urgence diagnostique"],
    ["Éliminer un diagnostic différentiel grave", "Corticoïdes si invalidant", "IRM rapide"],
    "Sans attendre",
    "Une NORB menace la vision : bilan en urgence pour éliminer une compression, une neuropathie ischémique (Horton) et rechercher une SEP ; bolus de corticoïdes si invalidant.",
    OPH))
C(Carte("sep-norb-evol", "104-19", "complications", "Évolution d’une NORB", "recall", 4,
    "Évolution habituelle de l’acuité visuelle après une NORB ?",
    ["Récupération en quelques semaines", "Récupération spontanée", "Bonne récupération"],
    ["Corticoïdes accélèrent sans changer le pronostic", "Risque de SEP selon l’IRM", "Pâleur papillaire séquellaire"],
    "Pronostic",
    "La récupération visuelle est habituellement bonne en quelques semaines ; le risque de SEP ultérieure dépend du nombre de lésions IRM.",
    OPH))
C(Carte("sep-norb-ddx", "104-20", "maladies", "Diagnostics différentiels de la NORB", "match", 4,
    "Associe chaque baisse visuelle à fond d’œil normal à sa cause",
    ["Appariement causes de baisse visuelle à FO normal"],
    ["Fond d’œil normal", "Contexte"],
    "Différentiel",
    "NORB : jeune, douleur ; neuropathie optique compressive : progressive ; occlusion de l’artère centrale : brutale indolore (FO anormal ensuite) ; neuropathie toxique ou de Leber : bilatérale.",
    OPH, saisie=appariement(("Femme jeune, douleur à la mobilisation", "Névrite optique"), ("Baisse progressive, exophtalmie", "Compression du nerf optique"),
                            ("Bilatérale, alcool et tabac", "Neuropathie optique toxique"), ("Homme jeune, bilatérale séquentielle, hérédité maternelle", "Neuropathie de Leber"))))
C(Carte("sep-oculaire", "104-16", "signes", "Ophtalmoplégie internucléaire", "diagnosis", 4,
    "Défaut d’adduction d’un œil avec nystagmus de l’œil abducteur, convergence normale ?",
    ["Ophtalmoplégie internucléaire", "OIN", "Atteinte du faisceau longitudinal médian"],
    ["Tronc cérébral", "Bilatérale chez le jeune : SEP", "Diplopie horizontale"],
    "FLM",
    "L’ophtalmoplégie internucléaire (lésion du faisceau longitudinal médian) est évocatrice de SEP chez le sujet jeune, surtout si bilatérale.",
    CEN))
C(Carte("sep-ddx", "104-07", "maladies", "Diagnostics différentiels de la SEP", "multi", 4,
    "Diagnostics à évoquer devant des lésions multifocales de la substance blanche ?",
    ["NMOSD, MOGAD, lupus, sarcoïdose, vascularite, lésions vasculaires"],
    ["Drapeaux rouges", "Anti-aquaporine 4"],
    "Différentiels",
    "Neuromyélite optique (anti-AQP4), MOGAD, lupus, Gougerot-Sjögren, sarcoïdose, Behçet, vascularites, leucopathie vasculaire, carences (B12).",
    CEN, saisie=multiple("+Neuromyélite optique", "+Neurosarcoïdose", "+Lupus systémique", "Carence en vitamine D", "Migraine sans aura", "Hypothyroïdie")))
C(Carte("sep-formes", "104-08", "maladies", "Formes évolutives de la SEP", "match", 3,
    "Associe chaque forme évolutive à sa description",
    ["Appariement formes évolutives"],
    ["Rémittente : 85 % au début", "Progressive : handicap continu"],
    "Évolution",
    "Forme rémittente-récurrente (poussées, 85 % au début) ; secondairement progressive (aggravation continue après une phase rémittente) ; progressive primaire (d’emblée, 15 %).",
    CEN, saisie=appariement(("Poussées suivies de récupération", "Rémittente-récurrente"), ("Aggravation continue après des années de poussées", "Secondairement progressive"),
                            ("Aggravation continue d’emblée", "Progressive primaire"))))
C(Carte("sep-pronostic", "104-09", "complications", "Pronostic de la SEP", "multi", 4,
    "Facteurs de mauvais pronostic d’une SEP ?",
    ["Sexe masculin, début tardif, forme progressive, atteinte motrice ou cérébelleuse, poussées fréquentes"],
    ["Échelle EDSS", "Charge lésionnelle IRM"],
    "Pronostic",
    "Mauvais pronostic : homme, début tardif, forme progressive d’emblée, atteinte motrice, cérébelleuse ou sphinctérienne initiale, poussées rapprochées, charge lésionnelle IRM élevée.",
    CEN, saisie=multiple("+Forme progressive d’emblée", "Début avant 20 ans", "+Atteinte cérébelleuse initiale", "+Poussées rapprochées",
                         "Névrite optique isolée inaugurale", "Sexe féminin")))
C(Carte("sep-poussee-tt", "104-11", "medicaments", "Traitement de la poussée", "treatment", 3,
    "Traitement d’une poussée invalidante de SEP ?",
    ["Bolus de méthylprednisolone", "Corticoïdes IV", "Méthylprednisolone", "Solumédrol"],
    ["1 g/j pendant 3 à 5 jours", "Éliminer une infection", "Accélère la récupération"],
    "Fortes doses",
    "Une poussée invalidante se traite par méthylprednisolone 1 g/j pendant 3 à 5 jours (IV ou per os) après avoir éliminé une infection ; échanges plasmatiques si échec.",
    HAS, precisions=[P("Examen à faire avant le bolus ?", ["Bandelette urinaire", "ECBU", "BU"])]))
C(Carte("sep-fond", "104-11", "medicaments", "Traitements de fond", "recall", 4,
    "Objectif des traitements de fond de la SEP rémittente ?",
    ["Réduire les poussées et le handicap", "Réduire la fréquence des poussées", "Immunomodulation"],
    ["Interférons, tériflunomide", "Natalizumab, anti-CD20", "Risque de LEMP sous natalizumab"],
    "Fond",
    "Les traitements de fond (interféron bêta, tériflunomide, natalizumab, anti-CD20…) réduisent la fréquence des poussées et l’accumulation du handicap ; ils ne guérissent pas.",
    HAS))
C(Carte("sep-complic", "104-12", "complications", "Complications de la SEP", "multi", 3,
    "Complications fréquentes de la SEP évoluée ?",
    ["Troubles vésico-sphinctériens, spasticité, fatigue, dépression, troubles cognitifs, douleurs"],
    ["Infections urinaires", "Handicap moteur"],
    "Complications",
    "Complications : troubles urinaires (infections, rétention), spasticité, fatigue, dépression, troubles cognitifs, douleurs neuropathiques, escarres et thromboses en cas de grabatisation.",
    HAS, saisie=multiple("+Troubles vésico-sphinctériens", "Hyperthermie maligne", "+Dépression", "+Spasticité", "Hypertension intracrânienne", "Épilepsie fréquente")))

LOT.combos += [
    ("Révélation", ["sep-symptomes", "sep-norb", "sep-norb-fo", "sep-lhermitte", "sep-oculaire"]),
    ("Diagnostic", ["sep-diag", "sep-irm", "sep-dis", "sep-pl", "sep-pev"]),
    ("Évolution et traitement", ["sep-poussee", "sep-poussee-tt", "sep-formes", "sep-fond", "sep-complic"]),
]

# --- variantes 2026-12 ---
C(Carte("sep-v-norb", "104-18", "signes", "Névrite optique rétrobulbaire", "multi", 5,
    "Névrite optique rétrobulbaire : signes typiques ?",
    ["Baisse visuelle, douleur à la mobilisation, scotome"],
    ["Fond d’œil normal", "Pupille", "Jeune femme"],
    "Neuropathie optique",
    "La NORB associe une baisse d’acuité visuelle unilatérale d’installation subaiguë, une douleur orbitaire majorée par les mouvements oculaires, un scotome central ou cæcocentral, une dyschromatopsie d’axe rouge-vert et un déficit pupillaire afférent relatif. Le fond d’œil est normal (« le patient ne voit rien, le médecin non plus »). IRM cérébrale et orbitaire en urgence.",
    OPH, saisie=multiple("+Douleur aux mouvements oculaires", "Hémianopsie latérale homonyme", "+Dyschromatopsie rouge-vert", "+Déficit pupillaire afférent", "Œdème papillaire bilatéral", "Diplopie horizontale")))
C(Carte("sep-v2-diag-vf", "104-06", "maladies", "Diagnostic de SEP", "truefalse", 6,
    "Diagnostic de sclérose en plaques : vrai ou faux ?",
    ["Dissémination spatiale et temporelle"],
    ["IRM", "LCS", "McDonald"],
    "Deux disséminations",
    "Le diagnostic repose sur la dissémination spatiale (lésions dans au moins 2 régions typiques : périventriculaire, juxtacorticale, sous-tentorielle, médullaire) et temporelle (poussées successives, ou lésions rehaussées et non rehaussées simultanées, ou nouvelle lésion, ou bandes oligoclonales dans le LCS), après élimination des diagnostics différentiels (critères de McDonald 2017).",
    MCD, saisie=vrai_faux("V Des bandes oligoclonales peuvent remplacer la dissémination temporelle | Les bandes oligoclonales n’ont pas de place dans le diagnostic",
                          "V Il faut éliminer les diagnostics différentiels | Les diagnostics différentiels sont sans importance",
                          "F Une lésion isolée à l’IRM suffit | Plusieurs régions atteintes sont nécessaires")))
C(Carte("sep-v2-diag-arg", "104-06", "maladies", "Arguments du diagnostic de SEP", "multi", 5,
    "Arguments en faveur d’une SEP ?",
    ["Adulte jeune, poussées, lésions IRM typiques"],
    ["Sexe", "Substance blanche", "LCS"],
    "Profil",
    "Arguments : adulte jeune (20-40 ans), femme (3 fois plus), poussées régressives (NORB, myélite partielle, atteinte du tronc cérébral), lésions de la substance blanche à l’IRM (périventriculaires, ovoïdes, perpendiculaires aux ventricules), bandes oligoclonales dans le LCS. Une fièvre, une atteinte systémique ou un début après 50 ans font douter.",
    CEN, saisie=multiple("+Femme de 30 ans", "+Lésions périventriculaires", "+Bandes oligoclonales", "Fièvre élevée", "Début à 75 ans", "Méningite purulente")))
C(Carte("sep-v2-oph", "104-16", "signes", "Signes ophtalmologiques de la SEP", "match", 6,
    "Associe chaque signe ophtalmologique de la SEP à sa lésion.",
    ["NORB : nerf optique ; OIN : faisceau longitudinal médian"],
    ["Tronc cérébral", "Oculomotricité", "Vision"],
    "Topographie",
    "Signes ophtalmologiques de la SEP : névrite optique rétrobulbaire (nerf optique), ophtalmoplégie internucléaire (faisceau longitudinal médian : défaut d’adduction homolatéral et nystagmus de l’œil abducteur, convergence conservée), paralysie du VI, nystagmus (atteinte vestibulaire ou cérébelleuse), uvéite intermédiaire.",
    OPH, saisie=appariement(("Névrite optique", "Nerf optique"), ("Ophtalmoplégie internucléaire", "Faisceau longitudinal médian"), ("Diplopie horizontale par paralysie oculomotrice", "Nerf abducens"))))
C(Carte("sep-v2-oin", "104-16", "signes", "Ophtalmoplégie internucléaire", "truefalse", 6,
    "Ophtalmoplégie internucléaire : vrai ou faux ?",
    ["Défaut d’adduction, convergence conservée"],
    ["Nystagmus", "Bilatérale", "Jeune"],
    "Tronc cérébral",
    "L’ophtalmoplégie internucléaire (lésion du faisceau longitudinal médian) associe un défaut d’adduction de l’œil homolatéral à la lésion dans le regard latéral et un nystagmus de l’œil abducteur, avec convergence conservée. Bilatérale chez un sujet jeune, elle est très évocatrice de SEP ; chez le sujet âgé, d’une cause vasculaire.",
    OPH, saisie=vrai_faux("V Bilatérale chez un jeune, elle évoque une SEP | Bilatérale chez un jeune, elle écarte une SEP",
                          "V L’œil abducteur présente un nystagmus | L’œil abducteur est immobile",
                          "F La convergence est abolie | La convergence est conservée")))
C(Carte("sep-v2-norb-urg", "104-18", "prises-en-charge", "NORB : urgence", "truefalse", 6,
    "Névrite optique rétrobulbaire : vrai ou faux ?",
    ["Urgence diagnostique, IRM rapide"],
    ["Corticoïdes", "Pronostic visuel", "Diagnostic différentiel"],
    "Rapidité",
    "Une NORB menace le pronostic visuel et impose un bilan urgent : examen ophtalmologique, IRM cérébrale et orbitaire (lésions de SEP, hypersignal du nerf optique), recherche d’une NMO (anti-AQP4) ou d’une MOGAD (anti-MOG). Les bolus de méthylprednisolone accélèrent la récupération sans changer le pronostic final ; NMO et MOGAD exigent un traitement rapide.",
    OPH, saisie=vrai_faux("V Les anti-AQP4 sont recherchés | Les anti-AQP4 sont inutiles",
                          "V Les bolus accélèrent la récupération | Les bolus aggravent la récupération",
                          "F La NORB peut attendre une consultation programmée | La NORB impose un bilan urgent")))
C(Carte("sep-v2-poussee", "104-05", "maladies", "Poussée de SEP", "single", 6,
    "Aggravation transitoire de symptômes anciens lors d’une fièvre, cédant en quelques heures. Qualification ?",
    ["Pseudo-poussée"],
    ["Uhthoff", "Chaleur", "Infection"],
    "Pas une poussée",
    "Une poussée est l’apparition, la réapparition ou l’aggravation de symptômes neurologiques durant plus de 24 heures, à distance de 30 jours d’une poussée précédente, en l’absence de fièvre ou d’infection. Une aggravation transitoire liée à la chaleur, à l’effort ou à la fièvre (phénomène d’Uhthoff) est une pseudo-poussée : traiter la cause (infection urinaire).",
    CEN, saisie=unique("+Pseudo-poussée", "Poussée sévère", "Forme progressive", "AVC")))
C(Carte("sep-v2-norb-signes", "104-04", "signes", "Signes de NORB", "sort", 5,
    "Classe ces éléments : typiques ou atypiques d’une NORB de SEP ?",
    ["Typique : douleur, unilatérale ; atypique : bilatérale, sans douleur"],
    ["Œdème papillaire", "Récupération", "Œil"],
    "Signaux d’alerte",
    "NORB typique de SEP : baisse visuelle unilatérale sur quelques jours, douleur à la mobilisation oculaire, dyschromatopsie, scotome central, déficit pupillaire afférent, fond d’œil normal, récupération en quelques semaines. Atypique (évoquer NMO, MOGAD, ischémie, compression) : bilatérale, indolore, œdème papillaire important, absence de récupération.",
    OPH, saisie=tri("Typique", "Atypique", a=["Douleur à la mobilisation", "Atteinte unilatérale", "Récupération en quelques semaines"], b=["Atteinte bilatérale simultanée", "Absence de récupération"])))
C(Carte("sep-w-diag-dit", "104-06", "signes", "Dissémination temporelle", "single", 6,
    "Lésions IRM d’âges différents après une première poussée : critère rempli ?",
    ["Dissémination temporelle"],
    ["Prise de contraste", "Lésions anciennes", "Chronologie"],
    "Âges lésionnels",
    "La coexistence de lésions rehaussées par le gadolinium et de lésions non rehaussées sur la même IRM affirme la dissémination temporelle (McDonald 2017). La dissémination spatiale exige ≥ 2 des 4 zones typiques.",
    MCD, saisie=unique("+Dissémination temporelle", "Dissémination spatiale", "Forme progressive primaire", "Critère de progression clinique sur un an")))
C(Carte("sep-w-diag-bo", "104-06", "biologie", "LCS dans la SEP", "single", 6,
    "Argument du LCS pouvant remplacer la dissémination temporelle ?",
    ["Bandes oligoclonales"],
    ["Ponction lombaire", "Immunoglobulines", "Électrophorèse"],
    "Synthèse intrathécale",
    "Depuis McDonald 2017, la présence de bandes oligoclonales spécifiques du LCS peut remplacer la dissémination temporelle. Le LCS est en général peu cellulaire (< 50 éléments) et la protéinorachie modérée.",
    MCD, saisie=unique("+Bandes oligoclonales", "Hyperprotéinorachie à 3 g/L", "Pléiocytose à polynucléaires", "Hypoglycorachie franche avec lactates élevés")))
C(Carte("sep-w-oin-lesion", "104-16", "signes", "Ophtalmoplégie internucléaire", "single", 6,
    "Ophtalmoplégie internucléaire : structure lésée ?",
    ["Faisceau longitudinal médian"],
    ["Tronc cérébral", "Adduction", "Nystagmus"],
    "Connexion des noyaux",
    "L’ophtalmoplégie internucléaire traduit une lésion du faisceau longitudinal médian : défaut d’adduction de l’œil homolatéral, nystagmus de l’œil abducteur, convergence conservée. Bilatérale chez un sujet jeune, elle évoque fortement une SEP.",
    CEN, saisie=unique("+Faisceau longitudinal médian", "Nerf oculomoteur commun", "Noyau du nerf abducens", "Chiasma optique et bandelettes optiques")))
C(Carte("sep-w-oph-vf", "104-16", "signes", "Atteintes oculaires de la SEP", "truefalse", 6,
    "Atteintes oculaires de la SEP : vrai ou faux ?",
    ["NORB, OIN, paralysies oculomotrices, nystagmus"],
    ["Diplopie", "Vision", "Tronc cérébral"],
    "Atteintes multiples",
    "La SEP peut atteindre le nerf optique (NORB), le faisceau longitudinal médian (OIN, souvent bilatérale), les nerfs oculomoteurs (surtout le VI) et les voies cérébelleuses ou vestibulaires (nystagmus).",
    CEN, saisie=vrai_faux("V Une OIN bilatérale du sujet jeune évoque une SEP | Une OIN bilatérale du sujet jeune évoque un AVC",
                          "V Une paralysie du VI peut révéler une SEP | Une paralysie du VI écarte une SEP",
                          "V Un nystagmus peut traduire une atteinte cérébelleuse | Un nystagmus traduit une atteinte rétinienne")))
C(Carte("sep-w-norb-irm", "104-18", "imagerie", "Bilan d’une NORB", "single", 6,
    "NORB récente : examen d’imagerie à obtenir rapidement ?",
    ["IRM cérébrale et des orbites"],
    ["Gadolinium", "Nerf optique", "Encéphale"],
    "Lésions associées",
    "Devant une NORB, l’IRM cérébrale et orbitaire avec injection est réalisée rapidement : elle confirme l’atteinte du nerf optique, recherche des lésions de démyélinisation et écarte une compression.",
    OPH, saisie=unique("+IRM cérébrale et des orbites", "Angiographie à la fluorescéine", "Électrorétinogramme", "Scanner des sinus sans injection en différé")))
C(Carte("sep-w-norb-urg-vf", "104-18", "prises-en-charge", "Baisse visuelle à fond d’œil normal", "truefalse", 6,
    "Baisse visuelle aiguë à fond d’œil normal : vrai ou faux ?",
    ["Urgence diagnostique"],
    ["Délai", "Pupille", "Récupération"],
    "Pronostic visuel",
    "Une baisse visuelle aiguë, même à fond d’œil normal, impose un examen ophtalmologique rapide : la NORB est une urgence diagnostique (pronostic visuel, NMO, compression). Un déficit pupillaire afférent relatif est attendu du côté atteint.",
    OPH, saisie=vrai_faux("V Elle impose un examen ophtalmologique rapide | Elle autorise un examen ophtalmologique dans 3 mois",
                          "V Une NORB atypique fait évoquer une NMO | Une NORB atypique fait évoquer une migraine",
                          "V Un déficit pupillaire afférent relatif est attendu | Un myosis bilatéral serré est attendu")))
C(Carte("sep-w-poussee-delai", "104-05", "seuils", "Poussées distinctes", "value", 6,
    "Délai minimal séparant deux poussées distinctes de SEP ?",
    ["30 jours"],
    ["Intervalle", "Épisodes", "Indépendance"],
    "Deux événements",
    "Une poussée dure au moins 24 heures, sans fièvre ; deux poussées sont distinctes si elles débutent à au moins 30 jours d’intervalle.",
    CEN, saisie=curseur("Délai (jours)", 30, 1, 90, 1, "jours")))
C(Carte("sep-w-poussee-vf", "104-05", "signes", "Définition d’une poussée", "truefalse", 6,
    "Poussée de SEP : vrai ou faux ?",
    ["Symptômes de 24 h ou plus, sans fièvre"],
    ["Durée", "Infection", "Chaleur"],
    "Définition clinique",
    "Poussée : symptômes neurologiques nouveaux ou aggravés durant au moins 24 h, en l’absence de fièvre ou d’infection. Une aggravation transitoire à la chaleur ou à l’effort est un phénomène d’Uhthoff, pas une poussée.",
    CEN, saisie=vrai_faux("V Elle dure au moins 24 heures | Elle dure moins d’une heure",
                          "V Elle survient hors d’un épisode fébrile | Elle survient pendant un épisode fébrile",
                          "V Une aggravation à la chaleur relève du phénomène d’Uhthoff | Une aggravation à la chaleur définit une poussée")))
C(Carte("sep-w-norb-dyschr", "104-04", "signes", "Signes de NORB", "single", 6,
    "Trouble de la vision des couleurs typique d’une NORB ?",
    ["Dyschromatopsie d’axe rouge-vert"],
    ["Ishihara", "Acquis", "Nerf optique"],
    "Trouble acquis",
    "La NORB donne une dyschromatopsie acquise d’axe rouge-vert, un scotome central ou cæcocentral, une douleur à la mobilisation oculaire et un déficit pupillaire afférent relatif, avec un fond d’œil normal.",
    OPH, saisie=unique("+Dyschromatopsie d’axe rouge-vert", "Achromatopsie congénitale", "Daltonisme héréditaire", "Vision colorée normale avec halos lumineux colorés")))
C(Carte("sep-w-norb-scotome", "104-04", "signes", "Champ visuel de la NORB", "single", 6,
    "Déficit du champ visuel typique d’une NORB ?",
    ["Scotome central"],
    ["Macula", "Faisceau", "Acuité"],
    "Fixation",
    "Le faisceau papillo-maculaire étant le plus atteint, la NORB donne un scotome central ou cæcocentral. Une hémianopsie latérale homonyme oriente vers une lésion rétrochiasmatique.",
    OPH, saisie=unique("+Scotome central", "Hémianopsie latérale homonyme", "Quadranopsie supérieure", "Rétrécissement concentrique tubulaire du champ")))
C(Carte("sep-w-ddx-nmo", "104-07", "maladies", "Diagnostic différentiel de la SEP", "single", 6,
    "Myélite étendue sur plus de 3 vertèbres et NORB sévère : diagnostic ?",
    ["NMOSD (anti-aquaporine 4)"],
    ["Anticorps", "Neuromyélite", "Moelle"],
    "Sérologie spécifique",
    "Une myélite longitudinalement étendue (≥ 3 segments vertébraux) avec NORB sévère ou bilatérale évoque une neuromyélite optique (NMOSD, anticorps anti-aquaporine 4) ou une MOGAD : certains traitements de la SEP l’aggravent.",
    CEN, saisie=unique("+NMOSD (anti-aquaporine 4)", "SEP rémittente typique", "Sclérose latérale amyotrophique", "Myélopathie cervicarthrosique dégénérative chronique")))
C(Carte("sep-w-norb-toxique", "104-20", "maladies", "Baisse visuelle à fond d’œil normal", "single", 6,
    "Baisse visuelle bilatérale progressive, alcoolotabagisme, scotome cæcocentral : diagnostic ?",
    ["Neuropathie optique toxique"],
    ["Carence vitaminique", "Éthylisme", "Symétrie"],
    "Évolution lente",
    "Une baisse visuelle bilatérale, progressive et symétrique avec scotome cæcocentral chez un alcoolotabagique évoque une neuropathie optique toxique ou carentielle. La NORB est unilatérale, rapide et douloureuse.",
    OPH, saisie=unique("+Neuropathie optique toxique", "NORB de SEP", "Dégénérescence maculaire liée à l’âge", "Occlusion de l’artère centrale de la rétine")))
C(Carte("sep-w-sympt-multi", "104-03", "signes", "Symptômes révélateurs de SEP", "multi", 6,
    "Symptômes révélateurs possibles d’une SEP ?",
    ["Sensitifs, diplopie, urinaires"],
    ["Paresthésies", "Fréquent", "Jeune adulte"],
    "Multifocalité",
    "Une SEP peut se révéler par des troubles sensitifs (les plus fréquents), une NORB, un déficit moteur, une diplopie, un syndrome cérébelleux ou des troubles vésico-sphinctériens. Un syndrome méningé fébrile ou une aphasie brutale isolée orientent ailleurs.",
    CEN, saisie=multiple("+Troubles sensitifs", "+Diplopie", "+Troubles urinaires", "Syndrome méningé fébrile", "Aphasie brutale isolée du sujet âgé")))
C(Carte("sep-w-fatigue", "104-03", "signes", "Symptômes de la SEP", "single", 6,
    "Symptôme invalidant très fréquent de la SEP, souvent méconnu ?",
    ["Fatigue"],
    ["Quotidien", "Invisible", "Handicap"],
    "Plainte fréquente",
    "La fatigue touche la majorité des patients atteints de SEP, souvent dès le début, et pèse sur la vie professionnelle ; elle est à rechercher systématiquement avec les troubles cognitifs, urinaires et la dépression.",
    HAS, saisie=unique("+Fatigue", "Hyperacousie", "Hypersomnie", "Prurit diffus nocturne féroce")))
C(Carte("sep-w-irm-vf", "104-13", "imagerie", "IRM dans la SEP", "truefalse", 6,
    "IRM dans la suspicion de SEP : vrai ou faux ?",
    ["Encéphale et moelle, avec injection"],
    ["Prise de contraste", "Activité", "Référence"],
    "Examen clé",
    "L’IRM encéphalique et médullaire avec injection de gadolinium est l’examen de référence : elle montre les lésions, leur dissémination et leur activité (prise de contraste). Le scanner a peu d’intérêt.",
    HAS, saisie=vrai_faux("V L’IRM médullaire complète le bilan | L’IRM médullaire n’a pas sa place",
                          "V Le gadolinium repère les lésions actives | Le gadolinium repère les lésions anciennes",
                          "V Le scanner a peu d’intérêt | Le scanner est l’examen de référence")))
C(Carte("sep-w-dis-spat", "104-14", "seuils", "Dissémination spatiale", "single", 6,
    "McDonald 2017 : dissémination spatiale, nombre minimal de zones IRM atteintes ?",
    ["2 zones sur 4"],
    ["Périventriculaire", "Juxtacortical", "Médullaire"],
    "Critères diagnostiques",
    "Dissémination spatiale : ≥ 1 lésion T2 dans au moins 2 des 4 zones typiques (périventriculaire, corticale ou juxtacorticale, sous-tentorielle, médullaire).",
    MCD, saisie=unique("+2 zones sur 4", "1 zone sur 4", "3 zones sur 4", "4 zones sur 4 avec prise de contraste")))
C(Carte("sep-w-pev", "104-17", "methodologie", "Bilan d’une NORB", "single", 6,
    "Examen montrant un allongement de latence de l’onde P100 ?",
    ["Potentiels évoqués visuels"],
    ["Conduction", "Démyélinisation", "Nerf optique"],
    "Électrophysiologie",
    "Les potentiels évoqués visuels montrent un allongement de la latence de l’onde P100, témoin de la démyélinisation du nerf optique, même après récupération clinique. L’OCT mesure l’épaisseur des fibres rétiniennes.",
    OPH, saisie=unique("+Potentiels évoqués visuels", "Électrorétinogramme", "Électroencéphalogramme", "Tomographie par cohérence optique maculaire")))
C(Carte("sep-w-irm-dawson", "104-15", "imagerie", "IRM de SEP typique", "single", 6,
    "Hypersignaux T2 ovoïdes perpendiculaires aux ventricules : nom ?",
    ["Doigts de Dawson"],
    ["Corps calleux", "Veines", "Éponyme"],
    "Topographie périventriculaire",
    "Les doigts de Dawson sont des lésions ovoïdes périventriculaires perpendiculaires aux ventricules, centrées sur une veinule, typiques de la SEP, souvent au contact du corps calleux.",
    MCD, saisie=unique("+Doigts de Dawson", "Signe du hot cross bun", "Lésions en cocarde", "Leucoaraïose vasculaire confluente diffuse")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("sep-y-sy1", "104-03", "signes", "Signe de Lhermitte", "single", 5,
    "Signe de Lhermitte : lésion responsable ?",
    ["Cordons postérieurs cervicaux"],
    ["Moelle", "Nuque", "Proprioception"],
    "Topographie",
    "Le signe de Lhermitte (décharge électrique le long du rachis et des membres à la flexion de la nuque) traduit une lésion des cordons postérieurs de la moelle cervicale.",
    CEN, saisie=unique("+Cordons postérieurs cervicaux", "Nerf optique et chiasma", "Racine nerveuse lombaire L5 isolée", "Cervelet et vermis")))
C(Carte("sep-y-sy2", "104-03", "mecanismes", "Phénomène d’Uhthoff", "single", 6,
    "Phénomène d’Uhthoff : mécanisme ?",
    ["Bloc de conduction des fibres démyélinisées"],
    ["Chaleur", "Myéline", "Transitoire"],
    "Mécanisme",
    "L’élévation de la température (effort, bain chaud, fièvre) aggrave transitoirement le bloc de conduction sur les fibres démyélinisées : aggravation réversible des symptômes, sans nouvelle poussée.",
    CEN, saisie=unique("+Bloc de conduction des fibres démyélinisées", "Nouvelle plaque inflammatoire active", "Hypoglycémie induite par l’effort physique prolongé", "Ischémie cérébrale transitoire d’effort")))
C(Carte("sep-y-sy3", "104-03", "signes", "Orientation ailleurs", "truefalse", 5,
    "Symptômes révélateurs d’une SEP : vrai ou faux ?",
    ["Vrai"],
    ["Fièvre", "Langage", "Vessie"],
    "Drapeaux",
    "Troubles sensitifs, NORB, déficit moteur, diplopie, ataxie et troubles vésico-sphinctériens révèlent fréquemment une SEP ; un syndrome méningé fébrile ou une aphasie brutale isolée orientent ailleurs. Fatigue et troubles cognitifs sont à rechercher.",
    MCD, saisie=vrai_faux("V Les troubles vésico-sphinctériens sont fréquents | Les troubles vésico-sphinctériens excluent une SEP",
                          "V Un syndrome méningé fébrile oriente ailleurs | Un syndrome méningé fébrile est typique de la SEP",
                          "V La fatigue est très fréquente | La fatigue est exceptionnelle")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("sep-j-dd1", "104-07", "biologie", "NMOSD : anticorps", "single", 6,
    "NMOSD : anticorps diagnostique ?",
    ["Anti-aquaporine 4"],
    ["Canal hydrique", "Astrocyte", "Sérum"],
    "Biologie",
    "Diagnostics différentiels de la SEP : NMOSD (anti-aquaporine 4 ; myélite longitudinalement étendue sur ≥ 3 segments vertébraux, NORB sévère), MOGAD (anti-MOG), lupus, sarcoïdose, vascularites, carence en B12, lésions vasculaires.",
    MCD, saisie=unique("+Anti-aquaporine 4", "Anti-NMDA", "Anti-acétylcholine", "Anti-GQ1b")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("sep-h-pou1", "104-11", "medicaments", "SEP : poussée", "truefalse", 5,
    "Poussée de sclérose en plaques : vrai ou faux ?",
    ["Infection éliminée avant bolus"],
    ["Méthylprednisolone", "Plasma"],
    "Traitement",
    "Poussée invalidante : bolus de méthylprednisolone IV (ou per os à forte dose) 3 à 5 jours, après avoir éliminé une infection (pseudo-poussée) ; échanges plasmatiques si échec. Les corticoïdes accélèrent la récupération sans modifier le pronostic à long terme.",
    MCD, saisie=vrai_faux("V Une infection peut mimer une poussée | Une infection ne peut pas mimer une poussée",
                          "V Les échanges plasmatiques se discutent après échec | Les échanges plasmatiques se font en première intention",
                          "F Les corticoïdes modifient le pronostic à long terme | Les corticoïdes accélèrent seulement la récupération")))
C(Carte("sep-h-dg1", "104-06", "signes", "SEP : drapeaux rouges", "multi", 5,
    "Éléments faisant douter d’une SEP ?",
    ["Début après 50 ans", "Fièvre", "Atteinte du système nerveux périphérique"],
    ["Dissémination", "Diagnostic différentiel"],
    "Diagnostic",
    "Diagnostic : dissémination spatiale (≥ 2 des 4 zones typiques à l’IRM) et temporelle (ou bandes oligoclonales), sans meilleure explication. Font douter : début après 50 ans, fièvre, syndrome inflammatoire, atteinte périphérique, évolution atypique.",
    MCD, saisie=multiple("+Début après 50 ans", "+Fièvre", "+Atteinte du système nerveux périphérique", "Névrite optique unilatérale", "Femme jeune")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("sep-g-norb1", "104-20", "signes", "NORB : douleur", "single", 5,
    "Baisse visuelle unilatérale, fond d’œil normal, douleur aux mouvements oculaires : diagnostic ?",
    ["Névrite optique rétrobulbaire"],
    ["Mobilisation", "Jeune femme"],
    "Diagnostic",
    "Baisse d’acuité à fond d’œil normal : NORB (douleur aux mouvements oculaires, déficit pupillaire afférent, femme jeune, SEP), neuropathie toxique (bilatérale, progressive), occlusion de l’artère centrale au tout début, cause fonctionnelle.",
    OPH, saisie=unique("+Névrite optique rétrobulbaire", "Occlusion de l’artère centrale", "Glaucome chronique à angle ouvert", "Décollement de rétine périphérique")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("sep-e-pev1", "104-10", "imagerie", "PEV : anomalie", "single", 5,
    "SEP : anomalie des potentiels évoqués visuels ?",
    ["Allongement de la latence P100"],
    ["Démyélinisation", "Nerf optique", "Infraclinique"],
    "Anomalie",
    "Les PEV montrent un allongement de la latence de l’onde P100, témoin d’une démyélinisation du nerf optique, même infraclinique ; la PL montre une synthèse intrathécale d’IgG (bandes oligoclonales).",
    MCD, saisie=unique("+Allongement de la latence P100", "Baisse d’amplitude isolée", "Tracé normal", "Pointes-ondes")))
C(Carte("sep-e-pl1", "104-10", "biologie", "LCS : index IgG", "single", 5,
    "SEP : anomalie quantitative du LCS ?",
    ["Index IgG élevé"],
    ["Intrathécale", "Ponction lombaire", "Immunoglobulines"],
    "Anomalie",
    "La PL montre une synthèse intrathécale d’IgG : index IgG élevé et bandes oligoclonales absentes du sérum ; cellularité modérée (< 50/mm³), protéinorachie normale ou peu élevée.",
    MCD, saisie=unique("+Index IgG élevé", "Glycorachie basse", "Protéinorachie > 2 g/L", "Pléiocytose > 500/mm³")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("sep-b-norb1", "104-17", "biologie", "PEV dans la NORB", "single", 4,
    "NORB : anomalie des potentiels évoqués visuels ?",
    ["Allongement de latence"],
    ["Démyélinisation", "Persistant"],
    "Électrophysiologie",
    "Bilan d’une NORB : acuité visuelle, réflexes pupillaires (déficit afférent relatif), champ visuel (scotome central ou cæcocentral), fond d’œil souvent normal, PEV : allongement de latence de l’onde P100, témoin de la démyélinisation du nerf optique, persistant même après récupération clinique ; l’OCT mesure l’épaisseur des fibres rétiniennes ; IRM cérébrale et orbitaire.",
    OPH, saisie=unique("+Allongement de latence", "Amplitude augmentée", "Tracé normal", "Absence d’onde de façon définitive")))
C(Carte("sep-b-norb2", "104-17", "signes", "Champ visuel de la NORB", "single", 5,
    "NORB : atteinte du champ visuel typique ?",
    ["Scotome central"],
    ["Fibres maculaires", "Faisceau"],
    "Champ",
    "Scotome central ou cæcocentral par atteinte du faisceau maculaire.",
    OPH, saisie=unique("+Scotome central", "Hémianopsie latérale homonyme", "Quadranopsie supérieure", "Rétrécissement concentrique tubulaire")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("sep-n-evo1", "104-08", "maladies", "Forme rémittente", "single", 4,
    "SEP : forme la plus fréquente au début ?",
    ["Rémittente"],
    ["Poussées", "85 %"],
    "Forme",
    "Formes évolutives : rémittente (poussées-rémissions, 85 % au début), secondairement progressive (après plusieurs années), progressive primaire (15 %, aggravation d’emblée).",
    MCD, saisie=unique("+Rémittente", "Progressive primaire", "Secondairement progressive", "Fulminante")))
C(Carte("sep-n-evo2", "104-08", "maladies", "Forme progressive primaire", "single", 5,
    "SEP progressive primaire : fréquence ?",
    ["≈ 15 %"],
    ["D’emblée", "Âge"],
    "Fréquence",
    "La forme progressive primaire (aggravation d’emblée sans poussée) représente environ 15 % des SEP, avec un début plus tardif.",
    CEN, saisie=unique("+≈ 15 %", "≈ 85 %", "≈ 50 %", "≈ 1 %")))
C(Carte("sep-n-cpl1", "104-12", "complications", "Complications de la SEP", "multiple", 4,
    "Complications de la SEP ?",
    ["Infections urinaires", "Escarres", "Rétention urinaire", "Thromboses"],
    ["Grabatisation", "Vessie"],
    "Complications",
    "Complications : troubles vésico-sphinctériens (rétention, infections urinaires), escarres, spasticité, douleurs, dépression, fatigue, thromboses en cas de grabatisation.",
    HAS, saisie=multiple("+Infections urinaires", "+Escarres", "+Rétention urinaire", "+Thromboses", "Insuffisance hépatique", "Hypercalcémie")))
C(Carte("sep-n-dis1", "104-14", "imagerie", "Dissémination temporelle", "single", 4,
    "SEP : dissémination temporelle sur une seule IRM ?",
    ["Lésions rehaussées et non rehaussées"],
    ["Gadolinium", "Simultanées"],
    "Critère",
    "Dissémination spatiale (McDonald 2017) : lésions dans ≥ 2 des 4 zones (périventriculaire, corticale ou juxtacorticale, sous-tentorielle, médullaire). Dissémination temporelle : lésions rehaussées et non rehaussées simultanées, nouvelle lésion sur une IRM ultérieure, ou bandes oligoclonales dans le LCS.",
    MCD, saisie=unique("+Lésions rehaussées et non rehaussées", "Lésion rehaussée isolée", "Lésion médullaire isolée", "Atrophie cérébrale")))
C(Carte("sep-n-dis2", "104-14", "biologie", "Bandes oligoclonales", "single", 5,
    "McDonald 2017 : élément du LCS remplaçant la dissémination temporelle ?",
    ["Bandes oligoclonales"],
    ["Synthèse intrathécale", "IgG"],
    "LCS",
    "Depuis 2017, des bandes oligoclonales dans le LCS peuvent remplacer la dissémination temporelle.",
    MCD, saisie=unique("+Bandes oligoclonales", "Hyperprotéinorachie", "Pléiocytose > 50", "Glycorachie basse")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("sep-m-norb1", "104-19", "maladies", "NORB et risque de SEP", "single", 5,
    "Névrite optique isolée : facteur prédictif de SEP ?",
    ["Lésions à l’IRM cérébrale"],
    ["Démyélinisation", "Substance blanche"],
    "Facteur",
    "Après une névrite optique rétrobulbaire, le risque de SEP ultérieure dépend du nombre de lésions IRM de la substance blanche (faible si IRM normale, élevé si lésions).",
    OPH, saisie=unique("+Lésions à l’IRM cérébrale", "Acuité visuelle initiale", "Douleur oculaire", "Âge au diagnostic")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("sep-r-irm1", "104-13", "imagerie", "IRM dans la SEP", "multiple", 4,
    "SEP : apports de l’IRM ?",
    ["Dissémination spatiale", "Dissémination temporelle", "Activité inflammatoire"],
    ["Gadolinium", "McDonald"],
    "Imagerie",
    "IRM cérébrale et médullaire : établit la dissémination spatiale (lésions périventriculaires, juxtacorticales, sous-tentorielles, médullaires) et temporelle (prise de contraste et lésions non rehaussées simultanées, ou nouvelle lésion), évalue leur activité ; élimine les diagnostics différentiels.",
    MCD, saisie=multiple("+Dissémination spatiale", "+Dissémination temporelle", "+Activité inflammatoire", "Mesure de la vitesse de conduction", "Dosage des bandes oligoclonales")))
C(Carte("sep-r-phy1", "104-02", "mecanismes", "Physiopathologie de la SEP", "truefalse", 4,
    "Physiopathologie de la SEP : vrai ou faux ?",
    ["Évaluer"],
    ["Auto-immune", "Myéline"],
    "Mécanismes",
    "Maladie inflammatoire auto-immune du système nerveux central : démyélinisation focale et perte axonale progressive (handicap) ; facteurs génétiques (HLA-DR15) et environnementaux (EBV, déficit en vitamine D, tabac, latitude).",
    CEN, saisie=vrai_faux("V Atteinte du système nerveux central | Atteinte du système nerveux périphérique", "V HLA-DR15 associé | HLA-B27 associé", "V Perte axonale responsable du handicap | Perte axonale absente", "V Infection à EBV comme facteur | Infection à EBV comme facteur protecteur")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("sep-t-irm1", "104-15", "imagerie", "IRM typique de SEP", "multiple", 4,
    "IRM de SEP : localisations typiques ?",
    ["Périventriculaires", "Juxtacorticales", "Sous-tentorielles", "Médullaires"],
    ["Veinule", "McDonald"],
    "Imagerie",
    "Hypersignaux T2/FLAIR ovoïdes, centrés sur une veinule, typiques de la SEP : périventriculaires, juxtacorticaux ou corticaux, sous-tentoriels, médullaires (critères de McDonald 2017) ; prise de contraste des lésions actives.",
    MCD, saisie=multiple("+Périventriculaires", "+Juxtacorticales", "+Sous-tentorielles", "+Médullaires", "Noyaux gris exclusifs", "Sous-corticales ponctiformes")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("sep-l-epi1", "104-01", "seuils", "Épidémiologie de la SEP", "truefalse", 3,
    "SEP : chiffres français, vrai ou faux ?",
    ["Évaluer"],
    ["Démyélinisation", "France"],
    "Épidémiologie",
    "La SEP touche ≈ 120 000 personnes en France, avec un sex-ratio ≈ 3 femmes pour 1 homme et un début entre 20 et 40 ans ; gradient nord-sud ; première cause de handicap non traumatique du sujet jeune.",
    HAS, saisie=vrai_faux("V ≈ 120 000 personnes en France | ≈ 12 000 personnes en France", "V ≈ 3 femmes pour 1 homme | ≈ 3 hommes pour 1 femme", "V Début entre 20 et 40 ans | Début après 60 ans")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("sep-q2-nmo1", "104-07", "maladies", "Différentiels de la SEP", "match", 4,
    "Diagnostic différentiel de la SEP et indice : appariez.",
    ["Appariement"],
    ["Myéline", "Indice"],
    "Différentiel",
    "NMOSD (anticorps anti-aquaporine 4) : myélite longitudinalement étendue sur ≥ 3 segments vertébraux, NORB sévère ; certains traitements de la SEP l’aggravent. MOGAD : anticorps anti-MOG. Maladies systémiques : Gougerot-Sjögren, lupus, sarcoïdose. Carences (B12), infections.",
    MCD, saisie=appariement(("NMOSD", "Anticorps anti-aquaporine 4"), ("Carence en B12", "Sclérose combinée"), ("Sarcoïdose", "Granulome sans nécrose"))))
C(Carte("sep-q2-norb1", "104-20", "signes", "NORB ou autre baisse visuelle", "truefalse", 3,
    "Névrite optique rétrobulbaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Nerf optique"],
    "NORB",
    "NORB : baisse d’acuité unilatérale en quelques jours, douleur aux mouvements oculaires, déficit pupillaire afférent relatif, fond d’œil normal (d’où « rétrobulbaire »), dyschromatopsie d’axe rouge-vert. À distinguer d’une occlusion de l’artère centrale (brutale indolore, FO anormal ensuite).",
    OPH, saisie=vrai_faux("V Douleur aux mouvements oculaires | Indolore en règle", "V Déficit pupillaire afférent | Pupille normale", "V Unilatérale le plus souvent | Bilatérale le plus souvent")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("sep-r2-pl1", "104-10", "biologie", "SEP : PL et potentiels évoqués", "truefalse", 3,
    "Ponction lombaire et potentiels évoqués dans la SEP : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Myéline", "LCR"],
    "Examens",
    "La ponction lombaire montre une synthèse intrathécale d’IgG (bandes oligoclonales) ; elle peut remplacer la dissémination temporelle (McDonald 2017) et écarte d’autres diagnostics. Les potentiels évoqués visuels montrent un allongement de latence, témoin d’une démyélinisation du nerf optique, parfois infraclinique.",
    MCD, saisie=vrai_faux("V Bandes oligoclonales | Hyperprotéinorachie massive", "V PL remplace la dissémination temporelle | PL remplace l’IRM", "V PEV : latence allongée | PEV : amplitude augmentée")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("sep-u2-pou1", "104-11", "medicaments", "Poussée et traitement de fond de SEP", "match", 3,
    "Associer chaque traitement à sa place dans la SEP.",
    ["Appariement"],
    ["Démyélinisation", "Rechutes"],
    "Stratégie",
    "Poussée invalidante : méthylprednisolone IV ou per os à forte dose (1 g/j pendant 3 à 5 jours) ; elle accélère la récupération sans modifier le pronostic. Les traitements de fond réduisent les poussées : première ligne (interféron bêta, tériflunomide, diméthylfumarate), forte efficacité (natalizumab, anti-CD20…).",
    CEN, saisie=appariement(("Méthylprednisolone 1 g/j", "Poussée"), ("Interféron bêta", "Fond, première ligne"), ("Natalizumab", "Fond, forte efficacité"))))
C(Carte("sep-u2-norb1", "104-19", "complications", "Pronostic d’une NORB", "unique", 3,
    "Après une névrite optique rétrobulbaire, facteur prédictif de SEP ultérieure ?",
    ["Lésions de substance blanche à l’IRM"],
    ["Nerf optique", "Femme jeune"],
    "Imagerie",
    "Après une névrite optique rétrobulbaire, le risque de SEP ultérieure dépend du nombre de lésions IRM de la substance blanche : faible si IRM normale, élevé s’il existe des lésions démyélinisantes. La récupération visuelle est habituellement bonne en quelques semaines.",
    CEN, saisie=unique("+Lésions de substance blanche à l’IRM", "Sévérité de la baisse d’acuité", "Douleur à la mobilisation du globe oculaire", "Âge de survenue")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 32) ---
C(Carte("sep-z2-norb1", "104-18", "medicaments", "Bolus de corticoïdes dans la NORB", "unique", 3,
    "NORB : effet des bolus de méthylprednisolone ?",
    ["Récupération plus rapide"],
    ["Nerf", "Vision"],
    "Corticoïdes",
    "Les bolus de méthylprednisolone accélèrent la récupération visuelle sans changer le pronostic final ; les NORB atypiques (NMOSD, MOGAD) exigent un traitement rapide. IRM cérébrale et orbitaire avec injection réalisée rapidement : elle confirme l’atteinte du nerf optique et recherche des lésions de SEP.",
    CEN, saisie=unique("+Récupération plus rapide", "Pronostic final transformé", "Récupération visuelle retardée", "Récidives supprimées")))
C(Carte("sep-z2-mcd1", "104-06", "imagerie", "Dissémination spatiale IRM", "match", 3,
    "Associer chaque notion IRM de SEP à sa définition.",
    ["Appariement"],
    ["Myéline", "IRM"],
    "McDonald",
    "Critères de McDonald 2017 : dissémination spatiale si lésions dans ≥ 2 des 4 zones typiques (périventriculaire, juxtacorticale/corticale, sous-tentorielle, médullaire) ; dissémination temporelle si coexistence de lésions rehaussées par le gadolinium et non rehaussées simultanées, ou nouvelle lésion, ou bandes oligoclonales ; absence d’autre explication.",
    MCD, saisie=appariement(("Dissémination spatiale", "Au moins 2 zones sur 4"), ("Dissémination temporelle", "Lésions rehaussées et non rehaussées"), ("Bandes oligoclonales", "Synthèse intrathécale d’IgG"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("sep-b3-nmo1", "104-07", "prises-en-charge", "NMOSD : traitements de la SEP", "unique", 3,
    "NMOSD : particularité vis-à-vis des traitements de la SEP ?",
    ["Certains l’aggravent"],
    ["Myélite", "Aquaporine"],
    "Particularité",
    "Diagnostics différentiels de la SEP : NMOSD (anticorps anti-aquaporine 4, myélite longitudinalement étendue sur ≥ 3 segments vertébraux avec NORB sévère ; certains traitements de la SEP l’aggravent), MOGAD, sarcoïdose, lupus, Gougerot-Sjögren, carences en B12, leucopathies vasculaires.",
    MCD, saisie=unique("+Certains l’aggravent", "Ils sont efficaces à l’identique", "Ils sont indispensables", "Ils sont sans effet")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("sep-c3-norb1", "104-19", "maladies", "NORB : risque de SEP", "unique", 2,
    "NORB isolée avec IRM cérébrale normale : risque de SEP ultérieure ?",
    ["Faible"],
    ["Névrite", "SEP"],
    "Pronostic",
    "Après une névrite optique rétrobulbaire : récupération visuelle en quelques semaines dans la majorité des cas ; risque de SEP élevé s’il existe des lésions démyélinisantes à l’IRM cérébrale, faible si IRM normale.",
    MCD, saisie=unique("+Faible", "Très élevé", "Certain à 5 ans", "Nul")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("sep-d3-lcs1", "104-10", "biologie", "SEP : LCS", "multiple", 2,
    "LCS d’une SEP : anomalies attendues ?",
    ["Bandes oligoclonales", "Index IgG élevé", "Cellularité modérée"],
    ["Ponction lombaire", "Démyélinisation"],
    "Anomalies",
    "La ponction lombaire montre une synthèse intrathécale d’IgG (bandes oligoclonales absentes du sérum, index IgG élevé), une cellularité modérée (< 50 éléments), une protéinorachie normale ou peu élevée ; elle écarte d’autres diagnostics ; les potentiels évoqués visuels montrent un allongement de la latence de la P100, même infraclinique ; critères de McDonald 2017.",
    MCD, saisie=multiple("+Bandes oligoclonales", "+Index IgG élevé", "+Cellularité modérée", "Hyperprotéinorachie > 2 g/L", "Glycorachie effondrée")))
C(Carte("sep-d3-oct1", "104-17", "imagerie", "NORB : OCT", "unique", 2,
    "NORB : intérêt de l’OCT ?",
    ["Mesure de l’épaisseur des fibres rétiniennes"],
    ["Nerf optique", "Rétine"],
    "Intérêt",
    "Bilan d’une NORB : acuité visuelle, vision des couleurs (dyschromatopsie d’axe rouge-vert), réflexe photomoteur (déficit afférent relatif), champ visuel (scotome central ou cæcocentral par atteinte du faisceau maculaire), fond d’œil (normal ou œdème papillaire), potentiels évoqués visuels (allongement de latence de la P100, témoin de la démyélinisation du nerf optique, persistant même après récupération clinique) ; l’OCT mesure l’épaisseur des fibres rétiniennes ; IRM cérébrale et orbitaire.",
    OPH, saisie=unique("+Mesure de l’épaisseur des fibres rétiniennes", "Mesure de la latence de la P100", "Mesure de la pression intraoculaire", "Étude de la vision des couleurs sur l’axe rouge-vert")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("sep-e3-form1", "104-08", "maladies", "SEP : formes évolutives", "match", 2,
    "Forme de SEP et définition : appariez.",
    ["Appariement"],
    ["SEP", "Évolution"],
    "Formes",
    "Modes évolutifs de la SEP : rémittente (poussées avec récupération, ≈ 85 % au début), secondairement progressive (aggravation progressive après une phase rémittente), progressive primaire (aggravation d’emblée, ≈ 15 %, début plus tardif) ; syndrome cliniquement isolé : premier épisode évocateur ; syndrome radiologiquement isolé : lésions IRM sans symptôme.",
    CEN, saisie=appariement(("Rémittente", "Poussées puis récupération"), ("Secondairement progressive", "Aggravation après phase rémittente"), ("Progressive primaire", "Aggravation d’emblée"), ("Syndrome radiologiquement isolé", "Lésions IRM sans symptôme"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("sep-g3-mog1", "104-07", "maladies", "SEP : diagnostic différentiel inflammatoire", "match", 3,
    "Maladie et anticorps ou marqueur : appariez.",
    ["Appariement"],
    ["Myéline", "Différentiel"],
    "Marqueurs",
    "Diagnostics différentiels de la SEP : NMOSD (anti-aquaporine 4 : névrite optique sévère, myélite étendue), MOGAD (anti-MOG : ADEM, névrite optique), lupus (anticorps antinucléaires), sarcoïdose (enzyme de conversion), maladie de Lyme (sérologie), carence en vitamine B12 (sclérose combinée).",
    MCD, saisie=appariement(("NMOSD", "Anti-aquaporine 4"), ("MOGAD", "Anti-MOG"), ("Neurosarcoïdose", "Enzyme de conversion"), ("Sclérose combinée de la moelle", "Vitamine B12"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("sep-h3-norb1", "104-19", "maladies", "NORB : évolution", "truefalse", 2,
    "Névrite optique rétrobulbaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "SEP"],
    "Pronostic",
    "Après une névrite optique rétrobulbaire, la récupération visuelle est habituellement bonne en quelques semaines ; le risque de SEP ultérieure dépend du nombre de lésions IRM de la substance blanche : risque élevé s’il existe des lésions démyélinisantes à l’IRM cérébrale.",
    CEN, saisie=vrai_faux("V Récupération visuelle habituellement bonne | Récupération visuelle habituellement mauvaise", "V Risque de SEP selon les lésions IRM | Risque de SEP selon l’âge au diagnostic", "F IRM normale : risque de SEP élevé | IRM normale : risque de SEP faible")))
C(Carte("sep-h3-pron1", "104-09", "maladies", "SEP : facteurs de mauvais pronostic", "multiple", 2,
    "SEP : facteurs de mauvais pronostic ?",
    ["Début tardif", "Forme progressive d’emblée", "Charge lésionnelle IRM élevée"],
    ["Cerveau", "Myéline"],
    "Pronostic",
    "Mauvais pronostic de la SEP : sexe masculin, début tardif, forme progressive d’emblée, atteinte motrice ou cérébelleuse initiale, poussées fréquentes au début, charge lésionnelle IRM élevée.",
    CEN, saisie=multiple("+Début tardif", "+Forme progressive d’emblée", "+Charge lésionnelle IRM élevée", "Névrite optique isolée inaugurale", "Sexe féminin")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("sep-i3-norb2", "104-17", "signes", "NORB : bilan ophtalmologique", "multiple", 3,
    "NORB : anomalies au bilan ophtalmologique ?",
    ["Dyschromatopsie d’axe rouge-vert", "Scotome cæcocentral", "Latence de l’onde P100 allongée"],
    ["Œil", "Nerf"],
    "Bilan",
    "Bilan d’une NORB : baisse d’acuité, déficit afférent relatif, dyschromatopsie d’axe rouge-vert, scotome central ou cæcocentral par atteinte du faisceau maculaire ; PEV : allongement de latence de l’onde P100, témoin de la démyélinisation, persistant même après récupération clinique ; OCT : épaisseur des fibres rétiniennes.",
    OPH, saisie=multiple("+Dyschromatopsie d’axe rouge-vert", "+Scotome cæcocentral", "+Latence de l’onde P100 allongée", "Œdème papillaire bilatéral de stase", "Hypertonie oculaire")))
C(Carte("sep-i3-pl1", "104-10", "biologie", "SEP : ponction lombaire et PEV", "truefalse", 3,
    "Ponction lombaire et PEV dans la SEP : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Myéline", "LCS"],
    "Examens",
    "Ponction lombaire : cellularité modérée (< 50 éléments), synthèse intrathécale d’IgG (bandes oligoclonales), utile aux critères de McDonald 2017 (dissémination temporelle) et écarte d’autres diagnostics ; PEV : allongement de latence, témoin d’une démyélinisation du nerf optique, même infraclinique.",
    MCD, saisie=vrai_faux("V Bandes oligoclonales | Pic monoclonal sérique", "V PEV anormaux même infracliniques | PEV anormaux après une NORB clinique seulement", "F Cellularité > 500 éléments | Cellularité < 50 éléments")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("sep-j3-comp1", "104-12", "complications", "SEP : complications", "multiple", 2,
    "Sclérose en plaques : complications au long cours ?",
    ["Troubles vésico-sphinctériens", "Troubles cognitifs", "Spasticité"],
    ["Myéline", "Handicap"],
    "Complications",
    "Complications : troubles vésico-sphinctériens (infections urinaires), troubles cognitifs, fatigue, dépression, spasticité, douleurs, troubles sexuels, escarres et thromboses en cas de handicap moteur.",
    CEN, saisie=multiple("+Troubles vésico-sphinctériens", "+Troubles cognitifs", "+Spasticité", "Insuffisance hépatique", "Hyperthyroïdie")))
C(Carte("sep-j3-mcd1", "104-14", "scores", "SEP : dissémination", "truefalse", 3,
    "Critères de McDonald 2017 : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Myéline", "IRM"],
    "Dissémination",
    "McDonald 2017 : dissémination spatiale (lésions dans ≥ 2 des 4 zones : périventriculaire, corticale ou juxtacorticale, sous-tentorielle, médullaire) et temporelle (lésions rehaussées et non rehaussées simultanées ou nouvelle lésion au suivi) ; depuis 2017 des bandes oligoclonales dans le LCS peuvent remplacer la dissémination temporelle.",
    MCD, saisie=vrai_faux("V Bandes oligoclonales remplaçant la dissémination temporelle | Bandes oligoclonales remplaçant la dissémination spatiale", "V Zone corticale ou juxtacorticale comptée | Zone corticale exclue", "F Nouvelle lésion au suivi sans valeur | Nouvelle lésion au suivi : dissémination temporelle")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("sep-k3-norb1", "104-18", "signes", "Névrite optique rétrobulbaire", "multiple", 2,
    "NORB : signes cliniques ?",
    ["Douleur aux mouvements oculaires", "Dyschromatopsie rouge-vert", "Baisse visuelle subaiguë unilatérale"],
    ["Œil", "Myéline"],
    "NORB",
    "La NORB associe une baisse d’acuité visuelle unilatérale d’installation subaiguë, une douleur orbitaire majorée par les mouvements oculaires, une dyschromatopsie d’axe rouge-vert, un déficit pupillaire afférent relatif ; IRM orbitaire avec injection réalisée rapidement ; les bolus de méthylprednisolone accélèrent la récupération sans changer le pronostic final ; NMO et MOGAD exigent un traitement rapide.",
    OPH, saisie=multiple("+Douleur aux mouvements oculaires", "+Dyschromatopsie rouge-vert", "+Baisse visuelle subaiguë unilatérale", "Œdème papillaire bilatéral de stase", "Œil rouge avec sécrétions")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("sep-n3-norb1", "104-19", "maladies", "NORB : évolution", "unique", 2,
    "Après une névrite optique rétrobulbaire : facteur prédictif principal de SEP ?",
    ["Le nombre de lésions IRM de la substance blanche"],
    ["Œil", "IRM"],
    "Pronostic",
    "Après une névrite optique rétrobulbaire, le risque de SEP ultérieure dépend du nombre de lésions IRM de la substance blanche : faible si IRM normale, élevé (> 50 % à 15 ans) si plusieurs lésions ; la récupération visuelle est habituellement bonne en quelques semaines ; une NORB sévère bilatérale évoque une neuromyélite optique.",
    MCD, saisie=unique("+Le nombre de lésions IRM de la substance blanche", "La sévérité initiale de la baisse d’acuité", "La présence d’une douleur à la mobilisation oculaire", "L’âge de survenue de la névrite optique")))
C(Carte("sep-n3-ddx1", "104-07", "maladies", "SEP : diagnostics différentiels", "match", 2,
    "Associer chaque tableau à la maladie à évoquer devant une suspicion de SEP",
    ["Appariement"],
    ["Myéline", "IRM"],
    "Différentiels",
    "Diagnostics différentiels de la SEP : neuromyélite optique (myélite longitudinalement étendue sur ≥ 3 segments vertébraux, névrite optique sévère ou bilatérale, anticorps anti-aquaporine 4 ; certains traitements de la SEP l’aggravent), MOGAD, maladies systémiques (lupus, Gougerot-Sjögren, sarcoïdose), carence en B12 (sclérose combinée), infections (Lyme, VIH, syphilis), leucoencéphalopathies vasculaires.",
    CEN, saisie=appariement(("Myélite sur 4 segments vertébraux", "Neuromyélite optique"), ("Syndrome sec, anti-SSA", "Gougerot-Sjögren"), ("Sclérose combinée de la moelle", "Carence en vitamine B12"), ("Uvéite, adénopathies hilaires", "Sarcoïdose"))))
C(Carte("sep-n3-pro1", "104-09", "maladies", "SEP : pronostic", "multiple", 2,
    "Sclérose en plaques : facteurs de mauvais pronostic ?",
    ["Sexe masculin", "Forme progressive d’emblée", "Poussées fréquentes au début", "Charge lésionnelle IRM élevée"],
    ["Myéline", "Évolution"],
    "Pronostic",
    "Mauvais pronostic : sexe masculin, début tardif, forme progressive d’emblée, atteinte motrice, cérébelleuse ou sphinctérienne initiale, poussées fréquentes au début avec récupération incomplète, charge lésionnelle IRM élevée ; espérance de vie peu réduite, handicap variable, amélioré par les traitements de fond.",
    MCD, saisie=multiple("+Sexe masculin", "+Forme progressive d’emblée", "+Poussées fréquentes au début", "+Charge lésionnelle IRM élevée", "Névrite optique inaugurale isolée", "Sexe féminin")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("sep-o3-ba1", "104-20", "signes", "Baisse d’acuité à fond d’œil normal", "match", 2,
    "Associer chaque baisse visuelle à fond d’œil initialement normal à sa cause",
    ["Appariement"],
    ["Vision", "Fond d’œil"],
    "Diagnostic",
    "Baisse d’acuité à fond d’œil normal : NORB (baisse d’acuité unilatérale en quelques jours, douleur à la mobilisation oculaire, dyschromatopsie d’axe rouge-vert, scotome central) ; occlusion de l’artère centrale de la rétine au tout début (brutale, FO anormal ensuite) ; neuropathie optique ischémique postérieure ; atteinte rétrochiasmatique ; une baisse visuelle bilatérale sans lésion évoque aussi une cause toxique ou une cause fonctionnelle.",
    OPH, saisie=appariement(("Baisse en quelques jours, douleur oculaire", "NORB"), ("Baisse brutale indolore puis rétine blanche", "Occlusion artérielle rétinienne"), ("Baisse bilatérale progressive chez un alcoolo-tabagique", "Neuropathie optique toxique"), ("Examen normal, incohérences", "Cause fonctionnelle"))))

# --- couverture 2026-12 (vague 48) ---
C(Carte("sep-p3-norb1", "104-19", "maladies", "NORB : évolution", "truefalse", 2,
    "NORB : forme bilatérale sévère et risque à long terme, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vision", "Démyélinisation"],
    "Évolution",
    "Après une névrite optique rétrobulbaire, l’acuité visuelle récupère en quelques semaines dans la majorité des cas ; le risque de SEP ultérieure dépend surtout des lésions de la substance blanche à l’IRM cérébrale (> 50 % à 15 ans si IRM anormale, faible si IRM normale) ; une NORB sévère bilatérale ou avec mauvaise récupération évoque une neuromyélite optique.",
    OPH, saisie=vrai_faux("V NORB sévère bilatérale : évoquer une NMO | NORB sévère bilatérale : typique de SEP", "V IRM anormale : risque de SEP > 50 % à 15 ans | IRM anormale : risque de SEP < 5 % à 15 ans", "V Récupération visuelle en quelques semaines | Cécité définitive habituelle")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("sep-r3-cor1", "104-18", "medicaments", "NORB : bolus de corticoïdes", "truefalse", 2,
    "Névrite optique rétrobulbaire : bolus de corticoïdes et formes urgentes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf optique", "Corticoïdes"],
    "Traitement",
    "NORB : urgence diagnostique, IRM orbitaire avec injection réalisée rapidement (elle confirme l’atteinte du nerf optique) et IRM cérébrale ; les bolus de méthylprednisolone accélèrent la récupération visuelle sans changer le pronostic final ; les NORB des NMOSD (anti-AQP4) et MOGAD exigent un traitement rapide.",
    MCD, saisie=vrai_faux("V Bolus : récupération plus rapide | Bolus : récupération ralentie", "V Bolus : pronostic final inchangé | Bolus : pronostic final amélioré", "V Anti-AQP4 ou anti-MOG : traitement rapide | Anti-AQP4 : simple surveillance")))
C(Carte("sep-r3-lhe1", "104-03", "signes", "Signe de Lhermitte", "unique", 2,
    "Signe de Lhermitte : description ?",
    ["Décharge le long du rachis à la flexion du cou"],
    ["Moelle", "Cou"],
    "Lhermitte",
    "Symptômes révélateurs de la SEP : NORB, troubles sensitifs, déficit moteur, diplopie, ataxie, troubles sphinctériens ; signe de Lhermitte : décharge électrique le long du rachis à la flexion du cou (lésion cordonale postérieure cervicale) ; la fatigue touche la majorité des patients et est à rechercher systématiquement avec les troubles cognitifs ; une aphasie brutale isolée oriente ailleurs.",
    MCD, saisie=unique("+Décharge le long du rachis à la flexion du cou", "Raideur méningée avec flexion des genoux à la flexion du cou", "Baisse visuelle à l’effort", "Tremblement intentionnel")))
C(Carte("sep-r3-fo1", "104-04", "signes", "NORB : fond d’œil", "unique", 2,
    "NORB à la phase aiguë : aspect habituel du fond d’œil ?",
    ["Normal"],
    ["Nerf optique", "Fond d’œil"],
    "Fond d’œil",
    "Névrite optique rétrobulbaire : baisse visuelle unilatérale en quelques jours, douleur à la mobilisation du globe, scotome central (le faisceau papillo-maculaire étant le plus atteint), dyschromatopsie d’axe rouge-vert, déficit pupillaire afférent relatif ; fond d’œil normal à la phase aiguë, une pâleur papillaire apparaît secondairement ; une hémianopsie latérale homonyme oriente vers une lésion rétrochiasmatique.",
    OPH, saisie=unique("+Normal", "Œdème papillaire hémorragique majeur", "Pâleur papillaire", "Hémorragies rétiniennes")))
C(Carte("sep-r3-age1", "104-06", "maladies", "SEP : âge de début", "unique", 2,
    "Sclérose en plaques : âge habituel de début ?",
    ["20 à 40 ans"],
    ["Démyélinisation", "Âge"],
    "Épidémiologie",
    "Arguments du diagnostic de SEP : adulte jeune (20-40 ans), femme, poussées et dissémination spatiale (atteinte du nerf optique, du tronc cérébral, de la moelle) et temporelle à l’IRM selon les critères de McDonald 2017, bandes oligoclonales dans le LCS, et l’absence d’autre explication.",
    MCD, saisie=unique("+20 à 40 ans", "Avant 10 ans", "60 à 80 ans", "Après 50 ans")))
C(Carte("sep-r3-uve1", "104-16", "signes", "SEP : uvéite", "unique", 2,
    "Sclérose en plaques : type d’uvéite associée ?",
    ["Uvéite intermédiaire"],
    ["Œil", "Démyélinisation"],
    "Uvéite",
    "Signes ophtalmologiques de la SEP : NORB, ophtalmoplégie internucléaire (défaut d’adduction de l’œil homolatéral à la lésion dans le regard latéral, nystagmus de l’œil abducteur), très évocatrice de SEP chez le sujet jeune, alors que chez le sujet âgé elle évoque une cause vasculaire ; uvéite intermédiaire.",
    OPH, saisie=unique("+Uvéite intermédiaire", "Uvéite antérieure aiguë HLA-B27", "Panuvéite granulomateuse", "Choroïdite serpigineuse")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("sep-s3-pse1", "104-05", "prises-en-charge", "Pseudo-poussée de SEP", "unique", 2,
    "Pseudo-poussée de SEP lors d’une fièvre : conduite ?",
    ["Traiter la cause (fièvre, infection)"],
    ["Démyélinisation", "Fièvre"],
    "Pseudo-poussée",
    "Poussée de SEP : symptômes neurologiques nouveaux ou la réapparition d’anciens, durant au moins 24 heures, à au moins 30 jours d’une poussée précédente, en dehors d’une fièvre ; une aggravation transitoire lors d’une fièvre ou d’une infection urinaire est une pseudo-poussée (phénomène d’Uhthoff) : traiter la cause, pas de corticoïdes.",
    MCD, saisie=unique("+Traiter la cause (fièvre, infection)", "Changer immédiatement le traitement de fond", "Bolus de corticoïdes", "Plasmaphérèse")))

# --- surapprentissage 2026-12 (S3) ---
C(Carte("sep-ov3-irm1", "104-18", "imagerie", "NORB : IRM cérébrale et orbitaire", "unique", 6,
    "Baisse visuelle {droite|gauche} en {2-5} jours, douleur aux mouvements oculaires : imagerie ?",
    ["IRM cérébrale et des orbites"],
    ["Névrite optique", "Lésions de substance blanche"],
    "Bilan de SEP",
    "NORB (baisse visuelle subaiguë unilatérale douloureuse, fond d’œil normal) : urgence diagnostique → IRM cérébrale et des orbites avec gadolinium (hypersignal du nerf optique, lésions démyélinisantes évocatrices de SEP), bilan sanguin, anti-AQP4 et anti-MOG si atypique ; scanner et angiographie sont inutiles.",
    MCD, saisie=unique("+IRM cérébrale et des orbites", "Scanner orbitaire", "Angiographie à la fluorescéine", "Angioscanner cérébral")))
C(Carte("sep-ov3-dpa1", "104-04", "signes", "Déficit pupillaire afférent : nerf optique", "unique", 6,
    "Baisse visuelle, déficit pupillaire afférent relatif : structure atteinte ?",
    ["Nerf optique"],
    ["Voie afférente du réflexe photomoteur", "Éclairage alterné"],
    "Neuropathie unilatérale",
    "Déficit pupillaire afférent relatif (signe de Marcus Gunn, test de l’éclairage alterné) : atteinte unilatérale ou asymétrique du nerf optique (NORB, neuropathie ischémique, compression) ; absent dans la cataracte et les troubles réfractifs, rare dans les atteintes rétiniennes limitées ; il signe une baisse visuelle organique.",
    OPH, saisie=unique("+Nerf optique", "Chiasma optique", "Cristallin", "Nerf oculomoteur (III)")))
C(Carte("sep-ov3-lhe1", "104-03", "signes", "Signe de Lhermitte", "unique", 7,
    "Décharges dans le dos en {baissant|fléchissant} la tête : signe ?",
    ["Signe de Lhermitte"],
    ["Flexion de la nuque", "Lésion cervicale postérieure"],
    "Démyélinisation médullaire",
    "Signe de Lhermitte : décharge électrique le long du rachis, parfois dans les membres, à la flexion de la nuque, par lésion des cordons postérieurs de la moelle cervicale ; évocateur de SEP chez le sujet jeune (à distinguer du signe de Brudzinski, méningé), mais aussi myélopathie cervicarthrosique, carence en vitamine B12, radiothérapie.",
    CEN, saisie=unique("+Signe de Lhermitte", "Signe de Kernig", "Signe de Brudzinski", "Signe de Romberg")))
C(Carte("sep-ov3-dis1", "104-06", "imagerie", "McDonald : dissémination spatiale et temporelle", "unique", 7,
    "NORB, IRM : lésions périventriculaires et médullaires, rehaussées et non rehaussées : critères ?",
    ["Dissémination spatiale et temporelle"],
    ["Au moins 2 zones typiques", "Lésions d’âges différents"],
    "McDonald 2017",
    "Critères de McDonald 2017 : dissémination spatiale = lésions dans ≥ 2 des 4 zones typiques (périventriculaire, juxtacorticale ou corticale, sous-tentorielle, médullaire) ; dissémination temporelle = lésions rehaussées et non rehaussées sur la même IRM, nouvelle lésion au suivi, ou bandes oligoclonales dans le LCS, qui peuvent la remplacer.",
    MCD, saisie=unique("+Dissémination spatiale et temporelle", "Dissémination spatiale isolée", "Dissémination temporelle isolée", "Critères non remplis")))
C(Carte("sep-ov3-oin1", "104-16", "maladies", "OIN bilatérale du sujet jeune", "unique", 8,
    "Adulte jeune, ophtalmoplégie internucléaire bilatérale : diagnostic le plus probable ?",
    ["Sclérose en plaques"],
    ["Faisceau longitudinal médian", "Sujet jeune"],
    "Démyélinisation du tronc",
    "Ophtalmoplégie internucléaire (défaut d’adduction, nystagmus de l’œil abducteur, convergence conservée) : lésion du faisceau longitudinal médian ; bilatérale chez un sujet jeune → SEP ; unilatérale chez un sujet âgé vasculaire → AVC du tronc cérébral ; une myasthénie peut la mimer (fluctuations, ptosis).",
    CEN, saisie=unique("+Sclérose en plaques", "AVC du tronc cérébral", "Myasthénie", "Paralysie du nerf VI")))
C(Carte("sep-ov3-uvi1", "104-16", "complications", "SEP : uvéite intermédiaire", "unique", 8,
    "SEP, myodésopsies et baisse visuelle bilatérale : type d’uvéite ?",
    ["Uvéite intermédiaire"],
    ["Hyalite", "Périphlébite rétinienne"],
    "Atteinte du vitré",
    "SEP : l’uvéite associée est surtout intermédiaire (hyalite, pars planite, périphlébites rétiniennes), révélée par des myodésopsies et une baisse visuelle ; l’uvéite antérieure aiguë évoque plutôt une spondyloarthrite (HLA-B27), une choroïdite une sarcoïdose ou une tuberculose.",
    OPH, saisie=unique("+Uvéite intermédiaire", "Uvéite antérieure", "Choroïdite", "Sclérite nécrosante")))
C(Carte("sep-ov3-pse1", "104-05", "maladies", "Pseudo-poussée fébrile", "unique", 8,
    "SEP, {pyélonéphrite|fièvre grippale|coup de chaleur}, réaggravation d’une parésie ancienne : diagnostic ?",
    ["Pseudo-poussée"],
    ["Fièvre", "Symptômes anciens"],
    "Pas de nouvelle lésion",
    "Pseudo-poussée : réaggravation transitoire de symptômes anciens lors d’une fièvre, d’une infection ou de la chaleur, sans nouvelle lésion inflammatoire → traiter la cause (infection urinaire), pas de corticoïdes ; poussée vraie = symptômes nouveaux ou aggravés durant ≥ 24 h, en dehors de toute fièvre.",
    CEN, saisie=unique("+Pseudo-poussée", "Poussée vraie de SEP", "Forme secondairement progressive", "Myélite infectieuse")))
C(Carte("sep-ov3-mp1", "104-11", "medicaments", "Poussée invalidante : bolus de corticoïdes", "unique", 6,
    "SEP, poussée avec parésie invalidante, ECBU négatif : traitement ?",
    ["Bolus de méthylprednisolone"],
    ["1 g par jour pendant 3 à 5 jours", "Infection éliminée"],
    "Raccourcir la poussée",
    "Poussée invalidante de SEP : bolus de méthylprednisolone IV (1 g/j pendant 3 à 5 jours) après avoir éliminé une infection (ECBU), qui raccourcit la poussée sans changer le pronostic à long terme ; échanges plasmatiques si poussée sévère résistante ; l’interféron bêta est un traitement de fond.",
    HAS, saisie=unique("+Bolus de méthylprednisolone", "Interféron bêta", "Immunoglobulines IV", "Échanges plasmatiques")))
C(Carte("sep-ov3-aqp1", "104-07", "biologie", "NMOSD : anticorps anti-aquaporine 4", "unique", 6,
    "NORB bilatérale sévère, myélite étendue sur {3-6} vertèbres : anticorps ?",
    ["Anti-aquaporine 4"],
    ["Neuromyélite optique", "Myélite longitudinale étendue"],
    "Diagnostic différentiel de la SEP",
    "NMOSD (neuromyélite optique) : NORB sévère souvent bilatérale, myélite étendue sur ≥ 3 vertèbres, syndrome de l’area postrema ; anticorps anti-aquaporine 4 (sinon rechercher les anti-MOG) ; certains traitements de fond de la SEP l’aggravent (interféron, natalizumab, fingolimod).",
    CEN, saisie=unique("+Anti-aquaporine 4", "Anticorps antinucléaires", "Anti-NMDA", "Anti-GQ1b")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-104-01", "104-03", "signes", "SEP", "unique", 5,
    "SEP : premier symptôme sensitif habituel ?",
    ["Paresthésies ascendantes"],
    ["Membre ou bande thoracique", "Quelques jours"],
    "Sémiologie",
    "Paresthésies ou hypoesthésie d’un membre, montant en quelques jours, sont un mode d’entrée fréquent.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Paresthésies ascendantes", "Douleur en éclair", "Anesthésie en selle", "Causalgies")))
C(Carte("v70-104-02", "104-03", "signes", "SEP", "unique", 5,
    "SEP : trouble urinaire le plus typique ?",
    ["Urgenturie"],
    ["Hyperactivité du détrusor", "Bilan urodynamique"],
    "Sémiologie",
    "L’hyperactivité vésicale donne urgenturie et pollakiurie ; la dysurie s’y associe par dyssynergie.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Urgenturie", "Anurie", "Hématurie", "Énurésie primaire")))
C(Carte("v70-104-03", "104-04", "signes", "Névrite optique", "unique", 4,
    "Douleur de la NORB : qu’est-ce qui l’augmente ?",
    ["Bouger l’œil"],
    ["Précède la baisse visuelle", "Rétro-orbitaire"],
    "Sémiologie",
    "La douleur à la mobilisation du globe est présente dans 90 % des NORB.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Bouger l’œil", "Fermer les paupières", "Lire la nuit", "Tousser")))
C(Carte("v70-104-04", "104-04", "sante-publique", "Névrite optique", "unique", 5,
    "NORB : délai habituel de récupération visuelle ?",
    ["1 à 3 mois"],
    ["Récupération souvent bonne", "Séquelle des couleurs"],
    "Échéance",
    "La vision remonte dès 2 à 4 semaines et se stabilise en 3 à 6 mois ; 90 % retrouvent plus de 5/10.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+1 à 3 mois", "2 jours", "3 ans", "Jamais")))
C(Carte("v70-104-05", "104-04", "biologie", "Névrite optique", "unique", 5,
    "NORB : quel examen électrophysiologique garde la trace de l’épisode ?",
    ["Potentiels évoqués visuels"],
    ["Latence P100 allongée", "Démyélinisation"],
    "Exploration",
    "L’allongement de la latence P100 persiste après la guérison clinique.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Potentiels évoqués visuels", "Électroencéphalogramme", "Électromyogramme", "Électronystagmographie")))
C(Carte("v70-104-06", "104-04", "imagerie", "Névrite optique", "unique", 5,
    "Fond d’œil des mois après une NORB : aspect de la papille ?",
    ["Pâleur temporale"],
    ["Atrophie optique", "Fibres perdues"],
    "Imagerie",
    "La perte axonale laisse une papille pâle, surtout côté temporal.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Pâleur temporale", "Croissant myopique", "Hémorragies", "Excavation")))
C(Carte("v70-104-07", "104-04", "signes", "Névrite optique", "unique", 5,
    "Trait clinique qui éloigne d’une NORB de SEP ?",
    ["Absence de douleur"],
    ["Bilatéralité", "Œdème papillaire majeur"],
    "Sémiologie",
    "Atteinte bilatérale, sévère, indolore, sans récupération, œdème hémorragique : chercher NMO, MOG, Leber, ischémie.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Absence de douleur", "Âge de 30 ans", "Atteinte unilatérale", "Scotome central")))
C(Carte("v70-104-08", "104-05", "medicaments", "Poussée de SEP", "unique", 5,
    "Poussée invalidante de SEP : traitement ?",
    ["Méthylprednisolone 1 g/j"],
    ["3 à 5 jours", "Voie IV ou orale"],
    "Repère",
    "Les bolus (1 g/j 3 à 5 jours) raccourcissent la poussée sans modifier le handicap à long terme.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Méthylprednisolone 1 g/j", "Prednisone 10 mg/j", "Interféron", "Natalizumab")))
C(Carte("v70-104-09", "104-05", "biologie", "Poussée de SEP", "unique", 5,
    "Avant bolus de corticoïde dans la SEP : quel examen systématique ?",
    ["ECBU"],
    ["Infection à écarter", "Vessie neurologique"],
    "Exploration",
    "Une infection urinaire peut provoquer une pseudo-poussée et serait aggravée par les corticoïdes.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+ECBU", "Protéinurie des 24 h", "Myélogramme", "Échographie")))
C(Carte("v70-104-10", "104-06", "biologie", "Diagnostic de SEP", "unique", 5,
    "LCS de la SEP : nombre de cellules attendu ?",
    ["Moins de 50/mm³"],
    ["Lymphocytes", "Protéinorachie < 1 g/L"],
    "Quantité",
    "Au-delà de 50 éléments/mm³ ou 1 g/L de protéines, il faut douter d’une SEP.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Moins de 50/mm³", "Plus de 500/mm³", "Plus de 1 000/mm³", "Zéro obligatoire")))
C(Carte("v70-104-11", "104-06", "maladies", "Diagnostic de SEP", "unique", 5,
    "Cécité des deux yeux et myélite étendue sur plus de 3 vertèbres : maladie ?",
    ["Neuromyélite optique"],
    ["Anti-AQP4", "Hoquet, vomissements"],
    "Diagnostic",
    "La neuromyélite optique est liée aux anti-aquaporine 4 ; certains traitements de SEP l’aggravent.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Neuromyélite optique", "SEP", "Guillain-Barré", "Sarcoïdose")))
C(Carte("v70-104-12", "104-06", "imagerie", "Diagnostic de SEP", "unique", 5,
    "IRM de SEP : siège très évocateur des lésions T2 ?",
    ["Périventriculaire"],
    ["Ovoïdes", "Doigts de Dawson"],
    "Anatomie",
    "Quatre sites : périventriculaire, juxtacortical/cortical, infratentoriel, médullaire.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Périventriculaire", "Noyaux gris", "Sinus caverneux", "Cortex insulaire pur")))
C(Carte("v70-104-13", "104-13", "imagerie", "Imagerie de la SEP", "unique", 5,
    "Que signifie une lésion de SEP rehaussée par le gadolinium ?",
    ["Lésion récente"],
    ["Barrière rompue", "Moins de 6 semaines"],
    "Imagerie",
    "La prise de contraste traduit la rupture de la barrière hémato-encéphalique d’une plaque active.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Lésion récente", "Lésion cicatrisée", "Tumeur", "Artefact")))
C(Carte("v70-104-14", "104-16", "signes", "SEP et œil", "unique", 5,
    "Vision qui oscille en permanence dans la SEP : quel signe d’examen ?",
    ["Nystagmus pendulaire"],
    ["Oscillopsies", "Tronc cérébral"],
    "Exploration",
    "Le nystagmus pendulaire acquis donne des oscillopsies invalidantes.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Nystagmus pendulaire", "Mydriase", "Myosis", "Exophtalmie")))
C(Carte("v70-104-15", "104-16", "signes", "SEP et œil", "unique", 5,
    "Le côté d’une ophtalmoplégie internucléaire est celui de quel œil ?",
    ["L’œil qui n’adduque pas"],
    ["Regard latéral", "Convergence conservée"],
    "Anatomie",
    "L’OIN prend le nom de l’œil qui n’adduque pas ; la convergence reste souvent normale.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+L’œil qui n’adduque pas", "L’œil qui bat en nystagmus", "L’œil directeur", "L’œil en abduction")))
C(Carte("v70-104-16", "104-16", "signes", "SEP et œil", "unique", 5,
    "OIN : la convergence est conservée. Que cela prouve-t-il ?",
    ["Nerf III intact"],
    ["Droit médial normal", "Lésion du tronc"],
    "Sémiologie",
    "L’adduction revient en convergence : le droit médial et le III sont sains, la lésion est internucléaire.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Nerf III intact", "Lésion du VI", "Atteinte musculaire", "Myasthénie")))
C(Carte("v70-104-17", "104-16", "signes", "SEP et œil", "unique", 5,
    "Paralysie du VI d’une SEP : quelle plainte ?",
    ["Diplopie horizontale"],
    ["Pire de loin", "Abduction limitée"],
    "Sémiologie",
    "L’atteinte du VI donne une diplopie horizontale maximale dans le regard du côté paralysé.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Diplopie horizontale", "Diplopie verticale", "Flou d’un œil", "Diplopie monoculaire")))
C(Carte("v70-104-18", "104-18", "medicaments", "Névrite optique", "unique", 5,
    "NORB sévère : corticoïde à éviter en première intention ?",
    ["Prednisone orale 1 mg/kg"],
    ["Plus de récidives", "Essai ONTT"],
    "Traitement",
    "L’essai ONTT a montré plus de récidives avec la prednisone orale à dose conventionnelle.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Prednisone orale 1 mg/kg", "Méthylprednisolone IV", "Bolus oraux", "Dexaméthasone à forte dose")))
C(Carte("v70-104-19", "104-18", "sante-publique", "Névrite optique", "unique", 5,
    "NORB isolée, IRM cérébrale normale : risque de SEP à 15 ans ?",
    ["Environ 25 %"],
    ["Bien plus si lésions IRM", "Étude ONTT"],
    "Proportion",
    "Le risque passe de 25 % (IRM normale) à plus de 70 % si une ou plusieurs lésions sont présentes.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Environ 25 %", "Environ 1 %", "Environ 75 %", "Environ 100 %")))
C(Carte("v70-104-20", "104-18", "medicaments", "Névrite optique", "unique", 5,
    "NORB sévère ne récupérant pas après bolus : traitement de 2e ligne ?",
    ["Échanges plasmatiques"],
    ["NMO, MOG", "Rapidité"],
    "Repère",
    "Les échanges plasmatiques sont proposés tôt dans les formes sévères corticorésistantes.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Échanges plasmatiques", "Radiothérapie", "Vitrectomie", "Antiviral")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-104-21", "104-18", "signes", "Névrite optique", "unique", 4,
    "Névrite optique : que montre le plus souvent le fond d’œil initial ?",
    ["Aspect normal"],
    ["Rétrobulbaire", "« Le médecin ne voit rien »"],
    "Sémiologie",
    "Ni le patient ni le médecin ne voient rien.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Aspect normal", "Œdème papillaire majeur", "Taches rétiniennes", "Excavation")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-104-22", "104-02", "mecanismes", "SEP", "unique", 4,
    "Quelles cellules fabriquent la myéline détruite dans la SEP ?",
    ["Oligodendrocytes"],
    ["Système nerveux central", "Démyélinisation"],
    "Mécanisme",
    "Les cellules de Schwann myélinisent le système périphérique, épargné par la SEP.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Oligodendrocytes", "Cellules de Schwann", "Astrocytes", "Microglie")))
C(Carte("v70-104-23", "104-03", "sante-publique", "SEP", "unique", 4,
    "Sclérose en plaques : quelle part débute par des poussées ?",
    ["≈ 85 %"],
    ["Forme rémittente", "Avant 40 ans surtout"],
    "Santé publique",
    "Les 15 % restants ont une forme progressive d’emblée, plus tardive.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+≈ 85 %", "≈ 15 %", "≈ 40 %", "100 %")))
C(Carte("v70-104-24", "104-05", "sante-publique", "SEP et grossesse", "unique", 5,
    "SEP : quand le risque de poussée augmente-t-il autour d’une grossesse ?",
    ["3 mois après la naissance"],
    ["Moins de poussées enceinte", "Suivi rapproché"],
    "Délai",
    "Les poussées diminuent au 3e trimestre puis rebondissent dans les 3 mois du post-partum.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+3 mois après la naissance", "Au 2e trimestre", "Au 3e trimestre", "Pendant l’accouchement")))
C(Carte("v70-104-25", "104-06", "sante-publique", "SEP", "unique", 3,
    "Sclérose en plaques : combien de femmes pour un homme ?",
    ["3"],
    ["Adulte jeune", "Fréquence croissante"],
    "Nombre",
    "Environ 3 femmes pour 1 homme, début vers 30 ans.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+3", "1", "0,3", "10")))
C(Carte("v70-104-26", "104-15", "imagerie", "SEP", "unique", 6,
    "« Trous noirs » en T1 dans la SEP : que traduisent-ils ?",
    ["Perte axonale"],
    ["Hyposignal persistant", "Handicap"],
    "Imagerie",
    "Un hyposignal T1 persistant signe une destruction irréversible.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Perte axonale", "Lésion toute récente", "Œdème réversible", "Saignement")))
C(Carte("v70-104-27", "104-18", "signes", "NORB", "unique", 4,
    "Névrite optique : quel axe de couleurs est le plus altéré ?",
    ["Rouge-vert"],
    ["Dyschromatopsie", "Test d’Ishihara"],
    "Sémiologie",
    "L’atteinte du nerf optique altère l’axe rouge-vert, celle de la rétine le bleu-jaune.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Rouge-vert", "Bleu-jaune", "Noir-blanc", "Aucun")))
C(Carte("v70-104-28", "104-18", "biologie", "NORB", "unique", 5,
    "Potentiels évoqués visuels après une névrite optique : quel résultat ?",
    ["Latence allongée"],
    ["Onde P100", "Séquelle fréquente"],
    "Biologie",
    "La démyélinisation ralentit la conduction, même après récupération visuelle.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Latence allongée", "Latence raccourcie", "Tracé inchangé", "Onde géante")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-104-29", "104-04", "complications", "Névrite optique", "unique", 7,
    "NORB : quel phénomène à la chaleur ou à l’effort ?",
    ["Vision qui baisse"],
    ["Signe d’Uhthoff", "Transitoire"],
    "Complication",
    "La conduction ralentit dans les fibres démyélinisées.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Vision qui baisse", "Vision qui double", "Éclairs colorés", "Larmoiement")))
C(Carte("v70-104-30", "104-04", "prises-en-charge", "Névrite optique", "unique", 7,
    "Après une NORB, quel examen estime le risque de SEP ?",
    ["IRM cérébrale"],
    ["Lésions de la substance blanche", "Risque à 15 ans"],
    "Exploration",
    "Environ 25 % sans lésion, 70 % avec au moins une lésion.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+IRM cérébrale", "Fond d’œil", "Champ visuel", "Scanner orbitaire")))
C(Carte("v70-104-31", "104-13", "imagerie", "Imagerie de la SEP", "unique", 7,
    "SEP : comment sont orientées les lésions autour des ventricules ?",
    ["Perpendiculaires"],
    ["Ovoïdes", "Doigts de Dawson"],
    "Imagerie",
    "Le corps calleux est souvent atteint.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Perpendiculaires", "En anneau complet", "Circulaires", "Aléatoires")))
C(Carte("v70-104-32", "104-16", "signes", "Ophtalmoplégie internucléaire", "unique", 7,
    "Ophtalmoplégie internucléaire : quel mouvement de l’œil sain est anormal ?",
    ["Il bat en abduction"],
    ["Nystagmus dissocié", "Diplopie horizontale"],
    "Sémiologie",
    "L’œil atteint, lui, ne passe pas la ligne médiane.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Il bat en abduction", "Il ne ferme pas", "Il tourne en cercle", "Il plonge en bas")))
C(Carte("v70-104-33", "104-16", "signes", "Névrite optique", "unique", 6,
    "SEP : quel signe pupillaire après une névrite optique ?",
    ["Marcus Gunn"],
    ["Éclairage alterné", "Déficit afférent relatif"],
    "Sémiologie",
    "Il persiste souvent après la récupération visuelle.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Marcus Gunn", "Argyll-Robertson", "Claude Bernard-Horner", "Adie")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-104-34", "104-05", "signes", "Sclérose en plaques", "unique", 7,
    "SEP : quel symptôme isolé ne définit pas une poussée ?",
    ["Fatigue"],
    ["Très fréquente", "Subjective"],
    "Sémiologie",
    "Une poussée exige un signe neurologique objectif ou typique.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Fatigue", "Baisse de vision", "Diplopie", "Déficit d’une jambe")))
C(Carte("v70-104-35", "104-09", "signes", "Sclérose en plaques", "unique", 7,
    "SEP : quel premier signe est de meilleur pronostic ?",
    ["Névrite optique isolée"],
    ["Début sensitif aussi", "Femme jeune"],
    "Sémiologie",
    "Un début progressif après 40 ans est défavorable.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Névrite optique isolée", "Tremblement d’action", "Trouble sphinctérien", "Atteinte du tronc cérébral")))
C(Carte("v70-104-36", "104-11", "medicaments", "Sclérose en plaques", "unique", 7,
    "SEP : que modifie le bolus de corticoïde ?",
    ["La durée de la poussée"],
    ["3 à 5 jours", "Récupération plus rapide"],
    "Traitement",
    "Une poussée peu gênante peut ne pas être traitée.",
    ("HAS · Guide ALD sclérose en plaques", "https://www.has-sante.fr"), saisie=unique("+La durée de la poussée", "Le handicap à long terme", "Le nombre de poussées", "La charge lésionnelle")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-104-37", "104-01", "sante-publique", "Sclérose en plaques", "unique", 7,
    "Sclérose en plaques : quel virus augmente fortement le risque ?",
    ["Epstein-Barr"],
    ["Mononucléose", "Séroconversion préalable"],
    "Microbiologie",
    "Risque multiplié par 30 environ après infection.",
    ("HAS · Guide ALD sclérose en plaques", "https://www.has-sante.fr"), saisie=unique("+Epstein-Barr", "Hépatite B", "Rougeole", "VIH")))
C(Carte("v70-104-38", "104-03", "signes", "Sclérose en plaques", "unique", 7,
    "SEP : quelle névralgie du visage chez un sujet jeune la fait évoquer ?",
    ["Névralgie du trijumeau"],
    ["Bilatérale ou avec hypoesthésie", "Moins de 40 ans"],
    "Sémiologie",
    "Lésion à l’entrée du V dans la protubérance.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Névralgie du trijumeau", "Névralgie d’Arnold", "Algie vasculaire", "Céphalée de tension")))
C(Carte("v70-104-39", "104-03", "signes", "Sclérose en plaques", "unique", 7,
    "SEP : combien de temps au moins doit durer un symptôme pour compter ?",
    ["24 heures"],
    ["Hors fièvre", "Les signes paroxystiques répétés font exception"],
    "Durée",
    "Installation en heures à jours, régression en semaines.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+24 heures", "1 minute", "1 heure", "10 minutes")))
C(Carte("v70-104-40", "104-06", "imagerie", "Sclérose en plaques", "unique", 7,
    "SEP : combien de zones typiques atteintes suffisent à la dissémination spatiale ?",
    ["2"],
    ["Périventriculaire, juxtacorticale, sous-tentorielle, médullaire, nerf optique", "McDonald"],
    "Nombre",
    "Le nerf optique est la 5e topographie depuis 2024.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+2", "1", "5", "7")))
C(Carte("v70-104-41", "104-16", "signes", "Sclérose en plaques", "unique", 7,
    "SEP : quel syndrome associe ophtalmoplégie internucléaire et paralysie du regard horizontal ?",
    ["Un et demi"],
    ["Seul l’œil opposé peut abduquer", "Lésion du pont"],
    "Sémiologie",
    "Atteinte du VI ou de la formation réticulée pontique et du faisceau médian.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Un et demi", "Parinaud", "Balint", "Weber")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-104-42", "104-12", "complications", "Sclérose en plaques", "unique", 7,
    "Poussée de SEP avec fièvre à 39 °C : que faire avant les corticoïdes ?",
    ["Chercher une infection"],
    ["Examen des urines", "Pseudo-poussée possible"],
    "Complication",
    "La fièvre aggrave les signes anciens.",
    ("HAS · Guide ALD sclérose en plaques", "https://www.has-sante.fr"), saisie=unique("+Chercher une infection", "Doubler l’interféron", "Ponction lombaire", "Arrêt définitif du traitement de fond")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-104-43", "104-04", "signes", "Névrite optique", "unique", 7,
    "Névrite optique rétrobulbaire : où siège la douleur ?",
    ["Derrière l’œil"],
    ["Augmente au regard latéral", "Précède la baisse de vision"],
    "Anatomie",
    "Présente dans 9 cas sur 10.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Derrière l’œil", "Dans la nuque", "Dans la mâchoire", "Sur la tempe")))
C(Carte("v70-104-44", "104-05", "maladies", "Sclérose en plaques", "unique", 7,
    "Un seul épisode démyélinisant : comment l’appelle-t-on ?",
    ["Syndrome cliniquement isolé"],
    ["Avant toute dissémination", "IRM pronostique"],
    "Diagnostic",
    "Peut déjà valoir SEP selon l’IRM.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Syndrome cliniquement isolé", "Forme progressive", "Pseudo-poussée", "Forme bénigne")))
C(Carte("v70-104-45", "104-06", "biologie", "Sclérose en plaques", "unique", 7,
    "IRM de SEP : quel signe veineux à l’intérieur des lésions ?",
    ["Veine centrale"],
    ["Séquence de susceptibilité", "Critères révisés récents"],
    "Biologie",
    "Anneau paramagnétique aussi.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Veine centrale", "Veine calcifiée", "Fistule durale", "Thrombose")))
C(Carte("v70-104-46", "104-11", "medicaments", "Sclérose en plaques", "unique", 7,
    "Poussée de SEP : quelle durée habituelle du bolus de corticoïde ?",
    ["3 à 5 jours"],
    ["1 g par jour", "Sans relais oral"],
    "Repère",
    "Infection urinaire à éliminer avant.",
    ("HAS · Guide ALD sclérose en plaques", "https://www.has-sante.fr"), saisie=unique("+3 à 5 jours", "1 mois", "15 jours", "1 jour par mois")))
C(Carte("v70-104-47", "104-13", "imagerie", "SEP", "unique", 7,
    "IRM : quelle lésion de SEP prend une forme caractéristique autour des ventricules ?",
    ["Ovoïde"],
    ["Grand axe perpendiculaire", "Doigts de Dawson"],
    "Imagerie",
    "Taille ≥ 3 mm.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Ovoïde", "Punctiforme symétrique", "En anneau nécrotique", "En bande corticale")))
C(Carte("v70-104-48", "104-14", "imagerie", "SEP", "unique", 7,
    "Dissémination spatiale de la SEP : quelle zone s’ajoute aux trois encéphaliques ?",
    ["Moelle épinière"],
    ["Périventriculaire, corticale, sous-tentorielle", "Cervicale souvent"],
    "Imagerie",
    "Lésion courte, latérale.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Moelle épinière", "Hypophyse", "Plexus choroïdes", "Sinus veineux")))
C(Carte("v70-104-49", "104-18", "etiologies", "Névrite optique", "unique", 7,
    "Névrite optique bilatérale sévère avec œdème papillaire chez l’enfant : quel anticorps ?",
    ["Anti-MOG"],
    ["Corticosensible, rechutes", "Encéphalomyélite possible"],
    "Biologie",
    "Distincte de la SEP.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+Anti-MOG", "Anti-TPO", "Anti-récepteur de l’acétylcholine", "Anti-GQ1b")))
C(Carte("v70-104-50", "104-20", "etiologies", "Névrite optique", "unique", 7,
    "Neuropathie optique héréditaire de Leber : qui la transmet ?",
    ["La mère"],
    ["ADN mitochondrial", "Homme jeune, baisse indolore"],
    "Acteur",
    "Second œil en quelques semaines.",
    ("Collège des ophtalmologistes universitaires · Neuropathie optique", "https://www.sfo-online.fr"), saisie=unique("+La mère", "Le père", "Les deux parents", "Aucun parent")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-104-51", "104-01", "sante-publique", "Sclérose en plaques", "unique", 7,
    "SEP : quel risque pour l’enfant d’une mère atteinte ?",
    ["≈ 2 à 3 %"],
    ["Polygénique", "Population générale : dix fois moins"],
    "Santé publique",
    "Grossesse possible.",
    ("HAS · Guide ALD sclérose en plaques", "https://www.has-sante.fr"), saisie=unique("+≈ 2 à 3 %", "≈ 50 %", "≈ 25 %", "≈ 0,001 %")))
C(Carte("v70-104-52", "104-02", "mecanismes", "Sclérose en plaques", "unique", 7,
    "Vitamine D et SEP : quel lien ?",
    ["Carence : risque accru"],
    ["Gradient nord-sud", "Tabac et EBV aussi"],
    "Nutrition",
    "Supplémenter si carence.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Carence : risque accru", "Excès : poussée", "Aucun lien étudié", "Carence : protection")))
C(Carte("v70-104-53", "104-08", "signes", "SEP", "unique", 7,
    "SEP rémittente : après combien d’années la phase progressive en moyenne ?",
    ["15 à 20 ans"],
    ["Secondairement progressive", "Retardée par les traitements"],
    "Délai",
    "Handicap sans poussée.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+15 à 20 ans", "1 an", "3 ans", "50 ans")))
C(Carte("v70-104-54", "104-15", "imagerie", "SEP", "unique", 7,
    "IRM médullaire de SEP : quelle hauteur a une lésion ?",
    ["Moins de deux vertèbres"],
    ["Périphérique, latéro-postérieure", "Cervicale"],
    "Imagerie",
    "Trois vertèbres ou plus : neuromyélite optique.",
    ("Critères de McDonald 2017", "https://doi.org/10.1016/S1474-4422(17)30470-2"), saisie=unique("+Moins de deux vertèbres", "Plus de trois vertèbres", "Toute la moelle", "Cinq vertèbres")))
C(Carte("v71-104-01", "104-12", "complications", "Natalizumab", "unique", 7,
    "Sclérose en plaques sous natalizumab : quelle infection cérébrale opportuniste redouter ?",
    ["Leucoencéphalopathie multifocale progressive"],
    ["Virus JC", "Troubles cognitifs ou visuels nouveaux"],
    "Complication",
    "Le virus JC se réactive sous natalizumab. La sérologie JC, la durée du traitement et un traitement immunosuppresseur antérieur estiment le risque.",
    ("HAS · Guide ALD sclérose en plaques", "https://www.has-sante.fr"), saisie=unique("+Leucoencéphalopathie multifocale progressive", "Toxoplasmose cérébrale", "Neurosyphilis", "Abcès à pyogènes")))
C(Carte("v71-104-02", "104-16", "mecanismes", "Faisceau longitudinal médial", "unique", 6,
    "Quelle atteinte traduit une lésion du faisceau longitudinal médial ?",
    ["Ophtalmoplégie internucléaire"],
    ["Adduction limitée", "Nystagmus de l’autre œil"],
    "Atteinte",
    "Elle est très évocatrice de SEP quand elle touche les deux côtés.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Ophtalmoplégie internucléaire", "Syndrome de Parinaud", "Ptosis bilatéral", "Hémianopsie")))
C(Carte("v71-104-03", "104-16", "maladies", "Poussées et plaques", "unique", 3,
    "Quelle maladie démyélinise le système nerveux central par poussées ?",
    ["Sclérose en plaques"],
    ["Dissémination dans le temps et l’espace", "Bandes oligoclonales"],
    "Maladie",
    "Femme jeune dans deux cas sur trois.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Sclérose en plaques", "Sclérose latérale amyotrophique", "Guillain-Barré", "Maladie de Wilson")))
C(Carte("v71-104-04", "104-16", "signes", "Œil qui ne s’écarte plus", "unique", 4,
    "Quelle vision double donne une atteinte du nerf abducens ?",
    ["Diplopie horizontale"],
    ["Pire en regardant au loin", "Œil dévié en dedans"],
    "Type",
    "Les deux images sont côte à côte.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Diplopie horizontale", "Diplopie verticale", "Diplopie monoculaire", "Diplopie torsionnelle")))
C(Carte("v71-104-05", "104-16", "signes", "Pupille paradoxale", "unique", 6,
    "Quel nom porte le déficit pupillaire afférent relatif ?",
    ["Marcus Gunn"],
    ["Éclairage alterné", "Nerf optique lésé"],
    "Nom",
    "La pupille semble se dilater quand on éclaire l’œil malade.",
    ("Collège des enseignants de neurologie · Sclérose en plaques", "https://www.cen-neurologie.fr"), saisie=unique("+Marcus Gunn", "Argyll Robertson", "Claude Bernard-Horner", "Adie")))
C(Carte("v71-104-06", "104-12", "germes", "Virus JC", "unique", 5,
    "Quelle maladie du cerveau cause le virus JC ?",
    ["Leucoencéphalopathie multifocale progressive"],
    ["Immunodépression", "Substance blanche"],
    "Maladie",
    "Le natalizumab y expose, d’où le suivi sérologique.",
    ("HAS · Guide ALD sclérose en plaques", "https://www.has-sante.fr"), saisie=unique("+Leucoencéphalopathie multifocale progressive", "Panencéphalite sclérosante", "Encéphalite limbique", "Maladie de Creutzfeldt-Jakob")))
