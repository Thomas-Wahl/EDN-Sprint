"""Item 131 · Troubles de la marche et de l’équilibre, chutes du sujet âgé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEG = ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org")
HAS = ("HAS · Évaluation et prise en charge des personnes âgées faisant des chutes répétées (2009)", "https://www.has-sante.fr")
CEN = ("Collège des enseignants de neurologie (CEN) · Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr")

LOT = Lot(items=[131], theme={131: "geriatrie"}, icone={131: "cane"}, etiquette={131: "Marche et chutes"})
C = LOT.cartes.append

C(Carte("tme-systemes", "131-01", "mecanismes", "Systèmes de l’équilibre", "match", 3,
    "Associez chaque système de l’équilibre à sa fonction.",
    ["Otolithes → accélérations linéaires et gravité"],
    ["Vestibule", "Proprioception"],
    "Physiologie de l’équilibre",
    "L’équilibre repose sur des afférences (vision ; système vestibulaire : canaux semi-circulaires pour les accélérations angulaires, otolithes utricule et saccule pour les accélérations linéaires et la gravité ; proprioception : fuseaux neuromusculaires et récepteurs articulaires, voies cordonnales postérieures ; sensibilité plantaire), intégrées par le tronc cérébral, le cervelet et les noyaux gris, et sur des effecteurs : système antigravitaire (tonus des muscles extenseurs maintenant la station debout) et réactions d’adaptation posturale (ajustements anticipatoires avant un mouvement, réactions parachute et de rattrapage).",
    CEN, saisie=appariement(("Canaux semi-circulaires", "Accélérations angulaires de la tête"), ("Otolithes", "Accélérations linéaires et gravité"), ("Fuseaux neuromusculaires", "Proprioception"), ("Muscles extenseurs", "Système antigravitaire"))))
C(Carte("tme-vieillissement", "131-02", "signes", "Marche et vieillissement", "multi", 2,
    "Quelles modifications de la marche sont liées au vieillissement normal ?",
    ["Ralentissement, pas raccourcis, double appui allongé"],
    ["Phase d’appui", "Polygone"],
    "Marche du sujet âgé",
    "Le vieillissement modifie la marche : diminution de la vitesse et de la longueur du pas, augmentation du temps de double appui, élargissement modéré du polygone de sustentation, diminution du ballant des bras et de la hauteur du pas, légère antéflexion du tronc, diminution des réactions d’adaptation posturale et des réactions parachutes, coût attentionnel accru (difficulté en double tâche). Une marche franchement pathologique (petits pas, freezing, élargissement majeur) n’est pas « due à l’âge » et doit faire chercher une cause.",
    CNEG, saisie=multiple("+Diminution de la vitesse de marche", "+Pas plus courts", "+Temps de double appui allongé", "+Moins bonnes performances en double tâche", "Freezing de la marche", "Marche ataxique")))
C(Carte("tme-tests", "131-03", "seuils", "Tests de marche et de posture", "match", 2,
    "Associez chaque test à son seuil péjoratif.",
    ["Appui unipodal → < 5 secondes"],
    ["Timed Up and Go", "Vitesse"],
    "Tests de marche",
    "Tests simples prédictifs du risque de chute : appui unipodal (anormal si < 5 secondes), Timed Up and Go (se lever d’une chaise, marcher 3 mètres, faire demi-tour, revenir s’asseoir : anormal au-delà de 20 secondes, risque de chute dès 13-14 secondes), vitesse de marche (< 0,8 m/s : fragilité), test « stops walking when talking » (arrêt de la marche pour parler), poussée sternale, échelle de Tinetti (équilibre et marche), test de lever de chaise 5 fois.",
    HAS, saisie=appariement(("Appui unipodal", "Moins de 5 secondes"), ("Timed Up and Go", "Plus de 20 secondes"), ("Vitesse de marche", "Moins de 0,8 m/s"))))
C(Carte("tme-marches", "131-04", "signes", "Troubles de la marche", "match", 1,
    "Associez chaque marche pathologique à sa cause.",
    ["Steppage → paralysie des releveurs du pied"],
    ["Ataxie", "Fauchage"],
    "Troubles de la marche",
    "Steppage : paralysie des releveurs du pied (neuropathie du sciatique poplité externe, L5). Fauchage : hémiplégie spastique (membre inférieur en extension, décrivant un arc). Marche ataxique cérébelleuse : élargissement du polygone, festonnement, non aggravée par la fermeture des yeux. Ataxie proprioceptive : marche talonnante, aggravée yeux fermés, Romberg positif. Marche parkinsonienne : petits pas, perte du ballant, freezing, demi-tour décomposé. Marche dandinante : myopathie (faiblesse des fessiers). Marche à petits pas avec élargissement et magnétisme : atteinte sous-cortico-frontale (lacunes, hydrocéphalie à pression normale).",
    CEN, saisie=appariement(("Steppage", "Paralysie des releveurs du pied"), ("Fauchage", "Hémiplégie spastique"), ("Marche talonnante aggravée yeux fermés", "Atteinte proprioceptive"), ("Marche dandinante", "Myopathie proximale"), ("Petits pas avec freezing", "Syndrome parkinsonien"))))
C(Carte("tme-chute-def", "131-05", "maladies", "Définition d’une chute", "truefalse", 1,
    "Définitions HAS de la chute : vrai ou faux ?",
    ["Chutes répétées : au moins 2 en 12 mois"],
    ["Involontaire", "12 mois"],
    "Définition de la chute",
    "Chute (HAS) : action de tomber ou de glisser au sol, indépendamment de sa volonté, ou se retrouver involontairement dans une position de niveau inférieur par rapport à sa position de départ. Chutes répétées : survenue d’au moins deux chutes sur une période de 12 mois. La chute est un marqueur de fragilité et un signal d’alerte justifiant une évaluation, même sans traumatisme.",
    HAS, saisie=vrai_faux("V La chute est involontaire | La chute est volontaire", "V Se retrouver assis par terre en glissant d’un fauteuil est une chute | Se retrouver assis par terre en glissant d’un fauteuil n’est pas une chute", "V On parle de chutes répétées à partir de 2 chutes en 12 mois | On parle de chutes répétées à partir de 4 chutes en 12 mois", "F Une chute sans blessure ne justifie pas d’évaluation | Une chute sans blessure justifie une évaluation", "F Il faut 3 chutes en 6 mois pour parler de chutes répétées")))
C(Carte("tme-troubles-age", "131-06", "maladies", "Troubles de la marche du sujet âgé", "multi", 2,
    "Quelles causes de trouble de la marche sont fréquentes chez le sujet âgé ?",
    ["Sous-cortico-frontale, Parkinson, HPN, neuropathie, arthrose"],
    ["Triade de Hakim", "Multifactoriel"],
    "Troubles de la marche du sujet âgé",
    "Chez le sujet âgé, les troubles de la marche sont souvent multifactoriels : atteinte sous-cortico-frontale vasculaire (leucopathie, lacunes : petits pas, élargissement, rétropulsion, difficulté d’initiation), hydrocéphalie à pression normale (triade marche, troubles cognitifs, troubles urinaires), syndrome parkinsonien (idiopathique ou iatrogène), neuropathie périphérique (diabète), myélopathie cervicarthrosique, arthrose des membres inférieurs, sarcopénie, troubles visuels, déficit vestibulaire, troubles du pied, iatrogénie (psychotropes).",
    CNEG, saisie=multiple("+Atteinte sous-cortico-frontale vasculaire", "+Hydrocéphalie à pression normale", "+Syndrome parkinsonien iatrogène", "+Myélopathie cervicarthrosique", "Sclérose en plaques débutante", "Myasthénie oculaire")))
C(Carte("tme-facteurs", "131-07", "etiologies", "Facteurs de risque de chute", "sort", 1,
    "Classez chaque facteur de chute : prédisposant ou précipitant ?",
    ["Hypotension orthostatique → précipitant"],
    ["Terrain", "Circonstance"],
    "Facteurs de risque",
    "Facteurs prédisposants (liés au terrain) : âge > 80 ans, sexe féminin, antécédents de chute, troubles de la marche et de l’équilibre, sarcopénie, troubles cognitifs, dépression, troubles visuels, pathologies neurologiques et ostéoarticulaires, polymédication et psychotropes, dénutrition. Facteurs précipitants (au moment de la chute) : cardiovasculaires (hypotension orthostatique, trouble du rythme ou de conduction, syncope), neurologiques (AVC, crise), métaboliques (hypoglycémie, hyponatrémie), infection, environnementaux (tapis, éclairage, obstacles, sol glissant, chaussures inadaptées).",
    HAS, saisie=tri("Prédisposant", "Précipitant",
        a=["Antécédent de chute", "Troubles cognitifs", "Prise de benzodiazépines au long cours", "Sarcopénie"],
        b=["Hypotension orthostatique", "Hypoglycémie", "Tapis glissant", "Bloc atrioventriculaire paroxystique"])))
C(Carte("tme-epidemio", "131-08", "sante-publique", "Fréquence et complications des chutes", "truefalse", 2,
    "Épidémiologie des chutes du sujet âgé : vrai ou faux ?",
    ["Un tiers des plus de 65 ans chute chaque année"],
    ["Fréquence", "Fracture"],
    "Épidémiologie",
    "Environ un tiers des personnes de plus de 65 ans et la moitié des plus de 80 ans chutent au moins une fois par an. Les chutes sont la première cause de décès accidentel après 65 ans (environ 10 000 décès par an en France). Environ 5 % des chutes entraînent une fracture (col du fémur, poignet, bassin, vertèbres), 1 à 2 % une fracture de l’extrémité supérieure du fémur. La majorité des chutes sont sans traumatisme grave mais exposent au syndrome post-chute et à la perte d’autonomie.",
    CNEG, saisie=vrai_faux("V Un tiers des plus de 65 ans chutent chaque année | Deux tiers des plus de 65 ans chutent chaque année", "V Les chutes sont la première cause de décès accidentel après 65 ans | Les chutes sont une cause rare de décès accidentel après 65 ans", "V La plupart des chutes ne provoquent pas de fracture", "F Plus de la moitié des chutes entraînent une fracture | Moins de 10 % des chutes entraînent une fracture", "F Les chutes concernent surtout les moins de 70 ans | Les chutes deviennent plus fréquentes avec l’âge")))
C(Carte("tme-gravite", "131-09", "signes", "Signes de gravité d’une chute", "multi", 1,
    "Quels éléments font la gravité d’une chute chez le sujet âgé ?",
    ["Traumatisme, station au sol prolongée, cause grave, récidive"],
    ["Sol", "Relever"],
    "Signes de gravité",
    "Gravité liée aux conséquences : traumatisme (fracture, traumatisme crânien surtout sous anticoagulant, hématome), station au sol prolongée (plus d’une heure : rhabdomyolyse, hypothermie, déshydratation, escarres, pneumopathie d’inhalation), incapacité à se relever seul, syndrome post-chute. Gravité liée à la cause : malaise ou syncope, AVC, trouble du rythme, sepsis. Gravité liée au terrain : chutes répétées, ostéoporose, anticoagulants, isolement social.",
    HAS, saisie=multiple("+Station au sol de plus d’une heure", "+Incapacité à se relever seul", "+Traumatisme crânien sous anticoagulant", "+Chute précédée d’une perte de connaissance", "Chute sans conséquence avec relevé immédiat", "Chute sur un tapis sans douleur")))
C(Carte("tme-imagerie-objectif", "131-10", "imagerie", "Objectifs de l’imagerie après une chute", "sort", 2,
    "Classez chaque examen d’imagerie : objectif traumatique ou étiologique ?",
    ["Radiographie de hanche → traumatique"],
    ["Conséquences", "Cause"],
    "Objectif de l’imagerie",
    "L’imagerie a deux objectifs. Traumatique : rechercher les conséquences de la chute (radiographies orientées par la clinique : bassin, hanche, poignet, rachis ; scanner cérébral en cas de traumatisme crânien chez un patient sous anticoagulant ou avec signes neurologiques, scanner si fracture non vue sur les radiographies). Étiologique : rechercher la cause d’un trouble de la marche ou de l’équilibre (IRM cérébrale pour une atteinte vasculaire, une hydrocéphalie à pression normale, une tumeur ; IRM médullaire pour une myélopathie).",
    CNEG, saisie=tri("Traumatique", "Étiologique",
        a=["Radiographie du bassin et de la hanche", "Scanner cérébral après un choc sous anticoagulant", "Radiographie du poignet douloureux"],
        b=["IRM cérébrale pour une hydrocéphalie à pression normale", "IRM médullaire cervicale pour une myélopathie"])))
C(Carte("tme-bilan-gravite", "131-11", "biologie", "Bilan de gravité après une chute", "multi", 2,
    "Patiente retrouvée au sol depuis la nuit : quels examens biologiques de gravité ?",
    ["CPK, créatinine, ionogramme, glycémie"],
    ["Rhabdomyolyse", "Déshydratation"],
    "Bilan de gravité",
    "Après une station au sol prolongée : CPK (rhabdomyolyse), créatinine et ionogramme (insuffisance rénale aiguë, hyperkaliémie, déshydratation), glycémie, NFS, CRP (infection), température (hypothermie), ECG (trouble du rythme, hyperkaliémie), recherche d’escarres et de pneumopathie d’inhalation. Associer le bilan traumatique (imagerie) et le bilan étiologique (ECG, glycémie, hypotension orthostatique).",
    CNEG, saisie=multiple("+CPK", "+Créatinine et kaliémie", "+Glycémie", "+ECG", "Dosage de la PTH en urgence", "Dosage de la TSH en urgence")))
C(Carte("tme-post-chute", "131-12", "signes", "Syndrome post-chute", "multi", 1,
    "Quels signes définissent le syndrome post-chute ?",
    ["Rétropulsion, peur de tomber, marche à petits pas"],
    ["Posture en arrière", "Urgence gériatrique"],
    "Syndrome post-chute",
    "Le syndrome post-chute est une urgence gériatrique, survenant dans les jours suivant une chute, même sans traumatisme. Composante motrice : rétropulsion en position assise et debout (le patient se rejette en arrière), difficulté à se lever, marche à petits pas avec élargissement du polygone, appui talonnier, flexion des genoux, disparition des réactions parachutes. Composante psychologique : peur intense de tomber, anxiété, sidération, refus de marcher. Sans prise en charge rapide (verticalisation, kinésithérapie, réassurance), il conduit à la grabatisation (syndrome de désadaptation psychomotrice).",
    CNEG, saisie=multiple("+Rétropulsion", "+Peur de tomber", "+Marche à petits pas avec élargissement", "+Disparition des réactions parachutes", "Hypertonie extrapyramidale en roue dentée", "Hyperréflexie avec clonus")))
C(Carte("tme-consequences", "131-13", "complications", "Conséquences des chutes", "multi", 2,
    "Quelles conséquences psychosociales peuvent suivre une chute chez le sujet âgé ?",
    ["Peur de tomber, restriction d’activité, institutionnalisation"],
    ["Spirale", "Autonomie"],
    "Conséquences médicales et psychosociales",
    "Conséquences : traumatiques (fractures, hématomes), liées à la station au sol, syndrome post-chute, mais surtout peur de tomber, restriction des activités, isolement social, dépression, perte de confiance, déconditionnement physique et sarcopénie, entraînant de nouvelles chutes (spirale de la chute), perte d’autonomie, entrée en institution, hausse de la mortalité. L’entourage peut renforcer la restriction par surprotection.",
    CNEG, saisie=multiple("+Peur de tomber", "+Restriction des activités", "+Isolement social", "+Entrée en institution", "Amélioration de l’autonomie", "Reprise d’activités sportives")))
C(Carte("tme-urgences", "131-14", "complications", "Conséquences urgentes d’une chute", "match", 1,
    "Associez chaque conséquence urgente à son contexte.",
    ["Station au sol prolongée → rhabdomyolyse"],
    ["Fémur", "Anticoagulant"],
    "Conséquences urgentes",
    "Urgences après une chute : fracture de l’extrémité supérieure du fémur (raccourcissement et rotation externe du membre, impotence), hématome sous-dural (traumatisme crânien, surtout sous anticoagulant ou antiagrégant : parfois retardé), rhabdomyolyse et insuffisance rénale aiguë (station au sol prolongée), hypothermie, déshydratation, pneumopathie d’inhalation, escarres, syndrome post-chute. Rechercher aussi la cause urgente de la chute (syncope, AVC, sepsis).",
    CNEG, saisie=appariement(("Membre raccourci en rotation externe", "Fracture du col du fémur"), ("Céphalées après chute sous AVK", "Hématome sous-dural"), ("Nuit passée au sol", "Rhabdomyolyse"), ("Rétropulsion et refus de marcher", "Syndrome post-chute"))))
C(Carte("tme-hto-def", "131-15", "seuils", "Définition de l’hypotension orthostatique", "single", 1,
    "Comment définit-on l’hypotension orthostatique ?",
    ["Baisse ≥ 20 mmHg PAS ou ≥ 10 PAD en 3 min"],
    ["Trois minutes", "Systolique"],
    "Définition de l’HTO",
    "Hypotension orthostatique : diminution de la pression artérielle systolique d’au moins 20 mmHg et/ou de la diastolique d’au moins 10 mmHg dans les 3 minutes suivant le passage en position debout, après 5 minutes de repos en décubitus, symptomatique ou non. L’absence d’accélération de la fréquence cardiaque oriente vers une dysautonomie. La mesure se fait à 1, 2 et 3 minutes.",
    CNEG, saisie=unique("+Baisse PAS ≥ 20 ou PAD ≥ 10 en 3 min", "Baisse de la PAS ≥ 10 mmHg en 10 minutes", "PAS inférieure à 90 mmHg couché", "Accélération du pouls de 30 battements/min debout")))
C(Carte("tme-hto-age", "131-16", "mecanismes", "HTO et vieillissement", "multi", 3,
    "Quels facteurs favorisent l’hypotension orthostatique avec l’âge ?",
    ["Baroréflexe émoussé, rigidité artérielle, moindre soif"],
    ["Régulation tensionnelle", "Hydratation"],
    "Facteurs favorisants",
    "Avec l’âge : diminution de la sensibilité du baroréflexe, rigidité artérielle, moindre remplissage ventriculaire (dysfonction diastolique), diminution de la sensation de soif et de la capacité rénale à retenir le sodium (risque de déshydratation), dysautonomie fréquente (diabète, maladie de Parkinson), polymédication (antihypertenseurs, diurétiques, psychotropes), déconditionnement et alitement, période postprandiale (hypotension postprandiale).",
    CNEG, saisie=multiple("+Baroréflexe moins sensible", "+Rigidité artérielle", "+Diminution de la sensation de soif", "+Polymédication", "Augmentation de la sécrétion de rénine", "Augmentation de la sensibilité du baroréflexe")))
C(Carte("tme-hto-causes", "131-17", "etiologies", "Causes d’hypotension orthostatique", "multi", 1,
    "Quelles causes d’hypotension orthostatique rechercher ?",
    ["Médicaments, hypovolémie, dysautonomie"],
    ["Iatrogénie", "Dysautonomie"],
    "Causes d’HTO",
    "Causes : médicamenteuses (les plus fréquentes : diurétiques, antihypertenseurs, alpha-bloquants urologiques, dérivés nitrés, L-dopa et agonistes dopaminergiques, neuroleptiques, antidépresseurs tricycliques, benzodiazépines), hypovolémie (déshydratation, hémorragie, diarrhée), dysautonomies (diabète, maladie de Parkinson, atrophie multisystématisée, amylose, alcoolisme), insuffisance surrénale, alitement prolongé et déconditionnement, anémie.",
    CNEG, saisie=multiple("+Diurétiques", "+Alpha-bloquants urologiques", "+Déshydratation", "+Neuropathie autonome diabétique", "+Maladie de Parkinson", "Hyperthyroïdie")))
C(Carte("tme-hto-pec", "131-18", "prises-en-charge", "Prise en charge de l’HTO", "order", 2,
    "Classez les mesures de prise en charge de l’HTO dans l’ordre de mise en œuvre.",
    ["Réviser les médicaments, mesures physiques, puis médicament"],
    ["Iatrogénie", "Midodrine"],
    "Prise en charge de l’HTO",
    "1) Rechercher et corriger la cause : réévaluer et réduire les médicaments hypotenseurs, corriger une hypovolémie. 2) Mesures non médicamenteuses : lever progressif en plusieurs temps, surélévation de la tête du lit, hydratation suffisante, éviter les repas copieux et la chaleur, contention élastique des membres inférieurs (ou abdominale), activité physique. 3) En cas d’échec et d’HTO symptomatique invalidante : traitement médicamenteux (midodrine, fludrocortisone), en surveillant l’HTA couchée.",
    CNEG, saisie=ordre("Réévaluer les médicaments hypotenseurs", "Lever progressif et contention veineuse", "Midodrine si échec")))
C(Carte("tme-imagerie-indic", "131-19", "imagerie", "Indications de l’imagerie devant un trouble de la marche", "multi", 2,
    "Quand une IRM cérébrale est-elle indiquée devant un trouble de la marche du sujet âgé ?",
    ["Signes neurologiques, troubles cognitifs, suspicion d’HPN"],
    ["Triade de Hakim", "Examen neurologique"],
    "Indications de l’imagerie",
    "L’imagerie cérébrale (IRM de préférence, scanner à défaut) est indiquée devant un trouble de la marche inexpliqué avec signes neurologiques focaux, syndrome frontal ou sous-cortical, troubles cognitifs, suspicion d’hydrocéphalie à pression normale (triade de Hakim-Adams), aggravation rapide. IRM médullaire si syndrome pyramidal des membres inférieurs, signes de myélopathie cervicale. Radiographies orientées si douleurs ostéoarticulaires. L’imagerie n’est pas systématique devant une chute simple d’explication évidente.",
    CEN, saisie=multiple("+Suspicion d’hydrocéphalie à pression normale", "+Signes neurologiques focaux", "+Troubles cognitifs associés", "+Syndrome pyramidal des membres inférieurs", "Chute mécanique sur un tapis sans autre signe", "Arthrose du genou connue")))
C(Carte("tme-autres-examens", "131-20", "biologie", "Autres examens après une chute", "multi", 2,
    "Quels autres examens réaliser chez un patient âgé chuteur ?",
    ["ECG, glycémie, ionogramme, vitamine D, B12"],
    ["Étiologique", "Ostéoporose"],
    "Autres examens complémentaires",
    "Selon l’orientation : ECG (trouble du rythme ou de conduction), glycémie, NFS, ionogramme (hyponatrémie), créatinine (adaptation des médicaments), calcémie, albuminémie (dénutrition), 25-OH vitamine D (carence, fréquente), vitamine B12 (neuropathie), TSH, Holter ECG si malaise ou syncope, ostéodensitométrie si fracture ou facteur de risque d’ostéoporose, bilan visuel, audition. Les examens ne sont pas systématiques mais guidés par l’évaluation clinique.",
    CNEG, saisie=multiple("+ECG", "+Natrémie", "+25-OH vitamine D", "+Ostéodensitométrie si risque d’ostéoporose", "EEG", "Coloscopie")))
C(Carte("tme-prevention", "131-21", "prises-en-charge", "Prévention des récidives de chute", "multi", 1,
    "Quelles mesures recommande la HAS pour prévenir les récidives de chute ?",
    ["Activité physique, révision des médicaments, domicile adapté"],
    ["Multifactoriel", "Environnement"],
    "Prévention des récidives",
    "Prise en charge multifactorielle et personnalisée (HAS 2009) : rééducation et activité physique régulière (équilibre, renforcement musculaire), révision des médicaments (arrêt ou réduction des psychotropes et des hypotenseurs inutiles), traitement de l’hypotension orthostatique, aménagement du domicile (visite d’un ergothérapeute : éclairage, tapis, barres d’appui), chaussage adapté, correction de la vision, traitement de l’ostéoporose et supplémentation en vitamine D si carence, téléalarme, apprentissage du relever du sol, aides techniques à la marche, prise en charge de la dénutrition et de la peur de tomber.",
    HAS, saisie=multiple("+Programme d’exercices d’équilibre", "+Réduction des psychotropes", "+Visite du domicile par un ergothérapeute", "+Apprentissage du relever du sol", "Contention au lit la nuit", "Prescription d’une benzodiazépine pour dormir")))
C(Carte("tme-kine", "131-22", "prises-en-charge", "Kinésithérapie du sujet âgé chuteur", "truefalse", 2,
    "Kinésithérapie du sujet âgé chuteur : vrai ou faux ?",
    ["Équilibre, renforcement, relever du sol"],
    ["Relever", "Durée"],
    "Kinésithérapie",
    "La kinésithérapie du chuteur associe : travail de l’équilibre statique et dynamique (y compris en double tâche), renforcement musculaire des membres inférieurs, travail de la marche et des transferts, apprentissage du relever du sol (et de la conduite à tenir en cas de chute), adaptation des aides techniques, travail sur la peur de tomber. Elle doit être précoce, progressive, régulière et prolongée (plusieurs mois, relayée par une activité physique adaptée), car les bénéfices disparaissent à l’arrêt.",
    HAS, saisie=vrai_faux("V Elle inclut l’apprentissage du relever du sol | Elle n’inclut pas l’apprentissage du relever du sol", "V Elle associe équilibre et renforcement musculaire | Elle se limite au renforcement musculaire sans travail d’équilibre", "V Ses bénéfices nécessitent une poursuite prolongée", "F Elle est contre-indiquée après une chute récente | Elle est indiquée après une chute récente", "F Dix séances suffisent pour un effet durable")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tme-chute-def": "edn-131-05-v58",
    "tme-hto-def": "edn-131-15-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 13) ---
C(Carte("tme-b-urg1", "131-14", "complications", "Chute sous anticoagulant", "single", 4,
    "Chute avec choc crânien sous AVK : examen urgent ?",
    ["Scanner cérébral"],
    ["Hématome", "Risque hémorragique"],
    "Imagerie",
    "Toute chute avec traumatisme crânien chez un patient sous anticoagulant ou antiagrégant impose un scanner cérébral rapide (hématome sous-dural ou intracérébral), même si l’examen est rassurant.",
    HAS, saisie=unique("+Scanner cérébral", "Radiographie du crâne", "EEG", "Surveillance à domicile sans imagerie")))
C(Carte("tme-b-urg2", "131-14", "complications", "Station au sol prolongée", "multiple", 5,
    "Conséquences d’un séjour prolongé au sol après chute ?",
    ["Rhabdomyolyse", "Insuffisance rénale aiguë", "Pneumopathie d’inhalation", "Hypothermie"],
    ["CPK", "Déshydratation"],
    "Complications",
    "Station au sol prolongée (> 1 h) : rhabdomyolyse (CPK), insuffisance rénale aiguë, déshydratation, hypothermie, escarres, pneumopathie d’inhalation ; c’est aussi un facteur de gravité et de syndrome post-chute.",
    HAS, saisie=multiple("+Rhabdomyolyse", "+Insuffisance rénale aiguë", "+Pneumopathie d’inhalation", "+Hypothermie", "Hypercalcémie", "Thrombopénie")))
C(Carte("tme-b-urg3", "131-14", "complications", "Impotence après chute", "single", 4,
    "Impotence de hanche après chute du sujet âgé : premier diagnostic ?",
    ["Fracture du col fémoral"],
    ["Rotation externe", "Raccourcissement"],
    "Lésion",
    "Une impotence fonctionnelle après chute fait rechercher une fracture de l’extrémité supérieure du fémur (rotation externe, raccourcissement), urgence chirurgicale du sujet âgé.",
    HAS, saisie=unique("+Fracture du col fémoral", "Tendinite du moyen fessier", "Coxarthrose", "Méralgie paresthésique")))
C(Carte("tme-b-spc1", "131-12", "maladies", "Syndrome post-chute", "truefalse", 4,
    "Syndrome post-chute : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Urgence", "Rétropulsion"],
    "Gériatrie",
    "Le syndrome post-chute est une urgence gériatrique : dans les jours suivant une chute, même sans traumatisme, apparaissent rétropulsion assise, marche à petits pas, peur de tomber. Sans prise en charge rapide (verticalisation, kinésithérapie), il évolue vers la désadaptation psychomotrice et la grabatisation.",
    CNEG, saisie=vrai_faux("V C’est une urgence gériatrique | C’est une situation sans urgence, à revoir en consultation", "V Il peut survenir même sans traumatisme | Il suppose une fracture", "V Il comporte une rétropulsion en position assise | Il comporte une antépulsion en position assise", "V Il survient dans les jours suivant la chute | Il survient des mois après la chute")))
C(Carte("tme-b-spc2", "131-12", "maladies", "Évolution du syndrome post-chute", "single", 5,
    "Syndrome post-chute non pris en charge : évolution ?",
    ["Désadaptation psychomotrice"],
    ["Grabatisation", "Perte d’autonomie"],
    "Évolution",
    "Sans verticalisation et rééducation précoces, le syndrome post-chute évolue vers le syndrome de désadaptation psychomotrice et la grabatisation.",
    CNEG, saisie=unique("+Désadaptation psychomotrice", "Guérison spontanée en quelques jours", "Maladie de Parkinson", "Hydrocéphalie")))
C(Carte("tme-b-spc3", "131-12", "prises-en-charge", "Traitement du syndrome post-chute", "single", 4,
    "Syndrome post-chute : mesure principale ?",
    ["Verticalisation précoce"],
    ["Kinésithérapie", "Peur de tomber"],
    "Traitement",
    "Prise en charge : verticalisation et remise à la marche précoces, kinésithérapie, travail du relever du sol, prise en charge de la peur de tomber.",
    CNEG, saisie=unique("+Verticalisation précoce", "Repos au lit prolongé", "Benzodiazépine au coucher", "Contention au fauteuil")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("tme-n-grv1", "131-09", "signes", "Gravité d’une chute", "multiple", 4,
    "Chute du sujet âgé : signes de gravité ?",
    ["Station au sol prolongée", "Chutes répétées", "Syndrome post-chute"],
    ["Conséquences", "Récidive"],
    "Gravité",
    "Gravité liée aux conséquences (fracture, station au sol prolongée avec rhabdomyolyse, pneumopathie d’inhalation, syndrome post-chute), à la cause (trouble du rythme, AVC) et au terrain (chutes répétées, isolement social, ostéoporose, anticoagulants).",
    CNEG, saisie=multiple("+Station au sol prolongée", "+Chutes répétées", "+Syndrome post-chute", "Chute de sa hauteur", "Âge de 75 ans")))
C(Carte("tme-n-grv2", "131-09", "complications", "Station au sol prolongée", "multiple", 4,
    "Station au sol prolongée : complications ?",
    ["Rhabdomyolyse", "Hypothermie", "Inhalation", "Escarres"],
    ["Heure", "Relevé"],
    "Complications",
    "Station au sol > 1 h : rhabdomyolyse et insuffisance rénale, hypothermie, déshydratation, pneumopathie d’inhalation, escarres ; marqueur de gravité.",
    CNEG, saisie=multiple("+Rhabdomyolyse", "+Hypothermie", "+Inhalation", "+Escarres", "Hyperthermie", "Hypercalcémie")))
C(Carte("tme-n-grv3", "131-09", "signes", "Syndrome post-chute", "single", 4,
    "Syndrome post-chute : signe typique ?",
    ["Rétropulsion"],
    ["Peur", "Marche"],
    "Signe",
    "Syndrome post-chute : peur de tomber, rétropulsion, marche à petits pas, élargissement du polygone ; urgence gériatrique (kinésithérapie précoce).",
    CNEG, saisie=unique("+Rétropulsion", "Antépulsion avec festination", "Steppage bilatéral", "Marche en fauchant")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("tme-m-mar1", "131-06", "signes", "Troubles de la marche du sujet âgé", "multiple", 5,
    "Sujet âgé : causes de troubles de la marche ?",
    ["Arthrose des membres inférieurs", "Parkinson", "Hydrocéphalie à pression normale", "Neuropathie"],
    ["Multifactoriel", "Équilibre"],
    "Causes",
    "Chez le sujet âgé, les troubles de la marche sont souvent multifactoriels : arthrose des membres inférieurs, neuropathie, syndrome parkinsonien, lésions vasculaires, troubles cognitifs, hydrocéphalie à pression normale (triade marche à petits pas avec difficulté d’initiation, troubles cognitifs, troubles urinaires), iatrogénie.",
    CNEG, saisie=multiple("+Arthrose des membres inférieurs", "+Parkinson", "+Hydrocéphalie à pression normale", "+Neuropathie", "Hypertension artérielle contrôlée", "Cataracte opérée")))
C(Carte("tme-m-mar2", "131-06", "signes", "Hydrocéphalie à pression normale", "multiple", 5,
    "Hydrocéphalie à pression normale : triade ?",
    ["Troubles de la marche", "Troubles cognitifs", "Troubles urinaires"],
    ["Adams", "Ventricules"],
    "Triade",
    "Triade d’Adams et Hakim : troubles de la marche (petits pas, difficulté d’initiation), troubles cognitifs sous-corticofrontaux, troubles urinaires (urgences, incontinence).",
    CEN, saisie=multiple("+Troubles de la marche", "+Troubles cognitifs", "+Troubles urinaires", "Céphalées matinales", "Œdème papillaire")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("tme-r-hto1", "131-18", "prises-en-charge", "Hypotension orthostatique : traitement", "multiple", 4,
    "Hypotension orthostatique : mesures ?",
    ["Corriger la cause", "Contention élastique", "Lever progressif", "Surélévation de la tête du lit"],
    ["Hypovolémie", "Repas"],
    "Traitement",
    "1) Rechercher et corriger la cause : hypovolémie, médicaments (antihypertenseurs, alphabloquants, psychotropes). 2) Mesures : lever progressif, contention élastique des membres inférieurs, surélévation de la tête du lit, éviter les repas copieux, hydratation ; midodrine en dernier recours.",
    CNEG, saisie=multiple("+Corriger la cause", "+Contention élastique", "+Lever progressif", "+Surélévation de la tête du lit", "Repas copieux", "Ajouter un diurétique")))
C(Carte("tme-r-chu1", "131-21", "prises-en-charge", "Prévention des rechutes de chute", "multiple", 4,
    "Après une chute : mesures de prévention ?",
    ["Renforcement musculaire", "Aménagement du domicile", "Arrêt des hypotenseurs inutiles", "Vitamine D si carence"],
    ["Multifactoriel", "Équilibre"],
    "Prévention",
    "Prise en charge multifactorielle : renforcement musculaire et travail de l’équilibre, aides techniques à la marche, aménagement du domicile, révision des psychotropes et des hypotenseurs inutiles, traitement de l’hypotension orthostatique, supplémentation en vitamine D si carence, chaussage, correction visuelle.",
    HAS, saisie=multiple("+Renforcement musculaire", "+Aménagement du domicile", "+Arrêt des hypotenseurs inutiles", "+Vitamine D si carence", "Contention au lit", "Repos strict")))
C(Carte("tme-r-sol1", "131-11", "complications", "Station au sol prolongée", "multiple", 5,
    "Chute avec station au sol prolongée : complications à rechercher ?",
    ["Rhabdomyolyse", "Escarres", "Pneumopathie d’inhalation", "Hypothermie"],
    ["CPK", "Déshydratation"],
    "Bilan de gravité",
    "Après une station au sol prolongée : rhabdomyolyse (CPK, insuffisance rénale), déshydratation, hypothermie, recherche d’escarres, pneumopathie d’inhalation. Associer le bilan traumatique (fractures) et le bilan étiologique (malaise, trouble du rythme, ECG).",
    CNEG, saisie=multiple("+Rhabdomyolyse", "+Escarres", "+Pneumopathie d’inhalation", "+Hypothermie", "Hypercalcémie", "Polyglobulie")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("tme-t-fdr1", "131-07", "etiologies", "Facteurs de risque de chute", "match", 3,
    "Facteur de risque de chute : type ?",
    ["Appariement"],
    ["Prédisposant", "Extrinsèque"],
    "Causes",
    "Facteurs liés au terrain (prédisposants) : âge > 80 ans, sexe féminin, troubles de la marche et de l’équilibre, pathologies neurologiques, déficit visuel, polymédication. Précipitants : malaise, hypotension orthostatique, médicaments. Environnementaux : chaussures inadaptées, tapis, éclairage.",
    CNEG, saisie=appariement(("Âge > 80 ans", "Terrain"), ("Chaussures inadaptées", "Environnement"), ("Hypotension orthostatique", "Précipitant"))))
C(Carte("tme-t-img1", "131-10", "imagerie", "Imagerie et chute : objectifs", "multiple", 4,
    "Imagerie après chute du sujet âgé : objectifs ?",
    ["Rechercher les conséquences", "Rechercher la cause"],
    ["Deux", "Clinique"],
    "Objectifs",
    "L’imagerie a deux objectifs : rechercher les conséquences de la chute (radiographies orientées par la clinique) et rechercher la cause d’un trouble de la marche ou de l’équilibre (imagerie cérébrale si signes neurologiques).",
    CNEG, saisie=multiple("+Rechercher les conséquences", "+Rechercher la cause", "Remplacer l’examen clinique", "Dépistage d’ostéoporose")))
C(Carte("tme-t-img2", "131-19", "imagerie", "Imagerie cérébrale et marche", "truefalse", 4,
    "Trouble de la marche du sujet âgé : vrai ou faux ?",
    ["Évaluer"],
    ["Hakim-Adams", "Chute simple"],
    "Indications",
    "L’imagerie n’est pas systématique devant une chute simple d’explication évidente. Radiographies orientées si douleurs ostéoarticulaires. L’imagerie cérébrale (IRM de préférence, scanner à défaut) se discute si signes neurologiques, triade de Hakim-Adams, trouble de la marche inexpliqué.",
    CNEG, saisie=vrai_faux("V IRM de préférence | Scanner de préférence", "V Pas d’imagerie si chute simple expliquée | Imagerie cérébrale après chaque chute", "V Imagerie si triade de Hakim-Adams | Hydrocéphalie : diagnostic clinique")))
C(Carte("tme-t-mar1", "131-04", "signes", "Troubles de la marche", "match", 4,
    "Marche : cause ?",
    ["Appariement"],
    ["Sémiologie", "Démarche"],
    "Diagnostic",
    "Steppage : neuropathie du sciatique poplité externe. Fauchage : membre inférieur en extension (hémiplégie). Marche ataxique cérébelleuse : élargissement du polygone. Marche à petits pas, demi-tour décomposé, magnétique : atteinte sous-cortico-frontale (lacunes, hydrocéphalie à pression normale).",
    CEN, saisie=appariement(("Steppage", "Sciatique poplité externe"), ("Fauchage", "Hémiplégie"), ("Polygone élargi", "Cérébelleuse"), ("Pieds collés au sol", "Sous-cortico-frontale"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("tme-o-hto2", "131-15", "seuils", "Définition de l’hypotension orthostatique", "unique", 3,
    "Hypotension orthostatique : quels seuils tensionnels la définissent ?",
    ["Baisse PAS ≥ 20 ou PAD ≥ 10 mmHg"],
    ["Trois minutes", "Décubitus"],
    "Définition",
    "Diminution de la PAS d’au moins 20 mmHg et/ou de la PAD d’au moins 10 mmHg dans les 3 minutes suivant le passage en position debout, après 5 minutes de repos en décubitus ; mesures à 1, 2 et 3 minutes ; symptomatique ou non.",
    HAS, saisie=unique("+Baisse PAS ≥ 20 ou PAD ≥ 10 mmHg", "Baisse PAS ≥ 5 mmHg", "PAS debout < 140 mmHg", "Hausse de la fréquence ≥ 10/min")))
C(Carte("tme-o-hto3", "131-15", "signes", "HTO et fréquence cardiaque", "unique", 4,
    "Hypotension orthostatique sans accélération cardiaque : orientation ?",
    ["Dysautonomie"],
    ["Baroréflexe", "Tachycardie"],
    "Interprétation",
    "En cas d’hypovolémie, la fréquence cardiaque s’accélère (> 15-20/min) ; l’absence d’accélération oriente vers une dysautonomie (Parkinson, atrophie multisystématisée, neuropathie diabétique) ou un traitement bradycardisant.",
    CEN, saisie=unique("+Dysautonomie", "Hypovolémie", "Anémie aiguë", "Hémorragie digestive")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tme-l-def1", "131-05", "maladies", "Définition de la chute", "truefalse", 3,
    "Chute : définition HAS et portée, vrai ou faux ?",
    ["Évaluer"],
    ["Gériatrie", "Fragilité"],
    "Définition",
    "Chute (HAS) : action de tomber ou de se retrouver involontairement dans une position de niveau inférieur par rapport à sa position de départ. Chutes répétées : au moins 2 en 12 mois. La chute est un marqueur de fragilité, même sans traumatisme.",
    HAS, saisie=vrai_faux("V Marqueur de fragilité même sans traumatisme | Sans valeur si pas de traumatisme", "V Répétées : au moins 2 en 12 mois | Répétées : au moins 5 en 12 mois", "V Position involontaire de niveau inférieur | Chute suivie d’une fracture")))
C(Carte("tme-l-tst1", "131-03", "scores", "Tests de marche et d’équilibre", "match", 3,
    "Test et principe : appariez.",
    ["Appariement"],
    ["Gériatrie", "Risque"],
    "Tests",
    "Timed Up and Go : se lever, marcher 3 mètres, faire demi-tour, revenir s’asseoir ; risque de chute dès 13-14 secondes (anormal au-delà de 20 s). Stops walking when talking : arrêt de la marche pour parler. Appui unipodal < 5 s. Test de lever de chaise 5 fois.",
    HAS, saisie=appariement(("Timed Up and Go", "Marcher 3 mètres aller-retour"), ("Stops walking when talking", "Arrêt de la marche pour parler"), ("Appui unipodal", "Tenir sur un pied"), ("Lever de chaise", "Se lever 5 fois"))))
C(Carte("tme-l-exa1", "131-20", "imagerie", "Examens après une chute", "truefalse", 3,
    "Sujet âgé chuteur : examens, vrai ou faux ?",
    ["Évaluer"],
    ["Gériatrie", "Orientation"],
    "Examens",
    "Les examens ne sont pas systématiques mais guidés par l’évaluation clinique : ECG, Holter ECG si malaise ou suspicion de trouble du rythme, glycémie, ionogramme, vitamine D, bilan visuel, ostéodensitométrie selon l’orientation ; adaptation des médicaments.",
    CNEG, saisie=vrai_faux("V Examens guidés par la clinique | Bilan exhaustif d’emblée", "V Holter si malaise | Holter pour une glissade mécanique", "V Bilan visuel selon l’orientation | Fond d’œil sans indication")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tme-a-csq1", "131-13", "complications", "Conséquences des chutes", "multiple", 3,
    "Chute du sujet âgé : conséquences ?",
    ["Syndrome post-chute", "Complications de la station au sol", "Restriction d’activité"],
    ["Peur", "Confiance"],
    "Conséquences",
    "Conséquences : traumatismes, complications liées à la station au sol prolongée (rhabdomyolyse, déshydratation, escarres), syndrome post-chute, perte de confiance et peur de tomber, restriction d’activité et déconditionnement physique entraînant de nouvelles chutes. L’entourage peut renforcer la restriction par surprotection.",
    CNEG, saisie=multiple("+Syndrome post-chute", "+Complications de la station au sol", "+Restriction d’activité", "Gain d’autonomie", "Amélioration de l’équilibre")))
C(Carte("tme-a-csq2", "131-13", "complications", "Cercle vicieux de la chute", "truefalse", 3,
    "Après une chute : vrai ou faux ?",
    ["Évaluer"],
    ["Peur", "Entourage"],
    "Conséquences",
    "La peur de tomber entraîne une restriction d’activité et un déconditionnement physique, qui favorisent de nouvelles chutes ; l’entourage peut renforcer la restriction par surprotection.",
    CNEG, saisie=vrai_faux("V Surprotection de l’entourage délétère | Surprotection de l’entourage protectrice", "V Déconditionnement favorisant les rechutes | Déconditionnement protégeant des rechutes", "V Peur de tomber fréquente | Peur de tomber exceptionnelle")))
C(Carte("tme-a-csq3", "131-13", "complications", "Station au sol prolongée", "multiple", 3,
    "Station au sol prolongée après chute : complications ?",
    ["Rhabdomyolyse", "Déshydratation", "Escarres"],
    ["Relevé", "Heures"],
    "Complications",
    "Rester au sol plus d’une heure expose à la rhabdomyolyse, la déshydratation, l’hypothermie, les escarres et la pneumopathie d’inhalation ; c’est un facteur de gravité.",
    CNEG, saisie=multiple("+Rhabdomyolyse", "+Déshydratation", "+Escarres", "Hyperthermie maligne", "Polyglobulie")))
C(Carte("tme-a-mar1", "131-02", "signes", "Marche du sujet âgé", "truefalse", 3,
    "Marche du sujet âgé normal : vrai ou faux ?",
    ["Évaluer"],
    ["Posture", "Sénescence"],
    "Marche",
    "Avec l’âge : vitesse et longueur du pas réduites, élargissement modéré du polygone de sustentation, légère antéflexion du tronc, diminution du ballant des bras et des réactions d’adaptation posturale, coût attentionnel accru (double tâche). Une marche franchement pathologique doit faire chercher une cause.",
    CNEG, saisie=vrai_faux("V Polygone de sustentation modérément élargi | Polygone de sustentation rétréci", "V Coût attentionnel accru | Coût attentionnel réduit", "V Marche franchement anormale : chercher une cause | Marche franchement anormale : vieillissement normal")))
C(Carte("tme-a-mar2", "131-02", "signes", "Posture et âge", "multiple", 3,
    "Vieillissement normal : modifications de la marche ?",
    ["Diminution du ballant des bras", "Légère antéflexion du tronc", "Pas raccourcis"],
    ["Marche", "Sénescence"],
    "Marche",
    "Le vieillissement normal réduit la vitesse et la longueur du pas, le ballant des bras, et entraîne une légère antéflexion du tronc.",
    CNEG, saisie=multiple("+Diminution du ballant des bras", "+Légère antéflexion du tronc", "+Pas raccourcis", "Marche en fauchage", "Marche talonnante")))
C(Carte("tme-a-hto1", "131-16", "mecanismes", "Hypotension orthostatique et âge", "multiple", 3,
    "Hypotension orthostatique du sujet âgé : facteurs favorisants ?",
    ["Baroréflexe émoussé", "Moindre rétention rénale du sodium", "Dysfonction diastolique"],
    ["Orthostatisme", "Âge"],
    "Physiopathologie",
    "Facteurs : diminution de la sensibilité du baroréflexe, baisse de la capacité rénale à retenir le sodium (risque de déshydratation), dysfonction diastolique avec moindre remplissage ventriculaire, dysautonomie fréquente (diabète, maladie de Parkinson), médicaments.",
    CNEG, saisie=multiple("+Baroréflexe émoussé", "+Moindre rétention rénale du sodium", "+Dysfonction diastolique", "Hypervolémie", "Bradycardie réflexe accrue")))
C(Carte("tme-a-hto2", "131-16", "etiologies", "Dysautonomie", "unique", 3,
    "Hypotension orthostatique neurogène du sujet âgé : maladie typique ?",
    ["Maladie de Parkinson"],
    ["Dysautonomie", "Système nerveux"],
    "Étiologie",
    "La dysautonomie (maladie de Parkinson, diabète, atrophie multisystématisée) entraîne une hypotension orthostatique sans accélération cardiaque.",
    CNEG, saisie=unique("+Maladie de Parkinson", "Hyperthyroïdie", "Asthme", "Goutte")))
C(Carte("tme-a-hto3", "131-16", "mecanismes", "Rein âgé et sodium", "truefalse", 3,
    "Rein âgé et orthostatisme : vrai ou faux ?",
    ["Évaluer"],
    ["Natriurèse", "Volume"],
    "Physiopathologie",
    "Le rein âgé retient moins bien le sodium et l’eau, ce qui majore le risque de déshydratation et d’hypotension orthostatique ; la dysfonction diastolique réduit le remplissage ventriculaire.",
    CNEG, saisie=vrai_faux("V Rétention sodée moins efficace | Rétention sodée plus efficace", "V Risque de déshydratation accru | Risque de déshydratation diminué", "V Remplissage ventriculaire diminué | Remplissage ventriculaire augmenté")))
C(Carte("tme-a-kin1", "131-22", "prises-en-charge", "Kinésithérapie du chuteur", "multiple", 3,
    "Sujet âgé chuteur : contenu de la kinésithérapie ?",
    ["Équilibre en double tâche", "Apprentissage du relever du sol", "Travail sur la peur de tomber"],
    ["Rééducation", "Activité"],
    "Kinésithérapie",
    "Renforcement musculaire, travail de l’équilibre y compris en double tâche, apprentissage du relever du sol et de la conduite à tenir en cas de chute, travail sur la peur de tomber, adaptation des aides techniques ; relayée par une activité physique adaptée, car les bénéfices disparaissent à l’arrêt.",
    HAS, saisie=multiple("+Équilibre en double tâche", "+Apprentissage du relever du sol", "+Travail sur la peur de tomber", "Repos strict au lit", "Contention nocturne")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("tme-c-equ1", "131-01", "mecanismes", "Afférences de l’équilibre", "multiple", 3,
    "Équilibre : afférences sensorielles ?",
    ["Vestibulaire", "Visuelle", "Proprioceptive"],
    ["Posture", "Intégration"],
    "Physiologie",
    "L’équilibre repose sur des afférences vestibulaires, visuelles et proprioceptives (voies cordonnales postérieures), intégrées par le tronc cérébral et le cervelet ; système antigravitaire (tonus des muscles extenseurs maintenant la station debout) ; ajustements anticipatoires avant un mouvement et réactions d’adaptation posturale.",
    CEN, saisie=multiple("+Vestibulaire", "+Visuelle", "+Proprioceptive", "Olfactive", "Gustative")))
C(Carte("tme-c-equ2", "131-01", "mecanismes", "Contrôle postural", "truefalse", 3,
    "Physiologie de la posture : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Station debout", "Tonus"],
    "Physiologie",
    "Le système antigravitaire maintient la station debout par le tonus des extenseurs ; les ajustements posturaux anticipatoires précèdent le mouvement ; la proprioception emprunte les voies cordonnales postérieures.",
    CEN, saisie=vrai_faux("V Tonus des extenseurs antigravitaire | Tonus des fléchisseurs antigravitaire", "V Ajustements avant le mouvement | Ajustements après la chute", "V Proprioception par les cordons postérieurs | Proprioception par la voie pyramidale")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("tme-w2-chu1", "131-14", "complications", "Conséquences urgentes d’une chute", "multiple", 3,
    "Chute du sujet âgé : conséquences urgentes à rechercher ?",
    ["Fracture de l’extrémité supérieure du fémur", "Hématome intracrânien sous anticoagulant", "Rhabdomyolyse après station au sol prolongée", "Hypothermie"],
    ["Sujet âgé", "Sol"],
    "Urgences",
    "Une impotence fonctionnelle après chute fait rechercher une fracture de l’extrémité supérieure du fémur (urgence chirurgicale du sujet âgé). Toute chute avec traumatisme crânien chez un patient sous anticoagulant ou antiagrégant impose un scanner cérébral rapide, même si l’examen est rassurant. Station au sol prolongée (> 1 h) : rhabdomyolyse, hypothermie, déshydratation, escarres ; c’est aussi un facteur de gravité.",
    CNEG, saisie=multiple("+Fracture de l’extrémité supérieure du fémur", "+Hématome intracrânien sous anticoagulant", "+Rhabdomyolyse après station au sol prolongée", "+Hypothermie", "Ostéoporose", "Cataracte")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("tme-x2-bil1", "131-11", "biologie", "Bilan après une chute avec station au sol", "multiple", 2,
    "Chute avec station au sol prolongée : bilan ?",
    ["CPK", "Créatininémie", "ECG"],
    ["Gériatrie", "Chute"],
    "Retentissement",
    "Après une station au sol prolongée : CPK (rhabdomyolyse), créatinine (insuffisance rénale), ionogramme, glycémie, ECG (trouble du rythme), recherche d’hypothermie et d’escarres ; associer le bilan traumatique et le bilan étiologique (hypotension orthostatique, iatrogénie).",
    CNEG, saisie=multiple("+CPK", "+Créatininémie", "+ECG", "Ponction lombaire", "IRM médullaire")))
C(Carte("tme-x2-hto1", "131-17", "etiologies", "Causes d’hypotension orthostatique", "multiple", 2,
    "Causes d’hypotension orthostatique ?",
    ["Dérivés nitrés", "Atrophie multisystématisée", "Insuffisance surrénale"],
    ["Tension", "Gériatrie"],
    "Causes",
    "Causes : médicaments (antihypertenseurs, dérivés nitrés, agonistes dopaminergiques, antidépresseurs tricycliques, alpha-bloquants), hypovolémie, dysautonomie (Parkinson, atrophie multisystématisée, neuropathie diabétique), insuffisance surrénale, alitement prolongé.",
    CNEG, saisie=multiple("+Dérivés nitrés", "+Atrophie multisystématisée", "+Insuffisance surrénale", "Hyperthyroïdie traitée", "Hypertension artérielle")))
C(Carte("tme-x2-hto2", "131-15", "seuils", "Définition de l’hypotension orthostatique", "unique", 2,
    "Hypotension orthostatique : baisse de PAS ?",
    ["≥ 20 mmHg"],
    ["Tension", "Gériatrie"],
    "Seuil",
    "Hypotension orthostatique : diminution de la PAS d’au moins 20 mmHg et/ou de la PAD d’au moins 10 mmHg dans les 3 minutes suivant le passage en position debout, après 5 minutes de repos en décubitus ; mesures à 1 et 3 minutes.",
    CNEG, saisie=unique("+≥ 20 mmHg", "≥ 5 mmHg", "≥ 40 mmHg", "≥ 10 mmHg de PAS")))
C(Carte("tme-x2-hto3", "131-18", "prises-en-charge", "Traitement de l’hypotension orthostatique", "order", 2,
    "Hypotension orthostatique : ordonner la prise en charge.",
    ["Ordre"],
    ["Tension", "Gériatrie"],
    "Étapes",
    "1) Rechercher et corriger une cause, surtout médicamenteuse ; 2) mesures non médicamenteuses : lever progressif, hydratation suffisante, bas de contention, éviter les repas copieux ; 3) midodrine en dernier recours en cas d’HTO symptomatique invalidante, en surveillant l’HTA couchée.",
    CNEG, saisie=ordre("Revoir les médicaments", "Mesures non médicamenteuses", "Midodrine si invalidante")))
C(Carte("tme-x2-pre1", "131-21", "prises-en-charge", "Prévention des récidives de chute", "multiple", 2,
    "Prévention des récidives de chute ?",
    ["Barres d’appui", "Correction de la vision", "Traitement de l’ostéoporose"],
    ["Gériatrie", "Domicile"],
    "Multifactoriel",
    "Prise en charge multifactorielle : rééducation de la marche et de l’équilibre, révision des médicaments, traitement de l’hypotension orthostatique, aménagement du domicile (barres d’appui, éclairage), aides techniques à la marche, correction de la vision, chaussage, traitement de l’ostéoporose.",
    HAS, saisie=multiple("+Barres d’appui", "+Correction de la vision", "+Traitement de l’ostéoporose", "Contention au lit", "Benzodiazépines au coucher")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("tme-y2-fdr1", "131-07", "etiologies", "Facteurs de risque de chute", "multiple", 2,
    "Facteurs de risque de chute du sujet âgé ?",
    ["Psychotropes", "Déficit visuel", "Maladie de Parkinson"],
    ["Gériatrie", "Chute"],
    "Facteurs",
    "Facteurs prédisposants : âge, troubles de la marche et de l’équilibre, pathologies neurologiques (Parkinson, AVC, démence), ostéoarticulaires, déficit visuel, dénutrition, polymédication (psychotropes). Précipitants : malaise, hypotension orthostatique, environnement (tapis, éclairage).",
    HAS, saisie=multiple("+Psychotropes", "+Déficit visuel", "+Maladie de Parkinson", "Hypertension bien contrôlée", "Activité physique régulière")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("tme-d3-psc1", "131-09", "signes", "Syndrome post-chute", "multiple", 2,
    "Syndrome post-chute : que montre l’examen ?",
    ["Rétropulsion", "Appui talonnier", "Peur de tomber"],
    ["Chute", "Marche"],
    "Signes",
    "Le syndrome post-chute (désadaptation psychomotrice) associe rétropulsion en position assise et debout, appui talonnier, élargissement du polygone de sustentation, marche à petits pas, peur de tomber ; c’est une urgence gériatrique : kinésithérapie précoce pour éviter la grabatisation.",
    CNEG, saisie=multiple("+Rétropulsion", "+Appui talonnier", "+Peur de tomber", "Signe de Romberg latéralisé", "Hypertonie spastique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("tme-e3-hto1", "131-15", "signes", "Hypotension orthostatique : mesure", "multiple", 2,
    "Recherche d’une hypotension orthostatique : modalités ?",
    ["Repos allongé 5 minutes", "Mesures à 1 et 3 minutes debout", "Fréquence cardiaque associée"],
    ["Pression artérielle", "Chute"],
    "Modalités",
    "Hypotension orthostatique : baisse de la PAS ≥ 20 mmHg et/ou de la PAD ≥ 10 mmHg dans les 3 minutes après le passage en position debout ; mesure : après 5 minutes de repos allongé, puis à 1 et 3 minutes debout, avec fréquence cardiaque (absence d’accélération : dysautonomie) ; rechercher les symptômes.",
    CNEG, saisie=multiple("+Repos allongé 5 minutes", "+Mesures à 1 et 3 minutes debout", "+Fréquence cardiaque associée", "Mesure assise après effort", "Mesure unique en position assise")))
C(Carte("tme-e3-img1", "131-10", "imagerie", "Chute : imagerie", "match", 2,
    "Examen d’imagerie après chute et objectif : appariez.",
    ["Appariement"],
    ["Chute", "Imagerie"],
    "Objectifs",
    "Imagerie devant un trouble de la marche ou une chute : objectif traumatique (radiographies de hanche, poignet, bassin, scanner cérébral si traumatisme crânien sous anticoagulant) ; objectif étiologique (IRM cérébrale : leucopathie, hydrocéphalie à pression normale ; IRM médullaire : myélopathie cervicarthrosique).",
    CNEG, saisie=appariement(("Radiographie de hanche", "Rechercher une fracture"), ("Scanner cérébral sous anticoagulant", "Rechercher un hématome"), ("IRM cérébrale", "Leucopathie ou hydrocéphalie"), ("IRM cervicale", "Myélopathie cervicarthrosique"))))
C(Carte("tme-e3-hcau1", "131-17", "etiologies", "Hypotension orthostatique : causes", "match", 2,
    "Cause d’hypotension orthostatique et exemple : appariez.",
    ["Appariement"],
    ["Pression artérielle", "Causes"],
    "Causes",
    "Causes d’hypotension orthostatique : médicamenteuses (antihypertenseurs, diurétiques, dérivés nitrés, alphabloquants, L-dopa, antidépresseurs tricycliques, neuroleptiques), hypovolémie (déshydratation, hémorragie), dysautonomie (diabète, Parkinson, atrophie multisystématisée, amylose), insuffisance surrénale, alitement prolongé.",
    CNEG, saisie=appariement(("Iatrogène", "Alphabloquant"), ("Dysautonomie", "Diabète ancien"), ("Hypovolémie", "Déshydratation"), ("Endocrinienne", "Insuffisance surrénale"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("tme-j3-grav1", "131-09", "complications", "Chute du sujet âgé : gravité", "multiple", 2,
    "Personne âgée tombée : éléments qui font la gravité de la chute ?",
    ["Rétropulsion en position assise", "Traumatisme crânien sous anticoagulant", "Isolement social"],
    ["Âgé", "Sol"],
    "Gravité",
    "Gravité liée aux conséquences (fracture, traumatisme crânien surtout sous anticoagulant, station au sol prolongée), à la cause (trouble du rythme, AVC, hypoglycémie) et au risque de récidive (syndrome post-chute : rétropulsion en position assise, élargissement du polygone de sustentation, peur de tomber) ; isolement social ; kinésithérapie précoce pour éviter la grabatisation.",
    CNEG, saisie=multiple("+Rétropulsion en position assise", "+Traumatisme crânien sous anticoagulant", "+Isolement social", "Chute unique sans conséquence chez un sujet autonome", "Relevé immédiat sans aide")))
C(Carte("tme-j3-bil1", "131-11", "biologie", "Chute : bilan de gravité", "multiple", 2,
    "Station au sol prolongée : examens à demander ?",
    ["CPK", "Créatininémie", "ECG"],
    ["Âgé", "Sol"],
    "Bilan",
    "Après une station au sol prolongée : CPK (rhabdomyolyse), créatinine (insuffisance rénale), ionogramme (déshydratation), radiographie thoracique (pneumopathie d’inhalation), recherche d’escarres et d’hypothermie, ECG (trouble du rythme) ; associer le bilan traumatique et le bilan étiologique (hypotension orthostatique, glycémie).",
    CNEG, saisie=multiple("+CPK", "+Créatininémie", "+ECG", "Dosage de la vitamine D en urgence", "Lipasémie")))
C(Carte("tme-j3-prev1", "131-21", "prises-en-charge", "Après une chute : prévention", "multiple", 2,
    "Après une chute : mesures de prévention des récidives ?",
    ["Rééducation de la marche", "Aides techniques à la marche", "Traitement de l’hypotension orthostatique"],
    ["Âgé", "Récidive"],
    "Prévention",
    "Prise en charge multifactorielle et personnalisée : rééducation de la marche et de l’équilibre, activité physique régulière, aides techniques à la marche, aménagement du domicile, révision des médicaments, traitement de l’hypotension orthostatique, correction visuelle, supplémentation en vitamine D si carence, prise en charge de la peur de tomber.",
    HAS, saisie=multiple("+Rééducation de la marche", "+Aides techniques à la marche", "+Traitement de l’hypotension orthostatique", "Contention au fauteuil", "Alitement prolongé")))
C(Carte("tme-j3-hto1", "131-15", "seuils", "Hypotension orthostatique : définition", "truefalse", 2,
    "Mesurer une hypotension orthostatique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tension", "Debout"],
    "HTO",
    "Diminution de la PA systolique d’au moins 20 mmHg et/ou de la diastolique d’au moins 10 mmHg dans les 3 minutes suivant le passage en position debout, après 5 minutes de repos en décubitus ; rechercher les symptômes ; l’absence d’accélération de la fréquence cardiaque oriente vers une dysautonomie (neuropathie diabétique, atrophie multisystématisée, Parkinson) ou un traitement bradycardisant.",
    CNEG, saisie=vrai_faux("V Baisse systolique d’au moins 20 mmHg | Baisse systolique d’au moins 50 mmHg", "V Mesure dans les 3 minutes debout | Mesure après 30 minutes debout", "F Tachycardie absente : hypovolémie | Tachycardie absente : dysautonomie")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("tme-k3-fdr1", "131-07", "etiologies", "Chute du sujet âgé : facteurs", "match", 3,
    "Associer chaque facteur de chute à sa catégorie",
    ["Appariement"],
    ["Âgé", "Chute"],
    "Facteurs",
    "Facteurs prédisposants liés au terrain : âge, sexe féminin, troubles de la marche et de l’équilibre, pathologies neurologiques (Parkinson), ostéoarticulaires, troubles visuels, dépression, déclin cognitif, polymédication ; facteurs précipitants : malaise, hypotension orthostatique, médicaments, environnement (tapis, éclairage).",
    CNEG, saisie=appariement(("Maladie de Parkinson", "Facteur prédisposant neurologique"), ("Tapis glissant", "Facteur environnemental"), ("Hypotension orthostatique", "Facteur précipitant"), ("Polymédication", "Facteur iatrogène"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("tme-n3-grav1", "131-11", "complications", "Chute : bilan de gravité", "multiple", 2,
    "Chute du sujet âgé avec station au sol prolongée : complications à rechercher ?",
    ["Rhabdomyolyse", "Hypothermie", "Escarre", "Pneumopathie d’inhalation"],
    ["Chute", "Sol"],
    "Gravité",
    "Après une station au sol prolongée : rhabdomyolyse (CPK, insuffisance rénale), déshydratation, hypothermie, escarres (recherche d’escarres), pneumopathie d’inhalation ; associer le bilan traumatique (fractures, hématome sous-dural) et le bilan étiologique (trouble du rythme, hypotension orthostatique, médicaments) ; syndrome post-chute.",
    CNEG, saisie=multiple("+Rhabdomyolyse", "+Hypothermie", "+Escarre", "+Pneumopathie d’inhalation", "Hypercalcémie", "Hyperthyroïdie")))
C(Carte("tme-n3-prev1", "131-21", "prises-en-charge", "Après une chute : prévention des récidives", "multiple", 2,
    "Sujet âgé chuteur : mesures de prévention des récidives ?",
    ["Exercices d’équilibre", "Révision des psychotropes", "Aménagement du domicile", "Apprentissage du relever"],
    ["Chute", "Prévention"],
    "Prévention",
    "Prise en charge multifactorielle et personnalisée après une chute (HAS) : activité physique régulière et rééducation de l’équilibre et de la marche, révision des médicaments (psychotropes, antihypertenseurs), traitement de l’hypotension orthostatique, correction des troubles visuels, chaussage, aménagement du domicile, apprentissage du relever, prise en charge de la peur de tomber, vitamine D et traitement de l’ostéoporose, téléassistance.",
    HAS, saisie=multiple("+Exercices d’équilibre", "+Révision des psychotropes", "+Aménagement du domicile", "+Apprentissage du relever", "Restriction des déplacements", "Contention au fauteuil")))
C(Carte("tme-n3-grv2", "131-09", "complications", "Chute : signes de gravité", "multiple", 2,
    "Chute du sujet âgé : marqueurs de gravité ?",
    ["Impossibilité de se relever", "Chutes répétées", "Fracture", "Rétropulsion en position assise"],
    ["Chute", "Gravité"],
    "Gravité",
    "Gravité liée aux conséquences (fractures, station au sol prolongée avec rhabdomyolyse et insuffisance rénale, syndrome post-chute) et à la cause (trouble du rythme, AVC, hypoglycémie) ; chutes répétées : marqueur de gravité ; syndrome post-chute : associe rétropulsion en position assise, élargissement du polygone de sustentation, peur de tomber : kinésithérapie précoce pour éviter la grabatisation.",
    CNEG, saisie=multiple("+Impossibilité de se relever", "+Chutes répétées", "+Fracture", "+Rétropulsion en position assise", "Ecchymose superficielle isolée", "Relevé seul immédiat")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("tme-p3-grav1", "131-11", "prises-en-charge", "Chute du sujet âgé : bilan de gravité", "multiple", 2,
    "Chute du sujet âgé : éléments à évaluer pour la gravité ?",
    ["Recherche de fracture", "ECG", "Recherche d’hypotension orthostatique", "Durée de la station au sol"],
    ["Sujet âgé", "Domicile"],
    "Gravité",
    "Bilan de gravité d’une chute du sujet âgé : conséquences traumatiques (fracture, traumatisme crânien), station au sol prolongée (rhabdomyolyse : CPK, créatinine, ionogramme, glycémie ; hypothermie, escarres), cause grave (trouble du rythme à l’ECG, hypotension orthostatique, AVC), syndrome post-chute ; associer le bilan traumatique et le bilan étiologique.",
    CNEG, saisie=multiple("+Recherche de fracture", "+ECG", "+Recherche d’hypotension orthostatique", "+Durée de la station au sol", "Scanner cérébral systématique", "Coloscopie")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("tme-q3-spc1", "131-11", "complications", "Syndrome post-chute", "unique", 2,
    "Chute du sujet âgé : que désigne le syndrome post-chute ?",
    ["Peur de rechuter limitant la marche"],
    ["Sujet âgé", "Psychisme"],
    "Définition",
    "Bilan de gravité d’une chute du sujet âgé : conséquences traumatiques, station au sol prolongée (rhabdomyolyse, hypothermie, escarres), cause grave (trouble du rythme, hypotension orthostatique), syndrome post-chute (peur de tomber avec restriction des activités, rétropulsion, marche à petits pas) ; associer le bilan traumatique et le bilan étiologique.",
    CNEG, saisie=unique("+Peur de rechuter limitant la marche", "Fracture passée inaperçue", "Hématome sous-dural retardé", "Rhabdomyolyse après une station au sol")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("tme-u3-epi1", "131-08", "seuils", "Chutes : fréquence", "unique", 2,
    "Sujets de plus de 65 ans vivant à domicile : proportion chutant chaque année ?",
    ["Environ un tiers"],
    ["Chute", "Âge"],
    "Fréquence",
    "Épidémiologie des chutes : environ un tiers des plus de 65 ans et la moitié des plus de 80 ans chutent chaque année ; première cause de décès accidentel chez le sujet âgé ; fractures (≈ 5 %), syndrome post-chute, station au sol prolongée, perte d’autonomie, entrée en institution.",
    HAS, saisie=unique("+Environ un tiers", "Environ 5 %", "Environ 90 %", "Moins de 1 % des personnes âgées")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-131-01", "131-04", "signes", "Marche", "unique", 5,
    "Patient qui lève haut le genou, pointe du pied tombante : quelle marche ?",
    ["Steppage"],
    ["Déficit des releveurs", "L5 ou fibulaire"],
    "Sémiologie",
    "Le steppage traduit un déficit de la dorsiflexion : nerf fibulaire commun ou racine L5.",
    ("Collège des enseignants de neurologie (CEN) · Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Steppage", "Fauchage", "Dandinement", "Talonnement")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-131-02", "131-19", "imagerie", "Trouble de la marche", "unique", 7,
    "Index d’Evans supérieur à 0,3 au scanner : que traduit-il ?",
    ["Ventricules dilatés"],
    ["Marche à petits pas", "Rapport de largeurs"],
    "Imagerie",
    "Cornes frontales larges par rapport au crâne : évoquer une hydrocéphalie à pression normale.",
    ("Collège des enseignants de neurologie (CEN) · Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Ventricules dilatés", "Atrophie de l’hippocampe", "AVC lacunaire", "Leucopathie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-131-03", "131-07", "signes", "Chutes", "unique", 7,
    "Chutes : combien en 12 mois définissent la chute répétée ?",
    ["2"],
    ["HAS", "Bilan complet"],
    "Nombre",
    "Prévalence : 10 à 25 %.",
    ("HAS · Évaluation et prise en charge des personnes âgées faisant des chutes répétées (2009)", "https://www.has-sante.fr"), saisie=unique("+2", "1", "6", "12")))
C(Carte("v70-131-04", "131-17", "signes", "Hypotension orthostatique", "unique", 7,
    "Hypotension orthostatique sans accélération du pouls : quelle origine ?",
    ["Neurogène"],
    ["Rapport ΔFC/ΔPAS < 0,5", "Atrophie multisystématisée"],
    "Sémiologie",
    "Volémique : tachycardie.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Neurogène", "Hypovolémie", "Anémie aiguë", "Hémorragie")))
C(Carte("v70-131-05", "131-19", "signes", "Hydrocéphalie à pression normale", "unique", 7,
    "Hydrocéphalie à pression normale : quelle triade ?",
    ["Marche, cognition, urines"],
    ["Hakim et Adams", "Dérivation"],
    "Sémiologie",
    "Marche atteinte en premier.",
    ("Collège des enseignants de neurologie (CEN) · Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Marche, cognition, urines", "Céphalée, fièvre, raideur", "Tremblement, rigidité, akinésie", "Vision, audition, équilibre")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-131-06", "131-03", "signes", "Chutes", "unique", 7,
    "Lever de chaise cinq fois : à partir de combien de secondes est-ce anormal ?",
    ["> 15 s"],
    ["Force des quadriceps", "Bras croisés"],
    "Seuil",
    "Autre : appui unipodal < 5 s.",
    ("HAS · Évaluation et prise en charge des personnes âgées faisant des chutes répétées (2009)", "https://www.has-sante.fr"), saisie=unique("+> 15 s", "> 3 s", "> 60 s", "> 2 min")))
C(Carte("v70-131-07", "131-08", "sante-publique", "Chutes", "unique", 7,
    "Chute après 65 ans : combien de décès par an en France ?",
    ["≈ 10 000"],
    ["Première cause accidentelle", "Plan antichute"],
    "Santé publique",
    "≈ 5 à 10 % de fractures.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+≈ 10 000", "≈ 100", "≈ 1 000", "≈ 50 000")))
C(Carte("v70-131-08", "131-16", "medicaments", "Hypotension orthostatique", "unique", 7,
    "Vieillard qui chute au lever : quel médicament de prostate suspecter ?",
    ["Alfuzosine"],
    ["Alpha-bloquant", "Mesurer couché puis debout"],
    "Traitement",
    "Contention, lever fractionné.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Alfuzosine", "Finastéride", "Dutastéride", "Serenoa repens")))
C(Carte("v71-131-01", "131-10", "imagerie", "Marche ralentie après chute", "unique", 6,
    "Marche ralentie trois semaines après une chute : que chercher au scanner cérébral ?",
    ["Hématome sous-dural chronique"],
    ["Sujet âgé, anticoagulant", "Croissant"],
    "Lésion",
    "Le saignement veineux progresse à bas bruit : lenteur, céphalées, confusion. L’évacuation chirurgicale est souvent efficace.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Hématome sous-dural chronique", "Hémorragie méningée", "Méningiome", "Abcès cérébral")))
C(Carte("v71-131-02", "131-10", "imagerie", "Hydrocéphalie à pression normale", "unique", 6,
    "Marche magnétique, incontinence, troubles cognitifs : que montre l’imagerie cérébrale ?",
    ["Gros ventricules"],
    ["Sujet âgé", "Triade d’Hakim et Adams"],
    "Aspect",
    "Les ventricules sont trop larges par rapport aux sillons. Une ponction lombaire soustractive peut améliorer la marche.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Gros ventricules", "Atrophie du cervelet", "Masse frontale", "Hématome extradural")))
C(Carte("v71-131-03", "131-10", "complications", "Marche qui ralentit", "unique", 5,
    "Trois semaines après une chute, un vieillard ralentit : quel saignement chercher ?",
    ["Hématome sous-dural chronique"],
    ["Anticoagulant", "Scanner sans injection"],
    "Saignement",
    "Confusion, céphalées, déficit discret. L’opération donne souvent une guérison complète.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Hématome sous-dural chronique", "Hématome extradural", "Hémorragie du tronc", "Hémorragie intraventriculaire")))
C(Carte("v71-131-04", "131-10", "imagerie", "Pieds collés au sol", "unique", 5,
    "Quelle image attendre devant marche magnétique, fuites et oublis ?",
    ["Gros ventricules"],
    ["Hydrocéphalie à pression normale", "Ponction soustractive"],
    "Image",
    "Une dérivation améliore surtout la marche.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Gros ventricules", "Hippocampes hypertrophiés", "Calcifications du cervelet", "Méningiome")))
C(Carte("v71-131-05", "131-12", "complications", "Chute sans rééducation", "unique", 6,
    "Quel état de perte des automatismes suit une chute négligée ?",
    ["Désadaptation psychomotrice"],
    ["Rétropulsion, peur", "Grabatisation"],
    "État",
    "Il s’installe en quelques jours, d’où l’urgence de remettre debout.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Désadaptation psychomotrice", "Démence", "Dépression", "Paraplégie")))
C(Carte("v71-131-06", "131-12", "prises-en-charge", "Debout au plus vite", "unique", 3,
    "Que fait-on dès le lendemain d’une chute sans fracture ?",
    ["Verticalisation"],
    ["Kinésithérapeute", "Dès le lendemain"],
    "Mesure",
    "On apprend aussi au patient à se relever du sol.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Verticalisation", "Contention", "Repos au lit", "Somnifère")))
C(Carte("v71-131-07", "131-10", "imagerie", "Le trait et la raison", "unique", 2,
    "Imagerie après une chute du sujet âgé : que cherche une radiographie du bassin ?",
    ["Les conséquences de la chute"],
    ["Fracture", "Douleur à l’appui"],
    "Objectif",
    "Un ECG, lui, recherche plutôt la cause.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Les conséquences de la chute", "La cause de la chute", "Le risque de récidive", "Le degré d’autonomie")))
C(Carte("v71-131-08", "131-10", "imagerie", "Pourquoi est-il tombé ?", "unique", 2,
    "Imagerie après chute avec bras paralysé : quel objectif pour le scanner ?",
    ["La cause"],
    ["AVC", "Anticoagulant"],
    "Objectif",
    "Il montre aussi un éventuel hématome.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+La cause", "Le degré d’autonomie", "Le stade de fragilité", "Le risque de récidive")))
C(Carte("v71-131-09", "131-12", "signes", "Elle glisse du fauteuil", "unique", 2,
    "Syndrome post-chute : quelle anomalie de posture au fauteuil ?",
    ["Une rétropulsion en position assise"],
    ["Tronc vers l’arrière", "Pieds en avant"],
    "Anomalie",
    "C’est une urgence gériatrique.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Une rétropulsion en position assise", "Une inclinaison vers l’avant", "Une scoliose fixée", "Une rotation de la tête")))
C(Carte("v71-131-10", "131-12", "signes", "Il ne tend plus les bras", "unique", 2,
    "Syndrome post-chute : que montre une petite poussée du patient ?",
    ["La disparition des réactions parachutes"],
    ["Bras immobiles", "Déséquilibre"],
    "Signe",
    "La peur de tomber entretient le trouble.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+La disparition des réactions parachutes", "Un tremblement d’attitude", "Une paraplégie", "Une hyperréflexie")))
C(Carte("v71-131-11", "131-19", "imagerie", "Des sillons serrés", "unique", 7,
    "Hydrocéphalie chronique : quelle anomalie du scanner s’oppose aux sillons conservés ?",
    ["Ventricules dilatés"],
    ["Cornes frontales rondes", "Angle calleux fermé"],
    "Anomalie",
    "Dans l’atrophie, ventricules et sillons s’élargissent ensemble.",
    ("Collège des enseignants de neurologie (CEN) · Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Ventricules dilatés", "Hypersignaux du pont", "Atrophie du cervelet", "Citernes élargies")))
C(Carte("v71-131-12", "131-19", "signes", "Avant et après la soustraction", "unique", 7,
    "Ponction lombaire soustractive : quelles trois fonctions réévaluer ?",
    ["Marche, cognition, urines"],
    ["30 à 50 mL", "Chronomètre"],
    "Fonctions",
    "La marche répond la première.",
    ("Collège des enseignants de neurologie (CEN) · Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Marche, cognition, urines", "Vision, audition, goût", "Force, réflexes, tonus", "Langage, lecture, calcul")))
C(Carte("v71-131-13", "131-17", "mecanismes", "Un cœur qui ne réagit pas", "unique", 7,
    "Chute de 40 mmHg debout, pouls fixe : quel type d’hypotension ?",
    ["Neurogène"],
    ["Dysautonomie", "Hausse du pouls sous 15/min"],
    "Type",
    "Une hypovolémie accélère au contraire le cœur.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Neurogène", "Hémorragique", "Septique", "Vagale")))
C(Carte("v71-131-14", "131-18", "prises-en-charge", "Sans comprimé", "unique", 4,
    "Hypotension orthostatique : quels moyens physiques conseiller ?",
    ["Lever progressif, contention élastique"],
    ["Tête du lit relevée", "Hydratation"],
    "Moyens",
    "On corrige d’abord la cause, souvent médicamenteuse.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Lever progressif, contention élastique", "Repos strict, régime sans sel", "Bain chaud, longue sieste", "Marche rapide, petit verre de vin")))
C(Carte("v71-131-15", "131-04", "signes", "Le pied qui claque", "unique", 5,
    "Paralysie du nerf fibulaire : quelle marche ?",
    ["Steppage"],
    ["Releveurs du pied", "Attelle"],
    "Marche",
    "Le genou monte pour que la pointe ne racle pas.",
    ("Collège des enseignants de neurologie (CEN) · Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Steppage", "Marche dandinante", "Marche talonnante", "Marche festinante")))
C(Carte("v71-131-16", "131-06", "etiologies", "Trois troubles, une dérivation", "unique", 5,
    "Marche magnétique, oubli, fuites urinaires : quelle maladie ?",
    ["Hydrocéphalie à pression normale"],
    ["Ventricules larges", "Ponction soustractive"],
    "Maladie",
    "La marche est le signe qui répond le mieux à la dérivation.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel, item 131 Troubles de la marche et de l’équilibre", "https://www.sfgg.org"), saisie=unique("+Hydrocéphalie à pression normale", "Maladie de Parkinson", "Compression médullaire cervicale", "Dégénérescence cortico-basale")))
C(Carte("v71-131-17", "131-05", "sante-publique", "Tombé sans mal", "unique", 4,
    "Chute sans blessure après 75 ans : que représente-t-elle ?",
    ["Un marqueur de fragilité"],
    ["Évaluation des facteurs", "Risque de récidive"],
    "Signification",
    "Elle annonce souvent d’autres chutes.",
    ("HAS · Évaluation et prise en charge des personnes âgées faisant des chutes répétées (2009)", "https://www.has-sante.fr"), saisie=unique("+Un marqueur de fragilité", "Un accident sans portée", "Un critère de démence", "Un signe de fin de vie")))
C(Carte("v71-131-18", "131-05", "sante-publique", "Se retrouver au sol", "unique", 4,
    "OMS et HAS : comment définir une chute ?",
    ["Position involontaire de niveau inférieur"],
    ["Sans exiger de blessure", "Sol ou objet plus bas"],
    "Définition",
    "Le malaise avec perte de connaissance se classe à part.",
    ("HAS · Évaluation et prise en charge des personnes âgées faisant des chutes répétées (2009)", "https://www.has-sante.fr"), saisie=unique("+Position involontaire de niveau inférieur", "Perte de connaissance brève", "Faiblesse des deux jambes", "Peur de marcher seul")))
C(Carte("v71-131-19", "131-07", "seuils", "La seconde change tout", "unique", 6,
    "Chutes : à partir de combien par an faire un bilan complet ?",
    ["2"],
    ["Chutes répétées", "Un an de recul"],
    "Nombre",
    "Une chute unique mais grave justifie aussi ce bilan.",
    ("HAS · Évaluation et prise en charge des personnes âgées faisant des chutes répétées (2009)", "https://www.has-sante.fr"), saisie=unique("+2", "5", "7", "10")))
