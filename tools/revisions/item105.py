"""Item 105 · Épilepsie de l’enfant et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

ILAE = ("ILAE 2014 · Définition clinique pratique de l’épilepsie", "https://doi.org/10.1111/epi.12550")
ILAE17 = ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709")
ILAE_EME = ("ILAE 2015 · Définition et classification de l’état de mal épileptique", "https://doi.org/10.1111/epi.13121")
SRLF = ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3")
CEN = ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr")
HAS = ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr")
ANSM = ("ANSM · Valproate et femmes en âge de procréer", "https://ansm.sante.fr")
SFP = ("SFP · Convulsions fébriles", "https://www.sfpediatrie.com")

LOT = Lot(items=[105], theme={105: "neuro"}, icone={105: "brain"}, etiquette={105: "Épilepsie"})
C = LOT.cartes.append

C(Carte("epi-def", "105-01", "maladies", "Crise et maladie épileptique", "multi", 2,
    "Définitions possibles d’une épilepsie (ILAE 2014) ?",
    ["Deux crises non provoquées à plus de 24 h, ou une crise et risque élevé"],
    ["Crise : symptôme", "Diagnostic syndromique"],
    "ILAE 2014",
    "Crise : signes transitoires dus à une activité neuronale excessive ou synchrone. Épilepsie : au moins 2 crises non provoquées à plus de 24 h d’intervalle, ou 1 crise non provoquée avec un risque de récidive ≥ 60 % (lésion, EEG), ou un syndrome épileptique. Une crise provoquée (hypoglycémie, sevrage) n’est pas une épilepsie.",
    ILAE, saisie=multiple("+Deux crises non provoquées à plus de 24 heures", "+Une crise non provoquée avec risque de récidive élevé", "+Un syndrome épileptique identifié",
                          "Une crise sur hypoglycémie", "Une crise lors d’un sevrage alcoolique")))
C(Carte("epi-eme", "105-02", "seuils", "État de mal épileptique", "range", 1,
    "Durée d’une crise tonico-clonique définissant l’état de mal épileptique ?",
    ["5 minutes"],
    ["Ou crises sans reprise de conscience", "Lésions après 30 min"],
    "Seuil opérationnel de traitement",
    "État de mal tonico-clonique : crise de plus de 5 minutes ou crises successives sans reprise de conscience entre elles. Au-delà de 30 minutes, des lésions neuronales sont probables.",
    ILAE_EME, saisie=curseur("Durée", 5, 1, 30, 1, "minutes"), precisions=[P("Durée au-delà de laquelle des lésions neuronales sont probables ?", ["30 minutes", "30 min"])]))
C(Carte("epi-classif", "105-03", "maladies", "Classification des crises", "sort", 2,
    "Range chaque crise : focale ou généralisée d’emblée ?",
    ["Focale : aura, automatismes ; généralisée : absence, myoclonies"],
    ["ILAE 2017", "Intérêt pronostique et thérapeutique"],
    "Début",
    "Classification ILAE 2017 : crises focales (avec ou sans altération de la conscience, pouvant devenir bilatérales tonico-cloniques), généralisées (tonico-cloniques, absences, myoclonies, atoniques), de début inconnu. Le type de crise et le syndrome orientent l’étiologie, le traitement et le pronostic.",
    ILAE17, saisie=tri("Focale", "Généralisée", a=["Sensation épigastrique ascendante", "Automatismes de mâchonnement", "Clonies d’une main"],
                       b=["Absence typique", "Myoclonies bilatérales au réveil"])))
C(Carte("epi-etio-classe", "105-04", "etiologies", "Classification étiologique", "match", 3,
    "Associe chaque épilepsie à sa catégorie étiologique",
    ["Épilepsie-absences : génétique"],
    ["Idiopathique = génétique présumée", "Structurelle, infectieuse, immune"],
    "Étiologie",
    "Catégories (ILAE) : génétique (dont les épilepsies idiopathiques, génétiques présumées, sans lésion, de bon pronostic : absence de l’enfant, myoclonique juvénile), structurelle, métabolique, infectieuse, immune, inconnue.",
    ILAE17, saisie=appariement(("Épilepsie-absences de l’enfant", "Génétique"), ("Séquelle d’AVC", "Structurelle"), ("Encéphalite à anticorps anti-LGI1", "Immune"), ("Neurocysticercose", "Infectieuse"))))
C(Carte("epi-fdr", "105-05", "etiologies", "Facteurs déclenchant une crise", "multi", 1,
    "Facteurs favorisant la survenue d’une crise chez un épileptique ?",
    ["Privation de sommeil, alcool, arrêt du traitement, stimulation lumineuse"],
    ["Observance", "Médicaments proconvulsivants"],
    "Déclencheurs",
    "Facteurs : privation de sommeil, consommation ou sevrage d’alcool, arrêt ou oubli du traitement, stimulation lumineuse intermittente (épilepsies photosensibles), fièvre, médicaments abaissant le seuil (tramadol, bupropion, certains antibiotiques), hypoglycémie.",
    CEN, saisie=multiple("+Privation de sommeil", "+Oubli du traitement", "+Sevrage alcoolique", "+Tramadol", "Activité physique modérée", "Sommeil régulier")))
C(Carte("epi-causes", "105-06", "etiologies", "Causes selon l’âge", "match", 2,
    "Associe chaque âge à la cause d’épilepsie la plus fréquente",
    ["Sujet âgé : AVC"],
    ["IRM cérébrale", "Crise provoquée : métabolique"],
    "Âge",
    "Enfant : causes génétiques, malformations, encéphalopathies. Adulte jeune : génétique, traumatisme crânien, tumeur, alcool. Sujet âgé : AVC (première cause), tumeurs, maladies neurodégénératives. Crises provoquées : hypoglycémie, hyponatrémie, hypocalcémie, sevrage, toxiques.",
    CEN, saisie=appariement(("Sujet de 75 ans", "Séquelle d’AVC"), ("Adolescent sans lésion", "Épilepsie génétique"), ("Crise provoquée", "Hyponatrémie"))))
C(Carte("epi-gtc", "105-07", "signes", "Crise tonico-clonique généralisée", "order", 1,
    "Ordonne les phases d’une crise tonico-clonique généralisée",
    ["Tonique, clonique, résolutive"],
    ["Morsure latérale de langue", "Confusion post-critique"],
    "Trois phases",
    "Perte de connaissance brutale avec chute, phase tonique (cri, apnée, cyanose), phase clonique (secousses bilatérales), phase résolutive (respiration stertoreuse, perte d’urines), puis confusion post-critique ; morsure latérale de langue, durée de 1 à 3 minutes.",
    CEN, saisie=ordre("Perte de connaissance", "Phase tonique", "Phase clonique", "Phase résolutive stertoreuse", "Confusion post-critique")))
C(Carte("epi-types", "105-07", "signes", "Sémiologie des crises", "match", 2,
    "Associe chaque description au type de crise",
    ["Rupture de contact de 10 s : absence"],
    ["Durée, conscience", "EEG"],
    "Sémiologie",
    "Absence typique : rupture de contact brève (5 à 15 s), début et fin brusques, pointes-ondes à 3 Hz, déclenchée par l’hyperpnée. Myoclonies : secousses brèves, conscience conservée, surtout au réveil. Crise temporale : sensation épigastrique ascendante, déjà-vu, automatismes oro-alimentaires, rupture de contact.",
    CEN, saisie=appariement(("Regard fixe 10 secondes, reprise immédiate", "Absence typique"), ("Lâche sa tasse au réveil, conscient", "Myoclonies"),
                            ("Déjà-vu puis mâchonnement", "Crise focale temporale"), ("Cri, raideur puis secousses", "Crise tonico-clonique"))))
C(Carte("epi-diff", "105-08", "maladies", "Diagnostics différentiels", "sort", 2,
    "Range chaque élément : plutôt crise épileptique ou plutôt syncope ?",
    ["Épilepsie : morsure latérale, confusion prolongée"],
    ["Syncope convulsivante", "Crise psychogène"],
    "Différentiel",
    "Évoquent une crise : morsure latérale de langue, confusion post-critique prolongée, début sans prodrome ou avec aura, courbatures. Évoquent une syncope : prodromes (sueurs, voile noir), pâleur, récupération rapide, quelques secousses brèves possibles. Autres différentiels : crise psychogène non épileptique (yeux fermés, mouvements asynchrones), AIT, migraine avec aura, hypoglycémie, parasomnie.",
    CEN, saisie=tri("Crise épileptique", "Syncope", a=["Morsure latérale de langue", "Confusion de 20 minutes"],
                    b=["Voile noir et sueurs avant", "Récupération immédiate", "Survenue debout dans la chaleur"])))
C(Carte("epi-cf", "105-09", "maladies", "Convulsions fébriles", "sort", 2,
    "Range chaque élément : convulsion fébrile simple ou complexe ?",
    ["Complexe : focale, plus de 15 min, récidive dans les 24 h"],
    ["6 mois à 5 ans", "Pronostic excellent si simple"],
    "Simple ou complexe",
    "Convulsion fébrile : entre 6 mois et 5 ans, avec fièvre, sans infection du système nerveux central. Simple : généralisée, moins de 15 minutes, unique sur 24 h, enfant au développement normal ; pronostic excellent. Complexe : focale, prolongée, répétée en 24 h ou déficit post-critique ; bilan et avis spécialisé.",
    SFP, saisie=tri("Simple", "Complexe", a=["Crise généralisée de 3 minutes", "Crise unique sur 24 heures"],
                    b=["Crise focale", "Durée de 20 minutes", "Deux crises le même jour"])))
C(Carte("epi-cat", "105-10", "prises-en-charge", "Conduite devant une crise tonico-clonique", "multi", 1,
    "Gestes adaptés devant une personne en crise tonico-clonique ?",
    ["Protéger, ne rien mettre en bouche, chronométrer, PLS après"],
    ["Éliminer une cause métabolique", "Benzodiazépine si plus de 5 min"],
    "Témoin",
    "Protéger la personne (dégager l’espace, protéger la tête), ne rien mettre dans la bouche, ne pas la contenir, noter l’heure de début, position latérale de sécurité après la crise, glycémie capillaire ; benzodiazépine si la crise dure plus de 5 minutes.",
    HAS, saisie=multiple("+Protéger la tête", "+Noter l’heure de début", "+Position latérale de sécurité après la crise", "+Glycémie capillaire", "Mettre un objet entre les dents", "Maintenir fermement les membres")))
C(Carte("epi-eme-ttt", "105-11", "medicaments", "Traitement de l’état de mal convulsif", "order", 3,
    "Ordonne la prise en charge médicamenteuse d’un état de mal convulsif",
    ["Benzodiazépine, puis 2e ligne, puis anesthésie"],
    ["Clonazépam 0,015 mg/kg IV", "Fosphénytoïne, valproate, lévétiracétam"],
    "Paliers",
    "À 5 min : benzodiazépine (clonazépam 0,015 mg/kg IV ou diazépam 0,15 mg/kg IV ; chez l’enfant, midazolam buccal 0,3 mg/kg ou diazépam intrarectal 0,5 mg/kg), une seconde dose si persistance. Puis antiépileptique de 2e ligne IV (fosphénytoïne, phénobarbital, valproate, lévétiracétam). Si échec : anesthésie générale en réanimation.",
    SRLF, saisie=ordre("Benzodiazépine", "Seconde dose de benzodiazépine", "Antiépileptique IV de deuxième ligne", "Anesthésie générale en réanimation"),
    precisions=[P("Dose de clonazépam IV chez l’adulte ?", ["0,015 mg/kg", "1 mg"])]))
C(Carte("epi-vie", "105-12", "prises-en-charge", "Conseils de vie quotidienne", "truefalse", 2,
    "Vrai ou faux : conseils au patient épileptique",
    ["Sommeil régulier, pas de baignade seul"],
    ["Conduite automobile réglementée", "Valproate chez la femme"],
    "Conseils",
    "Régularité du sommeil, limitation de l’alcool, observance, pas de baignade ni de sport à risque seul, travail en hauteur déconseillé. Conduite : avis d’un médecin agréé, en général 1 an sans crise pour le permis léger. Valproate contre-indiqué chez la fille et la femme en âge de procréer sauf exception encadrée.",
    ANSM, saisie=vrai_faux("V La privation de sommeil est à éviter | La privation de sommeil est sans risque", "V La baignade seul est déconseillée | La baignade seul est sans danger", "F La conduite est autorisée dès le lendemain d’une crise | La conduite est suspendue après une crise",
                           "V Le valproate est à éviter chez la femme en âge de procréer | Le valproate est le premier choix chez la femme en âge de procréer")))
C(Carte("epi-eme-urg", "105-13", "complications", "Gravité de l’état de mal", "multi", 2,
    "Pourquoi l’état de mal épileptique est-il une urgence vitale ?",
    ["Hypoxie, inhalation, rhabdomyolyse, lésions neuronales"],
    ["Mortalité 10 à 20 %", "Traitement de plus en plus difficile"],
    "Urgence vitale",
    "L’état de mal expose à l’hypoxie, l’inhalation, l’acidose, l’hyperthermie, la rhabdomyolyse, aux lésions neuronales et à la mort (environ 10 à 20 %). Plus le traitement est tardif, plus les crises deviennent résistantes aux benzodiazépines.",
    SRLF, saisie=multiple("+Hypoxie", "+Rhabdomyolyse", "+Lésions neuronales", "+Résistance croissante aux benzodiazépines", "Risque nul si la glycémie est normale", "Évolution toujours spontanément favorable")))
C(Carte("epi-west", "105-14", "maladies", "Syndrome de West", "multi", 3,
    "Triade du syndrome de West ?",
    ["Spasmes en salves, régression psychomotrice, hypsarythmie"],
    ["Nourrisson de 4 à 8 mois", "Urgence diagnostique"],
    "Séquences",
    "Syndrome de West : spasmes infantiles en flexion, en salves au réveil, vers 4 à 8 mois, arrêt ou régression du développement psychomoteur, hypsarythmie à l’EEG. Urgence : EEG rapide, recherche de cause (sclérose tubéreuse), vigabatrine ou corticoïdes.",
    CEN, saisie=multiple("+Spasmes en flexion en salves", "+Régression psychomotrice", "+Hypsarythmie", "Pointes-ondes à 3 Hz", "Fièvre élevée")))
C(Carte("epi-absence", "105-15", "maladies", "Épilepsie-absences de l’enfant", "truefalse", 2,
    "Vrai ou faux sur l’épilepsie-absences de l’enfant",
    ["Absences pluriquotidiennes, pointes-ondes à 3 Hz"],
    ["4 à 10 ans", "Hyperpnée déclenchante"],
    "Absences",
    "Épilepsie-absences de l’enfant : début entre 4 et 10 ans, absences pluriquotidiennes (parfois prises pour de l’inattention), déclenchées par l’hyperpnée, EEG avec pointes-ondes généralisées à 3 Hz, développement normal ; traitement par éthosuximide ou valproate (lamotrigine) ; bon pronostic.",
    CEN, saisie=vrai_faux("V Les absences sont pluriquotidiennes | Les absences sont rares, quelques-unes par an", "V L’hyperpnée déclenche les absences | L’hyperpnée fait disparaître les absences", "F Le pronostic est sévère | Le pronostic est le plus souvent favorable", "V L’EEG montre des pointes-ondes à 3 Hz | L’EEG montre des pointes-ondes à 10 Hz")))

LOT.combos += [
    ("Diagnostic", ["epi-def", "epi-classif", "epi-gtc", "epi-types", "epi-diff"]),
    ("Urgence", ["epi-eme", "epi-cat", "epi-eme-ttt", "epi-eme-urg"]),
    ("Enfant", ["epi-cf", "epi-west", "epi-absence"]),
]

# --- variantes 2026-12 ---
C(Carte("epi-v-eme-def", "105-13", "maladies", "État de mal épileptique", "truefalse", 6,
    "État de mal épileptique tonico-clonique : vrai ou faux ?",
    ["Crise > 5 min ou crises sans reprise de conscience"],
    ["Délai", "Benzodiazépine", "Lésions"],
    "Urgence vitale",
    "État de mal tonico-clonique : crise de plus de 5 minutes, ou crises successives sans retour à une conscience normale. Urgence vitale (hypoxie, inhalation, acidose, rhabdomyolyse, hyperthermie, lésions neuronales au-delà de 30 minutes). Benzodiazépine à 5 min, puis antiépileptique de 2e ligne (fosphénytoïne, valproate, lévétiracétam) si persistance à 10-15 min.",
    SRLF, saisie=vrai_faux("V Une benzodiazépine est donnée dès 5 minutes | Une benzodiazépine est donnée après 30 minutes",
                           "V Le lévétiracétam est une option de 2e ligne | Le lévétiracétam est contre-indiqué",
                           "F Le seuil est fixé à 30 minutes pour traiter | Le seuil est fixé à 5 minutes pour traiter")))
C(Carte("epi-v-cat-ordre", "105-10", "prises-en-charge", "Témoin d’une crise", "order", 5,
    "Ordonne la conduite d’un témoin devant une crise tonico-clonique.",
    ["Protéger → chronométrer → PLS → surveiller"],
    ["Tête", "Montre", "Réveil"],
    "Témoin",
    "Pendant la crise : protéger la tête, écarter les objets, ne rien mettre dans la bouche, ne pas maintenir de force, chronométrer. Après la crise : position latérale de sécurité, vérifier la respiration, rester jusqu’au réveil complet. Appel du 15 si crise > 5 minutes, crises répétées, blessure, première crise ou grossesse.",
    CEN, saisie=ordre("Protéger la tête", "Chronométrer la crise", "Mettre en PLS après la crise", "Surveiller jusqu’au réveil")))
C(Carte("epi-v-vie", "105-12", "prises-en-charge", "Vie quotidienne et épilepsie", "multi", 5,
    "Conseils de vie quotidienne pour un patient épileptique ?",
    ["Sommeil régulier, observance, prudence aquatique"],
    ["Conduite", "Alcool", "Grossesse"],
    "Hygiène de vie",
    "Conseils : régularité du sommeil, observance, éviter l’alcool en excès et les drogues, douche plutôt que bain, pas de baignade seul, prudence en hauteur, conduite automobile soumise à avis médical (délai sans crise), information sur la contraception et le projet de grossesse (valproate, inducteurs). Le sport reste possible avec précautions.",
    HAS, saisie=multiple("+Douche plutôt que bain", "+Sommeil régulier", "+Avis médical pour le permis", "Arrêt du sport", "Privation de sommeil pour réviser")))
C(Carte("epi-v-diff", "105-08", "maladies", "Diagnostics différentiels de l’épilepsie", "match", 6,
    "Associe chaque malaise à l’argument qui l’oriente.",
    ["Syncope : récupération rapide ; CNEP : yeux fermés"],
    ["Durée", "Confusion", "Témoin"],
    "Ne pas confondre",
    "Diagnostics différentiels : syncope convulsivante (prodromes, pâleur, secousses brèves, récupération rapide sans confusion), crise non épileptique psychogène (yeux fermés, mouvements asynchrones, longue durée, pas de confusion post-critique), AIT (déficit et non signes positifs), migraine avec aura (marche lente), hypoglycémie, parasomnies.",
    CEN, saisie=appariement(("Syncope convulsivante", "Récupération rapide"), ("Crise non épileptique psychogène", "Yeux fermés pendant la crise"), ("Accident ischémique transitoire", "Signes déficitaires"))))
C(Carte("epi-v-cf", "105-09", "maladies", "Convulsions fébriles", "truefalse", 5,
    "Convulsion fébrile simple : vrai ou faux ?",
    ["6 mois-5 ans, généralisée, < 15 min"],
    ["Âge", "Durée", "Pronostic"],
    "Bénigne",
    "Convulsion fébrile simple : enfant de 6 mois à 5 ans, crise généralisée, durée < 15 minutes, unique sur 24 h, examen neurologique normal ensuite. Pronostic excellent, pas d’EEG ni de traitement de fond. Une PL se discute avant 12 mois ou si signes méningés. Les antipyrétiques ne préviennent pas les récidives.",
    SFP, saisie=vrai_faux("V Un EEG n’est pas nécessaire | Un EEG est requis",
                          "V La PL se discute avant 12 mois | La PL est requise jusqu’à 5 ans",
                          "F Les antipyrétiques préviennent les récidives | Les antipyrétiques ne préviennent pas les récidives")))
C(Carte("epi-v-west", "105-14", "maladies", "Syndrome de West", "single", 6,
    "Nourrisson de {4-8} mois, salves de flexions brusques au réveil, régression du sourire : diagnostic ?",
    ["Syndrome de West"],
    ["Spasmes", "Hypsarythmie", "Encéphalopathie"],
    "Urgence pédiatrique",
    "Le syndrome de West (spasmes infantiles) débute entre 3 et 12 mois : spasmes en flexion ou extension, en salves, au réveil, régression ou stagnation psychomotrice, hypsarythmie à l’EEG. Urgence diagnostique et thérapeutique (vigabatrin, corticoïdes) ; rechercher une cause (sclérose tubéreuse de Bourneville).",
    HAS, saisie=unique("+Syndrome de West", "Reflux gastro-œsophagien", "Coliques du nourrisson", "Convulsion fébrile")))
C(Carte("epi-v-absence", "105-15", "maladies", "Épilepsie-absences de l’enfant", "match", 6,
    "Épilepsie-absences de l’enfant : associe chaque élément à sa donnée.",
    ["EEG : pointes-ondes 3 Hz ; déclencheur : hyperpnée"],
    ["École", "Rêverie", "Traitement"],
    "Petit mal",
    "L’épilepsie-absences de l’enfant (4-10 ans) donne des absences brèves (5-15 s), pluriquotidiennes, à début et fin brusques, souvent prises pour de la rêverie, déclenchées par l’hyperpnée. EEG : pointes-ondes généralisées à 3 Hz. Traitement : éthosuximide ou valproate (ou lamotrigine). Bon pronostic.",
    HAS, saisie=appariement(("EEG", "Pointes-ondes à 3 Hz"), ("Facteur déclenchant", "Hyperpnée"), ("Traitement de 1re intention", "Éthosuximide"))))
C(Carte("epi-v-causes", "105-06", "etiologies", "Causes des épilepsies", "truefalse", 5,
    "Causes des épilepsies : vrai ou faux ?",
    ["Génétiques, structurelles, métaboliques"],
    ["Classification", "Âge", "Imagerie"],
    "ILAE",
    "La classification ILAE 2017 distingue les causes génétiques, structurelles (AVC, tumeur, malformation, séquelle de traumatisme ou d’infection, sclérose hippocampique), métaboliques, immunes, infectieuses et inconnues. Chez le sujet âgé, la cause vasculaire domine ; chez l’enfant, les épilepsies génétiques sont fréquentes.",
    ILAE17, saisie=vrai_faux("V La cause vasculaire domine chez le sujet âgé | La cause génétique domine chez le sujet âgé",
                             "V Une sclérose hippocampique est une cause structurelle | Une sclérose hippocampique est une cause génétique",
                             "F L’IRM est inutile dans une épilepsie focale | L’IRM est indiquée dans une épilepsie focale")))
C(Carte("epi-w-eme-compl", "105-13", "complications", "État de mal épileptique", "single", 6,
    "État de mal tonico-clonique prolongé : complication musculaire à rechercher ?",
    ["Rhabdomyolyse"],
    ["CPK", "Rein", "Muscle"],
    "Insuffisance rénale",
    "L’état de mal tonico-clonique expose à l’hypoxie, l’inhalation, l’hyperthermie, l’acidose, la rhabdomyolyse (CPK, insuffisance rénale) et à des lésions neuronales irréversibles : urgence vitale.",
    SRLF, saisie=unique("+Rhabdomyolyse", "Myasthénie", "Myopathie de Duchenne", "Polymyosite")))
C(Carte("epi-w-cat-vf", "105-10", "prises-en-charge", "Crise généralisée tonico-clonique", "truefalse", 5,
    "Témoin d’une crise tonico-clonique : vrai ou faux ?",
    ["Ne rien mettre dans la bouche"],
    ["Langue", "Objets", "Chronomètre"],
    "Gestes simples",
    "Devant une crise : protéger la tête, écarter les objets, ne pas contenir les mouvements, ne rien mettre dans la bouche, chronométrer, puis PLS. Appeler le 15 si crise > 5 minutes, blessure ou première crise.",
    HAS, saisie=vrai_faux("V Les mouvements ne sont pas contenus | Les mouvements sont contenus fermement",
                          "V Le 15 est appelé si la crise dépasse 5 minutes | Le 15 est appelé après 30 minutes",
                          "V Le patient est mis en PLS après la crise | Le patient est assis pendant la crise")))
C(Carte("epi-w-vie-baignade", "105-12", "sante-publique", "Vie quotidienne et épilepsie", "single", 6,
    "Patient épileptique : activité à pratiquer accompagné ?",
    ["Baignade"],
    ["Eau", "Noyade", "Surveillance"],
    "Risque de noyade",
    "Conseils : baignade jamais seul (douche plutôt que bain), éviter l’escalade et les sports à risque de chute, sommeil régulier, éviter l’alcool, observance. Conduite automobile soumise à avis médical agréé.",
    HAS, saisie=unique("+Baignade", "Lecture", "Marche en ville", "Jeux de société")))
C(Carte("epi-w-diff-cnep", "105-08", "maladies", "Diagnostics différentiels", "single", 6,
    "Crise longue, yeux fermés résistant à l’ouverture, mouvements asynchrones : diagnostic ?",
    ["Crise non épileptique psychogène"],
    ["Vidéo-EEG", "Fonctionnel", "Yeux"],
    "Trouble fonctionnel",
    "Les crises non épileptiques psychogènes se caractérisent par des yeux fermés, des mouvements asynchrones ou de bassin, une durée longue, une fluctuation ; le diagnostic repose sur la vidéo-EEG. Elles peuvent coexister avec une épilepsie.",
    CEN, saisie=unique("+Crise non épileptique psychogène", "Syncope convulsivante", "Crise tonico-clonique", "Absence typique avec pointes-ondes à 3 Hz")))
C(Carte("epi-w-cf-pronostic", "105-09", "maladies", "Convulsions fébriles", "truefalse", 6,
    "Convulsion fébrile simple : vrai ou faux ?",
    ["Pas de traitement de fond"],
    ["Récidive", "Épilepsie", "Pronostic"],
    "Bénigne",
    "La convulsion fébrile simple (6 mois-5 ans, généralisée, < 15 min, sans récidive dans les 24 h, examen normal) est bénigne : pas d’EEG ni d’imagerie systématique, pas de traitement de fond ; récidive possible lors d’autres fièvres.",
    SFP, saisie=vrai_faux("V Une récidive avec d’autres fièvres est possible | Une récidive ne survient pas",
                          "V L’EEG n’est pas systématique | L’EEG est requis chez chaque enfant",
                          "V Le risque d’épilepsie reste faible | Le risque d’épilepsie est très élevé")))
C(Carte("epi-w-west-ttt", "105-14", "medicaments", "Syndrome de West", "single", 7,
    "Syndrome de West : traitement de première intention ?",
    ["Vigabatrin ou corticoïdes"],
    ["Spasmes", "Nourrisson", "Urgence"],
    "Encéphalopathie épileptique",
    "Le syndrome de West (spasmes en flexion en salves, régression psychomotrice, hypsarythmie) est une urgence : vigabatrin (surtout si sclérose tubéreuse de Bourneville) ou corticothérapie (ACTH, prednisolone).",
    CEN, saisie=unique("+Vigabatrin ou corticoïdes", "Abstention et surveillance", "Carbamazépine", "Paracétamol")))
C(Carte("epi-w-absence-hyperv", "105-15", "signes", "Épilepsie-absences de l’enfant", "single", 6,
    "Épilepsie-absences : manœuvre déclenchant les absences en consultation ?",
    ["Hyperpnée"],
    ["Respiration", "Trois minutes", "Ventilation"],
    "Test simple",
    "L’hyperpnée (hyperventilation de 3 minutes) déclenche les absences typiques (rupture de contact de quelques secondes, pointes-ondes à 3 Hz à l’EEG). Traitement : éthosuximide ou valproate selon le sexe et le contexte.",
    CEN, saisie=unique("+Hyperpnée", "Stimulation lumineuse intermittente", "Privation de sommeil", "Manœuvre de Valsalva")))
C(Carte("epi-w-causes-age", "105-06", "etiologies", "Causes des épilepsies", "single", 6,
    "Première crise focale chez un sujet âgé : cause la plus fréquente ?",
    ["Vasculaire"],
    ["AVC", "Âge", "Séquelle"],
    "Sujet âgé",
    "Chez le sujet âgé, la première cause d’épilepsie est vasculaire (séquelle d’AVC), puis neurodégénérative et tumorale. Chez l’adulte jeune : causes génétiques, traumatiques, tumorales, toxiques.",
    CEN, saisie=unique("+Vasculaire", "Génétique", "Fébrile", "Malformative")))
C(Carte("epi-w-def-ilae", "105-01", "maladies", "Définition de l’épilepsie", "truefalse", 6,
    "Définition de l’épilepsie (ILAE 2014) : vrai ou faux ?",
    ["Une crise avec risque élevé de récidive suffit"],
    ["Probabilité", "Syndrome", "EEG"],
    "Définition pratique",
    "Épilepsie : au moins 2 crises non provoquées à plus de 24 h d’intervalle, ou 1 crise non provoquée avec un risque de récidive ≥ 60 % sur 10 ans (lésion, EEG), ou un syndrome épileptique identifié.",
    ILAE, saisie=vrai_faux("V Deux crises non provoquées espacées de plus de 24 h suffisent | Deux crises le même jour suffisent",
                           "V Un syndrome épileptique identifié suffit | Un syndrome identifié ne suffit pas",
                           "V Une crise provoquée ne définit pas l’épilepsie | Une crise provoquée définit l’épilepsie")))
C(Carte("epi-w-eme-delais", "105-02", "seuils", "État de mal épileptique", "match", 6,
    "Associe chaque type d’état de mal au délai opérationnel de traitement.",
    ["Tonico-clonique : 5 min ; focal avec trouble de conscience : 10 min"],
    ["Chronomètre", "Durée", "Traitement"],
    "Délai t1",
    "Délais opérationnels (t1) : état de mal tonico-clonique 5 minutes ; état de mal focal avec altération de conscience 10 minutes ; état de mal absence 10 à 15 minutes.",
    ILAE_EME, saisie=appariement(("Tonico-clonique", "5 minutes"), ("Focal avec trouble de conscience", "10 minutes"), ("Absences", "10 à 15 minutes"))))
C(Carte("epi-w-classif", "105-03", "maladies", "Classification des crises", "single", 6,
    "Crise débutant par une sensation épigastrique ascendante puis rupture de contact : type ?",
    ["Focale temporale"],
    ["Aura", "Lobe", "Hippocampe"],
    "Début localisé",
    "Une aura épigastrique ascendante suivie d’une altération de conscience et d’automatismes oro-alimentaires évoque une crise focale temporale interne (souvent sclérose hippocampique).",
    CEN, saisie=unique("+Focale temporale", "Généralisée absence", "Myoclonique", "Atonique")))
C(Carte("epi-w-etio-classe", "105-04", "maladies", "Classification étiologique", "single", 6,
    "Épilepsie myoclonique juvénile : catégorie étiologique ?",
    ["Génétique présumée"],
    ["Idiopathique", "Héréditaire", "IRM normale"],
    "Ancienne idiopathique",
    "Les épilepsies généralisées génétiques (anciennement idiopathiques), comme l’épilepsie myoclonique juvénile ou l’épilepsie-absences, ont une IRM normale et un développement normal. Autres catégories : structurelle, infectieuse, métabolique, immune, inconnue.",
    ILAE, saisie=unique("+Génétique présumée", "Structurelle", "Infectieuse", "Métabolique par erreur innée du métabolisme")))
C(Carte("epi-w-myoclon", "105-07", "signes", "Signes cliniques des crises", "single", 6,
    "Secousses brèves des membres supérieurs au réveil, conscience préservée, adolescent : crise ?",
    ["Myoclonique"],
    ["Matin", "Lâcher d’objets", "Bref"],
    "Secousses",
    "Les myoclonies sont des secousses musculaires brèves, souvent matinales (lâcher d’objets, café renversé), sans perte de conscience : épilepsie myoclonique juvénile. Les absences sont des ruptures de contact brèves.",
    CEN, saisie=unique("+Myoclonique", "Absence", "Tonique", "Atonique avec chute brutale")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("epi-u-west1", "105-14", "maladies", "Syndrome de West", "value", 5,
    "Syndrome de West : âge de début typique (mois) ?",
    ["6 mois"],
    ["Nourrisson", "Pic", "Première année"],
    "Âge",
    "Le syndrome de West débute entre 3 et 12 mois, avec un pic vers 4 à 8 mois : spasmes en salves, régression psychomotrice, hypsarythmie à l’EEG. Urgence diagnostique et thérapeutique.",
    CEN, saisie=curseur("Âge (mois)", 6, 1, 24, 1, "mois")))
C(Carte("epi-u-west2", "105-14", "etiologies", "Causes du syndrome de West", "single", 5,
    "Syndrome de West, taches achromiques cutanées : cause à rechercher ?",
    ["Sclérose tubéreuse de Bourneville"],
    ["Peau", "Lampe de Wood", "Génétique"],
    "Recherche de cause",
    "Le syndrome de West impose une recherche de cause (IRM, examen cutané à la lampe de Wood) : sclérose tubéreuse de Bourneville (taches achromiques), malformations, séquelles anoxo-ischémiques, causes métaboliques ou génétiques.",
    CEN, saisie=unique("+Sclérose tubéreuse de Bourneville", "Neurofibromatose de type 2", "Syndrome de Sturge-Weber-Krabbe", "Ataxie-télangiectasie de Louis-Bar")))
C(Carte("epi-u-west3", "105-14", "prises-en-charge", "Urgence du syndrome de West", "truefalse", 5,
    "Syndrome de West : vrai ou faux ?",
    ["Urgence, EEG et recherche de cause"],
    ["Pronostic", "Hypsarythmie", "Délai"],
    "Prise en charge",
    "Le syndrome de West est une urgence diagnostique et thérapeutique : EEG rapide (hypsarythmie), recherche de cause, traitement précoce par vigabatrin ou corticoïdes ; le pronostic cognitif dépend du délai.",
    CEN, saisie=vrai_faux("V Un EEG doit être fait rapidement | L’EEG peut attendre plusieurs mois",
                          "V Le pronostic dépend du délai de traitement | Le pronostic est indépendant du délai",
                          "V Les spasmes surviennent souvent en salves au réveil | Les spasmes surviennent isolément pendant le sommeil profond")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("epi-j-cls1", "105-03", "maladies", "Crise focale : évolution", "truefalse", 5,
    "Classification des crises d’épilepsie : vrai ou faux ?",
    ["Une focale peut devenir bilatérale"],
    ["ILAE 2017", "Début"],
    "Classification",
    "ILAE 2017 : début focal (avec ou sans altération de conscience), généralisé ou inconnu. Une crise focale peut évoluer en crise bilatérale tonico-clonique ; un début focal oriente vers une cause lésionnelle à rechercher (IRM).",
    ILAE17, saisie=vrai_faux("V Une crise focale peut évoluer en bilatérale tonico-clonique | Une crise focale reste cantonnée à un hémicorps",
                          "V Un début focal oriente vers une lésion à rechercher | Un début focal dispense d’imagerie cérébrale",
                          "F L’absence typique est une crise focale | L’absence typique est une crise généralisée")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("epi-h-gtc1", "105-07", "signes", "Crise généralisée : signes", "truefalse", 5,
    "Crise tonico-clonique généralisée : vrai ou faux ?",
    ["Morsure latérale de langue évocatrice"],
    ["Confusion", "Phase tonique"],
    "Sémiologie",
    "Phases tonique, clonique puis résolutive (stertoreuse), durée de 1 à 3 minutes, suivie d’une confusion post-critique ; morsure latérale de langue, perte d’urines, myalgies. Absence typique : rupture de contact brève (≈ 10 s) de l’enfant, déclenchée par l’hyperpnée.",
    ILAE17, saisie=vrai_faux("V Une confusion post-critique suit la crise | La conscience revient immédiatement après la crise",
                          "V La crise dure habituellement 1 à 3 minutes | La crise dure habituellement plus de 15 minutes",
                          "F La morsure de la pointe de langue est la plus évocatrice | La morsure latérale de langue est la plus évocatrice")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("epi-g-eme1", "105-02", "seuils", "EME : délai lésionnel", "single", 6,
    "État de mal tonico-clonique : durée au-delà de laquelle le risque de séquelles augmente ?",
    ["30 minutes"],
    ["Neurones", "Délai"],
    "Seuils ILAE",
    "État de mal épileptique tonico-clonique : traiter dès 5 minutes (t1), risque de lésions neuronales au-delà de 30 minutes (t2) ; ou crises successives sans reprise de conscience.",
    ILAE_EME, saisie=unique("+30 minutes", "5 minutes", "2 heures", "10 minutes")))
C(Carte("epi-g-abs1", "105-15", "signes", "Épilepsie-absences : EEG", "single", 5,
    "Enfant d’âge scolaire, ruptures de contact brèves pluriquotidiennes : aspect EEG attendu ?",
    ["Pointes-ondes à 3 Hz"],
    ["Généralisé", "Hyperpnée"],
    "EEG",
    "Épilepsie-absences de l’enfant : 4-10 ans, absences de quelques secondes, très nombreuses, déclenchées par l’hyperpnée ; EEG : pointes-ondes généralisées à 3 Hz ; bon pronostic ; éviter carbamazépine.",
    ILAE, saisie=unique("+Pointes-ondes à 3 Hz", "Hypsarythmie", "Pointes centro-temporales", "Tracé plat")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("epi-f-gen1", "105-04", "imagerie", "Épilepsie génétique : IRM", "single", 5,
    "Épilepsie généralisée génétique présumée : aspect de l’IRM cérébrale ?",
    ["Normale"],
    ["Lésion", "Imagerie"],
    "Imagerie",
    "Épilepsies génétiques présumées (anciennement idiopathiques), comme l’épilepsie-absences ou l’épilepsie myoclonique juvénile : examen neurologique et IRM normaux, EEG évocateur ; classification ILAE : structurelle, génétique, infectieuse, métabolique, immune, inconnue.",
    ILAE17, saisie=unique("+Normale", "Atrophie hippocampique", "Dysplasie corticale", "Leucopathie diffuse")))
C(Carte("epi-f-vie1", "105-12", "methodologie", "Épilepsie : permis", "single", 6,
    "Épilepsie : délai sans crise habituellement requis pour le permis de conduire léger ?",
    ["1 an"],
    ["Conduite", "Médecin agréé"],
    "Vie quotidienne",
    "Conseils : sommeil régulier, observance, éviter l’alcool, baignade accompagnée ; conduite automobile soumise à avis d’un médecin agréé (en général 1 an sans crise pour le permis léger) ; valproate contre-indiqué chez la femme en âge de procréer sauf exception encadrée.",
    HAS, saisie=unique("+1 an", "1 mois", "5 ans", "10 ans")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("epi-e-eme1", "105-13", "seuils", "EME : crises successives", "single", 4,
    "État de mal épileptique tonico-clonique : définition hors crise prolongée ?",
    ["Crises sans retour de conscience"],
    ["Successives", "Intervalle", "Réveil"],
    "Définition",
    "État de mal tonico-clonique : crise > 5 min ou crises successives sans retour à une conscience normale ; il expose à l’hypoxie, l’inhalation, la rhabdomyolyse et aux lésions neuronales ; 2e ligne si persistance à 10-15 min après benzodiazépine.",
    ILAE_EME, saisie=unique("+Crises sans retour de conscience", "Trois crises par jour", "Crise de 2 minutes", "Crise nocturne")))
C(Carte("epi-e-eme2", "105-13", "medicaments", "EME : 2e ligne", "single", 5,
    "État de mal persistant malgré benzodiazépine : délai avant la 2e ligne ?",
    ["10 à 15 minutes"],
    ["Antiépileptique", "Levetiracetam", "Valproate"],
    "Délai",
    "Après une benzodiazépine (renouvelable une fois), si l’état de mal persiste à 10-15 min : antiépileptique de 2e ligne IV (lévétiracétam, valproate, fosphénytoïne, phénobarbital) ; réanimation si persistance.",
    SRLF, saisie=unique("+10 à 15 minutes", "60 minutes", "24 heures", "2 minutes")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("epi-d-def1", "105-01", "maladies", "Crise provoquée", "single", 4,
    "Crise convulsive pendant une hypoglycémie : nature ?",
    ["Crise provoquée"],
    ["Symptomatique aiguë", "Cause"],
    "Pas une épilepsie",
    "Crise d’épilepsie : signes transitoires dus à une activité neuronale excessive ou synchrone. Épilepsie (ILAE 2014) : deux crises non provoquées à plus de 24 h, ou une crise non provoquée avec risque de récidive ≥ 60 %, ou syndrome épileptique. Une crise provoquée (hypoglycémie, sevrage) ne définit pas une épilepsie.",
    ILAE, saisie=unique("+Crise provoquée", "Épilepsie généralisée", "État de mal", "Épilepsie focale")))
C(Carte("epi-d-diff1", "105-08", "signes", "Syncope convulsivante", "single", 4,
    "Syncope : mouvements possibles pendant la perte de connaissance ?",
    ["Quelques secousses brèves"],
    ["Anoxie", "Brève"],
    "Piège",
    "Diagnostics différentiels : syncope (prodromes, quelques secousses brèves possibles, récupération rapide), crise non épileptique psychogène (yeux fermés, mouvements asynchrones, longue ; diagnostic par vidéo-EEG), migraine avec aura, AIT, hypoglycémie.",
    CEN, saisie=unique("+Quelques secousses brèves", "Morsure latérale de langue", "Confusion postcritique longue", "Phase tonique prolongée")))
C(Carte("epi-d-eme1", "105-11", "medicaments", "Clonazépam IV", "single", 4,
    "État de mal convulsif de l’adulte : dose de clonazépam IV ?",
    ["0,015 mg/kg"],
    ["Benzodiazépine", "Première ligne"],
    "Dose",
    "État de mal convulsif : benzodiazépine IV (clonazépam 0,015 mg/kg ou diazépam 0,15 mg/kg) ; enfant sans voie veineuse : midazolam buccal 0,3 mg/kg ou diazépam intrarectal 0,5 mg/kg ; à renouveler une fois ; puis 2e ligne (fosphénytoïne, phénobarbital, valproate, lévétiracétam), puis anesthésie générale.",
    ILAE_EME, saisie=unique("+0,015 mg/kg", "0,15 mg/kg", "1,5 mg/kg", "15 mg/kg")))
C(Carte("epi-d-eme2", "105-11", "medicaments", "Diazépam intrarectal", "single", 5,
    "Enfant en état de mal, sans voie veineuse : dose de diazépam intrarectal ?",
    ["0,5 mg/kg"],
    ["Canule", "Enfant"],
    "Dose",
    "Enfant sans abord veineux : diazépam intrarectal 0,5 mg/kg ou midazolam buccal 0,3 mg/kg.",
    SFP, saisie=unique("+0,5 mg/kg", "0,05 mg/kg", "5 mg/kg", "2 mg/kg")))
C(Carte("epi-d-ndef1", "105-01", "maladies", "Crise d’épilepsie", "single", 4,
    "Crise d’épilepsie : mécanisme ?",
    ["Activité neuronale excessive et synchrone"],
    ["Transitoire", "Cortex"],
    "Mécanisme",
    "Crise d’épilepsie : survenue transitoire de signes dus à une activité neuronale excessive ou synchrone dans le cerveau. Maladie épileptique (ILAE) : ≥ 2 crises non provoquées à plus de 24 h d’intervalle, ou 1 crise avec risque de récidive ≥ 60 %, ou syndrome épileptique. Une crise provoquée (hypoglycémie, sevrage alcoolique, hyponatrémie) ne définit pas l’épilepsie.",
    ILAE, saisie=unique("+Activité neuronale excessive et synchrone", "Baisse brutale du débit cérébral", "Dépolarisation corticale envahissante", "Dysfonction vestibulaire")))
C(Carte("epi-d-ndef2", "105-01", "maladies", "Crise provoquée", "single", 5,
    "Convulsion pendant une hypoglycémie à 0,3 g/L : qualification ?",
    ["Crise symptomatique aiguë"],
    ["Provoquée", "Facteur métabolique"],
    "Nature",
    "Une crise provoquée par une agression aiguë (hypoglycémie, hyponatrémie, sevrage) est une crise symptomatique aiguë et ne définit pas une maladie épileptique.",
    ILAE, saisie=unique("+Crise symptomatique aiguë", "Épilepsie généralisée idiopathique", "État de mal épileptique", "Épilepsie focale structurelle")))
C(Carte("epi-d-ndef3", "105-01", "maladies", "Maladie épileptique", "single", 5,
    "Définition ILAE de l’épilepsie : nombre de crises non provoquées ?",
    ["Au moins 2 à plus de 24 h d’intervalle"],
    ["ILAE 2014", "Récidive"],
    "Critère",
    "Épilepsie : ≥ 2 crises non provoquées espacées de plus de 24 h, ou 1 crise avec un risque de récidive ≥ 60 %, ou un syndrome épileptique.",
    ILAE, saisie=unique("+Au moins 2 à plus de 24 h d’intervalle", "Une crise provoquée", "Au moins 5 dans la même journée", "Une crise fébrile du nourrisson")))
C(Carte("epi-d-ndiff1", "105-08", "maladies", "Syncope convulsivante", "single", 4,
    "Syncope avec quelques secousses brèves : diagnostic le plus probable ?",
    ["Syncope convulsivante"],
    ["Hypoperfusion", "Récupération rapide"],
    "Différentiel",
    "Diagnostics différentiels des crises : syncope (quelques secousses brèves possibles, récupération rapide, pas de confusion prolongée), crises psychogènes non épileptiques (mouvements asynchrones, yeux fermés, durée longue ; le diagnostic repose sur la vidéo-EEG), AIT, migraine avec aura (marche lente des symptômes), ictus amnésique, troubles du sommeil, hypoglycémie.",
    CEN, saisie=unique("+Syncope convulsivante", "Crise tonico-clonique généralisée", "État de mal", "Crise focale motrice")))
C(Carte("epi-d-ndiff2", "105-08", "maladies", "Crise psychogène", "multi", 5,
    "Arguments pour une crise psychogène non épileptique ?",
    ["Mouvements asynchrones, yeux fermés, longue durée"],
    ["Vidéo-EEG", "Fluctuation"],
    "Indices",
    "Crise psychogène : mouvements asynchrones, balancement du bassin, yeux fermés, durée longue, fluctuations ; le diagnostic repose sur la vidéo-EEG.",
    CEN, saisie=multiple("+Mouvements asynchrones", "+Yeux fermés", "+Durée prolongée et fluctuante", "Morsure latérale de langue", "Cyanose avec stertor")))
C(Carte("epi-d-neme3", "105-11", "prises-en-charge", "Deuxième ligne", "multi", 5,
    "État de mal persistant après benzodiazépines : antiépileptiques de 2e ligne ?",
    ["Fosphénytoïne, phénobarbital, valproate, lévétiracétam"],
    ["Charge IV", "30 minutes"],
    "Ligne",
    "2e ligne : fosphénytoïne, phénobarbital, valproate ou lévétiracétam IV ; échec : anesthésie générale en réanimation.",
    SRLF, saisie=multiple("+Fosphénytoïne", "+Phénobarbital", "+Lévétiracétam", "Carbamazépine orale", "Lamotrigine orale")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("epi-n-cau1", "105-06", "etiologies", "Causes ILAE", "multiple", 4,
    "Classification ILAE 2017 : catégories de causes ?",
    ["Génétique", "Structurelle", "Infectieuse", "Métabolique"],
    ["Immune", "Inconnue"],
    "Causes",
    "ILAE 2017 : causes génétiques, structurelles (malformations, AVC, tumeur, traumatisme crânien), infectieuses, métaboliques, immunes, inconnues. Adulte jeune : génétique, traumatisme, tumeur, toxiques ; sujet âgé : vasculaire puis neurodégénérative.",
    ILAE17, saisie=multiple("+Génétique", "+Structurelle", "+Infectieuse", "+Métabolique", "Psychogène", "Idiopathique bénigne")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("epi-r-cf1", "105-09", "maladies", "Convulsion fébrile simple ou complexe", "match", 5,
    "Associer caractéristique et type de convulsion fébrile",
    ["Associer"],
    ["Durée", "Focal"],
    "Gravité",
    "Simple : enfant de 6 mois à 5 ans au développement normal, crise généralisée < 15 min, unique sur 24 h, sans infection du système nerveux central, examen neurologique normal ensuite : pronostic excellent. Complexe : âge < 1 an, durée ≥ 15 min, focale, déficit post-critique, récidive dans les 24 h : avis spécialisé.",
    SFP, saisie=appariement(("Durée ≥ 15 min", "Complexe"), ("Généralisée brève", "Simple"), ("Déficit post-critique", "Complexe focale"), ("Récidive dans les 24 h", "Avis spécialisé"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("epi-i-fdr1", "105-05", "etiologies", "Crise : facteurs favorisants", "multiple", 4,
    "Épileptique connu : facteurs favorisant une crise ?",
    ["Privation de sommeil", "Sevrage alcoolique", "Bupropion", "Stimulation lumineuse intermittente"],
    ["Seuil", "Observance"],
    "Déclenchants",
    "Facteurs favorisants : mauvaise observance, privation de sommeil, alcool (consommation aiguë ou sevrage), toxiques, stimulation lumineuse dans les épilepsies photosensibles, médicaments abaissant le seuil (bupropion, tramadol, certains antibiotiques comme les fluoroquinolones ou les carbapénèmes, neuroleptiques).",
    ILAE, saisie=multiple("+Privation de sommeil", "+Sevrage alcoolique", "+Bupropion", "+Stimulation lumineuse intermittente", "Paracétamol", "Vitamine D")))
C(Carte("epi-i-fdr2", "105-05", "medicaments", "Antibiotiques et seuil épileptogène", "unique", 5,
    "Antibiotique abaissant le seuil épileptogène ?",
    ["Imipénème"],
    ["Bêta-lactamine", "Surdosage"],
    "Seuil",
    "Certains antibiotiques abaissent le seuil épileptogène : carbapénèmes (imipénème), céfépime surtout en insuffisance rénale, fluoroquinolones, pénicillines à forte dose.",
    ANSM, saisie=unique("+Imipénème", "Doxycycline", "Fosfomycine", "Nitrofurantoïne")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("epi-r2-eme1", "105-02", "seuils", "État de mal épileptique : délais", "match", 3,
    "Délai opérationnel de l’état de mal (ILAE) : appariez.",
    ["Appariement"],
    ["Crise", "Délai"],
    "Délais",
    "État de mal : crise prolongée ou crises successives sans reprise de conscience entre elles. Délais opérationnels (ILAE) : tonico-clonique t1 = 5 min (traiter), t2 = 30 min (des lésions neuronales sont probables) ; focal avec altération de conscience t1 = 10 min, t2 > 60 min.",
    ILAE_EME, saisie=appariement(("Tonico-clonique : traiter", "5 minutes"), ("Tonico-clonique : lésions probables", "30 minutes"), ("Focal avec altération de conscience : traiter", "10 minutes"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("epi-s2-cls1", "105-04", "maladies", "Classification étiologique des épilepsies", "truefalse", 3,
    "Épilepsies génétiques (ex-idiopathiques) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ILAE", "Crises"],
    "Étiologie",
    "Classification ILAE 2017 : six catégories étiologiques (structurelle, génétique, infectieuse, métabolique, immune, inconnue). Les épilepsies génétiques généralisées, anciennement idiopathiques (comme l’épilepsie myoclonique juvénile), surviennent avec examen neurologique et IRM normaux, souvent chez l’enfant ou l’adolescent.",
    ILAE17, saisie=vrai_faux("V IRM normale | IRM lésionnelle", "V Myoclonique juvénile : exemple | Myoclonique juvénile : structurelle", "V Six catégories étiologiques | Deux catégories étiologiques")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("epi-b3-vie1", "105-12", "prises-en-charge", "Épilepsie : vie quotidienne", "truefalse", 2,
    "Épilepsie : conduite automobile et vie quotidienne, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crises", "Conseils"],
    "Conseils",
    "Conseils : observance, sommeil régulier, limiter l’alcool, éviter les facteurs déclenchants ; baignade accompagnée ; le sport reste possible avec précautions ; travail en hauteur déconseillé ; conduite automobile soumise à l’avis d’un médecin agréé ; valproate contre-indiqué chez la fille et la femme en âge de procréer sauf exception encadrée.",
    HAS, saisie=vrai_faux("V Sport possible avec précautions | Sport contre-indiqué", "V Avis d’un médecin agréé pour conduire | Conduite libre après la 1re crise", "V Valproate évité chez la jeune femme | Valproate préféré chez la jeune femme")))
C(Carte("epi-b3-abs1", "105-15", "signes", "Épilepsie-absences : âge", "unique", 2,
    "Épilepsie-absences de l’enfant : âge de début habituel ?",
    ["4 à 10 ans"],
    ["Absences", "EEG"],
    "Âge",
    "Épilepsie-absences de l’enfant : début entre 4 et 10 ans, développement normal, ruptures de contact de quelques secondes pluriquotidiennes, parfois prises pour de l’inattention ; déclenchées par l’hyperventilation de 3 minutes ; EEG : pointes-ondes généralisées à 3 Hz.",
    ILAE, saisie=unique("+4 à 10 ans", "Premier mois de vie", "6 à 18 mois", "Après 25 ans")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("epi-c3-eme1", "105-02", "maladies", "État de mal : définition", "truefalse", 2,
    "État de mal épileptique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Épilepsie", "Urgence"],
    "Définition",
    "État de mal épileptique : crise prolongée ou crises successives sans reprise de conscience entre elles ; délais opérationnels (ILAE) : tonico-clonique, traitement à 5 minutes, risque de séquelles après 30 minutes ; focal avec altération de conscience, 10 et 60 minutes ; absences, 10-15 minutes.",
    ILAE_EME, saisie=vrai_faux("V Crises sans reprise de conscience | Crises avec reprise de conscience", "V Tonico-clonique : traiter dès 5 minutes | Tonico-clonique : traiter dès 30 minutes", "V Séquelles possibles après 30 minutes | Séquelles avant 1 minute")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("epi-e3-em1", "105-11", "medicaments", "État de mal : posologies", "match", 3,
    "Médicament de l’état de mal convulsif et posologie : appariez.",
    ["Appariement"],
    ["Épilepsie", "Urgence"],
    "Posologies",
    "État de mal convulsif : benzodiazépine à 5 min (clonazépam IV 0,015 mg/kg, ou diazépam 0,15 mg/kg ; midazolam IM ou buccal sans voie veineuse ; diazépam intrarectal 0,5 mg/kg chez l’enfant), à répéter une fois ; à 10-20 min : 2e ligne (fosphénytoïne 20 mg EP/kg, valproate 40 mg/kg, lévétiracétam 60 mg/kg, phénobarbital 15 mg/kg) ; au-delà : anesthésie générale.",
    SRLF, saisie=appariement(("Clonazépam IV", "0,015 mg/kg"), ("Diazépam intrarectal (enfant)", "0,5 mg/kg"), ("Fosphénytoïne", "20 mg EP/kg"), ("Lévétiracétam", "60 mg/kg"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("epi-h3-abs1", "105-15", "signes", "Épilepsie absence de l’enfant", "multiple", 2,
    "Épilepsie absence de l’enfant : caractéristiques ?",
    ["Ruptures de contact de 5-15 s", "Pluriquotidiennes", "Développement normal"],
    ["Enfant", "Épilepsie"],
    "Absences",
    "Épilepsie absence de l’enfant : début entre 4 et 10 ans, développement normal, ruptures de contact de quelques secondes (5-15 s) pluriquotidiennes, souvent prises pour de l’inattention ou de la rêverie ; l’hyperpnée provoque des absences ; EEG : pointes-ondes à 3 Hz ; traitement par éthosuximide ou valproate.",
    ILAE, saisie=multiple("+Ruptures de contact de 5-15 s", "+Pluriquotidiennes", "+Développement normal", "Perte de connaissance prolongée", "Chute avec morsure de langue")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("epi-k3-eme1", "105-13", "prises-en-charge", "État de mal épileptique : urgence", "truefalse", 2,
    "État de mal épileptique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crise", "Urgence"],
    "EME",
    "État de mal tonico-clonique : crise ≥ 5 minutes ou crises successives sans retour à une conscience normale ; urgence vitale : hypoxie, acidose, hyperthermie, rhabdomyolyse et insuffisance rénale, lésions neuronales au-delà de 30 minutes ; benzodiazépine IV renouvelable une fois, puis antiépileptique de deuxième ligne, réanimation si persistance.",
    ILAE_EME, saisie=vrai_faux("V Crises successives sans retour à la conscience | Crises espacées avec conscience normale entre", "V Benzodiazépine renouvelable une fois | Benzodiazépine renouvelable dix fois", "F Pas de lésion neuronale avant 24 h | Lésions neuronales au-delà de 30 min")))
C(Carte("epi-k3-cau1", "105-06", "etiologies", "Épilepsies : causes selon l’âge", "match", 2,
    "Associer chaque âge à une cause fréquente d’épilepsie",
    ["Appariement"],
    ["Crise", "Âge"],
    "Causes",
    "La classification ILAE 2017 distingue les causes génétiques, structurelles, métaboliques, immunes, infectieuses et inconnues ; enfant : génétique, malformations, encéphalopathies ; adulte jeune : traumatisme crânien, tumeur, alcool ; sujet âgé : vasculaire puis neurodégénérative (maladies neurodégénératives) ; crises provoquées à distinguer.",
    ILAE17, saisie=appariement(("Enfant", "Malformation corticale"), ("Adulte jeune", "Traumatisme crânien"), ("Sujet âgé", "Séquelle d’AVC"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("epi-s3-sys1", "105-13", "complications", "État de mal : complications générales", "multiple", 2,
    "État de mal tonico-clonique : complications générales ?",
    ["Hypoxie", "Acidose lactique", "Hyperthermie"],
    ["Crise", "Réanimation"],
    "Complications",
    "Urgence vitale : l’état de mal tonico-clonique expose à l’hypoxie, à l’inhalation, à l’acidose lactique, à l’hyperthermie, à la rhabdomyolyse avec insuffisance rénale et aux lésions neuronales ; benzodiazépine dès 5 minutes, antiépileptique de 2e ligne, réanimation si persistance.",
    SRLF, saisie=multiple("+Hypoxie", "+Acidose lactique", "+Hyperthermie", "Hypoglycémie constante", "Bradycardie isolée")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("epi-t3-tem1", "105-10", "prises-en-charge", "Crise : geste à éviter", "unique", 2,
    "Témoin d’une crise tonico-clonique : geste à éviter ?",
    ["Maintenir la personne de force"],
    ["Crise", "Témoin"],
    "Geste",
    "Conduite d’un témoin devant une crise généralisée : dégager l’espace, écarter les objets, protéger la tête, ne pas maintenir de force, ne rien mettre dans la bouche, chronométrer, position latérale de sécurité à la fin, rester jusqu’au réveil complet ; appel du 15 si crise de plus de 5 minutes.",
    HAS, saisie=unique("+Maintenir la personne de force", "Écarter les objets dangereux", "Protéger la tête", "Rester présent jusqu’au réveil complet")))
C(Carte("epi-t3-mig1", "105-08", "maladies", "Marche lente : aura", "unique", 2,
    "Troubles sensitifs s’étendant lentement sur plusieurs minutes puis céphalée : diagnostic ?",
    ["Migraine avec aura"],
    ["Tête", "Sensibilité"],
    "Diagnostic",
    "Diagnostics différentiels des crises d’épilepsie : syncope (début avec prodromes, récupération rapide), crise psychogène (le diagnostic repose sur la vidéo-EEG), migraine avec aura (marche lente des symptômes sur plusieurs minutes), AIT (début brutal sans prodrome, déficitaire), troubles du sommeil.",
    CEN, saisie=unique("+Migraine avec aura", "Crise épileptique focale", "Accident ischémique transitoire", "Syncope vasovagale")))
C(Carte("epi-t3-wood1", "105-14", "signes", "Syndrome de West : examen cutané", "unique", 2,
    "Syndrome de West : examen cutané à réaliser ?",
    ["Lampe de Wood"],
    ["Nourrisson", "Peau"],
    "Examen",
    "Syndrome de West : spasmes en flexion en salves, vers 4 à 8 mois, régression psychomotrice, hypsarythmie à l’EEG ; causes : sclérose tubéreuse de Bourneville (taches achromiques, examen cutané à la lampe de Wood), malformations, séquelles anoxo-ischémiques ; vigabatrin ou corticoïdes.",
    SFP, saisie=unique("+Lampe de Wood", "Dermoscopie", "Biopsie cutanée", "Capillaroscopie")))

# --- questions nouvelles v69 ---
C(Carte("v69-105-01", "105-07", "signes", "Aura montante", "unique", 6,
    "Gêne qui monte de l’estomac, puis mâchonnement : quel lobe ?",
    ["Temporal"],
    ["Déjà-vu, odeur", "Rupture du contact"],
    "Face interne",
    "Aura épigastrique ascendante, automatismes de la bouche et rupture du contact : crise focale temporale interne, souvent par sclérose de l’hippocampe.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Temporal", "Occipital", "Pariétal", "Cérébelleux")))
C(Carte("v69-105-02", "105-09", "sante-publique", "Développement ensuite", "unique", 4,
    "Convulsion fébrile simple : quel effet sur le développement intellectuel ?",
    ["Aucun"],
    ["Crise brève et généralisée", "Message aux parents"],
    "Pronostic excellent",
    "Une crise fébrile simple ne laisse aucune séquelle : le développement reste normal, sans EEG ni traitement de fond. C’est le premier message aux parents inquiets.",
    ("SFP · Convulsions fébriles", "https://www.sfpediatrie.com"), saisie=unique("+Aucun", "Retard de langage", "Baisse du quotient intellectuel", "Troubles de la mémoire")))
C(Carte("v69-105-03", "105-10", "prises-en-charge", "Rien entre les dents", "unique", 2,
    "Crise tonicoclonique : que mettre dans la bouche ?",
    ["Rien"],
    ["Danger pour les dents et le témoin", "Protéger la tête"],
    "Geste inutile",
    "On ne met jamais d’objet dans la bouche : la morsure est déjà faite et le geste blesse ; on dégage l’espace et on attend la fin.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+Rien", "Une cuillère", "Un linge", "Un doigt")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-105-01", "105-03", "scores", "Épilepsies", "unique", 5,
    "Crise focale sans altération de la conscience : ancien nom ?",
    ["Partielle simple"],
    ["Patient qui raconte la crise", "ILAE 2017"],
    "Évaluation",
    "Partielle simple = focale consciente ; partielle complexe = focale avec altération de la conscience.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Partielle simple", "Petit mal", "Partielle complexe", "Grand mal")))
C(Carte("v70-105-02", "105-03", "signes", "Épilepsies", "unique", 5,
    "Clonies qui gagnent la main, le bras puis la face : quelle marche ?",
    ["Marche bravais-jacksonienne"],
    ["Cortex moteur", "Extension de proche en proche"],
    "Sémiologie",
    "La propagation suit la représentation du cortex moteur primaire : épilepsie frontale rolandique.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Marche bravais-jacksonienne", "Marche automatique", "Marche ataxique", "Marche dystonique")))
C(Carte("v70-105-03", "105-04", "maladies", "Épilepsies", "unique", 5,
    "Enfant de 8 ans, clonies hémifaciales nocturnes, EEG à pointes centro-temporales : quelle épilepsie ?",
    ["À paroxysmes rolandiques"],
    ["Guérison à la puberté", "Hypersalivation"],
    "Diagnostic",
    "L’épilepsie à pointes centro-temporales guérit spontanément à l’adolescence, souvent sans traitement.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+À paroxysmes rolandiques", "Absences", "Syndrome de West", "Myoclonique juvénile")))
C(Carte("v70-105-04", "105-07", "signes", "Crises", "unique", 5,
    "Phase tonique d’une crise généralisée : durée habituelle ?",
    ["10 à 20 secondes"],
    ["Apnée, morsure de langue", "Avant les clonies"],
    "Repère",
    "Phase tonique 10-20 s, clonique 1 min, résolutive de quelques minutes avec respiration stertoreuse.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+10 à 20 secondes", "5 minutes", "1 heure", "2 à 3 minutes")))
C(Carte("v70-105-05", "105-07", "signes", "Crises", "unique", 5,
    "Morsure de langue : quelle localisation évoque une crise d’épilepsie ?",
    ["Bord latéral"],
    ["Distinction avec syncope", "Spécifique"],
    "Anatomie",
    "La morsure latérale est spécifique de la crise généralisée ; celle de la pointe se voit dans la syncope.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Bord latéral", "Pointe", "Frein", "Milieu du dos")))
C(Carte("v70-105-06", "105-07", "signes", "Crises", "unique", 5,
    "Chute brutale par perte de tonus, relèvement immédiat, enfant épileptique : crise ?",
    ["Atonique"],
    ["Traumatismes faciaux", "Lennox-Gastaut"],
    "Sémiologie",
    "Les crises atoniques exposent aux traumatismes de la face ; casque de protection.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Atonique", "Absence", "Tonique", "Clonique")))
C(Carte("v70-105-07", "105-09", "prises-en-charge", "Convulsions fébriles", "unique", 5,
    "Crise fébrile : le paracétamol prévient-il les récidives ?",
    ["Non, confort seulement"],
    ["Information des parents", "Antipyrétique"],
    "Principe",
    "Les antipyrétiques améliorent le confort mais ne préviennent pas les récidives.",
    ("SFP · Convulsions fébriles", "https://www.sfpediatrie.com"), saisie=unique("+Non, confort seulement", "Non, il les aggrave", "Oui, à dose double", "Oui, avec un bain froid")))
C(Carte("v70-105-08", "105-10", "prises-en-charge", "Crise tonicoclonique", "unique", 4,
    "Crise en cours : à partir de quelle durée injecter une benzodiazépine ?",
    ["5 minutes"],
    ["État de mal imminent", "Voie buccale ou IV"],
    "Repère",
    "Au-delà de 5 minutes, la crise ne cédera probablement pas seule : midazolam buccal/IM ou clonazépam IV.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+5 minutes", "30 secondes", "20 minutes", "1 heure")))
C(Carte("v70-105-09", "105-10", "prises-en-charge", "Crise tonicoclonique", "unique", 5,
    "Première crise de l’adulte : quel examen biologique immédiat au lit ?",
    ["Glycémie capillaire"],
    ["Cause curable en minutes", "Sucre"],
    "Exploration",
    "L’hypoglycémie est une cause immédiatement réversible ; ajouter ionogramme, calcémie, alcoolémie.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+Glycémie capillaire", "Troponine", "D-dimères", "Lipase")))
C(Carte("v70-105-10", "105-12", "sante-publique", "Vie avec l’épilepsie", "unique", 5,
    "Permis poids lourd et épilepsie : délai sans crise ni traitement exigé ?",
    ["10 ans"],
    ["Groupe lourd", "Commission médicale"],
    "Échéance",
    "Groupe léger : 1 an sans crise ; groupe lourd : 10 ans sans crise et sans traitement.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+10 ans", "6 mois", "1 an", "3 ans")))
C(Carte("v70-105-11", "105-12", "sante-publique", "Vie avec l’épilepsie", "unique", 5,
    "SUDEP : que désigne ce sigle ?",
    ["Mort subite inattendue"],
    ["Nuit", "Crises tonicocloniques mal contrôlées"],
    "Santé publique",
    "La mort subite inattendue de l’épilepsie touche environ 1 patient sur 1 000 par an ; l’observance la prévient.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+Mort subite inattendue", "Épilepsie réfractaire", "Chute répétée", "État de mal")))
C(Carte("v70-105-12", "105-12", "medicaments", "Vie avec l’épilepsie", "unique", 5,
    "Carbamazépine et pilule : quel problème ?",
    ["Contraception inefficace"],
    ["Inducteur enzymatique", "DIU conseillé"],
    "Traitement",
    "Les inducteurs (carbamazépine, phénytoïne, phénobarbital) réduisent l’efficacité des hormones : DIU recommandé.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+Contraception inefficace", "Thrombose", "Retard de croissance", "Cancer")))
C(Carte("v70-105-13", "105-15", "medicaments", "Épilepsie-absences", "unique", 5,
    "Épilepsie-absences de l’enfant : antiépileptique qui l’aggrave ?",
    ["Carbamazépine"],
    ["Bloqueur sodique", "Plus d’absences"],
    "Traitement",
    "Carbamazépine, phénytoïne et gabapentine aggravent les absences et myoclonies.",
    ("ILAE 2014 · Définition clinique pratique de l’épilepsie", "https://doi.org/10.1111/epi.12550"), saisie=unique("+Carbamazépine", "Éthosuximide", "Lévétiracétam", "Lamotrigine")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-105-14", "105-06", "etiologies", "Épilepsie", "unique", 4,
    "Enfant avec absences pluriquotidiennes : quel EEG ?",
    ["Pointes-ondes à 3 Hz"],
    ["Hyperpnée", "Généralisées"],
    "Étiologie",
    "Épilepsie-absences : pointes-ondes généralisées à 3 Hz.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Pointes-ondes à 3 Hz", "Ondes lentes temporales", "Hypsarythmie", "Tracé plat")))
C(Carte("v70-105-15", "105-09", "maladies", "Convulsions fébriles", "unique", 4,
    "Entre quels âges surviennent les convulsions fébriles ?",
    ["3 mois à 5 ans"],
    ["Fièvre sans infection cérébrale", "Surtout avant l’école primaire"],
    "Repère",
    "De 3-6 mois à 5 ans.",
    ("SFP · Convulsions fébriles", "https://www.sfpediatrie.com"), saisie=unique("+3 mois à 5 ans", "0 à 1 mois", "6 ans à 12 ans", "12 ans à 18 ans")))
C(Carte("v70-105-16", "105-13", "medicaments", "État de mal épileptique", "unique", 4,
    "État de mal : combien de doses de benzodiazépine avant l’étape suivante ?",
    ["2"],
    ["À 5 minutes d’écart", "Puis antiépileptique IV"],
    "Nombre",
    "Deux doses, puis lévétiracétam, valproate ou (fos)phénytoïne.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+2", "1", "4", "3")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-105-17", "105-02", "sante-publique", "État de mal épileptique", "unique", 6,
    "État de mal tonico-clonique : quelle mortalité approximative ?",
    ["10 à 20 %"],
    ["Dépend de la cause", "Dépend de l’âge"],
    "Proportion",
    "La cause et la durée de l’état de mal font le pronostic.",
    ("ILAE 2015 · Définition et classification de l’état de mal épileptique", "https://doi.org/10.1111/epi.13121"), saisie=unique("+10 à 20 %", "Moins de 1 %", "50 %", "Plus de 80 %")))
C(Carte("v70-105-18", "105-03", "signes", "Crises focales", "unique", 6,
    "Crises nocturnes brèves, gestes violents, reprise immédiate : quel lobe ?",
    ["Frontal"],
    ["En salves", "Peu de confusion après"],
    "Anatomie",
    "La crise temporale est plus longue, avec automatismes et confusion.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Frontal", "Insula seule", "Pariétal", "Temporal")))
C(Carte("v70-105-19", "105-04", "maladies", "Épilepsie", "unique", 4,
    "Adolescent qui lâche son bol au réveil, secousses des bras : quelle épilepsie ?",
    ["Myoclonique juvénile"],
    ["Privation de sommeil", "Polypointes-ondes"],
    "Diagnostic",
    "Traitement prolongé, car les rechutes sont fréquentes à l’arrêt.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Myoclonique juvénile", "Absences de l’enfant", "Rolandique", "Temporale interne")))
C(Carte("v70-105-20", "105-06", "germes", "Épilepsie", "unique", 5,
    "Première cause parasitaire d’épilepsie dans le monde : laquelle ?",
    ["Neurocysticercose"],
    ["Kystes calcifiés", "Porc mal cuit"],
    "Microbiologie",
    "Taenia solium enkysté dans le cerveau ; albendazole et corticoïdes.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Neurocysticercose", "Toxoplasmose", "Paludisme", "Échinococcose")))
C(Carte("v70-105-21", "105-10", "medicaments", "Crise prolongée", "unique", 5,
    "Crise de l’enfant qui dure, à domicile : quel médicament entre joue et gencive ?",
    ["Midazolam"],
    ["Seringue préremplie", "Après 5 minutes"],
    "Traitement",
    "Alternative au diazépam rectal, plus acceptable à l’école.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+Midazolam", "Lévétiracétam", "Valproate", "Lamotrigine")))
C(Carte("v70-105-22", "105-12", "prises-en-charge", "Épilepsie et grossesse", "unique", 5,
    "Femme épileptique qui veut un enfant : quelle dose d’acide folique ?",
    ["5 mg par jour"],
    ["Avant la conception", "Anomalie du tube neural"],
    "Quantité",
    "5 mg par jour avant la conception et pendant le premier trimestre.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+5 mg par jour", "0,4 mg par jour", "1 mg par semaine", "50 mg par jour")))
C(Carte("v70-105-23", "105-13", "medicaments", "État de mal réfractaire", "unique", 6,
    "État de mal résistant à deux lignes de traitement : quelle étape ?",
    ["Anesthésie générale"],
    ["Réanimation", "Intubation"],
    "Repère",
    "Propofol ou midazolam continu, sous surveillance EEG.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+Anesthésie générale", "Troisième benzodiazépine", "Corticoïdes oraux", "Attente sous EEG")))
C(Carte("v70-105-24", "105-15", "signes", "Épilepsie-absences", "unique", 3,
    "Absence typique de l’enfant : combien de temps dure-t-elle ?",
    ["5 à 20 secondes"],
    ["Début et fin brusques", "Reprise immédiate"],
    "Durée",
    "Très brève et pluriquotidienne, elle est souvent prise pour de la rêverie.",
    ("ILAE 2014 · Définition clinique pratique de l’épilepsie", "https://doi.org/10.1111/epi.12550"), saisie=unique("+5 à 20 secondes", "2 à 3 minutes", "10 minutes", "30 minutes")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-105-25", "105-07", "signes", "Crise tonicoclonique", "unique", 6,
    "Après une crise tonicoclonique : quelle respiration ?",
    ["Stertoreuse"],
    ["Phase résolutive", "Encombrement"],
    "Sémiologie",
    "Perte d’urines possible à cette phase.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Stertoreuse", "Superficielle", "Sifflante", "De Kussmaul")))
C(Carte("v70-105-26", "105-08", "biologie", "Crise épileptique", "unique", 7,
    "Crise épileptique ou non : quel dosage dans l’heure peut aider ?",
    ["Prolactine"],
    ["Doublement après crise généralisée", "Peu spécifique"],
    "Biologie",
    "La syncope peut aussi l’élever.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Prolactine", "Cortisol", "Parathormone", "Ferritine")))
C(Carte("v70-105-27", "105-08", "etiologies", "Crise épileptique", "unique", 6,
    "Enfant de 2 ans contrarié, pleure, bleuit, se raidit : quel diagnostic ?",
    ["Spasme du sanglot"],
    ["Avant 5 ans", "Toujours un facteur déclenchant"],
    "Étiologie",
    "Il est bénin et ne se traite pas.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Spasme du sanglot", "Épilepsie-absences", "Syndrome de West", "Convulsion fébrile")))
C(Carte("v70-105-28", "105-09", "signes", "Convulsion fébrile", "unique", 7,
    "Convulsion fébrile : quel siège des secousses la rend complexe ?",
    ["Un seul côté"],
    ["Crise focale", "Déficit post-critique"],
    "Anatomie",
    "Durée ≥ 15 min et récidive dans les 24 h aussi.",
    ("SFP · Convulsions fébriles", "https://www.sfpediatrie.com"), saisie=unique("+Un seul côté", "Les quatre membres", "Les deux bras", "Tout le corps")))
C(Carte("v70-105-29", "105-10", "prises-en-charge", "Crise tonicoclonique", "unique", 5,
    "Crise terminée : dans quelle position mettre la personne ?",
    ["Latérale de sécurité"],
    ["Libère les voies aériennes", "Attendre le réveil"],
    "Geste",
    "La surveiller jusqu’au retour complet de la conscience.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+Latérale de sécurité", "Assise", "Jambes surélevées", "Debout soutenu")))
C(Carte("v70-105-30", "105-13", "medicaments", "État de mal épileptique", "unique", 7,
    "État de mal : quelle benzodiazépine IV en première ligne en France ?",
    ["Clonazépam"],
    ["1 mg renouvelable", "Voie veineuse"],
    "Traitement",
    "Sans voie veineuse : midazolam IM ou buccal.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+Clonazépam", "Zolpidem", "Oxazépam", "Bromazépam")))
C(Carte("v70-105-31", "105-14", "sante-publique", "Syndrome de West", "unique", 7,
    "Syndrome de West : à quel âge débute-t-il typiquement ?",
    ["3 à 12 mois"],
    ["Spasmes en salves", "Hypsarythmie"],
    "Repère",
    "Pic entre 4 et 7 mois.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+3 à 12 mois", "15 à 18 ans", "3 à 5 ans", "Après 10 ans")))
C(Carte("v70-105-32", "105-15", "medicaments", "Épilepsie-absences", "unique", 7,
    "Absences de l’enfant : quel antiépileptique de première intention ?",
    ["Éthosuximide"],
    ["Courants calciques thalamiques", "Alternative au valproate"],
    "Traitement",
    "Le valproate est évité chez la fille.",
    ("ILAE 2014 · Définition clinique pratique de l’épilepsie", "https://doi.org/10.1111/epi.12550"), saisie=unique("+Éthosuximide", "Oxcarbazépine", "Vigabatrin", "Gabapentine")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-105-33", "105-01", "signes", "Épilepsie", "unique", 7,
    "Une seule crise non provoquée : quel risque de récidive définit l’épilepsie ?",
    ["Au moins 60 %"],
    ["Sur 10 ans", "Lésion ou EEG anormal"],
    "Proportion",
    "Définition pratique de la ligue internationale, 2014.",
    ("ILAE 2014 · Définition clinique pratique de l’épilepsie", "https://doi.org/10.1111/epi.12550"), saisie=unique("+Au moins 60 %", "Au moins 10 %", "Au moins 30 %", "Au moins 95 %")))
C(Carte("v70-105-34", "105-02", "signes", "État de mal épileptique", "unique", 7,
    "Confusion prolongée, clignements, pointes-ondes continues à l’EEG : quel diagnostic ?",
    ["État de mal non convulsif"],
    ["Sujet âgé", "Sevrage en benzodiazépine"],
    "Sémiologie",
    "L’EEG est l’examen clé d’une confusion inexpliquée.",
    ("ILAE 2015 · Définition et classification de l’état de mal épileptique", "https://doi.org/10.1111/epi.13121"), saisie=unique("+État de mal non convulsif", "Encéphalopathie de Wernicke", "Démence débutante", "Syncope convulsive")))
C(Carte("v70-105-35", "105-03", "signes", "Épilepsie", "unique", 7,
    "Crise : tête et yeux tournés vers la gauche : où est le foyer ?",
    ["Lobe frontal droit"],
    ["Versive", "Pousse le regard à l’opposé"],
    "Sémiologie",
    "Dans l’AVC, les yeux regardent au contraire la lésion.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Lobe frontal droit", "Tronc cérébral", "Lobe occipital gauche", "Lobe pariétal gauche")))
C(Carte("v70-105-36", "105-04", "signes", "Épilepsie", "unique", 7,
    "Épilepsie à pointes centro-temporales : quelle évolution attendre ?",
    ["Guérison à l’adolescence"],
    ["Enfant de 3 à 13 ans", "Crises nocturnes"],
    "Sémiologie",
    "Un traitement est souvent inutile.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Guérison à l’adolescence", "Aggravation à l’âge adulte", "Retard mental progressif", "Traitement à vie")))
C(Carte("v70-105-37", "105-14", "medicaments", "Syndrome de West", "unique", 8,
    "Vigabatrin chez le nourrisson : quelle toxicité surveiller ?",
    ["Champ visuel rétréci"],
    ["Rétine", "Irréversible"],
    "Pharmacologie",
    "Durée limitée, avec contrôle ophtalmologique.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Champ visuel rétréci", "Gingivite hypertrophique", "Insuffisance rénale", "Pancréatite")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-105-38", "105-12", "medicaments", "Épilepsie", "unique", 7,
    "Oubli de l’antiépileptique : quelle première conséquence redouter ?",
    ["Récidive de crise"],
    ["Première cause d’état de mal chez l’épileptique", "Pilulier"],
    "Traitement",
    "Doser le médicament dans le sang aide à le prouver.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+Récidive de crise", "Toxidermie", "Agranulocytose", "Surdité")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-105-39", "105-09", "prises-en-charge", "Épilepsie de l’enfant", "unique", 7,
    "Crise fébrile de plus de 5 minutes à domicile : quel traitement par les parents ?",
    ["Diazépam rectal"],
    ["0,5 mg/kg", "Maximum 10 mg"],
    "Prise en charge",
    "Midazolam buccal : alternative.",
    ("SFP · Convulsions fébriles", "https://www.sfpediatrie.com"), saisie=unique("+Diazépam rectal", "Aspirine", "Acide valproïque oral", "Bain froid")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-105-40", "105-06", "etiologies", "Épilepsie", "unique", 7,
    "Crise convulsive provoquée : quel trouble métabolique vérifier en premier ?",
    ["Hypoglycémie"],
    ["Dextro au lit", "Correction immédiate"],
    "Étiologie",
    "Natrémie et calcémie ensuite.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Hypoglycémie", "Hypercholestérolémie", "Hyperbilirubinémie", "Hypophosphatémie")))
C(Carte("v70-105-41", "105-07", "signes", "Épilepsie", "unique", 7,
    "Clonies de la main gagnant le bras puis la face : quelle aire cérébrale ?",
    ["Motrice primaire"],
    ["Marche jacksonienne", "Conscience gardée"],
    "Sémiologie",
    "Gyrus précentral.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Motrice primaire", "Somesthésique secondaire", "Auditive", "Préfrontale")))
C(Carte("v70-105-42", "105-08", "signes", "Épilepsie", "unique", 7,
    "Chute brutale déclenchée par le rire, sans perte de conscience : quel trouble ?",
    ["Cataplexie"],
    ["Narcolepsie de type 1", "Perte de tonus"],
    "Sémiologie",
    "Hypocrétine basse dans le LCR.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Cataplexie", "Épilepsie atonique", "Syncope vagale", "Drop attack ischémique")))
C(Carte("v70-105-43", "105-08", "signes", "Épilepsie", "unique", 7,
    "Nourrisson, secousses seulement pendant le sommeil, réveil normal : quel diagnostic ?",
    ["Myoclonies bénignes"],
    ["Cessent dès l’éveil", "EEG normal"],
    "Sémiologie",
    "Disparaissent avant 6 mois en général.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Myoclonies bénignes", "Syndrome de West", "Épilepsie-absences", "Trémulations d’hypoglycémie")))
C(Carte("v70-105-44", "105-09", "sante-publique", "Convulsions fébriles", "unique", 7,
    "Convulsion fébrile simple : quel risque de récidive ?",
    ["1 sur 3"],
    ["Plus élevé avant 15 mois", "Prévenir les parents"],
    "Proportion",
    "Risque d’épilepsie : 1 à 2 %.",
    ("SFP · Convulsions fébriles", "https://www.sfpediatrie.com"), saisie=unique("+1 sur 3", "1 sur 100", "9 sur 10", "1 sur 30")))
C(Carte("v70-105-45", "105-10", "prises-en-charge", "Crise convulsive", "unique", 7,
    "Témoin d’une crise : que noter pour le médecin ?",
    ["Durée et déroulement"],
    ["Vidéo utile", "Début focal éventuel"],
    "Prise en charge",
    "Récupération progressive ou non.",
    ("HAS · Épilepsies : prise en charge des enfants et des adultes (2020)", "https://www.has-sante.fr"), saisie=unique("+Durée et déroulement", "Couleur des vêtements", "Marque du repas", "Tension artérielle")))
C(Carte("v70-105-46", "105-13", "medicaments", "État de mal", "unique", 7,
    "État de mal : quel barbiturique de deuxième ligne ?",
    ["Phénobarbital"],
    ["Dépression respiratoire", "Perfusion lente"],
    "Traitement",
    "Autres : fosphénytoïne, valproate, lévétiracétam.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+Phénobarbital", "Aspirine", "Mannitol", "Lamotrigine orale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-105-47", "105-05", "sante-publique", "Épilepsie", "unique", 7,
    "Quel sport est formellement contre-indiqué dans l’épilepsie active ?",
    ["Plongée sous-marine"],
    ["Noyade", "Natation accompagnée possible"],
    "Santé publique",
    "Alpinisme, parachutisme aussi.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Plongée sous-marine", "Marche", "Tennis", "Judo")))
C(Carte("v71-105-01", "105-04", "etiologies", "Épilepsie et anticorps", "unique", 7,
    "Crises et anticorps anti-récepteur NMDA : quelle catégorie étiologique ?",
    ["Dysimmunitaire"],
    ["Classification ILAE", "Encéphalite"],
    "Catégorie",
    "L’ILAE reconnaît une catégorie immunitaire, car un traitement immunosuppresseur peut contrôler les crises.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Dysimmunitaire", "Métabolique", "Structurelle", "Infectieuse")))
C(Carte("v71-105-02", "105-04", "etiologies", "Épilepsie et GLUT1", "unique", 10,
    "Épilepsie par déficit en transporteur GLUT1 : quelle catégorie étiologique ?",
    ["Métabolique"],
    ["Classification ILAE", "Régime cétogène"],
    "Catégorie",
    "Le glucose passe mal dans le cerveau : la glycorachie est basse. Le régime cétogène apporte un autre carburant.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Métabolique", "Infectieuse", "Dysimmunitaire", "Inconnue")))
C(Carte("v71-105-03", "105-04", "etiologies", "Épilepsie temporale", "unique", 6,
    "Sclérose hippocampique à l’IRM : quelle catégorie étiologique d’épilepsie ?",
    ["Structurelle"],
    ["Épilepsie temporale", "Chirurgie possible"],
    "Catégorie",
    "Une lésion visible à l’imagerie et cohérente avec les crises définit cette catégorie. L’épilepsie temporale interne en est l’exemple opérable.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Structurelle", "Génétique présumée", "Métabolique", "Dysimmunitaire")))
C(Carte("v71-105-04", "105-04", "etiologies", "Sclérose tubéreuse", "unique", 9,
    "Épilepsie de la sclérose tubéreuse : structurelle et quelle autre catégorie ?",
    ["Génétique"],
    ["Gènes TSC1 et TSC2", "Tubers"],
    "Catégorie",
    "Une épilepsie peut relever de deux catégories : ici une mutation cause des malformations du cortex.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Génétique", "Infectieuse", "Métabolique", "Dysimmunitaire")))
C(Carte("v71-105-05", "105-04", "imagerie", "Imagerie attendue", "unique", 6,
    "Absences typiques de l’enfant : quel résultat d’IRM attend-on ?",
    ["Normal"],
    ["Origine génétique présumée", "Pas toujours nécessaire"],
    "Résultat",
    "Si le tableau et l’EEG sont typiques, l’IRM n’est pas utile.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Normal", "Atrophie frontale", "Sclérose hippocampique", "Hypersignaux périventriculaires")))
C(Carte("v71-105-06", "105-04", "maladies", "Épilepsie du sommeil", "unique", 7,
    "Bouche déformée et salivation au réveil, enfant conscient : quelle épilepsie ?",
    ["À paroxysmes rolandiques"],
    ["Pointes centro-temporales", "Guérison vers 15 ans"],
    "Épilepsie",
    "Les crises sont rares, surtout nocturnes. On peut ne pas traiter.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+À paroxysmes rolandiques", "Absences", "Syndrome de West", "Lennox-Gastaut")))
C(Carte("v71-105-07", "105-04", "etiologies", "Cause immunitaire", "unique", 8,
    "Encéphalite limbique avec crises brachio-faciales : quelle catégorie étiologique ?",
    ["Dysimmunitaire"],
    ["Anticorps anti-LGI1", "Corticoïdes, immunoglobulines"],
    "Catégorie",
    "L’immunothérapie précoce est plus efficace que les antiépileptiques seuls.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Dysimmunitaire", "Génétique", "Infectieuse", "Structurelle")))
C(Carte("v71-105-08", "105-04", "etiologies", "Cause métabolique", "unique", 9,
    "Crises du nourrisson corrigées par la vitamine B6 : quelle catégorie étiologique ?",
    ["Métabolique"],
    ["Test à la pyridoxine", "Traitement spécifique"],
    "Catégorie",
    "Une crise rebelle avant 3 ans justifie un essai de vitamine B6. Le régime cétogène traite le déficit en GLUT1.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Métabolique", "Structurelle", "Infectieuse", "Dysimmunitaire")))
C(Carte("v71-105-09", "105-04", "etiologies", "Cause visible à l’IRM", "unique", 5,
    "Cavernome ou cicatrice d’AVC : quelle catégorie étiologique d’épilepsie ?",
    ["Structurelle"],
    ["Lésion à l’IRM", "Chirurgie possible"],
    "Catégorie",
    "Si la zone est accessible, la chirurgie peut guérir une épilepsie résistante.",
    ("ILAE 2017 · Classification des crises et des épilepsies", "https://doi.org/10.1111/epi.13709"), saisie=unique("+Structurelle", "Métabolique", "Dysimmunitaire", "Génétique")))
C(Carte("v71-105-10", "105-13", "complications", "Muscles en convulsion", "unique", 4,
    "Convulsions prolongées : quelle lésion musculaire menace le rein ?",
    ["Rhabdomyolyse"],
    ["CPK, kaliémie", "Urines brunes"],
    "Lésion",
    "On remplit largement et l’on surveille le potassium.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+Rhabdomyolyse", "Myosite infectieuse", "Hématome du psoas", "Amyotrophie")))
C(Carte("v71-105-11", "105-13", "medicaments", "Délai de la deuxième ligne", "unique", 7,
    "Convulsions qui résistent au clonazépam : après combien de minutes passer à la suite ?",
    ["10 à 15 minutes"],
    ["Une seconde dose entre-temps", "Lévétiracétam, fosphénytoïne"],
    "Délai",
    "Chaque minute perdue rend les crises plus résistantes.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+10 à 15 minutes", "1 à 2 minutes", "1 à 2 heures", "6 à 8 heures")))
C(Carte("v71-105-12", "105-13", "medicaments", "Benzodiazépine répétée", "unique", 6,
    "Combien d’injections de clonazépam au plus avant de passer à un autre antiépileptique ?",
    ["2"],
    ["Cinq minutes entre elles", "Risque respiratoire"],
    "Nombre",
    "Multiplier les doses déprime la respiration sans arrêter les crises.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+2", "1", "4", "6")))
C(Carte("v71-105-13", "105-13", "medicaments", "État de mal réfractaire", "unique", 6,
    "Que fait-on quand deux antiépileptiques n’arrêtent pas les convulsions ?",
    ["Anesthésie générale"],
    ["Propofol, midazolam", "EEG continu"],
    "Étape",
    "Le patient est intubé en réanimation, l’EEG guide la profondeur du sommeil.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+Anesthésie générale", "Troisième benzodiazépine", "Ponction lombaire", "Attente sous surveillance")))
C(Carte("v71-105-14", "105-13", "medicaments", "Ampoule du SAMU", "unique", 4,
    "Quelle benzodiazépine le SAMU injecte-t-il dans un état de mal ?",
    ["Clonazépam"],
    ["1 mg en intraveineux lent", "Midazolam IM sans voie"],
    "Benzodiazépine",
    "Sans voie veineuse : midazolam buccal ou intramusculaire, ou diazépam rectal.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+Clonazépam", "Oxazépam", "Zolpidem", "Bromazépam")))
C(Carte("v71-105-15", "105-13", "medicaments", "Barbiturique injectable", "unique", 7,
    "Quel barbiturique injecte-t-on quand la benzodiazépine a échoué ?",
    ["Phénobarbital"],
    ["15 mg/kg", "Sédation, hypotension"],
    "Barbiturique",
    "Lévétiracétam, fosphénytoïne et valproate sont les autres choix de cette ligne.",
    ("SRLF-SFMU 2018 · Prise en charge de l’état de mal épileptique", "https://doi.org/10.1007/s13546-018-1428-3"), saisie=unique("+Phénobarbital", "Thiopental", "Primidone", "Pentobarbital")))
C(Carte("v71-105-16", "105-14", "signes", "Taches blanches", "unique", 6,
    "Quelle maladie associe spasmes du nourrisson et taches blanches de la peau ?",
    ["Sclérose tubéreuse de Bourneville"],
    ["Lampe de Wood", "Rhabdomyomes cardiaques"],
    "Maladie",
    "Le vigabatrin y est particulièrement efficace.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Sclérose tubéreuse de Bourneville", "Neurofibromatose de type 1", "Maladie de Sturge-Weber", "Albinisme")))
C(Carte("v71-105-17", "105-14", "medicaments", "Remède et vision", "unique", 7,
    "Quel antiépileptique du syndrome de West rétrécit le champ visuel ?",
    ["Vigabatrin"],
    ["Irréversible", "Surveillance par électrorétinogramme"],
    "Médicament",
    "Chez le tout-petit, l’atteinte se dépiste sans champ visuel.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Vigabatrin", "Valproate", "Lévétiracétam", "Lamotrigine")))
