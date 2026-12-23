"""Item 63 · Troubles schizophréniques de l’adolescent et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

DSM = ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm")
CIM = ("OMS · CIM-11, schizophrénie (6A20)", "https://icd.who.int")
CNUP = ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr")
HAS = ("HAS · Guide ALD schizophrénies (2007)", "https://www.has-sante.fr")
HAS_REHAB = ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr")
WFSBP = ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143")

LOT = Lot(items=[63], theme={63: "psy"}, icone={63: "brain"}, etiquette={63: "Schizophrénie"})
C = LOT.cartes.append

C(Carte("scz-defs", "63-01", "signes", "Idée délirante et hallucination", "match", 1,
    "Associe chaque terme à sa définition",
    ["Hallucination : perception sans objet"],
    ["Conviction inébranlable", "Psychosensorielle ou intrapsychique"],
    "Définitions",
    "Idée délirante : croyance fausse, inébranlable, non partagée par le groupe culturel. Hallucination : perception sans objet à percevoir. Hallucination intrapsychique : pensée imposée, vol ou écho de la pensée, sans caractère sensoriel. Illusion : perception déformée d’un objet réel.",
    CNUP, saisie=appariement(("Croyance fausse inébranlable", "Idée délirante"), ("Perception sans objet", "Hallucination psychosensorielle"),
                             ("Pensée vécue comme imposée", "Hallucination intrapsychique"), ("Perception déformée d’un objet réel", "Illusion"))))
C(Carte("scz-def", "63-02", "maladies", "Critères de la schizophrénie", "truefalse", 3,
    "Vrai ou faux sur les critères de durée de la schizophrénie",
    ["DSM-5 : 6 mois de troubles, dont 1 mois de symptômes"],
    ["Nommer la classification", "Retentissement fonctionnel"],
    "Durée",
    "DSM-5 : au moins 2 symptômes (dont délire, hallucinations ou discours désorganisé) pendant 1 mois, signes continus depuis au moins 6 mois, retentissement fonctionnel. CIM-10 et CIM-11 : symptômes pendant au moins 1 mois. Cette divergence est un piège classique : la question doit nommer la classification.",
    DSM, saisie=vrai_faux("V Le DSM-5 exige 6 mois de troubles | Le DSM-5 exige 1 mois de troubles", "V La CIM-11 exige 1 mois de symptômes", "F La CIM-11 exige 6 mois de troubles", "V Le DSM-5 exige un retentissement fonctionnel | Le DSM-5 ne demande pas de retentissement fonctionnel")))
C(Carte("scz-dims", "63-03", "signes", "Dimensions de la schizophrénie", "multi", 1,
    "Dimensions cliniques de la schizophrénie ?",
    ["Positive, négative, désorganisation"],
    ["Plus cognitive et thymique", "Variables d’un patient à l’autre"],
    "Trois dimensions",
    "Trois dimensions principales : positive (délire, hallucinations), négative (émoussement affectif, apragmatisme, alogie, retrait), désorganisation (discours, comportement, affects). S’y ajoutent les dimensions cognitive et thymique.",
    CNUP, saisie=multiple("+Positive", "+Négative", "+Désorganisation", "Maniaque", "Obsessionnelle")))
C(Carte("scz-schizoaff", "63-04", "maladies", "Trouble schizo-affectif", "truefalse", 3,
    "Vrai ou faux sur le trouble schizo-affectif (DSM-5)",
    ["Épisode thymique avec symptômes schizophréniques"],
    ["Deux semaines de psychose sans trouble thymique", "Bipolaire ou dépressif"],
    "Mixte",
    "Trouble schizo-affectif (DSM-5) : épisode thymique majeur (dépressif ou maniaque) concomitant des symptômes de schizophrénie, avec au moins 2 semaines de délire ou d’hallucinations sans épisode thymique ; les épisodes thymiques occupent la majeure partie de l’évolution.",
    DSM, saisie=vrai_faux("V Il associe épisodes thymiques et symptômes schizophréniques | Il exclut les épisodes thymiques", "V Il existe des périodes de psychose sans trouble de l’humeur | Les symptômes psychotiques surviennent seulement pendant les épisodes thymiques",
                          "F Il exclut les épisodes maniaques | Il peut comporter des épisodes maniaques", "V Il existe un type bipolaire et un type dépressif | Il existe un type unique")))
C(Carte("scz-epid", "63-05", "sante-publique", "Épidémiologie de la schizophrénie", "match", 3,
    "Associe chaque donnée épidémiologique à sa valeur",
    ["Prévalence : environ 0,7 à 1 %"],
    ["Surmortalité", "Suicide"],
    "Chiffres",
    "Prévalence vie entière d’environ 0,7 à 1 %, légère prédominance masculine, début entre 15 et 25 ans. Espérance de vie réduite d’environ 15 ans (cardiovasculaire, tabac, suicide). Environ 5 à 10 % meurent par suicide.",
    CNUP, saisie=appariement(("Prévalence vie entière", "Environ 1 %"), ("Réduction d’espérance de vie", "Environ 15 ans"), ("Décès par suicide", "5 à 10 %"), ("Âge de début", "15 à 25 ans"))))
C(Carte("scz-fdr", "63-06", "etiologies", "Facteurs de risque et pronostic", "sort", 3,
    "Range chaque élément : pronostic favorable ou défavorable ?",
    ["Défavorable : début insidieux, signes négatifs"],
    ["Durée de psychose non traitée", "Cannabis"],
    "Pronostic",
    "Facteurs de risque : génétique (héritabilité élevée), cannabis, urbanité, migration, complications obstétricales, âge paternel élevé. Pronostic défavorable : début insidieux, signes négatifs, sexe masculin, durée de psychose non traitée longue, cannabis poursuivi, mauvais niveau prémorbide. Favorable : début aigu, signes positifs, bon entourage, traitement précoce.",
    CNUP, saisie=tri("Favorable", "Défavorable", a=["Début aigu", "Prédominance de signes positifs", "Traitement précoce"],
                     b=["Début insidieux", "Prédominance de signes négatifs", "Cannabis poursuivi"])))
C(Carte("scz-etio", "63-07", "mecanismes", "Étiologie multifactorielle", "multi", 3,
    "Modèles explicatifs de la schizophrénie ?",
    ["Vulnérabilité-stress, neurodéveloppement, dopamine"],
    ["Gènes et environnement", "Pas de cause unique"],
    "Multifactorielle",
    "Étiologie multifactorielle : vulnérabilité génétique et environnementale (modèle vulnérabilité-stress), anomalies du neurodéveloppement, dysrégulation dopaminergique (hyperdopaminergie mésolimbique pour les signes positifs, hypodopaminergie mésocorticale pour les signes négatifs).",
    CNUP, saisie=multiple("+Modèle vulnérabilité-stress", "+Hypothèse neurodéveloppementale", "+Dysrégulation dopaminergique", "Cause éducative parentale", "Origine infectieuse unique")))
C(Carte("scz-delire", "63-08", "signes", "Analyse d’un syndrome délirant", "match", 2,
    "Associe chaque caractéristique d’un délire à un exemple",
    ["Mécanisme : hallucinatoire, interprétatif"],
    ["Thème, mécanisme, systématisation", "Adhésion"],
    "Analyse",
    "Analyse d’un délire : thèmes (persécution, référence, influence, mégalomanie, mystique), mécanismes (hallucinatoire, interprétatif, intuitif, imaginatif), systématisation (organisé et cohérent ou non), adhésion, participation affective, retentissement. Le délire schizophrénique est classiquement non systématisé (paranoïde).",
    CNUP, saisie=appariement(("Thème", "Persécution"), ("Mécanisme", "Interprétatif"), ("Systématisation", "Non systématisé"), ("Adhésion", "Totale"))))
C(Carte("scz-debut", "63-09", "signes", "Modes de début", "truefalse", 2,
    "Vrai ou faux sur le début des troubles schizophréniques",
    ["Début insidieux le plus fréquent"],
    ["Adolescence, adulte jeune", "Prodromes"],
    "Insidieux",
    "Le début est le plus souvent insidieux (retrait social, baisse des résultats scolaires, bizarreries, repli, consommation de cannabis), parfois aigu (épisode psychotique bref). Il survient surtout entre 15 et 25 ans, un peu plus tard chez la femme.",
    CNUP, saisie=vrai_faux("V Le début insidieux est le plus fréquent | Le début brutal est le plus fréquent", "V Une chute des résultats scolaires peut être un prodrome | Une chute des résultats scolaires exclut un prodrome",
                           "F Le début après 60 ans est typique | Le début entre 15 et 25 ans est typique", "V Le début est plus tardif chez la femme | Le début est plus précoce chez la femme")))
C(Carte("scz-positif", "63-10", "signes", "Syndrome positif", "multi", 1,
    "Symptômes du syndrome positif ?",
    ["Idées délirantes et hallucinations"],
    ["Perceptions sans objet", "Automatisme mental"],
    "Positif",
    "Syndrome positif : idées délirantes (persécution, référence, influence) et hallucinations, surtout acoustico-verbales (voix commentant les actes), avec automatisme mental (écho, vol, devinement de la pensée).",
    CNUP, saisie=multiple("+Idées délirantes de persécution", "+Hallucinations acoustico-verbales", "+Vol de la pensée", "Émoussement affectif", "Alogie")))
C(Carte("scz-negatif", "63-11", "signes", "Syndrome négatif", "multi", 2,
    "Symptômes du syndrome négatif ?",
    ["Émoussement affectif, alogie, aboulie, anhédonie, retrait social"],
    ["Peu sensible aux antipsychotiques", "Retentissement fonctionnel"],
    "Négatif",
    "Syndrome négatif : émoussement affectif, alogie (pauvreté du discours), aboulie et apragmatisme, anhédonie, retrait social. Il pèse lourdement sur le pronostic fonctionnel ; distinguer des effets secondaires des antipsychotiques et d’une dépression.",
    CNUP, saisie=multiple("+Émoussement affectif", "+Alogie", "+Apragmatisme", "+Retrait social", "Hallucinations visuelles", "Idées délirantes de persécution")))
C(Carte("scz-desorg", "63-12", "signes", "Syndrome de désorganisation", "sort", 3,
    "Range chaque signe : syndrome négatif ou désorganisation ?",
    ["Désorganisation : barrages, néologismes, rires immotivés"],
    ["Discordance", "Ambivalence"],
    "Désorganisation",
    "Désorganisation (dissociation) : discours (relâchement des associations, barrages, néologismes, diffluence), comportement (bizarreries, maniérisme), affects discordants (rires immotivés, ambivalence). Négatif : appauvrissement (alogie, émoussement, apragmatisme).",
    CNUP, saisie=tri("Syndrome négatif", "Désorganisation", a=["Émoussement affectif", "Apragmatisme"],
                     b=["Barrages", "Néologismes", "Rires immotivés"])))
C(Carte("scz-diffnp", "63-13", "maladies", "Diagnostics différentiels non psychiatriques", "multi", 1,
    "Causes non psychiatriques à éliminer devant un premier épisode psychotique ?",
    ["Toxiques, médicaments, épilepsie, tumeur, encéphalite, endocrinopathie"],
    ["Bilan biologique, toxiques, IRM", "Anticorps anti-NMDA"],
    "Organique",
    "Éliminer : toxiques (cannabis, cocaïne, amphétamines, hallucinogènes) et sevrages, médicaments (corticoïdes, L-dopa), épilepsie temporale, tumeur, encéphalite (auto-immune anti-NMDA, herpès), SEP, dysthyroïdie, Cushing, VIH, syphilis, maladie de Wilson. Bilan : examen neurologique, biologie, toxiques urinaires, sérologies, IRM cérébrale.",
    CNUP, saisie=multiple("+Intoxication aux amphétamines", "+Corticothérapie", "+Encéphalite auto-immune", "+Épilepsie temporale", "Trouble schizo-affectif", "Trouble schizophréniforme")))
C(Carte("scz-diffp", "63-14", "maladies", "Diagnostics différentiels psychiatriques", "match", 3,
    "Associe chaque tableau au diagnostic psychiatrique",
    ["Psychose de moins d’un mois : trouble psychotique bref"],
    ["Durée des symptômes", "Thymie"],
    "Différentiel",
    "Trouble psychotique bref : moins d’1 mois avec retour à l’état antérieur. Trouble schizophréniforme : 1 à 6 mois (DSM-5). Trouble délirant persistant : délire systématisé sans désorganisation ni déclin. Épisode thymique avec caractéristiques psychotiques : délire congruent à l’humeur.",
    DSM, saisie=appariement(("Délire de 10 jours, guérison complète", "Trouble psychotique bref"), ("Symptômes depuis 3 mois", "Trouble schizophréniforme"),
                            ("Délire de jalousie systématisé, sans déclin", "Trouble délirant persistant"), ("Délire de ruine et tristesse", "Dépression avec caractéristiques psychotiques"))))
C(Carte("scz-pec", "63-15", "prises-en-charge", "Principes de prise en charge", "multi", 2,
    "Principes généraux de la prise en charge d’une schizophrénie ?",
    ["Précoce, globale, alliance, psychoéducation, ALD"],
    ["Secteur psychiatrique, CMP", "Soins sans consentement si besoin"],
    "Global",
    "Prise en charge précoce, globale et continue : alliance thérapeutique, information du patient et de la famille, psychoéducation, suivi en CMP (secteur), ALD, soins sans consentement si nécessaire, réhabilitation psychosociale, suivi somatique par le médecin traitant.",
    HAS, saisie=multiple("+Alliance thérapeutique", "+Psychoéducation", "+Suivi en CMP", "+Demande d’ALD", "Hospitalisation au long cours", "Arrêt de l’antipsychotique après le premier épisode")))
C(Carte("scz-aigu", "63-16", "medicaments", "Traitement de la phase aiguë", "multi", 2,
    "Traitement pharmacologique de la phase aiguë d’une schizophrénie ?",
    ["Antipsychotique de 2e génération en monothérapie"],
    ["Dose minimale efficace", "Évaluation à 4-6 semaines"],
    "Antipsychotique",
    "Phase aiguë : antipsychotique de 2e génération en monothérapie (aripiprazole, rispéridone, olanzapine…), à la dose minimale efficace, efficacité jugée après 4 à 6 semaines à dose adaptée ; benzodiazépine transitoire si anxiété ou agitation. Bilan préthérapeutique : poids, glycémie, lipides, ECG.",
    WFSBP, saisie=multiple("+Antipsychotique de 2e génération", "+Monothérapie", "+ECG avant traitement", "+Benzodiazépine transitoire si agitation", "Association de deux antipsychotiques d’emblée", "Lithium seul en première intention")))
C(Carte("scz-long", "63-17", "medicaments", "Traitement au long cours", "truefalse", 3,
    "Vrai ou faux sur le traitement au long cours de la schizophrénie",
    ["Clozapine en cas de résistance"],
    ["Formes injectables à action prolongée", "Au moins 2 ans après un premier épisode"],
    "Maintien",
    "Après un premier épisode, maintien au moins 1 à 2 ans ; plus longtemps après une rechute. Les formes injectables à action prolongée aident en cas d’observance difficile. Résistance (échec de 2 antipsychotiques à dose efficace pendant 6 semaines) : clozapine, avec surveillance de la NFS (agranulocytose).",
    WFSBP, saisie=vrai_faux("V La clozapine est indiquée en cas de résistance | La clozapine est le traitement de première intention", "V La clozapine impose une surveillance de la NFS | La clozapine se passe de surveillance biologique",
                            "F Le traitement s’arrête dès la disparition du délire | Le traitement se poursuit après la disparition du délire", "V Les formes injectables prolongées favorisent l’observance | Les formes injectables prolongées nuisent à l’observance")))
C(Carte("scz-nonpharm", "63-18", "prises-en-charge", "Traitements non pharmacologiques", "multi", 3,
    "Interventions non pharmacologiques au long cours ?",
    ["Psychoéducation, remédiation cognitive, TCC, habiletés sociales"],
    ["Réhabilitation psychosociale", "Entourage"],
    "Réhabilitation",
    "Psychoéducation du patient et des familles, remédiation cognitive, TCC (symptômes résiduels), entraînement aux habiletés sociales, réhabilitation psychosociale, emploi accompagné, aide au logement, pair-aidance.",
    HAS_REHAB, saisie=multiple("+Remédiation cognitive", "+Psychoéducation des familles", "+Entraînement aux habiletés sociales", "+Emploi accompagné", "Psychanalyse en première intention", "Isolement prolongé en chambre")))
C(Carte("scz-somat", "63-19", "prises-en-charge", "Suivi somatique et médecin généraliste", "multi", 2,
    "Rôle du médecin généraliste dans le suivi d’un patient schizophrène ?",
    ["Surveillance métabolique, tabac, dépistages, coordination"],
    ["Syndrome métabolique sous antipsychotique", "Surmortalité cardiovasculaire"],
    "Somatique",
    "Le médecin généraliste surveille poids, périmètre abdominal, pression artérielle, glycémie et lipides (avant traitement, à 1 et 3 mois puis chaque année), accompagne le sevrage tabagique, assure dépistages, vaccinations et soins dentaires, et coordonne avec le psychiatre.",
    HAS, saisie=multiple("+Surveiller glycémie et lipides", "+Aide au sevrage tabagique", "+Mesurer le périmètre abdominal", "+Coordination avec le psychiatre", "Arrêter l’antipsychotique en cas de prise de poids", "Ignorer le tabagisme")))

LOT.combos += [
    ("Sémiologie", ["scz-defs", "scz-positif", "scz-negatif", "scz-desorg", "scz-delire"]),
    ("Diagnostic", ["scz-def", "scz-diffnp", "scz-diffp", "scz-schizoaff"]),
    ("Traitement", ["scz-aigu", "scz-long", "scz-nonpharm", "scz-somat"]),
]

# --- variantes 2026-12 ---
C(Carte("scz-v-diffnp", "063-13", "maladies", "Différentiels non psychiatriques", "single", 6,
    "Premier épisode psychotique : examen à ne pas oublier pour éliminer une cause organique ?",
    ["IRM cérébrale"],
    ["Imagerie", "Lésion", "Cerveau"],
    "Organicité",
    "Devant un premier épisode psychotique : examen clinique et neurologique, recherche de toxiques (cannabis, cocaïne, amphétamines), médicaments (corticoïdes, dopaminergiques), bilan biologique (NFS, ionogramme, calcémie, glycémie, TSH, sérologies VIH et syphilis) et imagerie cérébrale (IRM de préférence), EEG si doute sur une épilepsie ou une encéphalite.",
    CNUP, saisie=unique("+IRM cérébrale", "Coloscopie", "Scintigraphie osseuse", "Échographie rénale")))
C(Carte("scz-v-aigu-vf", "063-16", "medicaments", "Traitement de la phase aiguë", "truefalse", 5,
    "Phase aiguë d’une schizophrénie : vrai ou faux ?",
    ["Antipsychotique de 2e génération en monothérapie"],
    ["Dose minimale efficace", "Délai", "Effets indésirables"],
    "Monothérapie",
    "En phase aiguë : antipsychotique de 2e génération (rispéridone, olanzapine, aripiprazole) en monothérapie, à la dose minimale efficace, avec évaluation à 4-6 semaines ; benzodiazépine possible transitoirement en cas d’agitation ou d’anxiété. Bilan préthérapeutique (poids, glycémie, lipides, ECG). La clozapine est réservée aux formes résistantes.",
    WFSBP, saisie=vrai_faux("V L’efficacité s’évalue après 4 à 6 semaines | L’efficacité s’évalue après 24 heures",
                            "V Une benzodiazépine peut être ajoutée transitoirement | Une benzodiazépine est contre-indiquée",
                            "F La clozapine est le traitement de 1re intention | La clozapine est réservée aux formes résistantes")))
C(Carte("scz-v-delire-analyse", "063-08", "signes", "Analyse d’un délire", "match", 5,
    "Associe chaque axe d’analyse d’un délire à un exemple.",
    ["Thème : persécution ; mécanisme : hallucination"],
    ["Organisation", "Adhésion", "Contenu"],
    "Quatre axes",
    "Un délire s’analyse selon ses thèmes (persécution, mégalomanie, mystique, référence), ses mécanismes (hallucinatoire, interprétatif, intuitif, imaginatif), sa systématisation (organisé et cohérent ou flou et non systématisé), l’adhésion du patient et le retentissement (thymique, comportemental).",
    CNUP, saisie=appariement(("Thème", "Persécution"), ("Mécanisme", "Interprétatif"), ("Systématisation", "Délire flou et incohérent"), ("Adhésion", "Conviction totale"))))
C(Carte("scz-v-debut", "063-09", "signes", "Modes de début de la schizophrénie", "single", 6,
    "Jeune adulte : repli, chute scolaire, bizarreries progressives sur des mois. Mode de début ?",
    ["Insidieux"],
    ["Progressif", "Prodromes", "Adolescence"],
    "Lent",
    "La schizophrénie débute le plus souvent à la fin de l’adolescence ou chez le jeune adulte, sur un mode insidieux (repli, désinvestissement scolaire, bizarreries, troubles du sommeil, préoccupations inhabituelles), parfois sur un mode aigu (bouffée délirante, épisode thymique atypique).",
    CNUP, saisie=unique("+Insidieux", "Brutal", "Post-traumatique", "Périnatal")))
C(Carte("scz-v-positif-vf", "063-10", "signes", "Syndrome positif", "truefalse", 5,
    "Syndrome positif de la schizophrénie : vrai ou faux ?",
    ["Idées délirantes et hallucinations"],
    ["Voix", "Persécution", "Production"],
    "Ajout au normal",
    "Le syndrome positif regroupe les idées délirantes (persécution, référence, influence) et les hallucinations, surtout acoustico-verbales (voix qui commentent ou dialoguent), et le syndrome d’automatisme mental. Il répond en général mieux aux antipsychotiques que le syndrome négatif.",
    CNUP, saisie=vrai_faux("V Les hallucinations acoustico-verbales sont fréquentes | Les hallucinations acoustico-verbales sont rares",
                           "V Il répond plutôt bien aux antipsychotiques | Il répond peu aux antipsychotiques",
                           "F L’alogie fait partie du syndrome positif | L’alogie fait partie du syndrome négatif")))
C(Carte("scz-v-negatif-vf", "063-11", "signes", "Syndrome négatif", "truefalse", 6,
    "Syndrome négatif de la schizophrénie : vrai ou faux ?",
    ["Retrait, émoussement, aboulie, alogie"],
    ["Déficit", "Social", "Pronostic"],
    "En moins",
    "Le syndrome négatif associe émoussement affectif, alogie (pauvreté du discours), aboulie, apragmatisme, anhédonie et retrait social. Il pèse lourdement sur le pronostic fonctionnel et répond mal aux antipsychotiques ; il doit être distingué d’une dépression ou d’effets indésirables des antipsychotiques (syndrome extrapyramidal).",
    CNUP, saisie=vrai_faux("V Il pèse sur le pronostic fonctionnel | Il est sans effet sur le pronostic",
                           "V Un syndrome extrapyramidal peut le mimer | Un syndrome extrapyramidal est sans ressemblance",
                           "F Il répond mieux aux antipsychotiques que le syndrome positif | Il répond moins bien aux antipsychotiques")))
C(Carte("scz-v-desorg", "063-12", "signes", "Syndrome de désorganisation", "multi", 5,
    "Signes du syndrome de désorganisation ?",
    ["Barrages, néologismes, discordance, comportement bizarre"],
    ["Langage", "Affects", "Conduites"],
    "Dissociation",
    "La désorganisation (dissociation) touche la pensée (barrages, coq-à-l’âne, néologismes, discours diffluent), les affects (discordance idéo-affective, rires immotivés) et le comportement (bizarreries, maniérisme, comportement imprévisible). Elle traduit une perte de l’unité psychique.",
    CNUP, saisie=multiple("+Barrages", "+Néologismes", "+Rires immotivés", "Hallucinations olfactives", "Délire de grandeur organisé", "Tristesse congruente")))
C(Carte("scz-v-defs-vf", "063-01", "signes", "Idées délirantes et hallucinations", "truefalse", 5,
    "Définitions en psychiatrie : vrai ou faux ?",
    ["Hallucination : perception sans objet"],
    ["Conviction", "Sens", "Croyance"],
    "Bases",
    "Une hallucination est une perception sans objet à percevoir, vécue comme réelle, dans n’importe quelle modalité sensorielle. Une idée délirante est une croyance erronée, inébranlable, non partagée par le groupe culturel, qui résiste aux preuves contraires. Une illusion est une perception déformée d’un objet réel.",
    CNUP, saisie=vrai_faux("V Une illusion déforme un objet réel | Une illusion se fait sans objet",
                           "V Une idée délirante résiste aux preuves contraires | Une idée délirante cède aux preuves contraires",
                           "F Une croyance partagée par le groupe culturel est délirante | Une croyance partagée par le groupe culturel n’est pas délirante")))
C(Carte("scz-v-def-duree", "063-02", "maladies", "Durée de la schizophrénie", "sort", 6,
    "Classe ces troubles psychotiques selon leur durée.",
    ["Bref, puis schizophréniforme, puis schizophrénie"],
    ["DSM-5", "Évolution", "Durée"],
    "Chronologie",
    "DSM-5 : trouble psychotique bref (1 jour à 1 mois, retour à l’état antérieur), trouble schizophréniforme (1 à 6 mois), schizophrénie (signes continus depuis au moins 6 mois, dont au moins 1 mois de symptômes actifs, avec retentissement fonctionnel).",
    DSM, saisie=tri("Moins de 6 mois", "Au moins 6 mois", a=["Trouble psychotique bref", "Trouble schizophréniforme"], b=["Schizophrénie", "Trouble délirant persistant"])))
C(Carte("scz-v-dims", "063-03", "signes", "Dimensions de la schizophrénie", "match", 5,
    "Associe chaque symptôme à sa dimension.",
    ["Délire : positive ; aboulie : négative ; barrage : désorganisée"],
    ["Clinique", "Trois axes", "Profil"],
    "Dimensions",
    "Trois dimensions cliniques : positive (délire, hallucinations), négative (aboulie, alogie, émoussement, retrait), désorganisée (barrages, discordance, bizarreries). S’y ajoutent des dimensions cognitive (attention, mémoire de travail, fonctions exécutives) et thymique.",
    CNUP, saisie=appariement(("Hallucinations", "Positive"), ("Aboulie", "Négative"), ("Barrages", "Désorganisation"), ("Trouble de mémoire de travail", "Cognitive"))))
C(Carte("scz-w-diff-toxique", "063-13", "etiologies", "Diagnostics différentiels non psychiatriques", "single", 5,
    "Premier épisode psychotique chez un jeune : examen biologique systématique ?",
    ["Recherche urinaire de toxiques"],
    ["Cannabis", "Urines", "Substances"],
    "Cause toxique",
    "Devant un premier épisode psychotique : recherche de toxiques (cannabis, cocaïne, amphétamines), bilan biologique (glycémie, ionogramme, calcémie, TSH, sérologies VIH et syphilis), IRM cérébrale, et EEG selon l’orientation.",
    CNUP, saisie=unique("+Recherche urinaire de toxiques", "Dosage des anticorps antinucléaires", "Électromyogramme", "Échographie abdominale")))
C(Carte("scz-w-diff-enceph", "063-13", "etiologies", "Diagnostics différentiels non psychiatriques", "truefalse", 6,
    "Psychose aiguë et causes organiques : vrai ou faux ?",
    ["Encéphalite auto-immune à évoquer si signes atypiques"],
    ["Anticorps", "Crises", "Mouvements"],
    "Drapeaux rouges",
    "Signes faisant rechercher une cause organique : confusion, fièvre, crises, dyskinésies, troubles de vigilance, début après 40 ans. L’encéphalite à anticorps anti-NMDA récepteur peut débuter par des troubles psychiatriques.",
    CNUP, saisie=vrai_faux("V Des crises épileptiques orientent vers une cause organique | Des crises épileptiques confirment une schizophrénie",
                           "V Un début après 40 ans est atypique | Un début après 40 ans est typique",
                           "V Une confusion doit faire chercher une cause organique | Une confusion est fréquente dans la schizophrénie")))
C(Carte("scz-w-aigu-agitation", "063-16", "medicaments", "Traitement de la phase aiguë", "single", 6,
    "Schizophrénie, agitation aiguë sans cause organique : traitement à associer si besoin ?",
    ["Benzodiazépine"],
    ["Anxiolyse", "Sédation", "Court terme"],
    "Agitation",
    "En phase aiguë, un antipsychotique de 2e génération en monothérapie est le traitement de fond ; en cas d’agitation, une benzodiazépine ou un antipsychotique sédatif peuvent être ajoutés ponctuellement.",
    WFSBP, saisie=unique("+Benzodiazépine", "Lithium", "Antidépresseur tricyclique", "Méthylphénidate")))
C(Carte("scz-w-delire-theme", "063-08", "signes", "Analyse d’un syndrome délirant", "single", 6,
    "Délire : « on m’espionne, on veut m’empoisonner ». Thème ?",
    ["Persécution"],
    ["Menace", "Complot", "Thème"],
    "Contenu",
    "L’analyse d’un délire précise le thème (persécution, mégalomanie, mystique, érotomanie, hypocondrie), le mécanisme (hallucinatoire, interprétatif, intuitif, imaginatif), la systématisation, l’adhésion et le retentissement.",
    CNUP, saisie=unique("+Persécution", "Mégalomanie", "Érotomanie", "Hypocondrie")))
C(Carte("scz-w-debut-aigu", "063-09", "maladies", "Mode d’apparition", "truefalse", 6,
    "Début de la schizophrénie : vrai ou faux ?",
    ["Début insidieux le plus fréquent"],
    ["Adolescence", "Progressif", "Prodromes"],
    "Jeune adulte",
    "La schizophrénie débute le plus souvent entre 15 et 25 ans, de façon insidieuse (repli, baisse des performances, bizarreries) ; un début aigu (bouffée délirante) est possible. Le délai avant traitement aggrave le pronostic.",
    CNUP, saisie=vrai_faux("V Le début est fréquent entre 15 et 25 ans | Le début est fréquent après 60 ans",
                           "V Un début aigu est possible | Un début aigu écarte le diagnostic",
                           "V Le retard au traitement aggrave le pronostic | Le retard au traitement améliore le pronostic")))
C(Carte("scz-w-positif", "063-10", "signes", "Syndrome positif", "single", 6,
    "Voix commentant ses actes, entendues de l’extérieur : type d’hallucination ?",
    ["Acoustico-verbale"],
    ["Voix", "Ouïe", "Commentaires"],
    "Sensorielle",
    "Les hallucinations acoustico-verbales (voix qui commentent, insultent ou donnent des ordres) sont les plus fréquentes dans la schizophrénie. Les hallucinations intrapsychiques (voix intérieures, vol de la pensée) caractérisent l’automatisme mental.",
    CNUP, saisie=unique("+Acoustico-verbale", "Visuelle", "Olfactive", "Cénesthésique à type de sensations corporelles")))
C(Carte("scz-w-negatif", "063-11", "signes", "Syndrome négatif", "single", 6,
    "Schizophrénie : appauvrissement du discours. Terme ?",
    ["Alogie"],
    ["Parole", "Pauvreté", "Discours"],
    "Syndrome négatif",
    "Syndrome négatif : alogie (pauvreté du discours), émoussement affectif, aboulie (perte de volonté), apragmatisme, anhédonie, retrait social. Il pèse sur le pronostic fonctionnel et répond mal aux antipsychotiques.",
    CNUP, saisie=unique("+Alogie", "Aphasie", "Logorrhée", "Écholalie")))
C(Carte("scz-w-desorg", "063-12", "signes", "Syndrome de désorganisation", "truefalse", 6,
    "Syndrome de désorganisation : vrai ou faux ?",
    ["Barrages, néologismes, discordance"],
    ["Pensée", "Affects", "Comportement"],
    "Dissociation",
    "Le syndrome de désorganisation touche la pensée (barrages, diffluence, néologismes, rationalisme morbide), les affects (discordance, rires immotivés) et le comportement (bizarreries, maniérisme).",
    CNUP, saisie=vrai_faux("V Les rires immotivés en font partie | Les rires immotivés relèvent du syndrome négatif",
                           "V Les barrages interrompent le discours | Les barrages accélèrent le discours",
                           "V Les néologismes sont des mots inventés | Les néologismes sont des mots répétés")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("scz-s-pos1", "063-10", "signes", "Automatisme mental", "single", 5,
    "Sentiment que ses pensées sont devinées ou commentées : syndrome ?",
    ["Automatisme mental"],
    ["Écho de la pensée", "Vol", "Imposé"],
    "Syndrome positif",
    "Syndrome positif : idées délirantes et hallucinations (acoustico-verbales : voix commentant les actes, donnant des ordres ; voix intérieures = hallucinations intrapsychiques) et syndrome d’automatisme mental (vol, écho, devinement de la pensée).",
    CNUP, saisie=unique("+Automatisme mental", "Syndrome dissociatif", "Syndrome négatif", "Syndrome catatonique")))
C(Carte("scz-s-pos2", "063-10", "signes", "Hallucinations intrapsychiques", "single", 6,
    "Voix entendues « dans la tête », sans perception sensorielle : type d’hallucination ?",
    ["Intrapsychique"],
    ["Intérieure", "Pensée", "Non sensorielle"],
    "Sémiologie",
    "Les hallucinations acoustico-verbales sont perçues de l’extérieur par l’oreille ; les hallucinations intrapsychiques (voix intérieures, pensées imposées) n’ont pas de caractère sensoriel et s’intègrent à l’automatisme mental.",
    CNUP, saisie=unique("+Intrapsychique", "Acoustico-verbale", "Cénesthésique", "Olfactive")))
C(Carte("scz-s-neg1", "063-11", "signes", "Diagnostic différentiel du syndrome négatif", "truefalse", 5,
    "Syndrome négatif : vrai ou faux ?",
    ["À distinguer d’une dépression et des antipsychotiques"],
    ["Akinésie", "Tristesse", "Iatrogénie"],
    "Différentiel",
    "Le syndrome négatif (émoussement affectif, alogie, aboulie, anhédonie, retrait social) doit être distingué d’une dépression et d’effets indésirables des antipsychotiques (akinésie, syndrome parkinsonien).",
    CNUP, saisie=vrai_faux("V Il peut ressembler à une dépression | Il se confond rarement avec une dépression",
                           "V Les antipsychotiques peuvent le mimer | Les antipsychotiques le font régulièrement disparaître",
                           "V L’aboulie en fait partie | L’aboulie appartient au syndrome positif")))
C(Carte("scz-s-neg2", "063-11", "signes", "Anhédonie", "single", 5,
    "Schizophrénie : incapacité à éprouver du plaisir ?",
    ["Anhédonie"],
    ["Plaisir", "Négatif", "Affect"],
    "Sémiologie",
    "Syndrome négatif : émoussement affectif, alogie (pauvreté du discours), aboulie (perte de volonté), anhédonie (perte du plaisir), retrait social.",
    CNUP, saisie=unique("+Anhédonie", "Aboulie", "Alogie", "Apragmatisme")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("scz-h-aig1", "063-16", "medicaments", "Schizophrénie aiguë : dose", "truefalse", 5,
    "Traitement de la phase aiguë d’une schizophrénie : vrai ou faux ?",
    ["Dose minimale efficace"],
    ["Antipsychotique", "Monothérapie"],
    "Pharmacologie",
    "Antipsychotique de 2e génération en monothérapie, à la dose minimale efficace, évalué après 4 à 6 semaines à dose efficace ; benzodiazépine associée si agitation ou anxiété ; bilan préthérapeutique (ECG, glycémie, lipides, poids).",
    HAS, saisie=vrai_faux("V L’efficacité s’évalue après 4 à 6 semaines | L’efficacité s’évalue après 3 jours",
                          "V Un ECG fait partie du bilan préthérapeutique | Un ECG est inutile avant un antipsychotique",
                          "F Deux antipsychotiques s’associent d’emblée | Un seul antipsychotique est prescrit d’emblée")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("scz-g-del1", "063-08", "signes", "Délire : systématisation", "truefalse", 5,
    "Analyse sémiologique d’un délire : vrai ou faux ?",
    ["Délire paranoïaque : systématisé"],
    ["Adhésion", "Participation affective"],
    "Sémiologie",
    "Un délire s’analyse par ses thèmes (persécution, grandeur, référence…), ses mécanismes (hallucinatoire, interprétatif, intuitif, imaginatif), sa systématisation (systématisé ou non), l’adhésion, la participation affective et le retentissement. La schizophrénie donne un délire paranoïde non systématisé.",
    DSM, saisie=vrai_faux("V Le délire de la schizophrénie est souvent non systématisé | Le délire de la schizophrénie est habituellement bien systématisé",
                          "V La participation affective peut être intense | La participation affective est nulle par définition",
                          "F L’interprétation est un thème délirant | L’interprétation est un mécanisme délirant")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("scz-f-des1", "063-12", "signes", "Désorganisation : rationalisme", "single", 6,
    "Schizophrénie : raisonnement abstrait, pseudo-logique, sans fondement : nom ?",
    ["Rationalisme morbide"],
    ["Pensée", "Logique"],
    "Sémiologie",
    "Syndrome de désorganisation (perte de l’unité psychique) : relâchement des associations, barrages, néologismes, rationalisme morbide, discordance idéo-affective, comportement bizarre, ambivalence.",
    CNUP, saisie=unique("+Rationalisme morbide", "Idée délirante de persécution", "Fuite des idées", "Pensée magique")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("scz-e-dim1", "063-03", "signes", "Dimension négative", "single", 3,
    "Émoussement affectif chez un patient schizophrène : dimension ?",
    ["Négative"],
    ["Retrait", "Aboulie", "Alogie"],
    "Dimension",
    "Trois dimensions principales : positive (délire, hallucinations), négative (émoussement affectif, alogie, aboulie, retrait) et désorganisation ; s’y ajoutent des troubles cognitifs (fonctions exécutives, attention, mémoire).",
    DSM, saisie=unique("+Négative", "Positive", "Désorganisée", "Thymique")))
C(Carte("scz-e-cog1", "063-03", "signes", "Schizophrénie : cognition", "single", 5,
    "Schizophrénie : fonctions cognitives souvent altérées ?",
    ["Fonctions exécutives"],
    ["Planification", "Attention", "Pronostic"],
    "Cognition",
    "Les troubles cognitifs (fonctions exécutives, attention, mémoire de travail) sont fréquents, précèdent souvent la maladie et pèsent sur le pronostic fonctionnel.",
    CNUP, saisie=unique("+Fonctions exécutives", "Langage écrit", "Praxies gestuelles", "Reconnaissance des visages")))
C(Carte("scz-e-nmda1", "063-13", "maladies", "Encéphalite anti-NMDA", "single", 6,
    "Jeune femme, psychose aiguë puis dyskinésies et crises : diagnostic à évoquer ?",
    ["Encéphalite anti-NMDA"],
    ["Auto-immune", "Tératome", "Ponction lombaire"],
    "Diagnostic",
    "L’encéphalite à anticorps anti-récepteur NMDA peut débuter par des troubles psychiatriques, puis mouvements anormaux, crises, troubles de conscience ; rechercher un tératome ovarien.",
    CNUP, saisie=unique("+Encéphalite anti-NMDA", "Schizophrénie précoce", "Trouble conversif", "Manie délirante")))
C(Carte("scz-e-wil1", "063-13", "maladies", "Wilson et psychose", "single", 6,
    "Psychose du sujet jeune avec tremblement et cytolyse : maladie à rechercher ?",
    ["Wilson"],
    ["Cuivre", "Céruloplasmine", "Anneau"],
    "Maladie",
    "Devant un premier épisode psychotique, éliminer les causes organiques : toxiques, médicaments, épilepsie, tumeur, encéphalite, maladie de Wilson (céruloplasmine, cuivre urinaire, anneau de Kayser-Fleischer).",
    CNUP, saisie=unique("+Wilson", "Huntington", "Parkinson", "Creutzfeldt-Jakob")))
C(Carte("scz-e-brf1", "063-14", "maladies", "Trouble psychotique bref", "single", 4,
    "Épisode psychotique de 2 semaines avec retour à l’état antérieur : diagnostic ?",
    ["Trouble psychotique bref"],
    ["Durée", "DSM-5", "Récupération"],
    "Diagnostic",
    "Selon la durée : trouble psychotique bref (< 1 mois, retour à l’état antérieur), trouble schizophréniforme (1 à 6 mois), schizophrénie (≥ 6 mois). Délire congruent à l’humeur : trouble de l’humeur avec caractéristiques psychotiques.",
    DSM, saisie=unique("+Trouble psychotique bref", "Schizophrénie", "Trouble schizophréniforme", "Trouble délirant")))
C(Carte("scz-e-sfm1", "063-14", "seuils", "Trouble schizophréniforme : durée", "single", 4,
    "Trouble schizophréniforme : durée des symptômes ?",
    ["1 à 6 mois"],
    ["DSM-5", "Intermédiaire", "Psychose"],
    "Durée",
    "Trouble psychotique bref < 1 mois ; trouble schizophréniforme de 1 à 6 mois ; schizophrénie ≥ 6 mois.",
    DSM, saisie=unique("+1 à 6 mois", "Moins d’un mois", "Plus de 6 mois", "Plus de 2 ans")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("scz-b-pec2", "063-15", "prises-en-charge", "Schizophrénie et contrainte", "single", 5,
    "Schizophrénie, rechute avec danger et refus de soins : cadre ?",
    ["Soins sans consentement"],
    ["Tiers", "Péril"],
    "Cadre",
    "En cas de refus et de danger, soins sans consentement (tiers, péril imminent, représentant de l’État).",
    HAS, saisie=unique("+Soins sans consentement", "Sortie contre avis médical", "Attente d’une demande spontanée", "Mise sous tutelle préalable")))
C(Carte("scz-b-reh1", "063-18", "prises-en-charge", "Réhabilitation", "multi", 4,
    "Schizophrénie : interventions psychosociales au long cours ?",
    ["Remédiation cognitive, psychoéducation, pair-aidance, logement"],
    ["Rétablissement", "Insertion"],
    "Réhabilitation",
    "Traitement non pharmacologique : psychoéducation (patient et famille), remédiation cognitive, entraînement aux habiletés sociales, TCC des symptômes résiduels, emploi accompagné, aide au logement, pair-aidance.",
    HAS_REHAB, saisie=multiple("+Remédiation cognitive", "+Pair-aidance", "+Aide au logement", "Électroconvulsivothérapie d’entretien", "Isolement thérapeutique prolongé")))
C(Carte("scz-b-reh2", "063-18", "prises-en-charge", "TCC et schizophrénie", "single", 5,
    "Schizophrénie : indication des TCC ?",
    ["Symptômes résiduels"],
    ["Hallucinations persistantes", "Adjuvant"],
    "Cible",
    "Les TCC ciblent les symptômes résiduels (hallucinations, idées délirantes persistantes) en complément des antipsychotiques.",
    HAS_REHAB, saisie=unique("+Symptômes résiduels", "Épisode aigu agité", "Remplacement des antipsychotiques", "Catatonie")))
C(Carte("scz-b-som1", "063-19", "prises-en-charge", "Antipsychotiques : surveillance", "multi", 4,
    "Antipsychotique de 2e génération : surveillance métabolique ?",
    ["Poids, PA, glycémie, lipides"],
    ["Syndrome métabolique", "Calendrier"],
    "Bilan",
    "Comorbidités somatiques (rôle du médecin généraliste) : surveillance avant traitement, à 1 et 3 mois puis tous les ans : poids, tour de taille, pression artérielle, glycémie, bilan lipidique ; ECG ; sevrage tabagique ; soins dentaires ; vaccinations ; dépistage des cancers.",
    HAS, saisie=multiple("+Poids", "+Pression artérielle", "+Glycémie à jeun", "Dosage de la TSH mensuel", "Électroencéphalogramme annuel")))
C(Carte("scz-b-som2", "063-19", "prises-en-charge", "Calendrier de surveillance", "single", 5,
    "Antipsychotique : calendrier du bilan métabolique ?",
    ["Avant, à 1 et 3 mois, puis annuel"],
    ["Initiation", "Suivi"],
    "Rythme",
    "Avant traitement, à 1 mois, 3 mois puis tous les ans (poids mensuel les premiers mois).",
    HAS, saisie=unique("+Avant, à 1 et 3 mois, puis annuel", "Après 5 ans de traitement", "En cas de symptômes", "Une fois par semaine")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("scz-m-lc1", "063-17", "medicaments", "Durée du traitement antipsychotique", "single", 5,
    "Premier épisode psychotique : durée minimale du traitement ?",
    ["1 à 2 ans"],
    ["Rechute", "Maintien"],
    "Durée",
    "Après un premier épisode, maintien au moins 1 à 2 ans après la rémission, plus longtemps après une rechute. Résistance (échec de 2 antipsychotiques à dose efficace pendant 6 semaines) : clozapine, avec surveillance de la NFS (agranulocytose).",
    HAS, saisie=unique("+1 à 2 ans", "3 mois", "6 semaines", "10 jours")))
C(Carte("scz-m-lc2", "063-17", "medicaments", "Schizophrénie résistante", "single", 5,
    "Schizophrénie résistante : définition ?",
    ["Échec de 2 antipsychotiques"],
    ["Clozapine", "6 semaines"],
    "Définition",
    "Résistance : échec de 2 antipsychotiques différents à dose efficace pendant au moins 6 semaines, observance vérifiée : clozapine.",
    WFSBP, saisie=unique("+Échec de 2 antipsychotiques", "Échec d’un antidépresseur", "Une rechute en 1 an", "Hospitalisation sous contrainte")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("scz-r-deb1", "063-09", "maladies", "Début de la schizophrénie", "multiple", 4,
    "Modes de début d’une schizophrénie ?",
    ["Insidieux avec retrait social", "Épisode psychotique bref", "Épisode thymique atypique"],
    ["Adolescence", "Cannabis"],
    "Début",
    "Début le plus souvent à la fin de l’adolescence ou chez le jeune adulte : insidieux (retrait social, baisse des résultats, bizarreries), aigu (épisode psychotique bref), épisode thymique atypique ; facteurs : consommation de cannabis.",
    CNUP, saisie=multiple("+Insidieux avec retrait social", "+Épisode psychotique bref", "+Épisode thymique atypique", "Démence précoce après 60 ans", "Crise convulsive inaugurale")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("scz-t-def1", "063-02", "seuils", "Durée pour schizophrénie", "match", 4,
    "Schizophrénie : durée minimale ?",
    ["Appariement"],
    ["Classification", "Piège"],
    "Définition",
    "DSM-5 : symptômes ≥ 6 mois dont ≥ 1 mois de phase active ; CIM-10 et CIM-11 : ≥ 1 mois de symptômes. Divergence classique : la question doit nommer la classification. Symptômes : délire, hallucinations, discours désorganisé, comportement désorganisé, symptômes négatifs.",
    DSM, saisie=appariement(("DSM-5", "6 mois"), ("CIM-10", "1 mois"), ("Schizophréniforme (DSM-5)", "1 à 6 mois"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("scz-o-dop1", "063-07", "mecanismes", "Hypothèse dopaminergique de la schizophrénie", "match", 4,
    "Voie dopaminergique et perturbation : appariez.",
    ["Appariement"],
    ["Symptômes", "Voie"],
    "Dopamine",
    "Hyperdopaminergie mésolimbique : symptômes positifs. Hypodopaminergie mésocorticale : symptômes négatifs et cognitifs. Blocage tubéro-infundibulaire par les antipsychotiques : hyperprolactinémie ; nigrostriée : effets extrapyramidaux.",
    CNUP, saisie=appariement(("Mésolimbique", "Excès : signes positifs"), ("Mésocorticale", "Défaut : signes négatifs"), ("Tubéro-infundibulaire bloquée", "Hyperprolactinémie"), ("Nigrostriée bloquée", "Syndrome extrapyramidal"))))
C(Carte("scz-o-env1", "063-07", "etiologies", "Facteurs de risque environnementaux de schizophrénie", "multiple", 3,
    "Schizophrénie : facteurs environnementaux ?",
    ["Cannabis à l’adolescence", "Migration", "Urbanicité", "Complications obstétricales"],
    ["Vulnérabilité", "Stress"],
    "Multifactoriel",
    "Étiologie multifactorielle (modèle vulnérabilité-stress) : héritabilité élevée et polygénique, facteurs environnementaux (complications obstétricales, infections prénatales, cannabis à l’adolescence, migration, urbanicité, traumatismes infantiles).",
    CNUP, saisie=multiple("+Cannabis à l’adolescence", "+Migration", "+Urbanicité", "+Complications obstétricales", "Allaitement maternel", "Activité physique")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("scz-l-sa1", "063-04", "scores", "Trouble schizo-affectif", "unique", 4,
    "Trouble schizo-affectif (DSM-5) : critère distinctif ?",
    ["≥ 2 semaines de délire sans épisode thymique"],
    ["Thymie", "Psychose"],
    "Critère",
    "Trouble schizo-affectif (DSM-5) : épisode thymique majeur (dépressif ou maniaque) concomitant des symptômes de schizophrénie, avec au moins 2 semaines de délire ou d’hallucinations sans épisode thymique ; les épisodes thymiques occupent la majeure partie de l’évolution.",
    DSM, saisie=unique("+≥ 2 semaines de délire sans épisode thymique", "Délire limité aux épisodes thymiques", "Hallucinations pendant 1 jour", "Épisodes thymiques brefs et rares")))
C(Carte("scz-l-sa2", "063-04", "scores", "Schizo-affectif : évolution", "truefalse", 4,
    "Schizo-affectif : durée des épisodes, vrai ou faux ?",
    ["Évaluer"],
    ["Thymie", "Psychose"],
    "Définition",
    "Dans le trouble schizo-affectif, les épisodes thymiques occupent la majeure partie de la durée totale de l’évolution, et les symptômes psychotiques persistent au moins 2 semaines en dehors de tout épisode thymique (sinon : trouble thymique avec caractéristiques psychotiques).",
    DSM, saisie=vrai_faux("V Thymie présente la majeure partie du temps | Thymie présente brièvement", "V Délire au moins 2 semaines hors épisode | Délire limité aux épisodes thymiques", "V Classé dans le DSM-5 | Absent du DSM-5")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("scz-a-epi1", "063-05", "sante-publique", "Schizophrénie : épidémiologie", "truefalse", 2,
    "Schizophrénie : vrai ou faux ?",
    ["Évaluer"],
    ["Prévalence", "Mortalité"],
    "Épidémiologie",
    "Prévalence vie entière d’environ 0,7 à 1 %, légère prédominance masculine, début plus précoce chez l’homme. Espérance de vie réduite d’environ 15 ans : suicide et surtout mortalité cardiovasculaire (tabac, syndrome métabolique).",
    HAS, saisie=vrai_faux("V Légère prédominance masculine | Nette prédominance féminine", "V Surmortalité cardiovasculaire | Mortalité cardiovasculaire réduite", "V Prévalence proche de 1 % | Prévalence proche de 10 %")))
C(Carte("scz-a-fdr1", "063-06", "etiologies", "Schizophrénie : facteurs de risque", "multiple", 3,
    "Schizophrénie : facteurs de risque ?",
    ["Complications obstétricales", "Âge paternel élevé", "Cannabis à l’adolescence"],
    ["Héritabilité", "Environnement"],
    "Facteurs",
    "Héritabilité élevée (environ 80 %) ; facteurs environnementaux : complications obstétricales, infections prénatales, âge paternel élevé, naissance en hiver, urbanité, migration, cannabis à l’adolescence. Pronostic défavorable : mauvais niveau prémorbide, début insidieux, durée de psychose non traitée longue, symptômes négatifs.",
    HAS, saisie=multiple("+Complications obstétricales", "+Âge paternel élevé", "+Cannabis à l’adolescence", "Naissance en été", "Vie en milieu rural")))
C(Carte("scz-a-pro1", "063-06", "complications", "Schizophrénie : pronostic", "multiple", 3,
    "Schizophrénie : facteurs de mauvais pronostic ?",
    ["Durée de psychose non traitée longue", "Mauvais niveau prémorbide", "Début insidieux"],
    ["Évolution", "Fonctionnement"],
    "Pronostic",
    "Mauvais pronostic : sexe masculin, début précoce et insidieux, mauvais niveau prémorbide, durée de psychose non traitée longue, symptômes négatifs prédominants, consommation de toxiques, mauvaise observance.",
    HAS, saisie=multiple("+Durée de psychose non traitée longue", "+Mauvais niveau prémorbide", "+Début insidieux", "Début brutal avec facteur déclenchant", "Symptômes positifs prédominants")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("scz-n2-dd1", "063-13", "maladies", "Psychose et cause organique", "match", 4,
    "Indice et diagnostic différentiel d’une psychose : appariez.",
    ["Appariement"],
    ["Psychose", "Neurologie"],
    "Différentiels",
    "Jeune femme, troubles psychiatriques puis mouvements anormaux et crises : encéphalite à anticorps anti-NMDA récepteur, rechercher un tératome ovarien. Anneau de Kayser-Fleischer : maladie de Wilson. Fièvre et confusion : encéphalite herpétique. Devant un premier épisode psychotique, examen neurologique, bilan biologique, imagerie.",
    CNUP, saisie=appariement(("Mouvements anormaux et tératome", "Encéphalite anti-NMDA"), ("Anneau de Kayser-Fleischer", "Maladie de Wilson"), ("Fièvre et confusion aiguë", "Encéphalite herpétique"))))
C(Carte("scz-n2-pos1", "063-10", "signes", "Hallucinations acoustico-verbales", "multiple", 3,
    "Syndrome positif : exemples d’hallucinations acoustico-verbales ?",
    ["Voix commentant les actes", "Voix donnant des ordres"],
    ["Psychose", "Hallucinations"],
    "Sémiologie",
    "Hallucinations acoustico-verbales : voix commentant les actes, donnant des ordres, dialoguant. Les hallucinations intrapsychiques n’ont pas de caractère sensoriel. Idées délirantes de référence, d’influence, de persécution.",
    DSM, saisie=multiple("+Voix commentant les actes", "+Voix donnant des ordres", "Acouphènes pulsatiles", "Hypoacousie brusque")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("scz-q2-dim1", "063-03", "signes", "Dimensions de la schizophrénie", "match", 2,
    "Symptôme et dimension de la schizophrénie : appariez.",
    ["Appariement"],
    ["Psychose", "Dimension"],
    "Dimensions",
    "Trois dimensions : positive (délire, hallucinations), négative (émoussement affectif, apragmatisme, alogie, retrait), désorganisation (discours, comportement, affects). S’y ajoutent les troubles cognitifs, qui précèdent souvent la maladie et pèsent sur le pronostic fonctionnel.",
    DSM, saisie=appariement(("Hallucinations", "Positive"), ("Apragmatisme", "Négative"), ("Discours incohérent", "Désorganisation"))))

# --- couverture 2026-12 (vague 28) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("scz-y2-mul1", "063-07", "mecanismes", "Étiologie multifactorielle de la schizophrénie", "multiple", 2,
    "Schizophrénie : facteurs étiologiques ?",
    ["Cannabis", "Infections prénatales", "Traumatismes infantiles"],
    ["Psychose", "Vulnérabilité"],
    "Multifactoriel",
    "Modèle vulnérabilité-stress : héritabilité élevée (≈ 80 %), facteurs environnementaux : complications obstétricales, infections prénatales, naissance en fin d’hiver, urbanité, migration, cannabis, traumatismes infantiles.",
    CNUP, saisie=multiple("+Cannabis", "+Infections prénatales", "+Traumatismes infantiles", "Hypothyroïdie", "Excès de sommeil")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("scz-b3-del1", "063-08", "signes", "Délire : mécanismes", "unique", 2,
    "Délire fondé sur des déductions fausses à partir de faits réels : mécanisme ?",
    ["Interprétatif"],
    ["Délire", "Analyse"],
    "Mécanisme",
    "Analyse sémiologique d’un délire : thème (persécution, grandeur, mystique, jalousie…), mécanisme (hallucinatoire, interprétatif, intuitif, imaginatif), systématisation, adhésion, retentissement thymique et comportemental. Délire paranoïaque : systématisé, interprétatif.",
    DSM, saisie=unique("+Interprétatif", "Hallucinatoire", "Intuitif", "Imaginatif")))
C(Carte("scz-b3-neg1", "063-11", "signes", "Syndrome négatif : diagnostic différentiel", "multiple", 2,
    "Syndrome négatif : diagnostics différentiels ?",
    ["Épisode dépressif", "Effets des antipsychotiques"],
    ["Schizophrénie", "Retrait"],
    "Différentiel",
    "Syndrome négatif : émoussement affectif, alogie (pauvreté du discours), aboulie (perte de volonté), anhédonie (perte du plaisir), retrait social ; à distinguer d’une dépression et d’effets indésirables des antipsychotiques (syndrome extrapyramidal).",
    DSM, saisie=multiple("+Épisode dépressif", "+Effets des antipsychotiques", "Épisode maniaque", "Hallucinations auditives")))
C(Carte("scz-b3-soin1", "063-15", "prises-en-charge", "Schizophrénie : soins sans consentement", "multiple", 2,
    "Schizophrénie en rechute avec refus de soins : modalités possibles ?",
    ["Demande d’un tiers", "Péril imminent", "Décision du représentant de l’État"],
    ["Psychose", "Rechute"],
    "Modalités",
    "Prise en charge précoce, globale et continue : antipsychotique, psychoéducation, réhabilitation, information du patient, suivi somatique par le médecin traitant. Rechute avec refus de soins : soins sans consentement à la demande d’un tiers, en cas de péril imminent, ou sur décision du représentant de l’État.",
    HAS, saisie=multiple("+Demande d’un tiers", "+Péril imminent", "+Décision du représentant de l’État", "Ordonnance du juge des enfants", "Décision de la famille sans certificat")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("scz-c3-cog1", "063-03", "signes", "Schizophrénie : cognition", "truefalse", 2,
    "Schizophrénie et cognition : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Schizophrénie", "Cognition"],
    "Cognition",
    "Trois dimensions principales : positive (délire, hallucinations), négative (émoussement affectif, aboulie, alogie), désorganisation ; troubles cognitifs (attention, mémoire de travail, fonctions exécutives) fréquents, qui précèdent souvent la maladie et pèsent sur le pronostic fonctionnel.",
    CNUP, saisie=vrai_faux("V Troubles cognitifs fréquents | Cognition intacte", "V Pèsent sur le pronostic fonctionnel | Sans impact fonctionnel", "V Précèdent souvent la maladie | Apparaissent après 10 ans d’évolution")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("scz-d3-cloz1", "063-17", "medicaments", "Clozapine : surveillance", "unique", 2,
    "Clozapine : surveillance hématologique imposée ?",
    ["NFS régulière"],
    ["Antipsychotique", "Sang"],
    "Surveillance",
    "Schizophrénie résistante : échec de 2 antipsychotiques différents à dose efficace pendant au moins 6 semaines : clozapine (surveillance de la NFS hebdomadaire, puis mensuelle jusqu’à 1 an, puis espacée, pour l’agranulocytose, myocardite, constipation) ; après un premier épisode, traitement 1 à 2 ans, plus longtemps après une rechute.",
    HAS, saisie=unique("+NFS régulière", "Dosage de la lithiémie", "Fond d’œil annuel", "Électromyogramme")))
C(Carte("scz-d3-bref1", "063-14", "maladies", "Trouble psychotique bref", "match", 2,
    "Durée des symptômes psychotiques et diagnostic : appariez.",
    ["Appariement"],
    ["Psychose", "Durée"],
    "Durée",
    "Diagnostics différentiels de la schizophrénie : trouble psychotique bref (moins d’1 mois avec retour à l’état antérieur), trouble schizophréniforme (1 à 6 mois), schizophrénie (plus de 6 mois) ; trouble schizoaffectif ; épisode thymique avec délire congruent à l’humeur ; causes organiques et toxiques.",
    DSM, saisie=appariement(("Moins d’1 mois", "Trouble psychotique bref"), ("1 à 6 mois", "Trouble schizophréniforme"), ("Plus de 6 mois", "Schizophrénie"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("scz-e3-som1", "063-19", "prises-en-charge", "Schizophrénie : santé somatique", "multiple", 2,
    "Patient schizophrène : rôle du médecin généraliste ?",
    ["Surveillance métabolique", "Sevrage tabagique", "Dépistages des cancers"],
    ["Psychose", "Médecine générale"],
    "Rôle",
    "Comorbidités non psychiatriques de la schizophrénie : espérance de vie réduite de 15 à 20 ans (maladies cardiovasculaires, métaboliques, tabac, cancers) ; rôle du médecin généraliste : surveillance métabolique sous antipsychotique (poids, PA, glycémie, lipides avant, à 1 et 3 mois puis annuelle), sevrage tabagique, dépistages, vaccinations, soins dentaires, coordination avec le psychiatre.",
    HAS, saisie=multiple("+Surveillance métabolique", "+Sevrage tabagique", "+Dépistages des cancers", "Adaptation de l’antipsychotique à sa place", "Arrêt de l’antipsychotique")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("scz-g3-dd1", "063-13", "biologie", "Psychose : bilan organique", "multiple", 2,
    "Premier épisode psychotique : bilan biologique de base ?",
    ["TSH", "Calcémie", "Sérologies VIH et syphilis"],
    ["Psychose", "Bilan"],
    "Bilan",
    "Premier épisode psychotique : éliminer une cause non psychiatrique : toxiques (cannabis, cocaïne, amphétamines), iatrogénie (corticoïdes, L-dopa), épilepsie temporale, tumeur, encéphalite (auto-immune, virale), Wilson, dysthyroïdie, VIH, syphilis ; bilan : NFS, ionogramme, calcémie, glycémie, TSH, toxiques urinaires, sérologies VIH et syphilis, IRM cérébrale.",
    CNUP, saisie=multiple("+TSH", "+Calcémie", "+Sérologies VIH et syphilis", "Dosage de la prolactine isolé", "Dosage de la vitamine A")))
C(Carte("scz-g3-del1", "063-08", "signes", "Délire : systématisation", "unique", 3,
    "Délire cohérent, logique, organisé autour d’un thème unique : caractère ?",
    ["Systématisé"],
    ["Délire", "Sémiologie"],
    "Organisation",
    "Analyse d’un délire : thèmes (persécution, mégalomanie, érotomanie, jalousie, mystique), mécanismes (hallucinatoire, interprétatif, intuitif, imaginatif), systématisation (systématisé : cohérent, en secteur ou en réseau, paranoïaque ; non systématisé : flou, incohérent, schizophrénie), adhésion, retentissement thymique et comportemental.",
    DSM, saisie=unique("+Systématisé", "Non systématisé", "Hallucinatoire", "Imaginatif")))
C(Carte("scz-g3-neg1", "063-12", "signes", "Schizophrénie : syndrome négatif", "multiple", 2,
    "Syndrome négatif de la schizophrénie : signes ?",
    ["Émoussement affectif", "Apragmatisme", "Alogie"],
    ["Schizophrénie", "Sémiologie"],
    "Négatif",
    "Schizophrénie : syndrome positif (délire, hallucinations), syndrome de désorganisation (barrages, néologismes, discordance, comportement bizarre), syndrome négatif (émoussement affectif, alogie, apragmatisme, aboulie, anhédonie, retrait social).",
    CIM, saisie=multiple("+Émoussement affectif", "+Apragmatisme", "+Alogie", "Néologismes", "Hallucinations auditives")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("scz-h3-neg2", "063-11", "signes", "Syndrome négatif : vocabulaire", "match", 2,
    "Symptôme négatif et définition : appariez.",
    ["Appariement"],
    ["Schizophrénie", "Négatif"],
    "Définitions",
    "Syndrome négatif : alogie (pauvreté du discours), aboulie (perte de volonté), anhédonie (perte du plaisir), apragmatisme, émoussement affectif ; distinguer d’effets indésirables des antipsychotiques (akinésie) et d’une dépression.",
    CNUP, saisie=appariement(("Alogie", "Pauvreté du discours"), ("Aboulie", "Perte de volonté"), ("Anhédonie", "Perte du plaisir"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("scz-i3-pec1", "063-15", "prises-en-charge", "Schizophrénie : principes", "multiple", 2,
    "Premier épisode psychotique : axes du suivi au long cours ?",
    ["Prise en charge précoce", "Suivi somatique par le médecin traitant", "Soins sans consentement si nécessaire"],
    ["Psychose", "Schizophrénie"],
    "Principes",
    "Schizophrénie : prise en charge précoce, continue et globale (antipsychotique, psychothérapie, réhabilitation psychosociale), information du patient et de la famille (psychoéducation), suivi somatique par le médecin traitant (syndrome métabolique), soins sans consentement si nécessaire.",
    HAS, saisie=multiple("+Prise en charge précoce", "+Suivi somatique par le médecin traitant", "+Soins sans consentement si nécessaire", "Traitement limité à la phase aiguë", "Arrêt du suivi après la rémission")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("scz-j3-long1", "063-17", "medicaments", "Schizophrénie : traitement au long cours", "truefalse", 2,
    "Antipsychotique au long cours dans la schizophrénie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Psychose", "Durée"],
    "Maintien",
    "Après un premier épisode, maintien au moins 1 à 2 ans après la rémission, plus longtemps après une rechute ; résistance = échec de 2 antipsychotiques différents à dose efficace pendant au moins 6 semaines : clozapine (NFS hebdomadaire, puis mensuelle jusqu’à 1 an, puis espacée, pour l’agranulocytose, risque de myocardite, constipation).",
    CNUP, saisie=vrai_faux("V Maintien 1 à 2 ans après un premier épisode | Arrêt dès la rémission d’un premier épisode", "V Résistance après échec de 2 antipsychotiques | Résistance après échec d’un antipsychotique", "F Clozapine sans surveillance de la NFS | Clozapine avec surveillance de la NFS")))
C(Carte("scz-j3-dd1", "063-14", "maladies", "Schizophrénie : différentiels psychiatriques", "match", 3,
    "Associer chaque tableau au diagnostic différentiel",
    ["Appariement"],
    ["Psychose", "Délire"],
    "Différentiel",
    "Diagnostics différentiels (DSM-5) : trouble psychotique bref (moins d’1 mois avec retour à l’état antérieur), trouble schizophréniforme (1 à 6 mois), trouble schizo-affectif, épisode thymique avec délire congruent à l’humeur, trouble délirant persistant (délire systématisé sans désorganisation ni déclin) ; éliminer causes organiques et toxiques.",
    DSM, saisie=appariement(("Moins d’1 mois puis retour à l’état antérieur", "Trouble psychotique bref"), ("Délire systématisé sans déclin", "Trouble délirant persistant"), ("Délire congruent à l’humeur", "Épisode thymique psychotique"), ("Durée de 1 à 6 mois", "Trouble schizophréniforme"))))
C(Carte("scz-j3-nph1", "063-18", "prises-en-charge", "Schizophrénie : non pharmacologique", "multiple", 2,
    "Schizophrénie : traitements non pharmacologiques ?",
    ["Entraînement aux habiletés sociales", "TCC des hallucinations persistantes", "Remédiation cognitive"],
    ["Psychose", "Réhabilitation"],
    "Psychosocial",
    "Traitement non pharmacologique au long cours : psychoéducation, remédiation cognitive, entraînement aux habiletés sociales, réhabilitation psychosociale ; les TCC ciblent les symptômes résiduels (idées délirantes persistantes, hallucinations) ; soutien des familles.",
    HAS_REHAB, saisie=multiple("+Entraînement aux habiletés sociales", "+TCC des hallucinations persistantes", "+Remédiation cognitive", "Psychanalyse de première intention", "Isolement social prolongé")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("scz-k3-eti1", "063-07", "mecanismes", "Schizophrénie : étiologie multifactorielle", "truefalse", 2,
    "Étiologie de la schizophrénie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Psychose", "Gènes"],
    "Vulnérabilité",
    "Étiologie multifactorielle (modèle vulnérabilité-stress) : héritabilité élevée, polygénique ; facteurs environnementaux : complications obstétricales, naissance en fin d’hiver, cannabis, migration, urbanité ; hypothèse dopaminergique (blocage tubéro-infundibulaire par les antipsychotiques : hyperprolactinémie) ; troubles cognitifs.",
    CNUP, saisie=vrai_faux("V Héritabilité élevée | Héritabilité nulle", "V Transmission polygénique | Transmission monogénique", "F Cannabis sans effet sur le risque | Cannabis augmentant le risque")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("scz-m3-del1", "063-08", "signes", "Syndrome délirant : mécanismes et thèmes", "match", 2,
    "Associer chaque élément d’un délire à sa catégorie",
    ["Appariement"],
    ["Délire", "Sémiologie"],
    "Analyse",
    "Analyse sémiologique d’un délire : thèmes (persécution, référence, influence, mégalomanie, mystique, érotomanie, jalousie), mécanismes (interprétatif, intuitif, hallucinatoire, imaginatif), systématisation (systématisé ou non systématisé, incohérent dans la schizophrénie), adhésion, retentissement thymique et comportemental.",
    CNUP, saisie=appariement(("Intuitif", "Mécanisme"), ("Mégalomanie", "Thème"), ("Non systématisé", "Organisation"), ("Influence", "Thème de contrôle externe"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("scz-n3-pec1", "063-15", "prises-en-charge", "Schizophrénie : principes de prise en charge", "multiple", 2,
    "Schizophrénie : principes généraux de prise en charge ?",
    ["Psychoéducation du patient", "Réhabilitation psychosociale", "Surveillance du syndrome métabolique", "Antipsychotique à dose minimale efficace"],
    ["Psychose", "Suivi"],
    "Prise en charge",
    "Prise en charge globale et au long cours : antipsychotique en monothérapie à dose minimale efficace, information du patient et psychoéducation, réhabilitation psychosociale (remédiation cognitive, insertion), suivi somatique par le médecin traitant (syndrome métabolique, tabac), soins sans consentement en cas de rechute avec refus de soins et danger ; implication de la famille.",
    HAS, saisie=multiple("+Psychoéducation du patient", "+Réhabilitation psychosociale", "+Surveillance du syndrome métabolique", "+Antipsychotique à dose minimale efficace", "Association de deux antipsychotiques d’emblée", "Isolement social prolongé")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("scz-s3-irm1", "063-13", "imagerie", "Premier épisode psychotique : imagerie", "unique", 2,
    "Premier épisode psychotique : imagerie cérébrale ?",
    ["IRM cérébrale recommandée"],
    ["Psychose", "Cerveau"],
    "Imagerie",
    "Devant un premier épisode psychotique : éliminer une cause non psychiatrique (toxiques, médicaments, épilepsie, tumeur, encéphalite auto-immune, maladie de Wilson, dysthyroïdie) : examen neurologique, bilan biologique, IRM cérébrale ; l’encéphalite à anticorps anti-NMDA récepteur peut débuter par des troubles psychiatriques.",
    HAS, saisie=unique("+IRM cérébrale recommandée", "Inutile", "Scanner cérébral annuel systématique", "EEG seul")))
C(Carte("scz-s3-apg1", "063-16", "medicaments", "Schizophrénie aiguë : molécules", "multiple", 2,
    "Schizophrénie, phase aiguë : antipsychotiques de deuxième génération ?",
    ["Aripiprazole", "Rispéridone", "Olanzapine"],
    ["Psychose", "Molécules"],
    "Molécules",
    "Phase aiguë d’une schizophrénie : antipsychotique de deuxième génération en monothérapie (aripiprazole, rispéridone, olanzapine…), à dose minimale efficace, avec évaluation à 4-6 semaines ; l’halopéridol est un antipsychotique de première génération ; le lithium est un thymorégulateur.",
    HAS, saisie=multiple("+Aripiprazole", "+Rispéridone", "+Olanzapine", "Halopéridol", "Lithium")))
C(Carte("scz-s3-mec1", "063-08", "signes", "Délire : mécanismes", "multiple", 2,
    "Syndrome délirant : mécanismes possibles ?",
    ["Interprétatif", "Hallucinatoire", "Imaginatif"],
    ["Délire", "Sémiologie"],
    "Mécanismes",
    "Analyse sémiologique d’un délire : mécanismes (interprétatif, hallucinatoire, intuitif, imaginatif), thèmes (persécution, référence, grandeur, mystique, érotomanie), systématisation, adhésion, retentissement thymique et comportemental ; la persécution et le mysticisme sont des thèmes, non des mécanismes.",
    CNUP, saisie=multiple("+Interprétatif", "+Hallucinatoire", "+Imaginatif", "Mystique", "Persécution")))
C(Carte("scz-s3-inf1", "063-10", "signes", "Syndrome d’influence", "unique", 2,
    "Sentiment que ses actes et pensées sont imposés par une force extérieure : terme ?",
    ["Syndrome d’influence"],
    ["Psychose", "Pensée"],
    "Terme",
    "Syndrome positif : idées délirantes, hallucinations acoustico-verbales (voix qui dialoguent, commentent, insultent), hallucinations intrapsychiques sans caractère sensoriel, automatisme mental, syndrome d’influence (actes et pensées imposés par une force extérieure).",
    CNUP, saisie=unique("+Syndrome d’influence", "Hallucination visuelle", "Délire de grandeur", "Dépersonnalisation")))
C(Carte("scz-s3-aki1", "063-11", "etiologies", "Syndrome négatif : différentiel", "unique", 2,
    "Syndrome négatif apparent chez un schizophrène traité : cause iatrogène à évoquer ?",
    ["Akinésie sous antipsychotique"],
    ["Psychose", "Traitement"],
    "Iatrogène",
    "Syndrome négatif : émoussement affectif, alogie (pauvreté du discours), apragmatisme, anhédonie, retrait social ; diagnostics différentiels : épisode dépressif, akinésie et effets indésirables des antipsychotiques (syndrome parkinsonien), consommation de toxiques.",
    CNUP, saisie=unique("+Akinésie sous antipsychotique", "Syndrome de sevrage tabagique récent", "Prise prolongée de paracétamol", "Antibiothérapie par bêta-lactamine")))
C(Carte("scz-s3-sph1", "063-12", "signes", "Désorganisation : sphères", "multiple", 2,
    "Syndrome de désorganisation : sphères atteintes ?",
    ["Intellectuelle", "Affective", "Comportementale"],
    ["Psychose", "Dissociation"],
    "Sphères",
    "Syndrome de désorganisation (dissociation) : il traduit une perte de l’unité psychique ; sphère intellectuelle (relâchement des associations, barrages, diffluence), affective (ambivalence, discordance) et comportementale (bizarreries, maniérisme) ; à distinguer du syndrome négatif (retrait social, apragmatisme).",
    CNUP, saisie=multiple("+Intellectuelle", "+Affective", "+Comportementale", "Sensorielle", "Motrice pure")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("scz-ov1-hal", "063-10", "signes", "Schizophrénie : hallucinations", "unique", 3,
    "Schizophrénie : type d’hallucinations le plus fréquent ?",
    ["Hallucinations auditives"],
    ["Voix", "Syndrome positif"],
    "Fréquence",
    "Schizophrénie, syndrome positif : idées délirantes et hallucinations, surtout acoustico-verbales (voix qui commentent les actes, dialoguent ou donnent des ordres), parfois intrapsychiques ; les hallucinations visuelles, olfactives ou gustatives sont plus rares et doivent faire rechercher une cause organique ou toxique.",
    CNUP, saisie=unique("+Hallucinations auditives", "Hallucinations visuelles", "Hallucinations olfactives", "Hallucinations gustatives")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("scz-ov4-dx1", "063-02", "maladies", "Schizophrénie : critère de durée", "unique", 6,
    "Délire, hallucinations et retrait depuis {7-14} mois : diagnostic ?",
    ["Schizophrénie"],
    ["Durée", "Retentissement"],
    "Plus de 6 mois",
    "DSM-5 : schizophrénie si les troubles durent au moins 6 mois, dont au moins 1 mois de symptômes francs (délire, hallucinations, désorganisation, symptômes négatifs), avec retentissement fonctionnel. Moins d’un mois avec retour à l’état antérieur : trouble psychotique bref ; de 1 à 6 mois : trouble schizophréniforme ; délire isolé sans hallucinations au premier plan : trouble délirant.",
    DSM, saisie=unique("+Schizophrénie", "Trouble schizophréniforme", "Trouble psychotique bref", "Trouble délirant persistant")))
C(Carte("scz-ov4-sfm1", "063-14", "maladies", "Trouble schizophréniforme", "unique", 5,
    "Délire et hallucinations depuis {6-20} semaines : diagnostic ?",
    ["Trouble schizophréniforme"],
    ["Durée", "Évolution"],
    "Entre 1 et 6 mois",
    "Mêmes symptômes que la schizophrénie mais durée totale entre 1 et 6 mois (DSM-5), sans exigence de retentissement fonctionnel ; environ deux tiers évoluent vers une schizophrénie. Moins d’un mois avec retour à l’état antérieur : trouble psychotique bref. Plus de 6 mois : schizophrénie.",
    DSM, saisie=unique("+Trouble schizophréniforme", "Schizophrénie", "Trouble psychotique bref", "Trouble schizo-affectif")))
C(Carte("scz-ov4-cloz1", "063-17", "medicaments", "Schizophrénie résistante : traitement", "unique", 5,
    "Schizophrénie, échec de {deux|trois} antipsychotiques bien conduits : traitement ?",
    ["Clozapine"],
    ["Résistance", "Surveillance"],
    "Résistance",
    "Schizophrénie résistante : échec d’au moins deux antipsychotiques différents, à dose efficace pendant au moins 6 semaines, observance vérifiée. Traitement : clozapine, seul antipsychotique ayant prouvé sa supériorité dans cette situation, avec surveillance obligatoire de la NFS (risque d’agranulocytose) et de la constipation, des crises comitiales et du poids.",
    WFSBP, saisie=unique("+Clozapine", "Halopéridol à forte dose", "Association de deux antipsychotiques", "Lithium")))
C(Carte("scz-ov4-agra1", "063-17", "complications", "Clozapine : agranulocytose", "unique", 5,
    "Sous clozapine depuis {3-12} semaines, fièvre à {38,5-39,8} °C, angine : examen urgent ?",
    ["NFS en urgence"],
    ["Neutrophiles", "Infection"],
    "Agranulocytose",
    "Fièvre ou angine sous clozapine : NFS en urgence à la recherche d’une agranulocytose (risque maximal pendant les 18 premières semaines, d’où la NFS hebdomadaire, puis mensuelle jusqu’à 1 an, puis espacée) ; si neutrophiles < 1 G/L : arrêt immédiat et définitif de la clozapine ; sous 0,5 G/L, prise en charge d’une agranulocytose fébrile.",
    WFSBP, saisie=unique("+NFS en urgence", "CRP", "TDR streptococcique", "Radiographie thoracique")))
C(Carte("scz-ov4-org1", "063-13", "maladies", "Psychose et encéphalite", "unique", 7,
    "Épisode psychotique aigu, crises convulsives, mouvements anormaux : diagnostic à évoquer ?",
    ["Encéphalite auto-immune"],
    ["Organicité", "Neurologie"],
    "Signes neurologiques",
    "Un épisode psychotique avec signes neurologiques (crises, mouvements anormaux, troubles de vigilance, dysautonomie) fait évoquer une encéphalite, notamment auto-immune à anticorps anti-récepteur NMDA (femme jeune, tératome ovarien possible) : IRM, EEG, ponction lombaire avec recherche d’anticorps.",
    CNUP, saisie=unique("+Encéphalite auto-immune", "Schizophrénie débutante", "Trouble psychotique bref", "Dépression avec caractéristiques psychotiques")))
C(Carte("scz-ov4-tox1", "063-13", "germes", "Psychose induite par les psychostimulants", "unique", 7,
    "Après une soirée : persécution, mydriase, tachycardie. Toxique en cause ?",
    ["Psychostimulants"],
    ["Toxiques", "Pupilles"],
    "Syndrome adrénergique",
    "Délire de persécution aigu avec syndrome sympathomimétique (mydriase, tachycardie, hypertension, hyperthermie, agitation) : psychostimulants (amphétamines, MDMA, cocaïne). Les opioïdes donnent un myosis et une dépression respiratoire, les benzodiazépines et l’alcool une sédation. Recherche urinaire de toxiques devant tout premier épisode psychotique.",
    CNUP, saisie=unique("+Psychostimulants", "Opioïdes", "Alcool", "Benzodiazépines")))
C(Carte("scz-ov4-neg1", "063-11", "signes", "Syndrome négatif : reconnaissance", "unique", 6,
    "Schizophrénie, parle peu, mimique pauvre, sans activité depuis des mois : syndrome ?",
    ["Syndrome négatif"],
    ["Déficit", "Pronostic"],
    "Appauvrissement",
    "Dimension négative : émoussement affectif (mimique pauvre), alogie (discours pauvre), apragmatisme et aboulie (inactivité), anhédonie, retrait social. Elle pèse sur le pronostic fonctionnel et répond mal aux antipsychotiques ; penser aux diagnostics différentiels : dépression, akinésie induite par les antipsychotiques.",
    CNUP, saisie=unique("+Syndrome négatif", "Syndrome positif", "Syndrome de désorganisation", "Syndrome délirant")))
C(Carte("scz-ov4-des1", "063-12", "signes", "Désorganisation : barrage", "unique", 6,
    "Schizophrénie, interruption brusque au milieu des phrases : signe ?",
    ["Barrage"],
    ["Discours", "Pensée"],
    "Arrêt brutal",
    "Barrage : interruption brutale du discours, avec reprise sur le même thème ou sur un autre ; fading : ralentissement progressif du discours jusqu’à l’arrêt. Tous deux traduisent la désorganisation de la pensée, comme les néologismes, la diffluence et le relâchement des associations. L’alogie (pauvreté du discours) relève du syndrome négatif.",
    CNUP, saisie=unique("+Barrage", "Fading mental", "Alogie", "Néologisme")))
C(Carte("scz-ov4-div1", "063-10", "signes", "Automatisme mental : divulgation", "unique", 6,
    "« Tout le monde sait ce que je pense » : signe ?",
    ["Divulgation de la pensée"],
    ["Automatisme mental", "Positif"],
    "Connue des autres",
    "Automatisme mental (syndrome positif) : divulgation de la pensée (les autres connaissent ses pensées), vol de la pensée (on lui retire ses pensées), écho de la pensée (ses pensées sont répétées), commentaire des actes, pensées imposées. Ce sont des hallucinations intrapsychiques, sans caractère sensoriel.",
    CNUP, saisie=unique("+Divulgation de la pensée", "Vol de la pensée", "Écho de la pensée", "Délire de grandeur")))
C(Carte("scz-ov4-aigu1", "063-16", "medicaments", "Premier épisode : antipsychotique", "unique", 7,
    "Premier épisode schizophrénique, bilan normal : traitement de première intention ?",
    ["Antipsychotique de 2e génération"],
    ["Monothérapie", "Tolérance"],
    "Première ligne",
    "Premier épisode : antipsychotique de 2e génération (aripiprazole, rispéridone, olanzapine…) en monothérapie, à la dose minimale efficace, évalué à 4-6 semaines ; bilan préthérapeutique (poids, périmètre abdominal, glycémie, lipides, ECG). La clozapine est réservée aux formes résistantes ; l’association d’antipsychotiques n’est pas un traitement de première intention.",
    WFSBP, saisie=unique("+Antipsychotique de 2e génération", "Clozapine", "Halopéridol à forte dose", "Association de deux antipsychotiques")))

# --- questions nouvelles v69 ---
C(Carte("v69-063-01", "063-01", "signes", "Pensées répétées à voix haute", "unique", 6,
    "Entendre ses propres pensées répétées à voix haute : quel symptôme ?",
    ["Écho de la pensée"],
    ["Automatisme mental", "Schizophrénie"],
    "Répétition intérieure",
    "Écho de la pensée, commentaires des actes et devinement de la pensée composent l’automatisme mental de Clérambault.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Écho de la pensée", "Vol de la pensée", "Barrage", "Fuite des idées")))
C(Carte("v69-063-02", "063-01", "signes", "Critique d’une vision", "unique", 6,
    "Visions que le patient sait irréelles : quel terme ?",
    ["Hallucinose"],
    ["Sujet malvoyant", "Lésion organique possible"],
    "Esprit critique conservé",
    "L’hallucinose est une perception sans objet reconnue comme fausse : syndrome de Charles Bonnet, lésion du tronc cérébral.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Hallucinose", "Illusion", "Idée délirante", "Onirisme")))
C(Carte("v69-063-03", "063-09", "signes", "Avant la psychose", "unique", 4,
    "Repli et étrangeté des mois avant un premier épisode psychotique : quel nom ?",
    ["Prodromes"],
    ["Jeune adulte", "Chute du fonctionnement"],
    "Phase débutante",
    "Les prodromes (repli, baisse scolaire, anxiété, bizarreries) précèdent souvent de plusieurs mois ou années le premier épisode : les repérer raccourcit le délai de traitement.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Prodromes", "Symptômes résiduels", "Séquelles", "Aura")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-063-01", "063-01", "maladies", "Psychose", "unique", 4,
    "« Le présentateur parle de moi à la télé » : quel mécanisme délirant ?",
    ["Interprétatif"],
    ["Fait réel", "Fausse signification"],
    "Diagnostic",
    "Interprétation : sens erroné donné à un fait réel.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Interprétatif", "Hallucinatoire", "Imaginatif", "Intuitif")))
C(Carte("v70-063-02", "063-02", "maladies", "Psychose", "unique", 4,
    "Combien de personnes ont une schizophrénie au cours de la vie ?",
    ["1 %"],
    ["600 000 en France", "Autant partout"],
    "Proportion",
    "Prévalence vie entière proche de 1 %.",
    ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+1 %", "0,01 %", "5 %", "25 %")))
C(Carte("v70-063-03", "063-02", "maladies", "Psychose", "unique", 4,
    "Schizophrénie : combien de temps doivent durer les troubles selon le DSM-5 ?",
    ["6 mois"],
    ["Dont 1 mois de phase active", "Retentissement social"],
    "Durée",
    "DSM-5 : signes ≥ 6 mois, dont 1 mois de symptômes actifs.",
    ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+6 mois", "2 semaines", "1 mois", "2 ans")))
C(Carte("v70-063-04", "063-09", "sante-publique", "Psychose", "unique", 4,
    "Entre quels âges débutent la plupart des schizophrénies ?",
    ["15 à 35 ans"],
    ["Homme plus tôt", "Jeune adulte"],
    "Repère",
    "Début entre 15 et 35 ans, plus tôt chez l’homme.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+15 à 35 ans", "5 à 10 ans", "40 à 60 ans", "60 à 80 ans")))
C(Carte("v70-063-05", "063-09", "signes", "Psychose", "unique", 4,
    "Début aigu d’une psychose : quel tableau en moins d’un mois ?",
    ["Bouffée délirante aiguë"],
    ["Polymorphe", "Coup de tonnerre"],
    "Sémiologie",
    "BDA : délire polymorphe brutal ; un tiers évolue vers la schizophrénie.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Bouffée délirante aiguë", "Dépression mélancolique", "Trouble anxieux généralisé", "Démence débutante")))
C(Carte("v70-063-06", "063-09", "prises-en-charge", "Psychose", "unique", 4,
    "Cannabis à l’adolescence : quel effet sur le début d’une schizophrénie ?",
    ["Plus précoce"],
    ["THC", "Vulnérabilité génétique"],
    "Prise en charge",
    "Le cannabis double le risque et avance l’âge de début.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Plus précoce", "Plus tardif", "Retardé de 10 ans", "Protecteur")))
C(Carte("v70-063-07", "063-12", "signes", "Psychose", "unique", 4,
    "Mot inventé par un patient schizophrène : quel nom ?",
    ["Néologisme"],
    ["Désorganisation du langage", "Sens privé"],
    "Sémiologie",
    "Néologismes, schizophasie : désorganisation du langage.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Néologisme", "Paraphasie", "Lapsus", "Écholalie")))
C(Carte("v70-063-08", "063-16", "medicaments", "Psychose", "unique", 4,
    "Premier épisode psychotique : quelle dose d’antipsychotique au début ?",
    ["Minimale efficace"],
    ["Monothérapie orale", "Augmentation progressive"],
    "Traitement",
    "Commencer bas, monothérapie, augmenter selon tolérance.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+Minimale efficace", "Maximale autorisée", "Double dose", "Dose unique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-063-09", "063-01", "signes", "Hallucinations", "unique", 5,
    "Hallucinations au moment de s’endormir : quel adjectif ?",
    ["Hypnagogiques"],
    ["Possible chez le sujet sain", "Narcolepsie"],
    "Sémiologie",
    "Hypnagogique à l’endormissement, hypnopompique au réveil.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Hypnagogiques", "Hypnopompiques", "Cénesthésiques", "Psychiques")))
C(Carte("v70-063-10", "063-08", "signes", "Syndrome délirant", "unique", 5,
    "Patient convaincu qu’une célébrité l’aime en secret : quel thème délirant ?",
    ["Érotomanie"],
    ["Conviction inébranlable", "Phases d’espoir et de dépit"],
    "Sémiologie",
    "L’érotomanie évolue vers le dépit puis la rancune, avec risque de passage à l’acte.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Érotomanie", "Mégalomanie", "Persécution", "Filiation")))
C(Carte("v70-063-11", "063-09", "sante-publique", "Début de schizophrénie", "unique", 6,
    "Psychose débutante : délai moyen avant les premiers soins ?",
    ["1 à 2 ans"],
    ["Psychose non traitée", "Pronostic"],
    "Échéance",
    "Raccourcir ce délai améliore le pronostic : équipes d’intervention précoce.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+1 à 2 ans", "1 à 2 semaines", "1 à 2 mois", "10 à 15 ans")))
C(Carte("v70-063-12", "063-12", "signes", "Désorganisation", "unique", 6,
    "Sourires sans lien avec le discours chez un schizophrène : quel signe ?",
    ["Paramimies"],
    ["Mimique discordante", "Contact étrange"],
    "Sémiologie",
    "La mimique ne correspond pas à l’émotion attendue : désorganisation affective.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Paramimies", "Écholalie", "Barrage", "Tachyphémie")))
C(Carte("v70-063-13", "063-16", "medicaments", "Schizophrénie aiguë", "unique", 6,
    "Agitation psychotique, traitement oral refusé : quel antipsychotique injecter ?",
    ["Loxapine IM"],
    ["Effet sédatif rapide", "Surveillance des constantes"],
    "Repère",
    "La loxapine IM calme rapidement ; les formes retard ne servent pas en urgence.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+Loxapine IM", "Lithium IV", "Palipéridone retard", "Clozapine IM")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-063-14", "063-01", "signes", "Hallucinations", "unique", 6,
    "Sentir des insectes courir sous la peau : quel type d’hallucination ?",
    ["Cénesthésique"],
    ["Cocaïne, sevrage", "Lésions de grattage"],
    "Sémiologie",
    "Dans le syndrome d’Ekbom, c’est une conviction de parasitose.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Cénesthésique", "Hypnopompique", "Olfactive", "Gustative")))
C(Carte("v70-063-15", "063-02", "mecanismes", "Schizophrénie", "unique", 6,
    "Vrai jumeau d’un schizophrène : quel est son risque ?",
    ["≈ 45 %"],
    ["Maladie multifactorielle", "Part génétique"],
    "Mécanisme",
    "Parent du premier degré : environ 10 %.",
    ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+≈ 45 %", "≈ 1 %", "≈ 10 %", "≈ 95 %")))
C(Carte("v70-063-16", "063-16", "medicaments", "Schizophrénie", "unique", 7,
    "Premier épisode psychotique : après quel délai juger l’antipsychotique ?",
    ["4 à 6 semaines"],
    ["Dose efficace", "Observance vérifiée"],
    "Échéance",
    "Sans réponse : changer de molécule, puis clozapine après deux échecs.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+4 à 6 semaines", "2 jours", "6 mois", "1 an")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-063-17", "063-03", "signes", "Schizophrénie", "unique", 7,
    "Schizophrénie : quelle dimension prédit le mieux le handicap social ?",
    ["Négative"],
    ["Peu sensible aux antipsychotiques", "Déficits cognitifs associés"],
    "Sémiologie",
    "Remédiation cognitive et réhabilitation la ciblent.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Négative", "Positive", "Désorganisée", "Anxieuse")))
C(Carte("v70-063-18", "063-09", "sante-publique", "Schizophrénie", "unique", 6,
    "Schizophrénie : quelle part de la population est touchée ?",
    ["Environ 1 %"],
    ["600 000 personnes en France", "Hommes plus tôt"],
    "Proportion",
    "L’espérance de vie est réduite de 10 à 20 ans.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Environ 1 %", "Environ 15 %", "Environ 10 %", "Environ 25 %")))
C(Carte("v70-063-19", "063-11", "signes", "Schizophrénie", "unique", 7,
    "Schizophrénie : quel médicament aggrave l’akinésie et mime le négatif ?",
    ["Halopéridol"],
    ["Neuroleptique incisif", "Syndrome extrapyramidal"],
    "Sémiologie",
    "Baisser la dose ou changer de molécule.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Halopéridol", "Lamotrigine", "Biperidène", "Zolpidem")))
C(Carte("v70-063-20", "063-12", "signes", "Schizophrénie", "unique", 7,
    "Aimer et haïr en même temps la même personne : quel terme ?",
    ["Ambivalence"],
    ["Désorganisation affective", "Bleuler"],
    "Sémiologie",
    "Avec les barrages et l’inadéquation des affects.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Ambivalence", "Apathie", "Alexithymie", "Anhédonie")))
C(Carte("v70-063-21", "063-16", "medicaments", "Schizophrénie", "unique", 7,
    "Schizophrénie résistante : après combien d’essais de médicaments bien menés ?",
    ["Deux"],
    ["Clozapine alors", "Hémogramme hebdomadaire au début"],
    "Traitement",
    "Durée et dose suffisantes, observance vérifiée.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+Deux", "Un", "Cinq", "Dix")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-063-22", "063-08", "mecanismes", "Délire", "unique", 7,
    "Idée délirante surgie d’emblée, sans fait réel à l’appui : quel mécanisme ?",
    ["Intuition"],
    ["Certitude immédiate", "Vérité révélée"],
    "Repère",
    "L’interprétation, elle, part d’un fait réel et construit un raisonnement.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Intuition", "Imagination", "Confabulation", "Mimétisme")))
C(Carte("v70-063-23", "063-10", "signes", "Schizophrénie", "unique", 6,
    "Voix qui ordonne au patient de se blesser : que doit-on évaluer d’abord ?",
    ["Risque de passage à l’acte"],
    ["Hallucinations impérieuses", "Hospitalisation à discuter"],
    "Sémiologie",
    "Demander s’il se sent capable d’y résister.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Risque de passage à l’acte", "Intensité sonore des voix", "Qualité du sommeil", "Langue parlée par les voix")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-063-24", "063-16", "biologie", "Schizophrénie", "unique", 7,
    "Avant un antipsychotique : quel intervalle de l’ECG mesurer ?",
    ["QT corrigé"],
    ["Torsades de pointes", "Kaliémie"],
    "Biologie",
    "À refaire après l’instauration.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+QT corrigé", "Segment ST", "QRS", "RR")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-063-25", "063-04", "signes", "Troubles psychotiques", "unique", 7,
    "Délire présent hors des épisodes de l’humeur : quel diagnostic écarte-t-il ?",
    ["Trouble bipolaire psychotique"],
    ["Deux semaines sans symptôme thymique", "DSM-5"],
    "Sémiologie",
    "Bipolaire : délire seulement pendant l’épisode.",
    ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Trouble bipolaire psychotique", "Trouble délirant", "Psychose brève", "Trouble schizophréniforme")))
C(Carte("v70-063-26", "063-05", "sante-publique", "Schizophrénie", "unique", 7,
    "Schizophrénie : combien de Français sont touchés ?",
    ["≈ 600 000"],
    ["Près de 1 %", "Début chez l’adulte jeune"],
    "Santé publique",
    "Hommes plus tôt que femmes.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+≈ 600 000", "≈ 6 000", "≈ 6 millions", "≈ 60 000")))
C(Carte("v70-063-27", "063-07", "sante-publique", "Schizophrénie", "unique", 7,
    "Schizophrénie : quel risque pour l’enfant d’un parent atteint ?",
    ["≈ 10 %"],
    ["Jumeau vrai : ≈ 50 %", "Population : ≈ 1 %"],
    "Santé publique",
    "Deux parents : ≈ 40 %.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+≈ 10 %", "≈ 1 %", "≈ 50 %", "≈ 90 %")))
C(Carte("v70-063-28", "063-19", "sante-publique", "Schizophrénie", "unique", 7,
    "Schizophrénie : combien d’années d’espérance de vie perdues ?",
    ["10 à 20 ans"],
    ["Cardiovasculaire, tabac", "Suicide"],
    "Durée",
    "Suivi somatique annuel.",
    ("HAS · Guide ALD schizophrénies (2007)", "https://www.has-sante.fr"), saisie=unique("+10 à 20 ans", "Aucune", "1 an", "40 ans")))
C(Carte("v71-063-01", "063-18", "prises-en-charge", "Remédiation cognitive", "unique", 7,
    "Schizophrénie : à quel moment proposer la remédiation cognitive ?",
    ["Phase stable"],
    ["Attention, mémoire", "Projet professionnel"],
    "Moment",
    "Le patient doit pouvoir se concentrer et suivre des séances régulières. Un bilan neuropsychologique précise les cibles.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Phase stable", "Épisode aigu", "Agitation", "Premier jour d’hospitalisation")))
C(Carte("v71-063-02", "063-18", "prises-en-charge", "Psychoéducation familiale", "unique", 6,
    "Schizophrénie, psychoéducation des proches : quel bénéfice le mieux démontré ?",
    ["Moins de rechutes"],
    ["Programme Profamille", "Émotions exprimées"],
    "Bénéfice",
    "Former les proches réduit les rechutes et les hospitalisations. Elle s’ajoute au traitement antipsychotique.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Moins de rechutes", "Guérison complète", "Arrêt du traitement", "Moins de dyskinésies")))
C(Carte("v71-063-03", "063-18", "prises-en-charge", "Stimulation magnétique", "unique", 9,
    "Hallucinations auditives résistantes : quelle stimulation cérébrale proposer ?",
    ["Stimulation magnétique transcrânienne"],
    ["Cortex temporo-pariétal gauche", "Sans anesthésie"],
    "Technique",
    "Elle vise à basse fréquence le cortex temporo-pariétal gauche. L’électroconvulsivothérapie se discute avec la clozapine.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Stimulation magnétique transcrânienne", "Stimulation du nerf vague", "Stimulation médullaire", "Pacemaker diaphragmatique")))
C(Carte("v71-063-04", "063-18", "sante-publique", "Pair-aidance", "unique", 4,
    "Pair-aidant en psychiatrie : qui est-il ?",
    ["Un patient rétabli"],
    ["Savoir expérientiel", "Espoir"],
    "Profil",
    "Formé et parfois salarié, il partage son parcours. Le proche aidant, lui, est un parent ou un ami.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Un patient rétabli", "Un infirmier spécialisé", "Un membre de la famille", "Un tuteur")))
C(Carte("v71-063-05", "063-03", "signes", "Planifier", "unique", 5,
    "Schizophrénie : organiser sa journée devient impossible. Quel domaine cognitif est atteint ?",
    ["Fonctions exécutives"],
    ["Planification", "Remédiation cognitive"],
    "Domaine",
    "Attention et mémoire de travail sont aussi touchées. Ces troubles pèsent plus que les délires sur l’emploi.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Fonctions exécutives", "Vision des couleurs", "Motricité fine", "Odorat")))
C(Carte("v71-063-06", "063-18", "prises-en-charge", "Ancien malade, nouveau rôle", "unique", 3,
    "Quel intervenant de psychiatrie s’appuie sur son propre vécu de la maladie ?",
    ["Pair-aidant"],
    ["Rétablissement", "Formé"],
    "Intervenant",
    "Il redonne espoir et facilite l’adhésion aux soins.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Pair-aidant", "Curateur", "Tuteur", "Éducateur sportif")))
C(Carte("v71-063-07", "063-18", "prises-en-charge", "Famille informée", "unique", 4,
    "Quel bénéfice apporte la psychoéducation des familles dans la schizophrénie ?",
    ["Moins de rechutes"],
    ["Programme Profamille", "Réhospitalisations"],
    "Bénéfice",
    "Une ambiance familiale moins tendue réduit les réhospitalisations.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Moins de rechutes", "Guérison", "Arrêt du traitement", "Retour du QI")))
C(Carte("v71-063-08", "063-18", "prises-en-charge", "Entraîner la mémoire", "unique", 5,
    "Quel soin entraîne attention et mémoire dans la schizophrénie ?",
    ["Remédiation cognitive"],
    ["Patient stabilisé", "Retour au travail"],
    "Soin",
    "Son effet est plus grand s’il est couplé à une réinsertion.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Remédiation cognitive", "Psychanalyse", "Hypnose", "Relaxation")))
C(Carte("v71-063-09", "063-18", "prises-en-charge", "Voix atténuées mais présentes", "unique", 4,
    "Psychose stabilisée : sur quoi agissent les thérapies cognitivo-comportementales ?",
    ["Symptômes résiduels"],
    ["En complément des antipsychotiques", "Distance avec les voix"],
    "Cible",
    "Elles ne remplacent pas le traitement médicamenteux.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Symptômes résiduels", "Troubles métaboliques", "Dyskinésies tardives", "Apragmatisme de la phase aiguë")))
C(Carte("v71-063-10", "063-18", "prises-en-charge", "Exercices de mémoire et d’attention", "unique", 4,
    "Quand débuter les exercices de remédiation chez un patient schizophrène ?",
    ["Phase stable"],
    ["Attention, mémoire", "Projet de travail"],
    "Moment",
    "Un bilan neuropsychologique la précède.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Phase stable", "Phase aiguë", "Phase prodromique", "Phase de sevrage")))
C(Carte("v71-063-11", "063-18", "prises-en-charge", "Bobine sur la région temporale", "unique", 5,
    "Voix persistantes malgré la clozapine : quel traitement physique non convulsif ?",
    ["Stimulation magnétique transcrânienne"],
    ["Cortex temporopariétal gauche", "Sans anesthésie"],
    "Technique",
    "L’électroconvulsivothérapie reste une option des formes résistantes.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Stimulation magnétique transcrânienne", "Luminothérapie matinale quotidienne", "Stimulation du nerf vague", "Privation partielle de sommeil")))
C(Carte("v71-063-12", "063-18", "sante-publique", "L’expérience comme compétence", "unique", 3,
    "Quel parcours définit un pair-aidant dans une équipe de soins psychiques ?",
    ["Un patient rétabli"],
    ["Formation dédiée", "Redonne espoir"],
    "Statut",
    "Il ne remplace pas les soignants.",
    ("HAS · Réhabilitation psychosociale et parcours (2023)", "https://www.has-sante.fr"), saisie=unique("+Un patient rétabli", "Un infirmier spécialisé", "Un proche de malade", "Un éducateur diplômé")))
C(Carte("v71-063-13", "063-16", "medicaments", "Calmer sans surdoser", "unique", 3,
    "Psychose agitée : quel sédatif s’ajoute volontiers au traitement de fond ?",
    ["Benzodiazépine"],
    ["Courte durée", "Surveillance respiratoire"],
    "Classe",
    "On évite l’association à la clozapine ou à l’alcool.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+Benzodiazépine", "Barbiturique", "Lithium", "Antihistaminique H2")))
C(Carte("v71-063-14", "063-16", "medicaments", "Commencer bas", "unique", 3,
    "Patient jamais traité et psychotique : comment choisir la dose ?",
    ["Minimale efficace"],
    ["Sensibilité aux effets extrapyramidaux", "Augmentation lente"],
    "Dose",
    "Les patients naïfs y sont plus sensibles.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+Minimale efficace", "Maximale autorisée", "Identique à celle d’un parent traité", "Doublée chaque jour")))
C(Carte("v71-063-15", "063-16", "medicaments", "Il refuse le comprimé", "unique", 3,
    "Agitation dangereuse : quel neuroleptique sédatif injectable utilise-t-on souvent en France ?",
    ["Loxapine IM"],
    ["Consentement recherché", "Surveillance tensionnelle"],
    "Traitement",
    "On surveille tension, vigilance et ECG.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+Loxapine IM", "Clozapine orale", "Halopéridol décanoate", "Palipéridone retard")))
C(Carte("v71-063-16", "063-16", "medicaments", "Attendre avant de changer", "unique", 3,
    "Antipsychotique bien pris : combien de temps avant de parler d’échec ?",
    ["4 à 6 semaines"],
    ["Observance vérifiée", "Dose suffisante"],
    "Délai",
    "Une amorce de réponse est attendue dès deux semaines.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+4 à 6 semaines", "4 à 6 jours", "12 à 18 mois", "24 à 48 heures")))
C(Carte("v71-063-17", "063-16", "maladies", "Avant la clozapine", "unique", 3,
    "Échec de combien d’antipsychotiques avant la clozapine ?",
    ["Deux"],
    ["Dose et durée suffisantes", "Observance prouvée"],
    "Nombre",
    "L’un au moins doit être un antipsychotique atypique.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+Deux", "Quatre", "Cinq", "Dix, toutes classes confondues")))
C(Carte("v71-063-18", "063-16", "imagerie", "L’électrocardiogramme du psychiatre", "unique", 2,
    "Halopéridol ou amisulpride : quel paramètre électrique surveiller ?",
    ["QT corrigé"],
    ["Torsades de pointes", "Kaliémie"],
    "Paramètre",
    "Une hypokaliémie majore le risque.",
    ("WFSBP · Traitement biologique de la schizophrénie", "https://doi.org/10.3109/15622975.2012.696143"), saisie=unique("+QT corrigé", "Axe du cœur", "Onde P", "Largeur du QRS en V1")))
C(Carte("v71-063-19", "063-11", "signes", "Peu de mots", "unique", 3,
    "Il répond par « oui », « non », rien de plus : quel symptôme négatif ?",
    ["Alogie"],
    ["Pauvreté de la parole", "Schizophrénie"],
    "Symptôme",
    "L’aphasie, elle, est un trouble du langage lésionnel.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Alogie", "Logorrhée", "Aphasie de Broca", "Mutisme akinétique")))
C(Carte("v71-063-20", "063-11", "signes", "Plus rien ne lui fait envie", "unique", 2,
    "Musique, amis, repas : plus rien ne lui procure de joie. Quel symptôme ?",
    ["Anhédonie"],
    ["Plaisir perdu", "Aussi dans la dépression"],
    "Symptôme",
    "On la retrouve aussi dans la dépression.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Anhédonie", "Anosognosie", "Alexithymie", "Ambivalence")))
C(Carte("v71-063-21", "063-11", "medicaments", "Ralenti par le traitement", "unique", 4,
    "Halopéridol débuté il y a un mois, visage figé et marche lente : quelle explication ?",
    ["Akinésie sous antipsychotique"],
    ["Rigidité en roue dentée", "Baisse de dose"],
    "Explication",
    "On réduit la dose ou on change de molécule.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Akinésie sous antipsychotique", "Aggravation dépressive", "Catatonie primitive", "Démence débutante")))
C(Carte("v71-063-22", "063-11", "signes", "Un retrait silencieux", "unique", 2,
    "Émoussement, apragmatisme et retrait social : quel syndrome reconnaît-on ?",
    ["Syndrome négatif"],
    ["Déficit", "Répond mal aux traitements"],
    "Syndrome",
    "Il pèse le plus sur la vie sociale.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome négatif", "Syndrome positif", "Syndrome maniaque", "Syndrome confusionnel")))
C(Carte("v71-063-23", "063-11", "medicaments", "Un puissant antidopaminergique", "unique", 4,
    "Visage figé et lenteur depuis le changement d’antipsychotique : quelle molécule suspecter ?",
    ["Halopéridol"],
    ["Première génération", "Forte affinité D2"],
    "Molécule",
    "Les molécules récentes donnent moins de parkinsonisme.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Halopéridol", "Clozapine", "Quétiapine", "Aripiprazole")))
C(Carte("v71-063-24", "063-13", "maladies", "L’anneau vert de la cornée", "unique", 2,
    "Psychose, tremblement et cytolyse avant 30 ans : quelle maladie du cuivre ?",
    ["Wilson"],
    ["Céruloplasmine", "Kayser-Fleischer"],
    "Maladie",
    "Un traitement chélateur évite des lésions irréversibles.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Wilson", "Menkes", "Hémochromatose", "Gaucher")))
C(Carte("v71-063-25", "063-13", "etiologies", "Trois nuits blanches", "unique", 1,
    "Paranoïa, pupilles dilatées, agitation : quelle famille de toxiques ?",
    ["Psychostimulants"],
    ["Cocaïne, amphétamines", "Hyperthermie"],
    "Famille",
    "La MDPV et les cathinones sont de plus en plus en cause.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Psychostimulants", "Opiacés de synthèse", "Benzodiazépines", "Barbituriques")))
C(Carte("v71-063-26", "063-13", "biologie", "Un premier délire", "unique", 1,
    "Quel examen simple cherche cannabis et cocaïne devant un délire récent ?",
    ["Recherche urinaire de toxiques"],
    ["Bandelette ou laboratoire", "Résultat rapide"],
    "Examen",
    "Les nouveaux produits de synthèse peuvent y échapper.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Recherche urinaire de toxiques", "Dosage sanguin de la cuprémie", "Test à la naloxone", "Ammoniémie")))
C(Carte("v71-063-27", "063-19", "sante-publique", "Des années volées", "unique", 2,
    "Psychose chronique : de combien la vie est-elle raccourcie en moyenne ?",
    ["10 à 20 ans"],
    ["Causes cardiovasculaires", "Tabac et accès aux soins"],
    "Durée",
    "Le cœur et les vaisseaux en sont la première cause.",
    ("HAS · Guide ALD schizophrénies (2007)", "https://www.has-sante.fr"), saisie=unique("+10 à 20 ans", "1 à 2 ans", "30 à 40 ans", "Moins de 6 mois")))
C(Carte("v71-063-28", "063-09", "signes", "Avant la tempête", "unique", 2,
    "Isolement, notes en chute, idées bizarres avant la psychose franche : quelle phase ?",
    ["Prodromes"],
    ["Consultation spécialisée jeunes", "Symptômes atténués"],
    "Phase",
    "Une évaluation spécialisée est proposée au jeune.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Prodromes", "Rémission", "Phase résiduelle", "Rechute")))
C(Carte("v71-063-29", "063-09", "sante-publique", "L’âge des études", "unique", 1,
    "Schizophrénie : à quelle période de la vie se déclare-t-elle surtout ?",
    ["15 à 35 ans"],
    ["Plus tôt chez l’homme", "Après : chercher une cause"],
    "Tranche d’âge",
    "L’homme est touché un peu plus tôt que la femme.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+15 à 35 ans", "3 à 8 ans", "40 à 55 ans", "Après 65 ans")))
C(Carte("v71-063-30", "063-09", "maladies", "Un orage dans un ciel serein", "unique", 1,
    "Délire polymorphe surgissant en quelques jours chez un jeune : quel diagnostic ?",
    ["Bouffée délirante aiguë"],
    ["Moins d’un mois", "Évolution en trois tiers"],
    "Diagnostic",
    "Un tiers des cas reste sans lendemain.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Bouffée délirante aiguë", "Trouble délirant persistant", "Schizophrénie déjà constituée", "Démence frontotemporale")))
C(Carte("v71-063-31", "063-09", "etiologies", "Un accélérateur", "unique", 2,
    "Consommation régulière de cannabis à 15 ans : comment change l’âge de début de la psychose ?",
    ["Plus précoce"],
    ["Relation avec la dose", "THC"],
    "Effet",
    "Le risque augmente avec la dose et le taux de THC.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Plus précoce", "Plus tardif", "Inchangé", "Reporté après 40 ans")))
C(Carte("v71-063-32", "063-09", "sante-publique", "Un temps perdu", "unique", 2,
    "Durée de psychose non traitée : quelle est sa moyenne ?",
    ["1 à 2 ans"],
    ["Pronostic moins bon", "Repérage par les proches"],
    "Durée",
    "Un retard plus long aggrave le pronostic.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+1 à 2 ans", "1 à 2 jours", "1 à 2 semaines", "15 à 20 ans")))
C(Carte("v71-063-33", "063-09", "sante-publique", "Un malade sur cent", "unique", 1,
    "Dans une ville de 10 000 habitants, une centaine de schizophrènes : quel pourcentage ?",
    ["Environ 1 %"],
    ["Prévalence sur la vie", "Même ordre partout"],
    "Fréquence",
    "La fréquence varie peu d’un pays à l’autre.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Environ 1 %", "Environ 0,01 %", "Environ 10 %", "Environ 25 %")))
C(Carte("v71-063-34", "063-19", "prises-en-charge", "Un agenda métabolique", "unique", 2,
    "Olanzapine débutée : quand contrôler poids, glycémie et lipides ?",
    ["Avant, 1, 3 mois, puis annuel"],
    ["Tour de taille", "Prise de poids précoce"],
    "Rythme",
    "La prise de poids est maximale les premiers mois.",
    ("HAS · Guide ALD schizophrénies (2007)", "https://www.has-sante.fr"), saisie=unique("+Avant, 1, 3 mois, puis annuel", "Seulement en cas de symptômes", "Tous les cinq ans", "Une fois, après deux ans")))
C(Carte("v71-063-35", "063-10", "signes", "De Clérambault", "unique", 2,
    "Écho, commentaires des actes, vol des idées : quel syndrome les réunit ?",
    ["Automatisme mental"],
    ["Clérambault", "Vie psychique qui échappe au sujet"],
    "Syndrome",
    "Gaëtan de Clérambault l’a décrit.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Automatisme mental", "Syndrome dissociatif", "Syndrome catatonique", "Syndrome démentiel")))
C(Carte("v71-063-36", "063-10", "signes", "Une voix sans son", "unique", 3,
    "« Une pensée étrangère me parle, je ne l’entends pas » : quel type d’hallucination ?",
    ["Intrapsychique"],
    ["Sans sensorialité", "Voix intérieure"],
    "Type",
    "Elle n’a aucun caractère sensoriel.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Intrapsychique", "Auditive", "Cénesthésique", "Olfactive")))
C(Carte("v71-063-37", "063-10", "signes", "Une marionnette", "unique", 2,
    "« On bouge mon bras à ma place » : quel vécu délirant est décrit ?",
    ["Syndrome d’influence"],
    ["Volonté dirigée par autrui", "Perte de contrôle"],
    "Vécu",
    "La volonté semble dirigée par autrui.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome d’influence", "Idée de grandeur", "Jalousie délirante", "Délire de filiation illustre")))
C(Carte("v71-063-38", "063-10", "signes", "Des voix plutôt que des visions", "unique", 1,
    "Schizophrénie : quelles perceptions sans objet le patient rapporte-t-il surtout ?",
    ["Hallucinations auditives"],
    ["Attitude d’écoute", "Dialogues ou ordres"],
    "Perceptions",
    "Une attitude d’écoute les trahit.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Hallucinations auditives", "Illusions d’optique", "Visions d’animaux menaçants", "Membres fantômes")))
C(Carte("v71-063-39", "063-10", "signes", "Une radio dans la tête", "unique", 2,
    "« Mes idées passent à la télévision » : quel symptôme de l’automatisme mental ?",
    ["Divulgation de la pensée"],
    ["Transparence psychique", "Évite les regards"],
    "Symptôme",
    "Le patient évite les regards pour s’en protéger.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Divulgation de la pensée", "Barrage", "Accélération et fuite des idées", "Néologisme")))
C(Carte("v71-063-40", "063-10", "prises-en-charge", "Des ordres dangereux", "unique", 1,
    "Hallucinations impérieuses chez un schizophrène : quelle évaluation passe en premier ?",
    ["Risque de passage à l’acte"],
    ["Suicide ou violence", "Hospitalisation parfois"],
    "Évaluation",
    "Il peut imposer une hospitalisation sans consentement.",
    ("Collège national des universitaires de psychiatrie · Référentiel", "https://www.asso-aesp.fr"), saisie=unique("+Risque de passage à l’acte", "Niveau de langage", "Qualité du sommeil", "Besoin d’un arrêt de travail")))
