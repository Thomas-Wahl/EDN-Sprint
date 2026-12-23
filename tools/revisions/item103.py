"""Item 103 · Vertige."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CFORL = ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org")
HINTS = ("HINTS (Kattah 2009)", "https://doi.org/10.1161/STROKEAHA.109.551234")
HAS = ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr")

LOT = Lot(items=[103], theme={103: "orl"}, icone={103: "ear"}, etiquette={103: "Vertige"})
C = LOT.cartes.append

C(Carte("vert-meca", "103-01", "mecanismes", "Syndrome vestibulaire aigu", "recall", 4,
    "Mécanisme d’un syndrome vestibulaire aigu périphérique ?",
    ["Asymétrie du tonus vestibulaire", "Déséquilibre entre les deux vestibules", "Asymétrie vestibulaire"],
    ["Nystagmus vers le côté sain", "Compensation centrale", "Déviation vers le côté atteint"],
    "Déséquilibre",
    "Une atteinte vestibulaire unilatérale crée une asymétrie de tonus : nystagmus battant vers le côté sain, déviations posturales vers le côté lésé ; le cerveau compense en quelques semaines.",
    CFORL))
C(Carte("vert-def", "103-02", "signes", "Vertige", "diagnosis", 1,
    "Illusion de mouvement rotatoire de l’environnement ou de soi : quel symptôme ?",
    ["Vertige"],
    ["Illusion de mouvement", "Origine vestibulaire", "À distinguer de l’instabilité"],
    "Illusion",
    "Le vertige est une illusion de mouvement (le plus souvent rotatoire) du sujet ou de l’environnement, traduisant une atteinte du système vestibulaire.",
    CFORL))
C(Carte("vert-ddx", "103-03", "signes", "Faux vertiges", "sort", 2,
    "Range chaque plainte : vertige vrai ou faux vertige ?",
    ["Vrai : rotation, nystagmus ; faux : flou, lipothymie, instabilité"],
    ["Interroger précisément", "Malaise"],
    "Vrai ou faux",
    "Le vertige vrai est une illusion de mouvement ; lipothymie, sensation de tête vide, flou visuel, instabilité à la marche ou anxiété sont des faux vertiges.",
    CFORL, saisie=tri("Vertige vrai", "Faux vertige", a=["Pièce qui tourne", "Nystagmus observé", "Chute latéralisée"],
                      b=["Voile noir en se levant", "Tête vide anxieuse", "Instabilité en marchant"])))
C(Carte("vert-interro", "103-04", "signes", "Interrogatoire du vertigineux", "multi", 2,
    "Éléments d’interrogatoire à préciser devant un vertige ?",
    ["Durée, facteur déclenchant, caractère récurrent, signes auditifs, signes neurologiques, terrain vasculaire"],
    ["Classer : unique prolongé, récurrent, positionnel", "Fondamental"],
    "Anamnèse",
    "Durée (secondes, heures, jours), déclenchement positionnel, unique ou récurrent, signes cochléaires (surdité, acouphènes), signes neurologiques, céphalées, facteurs de risque vasculaire, médicaments.",
    CFORL, saisie=multiple("+Durée de la crise", "+Déclenchement par les changements de position", "+Hypoacousie ou acouphènes", "Couleur des yeux",
                           "Groupe sanguin", "Vaccinations")))
C(Carte("vert-classes", "103-04", "maladies", "Classification selon la durée", "match", 2,
    "Associe chaque profil de vertige à sa cause typique",
    ["Appariement profils et causes"],
    ["Durée et mode", "Signes auditifs"],
    "Profil",
    "Quelques secondes, positionnel : VPPB ; quelques heures, récurrent, avec surdité et acouphènes : Ménière ; unique, plusieurs jours, sans signe auditif : névrite vestibulaire.",
    CFORL, saisie=appariement(("Secondes, en se retournant au lit", "VPPB"), ("Heures, récidivant, avec acouphènes", "Maladie de Ménière"),
                              ("Plusieurs jours, unique, sans surdité", "Névrite vestibulaire"))))
C(Carte("vert-sv", "103-05", "signes", "Syndrome vestibulaire périphérique ou central", "sort", 2,
    "Range chaque signe : syndrome vestibulaire périphérique ou central ?",
    ["Périphérique : harmonieux, nystagmus unidirectionnel inhibé par la fixation ; central : dysharmonieux, nystagmus vertical"],
    ["Harmonieux", "Signes neurologiques"],
    "Harmonie",
    "Périphérique : nystagmus horizonto-rotatoire unidirectionnel, inhibé par la fixation, déviations vers le côté lésé (harmonieux) ; central : nystagmus vertical ou multidirectionnel, dysharmonieux, signes neurologiques.",
    HINTS, saisie=tri("Périphérique", "Central", a=["Nystagmus inhibé par la fixation", "Syndrome harmonieux", "Nystagmus horizonto-rotatoire unidirectionnel"],
                      b=["Nystagmus vertical pur", "Nystagmus changeant de sens selon le regard", "Syndrome cérébelleux associé"])))
C(Carte("vert-sv-exam", "103-05", "signes", "Examen du syndrome vestibulaire", "multi", 3,
    "Signes d’examen d’un syndrome vestibulaire périphérique droit ?",
    ["Nystagmus battant à gauche, déviation des index et Romberg latéralisé à droite"],
    ["Syndrome harmonieux", "Secousse rapide"],
    "Latéralisation",
    "Dans une atteinte vestibulaire périphérique droite, le nystagmus bat vers la gauche et les déviations posturales (index, Romberg, Fukuda) se font vers la droite.",
    CFORL, saisie=multiple("+Nystagmus battant vers la gauche", "+Déviation des index vers la droite", "+Romberg latéralisé à droite", "Nystagmus vertical", "Dysmétrie")))
C(Carte("vert-vppb", "103-06", "maladies", "VPPB", "diagnosis", 1,
    "Vertiges rotatoires de quelques secondes en se couchant ou en se retournant au lit ?",
    ["Vertige positionnel paroxystique bénin", "VPPB"],
    ["Canalolithiase", "Manœuvre de Dix-Hallpike", "Canal postérieur"],
    "Secondes et position",
    "Le VPPB, cause la plus fréquente de vertige, donne de brefs vertiges rotatoires (< 1 minute) déclenchés par les changements de position ; diagnostic par la manœuvre de Dix-Hallpike.",
    HAS, precisions=[P("Manœuvre diagnostique ?", ["Dix-Hallpike", "Manœuvre de Dix-Hallpike"])]))
C(Carte("vert-vppb-nystag", "103-06", "signes", "Nystagmus du VPPB postérieur", "truefalse", 4,
    "Manœuvre de Dix-Hallpike dans un VPPB postérieur : vrai ou faux ?",
    ["Nystagmus après une latence, transitoire, torsionnel et vertical vers le haut, épuisable"],
    ["Latence", "Fatigabilité"],
    "Nystagmus positionnel",
    "Dans un VPPB du canal postérieur, le nystagmus apparaît après une latence de quelques secondes, est torsionnel et vertical supérieur, dure moins d’une minute et s’épuise à la répétition.",
    HAS, saisie=vrai_faux("V Le nystagmus apparaît après une latence | Le nystagmus apparaît sans latence", "V Il est épuisable à la répétition | Il s’amplifie à la répétition", "F Il dure plusieurs heures | Il dure moins d’une minute", "F L’audiométrie montre une surdité de perception | L’audiométrie est normale")))
C(Carte("vert-etio-arg", "103-07", "etiologies", "Arguments étiologiques", "match", 3,
    "Associe chaque élément à l’étiologie qu’il oriente",
    ["Appariement signe et étiologie"],
    ["Contexte", "Signes associés"],
    "Orientation",
    "Surdité fluctuante et acouphènes : Ménière ; otorrhée chronique : labyrinthite ; céphalée migraineuse : migraine vestibulaire ; traumatisme crânien : fracture du rocher, VPPB post-traumatique.",
    CFORL, saisie=appariement(("Surdité fluctuante et plénitude d’oreille", "Maladie de Ménière"), ("Otorrhée chronique fétide", "Labyrinthite sur cholestéatome"),
                              ("Céphalées pulsatiles et photophobie", "Migraine vestibulaire"), ("Aminosides", "Ototoxicité"))))
C(Carte("vert-nevrite", "103-08", "maladies", "Névrite vestibulaire", "diagnosis", 2,
    "Grand vertige rotatoire de plusieurs jours avec vomissements, sans surdité ni signe neurologique ?",
    ["Névrite vestibulaire", "Neuronite vestibulaire", "Névrite vestibulaire aiguë"],
    ["Examen neurologique normal", "Unique, prolongé", "Rééducation"],
    "Unique prolongé",
    "La névrite vestibulaire donne un vertige intense unique, durant plusieurs jours, avec vomissements, sans surdité ; syndrome vestibulaire périphérique ; rééducation précoce.",
    CFORL))
C(Carte("vert-unique", "103-08", "etiologies", "Vertige unique prolongé", "multi", 3,
    "Causes d’un vertige unique prolongé ?",
    ["Névrite vestibulaire, AVC vertébrobasilaire, labyrinthite, fracture du rocher, zona"],
    ["Éliminer l’AVC", "Surdité associée"],
    "Unique",
    "Vertige unique prolongé : névrite vestibulaire, AVC du territoire vertébrobasilaire (à éliminer), labyrinthite (otite), fracture du rocher, zona auriculaire.",
    CFORL, saisie=multiple("+Névrite vestibulaire", "+AVC cérébelleux", "+Labyrinthite", "Hypotension orthostatique", "VPPB", "Maladie de Ménière")))
C(Carte("vert-menière", "103-09", "maladies", "Maladie de Ménière", "diagnosis", 3,
    "Crises vertigineuses de quelques heures avec surdité fluctuante, acouphènes et plénitude d’oreille ?",
    ["Maladie de Ménière", "Ménière", "Hydrops endolymphatique"],
    ["Atteinte d’une seule oreille au début", "Surdité de perception des graves", "Récurrent"],
    "Triade",
    "La maladie de Ménière (hydrops endolymphatique) associe crises de vertige de 20 min à quelques heures, surdité de perception fluctuante des graves, acouphènes et plénitude d’oreille.",
    CFORL))
C(Carte("vert-recurrent", "103-09", "etiologies", "Vertiges récurrents prolongés", "multi", 4,
    "Causes de vertiges récurrents durant plusieurs heures ?",
    ["Maladie de Ménière, migraine vestibulaire, AIT vertébrobasilaires"],
    ["Signes auditifs", "Céphalées"],
    "Récurrent",
    "Vertiges récurrents prolongés : maladie de Ménière, migraine vestibulaire ; plus rarement AIT vertébrobasilaires, fistule périlymphatique.",
    CFORL, saisie=multiple("+Maladie de Ménière", "+Migraine vestibulaire", "+AIT vertébrobasilaire", "Névrite vestibulaire", "VPPB")))
C(Carte("vert-oto", "103-10", "etiologies", "Vertiges avec atteinte otologique", "multi", 3,
    "Causes de vertige associé à une surdité ?",
    ["Ménière, labyrinthite, cholestéatome, fracture du rocher, neurinome de l’acoustique, zona, ototoxicité"],
    ["Audiométrie", "Surdité unilatérale : IRM"],
    "Surdité",
    "Vertige avec surdité : maladie de Ménière, labyrinthite (otite, cholestéatome), fracture du rocher, schwannome vestibulaire, zona auriculaire, fistule, ototoxiques (aminosides).",
    CFORL, saisie=multiple("+Maladie de Ménière", "+Schwannome vestibulaire", "Cinétose", "+Fracture du rocher", "Névrite vestibulaire", "VPPB")))
C(Carte("vert-avc", "103-11", "maladies", "AVC vertébrobasilaire", "diagnosis", 2,
    "Vertige aigu chez un hypertendu, ataxie, dysarthrie, nystagmus vertical ?",
    ["AVC vertébrobasilaire", "Infarctus cérébelleux", "AVC du tronc cérébral", "AVC de la fosse postérieure"],
    ["Syndrome vestibulaire central", "IRM en urgence", "Alerte AVC"],
    "Central",
    "Un vertige aigu avec signes centraux (nystagmus vertical ou changeant, ataxie, troubles de déglutition, dysarthrie, diplopie) est un AVC de la fosse postérieure jusqu’à preuve du contraire : alerte AVC, IRM.",
    HINTS))
C(Carte("vert-hints", "103-11", "scores", "Test HINTS", "multi", 4,
    "Éléments du test HINTS qui orientent vers un AVC devant un syndrome vestibulaire aigu ?",
    ["Head impulse normal, nystagmus changeant de sens, skew deviation"],
    ["Plus sensible que l’IRM précoce", "Bedside"],
    "Trois tests",
    "HINTS : un head impulse test normal (paradoxalement), un nystagmus changeant de sens selon le regard ou une skew deviation orientent vers une cause centrale.",
    HINTS, saisie=multiple("+Head impulse test normal", "+Nystagmus changeant de sens", "+Skew deviation au test de l’écran", "Head impulse test pathologique", "Nystagmus horizontal unidirectionnel")))
C(Carte("vert-imagerie", "103-12", "imagerie", "Imagerie devant un vertige", "match", 4,
    "Associe chaque situation à l’imagerie indiquée",
    ["Appariement situation et imagerie"],
    ["Pas d’imagerie dans un VPPB typique", "IRM"],
    "Imagerie",
    "VPPB typique : aucune imagerie ; syndrome central : IRM cérébrale en urgence ; surdité de perception unilatérale : IRM des conduits auditifs internes ; traumatisme : scanner du rocher.",
    CFORL, saisie=appariement(("VPPB typique", "Aucune imagerie"), ("Vertige avec ataxie et dysarthrie", "IRM cérébrale en urgence"),
                              ("Surdité de perception unilatérale progressive", "IRM des conduits auditifs internes"), ("Vertige après traumatisme crânien", "Scanner des rochers"))))
C(Carte("vert-tt", "103-13", "medicaments", "Traitement de la crise vertigineuse", "truefalse", 3,
    "Traitement symptomatique d’un grand vertige : vrai ou faux ?",
    ["Antiémétique et antivertigineux courts ; mobilisation et rééducation précoces"],
    ["Pas plus de 3 jours", "Ralentit la compensation"],
    "Court",
    "Antivertigineux (acétylleucine), antiémétiques et anxiolytiques sur une courte durée (≤ 3 jours), car ils retardent la compensation ; lever et rééducation vestibulaire précoces.",
    CFORL, saisie=vrai_faux("V Les sédatifs vestibulaires doivent être courts | Les sédatifs vestibulaires doivent être prolongés", "F Le repos strict au lit est recommandé une semaine | Le lever précoce est recommandé", "V La rééducation vestibulaire favorise la compensation | La rééducation vestibulaire freine la compensation",
                            "F Les antivertigineux sont utiles dans le VPPB | Les antivertigineux sont inutiles dans le VPPB")))
C(Carte("vert-semont", "103-14", "prises-en-charge", "Manœuvre libératoire", "procedure", 2,
    "Traitement d’un VPPB du canal postérieur ?",
    ["Manœuvre libératoire", "Manœuvre de Semont", "Manœuvre d’Epley"],
    ["Repositionnement des otolithes", "Pas de médicament", "Récidives possibles"],
    "Repositionnement",
    "Le VPPB se traite par une manœuvre libératoire (Semont ou Epley), efficace en une à deux séances ; les médicaments sont inutiles.",
    HAS))
C(Carte("vert-nystag-mm", "103-15", "signes", "Nystagmus vestibulaire", "diagnosis", 3,
    "Vidéo : nystagmus horizonto-rotatoire unidirectionnel, à ressort, inhibé par la fixation ?",
    ["Nystagmus vestibulaire périphérique", "Nystagmus périphérique", "Syndrome vestibulaire périphérique"],
    ["Secousse lente puis rapide", "Sens défini par la phase rapide", "Lunettes de Frenzel"],
    "Fixation",
    "Le nystagmus vestibulaire périphérique est horizonto-rotatoire, unidirectionnel, battant vers le côté sain, inhibé par la fixation (mieux vu sous lunettes de Frenzel ou vidéonystagmoscopie).",
    CFORL))

LOT.combos += [
    ("Analyser un vertige", ["vert-def", "vert-ddx", "vert-interro", "vert-classes", "vert-sv"]),
    ("Causes périphériques", ["vert-vppb", "vert-semont", "vert-nevrite", "vert-menière", "vert-oto"]),
    ("Ne pas rater l’AVC", ["vert-avc", "vert-hints", "vert-imagerie"]),
]

# --- variantes 2026-12 ---
C(Carte("vert-v-vppb", "103-07", "maladies", "Orientation étiologique d’un vertige", "single", 5,
    "Vertiges de quelques secondes en se retournant dans le lit ?",
    ["VPPB"],
    ["Otolithes", "Dix-Hallpike", "Manœuvre libératoire"],
    "Position",
    "Arguments étiologiques : VPPB (vertiges brefs déclenchés par les changements de position, Dix-Hallpike positif), névrite vestibulaire (grand vertige rotatoire prolongé isolé), Ménière (crises de quelques heures avec surdité, acouphènes, plénitude), AVC (signes neurologiques, HINTS central).",
    HAS, saisie=unique("+VPPB", "Névrite vestibulaire", "Maladie de Ménière", "AVC du tronc cérébral")))
C(Carte("vert-v-meniere", "103-10", "maladies", "Vertige et atteinte otologique", "single", 6,
    "Crises de vertige de quelques heures, acouphène, surdité fluctuante, plénitude d’oreille ?",
    ["Maladie de Ménière"],
    ["Hydrops", "Endolymphe", "Triade"],
    "Fluctuant",
    "Vertiges avec atteinte otologique : maladie de Ménière (hydrops endolymphatique), labyrinthite, cholestéatome (fistule labyrinthique), fracture du rocher, neurinome de l’acoustique (surdité progressive, instabilité plus que vertige), zona auriculaire, ototoxicité.",
    CFORL, saisie=unique("+Maladie de Ménière", "Neurinome de l’acoustique", "Névrite vestibulaire", "VPPB")))
C(Carte("vert-v-avc", "103-11", "signes", "Syndrome vestibulaire central", "truefalse", 6,
    "Vertige aigu et AVC vertébrobasilaire : vrai ou faux ?",
    ["HINTS, nystagmus vertical, ataxie"],
    ["Saccade", "Direction", "Équilibre"],
    "Central",
    "Devant un syndrome vestibulaire aigu, le test HINTS oriente vers un AVC : head impulse test normal, nystagmus changeant de direction ou vertical, skew deviation. Ataxie marquée, signes neurologiques, céphalée, terrain vasculaire : IRM en urgence (le scanner voit mal la fosse postérieure).",
    HINTS, saisie=vrai_faux("V Un head impulse test normal oriente vers une cause centrale | Un head impulse test anormal oriente vers une cause centrale",
                            "V Un nystagmus vertical pur évoque une atteinte centrale | Un nystagmus vertical pur évoque une névrite",
                            "F Une ataxie marquée oriente vers une névrite | Une ataxie marquée oriente vers un AVC")))
C(Carte("vert-v-def", "103-02", "signes", "Définition du vertige", "single", 5,
    "Le vertige vrai se définit par ?",
    ["Illusion de mouvement"],
    ["Rotation", "Environnement", "Perception"],
    "Erreur sensorielle",
    "Vertige : illusion de mouvement, le plus souvent rotatoire, de soi ou de l’environnement, traduisant une atteinte du système vestibulaire (périphérique ou central). À distinguer des faux vertiges : lipothymie, instabilité, flou visuel, angoisse.",
    CFORL, saisie=unique("+Illusion de mouvement", "Perte de connaissance brève", "Sensation de flou visuel", "Malaise lipothymique")))
C(Carte("vert-v-ddx", "103-03", "maladies", "Diagnostics différentiels du vertige", "single", 6,
    "Sensation d’évanouissement imminent en se levant, sans rotation ?",
    ["Hypotension orthostatique"],
    ["Lever", "Tension", "Pas de nystagmus"],
    "Faux vertige",
    "Diagnostic de vertige : interrogatoire (rotation, durée, déclenchement, signes associés), recherche d’un nystagmus, examen neurologique et otologique. Diagnostics différentiels : malaise lipothymique et hypotension orthostatique, instabilité (neuropathie, cervelet), troubles visuels, anxiété.",
    CFORL, saisie=unique("+Hypotension orthostatique", "Vertige positionnel paroxystique bénin", "Névrite vestibulaire", "Maladie de Ménière")))
C(Carte("vert-w-etio-orient", "103-07", "etiologies", "Étiologies des vertiges", "single", 6,
    "Crises de vertige de plusieurs heures, récidivantes, avec surdité fluctuante : orientation ?",
    ["Maladie de Ménière"],
    ["Hydrops", "Acouphène", "Plénitude"],
    "Crises récurrentes",
    "La durée oriente : secondes (VPPB), minutes (AIT, migraine vestibulaire), heures (Ménière), jours (névrite vestibulaire, AVC). Signes auditifs associés : cause otologique.",
    CFORL, saisie=unique("+Maladie de Ménière", "VPPB", "Névrite vestibulaire", "Neurinome de l’acoustique au stade de début")))
C(Carte("vert-w-oto-neurinome", "103-10", "etiologies", "Vertiges avec atteinte otologique", "single", 6,
    "Surdité unilatérale progressive avec instabilité : examen à demander ?",
    ["IRM des angles pontocérébelleux"],
    ["Schwannome", "Asymétrie", "Conduit auditif interne"],
    "Tumeur de l’angle",
    "Une surdité de perception unilatérale ou asymétrique progressive, avec acouphène ou instabilité, impose une IRM des conduits auditifs internes et des angles pontocérébelleux (neurinome de l’acoustique).",
    CFORL, saisie=unique("+IRM des angles pontocérébelleux", "Scanner des sinus", "EEG", "Radiographie du crâne de face et de profil")))
C(Carte("vert-w-avc-hints", "103-11", "signes", "Vertige central", "single", 6,
    "Syndrome vestibulaire aigu avec head impulse test normal : interprétation ?",
    ["Suspicion d’AVC"],
    ["Réflexe vestibulo-oculaire", "Central", "Saccade"],
    "Réflexe conservé",
    "Dans un syndrome vestibulaire aigu, un head impulse test normal (pas de saccade de rattrapage), un nystagmus changeant de direction ou un skew deviation orientent vers une cause centrale (HINTS).",
    HINTS, saisie=unique("+Suspicion d’AVC", "Névrite vestibulaire", "VPPB", "Examen rassurant permettant le retour à domicile")))
C(Carte("vert-w-avc-irm", "103-11", "imagerie", "Vertige central", "single", 6,
    "Vertige aigu avec signes centraux : imagerie de choix ?",
    ["IRM cérébrale avec diffusion"],
    ["Fosse postérieure", "Tronc cérébral", "Cervelet"],
    "Ischémie de la fosse postérieure",
    "Devant un vertige avec signes centraux, l’IRM avec séquence de diffusion est l’examen de choix : le scanner voit mal la fosse postérieure. Une IRM très précoce peut être faussement normale.",
    HINTS, saisie=unique("+IRM cérébrale avec diffusion", "Scanner sans injection", "Radiographie cervicale", "Échographie des troncs supra-aortiques isolée")))
C(Carte("vert-w-def-vf", "103-02", "signes", "Définition du vertige", "single", 6,
    "Vertige vrai : origine du symptôme ?",
    ["Atteinte du système vestibulaire"],
    ["Oreille interne", "Voies", "Équilibre"],
    "Asymétrie d’information",
    "Le vertige est une illusion de mouvement (le plus souvent rotatoire) traduisant une atteinte du système vestibulaire, périphérique ou central.",
    CFORL, saisie=unique("+Atteinte du système vestibulaire", "Hypotension", "Anxiété", "Hypoglycémie chez le diabétique sous insuline")))
C(Carte("vert-w-ddx-instab", "103-03", "maladies", "Faux vertiges", "single", 6,
    "Sujet âgé, instabilité à la marche sans rotation, polymédiqué : vertige vrai ?",
    ["Non, faux vertige"],
    ["Rotation", "Instabilité", "Médicaments"],
    "Diagnostic différentiel",
    "Les faux vertiges (instabilité, flou, malaise, lipothymie) sont fréquents chez le sujet âgé : hypotension orthostatique, médicaments, troubles sensoriels, anxiété.",
    CFORL, saisie=unique("+Non, faux vertige", "Oui, VPPB", "Oui, Ménière", "Non, crise d’angoisse")))
C(Carte("vert-w-interro-duree", "103-04", "signes", "Interrogatoire du vertige", "single", 6,
    "Élément d’interrogatoire le plus discriminant devant un vertige ?",
    ["Durée des crises"],
    ["Secondes", "Heures", "Jours"],
    "Chronologie",
    "L’interrogatoire précise la durée, le caractère unique ou récurrent, le facteur déclenchant (position), les signes auditifs et neurologiques associés.",
    CFORL, saisie=unique("+Durée des crises", "Couleur des vomissements", "Heure du repas", "Antécédents de fracture du poignet")))
C(Carte("vert-w-interro-migr", "103-04", "etiologies", "Interrogatoire du vertige", "single", 6,
    "Femme jeune, vertiges récurrents de quelques heures avec photophobie et céphalées : cause ?",
    ["Migraine vestibulaire"],
    ["Céphalée", "Photophobie", "Antécédent"],
    "Cause fréquente",
    "La migraine vestibulaire associe des vertiges récurrents (minutes à heures) à des signes migraineux ; elle est fréquente chez la femme jeune.",
    CFORL, saisie=unique("+Migraine vestibulaire", "Maladie de Ménière", "Névrite vestibulaire", "Neurinome de l’acoustique")))
C(Carte("vert-w-sv-harmon", "103-05", "signes", "Syndrome vestibulaire", "single", 6,
    "Syndrome vestibulaire périphérique : sens de la déviation des index ?",
    ["Côté atteint"],
    ["Romberg", "Composante lente", "Harmonieux"],
    "Syndrome harmonieux",
    "Syndrome vestibulaire périphérique harmonieux : déviations (index, Romberg) du côté atteint, dans le sens de la composante lente du nystagmus, qui bat du côté sain.",
    CFORL, saisie=unique("+Côté atteint", "Côté sain", "Vers le haut", "Pas de déviation chez la plupart des patients")))
C(Carte("vert-w-sv-central", "103-05", "signes", "Syndrome vestibulaire central", "single", 6,
    "Nystagmus évocateur d’une atteinte centrale ?",
    ["Vertical pur"],
    ["Direction", "Fixation", "Tronc cérébral"],
    "Non inhibé",
    "Un nystagmus vertical pur, multidirectionnel ou non inhibé par la fixation évoque une atteinte centrale ; le nystagmus périphérique est horizonto-rotatoire, unidirectionnel, inhibé par la fixation.",
    CFORL, saisie=unique("+Vertical pur", "Horizonto-rotatoire", "Inhibé par la fixation", "Unidirectionnel battant du côté sain")))
C(Carte("vert-w-vppb-canal", "103-06", "maladies", "VPPB", "single", 6,
    "Canal semi-circulaire le plus souvent atteint dans le VPPB ?",
    ["Postérieur"],
    ["Otolithes", "Débris", "Dix-Hallpike"],
    "Canal déclive",
    "Le VPPB est dû à des débris otolithiques, le plus souvent dans le canal semi-circulaire postérieur ; diagnostic par la manœuvre de Dix-Hallpike, traitement par manœuvre libératoire (Semont, Epley).",
    HAS, saisie=unique("+Postérieur", "Antérieur", "Latéral", "Cochléaire")))
C(Carte("vert-w-vppb-vf", "103-06", "signes", "VPPB", "truefalse", 6,
    "Vertige positionnel paroxystique bénin : vrai ou faux ?",
    ["Vertige bref déclenché par la position"],
    ["Secondes", "Lit", "Tête"],
    "Paroxysme",
    "VPPB : vertiges rotatoires de quelques secondes déclenchés par les changements de position de la tête, sans signe auditif ni neurologique ; examen normal hors manœuvre.",
    HAS, saisie=vrai_faux("V Les crises durent quelques secondes | Les crises durent plusieurs heures",
                          "V L’audition est normale | Une surdité accompagne chaque crise",
                          "V La manœuvre de Dix-Hallpike le reproduit | La manœuvre de Dix-Hallpike est contre-indiquée")))
C(Carte("vert-w-nevrite-ttt", "103-08", "medicaments", "Névrite vestibulaire", "single", 6,
    "Névrite vestibulaire : traitement favorisant la compensation ?",
    ["Rééducation vestibulaire précoce"],
    ["Mobilisation", "Compensation centrale", "Kinésithérapie"],
    "Récupération",
    "Dans la névrite vestibulaire : traitement symptomatique court (antiémétique, antivertigineux), puis mobilisation et rééducation vestibulaire précoces ; les sédatifs prolongés retardent la compensation.",
    CFORL, saisie=unique("+Rééducation vestibulaire précoce", "Alitement prolongé", "Benzodiazépines au long cours", "Chirurgie de neurotomie vestibulaire")))
C(Carte("vert-w-tt-duree", "103-13", "medicaments", "Traitement de la crise vertigineuse", "single", 6,
    "Antivertigineux sédatifs : durée de prescription recommandée ?",
    ["Quelques jours"],
    ["Compensation", "Retard", "Courte"],
    "Limiter la durée",
    "Les antivertigineux et antiémétiques sont prescrits quelques jours au plus ; prolongés, ils retardent la compensation vestibulaire.",
    CFORL, saisie=unique("+Quelques jours", "Plusieurs mois", "À vie", "Jusqu’à disparition complète de l’instabilité")))
C(Carte("vert-w-semont", "103-14", "prises-en-charge", "Manœuvre libératoire", "single", 6,
    "VPPB du canal postérieur : nom d’une manœuvre libératoire ?",
    ["Semont"],
    ["Bascule", "Repositionnement", "Otolithes"],
    "Repositionnement",
    "Les manœuvres de Semont ou d’Epley repositionnent les débris otolithiques ; efficaces dans la grande majorité des cas, elles peuvent être répétées.",
    HAS, saisie=unique("+Semont", "Valsalva", "Lasègue", "Manœuvre de Heimlich chez l’adulte")))
C(Carte("vert-w-img-vppb", "103-12", "imagerie", "Imagerie du vertige", "single", 6,
    "VPPB typique avec examen neurologique normal : imagerie ?",
    ["Pas d’imagerie"],
    ["Clinique", "Typique", "Manœuvre"],
    "Diagnostic clinique",
    "Un VPPB typique ne justifie pas d’imagerie. L’IRM est indiquée devant des signes centraux, une surdité asymétrique ou une forme atypique ou résistante.",
    HAS, saisie=unique("+Pas d’imagerie", "Scanner cérébral", "IRM en urgence", "Scanner des rochers avec reconstruction")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("vert-z-et1", "103-07", "etiologies", "Vertige post-traumatique", "multi", 5,
    "Vertige après traumatisme crânien : causes à évoquer ?",
    ["VPPB post-traumatique", "Fracture du rocher", "Commotion labyrinthique"],
    ["Position", "Os temporal", "Oreille interne"],
    "Traumatisme",
    "Après un traumatisme crânien : VPPB post-traumatique (vertiges brefs positionnels), fracture du rocher (vertige prolongé, surdité, paralysie faciale possible), commotion labyrinthique.",
    CFORL, saisie=multiple("+VPPB post-traumatique", "+Fracture du rocher", "+Commotion labyrinthique", "Maladie de Ménière", "Presbyacousie")))
C(Carte("vert-z-et2", "103-07", "etiologies", "Durée des vertiges", "match", 5,
    "Associez la durée du vertige à l’étiologie typique.",
    ["Secondes, au changement de position : VPPB", "Quelques heures avec surdité : Ménière", "Plusieurs jours, isolé : névrite vestibulaire"],
    ["Bref", "Crises", "Prolongé"],
    "Durée",
    "Orientation par la durée : vertiges brefs déclenchés par les changements de position (VPPB), crises de quelques heures avec surdité et acouphènes (Ménière), grand vertige rotatoire prolongé isolé de plusieurs jours (névrite vestibulaire, AVC à éliminer).",
    CFORL, saisie=appariement(("Quelques secondes, en se tournant", "VPPB"), ("Quelques heures, surdité fluctuante", "Maladie de Ménière"), ("Plusieurs jours, sans surdité", "Névrite vestibulaire"))))
C(Carte("vert-z-up1", "103-08", "etiologies", "Vertige prolongé : AVC", "single", 5,
    "Grand vertige prolongé : test clinique au lit pour distinguer névrite et AVC ?",
    ["HINTS"],
    ["Tête", "Nystagmus", "Skew"],
    "Différentiel",
    "Le protocole HINTS (impulsion céphalique, nystagmus, skew deviation) distingue au lit une névrite vestibulaire d’un AVC de la fosse postérieure ; un test d’impulsion céphalique normal devant un grand vertige est inquiétant.",
    HINTS, saisie=unique("+HINTS", "Manœuvre de Dix-Hallpike", "Test de Romberg isolé", "Épreuve de Weber")))
C(Carte("vert-z-up2", "103-08", "prises-en-charge", "Névrite vestibulaire", "truefalse", 5,
    "Névrite vestibulaire : vrai ou faux ?",
    ["Vrai"],
    ["Compensation", "Mobilisation", "Durée"],
    "Traitement",
    "La névrite vestibulaire donne un syndrome vestibulaire périphérique durant plusieurs jours ; traitement symptomatique court puis mobilisation et rééducation vestibulaire précoce ; les sédatifs prolongés retardent la compensation.",
    CFORL, saisie=vrai_faux("V Les sédatifs prolongés retardent la compensation | Les sédatifs prolongés accélèrent la compensation",
                            "V La mobilisation précoce est conseillée | L’alitement de plusieurs semaines est conseillé",
                            "V Le vertige dure plusieurs jours | Le vertige dure quelques secondes")))
C(Carte("vert-z-ot1", "103-10", "imagerie", "Surdité unilatérale", "single", 5,
    "IRM pour surdité de perception unilatérale : diagnostic recherché ?",
    ["Schwannome vestibulaire"],
    ["Angle pontocérébelleux", "Nerf VIII", "Tumeur bénigne"],
    "Cible de l’imagerie",
    "Une surdité de perception unilatérale ou asymétrique impose une IRM des conduits auditifs internes et des angles pontocérébelleux à la recherche d’un neurinome de l’acoustique (schwannome vestibulaire).",
    HAS, saisie=unique("+Schwannome vestibulaire", "Otospongiose bilatérale", "Maladie de Ménière", "Presbyacousie débutante")))
C(Carte("vert-z-ot2", "103-10", "maladies", "Ménière", "truefalse", 5,
    "Maladie de Ménière : vrai ou faux ?",
    ["Vrai"],
    ["Endolymphe", "Oreille pleine", "Évolution"],
    "Clinique",
    "La maladie de Ménière (hydrops endolymphatique) associe crises de vertige de quelques heures, surdité fluctuante, acouphènes et plénitude d’oreille ; la surdité devient progressive au fil des crises.",
    CFORL, saisie=vrai_faux("V Elle est due à un hydrops endolymphatique | Elle est due à une otite moyenne",
                            "V Les crises durent quelques heures | Les crises durent quelques secondes",
                            "V La surdité s’aggrave au fil des crises | La surdité disparaît au fil des crises")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("vert-s-sv1", "103-05", "signes", "Fixation oculaire", "single", 6,
    "Nystagmus non inhibé par la fixation oculaire : orientation ?",
    ["Atteinte centrale"],
    ["Regard", "Lunettes de Frenzel", "Cervelet"],
    "Orientation",
    "Syndrome vestibulaire périphérique : harmonieux, nystagmus horizontorotatoire unidirectionnel inhibé par la fixation ; central : dysharmonieux, nystagmus vertical pur ou multidirectionnel, non inhibé par la fixation, signes neurologiques.",
    CFORL, saisie=unique("+Atteinte centrale", "Névrite vestibulaire", "VPPB", "Maladie de Ménière")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("vert-q-avc1", "103-11", "imagerie", "IRM précoce", "single", 6,
    "Syndrome vestibulaire aigu, HINTS central, IRM à 6 h normale : conclusion ?",
    ["AVC non éliminé"],
    ["Faux négatif", "Diffusion", "Précoce"],
    "Interprétation",
    "Devant un syndrome vestibulaire aigu, le HINTS (head impulse normal, nystagmus changeant de sens, skew deviation) oriente vers un AVC vertébrobasilaire ; une IRM très précoce peut être faussement normale : la répéter si la suspicion persiste.",
    HINTS, saisie=unique("+AVC non éliminé", "Névrite vestibulaire confirmée", "Vertige positionnel certain", "Origine psychogène")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("vert-j-def1", "103-02", "signes", "Faux vertige", "single", 4,
    "Flou visuel et sensation de tête vide sans rotation : terme ?",
    ["Faux vertige"],
    ["Illusion", "Rotation absente", "Malaise"],
    "Définition",
    "Le vertige est une illusion de mouvement (rotatoire, linéaire) de l’environnement ou de soi, traduisant une atteinte du système vestibulaire ; à distinguer des faux vertiges (flou visuel, lipothymie, instabilité, tête vide).",
    CFORL, saisie=unique("+Faux vertige", "Vertige vrai", "Nystagmus", "Ataxie cérébelleuse")))
C(Carte("vert-j-dd1", "103-03", "signes", "Vertige : examen", "multi", 5,
    "Vertige : éléments de l’examen clinique ?",
    ["Recherche d’un nystagmus", "Otoscopie", "Examen neurologique"],
    ["Vestibule", "Oreille", "Centre"],
    "Examen",
    "Examen d’un vertige : recherche d’un nystagmus (spontané, positionnel), épreuves vestibulaires (head impulse test), otoscopie, examen neurologique, pression artérielle couché-debout ; diagnostics différentiels : hypotension orthostatique, troubles de la marche, causes cardiaques.",
    HAS, saisie=multiple("+Recherche d’un nystagmus", "+Otoscopie", "+Examen neurologique", "Toucher rectal", "Palpation thyroïdienne")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("vert-e-epl1", "103-14", "prises-en-charge", "VPPB : nombre de séances", "single", 4,
    "VPPB du canal postérieur : séances de manœuvre libératoire habituellement nécessaires ?",
    ["Une à deux"],
    ["Epley", "Otolithes", "Récidive"],
    "Nombre",
    "Les manœuvres libératoires de Semont ou d’Epley repositionnent les débris otolithiques ; elles sont efficaces en une à deux séances dans la grande majorité des cas.",
    CFORL, saisie=unique("+Une à deux", "Cinq à dix", "Une par semaine pendant un an", "Une par mois")))
C(Carte("vert-e-coch1", "103-04", "signes", "Vertige et signes cochléaires", "single", 4,
    "Vertige rotatoire avec acouphènes et hypoacousie : élément d’orientation ?",
    ["Signes cochléaires"],
    ["Ménière", "Labyrinthite", "Audition"],
    "Élément",
    "Interrogatoire du vertige : durée, facteur déclenchant, récurrence, signes cochléaires (hypoacousie, acouphènes, plénitude : Ménière, labyrinthite), céphalées (migraine vestibulaire, fréquente chez la femme jeune), signes neurologiques.",
    CFORL, saisie=unique("+Signes cochléaires", "Signes neurologiques", "Signes digestifs", "Signes cutanés")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("vert-d-rec1", "103-09", "etiologies", "Migraine vestibulaire", "single", 4,
    "Vertiges récurrents de plusieurs heures chez une migraineuse, audition normale ?",
    ["Migraine vestibulaire"],
    ["Céphalées", "Photophobie"],
    "Terrain",
    "Vertiges récurrents prolongés : maladie de Ménière (crises de 20 min à quelques heures, surdité de perception fluctuante des graves, acouphènes, plénitude d’oreille), migraine vestibulaire, AIT vertébrobasilaires, fistule périlymphatique.",
    CFORL, saisie=unique("+Migraine vestibulaire", "Maladie de Ménière", "Névrite vestibulaire", "VPPB")))
C(Carte("vert-d-rec2", "103-09", "signes", "Surdité de Ménière", "single", 5,
    "Maladie de Ménière : type de surdité ?",
    ["Perception, graves, fluctuante"],
    ["Audiogramme", "Hydrops"],
    "Audiogramme",
    "Ménière : surdité de perception fluctuante prédominant sur les graves, acouphènes, plénitude d’oreille, crises de vertige de 20 min à quelques heures (hydrops endolymphatique).",
    CFORL, saisie=unique("+Perception, graves, fluctuante", "Transmission bilatérale", "Perception des aigus, stable", "Mixte d’emblée profonde")))
C(Carte("vert-d-tt1", "103-13", "medicaments", "Durée des antivertigineux", "single", 4,
    "Grand vertige : durée maximale des sédatifs vestibulaires ?",
    ["≤ 3 jours"],
    ["Compensation", "Rééducation"],
    "Court",
    "Crise vertigineuse : antiémétique, antivertigineux (acétylleucine) et anxiolytiques sur une courte durée (≤ 3 jours) pour ne pas retarder la compensation centrale ; mobilisation et rééducation vestibulaire précoces.",
    CFORL, saisie=unique("+≤ 3 jours", "2 semaines", "3 mois", "6 mois")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("vert-m-nys1", "103-15", "signes", "Nystagmus vestibulaire périphérique", "multiple", 5,
    "Nystagmus vestibulaire périphérique : caractères ?",
    ["Horizonto-rotatoire", "Bat vers le côté sain", "Inhibé par la fixation", "Unidirectionnel"],
    ["Frenzel", "Déficit"],
    "Caractères",
    "Nystagmus périphérique (névrite) : horizonto-rotatoire, battant vers le côté sain, unidirectionnel, inhibé par la fixation, donc mieux vu sous lunettes de Frenzel ou en vidéonystagmoscopie. Un nystagmus vertical pur ou changeant de sens oriente vers une cause centrale.",
    CFORL, saisie=multiple("+Horizonto-rotatoire", "+Bat vers le côté sain", "+Inhibé par la fixation", "+Unidirectionnel", "Vertical pur", "Change de sens au regard")))
C(Carte("vert-m-nys2", "103-15", "signes", "Lunettes de Frenzel", "single", 5,
    "Lunettes de Frenzel : intérêt ?",
    ["Supprimer la fixation"],
    ["Loupe", "Nystagmus"],
    "Intérêt",
    "Les lunettes de Frenzel suppriment la fixation oculaire (verres grossissants), révélant le nystagmus périphérique inhibé par la fixation.",
    CFORL, saisie=unique("+Supprimer la fixation", "Mesurer l’acuité", "Corriger la myopie", "Protéger de la lumière")))
C(Carte("vert-m-img1", "103-12", "imagerie", "Imagerie d’un vertige", "multiple", 5,
    "Vertige : indications d’IRM ?",
    ["Syndrome central", "HINTS central", "Forme atypique", "Surdité unilatérale"],
    ["AVC", "Cérébelleux"],
    "Indications",
    "IRM (diffusion, fosse postérieure) si syndrome central, examen HINTS en faveur d’une cause centrale, forme atypique ou résistante, surdité unilatérale ou acouphène (neurinome) ; pas d’imagerie dans le VPPB typique ni la névrite typique.",
    HINTS, saisie=multiple("+Syndrome central", "+HINTS central", "+Forme atypique", "+Surdité unilatérale", "VPPB typique", "Névrite typique")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("vert-t-mec1", "103-01", "mecanismes", "Syndrome vestibulaire aigu", "truefalse", 4,
    "Déficit vestibulaire périphérique droit : vrai ou faux ?",
    ["Évaluer"],
    ["Harmonieux", "Compensation"],
    "Physiopathologie",
    "Asymétrie du tonus vestibulaire : nystagmus battant vers le côté sain, déviations posturales (Romberg, index) vers le côté lésé (syndrome harmonieux) ; le cerveau compense en quelques semaines.",
    CFORL, saisie=vrai_faux("V Nystagmus battant vers la gauche | Nystagmus battant vers la droite", "V Chute vers la droite | Chute vers la gauche", "V Compensation en quelques semaines | Compensation en quelques heures")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("vert-p-def1", "103-02", "signes", "Vertige ou pseudo-vertige", "multiple", 3,
    "Ne correspondent PAS à un vertige vrai ?",
    ["Lipothymie", "Tête vide", "Flou visuel"],
    ["Équilibre", "Définition"],
    "Définition",
    "Le vertige est une illusion de mouvement de l’environnement ou de soi, le plus souvent rotatoire. Lipothymie, sensation de tête vide, flou visuel, instabilité sont des pseudo-vertiges.",
    CFORL, saisie=multiple("+Lipothymie", "+Tête vide", "+Flou visuel", "Rotation des objets autour de soi", "Nystagmus")))
C(Carte("vert-p-dia1", "103-03", "signes", "Examen d’un vertige", "multiple", 4,
    "Vertige : examens cliniques utiles ?",
    ["Head impulse test", "Pression artérielle couché-debout", "Recherche d’un nystagmus"],
    ["Équilibre", "Examen"],
    "Examen",
    "Recherche d’un nystagmus, head impulse test (HINTS), pression artérielle couché-debout ; diagnostics différentiels fréquents chez le sujet âgé : hypotension orthostatique, troubles visuels et sensoriels, troubles de la marche.",
    HINTS, saisie=multiple("+Head impulse test", "+Pression artérielle couché-debout", "+Recherche d’un nystagmus", "Réflexe cutané plantaire isolé", "Palpation thyroïdienne")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("vert-r2-epl1", "103-14", "prises-en-charge", "Manœuvres du VPPB", "truefalse", 2,
    "Vertige positionnel paroxystique bénin : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oreille", "Otolithes"],
    "Manœuvres",
    "Diagnostic par la manœuvre de Dix-Hallpike (nystagmus géotropique rotatoire). Les manœuvres libératoires de Sémont ou d’Epley repositionnent les débris otolithiques ; elles sont efficaces en une à deux séances dans la grande majorité des cas et peuvent être répétées ; les médicaments sont inutiles.",
    CFORL, saisie=vrai_faux("V Manœuvre libératoire efficace | Manœuvre libératoire inefficace", "V Médicaments inutiles | Bétahistine indispensable", "V Manœuvres répétables | Manœuvre unique possible")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("vert-u2-men1", "103-09", "maladies", "Maladie de Ménière", "multiple", 3,
    "Maladie de Ménière : éléments de la crise typique ?",
    ["Vertige de 20 minutes à quelques heures", "Acouphènes", "Plénitude d’oreille", "Surdité de perception fluctuante"],
    ["Hydrops", "Récurrent"],
    "Triade",
    "Vertiges récurrents prolongés : la maladie de Ménière associe crises de vertige de 20 min à quelques heures, surdité de perception fluctuante, acouphènes et plénitude d’oreille. Autres causes : migraine vestibulaire, fistule périlymphatique. Le VPPB donne des vertiges de quelques secondes déclenchés par la position.",
    CFORL, saisie=multiple("+Vertige de 20 minutes à quelques heures", "+Acouphènes", "+Plénitude d’oreille", "+Surdité de perception fluctuante", "Vertige de quelques secondes aux changements de position", "Vertige de plusieurs jours continu sans signe auditif")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("vert-x2-mec1", "103-01", "mecanismes", "Syndrome vestibulaire harmonieux", "truefalse", 2,
    "Syndrome vestibulaire périphérique aigu : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vertige", "Oreille interne"],
    "Harmonie",
    "Atteinte vestibulaire périphérique unilatérale : asymétrie du tonus des noyaux vestibulaires ; nystagmus battant du côté sain, déviations posturales (index, Romberg) vers le côté lésé : syndrome harmonieux. Un syndrome dysharmonieux évoque une atteinte centrale.",
    CFORL, saisie=vrai_faux("V Déviations vers le côté lésé | Déviations vers le côté sain", "V Nystagmus battant du côté sain | Nystagmus battant du côté lésé", "V Dysharmonieux : évoque une cause centrale | Dysharmonieux : évoque une cause périphérique")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("vert-z2-ps1", "103-02", "signes", "Pseudo-vertiges", "multiple", 2,
    "Plaintes correspondant à des pseudo-vertiges ?",
    ["Tête vide", "Instabilité à la marche", "Lipothymie"],
    ["Équilibre", "Vestibule"],
    "Faux vertige",
    "Le vertige vrai est une illusion de mouvement, le plus souvent rotatoire, liée à une atteinte vestibulaire. Les sensations de tête vide, de flou visuel, d’instabilité, de malaise ou de lipothymie sont des pseudo-vertiges.",
    CFORL, saisie=multiple("+Tête vide", "+Instabilité à la marche", "+Lipothymie", "Rotation de la pièce avec nystagmus", "Nystagmus horizontal battant d’un côté")))
C(Carte("vert-z2-dd1", "103-03", "etiologies", "Pseudo-vertiges du sujet âgé", "multiple", 2,
    "Sujet âgé « vertigineux » sans rotation : causes fréquentes ?",
    ["Hypotension orthostatique", "Neuropathie périphérique", "Troubles visuels"],
    ["Équilibre", "Âge"],
    "Différentiels",
    "Diagnostics différentiels fréquents chez le sujet âgé : hypotension orthostatique, causes cardiaques (troubles du rythme), médicaments, troubles visuels, troubles sensoriels (neuropathie), troubles de la marche, anxiété. Examen : nystagmus, Head impulse test, épreuves vestibulaires.",
    HAS, saisie=multiple("+Hypotension orthostatique", "+Neuropathie périphérique", "+Troubles visuels", "Névrite vestibulaire", "Hypertension intracrânienne")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("vert-b3-dh1", "103-14", "signes", "Manœuvre de Dix-Hallpike", "unique", 2,
    "VPPB du canal postérieur : nystagmus à la manœuvre de Dix-Hallpike ?",
    ["Géotropique rotatoire"],
    ["Vertige", "Position"],
    "Nystagmus",
    "VPPB du canal postérieur : diagnostic par la manœuvre de Dix-Hallpike (nystagmus géotropique rotatoire, bref, retardé, épuisable) ; les manœuvres libératoires de Semont ou d’Epley repositionnent les débris otolithiques ; elles sont efficaces en une à deux séances dans la grande majorité des cas et elles peuvent être répétées.",
    CFORL, saisie=unique("+Géotropique rotatoire", "Vertical inférieur permanent", "Horizontal non épuisable", "Pendulaire congénital")))
C(Carte("vert-b3-hints1", "103-08", "signes", "HINTS : test d’impulsion", "truefalse", 3,
    "Grand vertige prolongé, test HINTS : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vertige", "Cervelet"],
    "HINTS",
    "La névrite vestibulaire donne un syndrome vestibulaire périphérique durant plusieurs jours, sans surdité ni signe neurologique ; traitement symptomatique court et rééducation vestibulaire. Le HINTS (impulsion céphalique, nystagmus, skew deviation) distingue au lit une névrite vestibulaire d’un AVC de la fosse postérieure : un test d’impulsion céphalique normal devant un grand vertige est inquiétant.",
    HINTS, saisie=vrai_faux("V Impulsion céphalique normale : inquiétant | Impulsion céphalique normale : rassurant", "V Skew deviation : central | Skew deviation : périphérique", "V Rééducation vestibulaire | Repos strict prolongé")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("vert-c3-trau1", "103-07", "etiologies", "Vertige et rocher", "unique", 3,
    "Vertige après traumatisme crânien avec surdité et paralysie faciale : diagnostic ?",
    ["Fracture du rocher"],
    ["Vertige", "Traumatisme"],
    "Crâne",
    "Vertige : la durée oriente (secondes : VPPB ; heures : Ménière ; jours : névrite vestibulaire, AVC) ; signes auditifs associés (cause otologique) ; HINTS central ; post-traumatique : VPPB, commotion labyrinthique, fracture du rocher (surdité, paralysie faciale possible, otorragie), fistule périlymphatique.",
    CFORL, saisie=unique("+Fracture du rocher", "Névrite vestibulaire", "Maladie de Ménière", "Migraine vestibulaire")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("vert-d3-men1", "103-09", "maladies", "Vertiges récurrents prolongés", "match", 2,
    "Vertiges récurrents et diagnostic : appariez.",
    ["Appariement"],
    ["Vertige", "Durée"],
    "Durée",
    "Vertiges récurrents prolongés : maladie de Ménière (crises de 20 minutes à quelques heures avec surdité fluctuante, acouphènes, plénitude), migraine vestibulaire (audition normale, migraine), fistule périlymphatique ; le VPPB donne des vertiges de quelques secondes déclenchés par la position.",
    CFORL, saisie=appariement(("Quelques secondes, changement de position", "VPPB"), ("Heures, surdité fluctuante", "Maladie de Ménière"), ("Heures, audition normale, céphalées", "Migraine vestibulaire"))))
C(Carte("vert-d3-sed1", "103-13", "medicaments", "Vertige : sédatifs", "unique", 2,
    "Grand vertige : pourquoi limiter les sédatifs vestibulaires ?",
    ["Ils retardent la compensation centrale"],
    ["Vertige", "Médicament"],
    "Raison",
    "Traitement symptomatique d’un grand vertige : antiémétiques, antivertigineux (acétylleucine), anxiolytiques sur une courte durée (≤ 3 jours) ; prolonger les sédatifs vestibulaires retarde la compensation centrale ; rééducation vestibulaire précoce.",
    CFORL, saisie=unique("+Ils retardent la compensation centrale", "Ils sont hépatotoxiques", "Ils provoquent une surdité", "Ils aggravent durablement le nystagmus spontané")))
C(Carte("vert-d3-nys1", "103-15", "signes", "Nystagmus central", "multiple", 2,
    "Nystagmus : caractères évoquant une origine centrale ?",
    ["Vertical pur", "Changeant de sens selon le regard", "Non inhibé par la fixation"],
    ["Œil", "Vertige"],
    "Central",
    "Nystagmus vestibulaire périphérique : horizonto-rotatoire, unidirectionnel, à ressort, inhibé par la fixation, mieux vu sous lunettes de Frenzel (verres grossissants, suppression de la fixation) ou en vidéonystagmoscopie ; un nystagmus vertical pur, multidirectionnel ou changeant de sens oriente vers une cause centrale, non inhibé par la fixation.",
    CFORL, saisie=multiple("+Vertical pur", "+Changeant de sens selon le regard", "+Non inhibé par la fixation", "Horizonto-rotatoire unidirectionnel", "Inhibé par la fixation")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("vert-g3-avc1", "103-11", "signes", "Vertige central : signes", "multiple", 2,
    "Vertige aigu : signes en faveur d’une origine centrale ?",
    ["Nystagmus vertical", "Skew deviation", "Head impulse test normal"],
    ["Vertige", "AVC"],
    "Central",
    "Vertige aigu : signes centraux : nystagmus vertical ou multidirectionnel changeant de sens, head impulse test normal, skew deviation (HINTS), syndrome cérébelleux, impossibilité de tenir debout, déficit neurologique, céphalée-cervicalgie (dissection vertébrale) ; IRM avec diffusion (peut être faussement normale précocement).",
    HINTS, saisie=multiple("+Nystagmus vertical", "+Skew deviation", "+Head impulse test normal", "Nystagmus horizonto-rotatoire unidirectionnel", "Nystagmus inhibé par la fixation")))
C(Carte("vert-g3-lip1", "103-02", "signes", "Vertige ou lipothymie", "match", 2,
    "Plainte et terme sémiologique : appariez.",
    ["Appariement"],
    ["Malaise", "Sémiologie"],
    "Termes",
    "Vertige vrai : illusion de mouvement (rotatoire, linéaire) d’origine vestibulaire ; lipothymie : sensation de malaise avec impression de perte de connaissance imminente, sans perte réelle ; instabilité : trouble de l’équilibre sans illusion de mouvement ; syncope : perte de connaissance brève.",
    CFORL, saisie=appariement(("Pièce qui tourne", "Vertige"), ("Voile noir sans chute", "Lipothymie"), ("Démarche ébrieuse sans rotation", "Instabilité"), ("Perte de connaissance brève", "Syncope"))))
C(Carte("vert-g3-vppb1", "103-14", "signes", "VPPB : caractéristiques", "multiple", 2,
    "VPPB : caractéristiques des vertiges ?",
    ["Durée inférieure à 1 minute", "Déclenchés par la position", "Sans signe auditif"],
    ["Vertige", "Oreille interne"],
    "Caractéristiques",
    "Vertige positionnel paroxystique bénin : vertiges rotatoires brefs (< 1 min) déclenchés par les changements de position (se coucher, se retourner au lit, lever la tête), sans signe auditif ni neurologique ; manœuvre de Dix-Hallpike diagnostique ; traitement : manœuvre libératoire (Semont, Epley).",
    HAS, saisie=multiple("+Durée inférieure à 1 minute", "+Déclenchés par la position", "+Sans signe auditif", "Hypoacousie fluctuante associée", "Vertige de plusieurs jours")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("vert-h3-et1", "103-07", "maladies", "Vertiges : orientation", "match", 2,
    "Associer chaque vertige à sa cause",
    ["Appariement"],
    ["Oreille", "Vertige"],
    "Étiologies",
    "La durée oriente : vertiges brefs déclenchés par les changements de position = VPPB ; grand vertige rotatoire prolongé isolé de plusieurs jours = névrite vestibulaire ; crises de quelques heures avec signes auditifs = maladie de Ménière ; vertige avec paralysie faciale possible = zona auriculaire ; HINTS central = AVC.",
    CFORL, saisie=appariement(("Vertiges brefs positionnels", "VPPB"), ("Grand vertige isolé de plusieurs jours", "Névrite vestibulaire"), ("Crises de quelques heures avec acouphènes", "Maladie de Ménière"), ("HINTS central", "AVC de fosse postérieure"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("vert-i3-sym1", "103-13", "medicaments", "Crise vertigineuse : traitement symptomatique", "truefalse", 2,
    "Traitement symptomatique d’un vertige aigu : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oreille", "Vertige"],
    "Symptomatique",
    "Crise vertigineuse : antivertigineux (acétylleucine), antiémétiques et anxiolytiques sur une courte durée, prescrits quelques jours au plus (≤ 3 jours) car ils retardent la compensation vestibulaire ; rééducation vestibulaire précoce.",
    CFORL, saisie=vrai_faux("V Prescription de 3 jours au plus | Prescription de 3 mois au moins", "V Retardent la compensation vestibulaire | Accélèrent la compensation vestibulaire", "F Repos prolongé au lit | Rééducation vestibulaire précoce")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("vert-j3-rec1", "103-09", "etiologies", "Vertiges récurrents : durée", "match", 2,
    "Associer chaque vertige récurrent à sa durée typique",
    ["Appariement"],
    ["Oreille", "Équilibre"],
    "Durée",
    "Le VPPB donne des vertiges de quelques secondes déclenchés par la position ; vertiges récurrents prolongés (minutes à heures) : maladie de Ménière (hydrops endolymphatique, acouphènes, surdité fluctuante), migraine vestibulaire, fistule périlymphatique ; névrite vestibulaire : vertige unique de plusieurs jours.",
    CFORL, saisie=appariement(("VPPB", "Quelques secondes"), ("Maladie de Ménière", "Quelques heures"), ("Névrite vestibulaire", "Plusieurs jours"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("vert-m3-avc1", "103-11", "imagerie", "Syndrome vestibulaire aigu : AVC", "truefalse", 2,
    "Syndrome vestibulaire aigu et AVC vertébrobasilaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vertige", "AVC"],
    "Fosse postérieure",
    "Devant un syndrome vestibulaire aigu, des signes neurologiques (troubles de déglutition, diplopie, syndrome cérébelleux, impossibilité de tenir debout) ou un test HINTS évocateur (head impulse normal, nystagmus changeant de sens, skew deviation) font évoquer un AVC de la fosse postérieure jusqu’à preuve du contraire ; l’IRM avec séquence de diffusion est l’examen de choix, mais une IRM très précoce peut être faussement normale : la répéter si la suspicion persiste ; le scanner est peu sensible.",
    HINTS, saisie=vrai_faux("V IRM précoce faussement normale possible | IRM précoce élimine le diagnostic", "V Impossibilité de tenir debout : alarme | Impossibilité de tenir debout : typique de névrite", "F Scanner très sensible en fosse postérieure | Scanner peu sensible en fosse postérieure")))
C(Carte("vert-m3-vppb1", "103-14", "prises-en-charge", "VPPB : manœuvres", "match", 2,
    "Associer chaque élément du VPPB à sa description",
    ["Appariement"],
    ["Vertige", "Position"],
    "Manœuvres",
    "Vertige positionnel paroxystique bénin du canal postérieur : vertiges rotatoires brefs (< 1 min) déclenchés par les changements de position ; diagnostic par la manœuvre de Dix-Hallpike (nystagmus géotropique rotatoire, après une latence, épuisable) ; traitement par manœuvres libératoires de Sémont ou d’Epley qui repositionnent les débris otolithiques ; elles sont efficaces en une à deux séances dans la grande majorité des cas et peuvent être répétées.",
    CFORL, saisie=appariement(("Dix-Hallpike", "Manœuvre diagnostique"), ("Sémont ou Epley", "Manœuvre libératoire"), ("Nystagmus", "Géotropique rotatoire"), ("Durée du vertige", "Moins d’une minute"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("vert-n3-sym1", "103-13", "medicaments", "Crise vertigineuse : traitement", "truefalse", 2,
    "Traitement symptomatique de la crise vertigineuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vertige", "Symptômes"],
    "Symptomatique",
    "Traitement symptomatique de la crise vertigineuse : antivertigineux (acétylleucine), antiémétiques et anxiolytiques sur une courte durée, prescrits quelques jours au plus ; repos bref puis lever et rééducation vestibulaire précoce, car les sédatifs prolongés retardent la compensation centrale.",
    CFORL, saisie=vrai_faux("V Antiémétiques quelques jours | Antiémétiques plusieurs mois", "V Rééducation vestibulaire précoce | Alitement prolongé", "F Sédatifs prolongés favorisent la compensation | Sédatifs prolongés retardent la compensation")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("vert-o3-dur1", "103-13", "medicaments", "Antivertigineux : durée", "unique", 2,
    "Crise vertigineuse : durée recommandée des médicaments symptomatiques ?",
    ["Quelques jours au plus"],
    ["Vertige", "Durée"],
    "Durée",
    "Les antivertigineux, antiémétiques et anxiolytiques sont prescrits quelques jours au plus : prolongés, ils retardent la compensation vestibulaire centrale ; reprise précoce de la mobilité et rééducation vestibulaire.",
    CFORL, saisie=unique("+Quelques jours au plus", "Au moins 3 mois", "Jusqu’à disparition de tout symptôme", "Un an en prévention")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("vert-p3-epl1", "103-14", "mecanismes", "VPPB : mécanisme des manœuvres", "unique", 2,
    "Manœuvre libératoire d’Epley dans un VPPB : comment agit-elle ?",
    ["Elle ramène les débris otolithiques du canal vers l’utricule"],
    ["Oreille interne", "Vertige"],
    "Mécanisme",
    "VPPB du canal postérieur : diagnostic par la manœuvre de Dix-Hallpike (vertige rotatoire bref et nystagmus après latence) ; traitement par manœuvres libératoires (Semont, Epley) qui repositionnent les débris otolithiques du canal semi-circulaire vers l’utricule ; efficaces en une à deux séances dans la grande majorité des cas, elles peuvent être répétées.",
    CFORL, saisie=unique("+Elle ramène les débris otolithiques du canal vers l’utricule", "Elle stimule le nerf vestibulaire par une rotation rapide", "Elle obstrue définitivement le canal semi-circulaire atteint", "Elle rééduque le réflexe vestibulo-oculaire par habituation")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("vert-q3-ace1", "103-13", "medicaments", "Vertige : traitement symptomatique", "unique", 2,
    "Crise vertigineuse : molécule antivertigineuse classique ?",
    ["Acétylleucine"],
    ["Oreille interne", "Symptômes"],
    "Molécule",
    "Traitement symptomatique de la crise vertigineuse : antivertigineux (acétylleucine), antiémétiques, anxiolytiques sur une courte durée ; limiter les sédatifs vestibulaires à quelques jours pour ne pas retarder la compensation centrale ; rééducation vestibulaire précoce.",
    CFORL, saisie=unique("+Acétylleucine", "Halopéridol", "Clopidogrel", "Prednisolone orale")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("vert-r3-hin1", "103-05", "signes", "Test HINTS", "multiple", 2,
    "Vertige aigu continu : composantes du test HINTS ?",
    ["Head impulse test", "Analyse du nystagmus", "Recherche d’une skew deviation"],
    ["Vertige", "Examen"],
    "HINTS",
    "Syndrome vestibulaire aigu : le test HINTS distingue atteinte périphérique et centrale (AVC) ; il comprend le head impulse test (normal = central), l’étude du nystagmus (multidirectionnel ou vertical = central) et le test of skew (skew deviation = central) ; signes neurologiques associés : orientation centrale.",
    HINTS, saisie=multiple("+Head impulse test", "+Analyse du nystagmus", "+Recherche d’une skew deviation", "Manœuvre de Dix-Hallpike", "Épreuve de Romberg")))
C(Carte("vert-r3-epl1", "103-06", "prises-en-charge", "VPPB : traitement", "unique", 2,
    "VPPB du canal postérieur : traitement ?",
    ["Manœuvre libératoire"],
    ["Oreille interne", "Otolithes"],
    "Traitement",
    "Le VPPB, cause la plus fréquente de vertige, est dû à des débris otolithiques dans un canal semi-circulaire (postérieur surtout) ; vertiges rotatoires brefs déclenchés par les changements de position ; diagnostic par la manœuvre de Dix-Hallpike ; traitement par manœuvre libératoire (Sémont ou Epley), sans médicament.",
    CFORL, saisie=unique("+Manœuvre libératoire", "Bétahistine au long cours associée à l’acétylleucine", "Corticothérapie", "Chirurgie")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("vert-s3-men1", "103-10", "signes", "Maladie de Ménière : triade", "multiple", 2,
    "Maladie de Ménière : symptômes de la crise ?",
    ["Vertige rotatoire de quelques heures", "Acouphènes", "Surdité fluctuante"],
    ["Oreille interne", "Audition"],
    "Triade",
    "Vertiges avec atteinte otologique : maladie de Ménière (crises de vertige rotatoire de quelques heures, acouphènes, surdité fluctuante, plénitude d’oreille), labyrinthite ; une surdité de perception unilatérale ou asymétrique impose une IRM des conduits auditifs internes (neurinome de l’acoustique, avec instabilité plus que vertige).",
    CFORL, saisie=multiple("+Vertige rotatoire de quelques heures", "+Acouphènes", "+Surdité fluctuante", "Céphalée pulsatile", "Paralysie faciale")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("vert-t3-dur1", "103-08", "maladies", "Névrite vestibulaire : durée", "unique", 2,
    "Névrite vestibulaire : durée du grand vertige ?",
    ["Plusieurs jours"],
    ["Vertige", "Oreille interne"],
    "Durée",
    "Vertige unique prolongé : la névrite vestibulaire donne un syndrome vestibulaire périphérique durant plusieurs jours, sans surdité ni signe neurologique ; le test HINTS distingue au lit une névrite vestibulaire d’un AVC de la fosse postérieure ; traitement symptomatique court puis rééducation.",
    CFORL, saisie=unique("+Plusieurs jours", "Quelques secondes au changement de position", "Moins d’une heure, par crises", "Plusieurs années sans interruption")))
C(Carte("vert-t3-ter1", "103-04", "signes", "Vertige : terrain à préciser", "multiple", 2,
    "Vertige : éléments du terrain à préciser à l’interrogatoire ?",
    ["Médicaments", "Antécédent de migraine", "Facteurs de risque vasculaire"],
    ["Vertige", "Terrain"],
    "Terrain",
    "Interrogatoire du vertige : mode d’installation, durée, caractère positionnel, facteur déclenchant, signes auditifs (surdité, acouphènes), signes neurologiques, céphalées (migraine vestibulaire : elle est fréquente chez la femme jeune), terrain vasculaire, médicaments (ototoxiques, sédatifs, antihypertenseurs).",
    CFORL, saisie=multiple("+Médicaments", "+Antécédent de migraine", "+Facteurs de risque vasculaire", "Groupe sanguin", "Allergie au pollen")))

# --- questions nouvelles v69 ---
C(Carte("v69-103-01", "103-04", "etiologies", "Bruit déclenchant", "unique", 8,
    "Vertige déclenché par un bruit fort : quelle anomalie de l’oreille ?",
    ["Déhiscence du canal supérieur"],
    ["Phénomène de Tullio", "Entend ses propres bruits"],
    "Os manquant",
    "Un défaut osseux du canal semi-circulaire supérieur crée une troisième fenêtre : vertige au bruit ou à la pression, autophonie. Diagnostic au scanner des rochers.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Déhiscence du canal supérieur", "Bouchon de cérumen", "Otite externe", "Otospongiose")))
C(Carte("v69-103-02", "103-05", "signes", "Saccade de rattrapage", "unique", 6,
    "Test d’impulsion de la tête avec saccade de rattrapage : quelle origine du vertige ?",
    ["Périphérique"],
    ["Réflexe vestibulo-oculaire absent", "Vertige aigu continu"],
    "Névrite probable",
    "Une saccade de correction signe un réflexe vestibulo-oculaire déficient, donc une atteinte du labyrinthe ou du nerf ; un test normal devant un grand vertige aigu fait craindre un AVC.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Périphérique", "Centrale", "Cardiaque", "Psychogène")))
C(Carte("v69-103-03", "103-06", "prises-en-charge", "Replacer les cristaux", "unique", 5,
    "VPPB : quelle manœuvre replace les cristaux ?",
    ["Manœuvre d’Epley"],
    ["Thérapeutique", "Une à deux séances"],
    "Rotations de la tête",
    "La manœuvre d’Epley (ou de Semont) guérit la plupart des VPPB du canal postérieur ; celle de Dix-Hallpike sert au diagnostic.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Manœuvre d’Epley", "Manœuvre de Dix-Hallpike", "Manœuvre de Valsalva", "Manœuvre de Heimlich")))
C(Carte("v69-103-04", "103-06", "mecanismes", "Cristaux égarés", "unique", 4,
    "VPPB : quel mécanisme ?",
    ["Otolithes dans un canal"],
    ["Mouvement de tête", "Quelques secondes"],
    "Débris qui bougent",
    "Des cristaux de l’utricule migrent dans un canal semi-circulaire et stimulent la cupule à chaque changement de position.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Otolithes dans un canal", "Virus du nerf", "Excès d’endolymphe", "Thrombose artérielle")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-103-01", "103-02", "signes", "Vertige", "unique", 4,
    "Sensation de tangage sur un bateau, sans rotation : quel terme ?",
    ["Instabilité"],
    ["Déséquilibre à la marche", "Origine variée"],
    "Sémiologie",
    "L’instabilité est un trouble de l’équilibre sans illusion de mouvement net.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Instabilité", "Vertige rotatoire", "Lipothymie", "Ataxie")))
C(Carte("v70-103-02", "103-03", "complications", "Faux vertige", "unique", 5,
    "Sujet âgé qui se sent tomber en se levant : quel test simple ?",
    ["Orthostatisme"],
    ["Couché puis debout", "Baisse de 20 mmHg"],
    "Exploration",
    "Une chute de 20 mmHg de PAS ou 10 de PAD dans les 3 minutes définit l’hypotension orthostatique.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Orthostatisme", "Dix-Hallpike", "Romberg", "Schellong couché")))
C(Carte("v70-103-03", "103-03", "etiologies", "Faux vertige", "unique", 5,
    "Oscillopsies à la marche après gentamicine : mécanisme ?",
    ["Aréflexie vestibulaire"],
    ["Atteinte bilatérale", "Obscurité mal tolérée"],
    "Étiologie",
    "L’atteinte vestibulaire bilatérale donne instabilité et oscillopsies plutôt qu’un vertige rotatoire.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Aréflexie vestibulaire", "AVC cérébelleux", "VPPB", "Anxiété")))
C(Carte("v70-103-04", "103-04", "signes", "Interrogatoire du vertige", "unique", 5,
    "Sensation d’oreille pleine avant la crise : quelle maladie ?",
    ["Ménière"],
    ["Acouphène grave", "Surdité fluctuante"],
    "Sémiologie",
    "La plénitude de l’oreille précède la crise de Ménière avec acouphènes graves et hypoacousie.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Ménière", "VPPB", "Névrite", "Otite externe")))
C(Carte("v70-103-05", "103-04", "medicaments", "Interrogatoire du vertige", "unique", 5,
    "Vertige et surdité après traitement hospitalier : quelle classe chercher ?",
    ["Aminosides"],
    ["Cisplatine aussi", "Atteinte irréversible"],
    "Repère",
    "Aminosides, cisplatine et furosémide à forte dose sont ototoxiques.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Aminosides", "Céphalosporines", "Quinolones", "Macrolides")))
C(Carte("v70-103-06", "103-05", "signes", "Syndrome vestibulaire", "unique", 5,
    "Syndrome périphérique droit : vers quel côté battent les secousses rapides ?",
    ["Gauche"],
    ["Côté sain", "Déviation des index à droite"],
    "Anatomie",
    "La phase rapide du nystagmus bat vers le côté sain ; index et Romberg dévient vers le côté lésé.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Gauche", "Droite", "Le haut", "Le bas")))
C(Carte("v70-103-07", "103-05", "signes", "Syndrome vestibulaire", "unique", 5,
    "Qu’appelle-t-on un syndrome vestibulaire harmonieux ?",
    ["Déviations du même côté"],
    ["Secousse lente, index, Romberg", "Périphérique"],
    "Sémiologie",
    "La secousse lente, les index et le Romberg dévient du même côté : le syndrome est périphérique, complet et proportionné.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Déviations du même côté", "Déviations opposées", "Absence de nystagmus", "Signes neurologiques associés")))
C(Carte("v70-103-08", "103-05", "signes", "Syndrome vestibulaire", "unique", 5,
    "Épreuve de marche sur place yeux fermés, 50 pas : quel nom ?",
    ["Fukuda"],
    ["Rotation > 30° anormale", "Côté lésé"],
    "Sémiologie",
    "La rotation se fait vers le labyrinthe déficitaire.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Fukuda", "Dix-Hallpike", "Romberg", "Tandem")))
C(Carte("v70-103-09", "103-06", "signes", "VPPB", "unique", 5,
    "Nystagmus au Dix-Hallpike : combien de temps dure-t-il ?",
    ["Moins d’1 minute"],
    ["Latence", "Géotropique et torsionnel"],
    "Sémiologie",
    "Latence de quelques secondes, durée < 1 min, épuisable, inversé au retour assis.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Moins d’1 minute", "Environ 10 minutes", "Plus d’1 heure", "Permanent")))
C(Carte("v70-103-10", "103-06", "medicaments", "VPPB", "unique", 4,
    "VPPB : quelle place pour les antivertigineux au long cours ?",
    ["Aucune"],
    ["Manœuvre suffisante", "Retard de compensation"],
    "Traitement",
    "Les antivertigineux ne traitent pas le VPPB et retardent la compensation : seule la manœuvre est efficace.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Aucune", "Première intention", "Un an minimum", "Prévention des récidives")))
C(Carte("v70-103-11", "103-06", "complications", "VPPB", "unique", 4,
    "VPPB guéri par manœuvre : risque de récidive à un an ?",
    ["Environ 15-30 %"],
    ["Carence en vitamine D possible", "Sujet âgé"],
    "Proportion",
    "Les récidives sont fréquentes, jusqu’à 50 % à 5 ans : la manœuvre peut être répétée.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Environ 15-30 %", "0 %", "Environ 80 %", "100 %")))
C(Carte("v70-103-12", "103-06", "signes", "VPPB", "unique", 5,
    "Vertige au lit avec nystagmus horizontal en tournant la tête : quel canal ?",
    ["Latéral"],
    ["Pagnini-McClure", "Géotropique"],
    "Sémiologie",
    "Le canal latéral (10 %) se teste tête tournée en décubitus ; manœuvre en « barbecue ».",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Latéral", "Postérieur", "Antérieur", "Cochléaire")))
C(Carte("v70-103-13", "103-07", "etiologies", "Causes de vertige", "unique", 5,
    "Vertige bref déclenché par la toux ou le mouchage après traumatisme : que chercher ?",
    ["Fistule périlymphatique"],
    ["Surdité fluctuante", "Barotraumatisme"],
    "Étiologie",
    "Une brèche entre oreille interne et moyenne donne vertige à la pression et surdité.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Fistule périlymphatique", "VPPB", "Ménière", "Épilepsie")))
C(Carte("v70-103-14", "103-07", "etiologies", "Causes de vertige", "unique", 5,
    "Vertige avec tympan perforé et otorrhée fétide : cause ?",
    ["Cholestéatome"],
    ["Signe de la fistule", "Lyse du canal latéral"],
    "Étiologie",
    "Le cholestéatome peut éroder le canal semi-circulaire latéral : labyrinthite, urgence ORL.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Cholestéatome", "Névrite", "Otite barotraumatique", "Migraine")))
C(Carte("v70-103-15", "103-08", "germes", "Vertige prolongé", "unique", 5,
    "Névrite vestibulaire : que montre l’audition ?",
    ["Normale"],
    ["Pas d’acouphène", "Vertige de plusieurs jours"],
    "Sémiologie",
    "Audition normale : névrite ; atteinte auditive associée : labyrinthite, infarctus labyrinthique ou AVC.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Normale", "Surdité brusque", "Surdité de transmission", "Hyperacousie")))
C(Carte("v70-103-16", "103-10", "medicaments", "Maladie de Ménière", "unique", 5,
    "Traitement de fond de la maladie de Ménière invalidante : quel antihistaminique ?",
    ["Bétahistine"],
    ["Régime peu salé", "Crises espacées"],
    "Repère",
    "Hygiène de vie, bétahistine, parfois diurétique ; injections transtympaniques en cas d’échec.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Bétahistine", "Cétirizine", "Hydroxyzine", "Ranitidine")))
C(Carte("v70-103-17", "103-10", "signes", "Maladie de Ménière", "unique", 5,
    "Ménière : sur quelles fréquences la surdité débute-t-elle ?",
    ["Graves"],
    ["Surdité de perception fluctuante", "Audiogramme pendant la crise"],
    "Sémiologie",
    "La surdité de Ménière commence dans les graves, fluctue, puis touche toutes les fréquences.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Graves", "Aiguës", "4 000 Hz", "Toutes d’emblée")))
C(Carte("v70-103-18", "103-10", "etiologies", "Vertige et oreille", "unique", 5,
    "Schwannomes vestibulaires bilatéraux : maladie génétique ?",
    ["Neurofibromatose de type 2"],
    ["Surdité du sujet jeune", "Méningiomes"],
    "Étiologie",
    "Des schwannomes vestibulaires bilatéraux sont pathognomoniques de la NF2.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Neurofibromatose de type 2", "Maladie de Rendu-Osler", "Sclérose tubéreuse", "Von Hippel-Lindau")))
C(Carte("v70-103-19", "103-11", "signes", "AVC et vertige", "unique", 5,
    "Vertige, dysphagie, Horner et thermoalgésie croisée : quel syndrome ?",
    ["Wallenberg"],
    ["Artère vertébrale", "Fosse latérale du bulbe"],
    "Sémiologie",
    "Le syndrome de Wallenberg résulte d’un infarctus latérobulbaire, souvent par dissection vertébrale chez le jeune.",
    ("HINTS (Kattah 2009)", "https://doi.org/10.1161/STROKEAHA.109.551234"), saisie=unique("+Wallenberg", "Weber", "Millard-Gubler", "Parinaud")))
C(Carte("v70-103-20", "103-11", "signes", "AVC et vertige", "unique", 5,
    "Vertige aigu, station debout impossible sans aide : que craindre ?",
    ["Infarctus cérébelleux"],
    ["Ataxie du tronc", "Risque d’œdème"],
    "Sémiologie",
    "Une ataxie posturale majeure disproportionnée au vertige est centrale jusqu’à preuve du contraire.",
    ("HINTS (Kattah 2009)", "https://doi.org/10.1161/STROKEAHA.109.551234"), saisie=unique("+Infarctus cérébelleux", "Névrite", "VPPB", "Hypotension")))
C(Carte("v70-103-21", "103-11", "complications", "AVC et vertige", "unique", 5,
    "Infarctus cérébelleux étendu : complication des premiers jours ?",
    ["Hydrocéphalie"],
    ["Œdème", "Compression du 4e ventricule"],
    "Repère",
    "L’œdème comprime le 4e ventricule et le tronc : dérivation ou craniectomie sous-occipitale.",
    ("HINTS (Kattah 2009)", "https://doi.org/10.1161/STROKEAHA.109.551234"), saisie=unique("+Hydrocéphalie", "Épilepsie", "Surinfection", "Hémianopsie")))
C(Carte("v70-103-22", "103-11", "etiologies", "AVC et vertige", "unique", 5,
    "Sujet jeune, cervicalgie puis vertige et ataxie : mécanisme de l’AVC ?",
    ["Dissection vertébrale"],
    ["Manipulation cervicale", "Horner possible"],
    "Étiologie",
    "La dissection vertébrale est une cause majeure d’AVC du sujet jeune, parfois après manipulation.",
    ("HINTS (Kattah 2009)", "https://doi.org/10.1161/STROKEAHA.109.551234"), saisie=unique("+Dissection vertébrale", "Athérome", "Fibrillation atriale", "Lacune")))
C(Carte("v70-103-23", "103-12", "imagerie", "Imagerie du vertige", "unique", 5,
    "Vertige avec surdité unilatérale brutale : imagerie à programmer ?",
    ["IRM des angles"],
    ["Schwannome", "Diffusion et injection"],
    "Repère",
    "Toute surdité de perception unilatérale fait rechercher un schwannome vestibulaire par IRM.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+IRM des angles", "Scanner des sinus", "Échographie", "Panoramique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-103-24", "103-04", "signes", "Vertige", "unique", 4,
    "Instabilité en se levant, sans rotation : quelle mesure faire ?",
    ["Tension couché-debout"],
    ["Faux vertige", "Antihypertenseurs"],
    "Sémiologie",
    "Hypotension orthostatique : première cause de fausse sensation vertigineuse du sujet âgé.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Tension couché-debout", "Vidéonystagmographie", "IRM cérébrale", "Manœuvre d’Epley")))
C(Carte("v70-103-25", "103-08", "etiologies", "Vertige", "unique", 4,
    "Vertige prolongé avec surdité et otite chronique : quelle complication ?",
    ["Labyrinthite"],
    ["Cholestéatome", "Signe de la fistule"],
    "Étiologie",
    "Otite chronique et vertige : labyrinthite ou fistule labyrinthique.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Labyrinthite", "VPPB", "Ménière", "Otospongiose")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-103-26", "103-02", "signes", "Vertige", "unique", 6,
    "Quel mouvement des yeux objective un vertige vestibulaire ?",
    ["Nystagmus"],
    ["Phase lente et rapide", "Lunettes de Frenzel"],
    "Sémiologie",
    "Son sens est défini par la phase rapide.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Nystagmus", "Myosis", "Ptosis", "Strabisme")))
C(Carte("v70-103-27", "103-03", "maladies", "Faux vertige", "unique", 6,
    "Faux vertige, palpitations, peur de mourir pendant quelques minutes : quel diagnostic ?",
    ["Attaque de panique"],
    ["Fourmillements des mains", "Hyperventilation"],
    "Repère",
    "L’examen vestibulaire est normal.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Attaque de panique", "Ménière", "Otospongiose", "Wallenberg")))
C(Carte("v70-103-28", "103-04", "medicaments", "Vertige", "unique", 7,
    "Quel diurétique peut léser l’oreille interne ?",
    ["Furosémide"],
    ["Fortes doses IV", "Majoré par les aminosides"],
    "Traitement",
    "Le cisplatine est aussi ototoxique.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Furosémide", "Spironolactone", "Indapamide", "Éplérénone")))
C(Carte("v70-103-29", "103-04", "signes", "Vertige", "unique", 6,
    "Vertige : quel signe associé oriente vers une urgence neurologique ?",
    ["Diplopie"],
    ["Tronc cérébral", "Dysarthrie, ataxie"],
    "Sémiologie",
    "Les signes végétatifs sont banals dans tout vertige.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Diplopie", "Vomissements", "Sueurs", "Anxiété")))
C(Carte("v70-103-30", "103-05", "signes", "Syndrome vestibulaire", "unique", 7,
    "Nystagmus : qu’est-ce qui définit son sens ?",
    ["La phase rapide"],
    ["Par convention", "La phase lente va du côté lésé"],
    "Sémiologie",
    "Un nystagmus gauche bat vers la gauche.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+La phase rapide", "La phase lente", "L’œil dominant", "La position de la tête")))
C(Carte("v70-103-31", "103-05", "signes", "Syndrome vestibulaire", "unique", 7,
    "Dysharmonie des déviations vestibulaires : quelle origine ?",
    ["Centrale"],
    ["Nystagmus multidirectionnel", "Signes neurologiques"],
    "Sémiologie",
    "L’harmonie est la règle dans l’atteinte du labyrinthe.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Centrale", "Périphérique", "Psychogène", "Cervicale")))
C(Carte("v70-103-32", "103-06", "signes", "VPPB", "unique", 6,
    "VPPB : quel geste quotidien déclenche typiquement la crise ?",
    ["Se tourner au lit"],
    ["Changement de position", "Quelques secondes"],
    "Sémiologie",
    "Lever la tête vers une étagère haute la déclenche aussi.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Se tourner au lit", "Lire longtemps", "Manger salé", "Entendre un bruit fort")))
C(Carte("v70-103-33", "103-07", "etiologies", "Vertige", "unique", 7,
    "Vertige après plongée sous-marine : quelle cause ?",
    ["Accident de décompression"],
    ["Bulles d’azote", "Oxygène hyperbare"],
    "Étiologie",
    "Le barotraumatisme de l’oreille interne est l’autre cause.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Accident de décompression", "Ménière", "Névrite virale", "Migraine")))
C(Carte("v70-103-34", "103-08", "etiologies", "Névrite vestibulaire", "unique", 6,
    "Névrite vestibulaire : quelle cause est suspectée ?",
    ["Virale"],
    ["Réactivation herpétique", "Audition conservée"],
    "Étiologie",
    "L’artère labyrinthique est l’autre hypothèse.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Virale", "Bactérienne", "Auto-immune", "Traumatique")))
C(Carte("v70-103-35", "103-10", "signes", "Maladie de Ménière", "unique", 6,
    "Ménière : quelle sensation d’oreille précède la crise ?",
    ["Plénitude"],
    ["Hydrops", "Acouphène grave"],
    "Sémiologie",
    "La triade : vertige, surdité, acouphène.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Plénitude", "Douleur pulsatile", "Brûlure", "Écoulement")))
C(Carte("v70-103-36", "103-11", "signes", "AVC vertébrobasilaire", "unique", 7,
    "Occlusion de la PICA : quel côté du corps perd la sensibilité thermique ?",
    ["Côté opposé"],
    ["Visage atteint du côté lésé", "Syndrome alterne"],
    "Anatomie",
    "La voie spinothalamique a déjà croisé dans la moelle.",
    ("HINTS (Kattah 2009)", "https://doi.org/10.1161/STROKEAHA.109.551234"), saisie=unique("+Côté opposé", "Même côté", "Les deux côtés", "Aucun côté")))
C(Carte("v70-103-37", "103-11", "mecanismes", "AVC vertébrobasilaire", "unique", 7,
    "Skew deviation : quel trouble oculaire est-ce ?",
    ["Décalage vertical des yeux"],
    ["Cover test alterné", "Signe central"],
    "Mécanisme",
    "C’est l’un des trois tests du HINTS.",
    ("HINTS (Kattah 2009)", "https://doi.org/10.1161/STROKEAHA.109.551234"), saisie=unique("+Décalage vertical des yeux", "Défaut de convergence", "Paralysie du regard latéral", "Pupilles inégales")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-103-38", "103-12", "imagerie", "Vertige", "unique", 7,
    "HINTS central mais IRM normale à 12 heures : que faire ?",
    ["Répéter l’IRM"],
    ["Faux négatif précoce", "Fosse postérieure"],
    "Imagerie",
    "La diffusion rate environ un petit AVC postérieur sur cinq au début.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Répéter l’IRM", "Rassurer et renvoyer", "Faire une manœuvre d’Epley", "Demander une audiométrie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-103-39", "103-02", "mecanismes", "Vertige", "unique", 6,
    "Accélération linéaire : quel récepteur vestibulaire la détecte ?",
    ["Otolithes"],
    ["Utricule et saccule", "Gravité"],
    "Mécanisme",
    "Les canaux semi-circulaires, eux, codent les rotations.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Otolithes", "Cellules ciliées de la cochlée", "Fuseaux neuromusculaires", "Canaux semi-circulaires")))
C(Carte("v70-103-40", "103-03", "signes", "Vertige", "unique", 7,
    "Mobilisation rapide de la tête : que montre une atteinte vestibulaire périphérique ?",
    ["Saccade de rattrapage"],
    ["Manœuvre d’Halmagyi", "Réflexe vestibulo-oculaire"],
    "Sémiologie",
    "Absente dans l’AVC cérébelleux : signe inquiétant.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Saccade de rattrapage", "Pupille dilatée", "Ptosis", "Fixation parfaite")))
C(Carte("v70-103-41", "103-04", "etiologies", "Vertige", "unique", 7,
    "Vertiges et céphalées après un coup du lapin : quelle artère peut être disséquée ?",
    ["Vertébrale"],
    ["Cervicalgie postérieure", "Manipulation du cou"],
    "Anatomie",
    "Angio-IRM avec saturation de graisse.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Vertébrale", "Temporale", "Ophtalmique", "Méningée moyenne")))
C(Carte("v70-103-42", "103-05", "signes", "Vertige", "unique", 7,
    "Syndrome vestibulaire : quel instrument rend le nystagmus plus visible ?",
    ["Lunettes de Frenzel"],
    ["Suppriment la fixation", "Vidéonystagmoscopie"],
    "Sémiologie",
    "Un nystagmus périphérique augmente quand le regard ne fixe plus.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Lunettes de Frenzel", "Ophtalmoscope", "Diapason", "Prisme de Fresnel")))
C(Carte("v70-103-43", "103-06", "signes", "Vertige", "unique", 7,
    "Manœuvre de Dix-Hallpike : quelle latence avant le nystagmus ?",
    ["Quelques secondes"],
    ["S’épuise", "S’inverse au redressement"],
    "Repère",
    "Absence de latence et d’épuisement : penser au central.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Quelques secondes", "Aucune latence", "2 minutes", "10 minutes")))
C(Carte("v70-103-44", "103-07", "maladies", "Vertige", "unique", 7,
    "Vertiges et surdité déclenchés par le bruit : quelle anomalie du canal supérieur ?",
    ["Déhiscence"],
    ["Signe de Tullio", "Entend battre son pouls"],
    "Diagnostic",
    "Scanner des rochers en coupes fines.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Déhiscence", "Sténose", "Otospongiose", "Névrite")))
C(Carte("v70-103-45", "103-08", "medicaments", "Vertige", "unique", 6,
    "Grand vertige, vomissements : combien de jours donner un antivertigineux ?",
    ["3 jours au plus"],
    ["Retarde la compensation", "Lever précoce"],
    "Durée",
    "Ensuite, rééducation vestibulaire.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+3 jours au plus", "1 mois", "6 mois", "À vie")))
C(Carte("v70-103-46", "103-10", "signes", "Vertige", "unique", 7,
    "Maladie de Ménière : quelle triade ?",
    ["Vertige, surdité, acouphène"],
    ["Crises de 20 minutes à 12 heures", "Oreille pleine"],
    "Sémiologie",
    "Audiogramme : perte sur les graves.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Vertige, surdité, acouphène", "Fièvre, otalgie, otorrhée", "Céphalée, ataxie, diplopie", "Ptosis, myosis, énophtalmie")))
C(Carte("v70-103-47", "103-11", "sante-publique", "Vertige", "unique", 7,
    "Vertige aigu isolé aux urgences : quelle part correspond à un AVC ?",
    ["Environ 3 à 5 %"],
    ["Scanner souvent faux négatif", "HINTS par un examinateur formé"],
    "Proportion",
    "L’IRM peut être normale dans les 48 premières heures.",
    ("HINTS (Kattah 2009)", "https://doi.org/10.1161/STROKEAHA.109.551234"), saisie=unique("+Environ 3 à 5 %", "Environ 50 %", "Environ 80 %", "0 %")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-103-48", "103-05", "signes", "Vertiges", "unique", 7,
    "Eau froide dans l’oreille droite : vers où bat le nystagmus normal ?",
    ["Gauche"],
    ["Épreuve calorique", "Eau chaude : sens inverse"],
    "Sémiologie",
    "Absence de réponse : aréflexie.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Gauche", "Droite", "Haut", "Bas")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-103-49", "103-01", "signes", "Vertige", "unique", 7,
    "Vertige aigu : quel test oculaire normal fait craindre un AVC ?",
    ["Test d’impulsion de la tête"],
    ["HINTS", "Skew deviation"],
    "Exploration",
    "Périphérique : saccade de rattrapage.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Test d’impulsion de la tête", "Fond d’œil", "Test à l’atropine", "Réflexe cornéen")))
C(Carte("v70-103-50", "103-12", "imagerie", "Vertige", "unique", 7,
    "Neurinome de l’acoustique : quel examen le détecte ?",
    ["IRM des conduits auditifs internes"],
    ["Surdité unilatérale progressive", "Schwannome du VIII"],
    "Exploration",
    "PEA : latences allongées.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+IRM des conduits auditifs internes", "Scanner sans injection", "Échographie cervicale", "Radiographie de Schüller")))
C(Carte("v70-103-51", "103-15", "signes", "Vertige", "unique", 7,
    "Nystagmus vestibulaire périphérique : vers quel côté bat-il ?",
    ["Côté sain"],
    ["Déviation du côté lésé", "Hypovalence"],
    "Anatomie",
    "Secousse rapide : sens du nystagmus.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Côté sain", "Côté atteint", "Vers le bas", "Alternant")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-103-52", "103-04", "signes", "Vertige", "unique", 7,
    "Vertige : quelle question distingue rotation et malaise ?",
    ["« Les objets tournent-ils ? »"],
    ["Illusion de mouvement", "Sinon : lipothymie"],
    "Sémiologie",
    "Une instabilité à la marche est autre chose.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+« Les objets tournent-ils ? »", "« Avez-vous mal ? »", "« Dormez-vous bien ? »", "« Fumez-vous ? »")))
C(Carte("v70-103-53", "103-06", "prises-en-charge", "VPPB", "unique", 6,
    "VPPB typique : quel examen d’imagerie demander ?",
    ["Aucun"],
    ["Manœuvre positive", "Audition normale"],
    "Exploration",
    "L’IRM se discute si nystagmus atypique.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Aucun", "IRM cérébrale", "Scanner des rochers", "Écho-doppler cervical")))
C(Carte("v71-103-01", "103-05", "signes", "Sens des yeux", "unique", 6,
    "Quelle phase donne son nom au sens du nystagmus ?",
    ["Phase rapide"],
    ["Vers l’oreille saine", "Lésion opposée"],
    "Phase",
    "La phase lente, vestibulaire, va du côté malade.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Phase rapide", "Phase lente", "Phase fixe", "Phase initiale")))
C(Carte("v71-103-02", "103-05", "signes", "Marcher sur place", "unique", 6,
    "Quel test fait piétiner le patient les yeux fermés ?",
    ["Test de Fukuda"],
    ["Bras tendus", "Rotation vers le côté atteint"],
    "Test",
    "Une rotation de plus de 30 à 45 degrés est anormale.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Test de Fukuda", "Test de Romberg", "Test de Weber", "Test de Rinne")))
C(Carte("v71-103-03", "103-05", "imagerie", "Lunettes grossissantes", "unique", 4,
    "À quoi servent les lunettes de Frenzel ?",
    ["Voir le nystagmus"],
    ["Suppression de la fixation", "Verres de 20 dioptries"],
    "Rôle",
    "Un nystagmus périphérique diminue quand le patient fixe un point.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Voir le nystagmus", "Corriger la myopie", "Protéger de la lumière", "Mesurer la pression")))
C(Carte("v71-103-04", "103-05", "signes", "Yeux de haut en bas", "unique", 5,
    "Quelle atteinte signe un nystagmus vertical pur ?",
    ["Atteinte centrale"],
    ["IRM", "Cervelet ou tronc"],
    "Origine",
    "Un nystagmus qui change de sens avec le regard a la même valeur.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Atteinte centrale", "Atteinte de l’oreille interne", "Atteinte du tympan", "Atteinte cervicale")))
C(Carte("v71-103-05", "103-05", "signes", "Tête tournée d’un coup", "unique", 6,
    "Que signifie une saccade de rattrapage quand on tourne vite la tête ?",
    ["Origine périphérique"],
    ["Névrite vestibulaire", "Côté testé déficitaire"],
    "Signification",
    "Sans saccade chez un vertigineux aigu, craindre un AVC.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Origine périphérique", "Origine centrale", "Origine psychique", "Origine cardiaque")))
C(Carte("v71-103-06", "103-12", "imagerie", "IRM trop tôt", "unique", 7,
    "IRM normale à la 12e heure d’un vertige central : que faire ?",
    ["Répéter l’IRM"],
    ["Diffusion faussement négative", "Fosse postérieure"],
    "Conduite",
    "Un petit infarctus du tronc peut se révéler à 48 ou 72 heures.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Répéter l’IRM", "Faire sortir le patient", "Scanner sans injection", "Audiogramme")))
C(Carte("v71-103-07", "103-12", "imagerie", "Tumeur du conduit", "unique", 4,
    "Quel examen montre un schwannome vestibulaire ?",
    ["IRM des conduits auditifs internes"],
    ["Injection de gadolinium", "Surdité unilatérale"],
    "Examen",
    "Toute surdité de perception unilatérale y a droit.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+IRM des conduits auditifs internes", "Scanner des sinus", "Échographie du cou", "Radiographie du crâne")))
C(Carte("v71-103-08", "103-07", "maladies", "Bruit et tournis", "unique", 9,
    "Quelle anomalie osseuse de l’oreille interne explique le phénomène de Tullio ?",
    ["Déhiscence du canal supérieur"],
    ["Phénomène de Tullio", "Scanner des rochers"],
    "Maladie",
    "Le patient entend parfois ses propres yeux bouger.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Déhiscence du canal supérieur", "Otite externe", "Presbyacousie", "Névrite vestibulaire")))
C(Carte("v71-103-09", "103-07", "maladies", "Tympan percé, odeur", "unique", 5,
    "Quelle lésion de l’oreille moyenne érode le canal latéral et donne des vertiges ?",
    ["Cholestéatome"],
    ["Otorrhée fétide", "Signe de la fistule"],
    "Lésion",
    "Le traitement est chirurgical.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Cholestéatome", "Otite séromuqueuse", "Bouchon", "Exostose")))
C(Carte("v71-103-10", "103-07", "maladies", "Toux et vertige", "unique", 8,
    "Quelle fuite explique un vertige déclenché par le mouchage après un choc ?",
    ["Fistule périlymphatique"],
    ["Surdité fluctuante", "Barotraumatisme"],
    "Fuite",
    "Repos tête surélevée, puis exploration si échec.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Fistule périlymphatique", "Otoliquorrhée nasale", "Brèche artérielle", "Perforation simple")))
C(Carte("v71-103-11", "103-07", "maladies", "Plongeur étourdi", "unique", 7,
    "Vertige en remontant de plongée : quelle urgence ?",
    ["Accident de décompression"],
    ["Oreille interne", "Caisson hyperbare"],
    "Urgence",
    "Oxygène pur dès le bateau.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Accident de décompression", "Mal de mer", "Migraine vestibulaire", "Hypoglycémie")))
C(Carte("v71-103-12", "103-06", "prises-en-charge", "Otolithes à replacer", "unique", 3,
    "Que pratique-t-on contre des otolithes déplacés ?",
    ["Manœuvre libératoire"],
    ["Semont ou Epley", "Soulage en une séance"],
    "Geste",
    "Les antivertigineux au long cours sont inutiles.",
    ("HAS · Vertige positionnel paroxystique bénin", "https://www.has-sante.fr"), saisie=unique("+Manœuvre libératoire", "Infiltration", "Ponction lombaire", "Méchage")))
C(Carte("v71-103-13", "103-05", "signes", "Yeux qui battent vers le bas", "unique", 5,
    "Quel nystagmus impose une IRM cérébrale ?",
    ["Vertical pur"],
    ["Tronc cérébral ou cervelet", "Pas de latence"],
    "Type",
    "Il ne diminue pas quand le patient fixe un point.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Vertical pur", "Horizonto-rotatoire", "Unidirectionnel", "Inhibé par la fixation")))
C(Carte("v71-103-14", "103-05", "signes", "Grosses loupes", "unique", 3,
    "Quel instrument supprime la fixation pour examiner un vertige ?",
    ["Lunettes de Frenzel"],
    ["Verres de 20 dioptries", "Vidéonystagmoscopie aussi"],
    "Instrument",
    "Le nystagmus périphérique y devient bien visible.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Lunettes de Frenzel", "Lampe à fente", "Verres rouges et verts", "Miroir de Clar")))
C(Carte("v71-103-15", "103-15", "signes", "Oreille ou cerveau", "unique", 4,
    "Nystagmus d’un seul sens, freiné par le regard fixe : quelle origine ?",
    ["Nystagmus vestibulaire périphérique"],
    ["Bat vers l’oreille saine", "Secousse rapide et lente"],
    "Origine",
    "Il s’accentue quand on regarde vers la phase rapide.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Nystagmus vestibulaire périphérique", "Nystagmus central", "Nystagmus congénital", "Nystagmus toxique")))
C(Carte("v71-103-16", "103-12", "imagerie", "Un diagnostic de cabinet", "unique", 2,
    "Dix et Hallpike positif, pas de signe associé : quelle image demander ?",
    ["Pas d’imagerie"],
    ["Manœuvre libératoire", "Récidive possible"],
    "Décision",
    "Un nystagmus vertical change tout.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Pas d’imagerie", "IRM des angles", "Scanner cérébral", "Scanner des rochers")))
C(Carte("v71-103-17", "103-12", "imagerie", "Oreille éteinte et vertige", "unique", 4,
    "Vertige et perte d’audition d’un côté : quelle image cherche un schwannome ?",
    ["IRM des angles"],
    ["Neurinome vestibulaire", "Injection de gadolinium"],
    "Image",
    "La surdité brusque se traite par corticoïdes sans attendre.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+IRM des angles", "IRM lombaire", "Scanner des sinus", "Échographie du cou")))
C(Carte("v71-103-18", "103-07", "maladies", "Le vertige le plus fréquent", "unique", 1,
    "Manœuvre de Dix-Hallpike positive : quel diagnostic ?",
    ["VPPB"],
    ["Audition normale", "Moins d’une minute"],
    "Diagnostic",
    "La manœuvre d’Epley guérit la plupart des patients.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+VPPB", "Maladie de Ménière", "Névrite vestibulaire", "Neurinome de l’acoustique")))
C(Carte("v71-103-19", "103-10", "imagerie", "Au fond du conduit auditif", "unique", 3,
    "Acouphène d’un seul côté et audiogramme asymétrique : quelle imagerie demander ?",
    ["IRM des angles pontocérébelleux"],
    ["Schwannome du VIII", "Gadolinium"],
    "Imagerie",
    "Elle détecte des schwannomes de quelques millimètres.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+IRM des angles pontocérébelleux", "Scanner des sinus", "Échographie cervicale", "Radiographie du crâne")))
C(Carte("v71-103-20", "103-10", "medicaments", "Pour espacer les crises", "unique", 3,
    "Vertiges de quatre heures avec surdité fluctuante, deux fois par mois : quel comprimé quotidien ?",
    ["Bétahistine"],
    ["Analogue de l’histamine", "Régime peu salé"],
    "Molécule",
    "Son efficacité reste discutée.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Bétahistine", "Cétirizine", "Dexchlorphéniramine", "Acétylleucine")))
C(Carte("v71-103-21", "103-10", "signes", "Les sons du bas d’abord", "unique", 4,
    "Audiogramme d’un hydrops débutant : quelles fréquences sont abaissées ?",
    ["Graves"],
    ["Courbe ascendante", "L’inverse de la presbyacousie"],
    "Fréquences",
    "La courbe est ascendante au début.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Graves", "Aiguës", "Moyennes seules", "Ultrasons")))
C(Carte("v71-103-22", "103-10", "maladies", "Des deux côtés chez un jeune", "unique", 4,
    "Fils sourd à 20 ans, mère opérée de méningiomes : quelle maladie des nerfs auditifs ?",
    ["Neurofibromatose de type 2"],
    ["Chromosome 22", "Méningiomes associés"],
    "Maladie",
    "Le gène est porté par le chromosome 22.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Neurofibromatose de type 2", "Sclérose tubéreuse", "Maladie de von Hippel-Lindau", "Maladie de Ménière")))
C(Carte("v71-103-23", "103-10", "signes", "Comme en avion", "unique", 3,
    "Quelques minutes avant un accès de Ménière : que ressent-on dans l’oreille ?",
    ["Plénitude"],
    ["Oreille pleine", "Acouphène plus grave"],
    "Sensation",
    "Le patient apprend à reconnaître ce prodrome.",
    ("Collège français d’ORL · Vertiges", "https://www.orlfrance.org"), saisie=unique("+Plénitude", "Démangeaison", "Brûlure", "Écoulement tiède")))
