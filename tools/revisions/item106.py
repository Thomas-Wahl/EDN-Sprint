"""Item 106 · Maladie de Parkinson."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr")
HAS = ("HAS 2016 · Guide du parcours de soins maladie de Parkinson", "https://www.has-sante.fr")
MDS = ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424")
ANSM = ("ANSM · Médicaments et syndromes parkinsoniens", "https://ansm.sante.fr")

LOT = Lot(items=[106], theme={106: "neuro"}, icone={106: "brain"}, etiquette={106: "Parkinson"})
C = LOT.cartes.append

C(Carte("pk-debut", "106-01", "signes", "Symptômes inauguraux", "multi", 1,
    "Symptômes pouvant révéler une maladie de Parkinson ?",
    ["Tremblement de repos unilatéral, maladresse, épaule douloureuse"],
    ["Asymétrie", "Signes non moteurs précoces"],
    "Unilatéral",
    "Début typique vers 60 ans, unilatéral : tremblement de repos d’un membre supérieur (2/3 des cas), maladresse ou lenteur d’une main, micrographie, épaule douloureuse et raide (fausse piste rhumatologique), voix plus faible. Des signes non moteurs peuvent précéder de plusieurs années : hyposmie, constipation, trouble du comportement en sommeil paradoxal, dépression.",
    CEN, saisie=multiple("+Tremblement de repos d’une main", "+Micrographie", "Épaule douloureuse traumatique", "+Trouble du comportement en sommeil paradoxal",
                         "Chutes dès la première année", "Syndrome cérébelleux")))
C(Carte("pk-premoteur", "106-01", "signes", "Signes prémoteurs", "multi", 2,
    "Signes non moteurs précédant les troubles moteurs ?",
    ["Hyposmie, constipation, TCSP, dépression"],
    ["Phase prodromale", "Plusieurs années avant"],
    "Atteinte olfactive",
    "Phase prodromale : hyposmie, constipation, trouble du comportement en sommeil paradoxal (le patient vit ses rêves, gestes violents nocturnes), dépression ou anxiété, fatigue. Ils précèdent les signes moteurs de plusieurs années et reflètent l’extension des lésions hors de la substance noire.",
    CEN, saisie=multiple("+Hyposmie", "+Constipation chronique", "+Gestes violents pendant les rêves", "Hypersialorrhée initiale isolée", "Céphalées matinales")))
C(Carte("pk-triade", "106-02", "signes", "Triade parkinsonienne", "match", 1,
    "Associe chaque signe parkinsonien à sa description.",
    ["Tremblement de repos, akinésie, rigidité plastique"],
    ["Asymétrie", "Roue dentée"],
    "Signe",
    "Tremblement de repos : lent (4 à 6 Hz), disparaissant au mouvement volontaire, aggravé par le calcul mental et l’émotion, émiettement des doigts. Akinésie : rareté et lenteur des mouvements, amimie, micrographie, marche à petits pas, perte du ballant d’un bras. Hypertonie plastique : en tuyau de plomb, cède par à-coups (roue dentée), sensibilisée par la manœuvre de Froment.",
    CEN, saisie=appariement(("Tremblement de repos", "Disparaît au mouvement volontaire"), ("Akinésie", "Micrographie et amimie"),
                            ("Rigidité plastique", "Phénomène de roue dentée"))))
C(Carte("pk-tremblement", "106-02", "maladies", "Tremblement parkinsonien ou essentiel ?", "sort", 1,
    "Range chaque trait : tremblement parkinsonien ou essentiel ?",
    ["Parkinson : repos, asymétrique ; essentiel : postural, familial"],
    ["Alcool", "Tête et voix"],
    "Repos ou attitude",
    "Tremblement parkinsonien : de repos, lent, asymétrique, disparaissant au mouvement, avec akinésie et rigidité. Tremblement essentiel : postural et d’action, bilatéral, souvent familial, atteinte possible de la tête et de la voix, amélioré par l’alcool, sans akinésie ni rigidité.",
    CEN, saisie=tri("Parkinsonien", "Essentiel", a=["Présent au repos", "Disparaît en saisissant un verre", "Unilatéral au début"],
                    b=["Antécédents familiaux", "Amélioré par l’alcool", "Tremblement de la tête"])))
C(Carte("pk-autres-signes", "106-02", "signes", "Signes non moteurs", "multi", 2,
    "Signes non moteurs de la maladie de Parkinson ?",
    ["Constipation, hypotension orthostatique, troubles urinaires, douleurs, sommeil"],
    ["Système nerveux autonome", "Bavage"],
    "Dysautonomie",
    "Signes non moteurs : dysautonomie (constipation, hypotension orthostatique, impériosités mictionnelles, troubles sexuels, hypersudation), hypersialorrhée, douleurs, troubles du sommeil, somnolence diurne, dépression, anxiété, apathie, fatigue.",
    CEN, saisie=multiple("+Constipation", "+Hypotension orthostatique", "Hyperthermie", "+Dépression", "Fièvre", "Diarrhée chronique")))
C(Carte("pk-diag", "106-02", "prises-en-charge", "Diagnostic de la maladie de Parkinson", "truefalse", 1,
    "Diagnostic de maladie de Parkinson : vrai ou faux ?",
    ["Clinique, réponse à la dopa, imagerie si doute"],
    ["Critères MDS", "DaTscan"],
    "Clinique",
    "Le diagnostic est clinique : syndrome parkinsonien (akinésie avec tremblement de repos ou rigidité), asymétrique, bonne réponse à la lévodopa, absence de drapeaux rouges. L’IRM cérébrale est normale et sert à éliminer une autre cause. La scintigraphie au DaTscan (dénervation dopaminergique) aide en cas de doute avec un tremblement essentiel ou un parkinsonisme médicamenteux.",
    MDS, saisie=vrai_faux("V Le diagnostic est clinique | Le diagnostic repose sur l’IRM", "V Une bonne réponse à la lévodopa est un argument | Une bonne réponse à la lévodopa écarte le diagnostic", "F L’IRM montre une atrophie caractéristique | L’IRM est habituellement normale",
                          "V Le DaTscan aide en cas de doute | Le DaTscan est inutile en cas de doute")))
C(Carte("pk-physio", "106-03", "mecanismes", "Physiopathologie", "truefalse", 2,
    "Physiopathologie de la maladie de Parkinson : vrai ou faux ?",
    ["Perte dopaminergique nigro-striée, corps de Lewy, alpha-synucléine"],
    ["Signes après 50 à 60 % de perte", "Extension progressive"],
    "Voie nigro-striée",
    "Dégénérescence des neurones dopaminergiques de la substance noire compacte (voie nigro-striée), avec inclusions d’alpha-synucléine (corps de Lewy). Les signes moteurs apparaissent quand environ 50 à 60 % des neurones sont détruits. Les lésions s’étendent du tronc cérébral et du bulbe olfactif vers le cortex, expliquant les signes non moteurs et cognitifs.",
    CEN, saisie=vrai_faux("V La voie nigro-striée est atteinte | La voie mésolimbique est la principale atteinte", "V Les corps de Lewy contiennent de l’alpha-synucléine | Les corps de Lewy contiennent de la protéine tau", "F Les signes apparaissent dès la perte des premiers neurones | Les signes apparaissent après la perte de la majorité des neurones dopaminergiques",
                          "V D’autres systèmes que la dopamine sont touchés | La dopamine est le seul système touché")))

C(Carte("pk-redflags", "106-04", "signes", "Drapeaux rouges", "match", 1,
    "Associe chaque drapeau rouge au syndrome parkinsonien atypique évoqué.",
    ["PSP, AMS, démence à corps de Lewy, dégénérescence corticobasale"],
    ["Mauvaise réponse à la dopa", "Évolution rapide"],
    "Syndrome atypique",
    "Signes contre une maladie de Parkinson : chutes précoces et paralysie verticale du regard (paralysie supranucléaire progressive), dysautonomie sévère précoce ou syndrome cérébelleux (atrophie multisystématisée), troubles cognitifs et hallucinations précoces avec fluctuations (démence à corps de Lewy), apraxie et main étrangère (dégénérescence corticobasale), syndrome pyramidal, symétrie, absence de réponse à la lévodopa.",
    MDS, saisie=appariement(("Paralysie verticale du regard et chutes précoces", "Paralysie supranucléaire progressive"),
                            ("Dysautonomie sévère et syndrome cérébelleux", "Atrophie multisystématisée"),
                            ("Hallucinations et fluctuations cognitives précoces", "Démence à corps de Lewy"),
                            ("Apraxie unilatérale", "Dégénérescence corticobasale"))))
C(Carte("pk-redflags-multi", "106-04", "signes", "Signes contre le diagnostic", "multi", 2,
    "Signes qui vont contre une maladie de Parkinson ?",
    ["Chutes précoces, syndrome cérébelleux, pyramidal, non-réponse à la dopa"],
    ["Parkinsonisme atypique", "Neuroleptiques"],
    "Test thérapeutique",
    "Vont contre le diagnostic : chutes dans les 3 premières années, syndrome cérébelleux, syndrome pyramidal, paralysie oculomotrice verticale, dysautonomie sévère précoce, démence précoce, symétrie franche dès le début, absence de réponse à la lévodopa, prise de neuroleptiques.",
    MDS, saisie=multiple("+Chutes la première année", "+Syndrome cérébelleux", "+Signe de Babinski", "Bonne réponse à la lévodopa", "Tremblement de repos asymétrique",
                         "Constipation")))

C(Carte("pk-phases", "106-05", "maladies", "Phases évolutives", "order", 2,
    "Ordonne les phases évolutives de la maladie de Parkinson.",
    ["Lune de miel, complications motrices, déclin moteur et cognitif"],
    ["Plusieurs années par phase", "Signes axiaux dopa-résistants"],
    "Lune de miel",
    "Phase de lune de miel (bonne réponse stable au traitement, 3 à 8 ans), phase des complications motrices (fluctuations, dyskinésies), phase de déclin moteur (signes axiaux peu sensibles à la dopa : chutes, enrayage, troubles de déglutition), phase de déclin cognitif et comportemental (démence, hallucinations).",
    CEN, saisie=ordre("Lune de miel", "Complications motrices", "Déclin moteur axial", "Déclin cognitif")))
C(Carte("pk-fluct", "106-05", "complications", "Complications motrices", "match", 2,
    "Associe chaque complication motrice à sa description.",
    ["Fin de dose, on-off, dyskinésies de milieu de dose, dystonie matinale"],
    ["Pharmacocinétique de la lévodopa", "Fractionnement"],
    "Rapport à la prise",
    "Fluctuations : akinésie de fin de dose (réapparition des signes avant la prise suivante), effet on-off (passages brutaux et imprévisibles), dystonie douloureuse du petit matin (période off). Dyskinésies : mouvements involontaires choréiques au pic de dose (milieu de dose) ou biphasiques (début et fin de dose).",
    CEN, saisie=appariement(("Akinésie de fin de dose", "Raideur avant la prise suivante"), ("Dyskinésies de milieu de dose", "Mouvements choréiques au pic"),
                            ("Dystonie du petit matin", "Crampe douloureuse du pied au réveil"), ("Effet on-off", "Passages brutaux imprévisibles"))))
C(Carte("pk-axial", "106-06", "complications", "Déclin moteur", "multi", 2,
    "Manifestations de la phase de déclin moteur ?",
    ["Enrayage cinétique, chutes, dysarthrie, troubles de déglutition"],
    ["Phase avancée", "Peu sensibles à la dopa"],
    "Signes axiaux",
    "Déclin moteur : signes axiaux dopa-résistants : enrayage cinétique (freezing) au démarrage ou au demi-tour, festination, instabilité posturale et chutes, dysarthrie hypophonique, troubles de déglutition (fausses routes, pneumopathies d’inhalation), troubles posturaux (camptocormie). Ils conditionnent la perte d’autonomie.",
    CEN, saisie=multiple("+Enrayage cinétique", "+Chutes", "+Troubles de déglutition", "Récupération de la marche", "Disparition du tremblement sous dopa", "Amélioration spontanée")))
C(Carte("pk-cogn", "106-07", "complications", "Déclin cognitif et comportemental", "multi", 2,
    "Manifestations cognitives et comportementales de la maladie évoluée ?",
    ["Syndrome dysexécutif, démence, hallucinations, apathie"],
    ["Médicaments favorisants", "Évolution cognitive tardive"],
    "Perceptions",
    "Troubles cognitifs : syndrome dysexécutif, puis démence chez une majorité de patients après 15 à 20 ans d’évolution. Troubles psycho-comportementaux : hallucinations visuelles et délire (favorisés par les agonistes dopaminergiques et les anticholinergiques), dépression, anxiété, apathie, troubles du contrôle des impulsions sous agonistes.",
    CEN, saisie=multiple("+Syndrome dysexécutif", "+Hallucinations visuelles", "+Apathie", "Aphasie primaire progressive", "Aphasie de Wernicke inaugurale", "Amnésie antérograde pure au début")))

C(Carte("pk-classes", "106-08", "medicaments", "Classes d’antiparkinsoniens", "match", 2,
    "Associe chaque molécule à sa classe.",
    ["Lévodopa, agoniste, IMAO-B, ICOMT, amantadine"],
    ["Inhibiteur de la dopa-décarboxylase", "Dyskinésies"],
    "Classe",
    "Lévodopa associée à un inhibiteur de la dopa-décarboxylase (bensérazide ou carbidopa). Agonistes dopaminergiques : pramipexole, ropinirole, rotigotine (patch), apomorphine (sous-cutanée). IMAO-B : rasagiline, sélégiline. ICOMT : entacapone, opicapone (prolongent l’effet de la lévodopa). Amantadine : dyskinésies. Anticholinergiques : tremblement du sujet jeune, à éviter chez le sujet âgé.",
    CEN, saisie=appariement(("Ropinirole", "Agoniste dopaminergique"), ("Rasagiline", "Inhibiteur de la MAO-B"), ("Entacapone", "Inhibiteur de la COMT"),
                            ("Amantadine", "Antidyskinétique"), ("Bensérazide", "Inhibiteur de la dopa-décarboxylase"))))
C(Carte("pk-agonistes", "106-08", "medicaments", "Effets indésirables des agonistes", "multi", 1,
    "Effets indésirables des agonistes dopaminergiques ?",
    ["Somnolence, accès de sommeil, troubles du contrôle des impulsions, hallucinations"],
    ["Conduite automobile", "Achats et paris compulsifs"],
    "Contrôle des impulsions",
    "Agonistes dopaminergiques : nausées, hypotension orthostatique, somnolence et accès de sommeil soudains (prudence au volant), troubles du contrôle des impulsions (jeu pathologique, achats compulsifs, hypersexualité, hyperphagie), hallucinations et confusion (surtout chez le sujet âgé), œdèmes des membres inférieurs. Le patient et l’entourage doivent être informés.",
    ANSM, saisie=multiple("+Accès de sommeil soudains", "+Jeu pathologique", "+Hallucinations", "Bradycardie sévère", "Hypertension sévère", "Diarrhée profuse")))
C(Carte("pk-sevrage", "106-08", "complications", "Arrêt brutal de la lévodopa", "single", 2,
    "Risque d’un arrêt brutal de la lévodopa ?",
    ["Syndrome malin"],
    ["Hyperthermie, rigidité, CPK", "Ne jamais interrompre"],
    "Proche du syndrome des neuroleptiques",
    "L’arrêt brutal des antiparkinsoniens (chirurgie, jeûne, oubli) expose à un syndrome parkinsonien aigu et à un syndrome malin (hyperthermie, rigidité, troubles de conscience, dysautonomie, élévation des CPK), proche du syndrome malin des neuroleptiques. Le traitement ne doit pas être interrompu : sonde gastrique ou apomorphine si la voie orale est impossible.",
    ANSM, saisie=unique("+Syndrome malin", "Syndrome sérotoninergique", "Hypoglycémie", "Crise d’épilepsie isolée")))
C(Carte("pk-nonmed", "106-09", "prises-en-charge", "Traitements non médicamenteux", "match", 1,
    "Associe chaque intervenant à son rôle dans la maladie de Parkinson.",
    ["Kinésithérapeute, orthophoniste, ergothérapeute"],
    ["Prévention des chutes", "Déglutition"],
    "Rôle",
    "Kinésithérapie dès le début et tout au long de la maladie (marche, équilibre, posture, prévention des chutes, entretien articulaire), activité physique adaptée régulière, orthophonie (dysarthrie, déglutition), ergothérapie (adaptation du domicile), éducation thérapeutique, soutien psychologique et associations de patients. Stimulation cérébrale profonde et pompes en phase avancée.",
    HAS, saisie=appariement(("Kinésithérapeute", "Marche, équilibre et prévention des chutes"), ("Orthophoniste", "Voix et déglutition"),
                            ("Ergothérapeute", "Aménagement du domicile"))))
C(Carte("pk-kine", "106-09", "prises-en-charge", "Place de la kinésithérapie", "truefalse", 2,
    "Kinésithérapie dans la maladie de Parkinson : vrai ou faux ?",
    ["Dès le diagnostic, au long cours, chutes et posture"],
    ["Activité physique bénéfique", "Indications chirurgicales"],
    "Dès le début",
    "La kinésithérapie et l’activité physique sont utiles dès le diagnostic et à tous les stades : entretien de la mobilité, travail de la marche avec indices visuels ou sonores contre l’enrayage, équilibre, prévention des chutes, posture, respiration. La stimulation cérébrale profonde du noyau subthalamique se discute en cas de complications motrices sévères chez un patient sans troubles cognitifs.",
    HAS, saisie=vrai_faux("V Elle est utile dès le diagnostic | Elle est inutile au début de la maladie", "V Les indices sonores aident contre l’enrayage | Les indices sonores aggravent l’enrayage", "F Elle est réservée aux stades avancés | Elle est indiquée à tous les stades",
                          "V La stimulation cérébrale profonde exige une bonne cognition | La stimulation cérébrale profonde est indiquée en cas de démence")))
C(Carte("pk-init", "106-10", "medicaments", "Traitement initial", "match", 2,
    "Associe chaque patient au traitement initial le plus adapté.",
    ["Jeune : agoniste ou IMAO-B ; âgé : lévodopa"],
    ["Gêne fonctionnelle", "Risque de complications motrices"],
    "Âge et cognition",
    "Le traitement débute quand les symptômes gênent. Patient jeune (avant 65-70 ans) : agoniste dopaminergique ou IMAO-B pour retarder les complications motrices de la lévodopa, ou lévodopa à dose minimale si gêne importante. Patient âgé ou avec troubles cognitifs : lévodopa d’emblée (agonistes mal tolérés : confusion, hallucinations). Gêne minime : IMAO-B.",
    CEN, saisie=appariement(("Patient de 55 ans, gêne modérée", "Agoniste dopaminergique"), ("Patient de 78 ans avec troubles cognitifs", "Lévodopa"),
                            ("Gêne minime", "IMAO-B"))))
C(Carte("pk-iatro", "106-11", "medicaments", "Médicaments parkinsonisants", "multi", 1,
    "Médicaments pouvant induire un syndrome parkinsonien ?",
    ["Neuroleptiques, métoclopramide, flunarizine, valproate, lithium"],
    ["Antiémétiques et antivertigineux", "Symétrique, réversible"],
    "Neuroleptiques cachés",
    "Syndromes parkinsoniens iatrogènes : antipsychotiques (neuroleptiques), neuroleptiques cachés (métoclopramide, métopimazine, alimémazine, prochlorpérazine), antivertigineux (flunarizine, cinnarizine), tétrabénazine, valproate, lithium. Le tableau est souvent symétrique, peu tremblant, et régresse en quelques mois après l’arrêt.",
    ANSM, saisie=multiple("+Halopéridol", "+Métoclopramide", "+Flunarizine", "Lévétiracétam", "Dompéridone", "Paracétamol")))
C(Carte("pk-iatro-cat", "106-11", "medicaments", "Antiémétique et antipsychotique chez le parkinsonien", "sort", 2,
    "Range chaque médicament : utilisable ou à éviter chez un parkinsonien ?",
    ["Utilisables : dompéridone, clozapine ; à éviter : métoclopramide, halopéridol"],
    ["Ne passe pas la barrière", "Surveillance NFS"],
    "Passage cérébral",
    "Chez un parkinsonien, les neuroleptiques et le métoclopramide aggravent la maladie. Antiémétique : dompéridone (passe peu la barrière hémato-encéphalique). Antipsychotique pour hallucinations : clozapine à faible dose (surveillance NFS : agranulocytose) ou quétiapine.",
    ANSM, saisie=tri("Utilisable", "À éviter", a=["Dompéridone", "Clozapine faible dose", "Quétiapine"], b=["Métoclopramide", "Halopéridol", "Rispéridone"])))
C(Carte("pk-iatro-diag", "106-11", "maladies", "Parkinsonisme médicamenteux", "truefalse", 2,
    "Syndrome parkinsonien médicamenteux : vrai ou faux ?",
    ["Symétrique, réversible en quelques mois"],
    ["Peu de tremblement", "DaTscan normal"],
    "Symétrie",
    "Le syndrome parkinsonien médicamenteux est plutôt symétrique, avec peu de tremblement de repos, et régresse en quelques semaines à mois après l’arrêt du médicament. Le DaTscan est normal (pas de dénervation dopaminergique). Une persistance doit faire évoquer une maladie de Parkinson révélée.",
    ANSM, saisie=vrai_faux("V Il est souvent symétrique | Il est typiquement très asymétrique", "V Il régresse après arrêt du médicament | Il persiste après arrêt du médicament", "F Le DaTscan est anormal | Le DaTscan est normal", "V Il peut révéler une maladie sous-jacente | Il ne révèle pas de maladie sous-jacente")))
C(Carte("pk-video", "106-12", "signes", "Reconnaître la maladie à l’examen", "multi", 1,
    "Éléments observés orientant vers une maladie de Parkinson ?",
    ["Tremblement de repos unilatéral, amimie, perte du ballant, petits pas"],
    ["Côté prédominant", "Demi-tour décomposé"],
    "Asymétrie",
    "À l’observation : tremblement de repos unilatéral (visible mains posées sur les cuisses, augmenté par le calcul mental), amimie, rareté du clignement, voix monotone, perte du ballant d’un bras, marche à petits pas, demi-tour décomposé, lenteur aux mouvements alternatifs rapides avec décrément d’amplitude, roue dentée à la mobilisation.",
    CEN, saisie=multiple("+Tremblement de repos d’une main", "Ballant du bras conservé", "+Amimie", "+Décrément d’amplitude au tapotement des doigts", "Marche ébrieuse élargie",
                         "Tremblement d’intention")))

LOT.combos += [("Parkinson en clinique", ["pk-debut", "pk-triade", "pk-redflags", "pk-iatro", "pk-video"]),
               ("Traiter la maladie de Parkinson", ["pk-classes", "pk-init", "pk-agonistes", "pk-fluct", "pk-nonmed"])]

# --- variantes 2026-12 ---
C(Carte("pk-v-trem", "106-12", "signes", "Reconnaître une maladie de Parkinson", "single", 6,
    "Tremblement de repos unilatéral, disparaissant au mouvement, amimie ?",
    ["Maladie de Parkinson"],
    ["Émiettement", "Akinésie", "Asymétrie"],
    "Repos",
    "Éléments orientant vers une maladie de Parkinson : tremblement de repos unilatéral, disparaissant au mouvement, akinésie (amimie, micrographie, perte du ballant d’un bras), rigidité plastique avec roue dentée, asymétrie, bonne réponse à la lévodopa.",
    MDS, saisie=unique("+Maladie de Parkinson", "Tremblement essentiel", "Syndrome cérébelleux", "Hyperthyroïdie")))
C(Carte("pk-v-debut", "106-01", "signes", "Symptômes inauguraux de Parkinson", "truefalse", 6,
    "Début d’une maladie de Parkinson : vrai ou faux ?",
    ["Tremblement, maladresse, épaule, asymétrie"],
    ["Côté", "Odorat", "Membre supérieur"],
    "Inaugural",
    "Symptômes révélateurs : tremblement de repos unilatéral, maladresse ou lenteur d’un membre, épaule douloureuse (rigidité), micrographie, troubles de la marche, dépression. Signes non moteurs pouvant précéder : hyposmie, constipation, trouble du comportement en sommeil paradoxal.",
    CEN, saisie=vrai_faux("V Une épaule douloureuse peut inaugurer la maladie | Une épaule douloureuse oriente vers un autre diagnostic",
                          "V Le début est souvent asymétrique | Le début est souvent symétrique",
                          "F L’hyposmie apparaît après les signes moteurs | L’hyposmie peut précéder les signes moteurs")))
C(Carte("pk-v-psp", "106-04", "maladies", "Syndrome parkinsonien atypique", "single", 6,
    "Syndrome parkinsonien, chutes précoces, paralysie de la verticalité du regard ?",
    ["Paralysie supranucléaire"],
    ["Regard vers le bas", "Chutes en arrière", "Axial"],
    "Drapeau rouge",
    "Drapeaux rouges contre une maladie de Parkinson : chutes précoces et paralysie de la verticalité (paralysie supranucléaire progressive), dysautonomie sévère ou syndrome cérébelleux (atrophie multisystématisée), démence précoce et hallucinations (corps de Lewy), apraxie (dégénérescence corticobasale), absence de réponse à la lévodopa.",
    MDS, saisie=unique("+Paralysie supranucléaire", "Maladie de Parkinson", "Atrophie multisystématisée", "Parkinson médicamenteux")))
C(Carte("pk-w-diag1", "106-12", "signes", "Diagnostic de maladie de Parkinson", "single", 6,
    "Signe indispensable au diagnostic de syndrome parkinsonien ?",
    ["Akinésie"],
    ["Lenteur", "Décrément", "Bradykinésie"],
    "Critère obligatoire",
    "Syndrome parkinsonien (MDS) : bradykinésie (akinésie avec décrément) obligatoire, associée à un tremblement de repos et/ou une rigidité. Maladie de Parkinson : asymétrie, bonne réponse à la lévodopa, dyskinésies induites, absence de drapeaux rouges.",
    MDS, saisie=unique("+Akinésie", "Tremblement de repos", "Rigidité", "Instabilité posturale précoce")))
C(Carte("pk-w-diag2", "106-12", "signes", "Diagnostic de maladie de Parkinson", "single", 6,
    "Rigidité parkinsonienne : phénomène à l’examen ?",
    ["Roue dentée"],
    ["Mobilisation passive", "Ressauts", "Plastique"],
    "Hypertonie",
    "Rigidité parkinsonienne : hypertonie plastique, cède par à-coups (roue dentée), renforcée par la manœuvre de Froment. Spasticité pyramidale : élastique, vitesse-dépendante (≠).",
    CEN, saisie=unique("+Roue dentée", "Lame de canif", "Clonus", "Signe de Babinski bilatéral")))
C(Carte("pk-w-debut1", "106-01", "signes", "Symptômes inauguraux", "single", 6,
    "Maladie de Parkinson : trouble du sommeil prodromique ?",
    ["Trouble du comportement en sommeil paradoxal"],
    ["Rêves agis", "Années avant", "Polysomnographie"],
    "Signe prémoteur",
    "Signes prémoteurs : trouble du comportement en sommeil paradoxal, hyposmie, constipation, dépression, douleurs, pouvant précéder de plusieurs années le syndrome moteur.",
    CEN, saisie=unique("+Trouble du comportement en sommeil paradoxal", "Narcolepsie", "Somnambulisme", "Syndrome d’apnées centrales du sommeil sévère")))
C(Carte("pk-w-debut2", "106-01", "signes", "Symptômes inauguraux", "single", 6,
    "Maladie de Parkinson débutante : mode de révélation fréquent ?",
    ["Douleur de l’épaule"],
    ["Raideur", "Rhumatologue", "Unilatéral"],
    "Piège diagnostique",
    "Modes de révélation : tremblement de repos unilatéral, maladresse ou lenteur d’un membre, micrographie, douleur ou raideur d’une épaule (souvent prise pour une périarthrite), dépression, fatigue.",
    CEN, saisie=unique("+Douleur de l’épaule", "Chute précoce", "Démence", "Paralysie de la verticalité du regard")))
C(Carte("pk-w-contre1", "106-04", "signes", "Signes contre une maladie de Parkinson", "single", 6,
    "Syndrome parkinsonien et chutes dès la 1re année : diagnostic à évoquer ?",
    ["Paralysie supranucléaire progressive"],
    ["Atypique", "Regard", "Instabilité précoce"],
    "Drapeau rouge",
    "Drapeaux rouges : chutes précoces, paralysie de la verticalité du regard (paralysie supranucléaire progressive), dysautonomie sévère précoce (atrophie multisystématisée), démence précoce (maladie à corps de Lewy), symétrie, mauvaise réponse à la lévodopa.",
    MDS, saisie=unique("+Paralysie supranucléaire progressive", "Maladie de Parkinson", "Tremblement essentiel", "Hydrocéphalie chronique de l’adulte à pression normale")))
C(Carte("pk-w-contre2", "106-04", "signes", "Signes contre une maladie de Parkinson", "single", 6,
    "Syndrome parkinsonien et hypotension orthostatique sévère précoce : évoquer ?",
    ["Atrophie multisystématisée"],
    ["Dysautonomie", "Cervelet", "Atypique"],
    "Drapeau rouge",
    "Atrophie multisystématisée : syndrome parkinsonien peu dopa-sensible et/ou cérébelleux, dysautonomie sévère et précoce (hypotension orthostatique, troubles urinaires, érectiles), stridor.",
    MDS, saisie=unique("+Atrophie multisystématisée", "Maladie de Parkinson", "Maladie d’Alzheimer", "Paralysie supranucléaire progressive")))
C(Carte("pk-w-medic1", "106-11", "medicaments", "Parkinsonisme médicamenteux", "single", 6,
    "Antiémétique pouvant induire un syndrome parkinsonien ?",
    ["Métoclopramide"],
    ["Antidopaminergique", "Nausées", "Neuroleptique caché"],
    "Neuroleptique caché",
    "Médicaments induisant un syndrome parkinsonien : neuroleptiques (antipsychotiques), neuroleptiques cachés (métoclopramide, métopimazine), flunarizine, valproate, lithium. Syndrome souvent symétrique, réversible en semaines à mois.",
    ANSM, saisie=unique("+Métoclopramide", "Dompéridone", "Ondansétron", "Paracétamol à dose antalgique")))
C(Carte("pk-w-medic2", "106-11", "medicaments", "Parkinsonisme médicamenteux", "single", 6,
    "Syndrome parkinsonien sous neuroleptique : conduite ?",
    ["Arrêter ou changer le neuroleptique"],
    ["Iatrogénie", "Réversible", "Antipsychotique atypique"],
    "Conduite thérapeutique",
    "Syndrome parkinsonien iatrogène : arrêt ou réduction du médicament si possible, ou passage à un antipsychotique moins pourvoyeur (clozapine, quétiapine) ; la lévodopa est peu efficace. Régression en quelques semaines à mois.",
    ANSM, saisie=unique("+Arrêter ou changer le neuroleptique", "Ajouter de la lévodopa", "Ajouter un anticholinergique au long cours", "Doubler la dose de neuroleptique")))
C(Carte("pk-w-ttt", "106-10", "medicaments", "Traitement initial", "single", 6,
    "Parkinson débutant chez le sujet âgé : traitement de première intention ?",
    ["Lévodopa"],
    ["Dopamine", "Efficacité", "Sujet âgé"],
    "Molécule de référence",
    "Traitement initial : lévodopa (avec inhibiteur de la décarboxylase), molécule la plus efficace, privilégiée chez le sujet âgé ; agonistes dopaminergiques plutôt chez le sujet jeune (risque de troubles du contrôle des impulsions, somnolence) ; IMAO-B dans les formes légères.",
    HAS, saisie=unique("+Lévodopa", "Neuroleptique", "Anticholinergique", "Stimulation cérébrale profonde")))
C(Carte("pk-w-declin", "106-06", "complications", "Déclin moteur", "single", 6,
    "Parkinson évolué : blocage brutal de la marche au passage d’une porte ?",
    ["Enrayage cinétique"],
    ["Freezing", "Marche", "Pieds collés"],
    "Trouble axial",
    "Phase de déclin moteur : signes axiaux peu dopa-sensibles (enrayage cinétique ou freezing, troubles posturaux, chutes), dysarthrie, troubles de déglutition, fluctuations motrices et dyskinésies sous traitement.",
    CEN, saisie=unique("+Enrayage cinétique", "Akathisie", "Ataxie cérébelleuse", "Claudication intermittente artérielle")))
C(Carte("pk-w-cogn", "106-07", "complications", "Déclin cognitif", "single", 6,
    "Parkinson évolué : hallucinations visuelles. Antipsychotique autorisé ?",
    ["Clozapine"],
    ["Surveillance NFS", "Atypique", "Psychose"],
    "Seul choix sûr",
    "Phase de déclin cognitif : syndrome dysexécutif, démence, hallucinations visuelles, troubles psychotiques. Réduire d’abord les médicaments dopaminergiques ; si besoin, clozapine (surveillance de la NFS) ou quétiapine ; neuroleptiques classiques contre-indiqués.",
    HAS, saisie=unique("+Clozapine", "Halopéridol", "Rispéridone", "Loxapine intramusculaire")))
C(Carte("pk-w-signes", "106-02", "signes", "Signes cliniques", "single", 6,
    "Tremblement parkinsonien : caractéristique ?",
    ["De repos, disparaît au mouvement"],
    ["Émiettement", "Calcul mental", "Asymétrie"],
    "Type de tremblement",
    "Tremblement parkinsonien : de repos, lent (4-6 Hz), asymétrique, d’émiettement, majoré par le calcul mental et l’émotion, disparaissant lors du mouvement volontaire. Tremblement essentiel : postural et d’action, bilatéral, familial, amélioré par l’alcool.",
    CEN, saisie=unique("+De repos, disparaît au mouvement", "D’action, amélioré par l’alcool", "Postural bilatéral", "Intentionnel, majoré à l’approche de la cible")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("pk-y-cl1", "106-12", "signes", "Tremblement parkinsonien", "truefalse", 4,
    "Tremblement de repos parkinsonien : vrai ou faux ?",
    ["Vrai"],
    ["Mains", "Calcul", "Mouvement"],
    "Tremblement",
    "Tremblement de repos : visible mains posées sur les cuisses, augmenté par le calcul mental et l’émotion, disparaissant au mouvement volontaire, souvent unilatéral au début.",
    MDS, saisie=vrai_faux("V Il est augmenté par le calcul mental | Il disparaît au calcul mental",
                        "V Il disparaît au mouvement volontaire | Il apparaît surtout au mouvement volontaire",
                        "V Il est souvent unilatéral au début | Il est bilatéral et symétrique d’emblée")))
C(Carte("pk-y-cl2", "106-12", "signes", "Akinésie parkinsonienne", "multi", 5,
    "Akinésie parkinsonienne : signes à l’examen ?",
    ["Décrément d’amplitude aux mouvements rapides", "Rareté du clignement", "Voix monotone", "Demi-tour décomposé"],
    ["Visage", "Marche", "Pianotage"],
    "Akinésie",
    "Akinésie : lenteur aux mouvements alternatifs rapides avec décrément d’amplitude, amimie avec rareté du clignement, voix monotone, micrographie, marche à petits pas avec perte du ballant et demi-tour décomposé.",
    MDS, saisie=multiple("+Décrément d’amplitude aux mouvements rapides", "Clignement fréquent", "+Voix monotone", "+Demi-tour décomposé", "Signe de Babinski", "Aréflexie diffuse")))
C(Carte("pk-y-cl3", "106-12", "signes", "Rigidité parkinsonienne", "single", 5,
    "Rigidité parkinsonienne discrète : manœuvre qui la renforce ?",
    ["Manœuvre de Froment"],
    ["Controlatéral", "Poignet", "Roue dentée"],
    "Sensibilisation",
    "La rigidité plastique en roue dentée est renforcée par la manœuvre de Froment (mouvement du membre controlatéral).",
    CEN, saisie=unique("+Manœuvre de Froment", "Manœuvre de Barré", "Manœuvre de Valsalva", "Signe de Lasègue")))
C(Carte("pk-y-cl4", "106-12", "signes", "Diagnostic clinique de Parkinson", "truefalse", 5,
    "Diagnostic de maladie de Parkinson (critères MDS) : vrai ou faux ?",
    ["Vrai"],
    ["Lévodopa", "Drapeaux", "Asymétrie"],
    "Critères",
    "Diagnostic : syndrome parkinsonien (akinésie + tremblement de repos et/ou rigidité), asymétrie, bonne réponse à la lévodopa, absence de drapeaux rouges (chutes précoces, dysautonomie sévère précoce, signes cérébelleux, paralysie supranucléaire).",
    MDS, saisie=vrai_faux("V Une bonne réponse à la lévodopa conforte le diagnostic | Une bonne réponse à la lévodopa l’élimine",
                        "V Des chutes précoces sont un drapeau rouge | Des chutes précoces sont typiques",
                        "V L’asymétrie est évocatrice | Une symétrie parfaite est évocatrice")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("pk-z-icomt", "106-08", "medicaments", "Inhibiteurs de la COMT", "single", 5,
    "Antiparkinsonien qui prolonge l’effet de la lévodopa en bloquant sa dégradation ?",
    ["Inhibiteur de la COMT"],
    ["Fluctuations", "Fin de dose", "Entacapone"],
    "Potentialisation",
    "Les inhibiteurs de la COMT (entacapone, opicapone) prolongent l’effet de chaque prise de lévodopa et réduisent les akinésies de fin de dose ; ils ne s’utilisent qu’avec la lévodopa.",
    CEN, saisie=unique("+Inhibiteur de la COMT", "Agoniste dopaminergique (pramipexole)", "Anticholinergique (trihexyphénidyle)", "Amantadine à libération immédiate")))
C(Carte("pk-z-antichol", "106-08", "medicaments", "Anticholinergiques", "single", 5,
    "Antiparkinsonien réservé au tremblement du sujet jeune sans trouble cognitif ?",
    ["Anticholinergique"],
    ["Atropinique", "Confusion", "Âge"],
    "Classe ancienne",
    "Les anticholinergiques (trihexyphénidyle) se discutent dans le tremblement du sujet jeune sans trouble cognitif ; ils sont évités chez le sujet âgé (confusion, rétention, glaucome).",
    CEN, saisie=unique("+Anticholinergique", "Inhibiteur de la MAO-B en monothérapie", "Lévodopa associée à un ICOMT", "Apomorphine en stylo injectable")))
C(Carte("pk-z-apo", "106-08", "medicaments", "Voie orale impossible", "single", 5,
    "Parkinsonien à jeun pour une chirurgie, voie orale impossible : relais ?",
    ["Apomorphine sous-cutanée"],
    ["Injection", "Syndrome parkinsonien aigu", "Continuité"],
    "Relais",
    "L’arrêt brutal des antiparkinsoniens expose à un syndrome parkinsonien aigu (pseudo-syndrome malin) : pas d’interruption ; apomorphine sous-cutanée si la voie orale est impossible ; neuroleptiques et métoclopramide contre-indiqués.",
    CEN, saisie=unique("+Apomorphine sous-cutanée", "Arrêt des antiparkinsoniens jusqu’à la reprise", "Halopéridol IV en relais", "Métoclopramide IV contre les nausées")))
C(Carte("pk-z-imp", "106-08", "medicaments", "Agonistes dopaminergiques", "truefalse", 5,
    "Agonistes dopaminergiques : vrai ou faux ?",
    ["Informer patient et entourage"],
    ["Impulsions", "Sommeil", "Conduite"],
    "Information",
    "Sous agonistes dopaminergiques, le patient et l’entourage doivent être informés du risque de troubles du contrôle des impulsions (jeu, achats, hypersexualité) et d’accès de sommeil (prudence au volant).",
    HAS, saisie=vrai_faux("V L’entourage est informé du risque de troubles du contrôle des impulsions | Les troubles du contrôle des impulsions ne concernent que la lévodopa",
                          "V Les accès de sommeil imposent la prudence au volant | Les accès de sommeil sont sans conséquence sur la conduite",
                          "V Le jeu pathologique fait partie des troubles possibles | Le jeu pathologique est sans lien avec ces molécules")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("pk-s-iat1", "106-11", "medicaments", "Dompéridone", "single", 5,
    "Parkinsonien nauséeux : antiémétique utilisable ?",
    ["Dompéridone"],
    ["Barrière hémato-encéphalique", "Périphérique", "Antiémétique"],
    "Iatrogénie",
    "Médicaments inducteurs de syndrome parkinsonien : neuroleptiques, métoclopramide, flunarizine, valproate, lithium ; la dompéridone, qui passe peu la barrière hémato-encéphalique, est utilisable chez le parkinsonien ; conduite : arrêt ou réduction du médicament si possible.",
    ANSM, saisie=unique("+Dompéridone", "Métoclopramide", "Halopéridol", "Métopimazine")))
C(Carte("pk-s-iat2", "106-11", "medicaments", "Flunarizine", "single", 6,
    "Antivertigineux pouvant induire un syndrome parkinsonien ?",
    ["Flunarizine"],
    ["Antimigraineux", "Calcique", "Sujet âgé"],
    "Iatrogénie",
    "La flunarizine (antimigraineux, antivertigineux) est un inhibiteur calcique à effet antidopaminergique, cause classique de syndrome parkinsonien iatrogène chez le sujet âgé.",
    ANSM, saisie=unique("+Flunarizine", "Bétahistine", "Acétylleucine", "Dimenhydrinate")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("pk-j-ini1", "106-10", "medicaments", "Parkinson débutant : abstention", "truefalse", 5,
    "Maladie de Parkinson débutante : vrai ou faux ?",
    ["Pas de traitement si gêne minime"],
    ["Retentissement", "Agonistes"],
    "Principe",
    "Le traitement se décide sur la gêne fonctionnelle : abstention possible si gêne minime ; sujet jeune : agoniste dopaminergique ou IMAO-B pour retarder les complications motrices de la lévodopa, ou lévodopa à dose minimale si gêne importante ; sujet âgé : lévodopa.",
    CEN, saisie=vrai_faux("V Chez le sujet âgé, la lévodopa est privilégiée | Chez le sujet âgé, les agonistes dopaminergiques sont privilégiés",
                          "V Les IMAO-B peuvent suffire au début | Les IMAO-B n’ont pas de place au début",
                          "F Les agonistes dopaminergiques protègent des troubles du contrôle des impulsions | Les agonistes dopaminergiques exposent aux troubles du contrôle des impulsions")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("pk-h-dec1", "106-06", "signes", "Parkinson évolué : signes axiaux", "truefalse", 5,
    "Phase de déclin moteur du Parkinson : vrai ou faux ?",
    ["Signes axiaux dopa-résistants"],
    ["Chutes", "Autonomie"],
    "Évolution",
    "Déclin moteur : signes axiaux dopa-résistants (enrayage cinétique, instabilité posturale, chutes, dysarthrie, troubles de déglutition) qui conditionnent la perte d’autonomie, s’ajoutant aux fluctuations et dyskinésies.",
    CEN, saisie=vrai_faux("V Les troubles de déglutition exposent aux pneumopathies | Les troubles de déglutition n’ont pas de conséquence respiratoire",
                          "V L’enrayage cinétique favorise les chutes | L’enrayage cinétique protège des chutes",
                          "F Les signes axiaux répondent bien à la lévodopa | Les signes axiaux répondent mal à la lévodopa")))
C(Carte("pk-h-cog1", "106-07", "maladies", "Parkinson : démence", "single", 5,
    "Parkinson : proportion de démence après 15 à 20 ans d’évolution ?",
    ["Une majorité de patients"],
    ["Dysexécutif", "Hallucinations"],
    "Évolution",
    "Syndrome dysexécutif précoce, puis démence chez une majorité de patients après 15 à 20 ans d’évolution ; hallucinations visuelles (clozapine si besoin), apathie, dépression ; troubles du contrôle des impulsions sous agonistes.",
    CEN, saisie=unique("+Une majorité de patients", "Moins de 5 %", "Environ 10 %", "Environ un quart des patients suivis")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("pk-f-cm1", "106-05", "signes", "Parkinson : lune de miel", "single", 5,
    "Parkinson : durée habituelle de la phase de lune de miel ?",
    ["3 à 8 ans"],
    ["Dopa", "Stabilité"],
    "Évolution",
    "Maladie de Parkinson : lune de miel (bonne réponse stable au traitement, 3 à 8 ans), complications motrices (fluctuations de fin de dose, on-off, dyskinésies), puis déclin avec signes axiaux peu sensibles à la dopa (chutes, troubles de la marche, de la déglutition) et cognitifs.",
    MDS, saisie=unique("+3 à 8 ans", "6 mois", "20 ans", "1 an")))
C(Carte("pk-f-deb1", "106-01", "signes", "Parkinson : hyposmie", "single", 5,
    "Signe non moteur précédant de plusieurs années le syndrome parkinsonien ?",
    ["Hyposmie"],
    ["Prodrome", "Olfaction"],
    "Phase prémotrice",
    "Signes prémoteurs (hyposmie, constipation, trouble du comportement en sommeil paradoxal, dépression), reflétant l’extension des lésions hors de la substance noire, pouvant précéder de plusieurs années le syndrome moteur ; révélation : tremblement de repos unilatéral, maladresse, épaule douloureuse.",
    MDS, saisie=unique("+Hyposmie", "Diplopie", "Surdité", "Dysphagie")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pk-d-trem1", "106-02", "signes", "Tremblement parkinsonien", "single", 4,
    "Tremblement de repos parkinsonien : manœuvre qui l’accentue ?",
    ["Calcul mental"],
    ["Attention", "Repos"],
    "Sensibilisation",
    "Tremblement parkinsonien : de repos, lent (4 à 6 Hz), asymétrique, disparaît au mouvement, aggravé par le calcul mental ou l’émotion, épargne habituellement la tête ; akinésie (perte du ballant d’un bras, micrographie, amimie) ; rigidité plastique en tuyau de plomb, sensibilisée par la manœuvre de Froment.",
    CEN, saisie=unique("+Calcul mental", "Bras tendus devant soi", "Épreuve doigt-nez répétée", "Maintien d’un verre plein")))
C(Carte("pk-d-trem2", "106-02", "signes", "Fréquence du tremblement", "single", 5,
    "Tremblement parkinsonien : fréquence habituelle ?",
    ["4 à 6 Hz"],
    ["Lent", "Repos"],
    "Rythme",
    "Le tremblement parkinsonien est lent (4 à 6 Hz), de repos ; le tremblement essentiel est postural et plus rapide (6 à 12 Hz).",
    CEN, saisie=unique("+4 à 6 Hz", "10 à 12 Hz", "1 à 2 Hz", "15 à 20 Hz")))
C(Carte("pk-d-rig1", "106-02", "signes", "Rigidité plastique", "single", 4,
    "Rigidité parkinsonienne : manœuvre qui la sensibilise ?",
    ["Manœuvre de Froment"],
    ["Membre controlatéral", "Roue dentée"],
    "Sensibilisation",
    "La rigidité plastique cède par à-coups (roue dentée) et est sensibilisée par le mouvement actif du membre controlatéral (manœuvre de Froment).",
    CEN, saisie=unique("+Manœuvre de Froment", "Manœuvre de Barré", "Signe de Babinski", "Manœuvre de Jendrassik")))
C(Carte("pk-d-ak1", "106-02", "signes", "Akinésie", "multi", 4,
    "Signes d’akinésie dans la maladie de Parkinson ?",
    ["Ballant du bras diminué, micrographie, amimie"],
    ["Lenteur", "Rareté du geste"],
    "Initiation",
    "Akinésie : rareté et lenteur du mouvement : perte du ballant d’un bras, micrographie, amimie, voix monotone, décrément aux mouvements répétés.",
    CEN, saisie=multiple("+Perte du ballant d’un bras", "+Micrographie", "+Amimie", "Hyperréflexie ostéotendineuse", "Dysmétrie à l’épreuve doigt-nez")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("pk-b-flag1", "106-04", "signes", "Drapeaux rouges", "multi", 4,
    "Syndrome parkinsonien : signes contre une maladie de Parkinson ?",
    ["Chutes précoces, symétrie, non-réponse à la lévodopa, dysautonomie précoce"],
    ["Atypique", "Parkinson-plus"],
    "Alerte",
    "Drapeaux rouges contre une maladie de Parkinson : chutes dans les 3 premières années, symétrie franche dès le début, absence de réponse à la lévodopa, dysautonomie sévère précoce (AMS), paralysie de la verticalité du regard (PSP), syndrome cérébelleux, signes pyramidaux, apraxie et main étrangère (dégénérescence corticobasale), démence précoce, hallucinations (corps de Lewy), prise de neuroleptiques.",
    MDS, saisie=multiple("+Chutes dans les 3 premières années", "+Absence de réponse à la lévodopa", "+Paralysie de la verticalité du regard", "Tremblement de repos asymétrique", "Constipation ancienne")))
C(Carte("pk-b-flag2", "106-04", "maladies", "Main étrangère", "single", 5,
    "Syndrome parkinsonien asymétrique avec apraxie et main étrangère : diagnostic ?",
    ["Dégénérescence corticobasale"],
    ["Cortex", "Apraxie"],
    "Syndrome",
    "Dégénérescence corticobasale : parkinsonisme asymétrique, apraxie, main étrangère, myoclonies.",
    MDS, saisie=unique("+Dégénérescence corticobasale", "Atrophie multisystématisée", "Maladie de Parkinson typique", "Paralysie supranucléaire progressive")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("park-m-nm1", "106-09", "prises-en-charge", "Parkinson : non médicamenteux", "multiple", 5,
    "Parkinson : mesures non médicamenteuses ?",
    ["Activité physique adaptée", "Kinésithérapie", "Orthophonie", "Indices visuels de marche"],
    ["Rééducation", "Diagnostic"],
    "Mesures",
    "Kinésithérapie, orthophonie et activité physique adaptée régulière sont utiles dès le diagnostic ; travail de la marche avec indices visuels ou sonores, entretien articulaire, prévention des chutes. Stimulation cérébrale profonde du noyau subthalamique en cas de complications motrices sévères sans troubles cognitifs ; pompes en phase avancée.",
    HAS, saisie=multiple("+Activité physique adaptée", "+Kinésithérapie", "+Orthophonie", "+Indices visuels de marche", "Repos au lit", "Immobilisation plâtrée")))
C(Carte("park-m-nm2", "106-09", "prises-en-charge", "Stimulation cérébrale profonde", "single", 5,
    "Stimulation cérébrale profonde : contre-indication ?",
    ["Troubles cognitifs"],
    ["Subthalamique", "Fluctuations"],
    "Contre-indication",
    "La stimulation du noyau subthalamique se discute en cas de complications motrices sévères chez un patient sans troubles cognitifs ni troubles psychiatriques sévères.",
    MDS, saisie=unique("+Troubles cognitifs", "Âge de 55 ans", "Tremblement de repos", "Dyskinésies")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("pk-o-phy1", "106-03", "seuils", "Parkinson : perte neuronale", "unique", 4,
    "Parkinson : perte neuronale à l’apparition des signes moteurs ?",
    ["≈ 50 à 60 %"],
    ["Substance noire", "Dopamine"],
    "Seuil",
    "Dégénérescence des neurones dopaminergiques de la substance noire compacte ; les signes moteurs apparaissent quand ≈ 50 à 60 % des neurones sont détruits (et ≈ 80 % de la dopamine striatale).",
    CEN, saisie=unique("+≈ 50 à 60 %", "≈ 5 %", "≈ 20 %", "Plus de 99 %")))
C(Carte("pk-o-phy2", "106-03", "mecanismes", "Extension des lésions parkinsoniennes", "truefalse", 4,
    "Parkinson : extension des lésions, vrai ou faux ?",
    ["Évaluer"],
    ["Corps de Lewy", "Braak"],
    "Lésions",
    "Dégénérescence dopaminergique de la substance noire compacte avec corps de Lewy (alpha-synucléine). Les lésions s’étendent du tronc cérébral et du bulbe olfactif vers le cortex (Braak), expliquant les signes non moteurs précoces (hyposmie, troubles du sommeil) puis cognitifs.",
    CEN, saisie=vrai_faux("V Lésions débutant au tronc et au bulbe olfactif | Lésions débutant au cortex frontal", "V Hyposmie précoce | Hyposmie seulement tardive", "V Inclusions d’alpha-synucléine | Inclusions de protéine tau")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("pk-c-iat1", "106-11", "medicaments", "Syndrome parkinsonien iatrogène", "multiple", 3,
    "Syndrome parkinsonien : médicaments en cause ?",
    ["Antipsychotiques", "Métoclopramide", "Flunarizine"],
    ["Iatrogénie", "Dopamine"],
    "Médicaments",
    "Antipsychotiques, antiémétiques neuroleptiques (métoclopramide, cause classique chez le sujet âgé), flunarizine (inhibiteur calcique à effet antidopaminergique), valproate ; la dompéridone passe peu la barrière hémato-encéphalique. Conduite : réduction ou arrêt du médicament si possible, ou passage à un antipsychotique moins pourvoyeur (clozapine, quétiapine).",
    ANSM, saisie=multiple("+Antipsychotiques", "+Métoclopramide", "+Flunarizine", "Paracétamol", "Amoxicilline")))
C(Carte("pk-c-iat3", "106-11", "medicaments", "Hallucinations du parkinsonien", "unique", 4,
    "Parkinson avec hallucinations : antipsychotique utilisable ?",
    ["Clozapine"],
    ["Psychose", "Dopamine"],
    "Choix",
    "Antipsychotique pour hallucinations : clozapine (surveillance NFS) ou quétiapine, peu pourvoyeuses de syndrome parkinsonien ; éviter les antipsychotiques classiques.",
    HAS, saisie=unique("+Clozapine", "Halopéridol", "Rispéridone forte dose", "Loxapine")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("pk-p-dec1", "106-07", "medicaments", "Hallucinations dans la maladie de Parkinson", "order", 4,
    "Parkinson avec hallucinations : ordonnez la conduite.",
    ["Rechercher une cause intercurrente", "Réduire les dopaminergiques", "Introduire la clozapine"],
    ["Parkinson", "Psychose"],
    "Conduite",
    "Rechercher une cause intercurrente (infection, déshydratation), réduire d’abord les médicaments dopaminergiques (agonistes en premier), puis clozapine faible dose si besoin ; neuroleptiques classiques contre-indiqués.",
    CEN, saisie=ordre("Rechercher une cause intercurrente", "Réduire les dopaminergiques", "Introduire la clozapine")))
C(Carte("pk-p-dec2", "106-07", "complications", "Contrôle des impulsions", "unique", 3,
    "Jeu pathologique chez un parkinsonien : médicament en cause ?",
    ["Agonistes dopaminergiques"],
    ["Parkinson", "Comportement"],
    "Iatrogénie",
    "Les troubles du contrôle des impulsions (jeu, achats, hypersexualité) sont favorisés par les agonistes dopaminergiques ; les rechercher systématiquement et réduire le traitement.",
    ANSM, saisie=unique("+Agonistes dopaminergiques", "IMAO-B à faible dose", "Anticholinestérasiques", "Dompéridone en continu")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("pk-n2-cla1", "106-08", "medicaments", "Classes d’antiparkinsoniens", "match", 4,
    "Classe d’antiparkinsonien et caractéristique : appariez.",
    ["Appariement"],
    ["Parkinson", "Traitement"],
    "Pharmacologie",
    "Inhibiteurs de la COMT : prolongent l’effet de chaque prise de lévodopa, réduisent les akinésies de fin de dose. Agonistes dopaminergiques : somnolence, œdèmes des membres inférieurs, troubles du contrôle des impulsions. Anticholinergiques : se discutent dans le tremblement du sujet jeune sans trouble cognitif. Neuroleptiques et métoclopramide contre-indiqués ; le traitement ne doit pas être interrompu brutalement.",
    MDS, saisie=appariement(("Inhibiteurs de la COMT", "Fin de dose prolongée"), ("Agonistes dopaminergiques", "Œdèmes des membres inférieurs"), ("Anticholinergiques", "Tremblement du sujet jeune"))))
C(Carte("pk-n2-cla2", "106-08", "complications", "Arrêt brutal des antiparkinsoniens", "unique", 4,
    "Parkinsonien à jeun pour chirurgie, traitement arrêté : risque ?",
    ["Syndrome malin"],
    ["Parkinson", "Sevrage"],
    "Danger",
    "Le traitement ne doit pas être interrompu brutalement : risque de syndrome malin (hyperthermie, rigidité, rhabdomyolyse) et d’akinésie sévère ; maintenir la lévodopa en périopératoire.",
    ANSM, saisie=unique("+Syndrome malin", "Dyskinésies de pic de dose", "Hallucinations visuelles", "Hypotension orthostatique isolée")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("pk-s2-pha1", "106-06", "signes", "Parkinson : phases évolutives", "match", 3,
    "Associer chaque phase de la maladie de Parkinson à sa manifestation.",
    ["Appariement"],
    ["Dopa", "Évolution"],
    "Phases",
    "Lune de miel : bonne réponse stable au traitement. Phase des complications motrices : fluctuations (akinésie de fin de dose, on-off) et dyskinésies. Phase de déclin moteur : signes axiaux peu sensibles à la dopa (instabilité posturale, chutes, enrayage cinétique au demi-tour, troubles de la marche, dysarthrie, troubles de déglutition avec fausses routes), qui conditionnent la perte d’autonomie.",
    CEN, saisie=appariement(("Lune de miel", "Réponse stable"), ("Complications motrices", "Fluctuations on-off"), ("Déclin moteur", "Chutes et fausses routes"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("pk-z2-flu1", "106-11", "medicaments", "Flunarizine", "unique", 3,
    "Flunarizine : mécanisme du syndrome parkinsonien induit ?",
    ["Effet antidopaminergique"],
    ["Parkinson", "Iatrogénie"],
    "Mécanisme",
    "La flunarizine (antivertigineux, antimigraineux) est un inhibiteur calcique à effet antidopaminergique : cause classique de syndrome parkinsonien iatrogène chez le sujet âgé. Conduite : arrêt ou réduction du médicament si possible ; la dompéridone passe peu la barrière hémato-encéphalique.",
    ANSM, saisie=unique("+Effet antidopaminergique", "Effet cholinergique", "Effet sérotoninergique pur", "Toxicité hépatique")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("pk-a3-hal1", "106-07", "medicaments", "Parkinson : hallucinations, neuroleptiques", "truefalse", 2,
    "Parkinson avec hallucinations : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Parkinson", "Hallucinations"],
    "Conduite",
    "Phase de déclin : troubles cognitifs (dysexécutif, démence chez une majorité après 15-20 ans), hallucinations, troubles du contrôle des impulsions sous agonistes. Hallucinations : chercher une cause intercurrente, réduire les anticholinergiques puis agonistes, puis clozapine faible dose si besoin ; neuroleptiques classiques contre-indiqués.",
    HAS, saisie=vrai_faux("V Chercher une cause intercurrente | Augmenter la lévodopa", "V Clozapine faible dose possible | Halopéridol en première intention", "V Réduire d’abord les agonistes | Ajouter un agoniste dopaminergique")))
C(Carte("pk-a3-deb1", "106-01", "signes", "Parkinson : âge et mode de début", "unique", 2,
    "Maladie de Parkinson : âge moyen de début ?",
    ["Vers 60 ans"],
    ["Parkinson", "Tremblement"],
    "Âge",
    "Début typique vers 60 ans : tremblement de repos unilatéral, maladresse, douleur d’épaule (fausse piste rhumatologique) ; signes non moteurs (hyposmie, constipation, trouble du comportement en sommeil paradoxal, dépression) pouvant précéder de plusieurs années le syndrome moteur, reflétant l’extension des lésions hors de la substance noire.",
    CEN, saisie=unique("+Vers 60 ans", "Vers 30 ans", "Vers 45 ans chez la femme", "Après 85 ans")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("pk-b3-lune1", "106-05", "maladies", "Parkinson : phase de lune de miel", "unique", 2,
    "Parkinson : phase de bonne réponse stable au traitement ?",
    ["Lune de miel"],
    ["Dopamine", "Évolution"],
    "Phase",
    "Phases : lune de miel (3 à 8 ans, bonne réponse stable au traitement), complications motrices (fluctuations : fin de dose, on-off ; dyskinésies), puis déclin avec signes axiaux peu sensibles à la dopa (troubles de la marche, chutes, troubles de déglutition, dysarthrie) et cognitifs.",
    CEN, saisie=unique("+Lune de miel", "Phase de déclin", "Phase on-off", "Phase prodromique")))
C(Carte("pk-b3-ake1", "106-02", "signes", "Akinésie : décrément", "multiple", 2,
    "Akinésie parkinsonienne : signes à l’examen ?",
    ["Décrément aux mouvements répétés", "Micrographie", "Ballant du bras diminué"],
    ["Parkinson", "Lenteur"],
    "Akinésie",
    "Syndrome parkinsonien : tremblement de repos (4 à 6 Hz, majoré par le calcul mental, atteinte possible de la tête rare), rigidité plastique en roue dentée sensibilisée par le mouvement actif du membre controlatéral (Froment), akinésie : décrément aux mouvements répétés, ballant du bras diminué, micrographie, amimie. Diagnostic clinique avec réponse à la dopa et absence de drapeaux rouges ; l’imagerie sert à éliminer une autre cause.",
    MDS, saisie=multiple("+Décrément aux mouvements répétés", "+Micrographie", "+Ballant du bras diminué", "Réflexes vifs et polycinétiques", "Signe de Babinski")))
C(Carte("pk-b3-drap1", "106-12", "signes", "Parkinson : drapeaux rouges", "multiple", 3,
    "Syndrome parkinsonien : drapeaux rouges contre une maladie de Parkinson ?",
    ["Chutes précoces", "Dysautonomie sévère précoce", "Paralysie du regard vertical"],
    ["Parkinson", "Atypique"],
    "Drapeaux",
    "Critères MDS : syndrome parkinsonien (akinésie + tremblement de repos ou rigidité), tremblement de repos visible mains posées sur les cuisses, réponse à la dopa, dyskinésies induites, absence de drapeaux rouges : chutes précoces, dysautonomie sévère précoce, signes pyramidaux, paralysie supranucléaire du regard vertical, symétrie stricte.",
    MDS, saisie=multiple("+Chutes précoces", "+Dysautonomie sévère précoce", "+Paralysie du regard vertical", "Tremblement de repos asymétrique", "Réponse nette à la dopa")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("pk-c3-icomt1", "106-08", "medicaments", "ICOMT et IMAO-B", "multiple", 3,
    "Parkinson : médicaments réduisant les akinésies de fin de dose ?",
    ["Inhibiteurs de la COMT", "Inhibiteurs de la MAO-B", "Fractionnement des prises"],
    ["Parkinson", "Fluctuations"],
    "Fin de dose",
    "Antiparkinsoniens : lévodopa, agonistes dopaminergiques (somnolence, troubles du contrôle des impulsions, hypotension orthostatique), IMAO-B et ICOMT (prolongent l’effet de chaque prise de lévodopa et réduisent les akinésies de fin de dose), amantadine (dyskinésies), anticholinergiques ; le traitement ne doit pas être interrompu brutalement (syndrome malin) ; maintenir la lévodopa en périopératoire ; neuroleptiques et métoclopramide contre-indiqués.",
    CEN, saisie=multiple("+Inhibiteurs de la COMT", "+Inhibiteurs de la MAO-B", "+Fractionnement des prises", "Métoclopramide", "Halopéridol")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("pk-f3-med1", "106-11", "medicaments", "Neuroleptiques cachés", "multiple", 2,
    "Médicaments antidopaminergiques « cachés » induisant un parkinsonisme ?",
    ["Métoclopramide", "Flunarizine", "Alimémazine"],
    ["Médicament", "Mouvement"],
    "Médicaments",
    "Syndrome parkinsonien médicamenteux (symétrique, akinéto-rigide, régressif en quelques mois après arrêt) : neuroleptiques (y compris « cachés » : métoclopramide, métopimazine moins, alimémazine, prométhazine), flunarizine et cinnarizine (antivertigineux), valproate, lithium, amiodarone ; utilisables chez le parkinsonien : dompéridone, clozapine ou quétiapine si hallucinations.",
    ANSM, saisie=multiple("+Métoclopramide", "+Flunarizine", "+Alimémazine", "Dompéridone", "Lévodopa")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("pk-g3-dysk1", "106-05", "prises-en-charge", "Parkinson : fluctuations motrices", "multiple", 3,
    "Parkinson avec fluctuations de fin de dose : options ?",
    ["Fractionner la lévodopa", "Ajouter un ICOMT", "Stimulation cérébrale profonde si sévère"],
    ["Parkinson", "Fluctuations"],
    "Options",
    "Maladie de Parkinson, phase des complications motrices : fluctuations (akinésie de fin de dose, effet on-off) et dyskinésies ; options : fractionnement de la lévodopa, ajout d’un agoniste dopaminergique, IMAO-B, ICOMT ; formes évoluées : stimulation cérébrale profonde, pompe à apomorphine ou gel intestinal de lévodopa.",
    MDS, saisie=multiple("+Fractionner la lévodopa", "+Ajouter un ICOMT", "+Stimulation cérébrale profonde si sévère", "Arrêt brutal de la lévodopa", "Neuroleptique classique")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("pk-h3-icomt1", "106-08", "medicaments", "Antiparkinsoniens : ICOMT", "unique", 3,
    "Inhibiteurs de la COMT : intérêt ?",
    ["Prolonger l’effet de chaque prise de lévodopa"],
    ["Cerveau", "Tremblement"],
    "ICOMT",
    "Les inhibiteurs de la COMT (entacapone) prolongent l’effet de chaque prise de lévodopa et réduisent les akinésies de fin de dose ; ils ne s’utilisent qu’associés à la lévodopa.",
    CEN, saisie=unique("+Prolonger l’effet de chaque prise de lévodopa", "Remplacer la lévodopa en monothérapie initiale", "Traiter le tremblement du sujet jeune isolé", "Corriger l’hypotension orthostatique induite")))
C(Carte("pk-h3-peri1", "106-08", "medicaments", "Antiparkinsoniens : précautions", "truefalse", 2,
    "Traitement antiparkinsonien : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cerveau", "Tremblement"],
    "Précautions",
    "Antiparkinsoniens : le traitement ne doit pas être interrompu brutalement (syndrome parkinsonien aigu) ; maintenir la lévodopa en périopératoire ; neuroleptiques et métoclopramide contre-indiqués ; anticholinergiques discutés dans le tremblement du sujet jeune sans trouble cognitif ; effet indésirable : hypotension orthostatique.",
    CEN, saisie=vrai_faux("V Maintenir la lévodopa en périopératoire | Arrêter la lévodopa en périopératoire", "V Métoclopramide contre-indiqué | Métoclopramide recommandé contre les nausées", "F Arrêt brutal sans risque | Arrêt brutal à risque de syndrome aigu")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("pk-i3-dec1", "106-07", "signes", "Parkinson évolué : déclin", "truefalse", 3,
    "Phase de déclin de la maladie de Parkinson : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cerveau", "Mémoire"],
    "Déclin",
    "Phase de déclin : syndrome dysexécutif précoce, puis démence chez une majorité de patients après 15 à 20 ans d’évolution ; troubles psycho-comportementaux : dépression, apathie, hallucinations, troubles du contrôle des impulsions sous agonistes ; neuroleptiques classiques contre-indiqués (clozapine possible).",
    CEN, saisie=vrai_faux("V Syndrome dysexécutif précoce | Aphasie précoce", "V Troubles du contrôle des impulsions sous agonistes | Troubles du contrôle des impulsions sous anticholinergiques", "F Neuroleptiques classiques recommandés | Neuroleptiques classiques contre-indiqués")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("pk-l3-iat1", "106-11", "medicaments", "Parkinsonisme iatrogène", "multiple", 2,
    "Médicaments pourvoyeurs de syndrome parkinsonien ?",
    ["Métoclopramide", "Flunarizine", "Halopéridol"],
    ["Dopamine", "Tremblement"],
    "Iatrogène",
    "Syndrome parkinsonien iatrogène (symétrique, avec peu de tremblement de repos) : neuroleptiques (halopéridol), antiémétiques neuroleptiques cachés (métoclopramide, métopimazine), flunarizine (inhibiteur calcique à effet antidopaminergique), cause classique chez le sujet âgé ; la dompéridone passe peu la barrière hémato-encéphalique ; la clozapine et la quétiapine sont peu pourvoyeuses ; conduite : réduction du médicament si possible ou passage à un antipsychotique moins pourvoyeur.",
    ANSM, saisie=multiple("+Métoclopramide", "+Flunarizine", "+Halopéridol", "Dompéridone", "Lévodopa")))
C(Carte("pk-l3-cm1", "106-05", "complications", "Parkinson : complications motrices", "match", 2,
    "Associer chaque complication motrice de Parkinson à son trait",
    ["Appariement"],
    ["Parkinson", "Traitement"],
    "Complications",
    "Maladie de Parkinson : lune de miel (bonne réponse stable au traitement) puis complications motrices : fluctuations (akinésie de fin de dose, effet on-off) et dyskinésies (mouvements involontaires choréiques au pic de dose, dystonie douloureuse du petit matin en off) ; ajout d’un agoniste dopaminergique, d’un IMAO-B ou d’un ICOMT ; puis déclin avec signes axiaux peu sensibles à la dopa (troubles de la marche, chutes, troubles de déglutition).",
    CEN, saisie=appariement(("Dyskinésie de milieu de dose", "Choréique au pic de dose"), ("Dystonie du petit matin", "Période off"), ("Akinésie de fin de dose", "Fluctuation"), ("Chutes et troubles axiaux", "Peu dopa-sensibles"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("pk-o3-med1", "106-11", "medicaments", "Parkinsonisme iatrogène : médicaments", "match", 2,
    "Associer chaque médicament à son risque de syndrome parkinsonien",
    ["Appariement"],
    ["Dopamine", "Iatrogénie"],
    "Médicaments",
    "Syndrome parkinsonien iatrogène : neuroleptiques et antipsychotiques (halopéridol surtout ; clozapine et quétiapine peu pourvoyeuses de syndrome parkinsonien), antiémétiques neuroleptiques cachés (métoclopramide, métopimazine), flunarizine qui est un inhibiteur calcique à effet antidopaminergique, valproate ; la dompéridone passe peu la barrière hémato-encéphalique ; conduite : réduction du médicament si possible ou passage à un antipsychotique moins pourvoyeur.",
    ANSM, saisie=appariement(("Halopéridol", "Risque élevé"), ("Métoclopramide", "Neuroleptique caché"), ("Flunarizine", "Inhibiteur calcique antidopaminergique"), ("Dompéridone", "Passe peu la barrière"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("pk-q3-nl1", "106-11", "medicaments", "Parkinsonisme aux neuroleptiques", "truefalse", 2,
    "Parkinsonisme des neuroleptiques : tremblement, lévodopa et conduite, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dopamine", "Iatrogénie"],
    "Particularités",
    "Syndrome parkinsonien iatrogène (cause classique chez le sujet âgé) : neuroleptiques, antiémétiques neuroleptiques cachés (métoclopramide, métopimazine), flunarizine ; souvent symétrique, avec peu de tremblement de repos ; la lévodopa est peu efficace ; conduite : arrêt ou réduction du médicament si possible, ou passage à un antipsychotique moins pourvoyeur (clozapine, quétiapine) ; régression en quelques mois.",
    CEN, saisie=vrai_faux("V Tremblement de repos souvent discret | Tremblement de repos toujours au premier plan", "V Lévodopa peu efficace | Lévodopa très efficace", "V Passer à un antipsychotique moins pourvoyeur | Ajouter un second neuroleptique")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("pk-r3-akr1", "106-11", "signes", "Parkinsonisme iatrogène : présentation", "unique", 2,
    "Syndrome parkinsonien iatrogène : présentation clinique typique ?",
    ["Akinéto-rigide symétrique"],
    ["Dopamine", "Iatrogénie"],
    "Présentation",
    "Syndrome parkinsonien iatrogène : neuroleptiques, antiémétiques neuroleptiques cachés (métoclopramide, métopimazine), flunarizine ; cause classique de syndrome parkinsonien iatrogène chez le sujet âgé ; forme akinéto-rigide symétrique avec peu de tremblement ; conduite : arrêt ou réduction du médicament si possible.",
    CEN, saisie=unique("+Akinéto-rigide symétrique", "Tremblement de repos unilatéral pur", "Hémiballisme", "Dystonie focale isolée")))
C(Carte("pk-r3-epa1", "106-01", "signes", "Parkinson : début rhumatologique", "unique", 2,
    "Maladie de Parkinson : symptôme inaugural trompeur d’allure rhumatologique ?",
    ["Douleur d’épaule"],
    ["Dopamine", "Début trompeur"],
    "Début",
    "Symptômes inauguraux de la maladie de Parkinson : tremblement de repos unilatéral, mais aussi douleur d’épaule ou raideur (fausse piste rhumatologique), micrographie, fatigue ; les signes non moteurs (anosmie, constipation, trouble du comportement en sommeil paradoxal, dépression) peuvent précéder de plusieurs années le syndrome moteur et reflètent l’extension des lésions hors de la substance noire.",
    CEN, saisie=unique("+Douleur d’épaule", "Lombalgie inflammatoire", "Arthrite du genou", "Talalgie")))
C(Carte("pk-r3-ldo1", "106-04", "signes", "Parkinsonisme : réponse à la lévodopa", "unique", 2,
    "Syndrome parkinsonien : réponse à la lévodopa allant contre une maladie de Parkinson ?",
    ["Absence de réponse"],
    ["Dopamine", "Diagnostic"],
    "Drapeau rouge",
    "Drapeaux rouges contre une maladie de Parkinson : absence de réponse à la lévodopa, symétrie franche dès le début, chutes précoces, paralysie de la verticalité, dysautonomie sévère précoce, syndrome cérébelleux, apraxie et main étrangère, démence précoce ; ils orientent vers un syndrome parkinsonien atypique ou iatrogène.",
    CEN, saisie=unique("+Absence de réponse", "Réponse spectaculaire", "Dyskinésies après des années", "Fluctuations motrices")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("pk-t3-img1", "106-02", "imagerie", "Parkinson : place de l’imagerie", "unique", 2,
    "Maladie de Parkinson typique : place de l’imagerie cérébrale ?",
    ["Éliminer une autre cause si doute"],
    ["Cerveau", "Mouvement"],
    "Imagerie",
    "Diagnostic clinique de la maladie de Parkinson : akinésie, rigidité, tremblement de repos (émiettement des doigts, atteinte possible des lèvres et du menton), asymétrie, absence de drapeaux rouges ; l’imagerie sert à éliminer une autre cause en cas de doute ; DaTscan seulement si doute avec un tremblement essentiel.",
    HAS, saisie=unique("+Éliminer une autre cause si doute", "Diagnostic positif obligatoire", "DaTscan systématique", "Suivi annuel systématique par IRM cérébrale")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("pk-ov4-dlb1", "106-04", "maladies", "Parkinsonisme, hallucinations et fluctuations cognitives précoces : maladie à corps de Lewy", "unique", 6,
    "Syndrome parkinsonien, hallucinations visuelles, fluctuations cognitives précoces : diagnostic ?",
    ["Maladie à corps de Lewy"],
    ["Démence précoce", "Hallucinations visuelles"],
    "Troubles cognitifs dès le début",
    "Un syndrome parkinsonien associé dès la première année à des troubles cognitifs fluctuants, des hallucinations visuelles bien construites et un trouble du comportement en sommeil paradoxal évoque une maladie à corps de Lewy. Ces patients sont très sensibles aux neuroleptiques (aggravation grave). Dans la maladie de Parkinson, démence et hallucinations surviennent tardivement.",
    CEN, saisie=unique("+Maladie à corps de Lewy", "Maladie de Parkinson", "Paralysie supranucléaire progressive", "Atrophie multisystématisée")))
C(Carte("pk-ov4-fin1", "106-05", "complications", "Blocages avant chaque prise de lévodopa : akinésie de fin de dose", "unique", 4,
    "Parkinson depuis {6-10} ans, blocages avant chaque prise de lévodopa : phénomène ?",
    ["Akinésie de fin de dose"],
    ["Fluctuations motrices", "Durée d’action raccourcie"],
    "Rythmé par les prises",
    "Après plusieurs années de lévodopa (fin de la lune de miel), la durée d’effet de chaque prise se raccourcit : l’akinésie réapparaît avant la prise suivante (akinésie de fin de dose), premier type de fluctuations motrices. Options : fractionner les prises, ajouter un inhibiteur de la COMT, un IMAO-B ou un agoniste ; à un stade avancé, stimulation cérébrale profonde ou pompe.",
    HAS, saisie=unique("+Akinésie de fin de dose", "Dyskinésies de milieu de dose", "Enrayage cinétique", "Hypotension orthostatique")))
C(Carte("pk-ov4-dysk1", "106-05", "complications", "Mouvements choréiques au pic d’effet de la lévodopa : dyskinésies de milieu de dose", "unique", 4,
    "Parkinson ancien, mouvements choréiques au pic d’effet de la lévodopa : phénomène ?",
    ["Dyskinésies de milieu de dose"],
    ["Pic de concentration", "Excès dopaminergique"],
    "Mouvements involontaires au pic",
    "Les dyskinésies de milieu de dose sont des mouvements choréiques survenant au pic d’effet de la lévodopa, signe d’un excès de stimulation dopaminergique à un stade évolué. Elles se distinguent de l’akinésie de fin de dose (blocage avant la prise suivante) et des dystonies de début et de fin de dose. Options : fractionner les doses, amantadine, stimulation cérébrale profonde.",
    HAS, saisie=unique("+Dyskinésies de milieu de dose", "Akinésie de fin de dose", "Tremblement de repos aggravé par l’émotion", "Chorée de Huntington")))
C(Carte("pk-ov4-jeune1", "106-10", "medicaments", "Parkinson débutant du sujet jeune, gêne modérée : agoniste dopaminergique", "unique", 7,
    "{45-55} ans, Parkinson débutant, gêne fonctionnelle modérée : traitement initial ?",
    ["Agoniste de la dopamine"],
    ["Sujet jeune", "Retarder les complications motrices"],
    "Âge inférieur à 65 ans",
    "Chez le sujet jeune (avant 65-70 ans) avec une gêne modérée, on débute par un agoniste dopaminergique ou un IMAO-B pour retarder les complications motrices de la lévodopa ; la lévodopa est utilisée si la gêne est importante ou après 70 ans. Les agonistes imposent d’informer sur les accès de sommeil et les troubles du contrôle des impulsions (jeu, achats).",
    HAS, saisie=unique("+Agoniste de la dopamine", "Lévodopa à forte dose", "Anticholinergique au long cours", "Stimulation cérébrale profonde")))
C(Carte("pk-ov4-hto1", "106-02", "signes", "Malaises au lever chez un parkinsonien : hypotension orthostatique", "unique", 4,
    "Parkinson, malaises au lever, PA couchée {140-150}, debout {100-110} mmHg : diagnostic ?",
    ["Hypotension orthostatique"],
    ["Baisse de PAS d’au moins 20 mmHg", "Dysautonomie"],
    "Chute tensionnelle au lever",
    "L’hypotension orthostatique (baisse d’au moins 20 mmHg de systolique ou 10 mmHg de diastolique dans les 3 minutes du lever) est un signe non moteur fréquent de la maladie de Parkinson, aggravé par la lévodopa et les agonistes. Sévère et précoce, elle fait évoquer une atrophie multisystématisée. Mesures : bas de contention, hydratation, revue des traitements hypotenseurs.",
    CEN, saisie=unique("+Hypotension orthostatique", "Malaise vagal", "Hypoglycémie", "Bloc auriculo-ventriculaire")))
C(Carte("pk-ov4-orth1", "106-09", "prises-en-charge", "Voix faible et monotone du parkinsonien : orthophonie", "unique", 6,
    "Parkinson, voix faible et monotone : prise en charge ?",
    ["Rééducation orthophonique"],
    ["Dysarthrie hypokinétique", "Hypophonie"],
    "Trouble de la parole",
    "La dysarthrie parkinsonienne est hypokinétique : voix faible (hypophonie), monotone, débit irrégulier. Elle relève de l’orthophonie (méthodes d’intensification de la voix), qui prend aussi en charge les troubles de déglutition. La kinésithérapie cible la marche, l’équilibre et la prévention des chutes ; l’activité physique régulière est encouragée à tous les stades.",
    HAS, saisie=unique("+Rééducation orthophonique", "Kinésithérapie respiratoire", "Ergothérapie", "Psychomotricité en groupe")))
C(Carte("pk-ov4-scp1", "106-09", "prises-en-charge", "Fluctuations sévères malgré traitement optimisé, sans trouble cognitif : stimulation cérébrale profonde", "unique", 6,
    "{50-65} ans, Parkinson, fluctuations motrices sévères, cognition normale : option ?",
    ["Stimulation cérébrale profonde"],
    ["Sujet jeune", "Absence de troubles cognitifs"],
    "Échec du traitement médical optimisé",
    "La stimulation cérébrale profonde des noyaux subthalamiques est proposée aux patients ayant des fluctuations motrices et des dyskinésies sévères malgré un traitement médical optimisé, encore sensibles à la lévodopa, plutôt jeunes (souvent avant 70 ans) et sans trouble cognitif ni psychiatrique sévère. Alternatives : pompes à apomorphine ou à lévodopa.",
    HAS, saisie=unique("+Stimulation cérébrale profonde", "Augmenter les agonistes dopaminergiques", "Anticholinergique", "Clozapine au coucher")))
C(Carte("pk-ov4-te1", "106-12", "maladies", "Tremblement d’action bilatéral, familial, amélioré par l’alcool : tremblement essentiel", "unique", 7,
    "Secousses bilatérales des mains à l’action, améliorées par l’alcool, familiales : diagnostic ?",
    ["Tremblement essentiel"],
    ["Secousses posturales et d’action", "Hérédité autosomique dominante"],
    "Absence de syndrome akinéto-rigide",
    "Le tremblement essentiel est un tremblement d’attitude et d’action, bilatéral, des mains (parfois de la tête ou de la voix), souvent familial et amélioré par l’alcool, sans akinésie ni rigidité. Le tremblement parkinsonien est de repos, unilatéral au début, disparaît au mouvement et s’accompagne d’une akinésie. Traitement si gêne : propranolol ou primidone.",
    CEN, saisie=unique("+Tremblement essentiel", "Maladie de Parkinson", "Tremblement physiologique exagéré", "Syndrome cérébelleux")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-106-01", "106-01", "signes", "Parkinson", "unique", 5,
    "Tremblement parkinsonien : quelle partie du corps est épargnée ?",
    ["La tête"],
    ["Chevrotement absent", "Différence avec l’essentiel"],
    "Sémiologie",
    "Le tremblement du chef et de la voix oriente vers un tremblement essentiel.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+La tête", "La main", "Le pied", "La mâchoire")))
C(Carte("v70-106-02", "106-01", "signes", "Parkinson", "unique", 5,
    "Écriture d’un parkinsonien au fil de la ligne ?",
    ["De plus en plus petite"],
    ["Akinésie", "Feuille dictée"],
    "Sémiologie",
    "La micrographie traduit l’akinésie-hypokinésie ; elle précède parfois le diagnostic.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+De plus en plus petite", "De plus en plus grande", "Tremblée et ample", "Inchangée")))
C(Carte("v70-106-03", "106-01", "signes", "Parkinson", "unique", 4,
    "Triade motrice du Parkinson : akinésie, tremblement de repos et ?",
    ["Rigidité"],
    ["Roue dentée", "Tuyau de plomb"],
    "Sémiologie",
    "L’hypertonie plastique cède par à-coups (roue dentée) et augmente à la manœuvre de Froment.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Rigidité", "Spasticité", "Ataxie", "Chorée")))
C(Carte("v70-106-04", "106-04", "signes", "Syndromes parkinsoniens", "unique", 5,
    "Syndrome parkinsonien bilatéral sous métoclopramide : cause ?",
    ["Neuroleptique caché"],
    ["Symétrique", "Arrêt du traitement"],
    "Sémiologie",
    "Les antiémétiques (métoclopramide, métopimazine) et neuroleptiques donnent un syndrome parkinsonien réversible.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Neuroleptique caché", "Parkinson débutant", "Wilson", "AVC")))
C(Carte("v70-106-05", "106-04", "etiologies", "Syndromes parkinsoniens", "unique", 5,
    "Parkinsonisme avant 40 ans : maladie métabolique à éliminer ?",
    ["Wilson"],
    ["Cuivre", "Anneau cornéen"],
    "Étiologie",
    "La maladie de Wilson est curable : cuprurie, céruloplasmine, lampe à fente.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Wilson", "Gaucher", "Hémochromatose", "Addison")))
C(Carte("v70-106-06", "106-04", "imagerie", "Syndromes parkinsoniens", "unique", 5,
    "DaTSCAN normal chez un trembleur : quel diagnostic écarte-t-il ?",
    ["Parkinson"],
    ["Dénervation dopaminergique absente", "Scintigraphie"],
    "Imagerie",
    "Un DaTSCAN normal exclut une dénervation présynaptique : tremblement essentiel ou iatrogène.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Parkinson", "Tremblement essentiel", "Iatrogénie", "Anxiété")))
C(Carte("v70-106-07", "106-06", "complications", "Parkinson évolué", "unique", 5,
    "Mouvements involontaires au pic de dose de lévodopa : quel terme ?",
    ["Dyskinésies"],
    ["Choréiques", "Fractionner les doses"],
    "Complication",
    "Fluctuations motrices et dyskinésies de milieu de dose apparaissent après quelques années.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Dyskinésies", "Akathisie", "Dystonie du matin", "Myoclonies")))
C(Carte("v70-106-08", "106-10", "medicaments", "Traitement du Parkinson", "unique", 5,
    "Agoniste dopaminergique : effet comportemental à annoncer au patient ?",
    ["Jeu pathologique"],
    ["Hypersexualité, achats", "Entourage informé"],
    "Traitement",
    "Les agonistes exposent aux addictions comportementales : information écrite et surveillance.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Jeu pathologique", "Mutisme", "Amnésie", "Agoraphobie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-106-09", "106-01", "signes", "Maladie de Parkinson", "unique", 4,
    "Parkinson débutant : comment se répartissent les signes moteurs ?",
    ["Asymétriques"],
    ["Un côté d’abord", "Tremblement de repos"],
    "Sémiologie",
    "Début unilatéral : la symétrie doit faire douter.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Asymétriques", "Symétriques", "Axiaux seuls", "Aux jambes seules")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-106-10", "106-02", "signes", "Parkinson", "unique", 4,
    "Pieds collés au sol au moment de démarrer ou de tourner : quel signe ?",
    ["Freezing"],
    ["Passage de porte", "Risque de chute"],
    "Sémiologie",
    "L’enrayage cinétique s’améliore avec des repères visuels au sol.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Freezing", "Festination", "Steppage", "Astasie")))
C(Carte("v70-106-11", "106-04", "imagerie", "Syndrome parkinsonien", "unique", 7,
    "Mésencéphale atrophié « en colibri » à l’IRM : quelle maladie ?",
    ["Paralysie supranucléaire progressive"],
    ["Chutes précoces", "Regard vertical limité"],
    "Imagerie",
    "L’atrophie du mésencéphale avec pont conservé dessine un oiseau de profil.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Paralysie supranucléaire progressive", "Atrophie multisystématisée", "Maladie de Parkinson", "Hydrocéphalie")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-106-12", "106-01", "signes", "Maladie de Parkinson", "unique", 6,
    "Parkinson : quel trouble digestif peut précéder le tremblement ?",
    ["Constipation"],
    ["Alpha-synucléine intestinale", "Des années avant"],
    "Sémiologie",
    "L’hyposmie et la dépression précèdent aussi.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Constipation", "Diarrhée", "Vomissements bilieux", "Dysphagie aux liquides")))
C(Carte("v70-106-13", "106-01", "signes", "Maladie de Parkinson", "unique", 7,
    "Parkinson débutant : quel examen du bras à la marche ?",
    ["Perte du ballant"],
    ["Unilatéral", "Akinésie"],
    "Exploration",
    "Il s’observe dès la consultation, en faisant marcher le patient.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Perte du ballant", "Bras levé", "Agitation du bras", "Bras en croix")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-106-14", "106-01", "signes", "Parkinson", "unique", 7,
    "Parkinson débutant : quel trouble de l’humeur peut précéder le tremblement ?",
    ["Dépression"],
    ["Apathie, anxiété", "Années avant"],
    "Sémiologie",
    "Ne pas l’attribuer au seul choc de l’annonce.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Dépression", "Manie", "Délire de grandeur", "Labilité pseudobulbaire")))
C(Carte("v70-106-15", "106-02", "signes", "Parkinson", "unique", 7,
    "Visage du parkinsonien : combien de clignements par minute environ ?",
    ["Moins de 10"],
    ["Amimie", "Regard fixe"],
    "Nombre",
    "Normale : 15 à 20 par minute.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Moins de 10", "Environ 20", "Environ 40", "Plus de 60")))
C(Carte("v70-106-16", "106-04", "etiologies", "Syndrome parkinsonien", "unique", 7,
    "Syndrome parkinsonien prédominant aux jambes, HTA mal contrôlée : quelle cause ?",
    ["Vasculaire"],
    ["Marche à petits pas", "Lacunes à l’IRM"],
    "Étiologie",
    "Peu dopasensible.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Vasculaire", "Médicamenteuse", "Post-encéphalitique", "Toxique au manganèse")))
C(Carte("v70-106-17", "106-04", "medicaments", "Syndrome parkinsonien", "unique", 7,
    "Quel antiémétique provoque un syndrome parkinsonien ?",
    ["Métopimazine"],
    ["Phénothiazine", "Régresse en semaines à mois"],
    "Traitement",
    "Métoclopramide : même risque.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Métopimazine", "Ondansétron", "Dompéridone", "Dexaméthasone")))
C(Carte("v70-106-18", "106-06", "medicaments", "Parkinson", "unique", 7,
    "Parkinson fluctuant malgré les comprimés : quelle pompe sous-cutanée ?",
    ["Apomorphine"],
    ["Agoniste dopaminergique", "Nodules cutanés"],
    "Traitement",
    "Alternatives : lévodopa intestinale, stimulation cérébrale profonde.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Apomorphine", "Insuline", "Morphine", "Baclofène")))
C(Carte("v70-106-19", "106-10", "medicaments", "Parkinson", "unique", 6,
    "Lévodopa : avec quel inhibiteur est-elle toujours associée ?",
    ["Inhibiteur de la dopa-décarboxylase"],
    ["Carbidopa ou bensérazide", "Moins de nausées"],
    "Traitement",
    "Il ne passe pas la barrière hémato-encéphalique.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Inhibiteur de la dopa-décarboxylase", "Inhibiteur de la pompe à protons", "Inhibiteur de l’enzyme de conversion", "Inhibiteur de la xanthine oxydase")))
C(Carte("v70-106-20", "106-12", "signes", "Parkinson", "unique", 7,
    "Écriture de plus en plus petite : quel terme ?",
    ["Micrographie"],
    ["Akinésie", "Fin de ligne illisible"],
    "Sémiologie",
    "Demander une spirale et une phrase lors de l’examen.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Micrographie", "Agraphie", "Dysgraphie développementale", "Crampe de l’écrivain")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-106-21", "106-02", "signes", "Maladie de Parkinson", "unique", 7,
    "Maladie de Parkinson : quel sens s’altère des années avant ?",
    ["Odorat"],
    ["Hyposmie", "Sommeil paradoxal agité"],
    "Sémiologie",
    "Constipation également précoce.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Odorat", "Ouïe", "Goût seul", "Toucher")))
C(Carte("v70-106-22", "106-02", "signes", "Maladie de Parkinson", "unique", 7,
    "Maladie de Parkinson : que devient la voix ?",
    ["Faible et monotone"],
    ["Débit accéléré", "Orthophonie LSVT"],
    "Sémiologie",
    "Dysarthrie hypokinétique.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Faible et monotone", "Forte et aiguë", "Éraillée à la fatigue", "Nasonnée")))
C(Carte("v70-106-23", "106-09", "prises-en-charge", "Maladie de Parkinson", "unique", 7,
    "Parkinson : quel effet attendre d’indices visuels au sol ?",
    ["Déblocage de la marche"],
    ["Lignes, laser sur la canne", "Kinésithérapie"],
    "Prise en charge",
    "Contourne l’automatisme perdu.",
    ("HAS 2016 · Guide du parcours de soins maladie de Parkinson", "https://www.has-sante.fr"), saisie=unique("+Déblocage de la marche", "Arrêt du tremblement", "Baisse de la rigidité", "Sommeil meilleur")))
C(Carte("v70-106-24", "106-10", "medicaments", "Maladie de Parkinson", "unique", 7,
    "Lévodopa : à quel moment la prendre par rapport aux repas ?",
    ["À distance des protéines"],
    ["Compétition d’absorption", "30 minutes avant"],
    "Traitement",
    "Repas riche : effet diminué.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+À distance des protéines", "Avec un steak", "Pendant le dessert lacté", "Seulement au coucher")))
C(Carte("v70-106-25", "106-11", "etiologies", "Syndrome parkinsonien", "unique", 7,
    "Valproate au long cours : quelle complication motrice ?",
    ["Parkinsonisme réversible"],
    ["Sujet âgé", "Tremblement aussi"],
    "Étiologie",
    "Régresse en quelques mois après l’arrêt.",
    ("ANSM · Médicaments et syndromes parkinsoniens", "https://ansm.sante.fr"), saisie=unique("+Parkinsonisme réversible", "Hémiplégie", "Myopathie", "Dystonie définitive")))
C(Carte("v71-106-01", "106-08", "complications", "Agonistes dopaminergiques", "unique", 6,
    "Agoniste dopaminergique : quel trouble du comportement rechercher à chaque consultation ?",
    ["Trouble du contrôle des impulsions"],
    ["Jeu d’argent", "Achats compulsifs"],
    "Effet",
    "Jeu pathologique, hypersexualité, achats et prises alimentaires compulsifs : prévenir le patient et l’entourage, puis réduire ou arrêter l’agoniste.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Trouble du contrôle des impulsions", "Trouble obsessionnel de lavage", "Mutisme akinétique", "Phobie sociale")))
C(Carte("v71-106-02", "106-08", "medicaments", "Tremblement du jeune parkinsonien", "unique", 6,
    "Quelle classe réserve-t-on au tremblement parkinsonien avant 65 ans ?",
    ["Anticholinergiques"],
    ["Confusion, rétention d’urine", "Trihexyphénidyle"],
    "Classe",
    "On les évite chez l’âgé à cause de la mémoire.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Anticholinergiques", "Neuroleptiques", "Bêtabloquants", "Benzodiazépines")))
C(Carte("v71-106-03", "106-08", "medicaments", "Opéré à jeun", "unique", 7,
    "Par quoi remplace-t-on la lévodopa d’un parkinsonien qui ne peut rien avaler ?",
    ["Apomorphine"],
    ["Sous-cutanée", "Rotigotine en patch"],
    "Médicament",
    "Un arrêt brutal expose à un syndrome malin.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Apomorphine", "Halopéridol", "Métoclopramide", "Atropine")))
C(Carte("v71-106-04", "106-08", "medicaments", "Fin de dose", "unique", 7,
    "À quoi sert un inhibiteur de la COMT chez le parkinsonien ?",
    ["Prolonger la lévodopa"],
    ["Entacapone", "Urines orangées"],
    "Rôle",
    "On l’ajoute aux akinésies de fin de dose. L’IMAO-B agit de même.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Prolonger la lévodopa", "Remplacer la lévodopa", "Traiter la dépression", "Bloquer le tremblement")))
C(Carte("v71-106-05", "106-04", "maladies", "Tension et raideur", "unique", 6,
    "Quelle maladie associe parkinsonisme et chute de tension debout précoce ?",
    ["Atrophie multisystématisée"],
    ["Troubles urinaires", "Peu sensible à la lévodopa"],
    "Maladie",
    "Le stridor nocturne en est un signe de gravité.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Atrophie multisystématisée", "Paralysie supranucléaire", "Maladie de Parkinson", "Dégénérescence corticobasale")))
C(Carte("v71-106-06", "106-04", "maladies", "Main qui désobéit", "unique", 7,
    "Quelle maladie donne une main étrangère et une raideur d’un seul côté ?",
    ["Dégénérescence corticobasale"],
    ["Apraxie, myoclonies", "Asymétrie marquée"],
    "Maladie",
    "Les protéines tau y sont en cause.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Dégénérescence corticobasale", "Atrophie multisystématisée", "Hydrocéphalie", "Maladie de Huntington")))
C(Carte("v71-106-07", "106-04", "medicaments", "Antiémétique et raideur", "unique", 5,
    "Quelle classe cachée dans un antiémétique rend parkinsonien ?",
    ["Neuroleptique"],
    ["Métoclopramide, métopimazine", "Atteinte des deux côtés"],
    "Classe",
    "Des mois peuvent passer entre l’arrêt et la guérison.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Neuroleptique", "Antihistaminique H2", "Bêtabloquant", "Corticoïde")))
C(Carte("v71-106-08", "106-04", "maladies", "Cuivre et jeune", "unique", 5,
    "Quelle maladie du cuivre rend un jeune tremblant et dysarthrique ?",
    ["Maladie de Wilson"],
    ["Céruloplasmine", "Lampe à fente"],
    "Maladie",
    "Elle se traite : la rater est grave.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Maladie de Wilson", "Maladie de Gaucher", "Phénylcétonurie", "Goutte")))
C(Carte("v71-106-09", "106-04", "imagerie", "Scintigraphie normale", "unique", 7,
    "Quel examen distingue tremblement essentiel et maladie de Parkinson ?",
    ["DaTSCAN"],
    ["Transporteur de la dopamine", "Normal dans l’essentiel"],
    "Examen",
    "Il ne sépare pas Parkinson et autres maladies dégénératives.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+DaTSCAN", "IRM standard", "EEG", "Potentiels évoqués")))
C(Carte("v71-106-10", "106-05", "signes", "Lévodopa qui s’épuise", "unique", 5,
    "Quelle fluctuation survient quand l’effet de la lévodopa s’épuise ?",
    ["Akinésie de fin de dose"],
    ["Avant la prise suivante", "Fractionner les prises"],
    "Fluctuation",
    "On rapproche les prises ou on ajoute un inhibiteur de la COMT.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Akinésie de fin de dose", "Dyskinésie de milieu de dose", "Tremblement d’attitude", "Myoclonies")))
C(Carte("v71-106-11", "106-04", "maladies", "Il voit des enfants dans le salon", "unique", 3,
    "Quelle démence donne hallucinations visuelles, marche ralentie et vigilance variable ?",
    ["Maladie à corps de Lewy"],
    ["Sensibilité aux neuroleptiques", "Chutes"],
    "Maladie",
    "Les neuroleptiques peuvent y être mortels.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Maladie à corps de Lewy", "Maladie d’Alzheimer", "Démence vasculaire", "Dégénérescence frontotemporale")))
C(Carte("v71-106-12", "106-04", "etiologies", "Le bas du corps figé", "unique", 4,
    "Marche à petits pas, bras épargnés, lacunes à l’IRM : quelle origine ?",
    ["Vasculaire"],
    ["Leucoaraïose", "Peu sensible à la L-dopa"],
    "Origine",
    "La réponse à la L-dopa est faible.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Vasculaire", "Médicamenteuse", "Toxique", "Infectieuse")))
C(Carte("v71-106-13", "106-04", "medicaments", "Le sirop contre les nausées", "unique", 4,
    "Quel neuroleptique caché, prescrit pour vomir moins, raidit le sujet âgé ?",
    ["Métopimazine"],
    ["Phénothiazine", "Réversible à l’arrêt"],
    "Médicament",
    "Le métoclopramide expose au même effet.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Métopimazine", "Dompéridone", "Ondansétron", "Doxylamine")))
C(Carte("v71-106-14", "106-04", "imagerie", "Deux virgules dans le cerveau", "unique", 4,
    "Quel examen scintigraphique visualise les transporteurs de dopamine du striatum ?",
    ["DaTSCAN"],
    ["Ioflupane", "Aspect en virgule normal"],
    "Examen",
    "Il ne sépare pas Parkinson et syndromes parkinsoniens atypiques.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+DaTSCAN", "MIBG des surrénales", "Scintigraphie osseuse", "TEP à la choline")))
C(Carte("v71-106-15", "106-12", "maladies", "La main qui émiette", "unique", 1,
    "Pouce frottant l’index au repos, visage figé, marche à petits pas : quelle maladie ?",
    ["Maladie de Parkinson"],
    ["Asymétrique", "Sensible à la L-dopa"],
    "Maladie",
    "La réponse à la L-dopa conforte le diagnostic.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Maladie de Parkinson", "Tremblement essentiel", "Maladie de Huntington", "Chorée de Sydenham")))
C(Carte("v71-106-16", "106-12", "signes", "Le signe sans lequel rien", "unique", 1,
    "Tremblement sans lenteur du geste : quel signe manque pour un syndrome parkinsonien ?",
    ["Akinésie"],
    ["Décrément au tapotement des doigts", "Bradykinésie"],
    "Signe",
    "On la teste en faisant tapoter les doigts.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Akinésie", "Dysarthrie", "Ataxie", "Hyperréflexie")))
C(Carte("v71-106-17", "106-12", "signes", "Ça cède par crans", "unique", 1,
    "Poignet mobilisé passivement, résistance par à-coups réguliers : quel phénomène ?",
    ["Roue dentée"],
    ["Rigidité plastique", "Toutes les vitesses"],
    "Phénomène",
    "La spasticité donne plutôt une lame de canif.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Roue dentée", "Lame de canif", "Trépidation épileptoïde", "Réflexe tonique")))
C(Carte("v71-106-18", "106-12", "signes", "Occuper l’autre main", "unique", 2,
    "Raideur du poignet douteuse : que fait-on faire à l’autre bras ?",
    ["Manœuvre de Froment"],
    ["Geste controlatéral", "Rend la raideur évidente"],
    "Manœuvre",
    "Le patient dévisse une ampoule imaginaire de l’autre main.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Manœuvre de Froment", "Manœuvre de Barré", "Signe de Hoffmann", "Épreuve de Mingazzini")))
C(Carte("v71-106-19", "106-12", "signes", "Des pattes de mouche", "unique", 1,
    "Signature qui rétrécit au fil de la ligne : quel terme ?",
    ["Micrographie"],
    ["Akinésie du geste", "Faire écrire une phrase"],
    "Terme",
    "Faire écrire une phrase fait partie de l’examen.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Micrographie", "Agraphie", "Dysgraphie développementale", "Dyslexie")))
C(Carte("v71-106-20", "106-11", "prises-en-charge", "Un médicament en cause", "unique", 1,
    "Raideur et lenteur sous antipsychotique : quelle première mesure ?",
    ["Arrêter ou changer le neuroleptique"],
    ["Régression en semaines ou mois", "Avis psychiatrique"],
    "Mesure",
    "La régression peut prendre plusieurs mois.",
    ("ANSM · Médicaments et syndromes parkinsoniens", "https://ansm.sante.fr"), saisie=unique("+Arrêter ou changer le neuroleptique", "Ajouter de la lévodopa à forte dose", "Stimulation cérébrale profonde", "Doubler la posologie")))
C(Carte("v71-106-21", "106-11", "medicaments", "Sans passer la barrière", "unique", 1,
    "Quel antiémétique franchit peu la barrière hémato-encéphalique ?",
    ["Dompéridone"],
    ["ECG avant prescription", "Utile avec l’apomorphine"],
    "Molécule",
    "Son risque est l’allongement du QT.",
    ("ANSM · Médicaments et syndromes parkinsoniens", "https://ansm.sante.fr"), saisie=unique("+Dompéridone", "Métoclopramide injectable", "Alizapride", "Halopéridol")))
C(Carte("v71-106-22", "106-11", "medicaments", "Une NFS chaque semaine", "unique", 2,
    "Quel antipsychotique du parkinsonien impose une NFS hebdomadaire au début ?",
    ["Clozapine"],
    ["Faibles doses", "Agranulocytose"],
    "Molécule",
    "Son risque est l’agranulocytose.",
    ("ANSM · Médicaments et syndromes parkinsoniens", "https://ansm.sante.fr"), saisie=unique("+Clozapine", "Halopéridol en gouttes", "Olanzapine", "Rispéridone")))
C(Carte("v71-106-23", "106-11", "mecanismes", "Un effet commun", "unique", 2,
    "Métoclopramide, antipsychotiques : quelle action commune rend les patients raides ?",
    ["Effet antidopaminergique"],
    ["Récepteurs D2 du striatum", "Prolactine élevée"],
    "Action",
    "La prolactine monte par la même action.",
    ("ANSM · Médicaments et syndromes parkinsoniens", "https://ansm.sante.fr"), saisie=unique("+Effet antidopaminergique", "Blocage des récepteurs NMDA centraux", "Effet anticholinergique", "Effet sérotoninergique")))
C(Carte("v71-106-24", "106-11", "signes", "Des deux côtés d’emblée", "unique", 2,
    "Lenteur motrice d’origine médicamenteuse : quel profil l’oppose à la maladie de Parkinson ?",
    ["Akinéto-rigide symétrique"],
    ["Peu de tremblement de repos", "Installation rapide"],
    "Profil",
    "Le DaT-scan reste normal.",
    ("ANSM · Médicaments et syndromes parkinsoniens", "https://ansm.sante.fr"), saisie=unique("+Akinéto-rigide symétrique", "Tremblant et unilatéral", "Choréique", "Ataxique et dysarthrique")))
C(Carte("v71-106-25", "106-11", "medicaments", "Un antiépileptique à revoir", "unique", 3,
    "Quel effet moteur du valproate cède après son arrêt ?",
    ["Parkinsonisme réversible"],
    ["Sujet âgé", "Troubles cognitifs associés"],
    "Effet",
    "Des troubles cognitifs l’accompagnent souvent.",
    ("ANSM · Médicaments et syndromes parkinsoniens", "https://ansm.sante.fr"), saisie=unique("+Parkinsonisme réversible", "Chorée définitive et progressive", "Paralysie flasque", "Crampes")))
C(Carte("v71-106-26", "106-04", "imagerie", "Un striatum éteint", "unique", 2,
    "Scintigraphie des transporteurs de la dopamine : quelle maladie la rend anormale ?",
    ["Parkinson"],
    ["Dénervation présynaptique", "Putamen atteint d’abord"],
    "Maladie",
    "Elle est normale dans le tremblement essentiel.",
    ("MDS 2015 · Critères diagnostiques cliniques de la maladie de Parkinson", "https://doi.org/10.1002/mds.26424"), saisie=unique("+Parkinson", "Tremblement essentiel", "Tremblement psychogène", "Dystonie du poignet")))
C(Carte("v71-106-27", "106-09", "prises-en-charge", "Qui ne pas opérer", "unique", 2,
    "Électrodes intracérébrales dans le Parkinson : quel terrain y fait renoncer ?",
    ["Troubles cognitifs"],
    ["Bilan neuropsychologique", "Dépression sévère aussi"],
    "Terrain",
    "Un bilan neuropsychologique est donc obligatoire.",
    ("HAS 2016 · Guide du parcours de soins maladie de Parkinson", "https://www.has-sante.fr"), saisie=unique("+Troubles cognitifs", "Âge de 55 ans", "Fluctuations motrices", "Tremblement sévère")))
C(Carte("v71-106-28", "106-09", "prises-en-charge", "Parler plus fort", "unique", 1,
    "Hypophonie et micrographie parkinsoniennes : quel professionnel, quel soin ?",
    ["Rééducation orthophonique"],
    ["Méthode LSVT", "Déglutition travaillée aussi"],
    "Soin",
    "La méthode LSVT travaille l’intensité de la voix.",
    ("HAS 2016 · Guide du parcours de soins maladie de Parkinson", "https://www.has-sante.fr"), saisie=unique("+Rééducation orthophonique", "Injection de toxine dans les cordes vocales", "Thyroplastie", "Corticoïdes inhalés")))
C(Carte("v71-106-29", "106-09", "prises-en-charge", "Des bandes sur le carrelage", "unique", 3,
    "Lignes collées au sol d’un parkinsonien : quel effet recherché ?",
    ["Déblocage de la marche"],
    ["Freezing", "Laser sur la canne"],
    "Effet",
    "Un repère extérieur remplace le signal interne défaillant.",
    ("HAS 2016 · Guide du parcours de soins maladie de Parkinson", "https://www.has-sante.fr"), saisie=unique("+Déblocage de la marche", "Calme du tremblement", "Baisse de la tension", "Amélioration du sommeil")))
C(Carte("v71-106-30", "106-09", "medicaments", "Quand les comprimés ne suffisent plus", "unique", 2,
    "Blocages et dyskinésies invalidants à 58 ans, esprit intact : quelle technique proposer ?",
    ["Stimulation cérébrale profonde"],
    ["Noyau subthalamique", "Lévodopa encore efficace"],
    "Technique",
    "Le noyau subthalamique est la cible habituelle.",
    ("HAS 2016 · Guide du parcours de soins maladie de Parkinson", "https://www.has-sante.fr"), saisie=unique("+Stimulation cérébrale profonde", "Électroconvulsivothérapie", "Pallidotomie bilatérale", "Greffe de moelle")))
