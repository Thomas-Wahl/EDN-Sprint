"""Item 132 · Troubles cognitifs du sujet âgé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

HAS = ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr")
HAS_PARC = ("HAS · Guide parcours de soins des patients présentant un trouble neurocognitif (2018)", "https://www.has-sante.fr")
HAS_SMR = ("HAS · Réévaluation des médicaments de la maladie d’Alzheimer (2016)", "https://www.has-sante.fr")
HAS_SPCD = ("HAS · Maladie d’Alzheimer et troubles du comportement perturbateurs (2009)", "https://www.has-sante.fr")
DSM = ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm")
LEWY = ("Consensus DLB 2017 · McKeith", "https://doi.org/10.1212/WNL.0000000000004058")
CNEG = ("Collège national des enseignants de gériatrie · Référentiel", "https://www.sfgg.org")

LOT = Lot(items=[132], theme={132: "geriatrie"}, icone={132: "brain"}, etiquette={132: "Troubles cognitifs"})
C = LOT.cartes.append

C(Carte("tnc-def", "132-01", "maladies", "Trouble neurocognitif majeur ou léger", "sort", 2,
    "Range chaque situation : trouble neurocognitif majeur ou léger (DSM-5) ?",
    ["Majeur : perte d’autonomie ; léger : autonomie préservée"],
    ["Déclin par rapport au niveau antérieur", "Terme « démence » abandonné"],
    "Autonomie",
    "DSM-5 : trouble neurocognitif = déclin d’une ou plusieurs fonctions cognitives par rapport au niveau antérieur. Majeur : retentissement sur l’autonomie dans les activités quotidiennes (remplace « démence »). Léger : déclin modeste, autonomie préservée au prix d’efforts.",
    DSM, saisie=tri("Majeur", "Léger", a=["Ne gère plus ses médicaments seul", "Ne peut plus gérer son budget"],
                    b=["Oublis compensés par un agenda, autonomie conservée", "Plaintes avec tests modérément altérés, vie inchangée"])))
C(Carte("tnc-alz-memo", "132-02", "signes", "Syndrome amnésique hippocampique", "single", 2,
    "Profil mnésique au RL/RI-16 typique de la maladie d’Alzheimer ?",
    ["Rappel libre et indicé altérés"],
    ["Indiçage inefficace", "Défaut de stockage"],
    "Indiçage",
    "Le syndrome amnésique hippocampique associe un rappel libre effondré non normalisé par l’indiçage, des intrusions et un oubli à mesure ; à l’inverse, un trouble de récupération (sous-cortical, dépressif) est amélioré par l’indiçage.",
    HAS, saisie=unique("+Rappel libre et rappel indicé altérés", "Rappel libre altéré, normalisé par l’indiçage", "Rappel normal, reconnaissance altérée", "Mémoire épisodique intacte")))
C(Carte("tnc-alz-diag", "132-02", "prises-en-charge", "Diagnostic de la maladie d’Alzheimer", "multi", 2,
    "Éléments de la démarche diagnostique d’une maladie d’Alzheimer ?",
    ["Bilan neuropsychologique, IRM, biologie, biomarqueurs si doute"],
    ["Consultation mémoire", "Diagnostic annoncé"],
    "Démarche",
    "Démarche : entretien avec le patient et un proche, évaluation cognitive (MMSE puis bilan neuropsychologique), autonomie, examen clinique, biologie, IRM cérébrale ; biomarqueurs du LCR (Aβ42 ou rapport Aβ42/40 bas, tau et phospho-tau élevés) ou TEP en cas de doute ou de forme jeune.",
    HAS, saisie=multiple("+Bilan neuropsychologique", "+IRM cérébrale", "+Biomarqueurs du LCR si doute", "Dosage des marqueurs tumoraux", "Électroencéphalogramme", "Génotypage APOE")))
C(Carte("tnc-vasc", "132-03", "maladies", "Trouble neurocognitif vasculaire", "multi", 2,
    "Arguments pour un trouble neurocognitif vasculaire ?",
    ["Dysexécutif, ralentissement, signes focaux, lésions vasculaires IRM"],
    ["Facteurs de risque vasculaire", "Profil évolutif évocateur"],
    "Sous-cortical",
    "TNC vasculaire : syndrome dysexécutif, ralentissement psychomoteur, troubles de la marche et urinaires, signes neurologiques focaux, évolution par à-coups ; IRM avec infarctus multiples, lacunes ou leucopathie étendue (hypersignaux FLAIR).",
    HAS, saisie=multiple("+Syndrome dysexécutif", "+Ralentissement psychomoteur", "+Leucopathie étendue à l’IRM", "+Évolution par à-coups", "Atrophie hippocampique isolée", "Début brutal après 20 ans de stabilité sans lésion")))
C(Carte("tnc-vasc2", "132-03", "imagerie", "Imagerie du TNC vasculaire", "truefalse", 3,
    "Vrai ou faux sur le diagnostic de TNC vasculaire",
    ["Lien temporel ou lésions significatives"],
    ["Lésions associées à Alzheimer", "Imagerie cérébrale"],
    "Diagnostic d’imagerie",
    "Le diagnostic exige des lésions vasculaires significatives à l’imagerie et un lien plausible avec les troubles. Les formes mixtes (Alzheimer et vasculaire) sont très fréquentes chez le sujet âgé.",
    HAS, saisie=vrai_faux("V Les formes mixtes sont fréquentes | Les formes mixtes sont exceptionnelles", "V L’IRM est l’examen de référence | Le scanner est l’examen de référence", "F Une seule lacune suffit au diagnostic | Une seule lacune ne suffit pas au diagnostic",
                          "V Le contrôle des facteurs de risque vasculaire fait partie du traitement | Les facteurs de risque vasculaire ne sont pas pris en charge")))
C(Carte("tnc-lewy", "132-04", "maladies", "Maladie à corps de Lewy", "multi", 3,
    "Critères cardinaux de la maladie à corps de Lewy ?",
    ["Fluctuations, hallucinations visuelles, parkinsonisme, troubles du sommeil paradoxal"],
    ["Hypersensibilité aux neuroleptiques", "DaTscan"],
    "Cardinaux",
    "Critères cardinaux (McKeith 2017) : fluctuations cognitives, hallucinations visuelles récurrentes, troubles du comportement en sommeil paradoxal, syndrome parkinsonien. Hypersensibilité sévère aux neuroleptiques. DaTscan anormal en appui.",
    LEWY, saisie=multiple("+Fluctuations cognitives", "+Hallucinations visuelles", "+Troubles du comportement en sommeil paradoxal", "Syndrome cérébelleux", "Aphasie inaugurale", "Hémiparésie")))
C(Carte("tnc-diff", "132-05", "maladies", "Diagnostics différentiels", "match", 2,
    "Associe chaque tableau au diagnostic différentiel",
    ["Début brutal, inattention : confusion"],
    ["Éliminer avant de conclure", "Réversibles"],
    "Différentiel",
    "Confusion : début brutal, fluctuations, inattention. Dépression : plainte mnésique au premier plan, ralentissement, rappel amélioré par l’indiçage. Iatrogénie : anticholinergiques, benzodiazépines. Déficit sensoriel : surdité, baisse visuelle.",
    HAS, saisie=appariement(("Début brutal et inattention", "Syndrome confusionnel"), ("Tristesse et rappel normalisé par l’indiçage", "Épisode dépressif"),
                            ("Oxybutynine introduite récemment", "Iatrogénie anticholinergique"), ("Ne comprend pas les consignes orales", "Hypoacousie"))))
C(Carte("tnc-diff2", "132-05", "maladies", "Causes curables à éliminer", "multi", 3,
    "Causes curables à éliminer devant un trouble cognitif ?",
    ["Hypothyroïdie, carence B12, hydrocéphalie, hématome sous-dural"],
    ["Biologie et imagerie", "Avant de conclure à une cause dégénérative"],
    "Curable",
    "Avant de retenir une cause neurodégénérative : hypothyroïdie, carence en B12, hypercalcémie, hyponatrémie, hydrocéphalie à pression normale, hématome sous-dural chronique, tumeur, iatrogénie, dépression.",
    HAS, saisie=multiple("+Hypothyroïdie", "+Carence en vitamine B12", "+Hydrocéphalie à pression normale", "+Hématome sous-dural chronique", "Maladie à corps de Lewy", "Maladie d’Alzheimer")))
C(Carte("tnc-causes", "132-06", "etiologies", "Causes de trouble neurocognitif", "sort", 2,
    "Range chaque cause : neurodégénérative ou non dégénérative ?",
    ["Dégénératives : Alzheimer, Lewy, DLFT"],
    ["Alzheimer : première cause", "Causes secondaires"],
    "Dégénérative",
    "Causes neurodégénératives : maladie d’Alzheimer (première cause), maladie à corps de Lewy, dégénérescence lobaire fronto-temporale, maladie de Parkinson. Non dégénératives : vasculaire, alcool, hydrocéphalie, hématome sous-dural, carences, endocrinopathies, infections (syphilis, VIH).",
    DSM, saisie=tri("Neurodégénérative", "Non dégénérative", a=["Maladie d’Alzheimer", "Maladie à corps de Lewy", "Dégénérescence fronto-temporale"],
                    b=["Hydrocéphalie à pression normale", "Neurosyphilis", "Encéphalopathie alcoolique"])))
C(Carte("tnc-reperage", "132-07", "scores", "Outils de repérage", "match", 2,
    "Associe chaque outil à ce qu’il évalue",
    ["MMSE : efficience cognitive globale sur 30"],
    ["Repérage, pas diagnostic", "Adapter au niveau culturel"],
    "Tests",
    "MMSE (sur 30) : efficience globale. MoCA : plus sensible pour les troubles légers et exécutifs. Test des 5 mots : mémoire épisodique. Test de l’horloge : fonctions exécutives et visuo-constructives. IADL : autonomie instrumentale.",
    HAS, saisie=appariement(("MMSE", "Efficience cognitive globale"), ("Test des 5 mots", "Mémoire épisodique"), ("Test de l’horloge", "Fonctions exécutives"), ("IADL", "Autonomie instrumentale"))))
C(Carte("tnc-bio", "132-08", "biologie", "Biologie devant un trouble cognitif", "multi", 2,
    "Bilan biologique recommandé devant un trouble neurocognitif ?",
    ["TSH, NFS, ionogramme, calcémie, glycémie, créatinine"],
    ["HAS 2011", "B12 et sérologies selon le contexte"],
    "Bilan HAS",
    "Bilan systématique : TSH, NFS, ionogramme (natrémie), calcémie, glycémie, albuminémie, créatinine et DFG. Selon le contexte : vitamine B12, folates, bilan hépatique, sérologies syphilis, VIH, Lyme.",
    HAS, saisie=multiple("+TSH", "+Natrémie", "Lipasémie", "+NFS", "Dosage de l’amyloïde sanguine", "Caryotype")))
C(Carte("tnc-ttt", "132-09", "medicaments", "Médicaments de la maladie d’Alzheimer", "truefalse", 3,
    "Vrai ou faux sur les médicaments de la maladie d’Alzheimer en France",
    ["Déremboursés depuis 2018"],
    ["SMR jugé insuffisant", "Anticholinestérasiques et mémantine"],
    "Déremboursement",
    "Donépézil, rivastigmine, galantamine (anticholinestérasiques) et mémantine ont été déremboursés le 1er août 2018 après un SMR jugé insuffisant (HAS 2016) ; ils gardent leur AMM. Certains collèges les présentent encore comme option : la carte ne pose que le fait daté.",
    HAS_SMR, saisie=vrai_faux("V Les anticholinestérasiques sont déremboursés depuis 2018 | Les anticholinestérasiques sont remboursés à 100 %", "V Ils conservent leur AMM | Ils ont perdu leur AMM",
                              "F La mémantine est remboursée à 65 % | La mémantine n’est plus remboursée", "V Le donépézil est un anticholinestérasique | Le donépézil est un antagoniste NMDA")))
C(Carte("tnc-ttt2", "132-09", "prises-en-charge", "Prise en charge médicale", "multi", 2,
    "Mesures médicales devant un trouble neurocognitif majeur ?",
    ["Arrêt des anticholinergiques, facteurs de risque vasculaire, comorbidités"],
    ["Révision de l’ordonnance", "ALD 15"],
    "Médical",
    "Réviser l’ordonnance (supprimer anticholinergiques et benzodiazépines), traiter les facteurs de risque vasculaire, les déficits sensoriels, la dépression et la dénutrition, prévenir les chutes, vacciner ; demande d’ALD 15 ; orthophonie.",
    HAS_PARC, saisie=multiple("+Arrêt des anticholinergiques", "+Correction d’une hypoacousie", "+Demande d’ALD", "+Prise en charge des facteurs de risque vasculaire", "Benzodiazépine au long cours pour le sommeil", "Anticholinergique pour l’incontinence")))
C(Carte("tnc-social", "132-10", "prises-en-charge", "Aides psycho-sociales", "match", 2,
    "Associe chaque dispositif à son rôle",
    ["APA : financer les aides"],
    ["Plan d’aide", "Soutien de l’aidant"],
    "Aides",
    "APA : allocation pour financer aides humaines et techniques (plus de 60 ans). ESA : équipe spécialisée Alzheimer à domicile (réhabilitation). Accueil de jour et plateformes de répit : soulager l’aidant. Mesures de protection juridique : sauvegarde de justice, curatelle, tutelle, habilitation familiale.",
    HAS_PARC, saisie=appariement(("APA", "Financer les aides à domicile"), ("Équipe spécialisée Alzheimer", "Réhabilitation à domicile"),
                                 ("Plateforme de répit", "Soulager l’aidant"), ("Habilitation familiale", "Protection juridique"))))
C(Carte("tnc-social2", "132-10", "prises-en-charge", "Anticipation et protection", "multi", 3,
    "Démarches à anticiper tôt avec le patient ?",
    ["Personne de confiance, directives anticipées, protection juridique"],
    ["Tant qu’il peut exprimer ses choix", "Sécurité"],
    "Anticiper",
    "À anticiper tant que le patient peut exprimer ses volontés : désignation d’une personne de confiance, directives anticipées, mandat de protection future, mesures de protection juridique, aptitude à la conduite, gestion des biens.",
    HAS_PARC, saisie=multiple("+Désigner une personne de confiance", "+Rédiger des directives anticipées", "+Mandat de protection future", "+Évaluer la conduite automobile", "Tutelle dès le diagnostic", "Interdiction de toute sortie")))
C(Carte("tnc-spcd", "132-11", "signes", "Symptômes psychologiques et comportementaux", "multi", 2,
    "Symptômes psycho-comportementaux fréquents dans les TNC ?",
    ["Apathie, dépression, anxiété, agitation, délire"],
    ["Perte de motivation", "Échelle NPI"],
    "SPCD",
    "Les SPCD regroupent apathie (la plus fréquente), dépression, anxiété, irritabilité, agitation, agressivité, idées délirantes, hallucinations, désinhibition, déambulation et troubles du sommeil ; évalués par le NPI.",
    HAS_SPCD, saisie=multiple("+Apathie", "+Idées délirantes", "+Déambulation", "+Troubles du sommeil", "Hémianopsie latérale homonyme", "Paralysie oculomotrice")))
C(Carte("tnc-agit", "132-12", "prises-en-charge", "Agitation dans un TNC", "order", 2,
    "Ordonne la démarche devant une agitation chez un patient dément",
    ["Cause somatique, mesures non médicamenteuses, puis traitement bref"],
    ["Douleur, fécalome, rétention", "Neuroleptiques en dernier recours"],
    "Cause d’abord",
    "Rechercher une cause somatique (douleur, fécalome, rétention urinaire, infection, iatrogénie) ou environnementale, appliquer des mesures non médicamenteuses ; un psychotrope seulement en dernier recours, à faible dose et sur une courte durée (risque d’AVC et de décès sous antipsychotique).",
    HAS_SPCD, saisie=ordre("Éliminer une urgence somatique", "Rechercher douleur, fécalome, rétention", "Mesures non médicamenteuses", "Psychotrope bref en dernier recours"),
    precisions=[P("Classe à éviter dans la maladie à corps de Lewy ?", ["Neuroleptiques", "Antipsychotiques"])]))
C(Carte("tnc-physio", "132-13", "mecanismes", "Lésions de la maladie d’Alzheimer", "match", 3,
    "Associe chaque lésion de la maladie d’Alzheimer à son support",
    ["Plaques amyloïdes : peptide Aβ extracellulaire"],
    ["Début hippocampique", "Déficit cholinergique"],
    "Deux lésions",
    "Plaques amyloïdes : dépôts extracellulaires de peptide Aβ. Dégénérescence neurofibrillaire : protéine tau hyperphosphorylée intraneuronale, débutant dans le cortex entorhinal et l’hippocampe puis s’étendant au néocortex. Perte neuronale et déficit cholinergique.",
    HAS, saisie=appariement(("Plaques séniles", "Peptide amyloïde bêta"), ("Dégénérescence neurofibrillaire", "Protéine tau"), ("Premier site atteint", "Hippocampe et cortex entorhinal"))))
C(Carte("tnc-dlft", "132-14", "maladies", "Dégénérescence lobaire fronto-temporale", "multi", 3,
    "Signes évocateurs de la variante comportementale de DLFT ?",
    ["Désinhibition, apathie, perte d’empathie, hyperoralité"],
    ["Début souvent avant 65 ans", "Mémoire relativement préservée"],
    "Personnalité",
    "Variante comportementale : désinhibition, apathie, perte d’empathie, comportements stéréotypés, hyperoralité, syndrome dysexécutif, mémoire relativement préservée au début, début souvent avant 65 ans ; atrophie frontale et temporale antérieure.",
    HAS, saisie=multiple("+Désinhibition", "+Perte d’empathie", "Anorexie", "+Comportements stéréotypés", "Hallucinations visuelles précoces", "Amnésie hippocampique inaugurale")))
C(Carte("tnc-irm", "132-15", "imagerie", "IRM des troubles neurocognitifs", "match", 3,
    "Associe chaque aspect IRM à la cause évoquée",
    ["Atrophie hippocampique : Alzheimer"],
    ["Coupes coronales T1", "FLAIR"],
    "IRM",
    "Atrophie hippocampique (coupes coronales) : maladie d’Alzheimer. Hypersignaux FLAIR de la substance blanche et lacunes : TNC vasculaire. Atrophie frontale et temporale antérieure : DLFT. Dilatation ventriculaire disproportionnée : hydrocéphalie à pression normale.",
    HAS, saisie=appariement(("Atrophie hippocampique bilatérale", "Maladie d’Alzheimer"), ("Hypersignaux FLAIR étendus de la substance blanche", "TNC vasculaire"),
                            ("Atrophie frontale et temporale antérieure", "DLFT"), ("Ventricules dilatés, sillons peu élargis", "Hydrocéphalie à pression normale"))))
C(Carte("tnc-hsd", "132-16", "imagerie", "Hématome sous-dural chronique", "multi", 2,
    "Aspect scanner d’un hématome sous-dural chronique ?",
    ["Collection extra-cérébrale en croissant, hypodense"],
    ["Sujet âgé sous anticoagulant", "Chute parfois oubliée"],
    "Espace sous-dural",
    "HSD chronique : collection extra-cérébrale en croissant, concave vers le cerveau, hypo- ou isodense, franchissant les sutures, avec effet de masse. Terrain : sujet âgé, alcool, anticoagulants, chute minime oubliée.",
    CNEG, saisie=multiple("+Forme en croissant", "+Hypodense ou isodense", "+Effet de masse", "Forme biconvexe limitée par les sutures", "Hyperdensité spontanée récente")))

LOT.combos += [
    ("Diagnostic", ["tnc-def", "tnc-alz-memo", "tnc-reperage", "tnc-bio", "tnc-irm"]),
    ("Causes", ["tnc-causes", "tnc-vasc", "tnc-lewy", "tnc-dlft", "tnc-diff2"]),
    ("Prise en charge", ["tnc-ttt", "tnc-ttt2", "tnc-social", "tnc-agit"]),
]

# --- variantes 2026-12 ---
C(Carte("tnc-v-moca", "132-07", "scores", "Outils de repérage cognitif", "single", 6,
    "Plainte cognitive, MMSE à 29/30 chez un ancien cadre. Test plus sensible ?",
    ["MoCA"],
    ["Exécutif", "Haut niveau", "Effet plafond"],
    "Sensibilité",
    "Repérage : MMSE (efficience globale sur 30, influencé par le niveau culturel), MoCA (plus sensible aux troubles légers et dysexécutifs), test de l’horloge, test des 5 mots de Dubois, IADL (autonomie instrumentale). Un MMSE normal chez un sujet de haut niveau n’élimine pas un trouble.",
    HAS, saisie=unique("+MoCA", "Mini-GDS", "Échelle de Hamilton", "Score de Glasgow")))
C(Carte("tnc-v-tsh", "132-08", "biologie", "Biologie d’un trouble neurocognitif", "single", 6,
    "Trouble neurocognitif : dosage hormonal du bilan recommandé ?",
    ["TSH"],
    ["Thyroïde", "Curable", "Recommandé"],
    "Cause réversible",
    "Bilan biologique recommandé : TSH, NFS, ionogramme (natrémie), calcémie, glycémie, albuminémie, créatinine et DFG ; selon le contexte : B12, folates, bilan hépatique, sérologies syphilis, VIH, Lyme. But : écarter une cause curable ou un facteur aggravant.",
    HAS, saisie=unique("+TSH", "Cortisol", "Prolactine", "Testostérone")))
C(Carte("tnc-v-lewy", "132-06", "etiologies", "Causes de trouble neurocognitif", "single", 6,
    "Troubles cognitifs fluctuants, hallucinations visuelles, syndrome parkinsonien ?",
    ["Maladie à corps de Lewy"],
    ["Fluctuations", "Neuroleptiques", "Sommeil paradoxal"],
    "Dégénérative",
    "Causes neurodégénératives : maladie d’Alzheimer (la plus fréquente), maladie à corps de Lewy (fluctuations, hallucinations visuelles, parkinsonisme, troubles du sommeil paradoxal, hypersensibilité aux neuroleptiques), DLFT, Parkinson. Non dégénératives : vasculaire, alcool, hydrocéphalie, carences, dysthyroïdie.",
    LEWY, saisie=unique("+Maladie à corps de Lewy", "Maladie d’Alzheimer", "Démence vasculaire", "Dégénérescence frontotemporale")))
C(Carte("tnc-v-def", "132-01", "maladies", "Définition d’un trouble neurocognitif", "truefalse", 6,
    "Définition d’un trouble neurocognitif : vrai ou faux ?",
    ["Déclin cognitif, autonomie altérée si majeur"],
    ["Indépendance", "Comparaison", "Domaines"],
    "DSM-5",
    "Trouble neurocognitif (DSM-5) : déclin significatif par rapport au niveau antérieur dans un ou plusieurs domaines cognitifs (mémoire, attention, fonctions exécutives, langage, praxies, cognition sociale). Majeur : retentissement sur l’autonomie ; léger : autonomie préservée.",
    DSM, saisie=vrai_faux("V Le trouble majeur retentit sur l’autonomie | Le trouble léger retentit sur l’autonomie",
                          "V Le déclin se mesure par rapport à l’état antérieur | Le déclin se mesure par rapport à un sujet jeune",
                          "F Un trouble neurocognitif suppose une atteinte mnésique | Un trouble neurocognitif peut épargner la mémoire")))
C(Carte("tnc-w-reperage-mmse", "132-07", "scores", "Repérage d’un trouble neurocognitif", "single", 6,
    "Test global de repérage cognitif côté sur 30 points ?",
    ["MMSE"],
    ["Folstein", "Orientation", "Rappel"],
    "Évaluation globale",
    "Outils de repérage : MMSE (sur 30), MoCA, test des 5 mots de Dubois, test de l’horloge ; interprétés selon le niveau socioculturel ; ils ne suffisent pas au diagnostic.",
    HAS, saisie=unique("+MMSE", "NIHSS", "Score de Glasgow", "Échelle de dépression gériatrique")))
C(Carte("tnc-w-bio", "132-08", "biologie", "Biologie d’un trouble neurocognitif", "single", 6,
    "Trouble neurocognitif : vitamine à doser selon le contexte ?",
    ["Vitamine B12"],
    ["Carence", "Macrocytose", "Végétalisme"],
    "Carence curable",
    "Bilan recommandé : TSH, NFS, ionogramme avec calcémie, glycémie, albumine, créatinine ; selon le contexte : B12, folates, sérologies syphilis et VIH, bilan hépatique.",
    HAS, saisie=unique("+Vitamine B12", "Vitamine C", "Vitamine A", "Vitamine K avec bilan de coagulation")))
C(Carte("tnc-w-causes", "132-06", "etiologies", "Causes de trouble neurocognitif", "single", 6,
    "Cause la plus fréquente de trouble neurocognitif majeur ?",
    ["Maladie d’Alzheimer"],
    ["Fréquence", "Neurodégénératif", "Hippocampe"],
    "Première cause",
    "La maladie d’Alzheimer est la première cause de trouble neurocognitif majeur, suivie des causes vasculaires et mixtes, de la maladie à corps de Lewy et des dégénérescences frontotemporales.",
    HAS, saisie=unique("+Maladie d’Alzheimer", "Hydrocéphalie à pression normale", "Hypothyroïdie", "Carence en vitamine B12 isolée")))
C(Carte("tnc-w-def-majeur", "132-01", "maladies", "Définition du trouble neurocognitif", "single", 6,
    "Critère distinguant un trouble neurocognitif majeur d’un trouble léger ?",
    ["Perte d’autonomie"],
    ["Vie quotidienne", "Retentissement", "Activités"],
    "Retentissement fonctionnel",
    "Le trouble neurocognitif majeur associe un déclin cognitif significatif et un retentissement sur l’autonomie dans les activités de la vie quotidienne ; le trouble léger n’entrave pas l’autonomie.",
    DSM, saisie=unique("+Perte d’autonomie", "Âge supérieur à 80 ans", "IRM anormale", "Score MMSE inférieur à 28 sur 30")))
C(Carte("tnc-w-pec-iache", "132-09", "medicaments", "Traitement médicamenteux", "single", 6,
    "Statut des inhibiteurs de l’acétylcholinestérase en France depuis 2018 ?",
    ["Déremboursés"],
    ["Service médical rendu", "Efficacité modeste", "HAS"],
    "Intérêt insuffisant",
    "Depuis 2018, les médicaments de la maladie d’Alzheimer (donépézil, rivastigmine, galantamine, mémantine) ne sont plus remboursés en France (service médical rendu insuffisant).",
    HAS_SMR, saisie=unique("+Déremboursés", "Prescrits en première intention", "Remboursés à 100 %", "Interdits à la prescription")))
C(Carte("tnc-w-pec-iatro", "132-09", "medicaments", "Prise en charge médicale", "single", 6,
    "Trouble neurocognitif : classe médicamenteuse à réduire en priorité ?",
    ["Anticholinergiques"],
    ["Charge", "Confusion", "Iatrogénie"],
    "Aggravation cognitive",
    "Chez un patient avec trouble neurocognitif : réviser l’ordonnance, réduire anticholinergiques et benzodiazépines, traiter les facteurs de risque vasculaire, les déficits sensoriels, la dépression.",
    HAS_PARC, saisie=unique("+Anticholinergiques", "Statines", "Antihypertenseurs", "Supplémentation en vitamine D")))
C(Carte("tnc-w-psy-aidant", "132-10", "prises-en-charge", "Prise en charge psychosociale", "single", 6,
    "Aidant épuisé d’un patient Alzheimer : dispositif de répit ?",
    ["Accueil de jour"],
    ["Répit", "Hébergement temporaire", "Plateforme"],
    "Soutien de l’aidant",
    "Aides : accueil de jour, hébergement temporaire, plateformes d’accompagnement et de répit, équipes spécialisées Alzheimer à domicile, APA, protection juridique si nécessaire.",
    HAS_PARC, saisie=unique("+Accueil de jour", "Hospitalisation en psychiatrie", "Contention", "Arrêt des visites de la famille")))
C(Carte("tnc-w-psy-mesure", "132-10", "sante-publique", "Prise en charge psychosociale", "single", 6,
    "Patient dément ne pouvant plus gérer ses biens : mesure à envisager ?",
    ["Mesure de protection juridique"],
    ["Tutelle", "Curatelle", "Juge"],
    "Gestion du patrimoine",
    "Les mesures de protection juridique (sauvegarde de justice, curatelle, tutelle, habilitation familiale) protègent la personne et ses biens ; le mandat de protection future peut être anticipé.",
    HAS_PARC, saisie=unique("+Mesure de protection juridique", "Hospitalisation sous contrainte", "Signalement au procureur", "Retrait du permis de conduire isolé")))
C(Carte("tnc-w-alz-irm", "132-02", "imagerie", "Diagnostic d’Alzheimer", "single", 6,
    "IRM d’une maladie d’Alzheimer : anomalie évocatrice ?",
    ["Atrophie hippocampique"],
    ["Temporal interne", "Volume", "Score de Scheltens"],
    "Région temporale mésiale",
    "L’IRM cérébrale (recommandée devant tout trouble neurocognitif) élimine une cause curable et montre dans la maladie d’Alzheimer une atrophie des hippocampes (score de Scheltens).",
    HAS, saisie=unique("+Atrophie hippocampique", "Hydrocéphalie", "Lacunes multiples", "Hypersignaux de la substance blanche frontaux")))
C(Carte("tnc-w-alz-amnesie", "132-02", "signes", "Diagnostic d’Alzheimer", "single", 6,
    "Maladie d’Alzheimer : type de trouble mnésique typique ?",
    ["Amnésie hippocampique"],
    ["Indiçage", "Encodage", "Rappel"],
    "Non améliorée par l’indice",
    "Dans la maladie d’Alzheimer, le trouble de mémoire épisodique est de type hippocampique : rappel libre altéré, non amélioré par l’indiçage (test des 5 mots, RL/RI-16).",
    HAS, saisie=unique("+Amnésie hippocampique", "Trouble attentionnel pur", "Amnésie psychogène", "Trouble de récupération amélioré par l’indice")))
C(Carte("tnc-w-vasc-irm", "132-03", "imagerie", "Encéphalopathie vasculaire", "single", 6,
    "Trouble neurocognitif vasculaire : aspect IRM évocateur ?",
    ["Leucopathie et lacunes"],
    ["Substance blanche", "Infarctus", "Fazekas"],
    "Lésions ischémiques",
    "Le trouble neurocognitif vasculaire associe un déclin cognitif à des lésions vasculaires à l’IRM (leucopathie étendue, lacunes, infarctus stratégiques), souvent avec facteurs de risque vasculaire.",
    HAS, saisie=unique("+Leucopathie et lacunes", "Atrophie hippocampique isolée", "IRM normale", "Atrophie frontotemporale asymétrique")))
C(Carte("tnc-w-vasc-clin", "132-03", "signes", "Encéphalopathie vasculaire", "single", 6,
    "Trouble neurocognitif vasculaire : profil cognitif typique ?",
    ["Syndrome dysexécutif"],
    ["Lenteur", "Frontal", "Attention"],
    "Atteinte sous-corticale",
    "Le trouble neurocognitif vasculaire donne volontiers un ralentissement, un syndrome dysexécutif, des troubles de la marche et urinaires, une évolution en marches d’escalier.",
    HAS, saisie=unique("+Syndrome dysexécutif", "Amnésie hippocampique isolée", "Aphasie de Wernicke", "Agnosie visuelle pure progressive")))
C(Carte("tnc-w-ddx-dep", "132-05", "maladies", "Diagnostic différentiel", "single", 6,
    "Plaintes mnésiques avec tristesse, ralentissement, aboulie chez un sujet âgé : différentiel ?",
    ["Dépression"],
    ["Humeur", "Pseudodémence", "Antidépresseur"],
    "Trouble thymique",
    "Diagnostics différentiels de la maladie d’Alzheimer : dépression, confusion, iatrogénie, hypothyroïdie, carence en B12, hydrocéphalie à pression normale, hématome sous-dural.",
    HAS, saisie=unique("+Dépression", "Schizophrénie", "Trouble bipolaire de l’adolescent", "Trouble obsessionnel compulsif")))
C(Carte("tnc-w-ddx-hpn", "132-05", "maladies", "Diagnostic différentiel", "single", 6,
    "Troubles de la marche, troubles cognitifs et incontinence urinaire : diagnostic à évoquer ?",
    ["Hydrocéphalie à pression normale"],
    ["Triade", "Ventricules", "Ponction soustractive"],
    "Cause curable",
    "La triade d’Adams et Hakim (marche, cognition, incontinence) évoque une hydrocéphalie à pression normale : IRM, test de soustraction de LCS, dérivation si réponse.",
    HAS, saisie=unique("+Hydrocéphalie à pression normale", "Maladie d’Alzheimer", "Sclérose en plaques", "Myélopathie cervicarthrosique du sujet âgé")))
C(Carte("tnc-w-agit", "132-12", "prises-en-charge", "Agitation dans les démences", "single", 6,
    "Patient dément agité : première étape de prise en charge ?",
    ["Rechercher une cause somatique"],
    ["Douleur", "Fécalome", "Rétention"],
    "Facteur déclenchant",
    "Devant une agitation : rechercher une cause somatique (douleur, rétention, fécalome, infection), iatrogène ou environnementale ; approches non médicamenteuses ; psychotropes en dernier recours, courte durée.",
    HAS_SPCD, saisie=unique("+Rechercher une cause somatique", "Neuroleptique d’emblée", "Contention", "Benzodiazépine au long cours à forte dose")))
C(Carte("tnc-w-lewy", "132-04", "maladies", "Maladie à corps de Lewy", "single", 6,
    "Fluctuations cognitives, hallucinations visuelles et syndrome parkinsonien : diagnostic ?",
    ["Maladie à corps de Lewy"],
    ["Neuroleptiques", "Sommeil paradoxal", "Fluctuations"],
    "Synucléinopathie",
    "Maladie à corps de Lewy : fluctuations, hallucinations visuelles précoces, syndrome parkinsonien, troubles du comportement en sommeil paradoxal ; hypersensibilité grave aux neuroleptiques.",
    LEWY, saisie=unique("+Maladie à corps de Lewy", "Maladie d’Alzheimer", "Démence vasculaire", "Paralysie supranucléaire progressive")))
C(Carte("tnc-w-spcd", "132-11", "signes", "Symptômes comportementaux", "single", 6,
    "Symptôme psychocomportemental le plus fréquent dans la maladie d’Alzheimer ?",
    ["Apathie"],
    ["Initiative", "Motivation", "Retrait"],
    "Perte d’élan",
    "Les symptômes psychologiques et comportementaux sont très fréquents : apathie (la plus fréquente), dépression, anxiété, agitation, hallucinations, troubles du sommeil, déambulation.",
    HAS_SPCD, saisie=unique("+Apathie", "Hypersexualité", "Boulimie", "Mutisme akinétique précoce")))
C(Carte("tnc-w-dft", "132-14", "maladies", "Dégénérescence frontotemporale", "single", 6,
    "Sujet de {50-64} ans, désinhibition, apathie, hyperoralité, mémoire préservée : diagnostic ?",
    ["Dégénérescence frontotemporale"],
    ["Comportement", "Âge jeune", "Frontal"],
    "Variante comportementale",
    "La variante comportementale de la DLFT débute souvent avant 65 ans : désinhibition, apathie, perte d’empathie, comportements stéréotypés, hyperoralité, syndrome dysexécutif, mémoire longtemps préservée.",
    HAS, saisie=unique("+Dégénérescence frontotemporale", "Maladie d’Alzheimer", "Dépression", "Trouble bipolaire à début tardif après 50 ans")))
C(Carte("tnc-w-irm-but", "132-15", "imagerie", "IRM et trouble neurocognitif", "single", 6,
    "IRM devant un trouble neurocognitif : objectif premier ?",
    ["Éliminer une cause curable"],
    ["Tumeur", "Hématome", "Hydrocéphalie"],
    "Lésion accessible",
    "L’IRM recherche une cause curable (tumeur, hématome sous-dural, hydrocéphalie), des lésions vasculaires et une atrophie orientant vers une maladie neurodégénérative.",
    HAS, saisie=unique("+Éliminer une cause curable", "Doser l’amyloïde", "Prédire la date du décès", "Mesurer le débit sanguin cérébral global")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("tnc-y-az1", "132-02", "signes", "Amnésie hippocampique", "truefalse", 5,
    "Syndrome amnésique hippocampique : vrai ou faux ?",
    ["Vrai"],
    ["Indiçage", "Encodage", "Rappel"],
    "Mémoire",
    "Le syndrome amnésique hippocampique associe un rappel libre effondré non normalisé par l’indiçage, des intrusions et un oubli à mesure (trouble de l’encodage). Un trouble de récupération (sous-cortico-frontal) est amélioré par l’indiçage.",
    CNEG, saisie=vrai_faux("V Le rappel n’est pas normalisé par l’indiçage | Le rappel est normalisé par l’indiçage",
                         "V Il comporte un oubli à mesure | Il épargne les faits récents",
                         "V Un trouble de récupération est amélioré par l’indiçage | Un trouble de récupération résiste à l’indiçage")))
C(Carte("tnc-y-az2", "132-02", "biologie", "Biomarqueurs d’Alzheimer", "multi", 6,
    "Biomarqueurs du LCR évocateurs de maladie d’Alzheimer ?",
    ["Rapport Aβ42/40 bas", "Protéine tau élevée", "Phospho-tau élevée"],
    ["Amyloïde", "Tau", "Ponction lombaire"],
    "LCR",
    "Biomarqueurs du LCR : rapport Aβ42/40 bas, tau totale et phospho-tau élevées ; indiqués dans les formes atypiques, jeunes ou douteuses.",
    HAS, saisie=multiple("+Rapport Aβ42/40 bas", "+Protéine tau élevée", "+Phospho-tau élevée", "Protéinorachie très élevée", "Bandes oligoclonales")))
C(Carte("tnc-y-az3", "132-02", "imagerie", "IRM du trouble neurocognitif", "truefalse", 4,
    "IRM dans les troubles neurocognitifs : vrai ou faux ?",
    ["Vrai"],
    ["Curable", "Hippocampe", "Recommandation"],
    "Imagerie",
    "L’IRM cérébrale est recommandée devant tout trouble neurocognitif : elle élimine une cause curable (tumeur, hématome sous-dural, hydrocéphalie) et recherche une atrophie hippocampique et des lésions vasculaires.",
    HAS, saisie=vrai_faux("V Elle est recommandée devant tout trouble neurocognitif | Elle est réservée aux formes familiales",
                        "V Elle élimine une cause curable | Elle est inutile pour éliminer une cause curable",
                        "V Elle recherche une atrophie hippocampique | Elle recherche une atrophie cérébelleuse isolée")))
C(Carte("tnc-y-az4", "132-02", "scores", "Test des 5 mots", "single", 5,
    "Test de repérage des troubles mnésiques utilisant l’indiçage sémantique en consultation ?",
    ["Test des 5 mots"],
    ["Dubois", "Rappel", "Repérage"],
    "Dépistage",
    "Le test des 5 mots (Dubois) explore rappel libre et indicé ; il complète le MMSE dans l’évaluation cognitive initiale.",
    CNEG, saisie=unique("+Test des 5 mots", "Test de Romberg", "Test de Schirmer", "Test de Lasègue")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("tnc-z-df1", "132-05", "maladies", "Avant de retenir une cause neurodégénérative", "truefalse", 5,
    "Diagnostics différentiels de la maladie d’Alzheimer : vrai ou faux ?",
    ["Vrai"],
    ["Humeur", "Sens", "Marche"],
    "Différentiels",
    "Avant de retenir une cause neurodégénérative : éliminer confusion, dépression (plainte mnésique au premier plan), déficit sensoriel (baisse auditive ou visuelle), causes curables ; la triade d’Adams (marche, cognition, incontinence) évoque une hydrocéphalie à pression normale.",
    HAS, saisie=vrai_faux("V Une dépression peut mimer un trouble cognitif | Une dépression ne modifie pas la cognition",
                          "V Une baisse auditive peut gêner l’évaluation | Les déficits sensoriels n’influencent pas les tests",
                          "V La triade d’Adams évoque une hydrocéphalie à pression normale | La triade d’Adams évoque une maladie de Parkinson")))
C(Carte("tnc-z-rp1", "132-07", "scores", "Interprétation des tests", "truefalse", 5,
    "Outils de repérage cognitif : vrai ou faux ?",
    ["Vrai"],
    ["Niveau d’études", "Légers", "Dessin"],
    "Repérage",
    "Le MMSE (sur 30) est influencé par le niveau culturel ; les résultats sont interprétés selon le niveau socioculturel ; le MoCA est plus sensible pour les troubles légers ; le test de l’horloge explore les fonctions exécutives et visuo-constructives. Un MMSE normal chez un sujet de haut niveau n’élimine pas un trouble.",
    HAS, saisie=vrai_faux("V Le MoCA est plus sensible pour les troubles légers | Le MoCA est moins sensible que le MMSE",
                          "V Le niveau socioculturel influence l’interprétation | Le niveau socioculturel est sans effet",
                          "V Un MMSE normal n’élimine pas un trouble chez un sujet de haut niveau | Un MMSE normal élimine un trouble cognitif")))
C(Carte("tnc-z-rp2", "132-07", "scores", "Test de l’horloge", "single", 5,
    "Test de l’horloge : fonctions explorées ?",
    ["Exécutives et visuo-constructives"],
    ["Dessin", "Planification", "Aiguilles"],
    "Outil",
    "Le test de l’horloge explore les fonctions exécutives (planification) et visuo-constructives ; il complète le MMSE dans le repérage.",
    HAS, saisie=unique("+Exécutives et visuo-constructives", "Mémoire épisodique verbale", "Langage oral et dénomination d’objets", "Audition et vision")))
C(Carte("tnc-z-bi1", "132-08", "biologie", "Bilan selon le contexte", "sort", 5,
    "Trouble neurocognitif : examen systématique ou selon le contexte ?",
    ["Systématique : TSH, NFS, ionogramme, calcémie, glycémie, albumine, créatinine ; contexte : B12, folates, bilan hépatique, syphilis, VIH"],
    ["Toujours", "Orienté", "Curable"],
    "Biologie",
    "Bilan systématique recommandé (HAS) : TSH, NFS, ionogramme, calcémie, glycémie, albuminémie, créatinine. Selon le contexte : vitamine B12, folates, bilan hépatique, sérologies syphilis, VIH, Lyme. But : écarter une cause curable ou un facteur aggravant.",
    HAS_SPCD, saisie=tri("Bilan systématique", "Selon le contexte",
                         a=("TSH", "Natrémie", "Calcémie", "Hémogramme"),
                         b=("Sérologie syphilis", "Sérologie VIH", "Bilan hépatique"))))

# --- couverture 2026-12 (vague 4) ---
C(Carte("tnc-u-et1", "132-06", "etiologies", "Maladie à corps de Lewy", "single", 5,
    "Maladie à corps de Lewy : classe médicamenteuse à éviter ?",
    ["Neuroleptiques"],
    ["Hypersensibilité", "Syndrome malin", "Parkinsonisme"],
    "Iatrogénie",
    "Maladie à corps de Lewy : fluctuations, hallucinations visuelles, syndrome parkinsonien, troubles du comportement en sommeil paradoxal ; hypersensibilité sévère aux neuroleptiques (à éviter : aggravation motrice, syndrome malin) ; inhibiteurs de cholinestérase utiles.",
    LEWY, saisie=unique("+Neuroleptiques", "Inhibiteurs de cholinestérase", "Lévodopa à faible dose", "Mélatonine au coucher")))
C(Carte("tnc-u-et2", "132-06", "etiologies", "Causes curables", "multi", 5,
    "Trouble neurocognitif : causes curables à rechercher ?",
    ["Hématome sous-dural", "Hypothyroïdie", "Carence en B12", "Dépression"],
    ["Imagerie", "Thyroïde", "Vitamine", "Humeur"],
    "Causes curables",
    "Avant de conclure à une maladie neurodégénérative, rechercher les causes curables : hématome sous-dural chronique, hydrocéphalie à pression normale, hypothyroïdie, carence en B12, dépression, iatrogénie.",
    HAS, saisie=multiple("+Hématome sous-dural", "+Hypothyroïdie", "Carence en vitamine C", "+Dépression", "Hypercholestérolémie", "Myopie")))
C(Carte("tnc-u-ps", "132-10", "sante-publique", "Mesures de protection", "multi", 5,
    "TNC : mesures psycho-sociales et juridiques à anticiper ?",
    ["Directives anticipées", "Personne de confiance", "Sauvegarde de justice", "Hébergement temporaire"],
    ["Volontés", "Protection", "Répit"],
    "Anticipation",
    "À anticiper tant que le patient peut exprimer ses volontés : directives anticipées, personne de confiance, mandat de protection future ; mesures de protection (sauvegarde de justice, curatelle, tutelle) pour la gestion des biens ; aides techniques et humaines, accueil de jour, hébergement temporaire pour le répit des aidants.",
    HAS_PARC, saisie=multiple("+Directives anticipées", "+Personne de confiance", "+Sauvegarde de justice", "Changement de médecin traitant", "Retrait du permis de chasse en urgence", "Hospitalisation sans consentement")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("tnc-s-vasc1", "132-03", "maladies", "Évolution vasculaire", "single", 5,
    "Trouble neurocognitif vasculaire : profil évolutif classique ?",
    ["En marches d’escalier"],
    ["Accidents successifs", "Paliers", "AVC"],
    "Évolution",
    "TNC vasculaire : syndrome dysexécutif, ralentissement, signes focaux, évolution en marches d’escalier ; IRM avec infarctus multiples, lacunes, leucopathie ; il faut un lien plausible entre lésions et troubles, car la leucopathie est très fréquente chez le sujet âgé.",
    HAS, saisie=unique("+En marches d’escalier", "Progressive régulière", "Fluctuations sur des minutes", "Régression spontanée")))
C(Carte("tnc-s-pec1", "132-09", "prises-en-charge", "Mesures non médicamenteuses", "single", 5,
    "TNC majeur : mesure sociale à proposer pour soulager l’aidant ?",
    ["Accueil de jour"],
    ["Répit", "Épuisement", "Plateforme"],
    "Accompagnement",
    "Prise en charge d’un TNC : réévaluation de l’ordonnance (arrêt des anticholinergiques), contrôle des facteurs de risque vasculaire, interventions non médicamenteuses, aides à domicile, ALD, mesures de protection juridique, aide aux aidants (accueil de jour, hébergement temporaire, plateformes de répit).",
    HAS, saisie=unique("+Accueil de jour", "Hospitalisation en psychiatrie", "Contention nocturne", "Arrêt des visites")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("tnc-f-lewy1", "132-04", "medicaments", "Lewy : neuroleptiques", "single", 6,
    "Maladie à corps de Lewy agitée : risque d’un neuroleptique classique ?",
    ["Hypersensibilité sévère"],
    ["Antipsychotique", "Rigidité"],
    "Danger",
    "Maladie à corps de Lewy : critères cardinaux (fluctuations, hallucinations visuelles, parkinsonisme, trouble du comportement en sommeil paradoxal) ; hypersensibilité sévère aux neuroleptiques (aggravation motrice, syndrome malin, décès) ; DaTscan anormal en appui.",
    LEWY, saisie=unique("+Hypersensibilité sévère", "Tolérance habituelle", "Amélioration cognitive", "Hypoglycémie")))
C(Carte("tnc-f-dft1", "132-14", "signes", "DLFT : profil cognitif", "single", 6,
    "Variante comportementale de DLFT : profil cognitif initial ?",
    ["Syndrome dysexécutif"],
    ["Frontal", "Planification"],
    "Neuropsychologie",
    "DLFT variante comportementale : désinhibition, apathie, perte d’empathie, hyperoralité, comportements stéréotypés ; syndrome dysexécutif avec mémoire relativement préservée au début ; atrophie frontale et temporale antérieure.",
    HAS, saisie=unique("+Syndrome dysexécutif", "Amnésie hippocampique", "Aphasie de Wernicke", "Héminégligence")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("tnc-d-agit1", "132-12", "prises-en-charge", "Agitation et trouble cognitif", "multi", 4,
    "Agitation d’un patient atteint de trouble neurocognitif : causes à rechercher d’abord ?",
    ["Douleur, infection, iatrogénie, rétention"],
    ["Somatique", "Environnement"],
    "Facteur déclenchant",
    "Devant une agitation dans un trouble neurocognitif : rechercher une cause somatique (douleur, infection, rétention, fécalome), iatrogène ou environnementale ; approches non médicamenteuses d’abord ; psychotrope seulement en cas de danger, à faible dose, sur une courte durée, réévalué.",
    CNEG, saisie=multiple("+Douleur", "+Infection", "+Iatrogénie", "+Fécalome", "Hyperthyroïdie ancienne traitée", "Ancienneté de la maladie")))
C(Carte("tnc-d-agit2", "132-12", "prises-en-charge", "Psychotrope dans l’agitation", "single", 5,
    "Agitation dangereuse dans un TNC : modalités d’un psychotrope ?",
    ["Faible dose, courte durée"],
    ["Réévaluation", "Dernier recours"],
    "Posologie",
    "Psychotrope en dernier recours, à faible dose, sur une courte durée et réévalué ; neuroleptiques à éviter (corps de Lewy, AVC).",
    CNEG, saisie=unique("+Faible dose, courte durée", "Forte dose d’emblée, au long cours", "Dose standard de l’adulte jeune", "Association de deux neuroleptiques")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("tnc-m-hsd1", "132-16", "imagerie", "HSD chronique au scanner", "multiple", 5,
    "HSD chronique au scanner : aspect ?",
    ["Croissant concave vers le cerveau", "Franchit les sutures", "Iso- ou hypodense"],
    ["Sujet âgé", "Chute"],
    "Aspect",
    "HSD chronique : collection en croissant, concave vers le cerveau, franchissant les sutures, hypo- ou isodense, chez un sujet âgé, alcoolique ou sous anticoagulants après une chute minime oubliée ; cause curable de troubles cognitifs.",
    HAS, saisie=multiple("+Croissant concave vers le cerveau", "+Franchit les sutures", "+Iso- ou hypodense", "Lentille biconvexe", "Limité par les sutures")))
C(Carte("tnc-m-hsd2", "132-16", "etiologies", "Terrain de l’HSD chronique", "multiple", 5,
    "HSD chronique : facteurs favorisants ?",
    ["Anticoagulants", "Alcoolisme", "Âge avancé", "Chute minime"],
    ["Atrophie", "Veines"],
    "Terrain",
    "Facteurs : âge (atrophie cérébrale), alcoolisme, anticoagulants et antiagrégants, chutes (parfois minimes et oubliées).",
    HAS, saisie=multiple("+Anticoagulants", "+Alcoolisme", "+Âge avancé", "+Chute minime", "Hypertension intracrânienne idiopathique", "Migraine")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("tnc-r-irm1", "132-15", "imagerie", "IRM et troubles neurocognitifs", "match", 5,
    "Associer aspect IRM et cause de trouble neurocognitif",
    ["Associer"],
    ["Coronales", "Ventricules"],
    "IRM",
    "Atrophie hippocampique (coupes coronales, échelle de Scheltens) : Alzheimer ; dilatation ventriculaire disproportionnée par rapport aux sillons : hydrocéphalie à pression normale ; atrophie frontotemporale : DLFT ; leucopathie et lacunes : vasculaire ; collection extracérébrale : hématome sous-dural.",
    HAS, saisie=appariement(("Atrophie hippocampique", "Alzheimer"), ("Ventricules dilatés, sillons fins", "Hydrocéphalie à pression normale"), ("Collection en croissant", "Hématome sous-dural"), ("Leucopathie étendue", "Vasculaire"))))
C(Carte("tnc-r-def1", "132-01", "maladies", "Trouble neurocognitif majeur", "truefalse", 4,
    "Trouble neurocognitif majeur, terminologie : vrai ou faux ?",
    ["Évaluer"],
    ["Autonomie", "Démence"],
    "Définition",
    "Le terme remplace « démence » : déclin d’un ou plusieurs domaines cognitifs (mémoire, attention, fonctions exécutives, langage, praxies, cognition sociale) par rapport au niveau antérieur, retentissant sur l’autonomie (majeur) ; mineur sans perte d’autonomie ; pas uniquement dans un contexte de confusion.",
    DSM, saisie=vrai_faux("V Remplace le terme démence | Remplace le terme confusion", "V Majeur : perte d’autonomie | Majeur : autonomie préservée", "V Fonctions exécutives incluses | Fonctions exécutives exclues")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("tnc-o-alz1", "132-13", "mecanismes", "Lésions de la maladie d’Alzheimer", "match", 4,
    "Lésion d’Alzheimer et caractéristique : appariez.",
    ["Appariement"],
    ["Hippocampe", "Néocortex"],
    "Lésions",
    "Plaques amyloïdes : dépôts extracellulaires de peptide Aβ. Dégénérescences neurofibrillaires : protéine tau hyperphosphorylée intraneuronale, débutant dans les régions hippocampiques et s’étendant au néocortex. Perte neuronale et synaptique. Déficit cholinergique (cible des anticholinestérasiques).",
    HAS, saisie=appariement(("Plaques amyloïdes", "Peptide Aβ extracellulaire"), ("Dégénérescence neurofibrillaire", "Protéine tau intraneuronale"), ("Déficit cholinergique", "Cible des anticholinestérasiques"))))
C(Carte("tnc-o-alz2", "132-13", "mecanismes", "Extension des lésions tau", "unique", 4,
    "Dégénérescences neurofibrillaires : région atteinte en premier ?",
    ["Région hippocampique"],
    ["Mémoire", "Braak"],
    "Topographie",
    "Les dégénérescences neurofibrillaires débutent dans le cortex entorhinal et l’hippocampe (troubles de la mémoire épisodique) puis s’étendent au néocortex associatif ; leur extension est corrélée à la sévérité clinique.",
    HAS, saisie=unique("+Région hippocampique", "Cortex occipital primaire", "Cervelet", "Moelle épinière")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("tnc-c-pec1", "132-09", "medicaments", "Médicaments anti-Alzheimer", "truefalse", 3,
    "Anticholinestérasiques : statut de remboursement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Remboursement", "SMR"],
    "Statut",
    "Donépézil, galantamine, rivastigmine et mémantine ont été déremboursés le 1er août 2018 après un service médical rendu jugé insuffisant ; certains collèges les présentent encore comme option.",
    HAS_SMR, saisie=vrai_faux("V Déremboursés en 2018 | Remboursés à 100 % depuis 2018", "V SMR jugé insuffisant | SMR jugé important", "V Encore cités par certains collèges | Retirés des référentiels des collèges")))
C(Carte("tnc-c-pec2", "132-09", "prises-en-charge", "Prise en charge non médicamenteuse", "multiple", 3,
    "Trouble neurocognitif majeur : mesures de prise en charge ?",
    ["Aide aux aidants", "Mesures de protection juridique", "Plan d’aides à domicile"],
    ["Démence", "Accompagnement"],
    "Mesures",
    "Annonce, ALD, plan d’aides (APA), soutien et formation des aidants, accueil de jour et répit, rééducation orthophonique, mesures de protection juridique, prise en charge des symptômes psycho-comportementaux d’abord non médicamenteuse.",
    HAS, saisie=multiple("+Aide aux aidants", "+Mesures de protection juridique", "+Plan d’aides à domicile", "Contention au lit", "Neuroleptique préventif")))
C(Carte("tnc-c-eti1", "132-06", "etiologies", "Maladie à corps de Lewy", "multiple", 3,
    "Maladie à corps de Lewy : arguments ?",
    ["Hallucinations visuelles", "Fluctuations cognitives", "Troubles du sommeil paradoxal"],
    ["Démence", "Parkinsonisme"],
    "Critères",
    "Hallucinations visuelles, fluctuations cognitives, syndrome parkinsonien, troubles du comportement en sommeil paradoxal, hypersensibilité sévère aux neuroleptiques ; inhibiteurs de cholinestérase utiles.",
    LEWY, saisie=multiple("+Hallucinations visuelles", "+Fluctuations cognitives", "+Troubles du sommeil paradoxal", "Bonne tolérance des neuroleptiques", "Début par une aphasie")))
C(Carte("tnc-c-eti2", "132-06", "etiologies", "Causes de trouble neurocognitif", "order", 3,
    "Classez ces causes de démence par fréquence.",
    ["Maladie d’Alzheimer", "Causes vasculaires", "Maladie à corps de Lewy"],
    ["Démence", "Fréquence"],
    "Fréquence",
    "Maladie d’Alzheimer en tête, suivie des causes vasculaires, puis la maladie à corps de Lewy et les dégénérescences lobaires fronto-temporales ; toujours rechercher les causes curables.",
    CNEG, saisie=ordre("Maladie d’Alzheimer", "Causes vasculaires", "Maladie à corps de Lewy")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("tnc-r2-flt1", "132-14", "signes", "DLFT : diagnostic", "truefalse", 3,
    "Dégénérescence lobaire fronto-temporale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Comportement", "Atrophie"],
    "Démence",
    "DLFT (variante comportementale) : début souvent avant 65 ans, troubles du comportement (désinhibition, apathie, perte d’empathie, hyperoralité), syndrome dysexécutif avec mémoire relativement préservée au début ; IRM : atrophie frontale et temporale antérieure.",
    HAS, saisie=vrai_faux("V Début souvent avant 65 ans | Début souvent après 80 ans", "V Mémoire préservée au début | Amnésie hippocampique inaugurale", "V Atrophie frontale à l’IRM | Atrophie occipitale à l’IRM")))
C(Carte("tnc-r2-spc1", "132-11", "signes", "SPCD", "multiple", 2,
    "Symptômes psychologiques et comportementaux des démences ?",
    ["Apathie", "Agressivité", "Hallucinations", "Irritabilité"],
    ["Démence", "Comportement"],
    "SPCD",
    "Les symptômes psychologiques et comportementaux (SPCD) sont très fréquents au cours des démences : apathie (le plus fréquent), dépression, anxiété, irritabilité, agitation, agressivité, idées délirantes, hallucinations, désinhibition, troubles du sommeil et de l’appétit. Rechercher d’abord une cause somatique ou iatrogène.",
    HAS_SPCD, saisie=multiple("+Apathie", "+Agressivité", "+Hallucinations", "+Irritabilité", "Aphasie de Broca", "Hémianopsie latérale")))

# --- couverture 2026-12 (vague 27) ---

# --- couverture 2026-12 (vague 29) ---
C(Carte("tnc-w2-agi1", "132-12", "prises-en-charge", "Agitation et trouble neurocognitif", "order", 3,
    "Agitation d’un patient avec trouble neurocognitif : ordonner la démarche.",
    ["Ordre"],
    ["Démence", "Comportement"],
    "Démarche",
    "Devant une agitation dans un trouble neurocognitif : rechercher une cause somatique (douleur, rétention, fécalome, infection), iatrogène ou environnementale ; approches non médicamenteuses d’abord ; psychotrope seulement en cas de danger, à faible dose, durée courte, réévalué. Neuroleptiques à éviter, contre-indiqués dans la maladie à corps de Lewy.",
    HAS, saisie=ordre("Rechercher une cause somatique", "Mesures non médicamenteuses", "Psychotrope bref si danger", "Réévaluation rapprochée")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("tnc-x2-hsd1", "132-16", "imagerie", "Hématome sous-dural chronique", "truefalse", 2,
    "Hématome sous-dural chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crâne", "Démence"],
    "Scanner",
    "HSD chronique : collection en croissant iso- ou hypodense, sujet âgé, chute parfois oubliée, anticoagulants ou antiagrégants, alcool ; cause curable de troubles cognitifs : scanner cérébral devant une dégradation cognitive rapide.",
    HAS, saisie=vrai_faux("V Aspect en croissant | Aspect en lentille biconvexe", "V Cause curable de troubles cognitifs | Cause de démence irréversible", "V Antiagrégants favorisants | Antiagrégants protecteurs")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("tnc-z2-ord1", "132-09", "medicaments", "Révision d’ordonnance dans les TNC", "multiple", 2,
    "Trouble neurocognitif : médicaments à réduire en priorité ?",
    ["Hydroxyzine", "Oxybutynine", "Benzodiazépines"],
    ["Mémoire", "Ordonnance"],
    "Iatrogénie",
    "Réviser l’ordonnance : réduire les anticholinergiques (oxybutynine, hydroxyzine, antidépresseurs tricycliques), les benzodiazépines et les neuroleptiques ; symptômes psycho-comportementaux d’abord pris en charge sans médicament. Anticholinestérasiques et mémantine déremboursés le 1er août 2018 (service médical rendu insuffisant).",
    HAS, saisie=multiple("+Hydroxyzine", "+Oxybutynine", "+Benzodiazépines", "Paracétamol", "Vitamine D")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("tnc-a3-lew1", "132-06", "medicaments", "Maladie à corps de Lewy : traitements", "truefalse", 2,
    "Maladie à corps de Lewy : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Démence", "Hallucinations"],
    "Traitement",
    "Maladie à corps de Lewy : fluctuations, hallucinations visuelles, syndrome parkinsonien, troubles du sommeil paradoxal ; hypersensibilité sévère aux neuroleptiques (aggravation motrice, syndrome malin) ; inhibiteurs de cholinestérase utiles ; rechercher les causes curables de tout trouble neurocognitif.",
    HAS, saisie=vrai_faux("V Neuroleptiques dangereux | Neuroleptiques en première intention", "V Anticholinestérasiques utiles | Anticholinestérasiques contre-indiqués", "V Risque de syndrome malin | Neuroleptiques bien tolérés")))
C(Carte("tnc-a3-vas1", "132-03", "imagerie", "TNC vasculaire : lien plausible", "unique", 3,
    "Leucopathie à l’IRM d’un sujet âgé : suffit-elle pour un TNC vasculaire ?",
    ["Non, un lien plausible est requis"],
    ["Cognition", "Vasculaire"],
    "Causalité",
    "TNC vasculaire : syndrome dysexécutif, ralentissement, signes focaux, évolution en marches d’escalier ; IRM : infarctus multiples ou stratégiques, lacunes, hypersignaux FLAIR ; il faut un lien plausible (temporel ou lésions significatives), car la leucopathie est très fréquente chez le sujet âgé.",
    HAS, saisie=unique("+Non, un lien plausible est requis", "Oui, quel que soit son degré ou son siège", "Oui, si elle est bilatérale", "Non, sauf si hypertension")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("tnc-b3-dat1", "132-04", "imagerie", "Corps de Lewy : DaTscan", "unique", 3,
    "Maladie à corps de Lewy : examen d’imagerie en appui du diagnostic ?",
    ["DaTscan"],
    ["Démence", "Dopamine"],
    "Imagerie",
    "Critères cardinaux : fluctuations, hallucinations visuelles, syndrome parkinsonien, trouble du comportement en sommeil paradoxal ; DaTscan anormal en appui ; hypersensibilité aux neuroleptiques (aggravation motrice, syndrome malin).",
    LEWY, saisie=unique("+DaTscan", "Angioscanner cérébral", "TEP au FDG cardiaque", "Électromyogramme")))
C(Carte("tnc-b3-spcd1", "132-11", "prises-en-charge", "SPCD : cause somatique", "unique", 2,
    "Agitation récente d’un patient dément : première démarche ?",
    ["Rechercher une cause somatique"],
    ["Démence", "Comportement"],
    "Démarche",
    "Les symptômes psychologiques et comportementaux (SPCD) sont très fréquents au cours des démences : apathie (le plus fréquent), dépression, anxiété, agitation, désinhibition, hallucinations, troubles du sommeil. Rechercher d’abord une cause somatique (douleur, fécalome, rétention, infection, médicament), puis mesures non médicamenteuses.",
    HAS_SPCD, saisie=unique("+Rechercher une cause somatique", "Neuroleptique d’emblée", "Contention physique", "Benzodiazépine au long cours le soir")))
C(Carte("tnc-b3-bio1", "132-08", "biologie", "TNC : bilan biologique", "multiple", 2,
    "Trouble neurocognitif : bilan biologique systématique ?",
    ["TSH", "Calcémie", "Ionogramme"],
    ["Mémoire", "Bilan"],
    "Bilan",
    "Bilan biologique recommandé : TSH, NFS, ionogramme, calcémie, glycémie, albumine, créatinine ; selon le contexte : vitamine B12, folates, bilan hépatique, sérologies (syphilis, VIH, Lyme) ; pour écarter une cause curable ou un facteur aggravant.",
    HAS, saisie=multiple("+TSH", "+Calcémie", "+Ionogramme", "Sérologie de Lyme", "PSA")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("tnc-d3-dlft1", "132-14", "signes", "DLFT comportementale", "multiple", 2,
    "Variante comportementale de DLFT : signes précoces ?",
    ["Désinhibition", "Hyperoralité", "Perte d’empathie"],
    ["Comportement", "Démence"],
    "Signes",
    "Variante comportementale de la dégénérescence lobaire fronto-temporale (critères de Rascovsky) : désinhibition, apathie, perte d’empathie, comportements stéréotypés ou compulsifs, hyperoralité, syndrome dysexécutif avec mémoire épisodique relativement préservée ; IRM : atrophie frontale et temporale antérieure ; début souvent avant 65 ans.",
    CNEG, saisie=multiple("+Désinhibition", "+Hyperoralité", "+Perte d’empathie", "Hallucinations visuelles précoces", "Hémiparésie")))
C(Carte("tnc-d3-dlft2", "132-14", "imagerie", "DLFT : imagerie", "unique", 2,
    "DLFT : atrophie attendue à l’IRM ?",
    ["Frontale et temporale antérieure"],
    ["Comportement", "Démence"],
    "Atrophie",
    "IRM de la DLFT : atrophie frontale et temporale antérieure, souvent asymétrique ; la maladie d’Alzheimer donne une atrophie hippocampique ; la TEP-FDG montre un hypométabolisme frontal.",
    CNEG, saisie=unique("+Frontale et temporale antérieure", "Hippocampique bilatérale prédominante", "Pariéto-occipitale", "Cérébelleuse et du tronc cérébral")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("tnc-f3-aid1", "132-09", "prises-en-charge", "TNC : dispositifs d’aide", "match", 2,
    "Dispositif et objectif dans les troubles neurocognitifs : appariez.",
    ["Appariement"],
    ["Mémoire", "Entourage"],
    "Dispositifs",
    "Prise en charge d’un TNC majeur : arrêt des médicaments anticholinergiques et sédatifs, prise en charge des facteurs de risque vasculaire, orthophonie, activité physique ; dispositifs : accueil de jour (stimulation, répit de l’aidant), hébergement temporaire, équipe spécialisée Alzheimer à domicile (ESA : réhabilitation), plateforme d’accompagnement et de répit, APA, protection juridique.",
    HAS_PARC, saisie=appariement(("Équipe spécialisée Alzheimer", "Réhabilitation à domicile"), ("Hébergement temporaire", "Répit de l’aidant"), ("Allocation personnalisée d’autonomie", "Financement des aides"), ("Mandat de protection future", "Protection juridique anticipée"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("tnc-g3-lewy1", "132-04", "signes", "Corps de Lewy : signes d’appui", "multiple", 3,
    "Maladie à corps de Lewy : éléments cliniques d’appui ?",
    ["Hypersensibilité aux neuroleptiques", "Hypotension orthostatique", "Chutes répétées"],
    ["Démence", "Lewy"],
    "Appui",
    "Maladie à corps de Lewy : critères cardinaux : fluctuations cognitives, hallucinations visuelles, syndrome parkinsonien, trouble du comportement en sommeil paradoxal ; éléments d’appui : hypersensibilité aux neuroleptiques, dysautonomie (hypotension orthostatique), chutes, hypersomnie, hyposmie ; DaTscan anormal.",
    LEWY, saisie=multiple("+Hypersensibilité aux neuroleptiques", "+Hypotension orthostatique", "+Chutes répétées", "Aphasie progressive isolée", "Paralysie faciale")))
C(Carte("tnc-g3-vasc1", "132-03", "etiologies", "TNC vasculaire : facteurs", "multiple", 2,
    "Trouble neurocognitif vasculaire : facteurs de risque ?",
    ["Hypertension artérielle", "Fibrillation atriale", "Diabète"],
    ["Cognition", "Vaisseaux"],
    "Facteurs",
    "Trouble neurocognitif vasculaire : facteurs de risque : HTA (principal), diabète, tabac, dyslipidémie, fibrillation atriale, antécédents d’AVC ; mécanismes : infarctus multiples, lacunes, leucopathie ; prévention par contrôle des facteurs de risque cardiovasculaire.",
    HAS, saisie=multiple("+Hypertension artérielle", "+Fibrillation atriale", "+Diabète", "Hypothyroïdie fruste", "Myopie")))
C(Carte("tnc-g3-bio1", "132-08", "biologie", "TNC : bilan selon contexte", "multiple", 3,
    "Trouble neurocognitif : examens biologiques selon le contexte ?",
    ["Sérologie syphilitique", "Sérologie VIH", "Biomarqueurs du LCR"],
    ["Cognition", "Bilan"],
    "Contexte",
    "Bilan biologique d’un trouble neurocognitif : systématique : TSH, NFS, ionogramme, calcémie, glycémie, albumine, créatinine ; selon le contexte : vitamine B12, folates, bilan hépatique, sérologies syphilis, VIH, Lyme ; biomarqueurs du LCR (Aβ42, tau) dans les formes atypiques ou jeunes.",
    HAS, saisie=multiple("+Sérologie syphilitique", "+Sérologie VIH", "+Biomarqueurs du LCR", "Dosage de la ferritine", "Dosage de la troponine")))
C(Carte("tnc-g3-sc1", "132-11", "prises-en-charge", "SPCD : traitement", "truefalse", 2,
    "Symptômes psycho-comportementaux des démences : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Démence", "Comportement"],
    "Traitement",
    "Symptômes psychologiques et comportementaux des démences : rechercher d’abord une cause somatique (douleur, fécalome, rétention, infection, iatrogénie) ou environnementale ; interventions non médicamenteuses en première intention ; antipsychotiques en dernier recours, à faible dose et courte durée (risque d’AVC et de décès).",
    HAS_SPCD, saisie=vrai_faux("V Rechercher une douleur ou un fécalome | Ignorer les causes somatiques", "V Non médicamenteux en premier | Neuroleptique en premier", "F Antipsychotique au long cours conseillé | Antipsychotique bref et en dernier recours")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("tnc-m3-pec1", "132-09", "prises-en-charge", "Troubles neurocognitifs : prise en charge", "truefalse", 2,
    "Prise en charge des troubles neurocognitifs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Mémoire", "Démence"],
    "Prise en charge",
    "Les médicaments de la maladie d’Alzheimer (anticholinestérasiques, mémantine) ont été déremboursés le 1er août 2018 après un service médical rendu jugé insuffisant ; prise en charge des facteurs de risque vasculaire ; réviser l’ordonnance (anticholinergiques, benzodiazépines) ; prise en charge des symptômes psycho-comportementaux d’abord non médicamenteuse ; aides : équipe spécialisée Alzheimer à domicile, accueil de jour, aide aux aidants, mesures de protection juridique.",
    HAS_SMR, saisie=vrai_faux("V Déremboursement en 2018 | Remboursement renforcé en 2018", "V Symptômes comportementaux : non médicamenteux d’abord | Symptômes comportementaux : neuroleptiques d’abord", "F Anticholinergiques à privilégier | Anticholinergiques à éviter")))
C(Carte("tnc-m3-lew1", "132-04", "maladies", "Maladie à corps de Lewy", "truefalse", 2,
    "Maladie à corps de Lewy : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Démence", "Hallucinations"],
    "Lewy",
    "Critères cardinaux (McKeith 2017) : fluctuations cognitives, hallucinations visuelles récurrentes, troubles du comportement en sommeil paradoxal, syndrome parkinsonien ; éléments d’appui : hypersensibilité aux neuroleptiques (aggravation motrice, syndrome malin), dysautonomie, chutes, hypersomnie ; DaTscan anormal ; neuroleptiques classiques contre-indiqués.",
    LEWY, saisie=vrai_faux("V Hallucinations visuelles récurrentes | Hallucinations olfactives isolées", "V Troubles du comportement en sommeil paradoxal | Narcolepsie-cataplexie", "F Neuroleptiques bien tolérés | Hypersensibilité aux neuroleptiques")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("tnc-o3-lew1", "132-04", "maladies", "Maladie à corps de Lewy : diagnostic", "multiple", 2,
    "Maladie à corps de Lewy : critères cardinaux ?",
    ["Fluctuations cognitives", "Hallucinations visuelles", "Troubles du comportement en sommeil paradoxal", "Syndrome parkinsonien"],
    ["Démence", "Parkinsonisme"],
    "Critères",
    "Critères cardinaux : fluctuations cognitives, hallucinations visuelles récurrentes bien formées, troubles du comportement en sommeil paradoxal, syndrome parkinsonien ; éléments d’appui : hypersensibilité aux neuroleptiques (aggravation motrice, syndrome malin : neuroleptiques classiques contre-indiqués), chutes, dysautonomie ; biomarqueurs : DaTscan anormal en appui.",
    LEWY, saisie=multiple("+Fluctuations cognitives", "+Hallucinations visuelles", "+Troubles du comportement en sommeil paradoxal", "+Syndrome parkinsonien", "Aphasie primaire progressive", "Paralysie faciale périphérique")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("tnc-s3-sch1", "132-02", "imagerie", "IRM : atrophie hippocampique", "unique", 2,
    "IRM des troubles neurocognitifs : score d’atrophie hippocampique ?",
    ["Score de Scheltens"],
    ["Mémoire", "IRM"],
    "Score",
    "Diagnostic des troubles neurocognitifs : entretien, examen clinique, MMSE complété par le MoCA ou le test des 5 mots dans l’évaluation cognitive initiale, bilan biologique, IRM cérébrale (atrophie hippocampique cotée par le score de Scheltens, lésions vasculaires cotées par Fazekas), bilan neuropsychologique ; profil sous-cortico-frontal dans les formes vasculaires.",
    HAS, saisie=unique("+Score de Scheltens", "Score de Fazekas", "Score NIHSS de gravité de l’AVC", "Score de Glasgow")))
C(Carte("tnc-s3-rep1", "132-07", "methodologie", "Repérage cognitif : portée", "unique", 2,
    "Test de repérage cognitif anormal : suffit-il au diagnostic ?",
    ["Non, évaluation complète nécessaire"],
    ["Mémoire", "Test"],
    "Portée",
    "Outils de repérage d’un trouble neurocognitif : MMSE, MoCA (plus sensible aux troubles dysexécutifs), test de l’horloge (planification, praxies), test des 5 mots ; ils ne suffisent pas au diagnostic, qui demande une évaluation clinique, neuropsychologique, biologique et une imagerie.",
    HAS, saisie=unique("+Non, évaluation complète nécessaire", "Oui, si MMSE inférieur à 24 sur 30", "Non, sauf si les proches confirment", "Oui, chez tout sujet de plus de 75 ans")))

# --- surapprentissage 2026-12 (S3) ---
C(Carte("tnc-ov3-b12", "132-08", "biologie", "Carence en B12 et cognition", "unique", 6,
    "Troubles cognitifs, régime végétalien, paresthésies : dosage à ajouter ?",
    ["Vitamine B12"],
    ["Cause curable", "Neuropathie associée"],
    "Régime sans produit animal",
    "Bilan biologique d’un trouble neurocognitif : TSH, NFS, ionogramme, calcémie, glycémie, albumine, fonction rénale ; vitamine B12 et folates selon le contexte (dénutrition, régime végétalien, gastrectomie, neuropathie, macrocytose) ; une carence en B12 est une cause curable.",
    HAS, saisie=unique("+Vitamine B12", "Vitamine D", "Vitamine C", "Vitamine B1")))
C(Carte("tnc-ov3-hsd1", "132-05", "maladies", "Hématome sous-dural chronique", "unique", 7,
    "Sous {AVK|AOD}, chute il y a {trois semaines|un mois|deux mois}, troubles cognitifs : diagnostic ?",
    ["Hématome sous-dural chronique"],
    ["Collection en croissant", "Scanner sans injection"],
    "Anticoagulant et chute",
    "Troubles cognitifs subaigus chez un sujet âgé anticoagulé ou alcoolique, après une chute même minime : hématome sous-dural chronique (collection extracérébrale en croissant au scanner) → cause curable (évacuation chirurgicale si symptomatique), à rechercher par l’imagerie.",
    CNEG, saisie=unique("+Hématome sous-dural chronique", "Maladie d’Alzheimer", "Syndrome confusionnel", "Hydrocéphalie à pression normale")))
C(Carte("tnc-ov3-horl1", "132-07", "signes", "Test de l’horloge", "unique", 7,
    "Horloge mal dessinée, chiffres entassés, aiguilles mal placées : fonctions explorées ?",
    ["Fonctions exécutives et visuospatiales"],
    ["Planification", "Praxies constructives"],
    "Dessin du cadran",
    "Test de l’horloge : explore les fonctions exécutives (planification) et visuospatiales ou praxiques ; MMSE = efficience cognitive globale ; test des 5 mots = mémoire épisodique (effet de l’indiçage) ; MoCA plus sensible pour les troubles légers.",
    HAS_PARC, saisie=unique("+Fonctions exécutives et visuospatiales", "Mémoire épisodique", "Langage", "Efficience cognitive globale")))
C(Carte("tnc-ov3-ach1", "132-09", "medicaments", "Iatrogénie anticholinergique", "unique", 5,
    "Alzheimer, sous {oxybutynine|solifénacine} pour incontinence : conduite ?",
    ["Arrêt des anticholinergiques"],
    ["Aggravation cognitive", "Iatrogénie"],
    "Effet atropinique",
    "Trouble neurocognitif : réduire en priorité les médicaments anticholinergiques (oxybutynine, antihistaminiques de 1re génération, tricycliques, hydroxyzine) et les benzodiazépines, qui aggravent la cognition et le risque confusionnel ; les anticholinestérasiques sont déremboursés depuis 2018.",
    HAS_PARC, saisie=unique("+Arrêt des anticholinergiques", "Ajout de donépézil", "Augmentation de dose", "Ajout de mémantine")))
C(Carte("tnc-ov3-vas1", "132-03", "maladies", "Trouble neurocognitif vasculaire", "unique", 5,
    "HTA, ralentissement, syndrome dysexécutif, aggravation par paliers : diagnostic ?",
    ["Trouble neurocognitif vasculaire"],
    ["Leucopathie et lacunes", "Signes neurologiques focaux"],
    "Évolution par à-coups",
    "Trouble neurocognitif vasculaire : terrain vasculaire, syndrome dysexécutif et ralentissement psychomoteur, troubles de la marche, évolution par paliers ; IRM : leucopathie étendue, lacunes, infarctus ; les formes mixtes avec la maladie d’Alzheimer sont fréquentes.",
    HAS, saisie=unique("+Trouble neurocognitif vasculaire", "Maladie d’Alzheimer", "Maladie à corps de Lewy", "Dégénérescence frontotemporale")))
C(Carte("tnc-ov3-leg1", "132-01", "maladies", "Trouble neurocognitif léger", "unique", 7,
    "Déclin cognitif objectivé, autonomie préservée : trouble ?",
    ["Trouble neurocognitif léger"],
    ["Activités instrumentales conservées", "Déclin modeste"],
    "Indépendance",
    "DSM-5 : trouble neurocognitif léger = déclin cognitif modeste objectivé par rapport au niveau antérieur, sans perte d’autonomie dans les activités de la vie quotidienne ; majeur (ex-démence) = déclin significatif retentissant sur l’autonomie ; éliminer une confusion ou une dépression.",
    DSM, saisie=unique("+Trouble neurocognitif léger", "Trouble neurocognitif majeur", "Vieillissement normal", "Syndrome confusionnel")))
C(Carte("tnc-ov3-irm1", "132-15", "imagerie", "Atrophie hippocampique", "unique", 7,
    "Trouble neurocognitif, IRM : atrophie hippocampique bilatérale. Orientation ?",
    ["Maladie d’Alzheimer"],
    ["Score de Scheltens", "Amnésie hippocampique"],
    "Lobes temporaux internes",
    "IRM d’un trouble neurocognitif : d’abord éliminer une cause curable (tumeur, hématome, hydrocéphalie) ; atrophie hippocampique bilatérale (score de Scheltens) → maladie d’Alzheimer ; leucopathie et lacunes → origine vasculaire ; atrophie frontale ou temporale antérieure → dégénérescence lobaire frontotemporale.",
    HAS, saisie=unique("+Maladie d’Alzheimer", "Trouble neurocognitif vasculaire", "Dégénérescence frontotemporale", "Hydrocéphalie à pression normale")))
C(Carte("tnc-ov3-hyp1", "132-09", "prises-en-charge", "Corriger l’hypoacousie", "unique", 5,
    "Alzheimer léger, n’entend plus bien : mesure utile ?",
    ["Correction d’une hypoacousie"],
    ["Appareillage auditif", "Stimulation sensorielle"],
    "Facteur aggravant modifiable",
    "Prise en charge médicale d’un trouble neurocognitif : corriger les déficits sensoriels (appareillage auditif, lunettes), arrêter les médicaments anticholinergiques, traiter les facteurs de risque vasculaire et la dépression, demander l’ALD, éviter les benzodiazépines ; pas de restriction hydrique.",
    HAS_PARC, saisie=unique("+Correction d’une hypoacousie", "Donépézil remboursé", "Benzodiazépine au coucher", "Restriction hydrique")))

# --- questions nouvelles v69 ---
C(Carte("v69-132-01", "132-10", "sante-publique", "Aidant salarié", "unique", 4,
    "Fille salariée qui aide son père dément : quel congé demander ?",
    ["Congé de proche aidant"],
    ["Allocation journalière", "Emploi conservé"],
    "Trois mois renouvelables",
    "Ce congé, de 3 mois renouvelables dans la limite d’un an, est indemnisé par une allocation journalière et protège l’emploi.",
    ("HAS · Guide parcours de soins des patients présentant un trouble neurocognitif (2018)", "https://www.has-sante.fr"), saisie=unique("+Congé de proche aidant", "Congé parental", "Congé de formation", "Congé sabbatique")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-132-01", "132-01", "seuils", "Troubles neurocognitifs", "unique", 5,
    "Trouble neurocognitif léger : que dire de l’autonomie ?",
    ["Conservée"],
    ["IADL normales", "Efforts compensatoires"],
    "Repère",
    "Le déclin est objectivé mais les activités quotidiennes restent assurées, parfois avec compensation.",
    ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Conservée", "Perdue", "Nulle pour la toilette", "Variable selon l’heure")))
C(Carte("v70-132-02", "132-01", "sante-publique", "Troubles neurocognitifs", "unique", 5,
    "Trouble neurocognitif léger : taux d’évolution annuelle vers une démence ?",
    ["10 à 15 %"],
    ["Suivi rapproché", "Consultation mémoire"],
    "Proportion",
    "En consultation spécialisée, environ 10 à 15 % des MCI évoluent chaque année vers un trouble majeur.",
    ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+10 à 15 %", "0,1 %", "50 %", "90 %")))
C(Carte("v70-132-03", "132-03", "signes", "Démence vasculaire", "unique", 5,
    "Rires et pleurs spasmodiques, marche à petits pas, HTA : quel syndrome ?",
    ["Pseudobulbaire"],
    ["Lacunes multiples", "Dysarthrie"],
    "Sémiologie",
    "L’état lacunaire donne syndrome pseudobulbaire, marche à petits pas et troubles sphinctériens.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Pseudobulbaire", "Bulbaire", "Cérébelleux", "Parkinsonien pur")))
C(Carte("v70-132-04", "132-05", "maladies", "Troubles neurocognitifs", "unique", 5,
    "Triade marche magnétique, incontinence urinaire, trouble cognitif : quel examen thérapeutique ?",
    ["Ponction lombaire soustractive"],
    ["Hydrocéphalie", "Test d’amélioration de la marche"],
    "Exploration",
    "L’amélioration de la marche après soustraction de LCS prédit l’efficacité de la dérivation.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Ponction lombaire soustractive", "EEG", "Biopsie temporale", "TEP")))
C(Carte("v70-132-05", "132-05", "maladies", "Troubles neurocognitifs", "unique", 5,
    "Désinhibition, gloutonnerie, apathie à 55 ans, mémoire correcte : diagnostic ?",
    ["Démence frontotemporale"],
    ["Atrophie antérieure", "Perte d’empathie"],
    "Repère",
    "La DFT comportementale débute par désinhibition, apathie, stéréotypies et hyperoralité.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Démence frontotemporale", "Hydrocéphalie", "Corps de Lewy", "Vasculaire")))
C(Carte("v70-132-06", "132-05", "etiologies", "Troubles neurocognitifs", "unique", 5,
    "Démence potentiellement curable d’origine infectieuse à dépister par le sang ?",
    ["Neurosyphilis"],
    ["TPHA-VDRL", "Pénicilline G IV"],
    "Étiologie",
    "Sérologies syphilis et VIH selon contexte : causes traitables de troubles cognitifs.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Neurosyphilis", "Prion", "Leucoencéphalopathie", "Rougeole")))
C(Carte("v70-132-07", "132-07", "scores", "Troubles neurocognitifs", "unique", 4,
    "MMSE à 8/30 : stade de sévérité du trouble neurocognitif ?",
    ["Sévère"],
    ["Moins de 10", "Dépendance"],
    "Évaluation",
    "Léger ≥ 20 ; modéré 10-19 ; sévère < 10.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Sévère", "Très léger", "Léger", "Modéré")))
C(Carte("v70-132-08", "132-08", "biologie", "Troubles neurocognitifs", "unique", 5,
    "Alzheimer : que devient la bêta-amyloïde 42 du LCS ?",
    ["Elle diminue"],
    ["Tau en sens inverse", "Piégée dans les plaques"],
    "Biologie",
    "Aβ42 basse, tau et phospho-tau élevées : signature biologique, réservée aux cas atypiques ou jeunes.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Elle diminue", "Elle augmente", "Elle ne change pas", "Elle disparaît la nuit")))
C(Carte("v70-132-09", "132-10", "scores", "Aide aux aidants", "unique", 5,
    "Échelle qui mesure le fardeau de l’aidant ?",
    ["Zarit"],
    ["Épuisement", "Conjoint"],
    "Évaluation",
    "L’échelle de Zarit cote le fardeau ; NPI les troubles du comportement.",
    ("HAS · Guide parcours de soins des patients présentant un trouble neurocognitif (2018)", "https://www.has-sante.fr"), saisie=unique("+Zarit", "NPI", "Tinetti", "Norton")))
C(Carte("v70-132-10", "132-10", "sante-publique", "Aide aux aidants", "unique", 5,
    "Alzheimer débutant à domicile : équipe qui fait 12 à 15 séances ?",
    ["ESA"],
    ["Réhabilitation", "Sur prescription"],
    "Santé publique",
    "L’ESA intervient au stade léger à modéré : ergothérapeute, psychomotricien, assistants de soins.",
    ("HAS · Guide parcours de soins des patients présentant un trouble neurocognitif (2018)", "https://www.has-sante.fr"), saisie=unique("+ESA", "SAMU", "HAD", "CSAPA")))
C(Carte("v70-132-11", "132-10", "sante-publique", "Aide aux aidants", "unique", 5,
    "Allocation finançant l’aide à domicile après 60 ans ?",
    ["APA"],
    ["GIR 1 à 4", "Département"],
    "Santé publique",
    "L’APA est versée par le département selon le GIR et les ressources ; non récupérable sur succession.",
    ("HAS · Guide parcours de soins des patients présentant un trouble neurocognitif (2018)", "https://www.has-sante.fr"), saisie=unique("+APA", "AAH", "RSA", "PCH enfant")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-132-12", "132-03", "mecanismes", "Trouble neurocognitif vasculaire", "unique", 7,
    "AVC à 45 ans, migraines avec aura, leucopathie temporale : quel gène ?",
    ["NOTCH3"],
    ["Transmission dominante", "Petits vaisseaux"],
    "Génétique",
    "CADASIL : lacunes répétées puis démence, sans HTA.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+NOTCH3", "APOE", "PSEN1", "HTT")))
C(Carte("v70-132-13", "132-07", "scores", "Repérage cognitif", "unique", 4,
    "Citer un maximum d’animaux en une minute : que teste-t-on ?",
    ["Fluence verbale"],
    ["Fonctions exécutives", "Mots et catégories"],
    "Évaluation",
    "Moins de 15 animaux par minute est suspect ; test rapide au cabinet.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Fluence verbale", "Mémoire immédiate", "Praxies", "Calcul")))
C(Carte("v70-132-14", "132-08", "biologie", "Alzheimer", "unique", 6,
    "LCR de la maladie d’Alzheimer : comment varient tau et phospho-tau ?",
    ["Elles augmentent"],
    ["Amyloïde bêta 42", "Mort neuronale"],
    "Biologie",
    "Profil typique : Aβ42 basse, tau et phospho-tau hautes.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Elles augmentent", "Elles diminuent", "Elles restent normales", "Elles disparaissent")))
C(Carte("v70-132-15", "132-10", "sante-publique", "Aide aux aidants", "unique", 5,
    "Congé de proche aidant : durée maximale sur toute une carrière ?",
    ["1 an"],
    ["Salarié", "Allocation journalière"],
    "Repère",
    "3 mois renouvelables, dans la limite d’un an sur la carrière.",
    ("HAS · Guide parcours de soins des patients présentant un trouble neurocognitif (2018)", "https://www.has-sante.fr"), saisie=unique("+1 an", "1 mois", "3 mois", "5 ans")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-132-16", "132-01", "maladies", "Trouble neurocognitif", "unique", 6,
    "DSM-5 : combien de domaines cognitifs atteints faut-il au minimum ?",
    ["1"],
    ["Déclin par rapport à avant", "Six domaines explorés"],
    "Nombre",
    "La mémoire n’est plus obligatoire.",
    ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+1", "2", "4", "6")))
C(Carte("v70-132-17", "132-02", "biologie", "Maladie d’Alzheimer", "unique", 7,
    "LCR : quel rapport de peptides est abaissé dans l’Alzheimer ?",
    ["Aβ42/Aβ40"],
    ["Amyloïde", "Tau phosphorylée augmentée"],
    "Biologie",
    "Il corrige les variations individuelles de production.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Aβ42/Aβ40", "Kappa/lambda", "CD4/CD8", "Albumine/globuline")))
C(Carte("v70-132-18", "132-02", "mecanismes", "Maladie d’Alzheimer", "unique", 6,
    "Dégénérescence neurofibrillaire : quelle protéine ?",
    ["Tau"],
    ["Intracellulaire", "Hyperphosphorylée"],
    "Biologie",
    "Les plaques séniles sont faites de bêta-amyloïde.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Tau", "Alpha-synucléine", "TDP-43", "Prion")))
C(Carte("v70-132-19", "132-03", "medicaments", "Trouble neurocognitif vasculaire", "unique", 6,
    "Démence vasculaire : quel traitement ralentit le mieux l’évolution ?",
    ["Antihypertenseur"],
    ["Contrôle des facteurs de risque", "Prévention des AVC"],
    "Repère",
    "Aucun médicament symptomatique n’a l’AMM.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Antihypertenseur", "Donépézil", "Mémantine", "Vitamine E")))
C(Carte("v70-132-20", "132-05", "maladies", "Diagnostic différentiel de l’Alzheimer", "unique", 8,
    "Perte progressive du sens des mots, langage fluent : quelle maladie ?",
    ["Démence sémantique"],
    ["Atrophie temporale antérieure", "Gauche surtout"],
    "Diagnostic",
    "« Qu’est-ce qu’un citron ? » demande le patient.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Démence sémantique", "Maladie de Parkinson", "Ictus amnésique", "Confusion")))
C(Carte("v70-132-21", "132-06", "etiologies", "Trouble neurocognitif", "unique", 6,
    "Quel trouble du sommeil accompagne souvent la maladie à corps de Lewy ?",
    ["Rêves agités"],
    ["Sommeil paradoxal", "Signe précoce"],
    "Étiologie",
    "Il peut précéder la démence de plus de dix ans.",
    ("Consensus DLB 2017 · McKeith", "https://doi.org/10.1212/WNL.0000000000004058"), saisie=unique("+Rêves agités", "Cauchemars isolés", "Hypersomnie idiopathique", "Somnambulisme")))
C(Carte("v70-132-22", "132-07", "signes", "Repérage cognitif", "unique", 6,
    "Quel outil de repérage cognitif dure quelques minutes en médecine générale ?",
    ["Codex"],
    ["Horloge et trois mots", "Orientation"],
    "Sémiologie",
    "Il précède un MMSE si anormal.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Codex", "PANSS", "WAIS complète", "MADRS")))
C(Carte("v70-132-23", "132-08", "imagerie", "Trouble neurocognitif", "unique", 6,
    "Bilan de démence : quelle recherche si comportement à risque ?",
    ["Sérologie VIH"],
    ["Orienté par le contexte", "Syphilis également"],
    "Exploration",
    "HAS : non systématique.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Sérologie VIH", "Groupe sanguin", "Test à la sueur", "Myélogramme")))
C(Carte("v70-132-24", "132-10", "sante-publique", "Accompagnement du trouble neurocognitif", "unique", 6,
    "Alzheimer désorienté et agité : quelle unité d’hospitalisation courte ?",
    ["UCC"],
    ["Troubles du comportement", "En soins de suite"],
    "Santé publique",
    "Unité cognitivo-comportementale.",
    ("HAS · Guide parcours de soins des patients présentant un trouble neurocognitif (2018)", "https://www.has-sante.fr"), saisie=unique("+UCC", "UNV", "USIC", "UHCD")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-132-25", "132-10", "methodologie", "Maladie d’Alzheimer", "unique", 7,
    "Patient Alzheimer qui sort et se perd : quel dispositif respecte la liberté d’aller et venir ?",
    ["Géolocalisation avec accord"],
    ["Avis de l’entourage", "Réévaluée"],
    "Méthode",
    "Privilégier un environnement sécurisé et l’activité.",
    ("HAS · Guide parcours de soins des patients présentant un trouble neurocognitif (2018)", "https://www.has-sante.fr"), saisie=unique("+Géolocalisation avec accord", "Porte verrouillée à clé", "Contention au fauteuil", "Sédation")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-132-26", "132-05", "complications", "Démences", "unique", 7,
    "Plainte cognitive : quel appareil respiratoire nocturne peut l’améliorer ?",
    ["Pression positive continue"],
    ["Ronflements, somnolence", "Apnées du sommeil"],
    "Complication",
    "Cause réversible à dépister.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Pression positive continue", "Concentrateur d’oxygène à domicile", "Aérosols", "Cough assist")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-132-27", "132-01", "maladies", "Trouble neurocognitif", "unique", 7,
    "DSM-5 : combien de degrés de sévérité dans le trouble neurocognitif majeur ?",
    ["3"],
    ["Léger, modéré, sévère", "Selon l’autonomie"],
    "Nombre",
    "Activités instrumentales puis de base.",
    ("American Psychiatric Association · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+3", "2", "5", "7")))
C(Carte("v70-132-28", "132-02", "signes", "Maladie d’Alzheimer", "unique", 7,
    "Maladie d’Alzheimer : qui annonce le diagnostic ?",
    ["Médecin spécialiste"],
    ["Consultation mémoire", "Accompagnant présent si accord"],
    "Acteur",
    "Après réunion pluridisciplinaire.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Médecin spécialiste", "Neuropsychologue", "Orthophoniste", "Infirmière")))
C(Carte("v70-132-29", "132-03", "signes", "Démence vasculaire", "unique", 7,
    "Leucoaraïose : à quel examen la voit-on mieux ?",
    ["IRM FLAIR"],
    ["Substance blanche", "Hypersignaux périventriculaires"],
    "Exploration",
    "Score de Fazekas.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+IRM FLAIR", "Scanner osseux", "Échographie", "EEG")))
C(Carte("v70-132-30", "132-05", "imagerie", "Trouble neurocognitif", "unique", 7,
    "DaTSCAN : quel diagnostic aide-t-il à affirmer ?",
    ["Corps de Lewy"],
    ["Transporteur de la dopamine", "Fixation striatale basse"],
    "Imagerie",
    "Normal dans l’Alzheimer.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Corps de Lewy", "Creutzfeldt-Jakob", "Démence vasculaire", "Hydrocéphalie")))
C(Carte("v70-132-31", "132-06", "signes", "Troubles neurocognitifs", "unique", 7,
    "Trouble neurocognitif vasculaire : quelle évolution typique ?",
    ["Par paliers"],
    ["Chaque accident aggrave", "Signes focaux"],
    "Sémiologie",
    "Leucopathie : parfois progressive.",
    ("Consensus DLB 2017 · McKeith", "https://doi.org/10.1212/WNL.0000000000004058"), saisie=unique("+Par paliers", "Linéaire et lente", "Régressive", "Cyclique")))
C(Carte("v70-132-32", "132-06", "signes", "Troubles neurocognitifs", "unique", 7,
    "Démence débutant par une désinhibition avant 65 ans : laquelle ?",
    ["Fronto-temporale"],
    ["Gloutonnerie sucrée", "Mémoire préservée au début"],
    "Sémiologie",
    "Atrophie frontale à l’IRM.",
    ("Consensus DLB 2017 · McKeith", "https://doi.org/10.1212/WNL.0000000000004058"), saisie=unique("+Fronto-temporale", "Alzheimer typique", "Corps de Lewy", "Vasculaire")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-132-33", "132-13", "mecanismes", "Alzheimer", "unique", 7,
    "Quel gène de susceptibilité augmente le risque d’Alzheimer ?",
    ["APOE4"],
    ["Ne pas doser en soin courant", "Forme sporadique"],
    "Génétique",
    "APP, PSEN : formes monogéniques.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+APOE4", "FMR1", "LRRK2", "SOD1")))
C(Carte("v70-132-34", "132-14", "complications", "Démences", "unique", 7,
    "Dégénérescence frontotemporale : quelle maladie neuromusculaire associée ?",
    ["SLA"],
    ["Expansion C9orf72", "Fasciculations"],
    "Complication",
    "10 à 15 % des cas.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+SLA", "Myasthénie", "Steinert", "Duchenne")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-132-35", "132-07", "prises-en-charge", "Trouble neurocognitif", "unique", 7,
    "Repérage cognitif : quel biais sensoriel vérifier d’abord ?",
    ["Surdité ou mauvaise vue"],
    ["Appareils portés pendant le test", "Score faussé"],
    "Prise en charge",
    "La dépression fausse aussi le score.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Surdité ou mauvaise vue", "Crampe", "Perte du goût", "Paresthésies")))
C(Carte("v70-132-36", "132-08", "biologie", "Trouble neurocognitif", "unique", 7,
    "Bilan de trouble cognitif : quel ion écarter comme cause de ralentissement ?",
    ["Calcium"],
    ["Hyperparathyroïdie", "Corrigé par l’albumine"],
    "Exploration",
    "NFS, CRP, natrémie, glycémie aussi.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Calcium", "Chlore", "Magnésium intracellulaire", "Phosphore osseux")))
C(Carte("v71-132-01", "132-14", "signes", "Démence du front", "unique", 7,
    "Quelles fonctions baissent en premier dans une dégénérescence frontotemporale ?",
    ["Exécutives"],
    ["Planifier, inhiber", "Mémoire préservée"],
    "Fonctions",
    "Dans la maladie d’Alzheimer, la mémoire épisodique cède d’abord.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Exécutives", "Mnésiques", "Visuelles", "Gestuelles")))
C(Carte("v71-132-02", "132-14", "imagerie", "IRM du front", "unique", 6,
    "Où l’IRM montre-t-elle la perte de volume dans une DLFT ?",
    ["Frontale et temporale antérieure"],
    ["En lame de couteau", "Asymétrique"],
    "Région",
    "L’atrophie hippocampique isolée oriente plutôt vers la maladie d’Alzheimer.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Frontale et temporale antérieure", "Occipitale", "Pariétale postérieure", "Cérébelleuse")))
C(Carte("v71-132-03", "132-14", "maladies", "Motoneurone et comportement", "unique", 7,
    "Quelle maladie du motoneurone accompagne certaines démences frontales ?",
    ["SLA"],
    ["Fasciculations", "Gène C9orf72"],
    "Maladie",
    "Fonte musculaire et fausses routes chez un patient désinhibé : électromyogramme.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+SLA", "Myasthénie", "SEP", "Guillain-Barré")))
C(Carte("v71-132-04", "132-06", "signes", "Déclin en marches", "unique", 4,
    "Quelle allure prend le déclin d’une démence vasculaire ?",
    ["Par paliers"],
    ["Suit les AVC", "HTA"],
    "Allure",
    "L’Alzheimer progresse sans à-coups, les corps de Lewy fluctuent.",
    ("Consensus DLB 2017 · McKeith", "https://doi.org/10.1212/WNL.0000000000004058"), saisie=unique("+Par paliers", "Lent et régulier", "Fluctuant dans la journée", "Rapide en trois semaines")))
C(Carte("v71-132-05", "132-06", "maladies", "Désinhibition précoce", "unique", 5,
    "Quelle démence change le caractère avant la mémoire ?",
    ["Fronto-temporale"],
    ["Avant 65 ans", "Apathie, gloutonnerie"],
    "Démence",
    "Une cause génétique est fréquente : C9orf72, tau, progranuline.",
    ("Consensus DLB 2017 · McKeith", "https://doi.org/10.1212/WNL.0000000000004058"), saisie=unique("+Fronto-temporale", "Alzheimer", "Vasculaire", "À corps de Lewy")))
C(Carte("v71-132-06", "132-14", "maladies", "Motoneurone et front", "unique", 6,
    "Quelle maladie neuromusculaire s’associe à la démence frontotemporale ?",
    ["Sclérose latérale amyotrophique"],
    ["Fasciculations", "Gène C9orf72"],
    "Maladie",
    "Environ un patient sur dix à quinze développe les deux.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Sclérose latérale amyotrophique", "Myasthénie", "Dystrophie de Duchenne", "Polyradiculonévrite")))
C(Carte("v71-132-07", "132-14", "signes", "Fonctions de chef", "unique", 4,
    "Quelles fonctions souffrent d’abord dans la dégénérescence frontotemporale ?",
    ["Fonctions exécutives"],
    ["BREF", "Orientation longtemps gardée"],
    "Fonctions",
    "Comportement et planification changent avant la mémoire.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Fonctions exécutives", "Fonctions visuospatiales", "Mémoire épisodique", "Praxies")))
C(Carte("v71-132-08", "132-06", "signes", "Nuits du parkinsonien", "unique", 5,
    "Trouble du comportement en sommeil paradoxal : que décrit le conjoint ?",
    ["Rêves agités"],
    ["Coups et cris endormi", "Précède parfois la maladie de Lewy"],
    "Plainte",
    "Le tonus musculaire persiste pendant que le patient rêve.",
    ("Consensus DLB 2017 · McKeith", "https://doi.org/10.1212/WNL.0000000000004058"), saisie=unique("+Rêves agités", "Ronflements", "Réveils à 3 heures", "Impatiences des jambes")))
C(Carte("v71-132-09", "132-03", "imagerie", "Taches blanches et trous", "unique", 5,
    "Cerveau d’un hypertendu qui ralentit : que montre l’IRM ?",
    ["Leucopathie et lacunes"],
    ["FLAIR", "Petits vaisseaux"],
    "Image",
    "Un âgé sans trouble peut avoir la même image.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Leucopathie et lacunes", "Atrophie hippocampique isolée", "Hydrocéphalie", "Méningiome")))
C(Carte("v71-132-10", "132-03", "signes", "Rit et pleure sans raison", "unique", 6,
    "Voix nasonnée, fausses routes et rires incontrôlés : quel syndrome ?",
    ["Syndrome pseudobulbaire"],
    ["Lacunes multiples", "Réflexe massétérin vif"],
    "Syndrome",
    "Les larmes ne traduisent pas forcément une tristesse.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Syndrome pseudobulbaire", "Syndrome parkinsonien", "Syndrome cérébelleux", "Syndrome frontal")))
C(Carte("v71-132-11", "132-03", "medicaments", "Freiner la maladie des petits vaisseaux", "unique", 4,
    "Quel traitement protège le mieux contre une nouvelle lacune cérébrale ?",
    ["Antihypertenseur"],
    ["Moins de 130/80", "Mesure à domicile"],
    "Traitement",
    "Le bénéfice cognitif est modeste, mais réel.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Antihypertenseur", "Anticoagulant", "Neuroleptique", "Vitamine E")))
C(Carte("v71-132-12", "132-14", "maladies", "Changement de caractère", "unique", 4,
    "Quelle démence débute par la perte des convenances avant 65 ans ?",
    ["Dégénérescence frontotemporale"],
    ["Gloutonnerie", "Mémoire longtemps correcte"],
    "Maladie",
    "La famille consulte souvent d’abord un psychiatre.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Dégénérescence frontotemporale", "Maladie d’Alzheimer", "Maladie à corps de Lewy", "Démence vasculaire")))
C(Carte("v71-132-13", "132-14", "mecanismes", "Muscles et comportement", "unique", 6,
    "Quelle maladie motrice partage un gène avec la démence frontotemporale ?",
    ["Sclérose latérale amyotrophique"],
    ["C9orf72", "Fasciculations"],
    "Maladie",
    "On cherche une amyotrophie à chaque consultation.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Sclérose latérale amyotrophique", "Myasthénie", "Maladie de Charcot-Marie-Tooth", "Dystrophie de Becker")))
C(Carte("v71-132-14", "132-15", "imagerie", "Pourquoi une image", "unique", 3,
    "Pourquoi demander une IRM à toute personne qui perd la mémoire ?",
    ["Éliminer une cause curable"],
    ["Hématome ou tumeur", "Hydrocéphalie"],
    "But",
    "L’IRM cherche aussi des indices positifs de la maladie.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Éliminer une cause curable", "Mesurer l’intelligence", "Fixer la date du décès", "Choisir un antidépresseur")))
C(Carte("v71-132-15", "132-15", "imagerie", "Hippocampes petits", "unique", 4,
    "Petits hippocampes et oublis des faits récents : quelle maladie ?",
    ["Maladie d’Alzheimer"],
    ["Score de Scheltens", "Mémoire épisodique"],
    "Maladie",
    "Un volume normal n’écarte pas une forme débutante.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Maladie d’Alzheimer", "Maladie de Parkinson", "Maladie de Pick", "Hydrocéphalie")))
C(Carte("v71-132-16", "132-03", "maladies", "Paliers successifs", "unique", 4,
    "Quelle démence s’aggrave par paliers après de petits AVC ?",
    ["Trouble neurocognitif vasculaire"],
    ["HTA ancienne", "Syndrome dysexécutif"],
    "Diagnostic",
    "Contrôler la tension freine l’évolution.",
    ("HAS · Maladie d’Alzheimer et maladies apparentées : diagnostic et prise en charge (2011)", "https://www.has-sante.fr"), saisie=unique("+Trouble neurocognitif vasculaire", "Maladie à corps de Lewy", "Maladie d’Alzheimer", "Dégénérescence frontotemporale")))
