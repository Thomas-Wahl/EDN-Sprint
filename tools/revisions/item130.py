"""Item 130 · La personne âgée malade : particularités sémiologiques, psychologiques et thérapeutiques."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CNEG = ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org")
HASF = ("HAS 2013 · Comment repérer la fragilité en soins ambulatoires ? ; Fried, J Gerontol 2001", "https://www.has-sante.fr")
HASPM = ("HAS 2014 · Prendre en charge une personne âgée polypathologique en soins primaires ; OMS, polymédication", "https://www.has-sante.fr")

LOT = Lot(items=[130], theme={130: "geriatrie"}, icone={130: "cane"}, etiquette={130: "Personne âgée malade"})
C = LOT.cartes.append

C(Carte("pag-globale", "130-01", "prises-en-charge", "Prise en charge globale du sujet âgé", "multi", 1,
    "Quelles dimensions comporte la prise en charge globale d’un patient âgé ?",
    ["Médicale, fonctionnelle, cognitive, thymique, nutritionnelle, sociale"],
    ["Multidimensionnelle", "Projet de soins"],
    "Prise en charge globale",
    "La prise en charge gériatrique est globale et multidimensionnelle : médicale (maladies, médicaments), fonctionnelle (autonomie, marche, chutes), cognitive, thymique, nutritionnelle, sensorielle, sociale et environnementale (aidants, domicile, aides), en tenant compte des souhaits du patient. Elle aboutit à un plan de soins et d’aides personnalisé, coordonné avec le médecin traitant et les aidants.",
    CNEG, saisie=multiple("+Autonomie fonctionnelle", "+Fonctions cognitives", "+État nutritionnel", "+Situation sociale et aidants", "Âge civil", "Groupe sanguin")))
C(Carte("pag-egs-outils", "130-02", "scores", "Évaluation gériatrique standardisée", "match", 1,
    "Associe chaque outil de l’évaluation gériatrique au domaine évalué.",
    ["ADL : autonomie de base ; IADL : activités instrumentales ; MMSE : cognition ; MNA : nutrition"],
    ["Katz", "Lawton"],
    "Outils",
    "Outils de l’évaluation gériatrique standardisée : ADL de Katz (activités de base : toilette, habillage, continence, transferts, alimentation), IADL de Lawton (activités instrumentales : téléphone, transports, médicaments, budget), MMSE (cognition), mini-GDS ou GDS (dépression), MNA (nutrition), Timed Up and Go et appui unipodal (marche, risque de chute), évaluation sociale et des aidants (grille de Zarit pour le fardeau).",
    CNEG, saisie=appariement(("ADL de Katz", "Activités de base de la vie quotidienne"), ("IADL de Lawton", "Activités instrumentales"), ("MMSE", "Fonctions cognitives"), ("MNA", "État nutritionnel"), ("Timed Up and Go", "Marche et risque de chute"))))
C(Carte("pag-123", "130-03", "mecanismes", "Modèle 1 + 2 + 3", "match", 2,
    "Associe chaque terme du modèle 1 + 2 + 3 de Bouchon à son contenu.",
    ["1 : vieillissement ; 2 : maladies chroniques ; 3 : facteur précipitant"],
    ["Bouchon", "Décompensation"],
    "Modèle de décompensation",
    "Le modèle de Bouchon décrit la décompensation d’une fonction chez le sujet âgé : 1 = effets du vieillissement physiologique, qui réduit les réserves sans entraîner seul la décompensation ; 2 = maladies chroniques qui altèrent la fonction ; 3 = facteur précipitant aigu. Un facteur aigu peut suffire à décompenser un organe vieilli (modèle 1 + 3). Conséquence pratique : toujours rechercher et traiter le ou les facteurs précipitants.",
    CNEG, saisie=appariement(("1", "Vieillissement physiologique"), ("2", "Maladies chroniques"), ("3", "Facteur précipitant aigu"))))
C(Carte("pag-precipitants", "130-04", "etiologies", "Facteurs précipitants de décompensation", "multi", 1,
    "Quels facteurs précipitent fréquemment une décompensation chez le sujet âgé ?",
    ["Infection, déshydratation, iatrogénie, rétention urinaire, fécalome, douleur"],
    ["Iatrogénie", "Transit et miction"],
    "Facteurs précipitants",
    "Facteurs précipitants fréquents : infections, déshydratation, iatrogénie médicamenteuse (introduction, arrêt ou modification de dose), rétention urinaire, fécalome, douleur, troubles métaboliques (hyponatrémie, hypoglycémie), hypoxie, chute, hospitalisation et changement d’environnement, événements de vie (deuil). Ils sont souvent multiples et doivent tous être recherchés.",
    CNEG, saisie=multiple("+Infection urinaire", "+Introduction d’un psychotrope", "+Rétention urinaire", "+Fécalome", "+Déménagement en institution", "Vaccination antigrippale")))
C(Carte("pag-cascade", "130-05", "mecanismes", "Cascade et cercle vicieux gériatriques", "sort", 1,
    "Cascade gériatrique ou cercle vicieux ?",
    ["Cascade : décompensations successives d’organes ; cercle vicieux : boucle qui s’auto-entretient"],
    ["Effet domino", "Auto-entretien"],
    "Définitions",
    "La cascade gériatrique est la succession de décompensations d’organes déclenchées par un événement aigu initial (pneumonie, puis confusion, chute, alitement, escarre, dénutrition) : effet domino. Le cercle vicieux gériatrique est une boucle où une conséquence aggrave sa propre cause (dénutrition, sarcopénie, chute, immobilisation, aggravation de la dénutrition). Les deux justifient une prise en charge précoce et globale (mobilisation, nutrition, prévention de l’iatrogénie).",
    CNEG, saisie=tri("Cascade", "Cercle vicieux", a=["Pneumonie puis confusion puis chute puis escarre", "Fracture puis alitement puis thrombose puis embolie"], b=["Dénutrition, sarcopénie, chute, immobilisation, dénutrition", "Peur de tomber, restriction d’activité, déconditionnement, chute"])))
C(Carte("pag-vieillissement", "130-06", "maladies", "Vieillissement pathologique", "match", 2,
    "Associe chaque mode de vieillissement à sa définition.",
    ["Réussi : sans maladie ni perte de réserve ; usuel : réserves réduites ; pathologique : maladies et dépendance"],
    ["Trois modes", "Réserves"],
    "Modes de vieillissement",
    "On distingue trois modes de vieillissement : réussi (absence de maladie et de perte fonctionnelle, réserves préservées), usuel ou habituel (pas de maladie grave mais réduction de certaines fonctions et réserves) et pathologique (maladies chroniques évolutives et incapacités, souvent dépendance). Le vieillissement pathologique ne doit pas être confondu avec les effets du vieillissement physiologique : un déclin ne doit jamais être attribué à l’âge sans recherche de cause.",
    CNEG, saisie=appariement(("Vieillissement réussi", "Fonctions et réserves préservées"), ("Vieillissement usuel", "Réserves réduites sans maladie grave"), ("Vieillissement pathologique", "Maladies évolutives avec incapacités"))))
C(Carte("pag-polypatho", "130-07", "maladies", "Polypathologie", "single", 1,
    "Comment définit-on la polypathologie ?",
    ["Coexistence de plusieurs maladies chroniques"],
    ["Cumul", "Durée"],
    "Définition",
    "La polypathologie est la coexistence chez une même personne de plusieurs maladies chroniques (au moins deux, souvent trois ou plus selon les définitions). Elle concerne la majorité des personnes de plus de 75 ans, s’accompagne de polymédication et d’un risque iatrogène accru, et impose de hiérarchiser les problèmes et les traitements selon le pronostic et les souhaits du patient.",
    HASPM, saisie=unique("+Coexistence de plusieurs maladies chroniques", "Maladie aiguë après 75 ans", "Prise de plus de 10 médicaments", "Dépendance pour les activités de base")))
C(Carte("pag-polypatho-diag", "130-08", "methodologie", "Polypathologie et démarche diagnostique", "truefalse", 2,
    "Polypathologie et démarche diagnostique : vrai ou faux ?",
    ["Symptômes intriqués, causes multiples, hiérarchiser"],
    ["Intrication", "Hiérarchiser"],
    "Démarche diagnostique",
    "Chez le patient polypathologique, les symptômes s’intriquent, un même symptôme peut avoir plusieurs causes simultanées (dyspnée par insuffisance cardiaque et anémie), les maladies chroniques masquent ou miment une affection aiguë, et les examens sont plus difficiles à interpréter (seuils, comorbidités). La démarche abandonne le principe d’une cause unique (rasoir d’Ockham), recherche toutes les causes, hiérarchise selon la gravité et le bénéfice attendu, et mesure le rapport bénéfice-risque des examens invasifs.",
    CNEG, saisie=vrai_faux("V Un symptôme peut avoir plusieurs causes simultanées | Un symptôme a une cause unique", "V Les maladies chroniques peuvent masquer une affection aiguë | Les maladies chroniques facilitent le diagnostic des affections aiguës", "V Il faut hiérarchiser les problèmes | Les problèmes ont la même priorité", "F Il faut chercher une cause unique | Plusieurs causes peuvent coexister", "F Tout symptôme nouveau s’explique par le vieillissement | Un symptôme nouveau ne s’explique pas par le seul vieillissement")))
C(Carte("pag-semio", "130-09", "signes", "Sémiologie du sujet âgé", "multi", 1,
    "Quelles particularités sémiologiques chez le sujet âgé ?",
    ["Présentations atypiques, fièvre absente, confusion, chute, perte d’autonomie"],
    ["Atypie", "Syndromes gériatriques"],
    "Spécificités sémiologiques",
    "Chez le sujet âgé, les maladies se présentent souvent de façon atypique ou pauci-symptomatique : fièvre absente ou modérée lors d’infections, douleur atténuée (infarctus indolore, péritonite sans contracture), et révélation par un syndrome gériatrique non spécifique (confusion, chute, perte d’autonomie, anorexie, incontinence). Toute modification brutale de l’état antérieur doit faire rechercher une affection aiguë.",
    CNEG, saisie=multiple("+Infection sans fièvre", "+Infarctus sans douleur thoracique", "+Pneumonie révélée par une confusion", "+Affection aiguë révélée par une chute", "Fièvre plus élevée que chez l’adulte jeune", "Douleur thoracique toujours typique")))
C(Carte("pag-polymedication", "130-10", "medicaments", "Polymédication", "single", 1,
    "À partir de combien de médicaments parle-t-on de polymédication ?",
    ["5"],
    ["OMS", "Iatrogénie"],
    "Définition",
    "La polymédication se définit par la prise régulière d’au moins 5 médicaments (au moins 10 : polymédication excessive). Elle est souvent justifiée par la polypathologie, mais augmente le risque d’effets indésirables, d’interactions et de mauvaise observance. On distingue la polymédication appropriée de la polymédication inappropriée ; la révision régulière de l’ordonnance (outils STOPP/START, liste de Laroche) permet de déprescrire.",
    HASPM, saisie=unique("+5", "3", "8", "10")))
C(Carte("pag-fragilite", "130-11", "maladies", "Fragilité", "single", 1,
    "Comment définit-on la fragilité en gériatrie ?",
    ["Diminution des réserves, réversible, risque d’événements défavorables"],
    ["Prévention possible", "Adaptation"],
    "Définition",
    "La fragilité est un syndrome clinique qui reflète une diminution des capacités physiologiques de réserve, altérant les mécanismes d’adaptation au stress. Elle expose à un risque accru de chute, de dépendance, d’hospitalisation, d’institutionnalisation et de décès. Elle est potentiellement réversible (activité physique, nutrition) et s’intercale entre la robustesse et la dépendance : une personne fragile n’est pas encore dépendante.",
    HASF, saisie=unique("+Réserves diminuées, état réversible", "Dépendance pour les activités de base", "Présence d’au moins trois maladies chroniques", "Âge supérieur à 85 ans")))
C(Carte("pag-egs-def", "130-12", "methodologie", "Définition de l’évaluation gériatrique standardisée", "truefalse", 2,
    "Évaluation gériatrique standardisée : vrai ou faux ?",
    ["Multidimensionnelle, interdisciplinaire, aboutit à un plan de soins"],
    ["Plusieurs professionnels", "Plan personnalisé"],
    "EGS",
    "L’évaluation gériatrique standardisée est une démarche diagnostique multidimensionnelle et interdisciplinaire (médecin, infirmier, ergothérapeute, kinésithérapeute, diététicien, assistant social) qui explore les capacités médicales, fonctionnelles, psychologiques et sociales du patient âgé, à l’aide d’outils validés, pour aboutir à un plan de soins et d’aides personnalisé et suivi. Elle a montré une réduction de la mortalité et de l’institutionnalisation.",
    CNEG, saisie=vrai_faux("V Elle est multidimensionnelle | Elle est centrée sur un organe unique", "V Elle est interdisciplinaire | Elle est réalisée par le gériatre sans autre intervenant", "V Elle aboutit à un plan de soins personnalisé | Elle aboutit à un simple score", "F Elle se limite au MMSE | Elle explore plusieurs domaines au-delà du MMSE", "F Elle est réservée aux patients dépendants | Elle concerne aussi les patients autonomes fragiles")))
C(Carte("pag-outils-globaux", "130-13", "scores", "Repérage de la fragilité", "multi", 2,
    "Quels sont les critères de fragilité de Fried ?",
    ["Perte de poids, épuisement, faiblesse, marche lente, sédentarité"],
    ["Trois critères", "Préfragile"],
    "Outils de repérage",
    "Le phénotype de fragilité de Fried comporte 5 critères : perte de poids involontaire (plus de 4,5 kg ou 5 % en un an), épuisement ressenti, faiblesse musculaire (force de préhension diminuée), vitesse de marche lente, faible activité physique. Fragile à partir de 3 critères, préfragile avec 1 ou 2. En soins primaires, on peut utiliser la grille du gérontopôle de Toulouse ; l’évaluation globale repose ensuite sur l’EGS. Les troubles cognitifs ne font pas partie des 5 critères de Fried.",
    HASF, saisie=multiple("+Perte de poids involontaire", "+Épuisement", "+Force de préhension diminuée", "+Vitesse de marche lente", "+Sédentarité", "Troubles cognitifs")))
C(Carte("pag-pec-specifique", "130-14", "prises-en-charge", "Spécificités de la prise en charge", "multi", 1,
    "Quelles mesures sont spécifiques à l’hospitalisation d’un patient âgé ?",
    ["Lever précoce, éviter sonde et contention, adapter les doses, réviser l’ordonnance"],
    ["Dépendance iatrogène", "DFG"],
    "Prise en charge",
    "Spécificités : prévention de la dépendance iatrogène liée à l’hospitalisation (lever et mobilisation précoces, éviter sonde urinaire, contention, alitement, couches), nutrition et hydratation, adaptation des posologies à la fonction rénale (DFG) et au poids, révision et déprescription de l’ordonnance, prévention de la confusion, préparation précoce de la sortie avec les aidants, respect des souhaits et des directives anticipées. L’âge seul ne contre-indique pas un traitement.",
    CNEG, saisie=multiple("+Lever précoce", "+Éviter la sonde urinaire", "+Adapter les doses au DFG", "+Préparer la sortie dès l’admission", "Alitement prolongé par précaution", "Sonde urinaire systématique")))
C(Carte("pag-fried-cas", "130-15", "scores", "Critères de fragilité en pratique", "single", 2,
    "Sujet âgé : perte de 5 kg en un an, marche lente, épuisement. Statut ?",
    ["Fragile"],
    ["Trois critères", "Réversible"],
    "Critères de fragilité",
    "Avec 3 critères de Fried sur 5 (perte de poids involontaire, vitesse de marche lente, épuisement), cette patiente est fragile. Avec 1 ou 2 critères, elle serait préfragile ; sans critère, robuste. La fragilité justifie une évaluation gériatrique et un plan d’intervention (activité physique, nutrition, révision des médicaments, prévention des chutes).",
    HASF, saisie=unique("+Fragile", "Robuste", "Préfragile", "Dépendante")))
C(Carte("pag-exemples", "130-16", "signes", "Exemples de présentations atypiques", "match", 2,
    "Associe chaque affection à sa présentation fréquente chez le sujet âgé.",
    ["Hyperthyroïdie : forme apathique ; infection urinaire : confusion ; hypothyroïdie : syndrome dépressif"],
    ["Apathique", "Confusion"],
    "Exemples",
    "Exemples : hyperthyroïdie apathique (amaigrissement, fibrillation atriale, asthénie, sans signes adrénergiques), hypothyroïdie confondue avec un syndrome dépressif ou un vieillissement, infection urinaire révélée par une confusion ou une chute, infarctus du myocarde sans douleur révélé par une dyspnée ou un malaise, appendicite ou perforation peu douloureuses, dépression masquée par des plaintes somatiques.",
    CNEG, saisie=appariement(("Hyperthyroïdie", "Forme apathique avec fibrillation atriale"), ("Infection urinaire", "Confusion ou chute"), ("Hypothyroïdie", "Ralentissement pris pour une dépression"), ("Infarctus du myocarde", "Dyspnée sans douleur"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pag-cascade": "edn-130-05-v58",
    "pag-vieillissement": "edn-130-06-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("pag-w-spec", "130-14", "prises-en-charge", "Spécificités de la prise en charge gériatrique", "single", 6,
    "Hospitalisation d’un sujet âgé : mesure préventive de la dépendance iatrogène ?",
    ["Mobilisation précoce"],
    ["Lever", "Marche", "Alitement"],
    "Prévention fonctionnelle",
    "Hospitalisation gériatrique : mobilisation précoce, éviter sondes et contentions, prévenir confusion, dénutrition, escarres, chutes ; réévaluation des traitements ; préparation précoce de la sortie.",
    CNEG, saisie=unique("+Mobilisation précoce", "Alitement strict", "Contention nocturne de principe", "Sonde urinaire à demeure préventive")))
C(Carte("pag-w-poly-dg", "130-08", "signes", "Polypathologie et diagnostic", "single", 6,
    "Sujet âgé polypathologique : principe de la démarche diagnostique ?",
    ["Plusieurs causes intriquées"],
    ["Parcimonie", "Intrication", "Cumul"],
    "Raisonnement",
    "Chez le sujet âgé polypathologique, un symptôme résulte souvent de plusieurs causes intriquées ; la loi de parcimonie (une cause unique) s’applique mal ; hiérarchiser selon le bénéfice attendu.",
    HASPM, saisie=unique("+Plusieurs causes intriquées", "Une cause unique à chercher", "Bilan exhaustif d’emblée", "Abstention de principe")))
C(Carte("pag-w-semio", "130-09", "signes", "Sémiologie du sujet âgé", "single", 6,
    "Pneumopathie du sujet âgé : présentation trompeuse fréquente ?",
    ["Confusion sans fièvre"],
    ["Atypique", "Pauvre", "Décompensation"],
    "Présentation",
    "Sujet âgé : sémiologie atypique ou pauvre (fièvre absente, douleur atténuée), révélation par une confusion, une chute, une perte d’autonomie, une décompensation d’un autre organe.",
    CNEG, saisie=unique("+Confusion sans fièvre", "Fièvre à 40 °C", "Toux productive abondante", "Douleur thoracique intense en coup de poignard")))
C(Carte("pag-w-glob", "130-01", "prises-en-charge", "Prise en charge globale du sujet âgé", "single", 6,
    "Prise en charge globale du sujet âgé : dimension à évaluer en plus du médical ?",
    ["Sociale et environnementale"],
    ["Aidants", "Domicile", "Autonomie"],
    "Approche globale",
    "Prise en charge globale : médicale, fonctionnelle (autonomie), cognitive, thymique, nutritionnelle, sociale et environnementale (aidants, logement, aides), selon les priorités du patient.",
    CNEG, saisie=unique("+Sociale et environnementale", "Génétique", "Esthétique", "Financière")))
C(Carte("pag-w-casc", "130-05", "mecanismes", "Cascade gériatrique", "single", 6,
    "Cascade gériatrique : définition ?",
    ["Décompensations en chaîne"],
    ["Organes fragiles", "Événement aigu", "Domino"],
    "Mécanisme",
    "Cascade gériatrique : un événement aigu entraîne la décompensation successive de plusieurs organes fragilisés. Cercle vicieux : une conséquence aggrave sa propre cause (ex. dénutrition et infections).",
    CNEG, saisie=unique("+Décompensations en chaîne", "Prescription en cascade", "Chutes répétées", "Vieillissement normal")))
C(Carte("pag-w-vp", "130-06", "maladies", "Vieillissement pathologique", "single", 6,
    "Vieillissement pathologique : définition ?",
    ["Vieillissement avec maladies et incapacités"],
    ["Comorbidités", "Perte d’autonomie", "Déclin"],
    "Trajectoire",
    "Vieillissement : réussi (sans pathologie, fonctions préservées), usuel (atteintes liées à l’âge sans maladie), pathologique (maladies évolutives, incapacités, dépendance).",
    CNEG, saisie=unique("+Vieillissement avec maladies et incapacités", "Vieillissement sans maladie", "Âge supérieur à 85 ans", "Marche ralentie isolée")))
C(Carte("pag-w-polyp", "130-07", "maladies", "Polypathologie", "single", 6,
    "Polypathologie : définition habituelle ?",
    ["Au moins deux maladies chroniques"],
    ["Comorbidités", "Chronicité", "Coexistence"],
    "Critère",
    "Polypathologie : coexistence d’au moins deux maladies chroniques (souvent 3 ou plus chez le sujet âgé), exposant à la polymédication, à la iatrogénie et à la complexité des soins.",
    HASPM, saisie=unique("+Au moins deux maladies chroniques", "Une maladie aiguë", "Plus de dix médicaments", "Handicap moteur unique")))
C(Carte("pag-w-polym", "130-10", "medicaments", "Polymédication", "single", 6,
    "Polymédication : outil d’aide à la détection des prescriptions inappropriées chez le sujet âgé ?",
    ["Critères STOPP/START"],
    ["Liste", "Révision", "Iatrogénie"],
    "Outil",
    "Polymédication (≥ 5 médicaments, ou ≥ 10 pour l’hyperpolymédication) : réévaluer chaque traitement, outils STOPP/START, liste de Laroche ; risque iatrogène, chutes, confusion.",
    CNEG, saisie=unique("+Critères STOPP/START", "Score de Glasgow", "Grille AGGIR", "MMSE")))
C(Carte("pag-w-frag", "130-11", "maladies", "Fragilité", "single", 6,
    "Fragilité : caractère qui en fait une cible de prévention ?",
    ["Réversibilité"],
    ["Prédépendance", "Intervention", "Réserves"],
    "Potentiel",
    "Fragilité : diminution des réserves physiologiques exposant aux événements péjoratifs (chutes, hospitalisation, dépendance) ; état potentiellement réversible, cible de prévention (activité, nutrition, revue des traitements).",
    HASF, saisie=unique("+Réversibilité", "Irréversibilité", "Lien direct avec l’âge civil", "Synonyme de dépendance totale")))
C(Carte("pag-w-egs", "130-12", "scores", "Évaluation gériatrique standardisée", "single", 6,
    "Évaluation gériatrique standardisée : outil évaluant l’autonomie pour les activités de base ?",
    ["Échelle ADL de Katz"],
    ["Toilette", "Habillage", "Continence"],
    "Autonomie de base",
    "EGS : autonomie (ADL de Katz, IADL de Lawton), cognition (MMSE), thymie (GDS), nutrition (MNA), marche et équilibre (appui unipodal, Timed Up and Go), social, traitements.",
    CNEG, saisie=unique("+Échelle ADL de Katz", "MMSE", "Échelle GDS", "MNA")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("pag-q-pec1", "130-14", "medicaments", "Posologies gériatriques", "single", 4,
    "Sujet âgé : paramètre guidant l’adaptation des posologies ?",
    ["Fonction rénale"],
    ["Clairance", "Élimination", "Iatrogénie"],
    "Prescription",
    "Spécificités gériatriques : prévention de la dépendance iatrogène liée à l’hospitalisation (lever précoce, éviter sonde et contention), adaptation des posologies à la fonction rénale, révision des ordonnances ; l’âge seul ne contre-indique pas un traitement.",
    CNEG, saisie=unique("+Fonction rénale", "Poids", "Taille", "Groupe sanguin")))
C(Carte("pag-q-pec2", "130-14", "methodologie", "Âge et traitement", "truefalse", 4,
    "Prise en charge gériatrique : vrai ou faux ?",
    ["Décision individualisée"],
    ["Âge", "Évaluation"],
    "Principe",
    "L’âge seul ne contre-indique pas un traitement : la décision repose sur l’évaluation gériatrique (autonomie, comorbidités, espérance de vie, souhaits).",
    HASPM, saisie=vrai_faux("V L’âge seul ne contre-indique pas un traitement | Le grand âge contre-indique les traitements lourds",
                            "V La contention favorise la dépendance | La contention prévient la dépendance",
                            "F La sonde urinaire prévient les chutes | La sonde urinaire favorise les chutes")))
C(Carte("pag-q-sem1", "130-09", "signes", "Infarctus du sujet âgé", "single", 5,
    "Infarctus du myocarde chez le grand âge : présentation fréquente ?",
    ["Sans douleur thoracique"],
    ["Atypique", "Indolore", "Dyspnée"],
    "Sémiologie",
    "Chez le sujet âgé, les maladies se présentent souvent de façon atypique : infarctus sans douleur thoracique, pneumopathie sans fièvre avec confusion, révélation par un syndrome gériatrique (chute, confusion, perte d’autonomie) ; toute modification brutale de l’état antérieur impose de chercher une affection aiguë.",
    CNEG, saisie=unique("+Sans douleur thoracique", "Douleur typique constrictive", "Fièvre élevée", "Souffle cardiaque nouveau")))
C(Carte("pag-q-sem2", "130-09", "signes", "Révélation gériatrique", "multi", 4,
    "Sujet âgé : syndromes gériatriques révélant une affection aiguë ?",
    ["Chute", "Confusion", "Perte d’autonomie"],
    ["Atypique", "Décompensation", "Non spécifique"],
    "Présentation",
    "Une affection aiguë du sujet âgé peut se révéler par une chute, une confusion, une perte d’autonomie ou une anorexie, sans signe d’organe.",
    CNEG, saisie=multiple("+Chute", "+Confusion", "+Perte d’autonomie", "Éruption cutanée", "Polyurie")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pag-d-poly1", "130-10", "maladies", "Polymédication", "truefalse", 4,
    "Polymédication du sujet âgé : vrai ou faux ?",
    ["Appropriée ou inappropriée"],
    ["Ordonnance", "Polypathologie"],
    "Bénéfice-risque",
    "Polymédication : prise de plusieurs médicaments (souvent ≥ 5) ; souvent justifiée par la polypathologie, mais augmente le risque d’effets indésirables, d’interactions et de mauvaise observance. On distingue la polymédication appropriée de l’inappropriée (excessive, sous-prescription, mauvaise prescription) ; la révision régulière de l’ordonnance est la règle.",
    CNEG, saisie=vrai_faux(
        "V Elle peut être appropriée | Elle est par définition inappropriée",
        "V Elle augmente le risque d’effets indésirables | Elle diminue le risque d’effets indésirables",
        "V Elle favorise la mauvaise observance | Elle améliore l’observance",
        "V La révision régulière de l’ordonnance est recommandée | La révision de l’ordonnance est réservée à l’hôpital")))
C(Carte("pag-d-frag1", "130-11", "maladies", "Fragilité", "single", 4,
    "Fragilité gériatrique : position entre quels états ?",
    ["Robustesse et dépendance"],
    ["Réserve", "Réversible"],
    "Continuum",
    "La fragilité est un syndrome clinique reflétant une diminution des capacités physiologiques de réserve, altérant les mécanismes d’adaptation au stress ; elle expose à un risque accru de chute, d’hospitalisation, de dépendance et de décès. Elle s’intercale entre la robustesse et la dépendance : une personne fragile n’est pas encore dépendante, et l’état est réversible (activité physique, nutrition).",
    CNEG, saisie=unique("+Robustesse et dépendance", "Dépendance et fin de vie", "Démence et confusion", "Dénutrition et sarcopénie sévère")))
C(Carte("pag-d-frag2", "130-11", "prises-en-charge", "Réversibilité de la fragilité", "single", 5,
    "Fragilité : intervention la mieux démontrée pour la faire régresser ?",
    ["Activité physique"],
    ["Réversible", "Muscle"],
    "Prévention",
    "La fragilité est potentiellement réversible : activité physique (renforcement, équilibre), correction nutritionnelle, révision des médicaments.",
    CNEG, saisie=unique("+Activité physique", "Repos prolongé à domicile", "Supplémentation en fer intraveineux", "Benzodiazépine au coucher")))
C(Carte("pag-d-pp1", "130-08", "maladies", "Polypathologie et diagnostic", "single", 5,
    "Sujet âgé polypathologique : principe diagnostique à abandonner ?",
    ["Rasoir d’Ockham"],
    ["Cause unique", "Parcimonie"],
    "Raisonnement",
    "Chez le sujet âgé polypathologique, plusieurs causes s’additionnent (le rasoir d’Ockham ne s’applique pas) ; les symptômes sont intriqués (dyspnée par insuffisance cardiaque et BPCO), les examens plus difficiles à interpréter ; on hiérarchise selon le bénéfice attendu et le rapport bénéfice-risque des examens invasifs.",
    CNEG, saisie=unique("+Rasoir d’Ockham", "Interrogatoire de l’entourage", "Hiérarchisation des problèmes", "Évaluation gériatrique standardisée")))
C(Carte("pag-d-pp2", "130-08", "prises-en-charge", "Examens invasifs du sujet âgé", "single", 5,
    "Polypathologie : critère pour décider d’un examen invasif ?",
    ["Bénéfice attendu pour le patient"],
    ["Conséquence thérapeutique", "Rapport"],
    "Décision",
    "Un examen invasif n’est justifié que s’il modifie la prise en charge et si le bénéfice attendu dépasse le risque.",
    CNEG, saisie=unique("+Bénéfice attendu pour le patient", "Âge chronologique du patient", "Disponibilité de l’appareil dans le service", "Souhait exprimé par la famille")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("pag-b-pp2", "130-07", "maladies", "Fréquence de la polypathologie", "single", 5,
    "Polypathologie après 75 ans : fréquence ?",
    ["Majorité"],
    ["Âge", "Chronique"],
    "Proportion",
    "La polypathologie concerne la majorité des personnes de plus de 75 ans.",
    CNEG, saisie=unique("+Majorité", "Moins de 5 %", "Environ 10 %", "Exceptionnelle")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("pag-n-glo1", "130-01", "prises-en-charge", "Prise en charge gériatrique globale", "truefalse", 4,
    "Prise en charge globale du sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Multidimensionnelle", "Plan"],
    "Principes",
    "La prise en charge gériatrique est globale et multidimensionnelle, tient compte des souhaits du patient et aboutit à un plan personnalisé de soins et d’aides, coordonné avec le médecin traitant.",
    CNEG, saisie=vrai_faux("V Elle tient compte des souhaits du patient | Elle prime sur les souhaits du patient", "V Elle aboutit à un plan de soins et d’aides | Elle aboutit à une liste de diagnostics", "V Elle se coordonne avec le médecin traitant | Elle se fait sans le médecin traitant")))
C(Carte("pag-n-cas2", "130-05", "prises-en-charge", "Prévenir la cascade", "multiple", 4,
    "Cascade gériatrique : mesures de prévention ?",
    ["Mobilisation précoce", "Nutrition", "Limiter l’iatrogénie"],
    ["Domino", "Hospitalisation"],
    "Prévention",
    "La cascade et le cercle vicieux gériatriques justifient une prise en charge précoce : mobilisation, nutrition, prévention de l’iatrogénie, hydratation, éviter la contention et la sonde urinaire.",
    CNEG, saisie=multiple("+Mobilisation précoce", "+Nutrition", "+Limiter l’iatrogénie", "Alitement prolongé", "Sonde urinaire préventive")))
C(Carte("pag-n-egs1", "130-12", "maladies", "Évaluation gériatrique standardisée", "single", 4,
    "EGS : bénéfice démontré ?",
    ["Moins de décès"],
    ["Multidomaine", "Outils validés"],
    "Bénéfice",
    "L’EGS explore les capacités médicales, cognitives, fonctionnelles, nutritionnelles et sociales à l’aide d’outils validés (ADL, IADL de Lawton, MMSE, MNA, appui unipodal), en équipe (dont assistant social) ; elle réduit la mortalité et les institutionnalisations.",
    CNEG, saisie=unique("+Moins de décès", "Moins de prescriptions d’examens biologiques", "Diagnostic plus rapide des cancers", "Durée de séjour plus longue")))
C(Carte("pag-n-egs2", "130-12", "imagerie", "Outils de l’EGS", "match", 4,
    "EGS : associer outil et domaine exploré",
    ["Associer"],
    ["Fonctionnel", "Cognitif"],
    "Outils",
    "ADL de Katz et IADL de Lawton : autonomie ; MMSE : cognition ; MNA : nutrition ; appui unipodal : risque de chute.",
    CNEG, saisie=appariement(("IADL de Lawton", "Activités instrumentales"), ("MMSE", "Cognition"), ("MNA", "Nutrition"), ("Appui unipodal", "Risque de chute"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("pag-r-vp1", "130-06", "maladies", "Modes de vieillissement", "match", 4,
    "Associer mode de vieillissement et définition",
    ["Associer"],
    ["Rowe", "Âge"],
    "Trois modes",
    "Vieillissement réussi : pas ou peu de déclin ; habituel : atteintes liées à l’âge sans maladie ; pathologique : maladies évolutives et handicaps. Le vieillissement pathologique ne doit pas être confondu avec le vieillissement physiologique : un déclin ne doit pas être attribué à l’âge sans recherche de cause.",
    CNEG, saisie=appariement(("Réussi", "Déclin minime"), ("Habituel", "Atteintes sans maladie"), ("Pathologique", "Maladies et handicap"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("pag-t-fried2", "130-13", "seuils", "Fragilité : seuil", "single", 4,
    "Fried : fragile à partir de combien de critères ?",
    ["3"],
    ["Préfragile", "Phénotype"],
    "Fragilité",
    "Fried : 0 critère = robuste, 1-2 = préfragile, ≥ 3 = fragile.",
    HASF, saisie=unique("+3", "1", "2", "5")))
C(Carte("pag-t-sem1", "130-16", "signes", "Présentations atypiques du sujet âgé", "match", 4,
    "Sujet âgé : présentation atypique ?",
    ["Appariement"],
    ["Polypathologie", "Exemples"],
    "Sémiologie",
    "Exemples : infarctus indolore ou révélé par une confusion ; perforation peu douloureuse ; hyperthyroïdie apathique, sans signes adrénergiques, avec amaigrissement et asthénie ; infection sans fièvre ; dépression masquée par des plaintes somatiques.",
    HASPM, saisie=appariement(("Hyperthyroïdie", "Apathie, amaigrissement"), ("Dépression", "Plaintes somatiques"), ("Perforation digestive", "Peu douloureuse"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("pag-i-fri1", "130-15", "scores", "Critères de Fried", "multiple", 4,
    "Critères de fragilité de Fried ?",
    ["Perte de poids involontaire", "Vitesse de marche lente", "Faible force de préhension", "Épuisement ressenti"],
    ["Phénotype", "Pré-fragilité"],
    "Fried",
    "Phénotype de Fried (5 critères) : perte de poids involontaire, épuisement, faible activité physique, vitesse de marche lente, faible force de préhension. Fragile si ≥ 3 critères, pré-fragile si 1 ou 2. La fragilité justifie une évaluation gériatrique et un plan d’intervention.",
    HASF, saisie=multiple("+Perte de poids involontaire", "+Vitesse de marche lente", "+Faible force de préhension", "+Épuisement ressenti", "Polymédication", "Âge supérieur à 85 ans")))
C(Carte("pag-i-fri2", "130-15", "seuils", "Fried : seuils", "match", 4,
    "Nombre de critères de Fried et statut : appariez.",
    ["Appariement"],
    ["Phénotype", "Réversible"],
    "Fried",
    "0 critère : robuste. 1 ou 2 critères : pré-fragile. 3 critères ou plus : fragile, justifiant une évaluation gériatrique et un plan d’intervention.",
    HASF, saisie=appariement(("0 critère", "Robuste"), ("1 ou 2 critères", "Pré-fragile"), ("3 critères ou plus", "Fragile"))))
C(Carte("pag-i-egs1", "130-02", "scores", "EGS : outils", "match", 4,
    "Domaine de l’EGS et outil : appariez.",
    ["Appariement"],
    ["Gériatrie", "Pluridimensionnelle"],
    "EGS",
    "EGS : cognition (MMSE), thymie (mini-GDS), autonomie (ADL de Katz : toilette, habillage ; IADL), nutrition (MNA), équilibre (appui unipodal, Timed Up and Go), fardeau de l’aidant (grille de Zarit), évaluation sociale.",
    CNEG, saisie=appariement(("Thymie", "Mini-GDS"), ("Nutrition", "MNA"), ("Fardeau de l’aidant", "Grille de Zarit"), ("Équilibre", "Appui unipodal"), ("Autonomie de base", "ADL de Katz"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("pag-l-bou1", "130-03", "mecanismes", "Modèle de Bouchon", "match", 3,
    "Composante du modèle 1 + 2 + 3 : appariez.",
    ["Appariement"],
    ["Gériatrie", "Décompensation"],
    "Modèle",
    "Modèle de Bouchon : 1 = effets du vieillissement physiologique, qui réduit les réserves sans entraîner seul la décompensation ; 2 = maladies chroniques qui altèrent la fonction ; 3 = facteur précipitant aigu. Un facteur aigu peut suffire à décompenser un organe vieilli (1 + 3). Conséquence pratique : rechercher et traiter le ou les facteurs précipitants.",
    CNEG, saisie=appariement(("1", "Vieillissement physiologique"), ("2", "Maladies chroniques"), ("3", "Facteur précipitant aigu"))))
C(Carte("pag-l-bou2", "130-03", "mecanismes", "Vieillissement et décompensation", "unique", 3,
    "Modèle de Bouchon : rôle du vieillissement physiologique ?",
    ["Réduit les réserves, insuffisant pour décompenser"],
    ["Gériatrie", "Organe"],
    "Rôle",
    "Le vieillissement physiologique (composante 1) réduit les réserves fonctionnelles sans entraîner seul la décompensation ; celle-ci survient avec un facteur aigu (1 + 3), éventuellement sur maladie chronique (1 + 2 + 3).",
    CNEG, saisie=unique("+Réduit les réserves, insuffisant pour décompenser", "Provoque la décompensation sans autre facteur", "Sans effet sur les réserves", "Équivaut à une maladie chronique")))
C(Carte("pag-l-pre1", "130-04", "etiologies", "Facteurs précipitants en gériatrie", "multiple", 3,
    "Sujet âgé décompensé : facteurs précipitants fréquents ?",
    ["Modification de dose d’un médicament", "Hyponatrémie", "Changement d’environnement"],
    ["Gériatrie", "Décompensation"],
    "Facteurs",
    "Facteurs précipitants fréquents : infections, iatrogénie (nouveau médicament, modification de dose), troubles métaboliques (hyponatrémie, déshydratation, hypoglycémie), douleur, rétention urinaire, fécalome, changement d’environnement, deuil. Plusieurs peuvent coexister : ils doivent être recherchés en totalité.",
    HASPM, saisie=multiple("+Modification de dose d’un médicament", "+Hyponatrémie", "+Changement d’environnement", "Âge supérieur à 80 ans", "Sexe féminin")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("pag-s2-fra1", "130-11", "maladies", "Fragilité en gériatrie", "truefalse", 2,
    "Fragilité du sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âgé", "Réserve"],
    "Définition",
    "La fragilité est un syndrome clinique qui reflète une diminution des capacités physiologiques de réserve, altérant les mécanismes d’adaptation au stress ; elle expose à un risque accru de chute, d’hospitalisation, d’institutionnalisation et de décès. Elle est potentiellement réversible et cible de prévention (activité physique, correction nutritionnelle, revue des traitements).",
    HASF, saisie=vrai_faux("V Potentiellement réversible | Irréversible par définition", "V Réserve physiologique diminuée | Synonyme de dépendance", "V Cible de prévention | Sans intérêt préventif")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("pag-w2-cas1", "130-05", "mecanismes", "Cascade gériatrique", "truefalse", 3,
    "Cascade et cercle vicieux gériatriques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sujet âgé", "Fragilité"],
    "Effet domino",
    "Cascade gériatrique : un événement aigu entraîne la décompensation successive de plusieurs organes fragilisés (effet domino). Cercle vicieux gériatrique : la pathologie aiguë et ses traitements (alitement, contention, la sonde urinaire, iatrogénie) entraînent des complications (infections, escarres, dénutrition, perte d’autonomie). Prévenir : mobilisation précoce, éviter la contention et la sonde urinaire. La cascade et le cercle vicieux gériatriques justifient une prise en charge précoce.",
    CNEG, saisie=vrai_faux("V Décompensations successives d’organes | Atteinte d’un organe isolé", "V Éviter la sonde urinaire | Sonde urinaire de principe", "V Mobilisation précoce | Alitement prolongé protecteur")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("pag-x2-fri1", "130-13", "signes", "Critères de fragilité de Fried", "multiple", 2,
    "Phénotype de fragilité de Fried : critères ?",
    ["Perte de poids involontaire", "Vitesse de marche lente", "Faible force de préhension"],
    ["Gériatrie", "Fragilité"],
    "Phénotype",
    "Phénotype de Fried, 5 critères : perte de poids involontaire, épuisement, faible activité physique, vitesse de marche lente, faible force de préhension. 0 critère = robuste, 1-2 = préfragile, ≥ 3 = fragile. Les troubles cognitifs ne font pas partie des 5 critères. Repérage possible par la grille du gérontopôle de Toulouse, puis EGS.",
    CNEG, saisie=multiple("+Perte de poids involontaire", "+Vitesse de marche lente", "+Faible force de préhension", "Troubles cognitifs", "Hypertension artérielle")))
C(Carte("pag-x2-fri2", "130-13", "seuils", "Interprétation du score de Fried", "match", 2,
    "Associer chaque nombre de critères de Fried au statut.",
    ["Appariement"],
    ["Gériatrie", "Fragilité"],
    "Score",
    "Fried : 0 critère = robuste, 1 ou 2 = préfragile, 3 ou plus = fragile ; l’évaluation globale repose ensuite sur l’évaluation gériatrique standardisée.",
    CNEG, saisie=appariement(("0 critère", "Robuste"), ("1 ou 2 critères", "Préfragile"), ("3 critères ou plus", "Fragile"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("pag-b3-poly1", "130-07", "sante-publique", "Polypathologie : conséquences", "multiple", 2,
    "Polypathologie du sujet âgé : conséquences ?",
    ["Polymédication", "Risque iatrogène accru", "Hiérarchiser les traitements"],
    ["Âgé", "Maladies"],
    "Conséquences",
    "Polypathologie : coexistence d’au moins deux maladies chroniques, majoritaire après 75 ans ; elle s’accompagne de polymédication, d’un risque iatrogène accru, d’une complexité des soins, et impose de hiérarchiser les problèmes et les traitements selon le pronostic et les priorités du patient.",
    HASPM, saisie=multiple("+Polymédication", "+Risque iatrogène accru", "+Hiérarchiser les traitements", "Arrêt de tout traitement préventif", "Prescription selon chaque recommandation isolée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("pag-c3-hosp1", "130-14", "prises-en-charge", "Hospitalisation du sujet âgé : mesures", "multiple", 2,
    "Hospitalisation du sujet âgé : mesures spécifiques ?",
    ["Anticipation de la sortie", "Révision de l’ordonnance", "Prévention de la confusion"],
    ["Gériatrie", "Hôpital"],
    "Mesures",
    "Hospitalisation gériatrique : prévention de la dépendance iatrogène liée à l’hospitalisation (lever précoce, mobilisation), prévenir confusion, dénutrition, chutes, escarres ; adapter les posologies à la fonction rénale, révision de l’ordonnance ; décision individualisée, respect des souhaits et des directives anticipées ; anticipation de la sortie.",
    CNEG, saisie=multiple("+Anticipation de la sortie", "+Révision de l’ordonnance", "+Prévention de la confusion", "Repos strict au lit", "Sonde urinaire systématique")))
C(Carte("pag-c3-atyp1", "130-09", "signes", "Sujet âgé : présentations atypiques", "match", 2,
    "Affection du sujet âgé et présentation : appariez.",
    ["Appariement"],
    ["Gériatrie", "Sémiologie"],
    "Atypique",
    "Chez le sujet âgé, les maladies se présentent souvent de façon atypique, pauci-symptomatique, et révélation par un syndrome gériatrique non spécifique (chute, confusion, perte d’autonomie) ou une décompensation d’un autre organe : pneumopathie sans fièvre révélée par une confusion, infarctus sans douleur thoracique, péritonite sans contracture ; toute modification brutale de l’état antérieur impose de chercher une affection aiguë.",
    CNEG, saisie=appariement(("Pneumopathie", "Confusion sans fièvre"), ("Péritonite", "Sans contracture"), ("Infarctus du myocarde", "Sans douleur thoracique"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("pag-h3-poly1", "130-07", "maladies", "Polypathologie : définition", "truefalse", 2,
    "Polypathologie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âge", "Maladies"],
    "Définition",
    "La polypathologie est la coexistence chez une même personne de plusieurs maladies chroniques (souvent 3 ou plus selon les définitions) ; elle concerne la majorité des personnes de plus de 75 ans ; elle expose à la complexité des soins et impose de hiérarchiser les problèmes selon les priorités et les souhaits du patient.",
    CNEG, saisie=vrai_faux("V Majorité des plus de 75 ans | Minorité des plus de 75 ans", "V Hiérarchiser selon les priorités du patient | Traiter chaque maladie selon son guide", "F Une maladie aiguë suffit | Plusieurs maladies chroniques")))
C(Carte("pag-h3-sem1", "130-09", "signes", "Sujet âgé : sémiologie atypique", "truefalse", 2,
    "Sémiologie du sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âge", "Clinique"],
    "Atypie",
    "Chez le sujet âgé, les maladies se présentent souvent de façon atypique et pauci-symptomatique (fièvre modérée lors d’infections, péritonite sans contracture), révélation par un syndrome gériatrique non spécifique (chute, confusion, anorexie) ou une décompensation d’un autre organe ; toute modification brutale de l’état antérieur impose de chercher une affection aiguë.",
    CNEG, saisie=vrai_faux("V Péritonite possible sans contracture | Contracture de règle dans la péritonite", "V Fièvre souvent modérée lors d’infections | Fièvre souvent plus élevée lors d’infections", "F Modification brutale liée au vieillissement | Modification brutale : chercher une affection aiguë")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-130-01", "130-01", "scores", "Gériatrie", "unique", 5,
    "Bilan gériatrique : échelle de dépistage de la dénutrition ?",
    ["MNA"],
    ["Dix-huit questions", "Appétit, poids, mobilité"],
    "Exploration",
    "MNA : état nutritionnel ; GDS : dépression ; ADL/IADL : autonomie ; MMSE : cognition.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+MNA", "MMSE", "GDS", "ADL")))
C(Carte("v70-130-02", "130-08", "signes", "Gériatrie", "unique", 5,
    "Infarctus du sujet très âgé : présentation souvent ?",
    ["Sans douleur"],
    ["Dyspnée, confusion, chute", "ECG facile"],
    "Sémiologie",
    "Après 80 ans, dyspnée, malaise ou confusion remplacent souvent la douleur thoracique.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Sans douleur", "Douleur typique", "Fièvre", "Douleur du bras isolée")))
C(Carte("v70-130-03", "130-10", "medicaments", "Polymédication", "unique", 5,
    "Omission d’un traitement utile chez un sujet âgé : quel terme ?",
    ["Sous-prescription"],
    ["START", "Anticoagulant de la FA"],
    "Repère",
    "Overuse (excès), misuse (inapproprié), underuse (insuffisant) : START repère les omissions.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Sous-prescription", "Mésusage", "Surprescription", "Inobservance")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-130-04", "130-06", "maladies", "Vieillissement", "unique", 6,
    "Vieillissement : que mesure le phénotype de Fried ?",
    ["Fragilité"],
    ["Cinq critères", "Vitesse de marche"],
    "Diagnostic",
    "Fragile à partir de trois critères, pré-fragile à un ou deux.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Fragilité", "Mémoire", "Dénutrition sévère", "Dépression")))
C(Carte("v70-130-05", "130-08", "etiologies", "Polypathologie", "unique", 7,
    "Sujet âgé : quel traitement ancien peut masquer une tachycardie ?",
    ["Bêtabloquant"],
    ["Sepsis ou hémorragie trompeurs", "Relire l’ordonnance"],
    "Étiologie",
    "Fièvre et hyperleucocytose peuvent aussi manquer.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Bêtabloquant", "Antiagrégant", "Metformine", "Paracétamol")))
C(Carte("v70-130-06", "130-14", "sante-publique", "Gériatrie", "unique", 5,
    "Vieillard fragile hospitalisé en chirurgie : quelle équipe demander ?",
    ["Équipe mobile de gériatrie"],
    ["Intervient à l’hôpital", "Avis et conseils"],
    "Acteur",
    "Elle existe aussi pour les urgences et les EHPAD.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Équipe mobile de gériatrie", "Équipe de liaison pédiatrique", "Comité d’éthique", "Service d’hygiène")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-130-07", "130-01", "prises-en-charge", "Personne âgée", "unique", 6,
    "Sujet âgé : que place-t-on au centre du plan de soins ?",
    ["Ses propres objectifs"],
    ["Autonomie et qualité de vie", "Hiérarchiser"],
    "Prise en charge",
    "Traiter toutes les maladies à la fois peut nuire.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Ses propres objectifs", "Son âge civil", "Le nombre de lits", "Le bilan sanguin complet")))
C(Carte("v70-130-08", "130-05", "mecanismes", "Personne âgée", "unique", 7,
    "Schéma de Bouchon : que représente le facteur 3 ?",
    ["La maladie aiguë"],
    ["Précipitant", "Pousse sous le seuil"],
    "Mécanisme",
    "Facteur 1 : âge ; facteur 2 : maladies chroniques.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+La maladie aiguë", "Le vieillissement normal", "La maladie chronique", "Le handicap social")))
C(Carte("v70-130-09", "130-06", "sante-publique", "Personne âgée", "unique", 7,
    "Fragilité selon Fried : quelle part des plus de 65 ans ?",
    ["Environ 10 à 15 %"],
    ["Cinq critères", "État réversible"],
    "Proportion",
    "Les pré-fragiles sont environ 40 %.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Environ 10 à 15 %", "Environ 1 %", "Environ 50 %", "Environ 80 %")))
C(Carte("v70-130-10", "130-10", "sante-publique", "Polymédication", "unique", 6,
    "Polymédication excessive : à partir de combien de médicaments ?",
    ["10"],
    ["Chaque jour", "Iatrogénie"],
    "Nombre",
    "Au-delà de 5, on parle déjà de polymédication.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+10", "5", "3", "20")))
C(Carte("v70-130-11", "130-12", "scores", "Évaluation gériatrique", "unique", 7,
    "Vitesse de marche : sous quel seuil suspecter une fragilité ?",
    ["0,8 m/s"],
    ["Test sur 4 mètres", "Sarcopénie"],
    "Repère",
    "Une allure sous 0,6 m/s prédit des hospitalisations.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+0,8 m/s", "0,2 m/s", "2 m/s", "3 m/s")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-130-12", "130-14", "medicaments", "Personne âgée", "unique", 6,
    "Critères STOPP/START : à quoi servent-ils ?",
    ["Réviser l’ordonnance"],
    ["Prescription inappropriée", "Omissions"],
    "Traitement",
    "STOPP : à arrêter ; START : à débuter.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Réviser l’ordonnance", "Dépister la démence", "Évaluer la marche", "Mesurer la dénutrition")))
C(Carte("v70-130-13", "130-16", "signes", "Personne âgée", "unique", 6,
    "Pneumopathie du sujet âgé : quel signe vital s’altère souvent seul ?",
    ["Fréquence respiratoire"],
    ["Sans toux ni fièvre", "> 25/min"],
    "Sémiologie",
    "La compter une minute entière.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Fréquence respiratoire", "Diurèse", "Pouls pédieux", "Tension oculaire")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-130-14", "130-01", "prises-en-charge", "Sujet âgé", "unique", 7,
    "Personne âgée : quel professionnel évalue l’aménagement du logement ?",
    ["Ergothérapeute"],
    ["Barres d’appui, éclairage", "Prévention des chutes"],
    "Acteur",
    "Financement : APA, Anah.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Ergothérapeute", "Orthophoniste", "Podologue", "Psychologue")))
C(Carte("v70-130-15", "130-05", "mecanismes", "Sujet âgé", "unique", 7,
    "Schéma 1+2+3 de Bouchon : que représente le 1 ?",
    ["Vieillissement physiologique"],
    ["Ne décompense jamais seul", "Réserves diminuées"],
    "Mécanisme",
    "2 : maladie chronique.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Vieillissement physiologique", "Maladie aiguë", "Accident", "Dénutrition")))
C(Carte("v70-130-16", "130-06", "mecanismes", "Sujet âgé", "unique", 7,
    "Vieillissement normal : quelle fonction cognitive ralentit ?",
    ["Vitesse de traitement"],
    ["Mémoire ancienne conservée", "Indiçage efficace"],
    "Mécanisme",
    "Pas de perte d’autonomie.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Vitesse de traitement", "Vocabulaire", "Langage écrit", "Reconnaissance des proches")))
C(Carte("v70-130-17", "130-07", "sante-publique", "Sujet âgé", "unique", 7,
    "Patient polypathologique : quel document coordonne ses soins ?",
    ["Plan personnalisé de santé"],
    ["Équipe pluriprofessionnelle", "Médecin traitant"],
    "Repère",
    "PPS, partagé avec le patient.",
    ("HAS 2014 · Prendre en charge une personne âgée polypathologique en soins primaires ; OMS, polymédication", "https://www.has-sante.fr"), saisie=unique("+Plan personnalisé de santé", "Certificat initial", "Protocole d’essai", "Directive anticipée")))
C(Carte("v70-130-18", "130-08", "signes", "Sujet âgé", "unique", 7,
    "Décompensation en cascade : quel nom porte cette suite de défaillances ?",
    ["Syndrome 1 + 2 + 3"],
    ["Vieillissement, maladie chronique, facteur aigu", "Bouchon"],
    "Sémiologie",
    "Modèle de Jean-Pierre Bouchon.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Syndrome 1 + 2 + 3", "Effet domino inversé", "Syndrome de Peyronie", "Loi de Wolff")))
C(Carte("v70-130-19", "130-08", "sante-publique", "Sujet âgé", "unique", 7,
    "Maladies chroniques multiples : quel objectif premier choisir ?",
    ["Celui du patient"],
    ["Priorités de vie", "Décision partagée"],
    "Santé publique",
    "Éviter les recommandations empilées.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Celui du patient", "Celui de la spécialité", "Celui du laboratoire", "Le plus récent")))
C(Carte("v70-130-20", "130-09", "signes", "Sujet âgé", "unique", 7,
    "Embolie pulmonaire du sujet très âgé : quelle présentation trompeuse ?",
    ["Malaise ou chute"],
    ["Dyspnée négligée", "D-dimères peu spécifiques"],
    "Sémiologie",
    "Décompensation cardiaque possible.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Malaise ou chute", "Hémoptysie abondante", "Douleur en étau", "Toux grasse")))
C(Carte("v70-130-21", "130-09", "signes", "Sujet âgé", "unique", 7,
    "Fécalome du sujet âgé : quel trouble digestif trompeur ?",
    ["Fausse diarrhée"],
    ["Souillures liquides", "Toucher rectal"],
    "Sémiologie",
    "Agitation et rétention urinaire associées.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Fausse diarrhée", "Vomissement de bile", "Rectorragie massive", "Dysphagie")))
C(Carte("v70-130-22", "130-10", "medicaments", "Sujet âgé", "unique", 7,
    "Révision d’ordonnance : que faire avant d’ajouter un médicament ?",
    ["En chercher un à supprimer"],
    ["Cascade médicamenteuse", "Indication encore valable"],
    "Traitement",
    "Un seul changement à la fois.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+En chercher un à supprimer", "Doubler les anciens", "Changer de pharmacie", "Prescrire un antivertigineux")))
C(Carte("v70-130-23", "130-11", "signes", "Sujet âgé", "unique", 7,
    "Fragilité de Fried : combien de critères définissent l’état pré-fragile ?",
    ["1 ou 2"],
    ["Cinq critères", "≥ 3 : fragile"],
    "Nombre",
    "Poids, fatigue, force, vitesse, activité.",
    ("HAS 2013 · Comment repérer la fragilité en soins ambulatoires ? ; Fried, J Gerontol 2001", "https://www.has-sante.fr"), saisie=unique("+1 ou 2", "3 ou plus", "4", "5")))
C(Carte("v70-130-24", "130-12", "prises-en-charge", "Sujet âgé", "unique", 7,
    "Évaluation gériatrique : quel test chronomètre lever, marche et demi-tour ?",
    ["Timed Up and Go"],
    ["Trois mètres", "> 20 s pathologique"],
    "Exploration",
    "Risque de chute.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Timed Up and Go", "Test de l’horloge", "Mini-GDS", "IADL")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-130-25", "130-02", "signes", "Évaluation gériatrique", "unique", 7,
    "MNA : sous quel total parler de mauvais état nutritionnel ?",
    ["< 17 sur 30"],
    ["IMC, repas, perte de poids", "Dix-huit questions"],
    "Seuil",
    "Forme courte : sur 14.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+< 17 sur 30", "< 5 sur 30", "< 28 sur 30", "< 12 sur 15")))
C(Carte("v70-130-26", "130-13", "signes", "Évaluation gériatrique", "unique", 7,
    "Dépistage hospitalier de la fragilité aux urgences : quel score français ?",
    ["TRST"],
    ["Triage Risk Screening Tool", "≥ 2 points"],
    "Évaluation",
    "Aussi grille ISAR.",
    ("HAS 2013 · Comment repérer la fragilité en soins ambulatoires ? ; Fried, J Gerontol 2001", "https://www.has-sante.fr"), saisie=unique("+TRST", "SOFA", "CURB-65", "APACHE")))
C(Carte("v70-130-27", "130-16", "signes", "Sujet âgé", "unique", 7,
    "Infarctus après 80 ans : quel mode de révélation est fréquent ?",
    ["Dyspnée ou malaise"],
    ["Douleur absente une fois sur deux", "ECG large"],
    "Sémiologie",
    "Confusion possible.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Dyspnée ou malaise", "Douleur constrictive typique", "Hémoptysie", "Fièvre isolée")))
C(Carte("v71-130-01", "130-05", "mecanismes", "Schéma de Bouchon", "unique", 5,
    "Schéma 1+2+3 de Bouchon : que représente le 2 ?",
    ["Maladie chronique"],
    ["Sujet âgé", "Décompensation d’organe"],
    "Facteur",
    "Le vieillissement (1) et la maladie chronique (2) rapprochent du seuil d’insuffisance, le facteur aigu (3) le fait franchir.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Maladie chronique", "Vieillissement normal", "Facteur aigu", "Isolement social")))
C(Carte("v71-130-02", "130-05", "mecanismes", "Effet domino", "unique", 4,
    "Bronchite, puis confusion, puis chute, puis escarre : quel concept ?",
    ["Cascade gériatrique"],
    ["Décompensations en chaîne", "Alitement"],
    "Concept",
    "Une petite maladie aiguë fait céder les organes l’un après l’autre. On agit tôt sur chaque maillon.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Cascade gériatrique", "Fragilité isolée", "Syndrome de glissement", "Vieillissement réussi")))
C(Carte("v71-130-03", "130-05", "mecanismes", "Modèle de Bouchon", "unique", 6,
    "Schéma de Bouchon : quel chiffre désigne l’âge seul ?",
    ["1"],
    ["Jamais seul en cause", "Âge"],
    "Chiffre",
    "2 est la maladie chronique, 3 le facteur déclenchant. L’âge seul ne fait pas défaillir un organe.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+1", "2", "3", "4")))
C(Carte("v71-130-04", "130-14", "prises-en-charge", "Âgé en chirurgie", "unique", 5,
    "Quelle équipe se déplace auprès d’un vieillard hospitalisé en orthopédie ?",
    ["Équipe mobile de gériatrie"],
    ["Avis au lit", "Autonomie, mémoire, médicaments"],
    "Équipe",
    "Elle conseille sur les médicaments, la confusion et la sortie.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Équipe mobile de gériatrie", "Hospitalisation à domicile", "Équipe de liaison psychiatrique", "SAMU")))
C(Carte("v71-130-05", "130-14", "prises-en-charge", "Marcher vite", "unique", 3,
    "Quelle mesure simple évite qu’une hospitalisation rende dépendant ?",
    ["Mobilisation précoce"],
    ["Lever dès le premier jour", "Fauteuil, marche"],
    "Mesure",
    "Dix jours au lit font perdre à un octogénaire l’équivalent de dix ans de muscle.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Mobilisation précoce", "Repos strict au lit", "Barrières de lit", "Sonde urinaire")))
C(Carte("v71-130-06", "130-14", "medicaments", "Outil d’ordonnance", "unique", 5,
    "Que passe-t-on en revue avec les critères STOPP/START ?",
    ["Ordonnance"],
    ["Médicaments à arrêter ou ajouter", "Après 65 ans"],
    "Objet",
    "STOPP repère le superflu et le dangereux, START l’oublié.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Ordonnance", "Mémoire", "Dentition", "Habitat")))
C(Carte("v71-130-07", "130-05", "mecanismes", "Dominos du vieillard", "unique", 3,
    "Comment appelle-t-on un accident aigu suivi d’autres chutes d’organes chez l’âgé ?",
    ["Cascade gériatrique"],
    ["Organe après organe", "Agir tôt"],
    "Concept",
    "On coupe la chaîne : boire, manger, bouger, simplifier les médicaments.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Cascade gériatrique", "Syndrome de fragilité", "Sarcopénie", "Polypathologie")))
C(Carte("v71-130-08", "130-05", "mecanismes", "Schéma en trois", "unique", 6,
    "Dans le modèle de Bouchon, à quoi correspond le chiffre 1 ?",
    ["Vieillissement physiologique"],
    ["Pente douce", "Pas de défaillance à lui seul"],
    "Élément",
    "Le 2 est la maladie chronique, le 3 l’accident aigu déclenchant.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Vieillissement physiologique", "Maladie chronique", "Accident aigu", "Iatrogénie")))
C(Carte("v71-130-09", "130-14", "medicaments", "Deux médicaments, un organe", "unique", 4,
    "Metformine et digoxine chez l’aîné : quelle fonction surveiller ?",
    ["Fonction rénale"],
    ["Créatinine et DFG", "Déshydratation à risque"],
    "Fonction",
    "Les deux s’éliminent par les urines et s’accumulent si le DFG baisse.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Fonction rénale", "Fonction respiratoire", "Fonction thyroïdienne", "Fonction auditive")))
C(Carte("v71-130-10", "130-09", "signes", "Vieux et essoufflé, ou pas", "unique", 5,
    "Embolie pulmonaire après 85 ans : qu’est-ce qui remplace la douleur ?",
    ["Malaise ou chute"],
    ["Pas de douleur", "Confusion parfois"],
    "Présentation",
    "On y pense devant une décompensation inexpliquée.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Malaise ou chute", "Toux grasse", "Prurit diffus", "Diarrhée fébrile")))
C(Carte("v71-130-11", "130-09", "signes", "Bouchon et fuites", "unique", 3,
    "Selles liquides chez un alité constipé : comment nomme-t-on ce piège ?",
    ["Fausse diarrhée"],
    ["Toucher rectal", "Bouchon dur"],
    "Terme",
    "Donner un ralentisseur aggrave la situation.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Fausse diarrhée", "Côlon irritable", "Diarrhée infectieuse", "Incontinence vraie")))
C(Carte("v71-130-12", "130-01", "prises-en-charge", "Plus qu’une ordonnance", "unique", 1,
    "Veuf de 84 ans au troisième étage sans ascenseur : quelle dimension explorer ?",
    ["Sociale et environnementale"],
    ["Aidants, logement, ressources", "Évaluation gériatrique"],
    "Dimension",
    "Elle est évaluée avec les aidants.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Sociale et environnementale", "Génétique", "Esthétique", "Professionnelle")))
C(Carte("v71-130-13", "130-01", "prises-en-charge", "Et vous, que souhaitez-vous ?", "unique", 1,
    "Plan de soins à 88 ans : qu’est-ce qui guide les priorités ?",
    ["Ses propres objectifs"],
    ["Décision partagée", "Autonomie"],
    "Guide",
    "Rester chez soi compte parfois plus qu’une HbA1c.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Ses propres objectifs", "Les souhaits du voisinage", "Le nombre de médicaments", "L’avis de l’assureur")))
C(Carte("v71-130-14", "130-01", "prises-en-charge", "Barres et tapis", "unique", 1,
    "Chutes à la maison à 80 ans : quel professionnel visite le logement ?",
    ["Ergothérapeute"],
    ["Barres d’appui, éclairage", "Gestes du quotidien"],
    "Professionnel",
    "Il propose aussi des aides techniques.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Ergothérapeute", "Orthophoniste", "Podologue", "Diététicien")))
C(Carte("v71-130-15", "130-06", "scores", "Cinq critères de Fried", "unique", 1,
    "Marche lente, fatigue, faible poigne : quel état recherche-t-on ?",
    ["Fragilité"],
    ["Réversible", "Trois critères sur cinq"],
    "État",
    "Elle est réversible, à la différence de la dépendance.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Fragilité", "Démence débutante", "Dépendance installée", "Dépression")))
C(Carte("v71-130-16", "130-06", "sante-publique", "Une minorité à repérer", "unique", 2,
    "Trois critères de Fried ou plus : combien de seniors concernés ?",
    ["Environ 10 à 15 %"],
    ["Plus de 65 ans à domicile", "Augmente avec l’âge"],
    "Fréquence",
    "Elle dépasse un quart des sujets après 85 ans.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Environ 10 à 15 %", "Environ 1 à 2 %", "Environ 50 à 60 %", "Environ 80 %")))
C(Carte("v71-130-17", "130-06", "mecanismes", "Plus lent, pas moins savant", "unique", 1,
    "Octogénaire sans maladie : quelle fonction décline tandis que le vocabulaire reste ?",
    ["Vitesse de traitement"],
    ["Vocabulaire conservé", "Double tâche difficile"],
    "Fonction",
    "Le vocabulaire et les connaissances restent stables.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Vitesse de traitement", "Connaissances générales", "Compréhension du langage", "Reconnaissance des visages")))
C(Carte("v71-130-18", "130-07", "maladies", "Aucune au premier rang", "unique", 2,
    "Diabète, BPCO et arthrose chez un même homme : que signifie « polypathologie » ?",
    ["Coexistence de plusieurs maladies chroniques"],
    ["Aucune maladie index", "Fréquente après 75 ans"],
    "Définition",
    "Aucune des affections n’y est au centre.",
    ("HAS 2014 · Prendre en charge une personne âgée polypathologique en soins primaires ; OMS, polymédication", "https://www.has-sante.fr"), saisie=unique("+Coexistence de plusieurs maladies chroniques", "Complications multiples d’une seule maladie", "Prise de cinq médicaments", "Perte d’autonomie")))
C(Carte("v71-130-19", "130-07", "seuils", "Le seuil le plus bas", "unique", 1,
    "À partir de combien d’affections parle-t-on de polypathologie ?",
    ["Au moins deux maladies chroniques"],
    ["Définition de l’OMS", "Durée prolongée"],
    "Seuil",
    "L’OMS retient ce seuil.",
    ("HAS 2014 · Prendre en charge une personne âgée polypathologique en soins primaires ; OMS, polymédication", "https://www.has-sante.fr"), saisie=unique("+Au moins deux maladies chroniques", "Au moins cinq maladies chroniques", "Une maladie chronique grave", "Dix symptômes")))
C(Carte("v71-130-20", "130-07", "prises-en-charge", "Une page pour toute l’équipe", "unique", 2,
    "Femme de 85 ans suivie par six soignants : quel écrit commun rédiger ?",
    ["Plan personnalisé de santé"],
    ["PPS", "Rédigé en équipe de ville"],
    "Document",
    "Le médecin traitant le rédige avec l’équipe de ville.",
    ("HAS 2014 · Prendre en charge une personne âgée polypathologique en soins primaires ; OMS, polymédication", "https://www.has-sante.fr"), saisie=unique("+Plan personnalisé de santé", "Certificat médical initial", "Projet d’accueil individualisé", "Protocole de soins infirmiers")))
C(Carte("v71-130-21", "130-08", "prises-en-charge", "Une seule maladie ? Rarement", "unique", 2,
    "Dyspnée à 87 ans, BPCO, valvulopathie et anémie connues : quel principe diagnostique suivre ?",
    ["Plusieurs causes intriquées"],
    ["Rasoir d’Ockham à oublier", "Cumul d’actions modestes"],
    "Principe",
    "Traiter chacune un peu améliore souvent beaucoup.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Plusieurs causes intriquées", "Une cause unique", "La cause la plus rare", "La cause la plus récente")))
C(Carte("v71-130-22", "130-08", "medicaments", "Un pouls trompeur", "unique", 1,
    "Hémorragie digestive à 84 ans, pouls à 68 : quelle ordonnance l’explique ?",
    ["Bêtabloquant"],
    ["Collyres compris", "Choc sous-estimé"],
    "Classe",
    "Même en collyre, il peut agir.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Bêtabloquant", "Statine", "Lévothyroxine", "Aspirine")))
C(Carte("v71-130-23", "130-08", "sante-publique", "D’abord ce qui compte pour lui", "unique", 1,
    "BPCO, diabète, arthrose, cancer lent : par quel objectif commencer le plan de soins ?",
    ["Celui du patient"],
    ["Décision partagée", "Déprescription"],
    "Objectif",
    "On hiérarchise ensuite les traitements.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Celui du patient", "Celui du spécialiste", "Celui de la famille", "Celui du laboratoire")))
C(Carte("v71-130-24", "130-08", "signes", "Un cœur qui souffre en silence", "unique", 1,
    "Confusion, chute, sus-décalage du ST à 91 ans : comment l’infarctus se présente-t-il souvent ?",
    ["Sans douleur"],
    ["ECG facile", "Dyspnée, malaise, confusion"],
    "Présentation",
    "Un ECG se fait donc au moindre malaise.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Sans douleur", "Douleur intense typique", "Fièvre élevée", "Hémoptysie")))
C(Carte("v71-130-25", "130-12", "scores", "Se laver, s’habiller, manger", "unique", 1,
    "Toilette, habillage, repas, continence, transferts, WC : quelle échelle les regroupe ?",
    ["Échelle ADL de Katz"],
    ["Six items", "Score maximal de 6"],
    "Échelle",
    "Le score va de 0 à 6.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Échelle ADL de Katz", "Échelle IADL de Lawton", "Mini-GDS", "Échelle de Norton")))
C(Carte("v71-130-26", "130-12", "scores", "Trois mètres, un fauteuil", "unique", 1,
    "Se lever d’un siège, parcourir 3 m, revenir s’asseoir : quel est ce test ?",
    ["Timed Up and Go"],
    ["Risque de chute", "Seuil de 14 à 20 secondes"],
    "Test",
    "Au-delà de 14 à 20 secondes, le risque de chute augmente.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Timed Up and Go", "Test de Tinetti", "Appui unipodal", "Test de marche de 6 minutes")))
C(Carte("v71-130-27", "130-12", "sante-publique", "Évaluer sauve des vies", "unique", 2,
    "Équipe mobile et plan de soins personnalisé d’un aîné hospitalisé : quel effet prouvé ?",
    ["Moins de décès"],
    ["Plus de retours au domicile", "Essais randomisés"],
    "Bénéfice",
    "Les patients rentrent aussi plus souvent chez eux.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Moins de décès", "Moins de caries", "Guérison de la démence", "Suppression de toute aide à domicile")))
C(Carte("v71-130-28", "130-12", "seuils", "Quatre mètres chronométrés", "unique", 2,
    "Couloir de 4 mètres et chronomètre : au-dessous de quelle allure parler de fragilité ?",
    ["0,8 m/s"],
    ["Cinq secondes pour quatre mètres", "Sarcopénie"],
    "Allure",
    "Elle entre aussi dans la définition de la sarcopénie.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+0,8 m/s", "0,1 m/s", "2 m/s", "3 m/s")))
C(Carte("v71-130-29", "130-16", "signes", "Compter avant d’ausculter", "unique", 2,
    "Pneumopathie à 88 ans, apyrexie, pas de toux : quel paramètre de surveillance bouge en premier ?",
    ["Fréquence respiratoire"],
    ["Au-delà de 25 par minute", "Se compte une minute"],
    "Paramètre",
    "On la compte pendant une minute entière.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Fréquence respiratoire", "Température", "Poids", "Diurèse")))
C(Carte("v71-130-30", "130-16", "signes", "Un cœur sans douleur", "unique", 2,
    "Syndrome coronaire à 86 ans : quels symptômes remplacent souvent la douleur thoracique ?",
    ["Dyspnée ou malaise"],
    ["Forme atypique fréquente", "ECG facile"],
    "Symptômes",
    "L’ECG doit être facile à demander.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Dyspnée ou malaise", "Toux et expectoration", "Prurit et ictère", "Fièvre et frissons")))
C(Carte("v71-130-31", "130-10", "seuils", "Une boîte bien remplie", "unique", 1,
    "Ordonnance d’un aîné : dès combien de lignes quotidiennes est-elle « polymédiquée » ?",
    ["5"],
    ["Risque iatrogène", "Révision annuelle"],
    "Nombre",
    "Chaque médicament ajouté accroît le risque de chute.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+5", "2", "12", "20")))
C(Carte("v71-130-32", "130-10", "scores", "Trop, ou pas assez", "unique", 2,
    "Quel outil liste les prescriptions à arrêter et celles à commencer après 65 ans ?",
    ["Critères STOPP/START"],
    ["Deux volets", "Par appareil"],
    "Outil",
    "La troisième version date de 2023.",
    ("Collège national des enseignants de gériatrie (CNEG) · Référentiel de gériatrie, item 130", "https://www.sfgg.org"), saisie=unique("+Critères STOPP/START", "Critères de Rome", "Critères de Light", "Critères de Beers seuls")))
