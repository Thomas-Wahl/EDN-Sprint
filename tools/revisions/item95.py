"""Item 95 · Radiculalgie et syndrome canalaire."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

COFER = ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr")
CEN = ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr")
HAS_LOMB = ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr")
HAS_CC = ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr")

LOT = Lot(items=[95], theme={95: "neuro"}, icone={95: "brain"}, etiquette={95: "Radiculalgie et canalaire"})
C = LOT.cartes.append

C(Carte("rad-defs", "95-01", "maladies", "Radiculopathie, plexopathie, syndrome canalaire", "match", 2,
    "Atteintes nerveuses périphériques : associe chaque terme à sa définition",
    ["Syndrome canalaire : compression d’un nerf dans un défilé"],
    ["Topographie du déficit", "Racine, plexus ou tronc"],
    "Niveau lésionnel",
    "Syndrome canalaire : compression d’un tronc nerveux dans un défilé anatomique ostéo-fibreux. Radiculopathie : atteinte d’une racine nerveuse (territoire d’un dermatome et d’un myotome). Plexopathie : atteinte d’un plexus, déficit ne correspondant ni à une racine ni à un tronc.",
    CEN, saisie=appariement(("Compression du nerf dans un défilé", "Syndrome canalaire"), ("Atteinte d’une racine", "Radiculopathie"), ("Atteinte d’un plexus", "Plexopathie"))))
C(Carte("rad-topo", "95-02", "signes", "Radiculalgies lombaires", "match", 2,
    "Associe chaque racine à son signe déficitaire",
    ["S1 : réflexe achilléen aboli"],
    ["Topographie de la douleur", "Lasègue ou Léri"],
    "Racine",
    "L5 : douleur de la face latérale de jambe au dos du pied et au gros orteil, déficit des releveurs (marche sur les talons), pas de réflexe propre. S1 : face postérieure, talon, plante et bord latéral du pied, déficit du triceps (marche sur la pointe), achilléen aboli. L4 : face antérieure de cuisse et de jambe, rotulien aboli, quadriceps.",
    COFER, saisie=appariement(("L5", "Marche sur les talons impossible"), ("S1", "Réflexe achilléen aboli"), ("L4", "Réflexe rotulien aboli"))))
C(Carte("rad-topo-cerv", "95-02", "signes", "Névralgies cervicobrachiales", "match", 3,
    "Associe chaque racine cervicale à son territoire",
    ["C6 : pouce, réflexe stylo-radial"],
    ["Dermatome", "Réflexes ostéotendineux"],
    "Racine cervicale",
    "C5 : moignon de l’épaule, deltoïde, réflexe bicipital. C6 : bord latéral du membre supérieur jusqu’au pouce, réflexe stylo-radial. C7 : face postérieure jusqu’au majeur, réflexe tricipital. C8 : bord médial jusqu’au 5e doigt, réflexe cubito-pronateur.",
    COFER, saisie=appariement(("C6", "Pouce"), ("C7", "Majeur"), ("C8", "Cinquième doigt"), ("C5", "Moignon de l’épaule"))))
C(Carte("rad-signes", "95-02", "signes", "Caractéristiques d’une radiculalgie", "multi", 1,
    "Éléments évocateurs d’une radiculalgie par hernie discale ?",
    ["Douleur dermatomique, impulsivité, signe de Lasègue"],
    ["Topographie", "Douleur rachidienne"],
    "Radiculaire",
    "Radiculalgie : douleur à trajet précis dans un dermatome, souvent jusqu’au pied, impulsive à la toux, à l’éternuement ou à la défécation, avec signe de Lasègue (L5, S1) ou de Léri (L3, L4), parfois paresthésies, déficit ou abolition d’un réflexe.",
    COFER, saisie=multiple("+Trajet dermatomique", "+Impulsivité à la toux", "+Signe de Lasègue", "+Lombalgie associée", "Douleur diffuse des deux membres", "Douleur calmée par la toux")))
C(Carte("rad-plexo", "95-03", "maladies", "Plexopathies", "match", 3,
    "Associe chaque tableau à la plexopathie",
    ["Apex pulmonaire et Horner : Pancoast-Tobias"],
    ["Plexus brachial", "Déficit pluriradiculaire"],
    "Plexus",
    "Pancoast-Tobias : tumeur de l’apex pulmonaire, douleur C8-T1 et syndrome de Claude Bernard-Horner. Parsonage-Turner : douleur brutale intense de l’épaule puis amyotrophie. Plexite radique : après radiothérapie, peu douloureuse. Traumatique : élongation (accident de moto).",
    CEN, saisie=appariement(("Fumeur, douleur C8 et ptosis-myosis", "Syndrome de Pancoast-Tobias"), ("Douleur brutale de l’épaule puis amyotrophie", "Névralgie amyotrophiante"),
                            ("Antécédent de radiothérapie mammaire", "Plexite radique"), ("Chute de moto, bras ballant", "Élongation traumatique"))))
C(Carte("rad-etio", "95-04", "etiologies", "Étiologies des radiculalgies", "sort", 2,
    "Range chaque cause : radiculalgie commune ou symptomatique ?",
    ["Commune : hernie discale ; symptomatique : métastase"],
    ["Drapeaux rouges", "Fièvre, cancer, AEG"],
    "Commune ou non",
    "Radiculalgie commune : hernie discale, arthrose (canal lombaire étroit, uncarthrose cervicale). Symptomatique : tumeur (métastase, myélome, neurinome), infection (spondylodiscite, épidurite, zona, Lyme), fracture, maladie inflammatoire. Drapeaux rouges : fièvre, antécédent de cancer, AEG, douleur nocturne non mécanique.",
    COFER, saisie=tri("Commune", "Symptomatique", a=["Hernie discale", "Canal lombaire étroit"],
                      b=["Métastase vertébrale", "Spondylodiscite", "Zona"])))
C(Carte("rad-diff", "95-05", "maladies", "Diagnostics différentiels des radiculalgies", "multi", 3,
    "Diagnostics différentiels d’une sciatique ?",
    ["Coxopathie, sacro-iliite, artériopathie, méralgie paresthésique"],
    ["Douleur projetée", "Examen de la hanche"],
    "Différentiel",
    "Différentiels : douleurs projetées non radiculaires (lombalgie avec irradiation sans trajet précis), coxarthrose, sacro-iliite, tendinopathie du moyen fessier, artériopathie (claudication), méralgie paresthésique, neuropathie tronculaire, polyneuropathie.",
    COFER, saisie=multiple("+Coxarthrose", "+Artériopathie des membres inférieurs", "+Méralgie paresthésique", "+Tendinopathie du moyen fessier", "Hernie discale L5-S1", "Sciatique L5 par hernie discale")))
C(Carte("rad-urg", "95-06", "signes", "Radiculalgies graves", "multi", 1,
    "Situations d’urgence devant une radiculalgie ?",
    ["Queue de cheval, déficit moteur, hyperalgie"],
    ["IRM et avis chirurgical en urgence", "Rechercher les troubles sphinctériens"],
    "Urgence",
    "Urgences : syndrome de la queue de cheval (troubles sphinctériens, anesthésie en selle, troubles sexuels), radiculalgie paralysante (déficit < 3/5), radiculalgie hyperalgique résistant aux morphiniques, compression médullaire, et contexte de fièvre ou de cancer.",
    COFER, saisie=multiple("+Rétention urinaire", "+Anesthésie en selle", "+Déficit moteur coté à 2 sur 5", "+Douleur résistant à la morphine", "Lasègue à 45°", "Lombalgie isolée sans déficit")))
C(Carte("rad-exam", "95-07", "imagerie", "Imagerie d’une radiculalgie", "truefalse", 2,
    "Vrai ou faux sur l’imagerie d’une radiculalgie lombaire",
    ["Pas d’imagerie d’emblée si commune"],
    ["IRM en urgence si gravité", "Scanner si IRM impossible"],
    "Hiérarchie",
    "Radiculalgie commune sans drapeau rouge : pas d’imagerie initiale ; IRM si persistance au-delà de 6 à 8 semaines malgré le traitement ou si un geste (infiltration, chirurgie) est envisagé. Urgence ou drapeau rouge : IRM sans délai (scanner si contre-indication). Les radiographies standard n’apportent rien au diagnostic de hernie.",
    HAS_LOMB, saisie=vrai_faux("V L’imagerie n’est pas systématique au début | L’imagerie est systématique dès le premier jour", "V Un syndrome de la queue de cheval impose une IRM urgente | Un syndrome de la queue de cheval permet une IRM programmée",
                               "F La radiographie montre la hernie discale | La radiographie ne montre pas la hernie discale", "V Le scanner remplace l’IRM si elle est contre-indiquée | Le scanner est inutile si l’IRM est contre-indiquée"),
    precisions=[P("Examen pour une plexopathie ou un doute tronculaire ?", ["Électroneuromyogramme", "ENMG", "EMG"])]))
C(Carte("rad-ttt", "95-08", "prises-en-charge", "Traitement d’une radiculalgie commune", "multi", 2,
    "Traitement de première intention d’une sciatique commune ?",
    ["Maintien de l’activité, antalgiques, AINS courts"],
    ["Pas de repos strict au lit", "Infiltration en 2e intention"],
    "Activité",
    "Maintien d’une activité adaptée (pas de repos strict au lit), antalgiques (paracétamol, AINS sur une courte durée, opioïdes faibles si besoin), kinésithérapie et éducation ; infiltration épidurale en cas d’échec ; chirurgie en urgence si gravité ou après 6 à 8 semaines d’échec d’une forme invalidante.",
    HAS_LOMB, saisie=multiple("+Maintien de l’activité", "+AINS sur une courte durée", "+Antalgiques", "Repos strict au lit 3 semaines", "Chirurgie d’emblée")))
C(Carte("rad-physio", "95-09", "mecanismes", "Physiopathologie du syndrome canalaire", "order", 4,
    "Ordonne les étapes lésionnelles d’une compression nerveuse chronique",
    ["Ischémie, démyélinisation, perte axonale"],
    ["Bloc de conduction", "Réversibilité initiale"],
    "Compression",
    "La compression dans un défilé provoque une ischémie du nerf (paresthésies réversibles), puis une démyélinisation focale (ralentissement de conduction), enfin une perte axonale (déficit, amyotrophie, dénervation), moins réversible.",
    CEN, saisie=ordre("Ischémie nerveuse", "Démyélinisation focale", "Perte axonale")))
C(Carte("rad-cc", "95-10", "signes", "Syndrome du canal carpien", "multi", 1,
    "Signes du syndrome du canal carpien ?",
    ["Paresthésies nocturnes des 3 premiers doigts, Tinel, Phalen"],
    ["Nerf médian", "Geste soulageant"],
    "Médian",
    "Canal carpien : paresthésies nocturnes des trois premiers doigts et de la moitié latérale du 4e, réveillant le patient, soulagées en secouant la main ; signes de Tinel et de Phalen ; puis hypoesthésie, faiblesse du court abducteur et amyotrophie thénarienne latérale.",
    HAS_CC, saisie=multiple("+Paresthésies nocturnes", "+Trois premiers doigts", "+Signe de Phalen", "+Soulagement en secouant la main", "Atteinte du cinquième doigt", "Atteinte du bord ulnaire de la main")))
C(Carte("rad-cc-exam", "95-11", "biologie", "Examens dans un syndrome canalaire", "truefalse", 2,
    "Vrai ou faux sur les examens d’un syndrome du canal carpien",
    ["Diagnostic clinique ; ENMG si doute, gravité ou avant chirurgie"],
    ["Examen électrique", "Échographie possible"],
    "ENMG",
    "Le diagnostic est clinique. L’ENMG est indiqué en cas de doute, de forme grave (déficit, amyotrophie) ou avant une chirurgie ; il confirme le ralentissement de conduction et recherche une dénervation. L’échographie peut montrer un nerf épaissi. Biologie orientée vers une cause (TSH, glycémie).",
    HAS_CC, saisie=vrai_faux("V Le diagnostic est d’abord clinique | Le diagnostic repose d’abord sur l’IRM", "V L’ENMG est indiqué avant une chirurgie | L’ENMG est inutile avant une chirurgie", "F L’IRM du poignet est systématique | L’IRM du poignet n’est pas systématique",
                             "V La TSH peut rechercher une cause | La TSH est sans intérêt")))
C(Carte("rad-cc-grav", "95-12", "signes", "Gravité d’un syndrome canalaire", "multi", 2,
    "Signes de gravité d’un syndrome canalaire ?",
    ["Déficit moteur, amyotrophie, déficit sensitif permanent"],
    ["Dénervation à l’ENMG", "Chirurgie rapide"],
    "Gravité",
    "Signes de gravité : déficit sensitif permanent objectif, déficit moteur, amyotrophie (thénarienne latérale pour le médian), dénervation à l’ENMG. Ils justifient une chirurgie de libération sans attendre.",
    HAS_CC, saisie=multiple("+Amyotrophie thénarienne", "+Déficit du court abducteur du pouce", "+Hypoesthésie permanente", "Paresthésies nocturnes isolées", "Signe de Tinel isolé")))
C(Carte("rad-cc-diff", "95-13", "maladies", "Diagnostics différentiels d’un syndrome canalaire", "multi", 3,
    "Diagnostics différentiels d’un syndrome du canal carpien ?",
    ["Radiculopathie C6-C7, polyneuropathie, SLA, SEP"],
    ["Examen neurologique complet", "ENMG"],
    "Différentiel",
    "Différentiels : radiculopathie C6-C7 (douleur cervicale, réflexes), polyneuropathie (atteinte distale bilatérale), sclérose latérale amyotrophique (amyotrophie sans trouble sensitif), sclérose en plaques, syringomyélie, ténosynovite de De Quervain.",
    CEN, saisie=multiple("+Radiculopathie C6", "+Polyneuropathie diabétique", "+Sclérose latérale amyotrophique", "Syndrome du canal tarsien", "Épicondylite")))
C(Carte("rad-cc-etio", "95-14", "etiologies", "Causes du syndrome du canal carpien", "multi", 2,
    "Causes ou facteurs favorisants du syndrome du canal carpien ?",
    ["Grossesse, hypothyroïdie, diabète, dialyse, polyarthrite"],
    ["Souvent idiopathique", "Femme de 50 ans"],
    "Favorisants",
    "Le plus souvent idiopathique (femme vers la ménopause). Causes : grossesse, hypothyroïdie, diabète, acromégalie, amylose (dialyse, transthyrétine), polyarthrite rhumatoïde (ténosynovite), gestes répétitifs (maladie professionnelle, tableau 57), fracture du poignet.",
    HAS_CC, saisie=multiple("+Grossesse", "+Hypothyroïdie", "+Hémodialyse chronique", "+Polyarthrite rhumatoïde", "Hyperthyroïdie isolée", "Hypercholestérolémie")))
C(Carte("rad-formes", "95-15", "signes", "Syndromes canalaires fréquents", "match", 2,
    "Associe chaque nerf à son site de compression habituel",
    ["Médian : canal carpien"],
    ["Défilés anatomiques", "Territoire sensitif"],
    "Sites",
    "Médian : canal carpien. Ulnaire : coude (gouttière épitrochléo-olécrânienne), plus rarement loge de Guyon. Fibulaire commun : col de la fibula (jambes croisées, plâtre). Nerf cutané latéral de la cuisse : sous le ligament inguinal (méralgie paresthésique).",
    CEN, saisie=appariement(("Nerf médian", "Canal carpien"), ("Nerf ulnaire", "Coude"), ("Nerf fibulaire commun", "Col de la fibula"), ("Nerf cutané latéral de la cuisse", "Ligament inguinal"))))
C(Carte("rad-formes2", "95-15", "signes", "Atteintes tronculaires et radiculaires", "single", 3,
    "Pied tombant, sensibilité du dos du pied altérée, inversion conservée : atteinte ?",
    ["Nerf fibulaire commun"],
    ["Inversion conservée", "Col de la fibula"],
    "Tronc ou racine",
    "Un pied tombant avec inversion conservée (tibial postérieur innervé par le tibial) et réflexes normaux évoque une atteinte du nerf fibulaire commun au col de la fibula ; une radiculopathie L5 touche aussi l’inversion et s’accompagne d’une douleur radiculaire.",
    CEN, saisie=unique("+Nerf fibulaire commun", "Racine L5", "Racine S1", "Nerf fémoral")))
C(Carte("rad-autres", "95-16", "maladies", "Autres syndromes canalaires", "match", 4,
    "Associe chaque syndrome canalaire à son signe",
    ["Méralgie : face latérale de cuisse"],
    ["Sensitif pur ou mixte", "Défilés"],
    "Autres",
    "Méralgie paresthésique : brûlures de la face latérale de la cuisse (obésité, ceinture serrée, grossesse). Canal tarsien (nerf tibial) : paresthésies plantaires. Névrome de Morton : douleur entre 3e et 4e métatarsiens. Loge de Guyon : atteinte ulnaire distale épargnant le dos de la main.",
    CEN, saisie=appariement(("Brûlures de la face latérale de cuisse", "Méralgie paresthésique"), ("Paresthésies plantaires", "Canal tarsien"),
                            ("Douleur entre 3e et 4e orteils", "Névrome de Morton"), ("Atteinte ulnaire au poignet", "Loge de Guyon"))))
C(Carte("rad-cc-ttt", "95-17", "prises-en-charge", "Traitement d’un syndrome canalaire non compliqué", "order", 2,
    "Ordonne le traitement d’un canal carpien non compliqué",
    ["Attelle nocturne, infiltration, chirurgie si échec"],
    ["Traiter une cause", "Chirurgie d’emblée si gravité"],
    "Escalade",
    "Forme non compliquée : traitement de la cause, attelle nocturne de repos du poignet en position neutre, infiltration de corticoïdes ; chirurgie de libération en cas d’échec ou d’emblée en cas de signes de gravité.",
    HAS_CC, saisie=ordre("Attelle nocturne du poignet", "Infiltration de corticoïde", "Libération chirurgicale si échec")))
C(Carte("rad-irm", "95-18", "imagerie", "Sémiologie IRM de la hernie discale", "multi", 3,
    "Aspects IRM d’une hernie discale lombaire ?",
    ["Débord discal focal comprimant la racine"],
    ["Séquences T1 et T2 sagittales et axiales", "Corrélation"],
    "Disque",
    "IRM : débord discal focal (protrusion ou extrusion, parfois migrée) en hyposignal T2, refoulant ou comprimant la racine dans le récessus latéral ou le foramen ; disque dégénératif en hyposignal T2. La hernie doit être concordante avec la clinique (hernies asymptomatiques fréquentes).",
    COFER, saisie=multiple("+Débord discal focal", "+Conflit avec la racine", "+Concordance avec la clinique", "Prise de contraste annulaire et abcès", "Fracture tassement")))
C(Carte("rad-irm2", "95-19", "imagerie", "Lecture d’une IRM de hernie", "single", 4,
    "Hernie L4-L5 postéro-latérale gauche : racine habituellement comprimée ?",
    ["L5 gauche"],
    ["Racine qui descend", "Foraminale : racine sus-jacente"],
    "Racine",
    "Une hernie postéro-latérale L4-L5 comprime habituellement la racine L5 (qui descend vers le foramen L5-S1) ; une hernie foraminale L4-L5 comprime la racine L4.",
    COFER, saisie=unique("+L5 gauche", "L4 gauche", "S1 gauche", "L5 droite")))

LOT.combos += [
    ("Radiculalgies", ["rad-signes", "rad-topo", "rad-urg", "rad-exam", "rad-ttt"]),
    ("Syndromes canalaires", ["rad-cc", "rad-cc-grav", "rad-cc-exam", "rad-formes", "rad-cc-ttt"]),
]

# --- variantes 2026-12 ---
C(Carte("rad-v-urg-vf", "095-06", "signes", "Radiculalgie : urgences", "truefalse", 5,
    "Radiculalgie : situations d’urgence, vrai ou faux ?",
    ["Queue de cheval, déficit moteur, hyperalgie"],
    ["Sphincters", "Force", "Morphine"],
    "Formes compliquées",
    "Urgences : syndrome de la queue de cheval (troubles sphinctériens, anesthésie en selle), sciatique paralysante (déficit moteur ≤ 3/5), sciatique hyperalgique résistante aux morphiniques. Elles imposent une IRM et un avis chirurgical en urgence. Fièvre, altération de l’état général ou cancer font évoquer une cause symptomatique.",
    COFER, saisie=vrai_faux("V Un déficit moteur coté 2/5 est une urgence | Un déficit moteur coté 2/5 relève d’une surveillance",
                            "V Une douleur résistante à la morphine est une urgence | Une douleur résistante à la morphine est banale",
                            "F La fièvre oriente vers une sciatique commune | La fièvre oriente vers une cause symptomatique")))
C(Carte("rad-v-cc-grav", "095-12", "signes", "Canal carpien sévère", "single", 6,
    "Canal carpien : signe de gravité imposant une chirurgie rapide ?",
    ["Amyotrophie thénarienne"],
    ["Pouce", "Muscle", "Axone"],
    "Atteinte motrice",
    "Signes de gravité d’un syndrome canalaire : déficit moteur, amyotrophie (thénarienne externe pour le canal carpien), déficit sensitif permanent, atteinte axonale à l’ENMG. Ils justifient une décompression chirurgicale sans délai pour éviter des séquelles.",
    COFER, saisie=unique("+Amyotrophie thénarienne", "Paresthésies nocturnes", "Signe de Tinel positif", "Réveils nocturnes")))
C(Carte("rad-v-ttt", "095-08", "prises-en-charge", "Sciatique commune : traitement", "truefalse", 5,
    "Sciatique commune non compliquée : vrai ou faux ?",
    ["Maintien de l’activité et antalgiques"],
    ["Repos", "AINS", "Kinésithérapie"],
    "Évolution favorable",
    "Sciatique commune : évolution favorable en 4 à 6 semaines dans la plupart des cas. Traitement : information rassurante, maintien des activités (pas de repos au lit), antalgiques, AINS sur une courte durée, kinésithérapie active. Corticoïdes oraux et infiltrations n’ont qu’une place limitée. La chirurgie se discute après 6-12 semaines d’échec.",
    COFER, saisie=vrai_faux("V L’évolution est souvent favorable en quelques semaines | L’évolution est le plus souvent chronique",
                            "V La chirurgie se discute après échec du traitement médical | La chirurgie est le traitement de première intention",
                            "F Le repos strict au lit est recommandé | Le maintien des activités est recommandé")))
C(Carte("rad-v-cc-ttt", "095-17", "prises-en-charge", "Canal carpien : traitement", "multi", 5,
    "Traitement de première intention d’un canal carpien non compliqué ?",
    ["Attelle nocturne, infiltration de corticoïde"],
    ["Poignet", "Nuit", "Injection"],
    "Conservateur",
    "Canal carpien non compliqué : attelle d’immobilisation nocturne du poignet en position neutre, infiltration de corticoïde dans le canal, prise en charge d’un facteur favorisant (hypothyroïdie, grossesse, diabète, polyarthrite). Chirurgie (libération du ligament annulaire) en cas d’échec ou de forme sévère.",
    COFER, saisie=multiple("+Attelle nocturne", "+Infiltration de corticoïde", "+Recherche d’une cause favorisante", "Chirurgie d’emblée", "Plâtre de trois mois")))
C(Carte("rad-v-plexo", "095-03", "maladies", "Plexopathies", "truefalse", 6,
    "Plexopathie : vrai ou faux ?",
    ["Déficit pluriradiculaire d’un membre"],
    ["Brachial", "Pancoast", "Radiothérapie"],
    "Territoire mixte",
    "Une plexopathie donne un déficit sensitivo-moteur d’un membre ne correspondant ni à une racine ni à un tronc nerveux. Plexus brachial : traumatisme (motard), syndrome de Pancoast-Tobias (cancer de l’apex avec Claude Bernard-Horner), Parsonage-Turner (douleur intense puis déficit), post-radique. Plexus lombosacré : diabète, hématome du psoas, tumeur pelvienne.",
    CEN, saisie=vrai_faux("V Un syndrome de Claude Bernard-Horner oriente vers un Pancoast | Un Horner écarte un cancer de l’apex",
                          "V Un hématome du psoas peut léser le plexus lombaire | Un hématome du psoas épargne le plexus lombaire",
                          "F Le déficit correspond à une racine | Le déficit touche plusieurs racines")))
C(Carte("rad-v-cc-diag", "095-10", "signes", "Diagnostic d’un canal carpien", "match", 5,
    "Associe chaque test à ce qu’il recherche dans le canal carpien.",
    ["Tinel : percussion ; Phalen : flexion"],
    ["Signe", "Médian", "Manœuvre"],
    "Tests cliniques",
    "Syndrome du canal carpien : paresthésies nocturnes des 3 premiers doigts et demi, réveillant le patient, soulagées en secouant la main. Signe de Tinel : paresthésies à la percussion du canal. Manœuvre de Phalen : paresthésies en flexion forcée du poignet pendant 1 minute. Déficit tardif : opposition du pouce.",
    COFER, saisie=appariement(("Tinel", "Percussion du canal"), ("Phalen", "Flexion maintenue du poignet"), ("Testing de l’opposant du pouce", "Recherche d’un déficit moteur"))))
C(Carte("rad-v-exam", "095-07", "imagerie", "Imagerie d’une radiculalgie", "single", 6,
    "Sciatique commune depuis 10 jours, sans signe d’alerte. Imagerie ?",
    ["Aucune imagerie"],
    ["Signes d’alerte", "IRM", "Délai"],
    "Pas d’emblée",
    "Sciatique commune sans drapeau rouge : pas d’imagerie d’emblée. L’IRM (ou à défaut le scanner) est indiquée en urgence en cas de forme compliquée ou de suspicion de cause symptomatique, et en dehors de l’urgence si un geste (infiltration, chirurgie) est envisagé ou après 6-8 semaines d’évolution défavorable. L’ENMG est utile en cas de doute sur une plexopathie ou une neuropathie.",
    COFER, saisie=unique("+Aucune imagerie", "IRM en urgence", "Scanner lombaire", "Radiographie du bassin")))
C(Carte("rad-v-cc-exam", "095-11", "biologie", "ENMG du canal carpien", "multi", 6,
    "Indications de l’ENMG dans un syndrome du canal carpien ?",
    ["Doute diagnostique, gravité, avant chirurgie"],
    ["Électrophysiologie", "Conduction", "Médian"],
    "Pas systématique",
    "Le diagnostic du canal carpien est clinique. L’ENMG est indiqué en cas de doute diagnostique (radiculopathie C6-C7, polyneuropathie), de signes de gravité, de forme atypique, et avant une chirurgie : il montre un ralentissement de conduction sensitive puis motrice du nerf médian au canal carpien.",
    COFER, saisie=multiple("+Doute avec une radiculopathie C7", "+Avant une chirurgie", "+Amyotrophie", "Forme typique avant l’attelle", "Suivi mensuel")))
C(Carte("rad-w-urg-hyperalg", "095-06", "signes", "Radiculalgie : urgences", "single", 6,
    "Sciatique résistante aux morphiniques : forme définie ?",
    ["Hyperalgique"],
    ["Opioïdes", "Douleur", "Hospitalisation"],
    "Forme compliquée",
    "La sciatique hyperalgique (douleur résistant aux antalgiques de palier 3) est une forme compliquée, comme la sciatique paralysante (déficit ≤ 3/5) et la queue de cheval : avis chirurgical urgent.",
    COFER, saisie=unique("+Hyperalgique", "Commune non compliquée", "Tronquée", "Chronique à bascule controlatérale")))
C(Carte("rad-w-cc-grav", "095-12", "signes", "Gravité d’un syndrome canalaire", "truefalse", 6,
    "Syndrome du canal carpien grave : vrai ou faux ?",
    ["Déficit moteur ou amyotrophie : chirurgie"],
    ["Thénar", "Opposition", "Permanent"],
    "Forme déficitaire",
    "Signes de gravité : hypoesthésie permanente, déficit moteur (court abducteur, opposant du pouce), amyotrophie thénarienne externe : indication chirurgicale rapide, sans attendre l’échec du traitement conservateur.",
    HAS_CC, saisie=vrai_faux("V L’amyotrophie thénarienne est un signe de gravité | L’amyotrophie thénarienne est banale",
                             "V Une hypoesthésie permanente est un signe de gravité | Une hypoesthésie permanente est rassurante",
                             "V La forme déficitaire relève de la chirurgie | La forme déficitaire relève de l’attelle")))
C(Carte("rad-w-ttt-repos", "095-08", "prises-en-charge", "Traitement d’une radiculalgie", "single", 6,
    "Sciatique commune : place du repos au lit ?",
    ["Non recommandé"],
    ["Activité", "Alitement", "Reprise"],
    "Maintien de l’activité",
    "Dans la sciatique commune, le repos au lit n’est pas recommandé : maintien des activités compatibles avec la douleur, antalgiques, AINS de courte durée ; les corticoïdes oraux ont un effet modeste.",
    HAS_LOMB, saisie=unique("+Non recommandé", "Strict pendant 3 semaines", "Recommandé 10 jours", "Exigé avant la kinésithérapie")))
C(Carte("rad-w-cc-attelle", "095-17", "prises-en-charge", "Traitement d’un syndrome canalaire", "single", 5,
    "Canal carpien non compliqué : traitement de première intention ?",
    ["Attelle nocturne"],
    ["Poignet", "Nuit", "Neutre"],
    "Orthèse",
    "Syndrome du canal carpien non compliqué : orthèse nocturne de repos du poignet en position neutre, infiltration de corticoïdes si échec, chirurgie (libération du nerf médian) en cas d’échec ou de forme grave.",
    HAS_CC, saisie=unique("+Attelle nocturne", "Chirurgie d’emblée", "Antibiothérapie", "Immobilisation plâtrée pendant 6 semaines")))
C(Carte("rad-w-plexo-pancoast", "095-03", "maladies", "Plexopathie", "single", 6,
    "Douleur de l’épaule irradiant au bord ulnaire, Horner homolatéral, fumeur : diagnostic ?",
    ["Syndrome de Pancoast-Tobias"],
    ["Apex", "Poumon", "C8-T1"],
    "Tumeur de l’apex",
    "Le syndrome de Pancoast-Tobias associe une névralgie C8-T1 (bord ulnaire), un syndrome de Claude Bernard-Horner et une lyse costale, par tumeur de l’apex pulmonaire envahissant le plexus brachial inférieur.",
    CEN, saisie=unique("+Syndrome de Pancoast-Tobias", "Syndrome du canal carpien", "Névralgie C5", "Syndrome de Guillain-Barré")))
C(Carte("rad-w-cc-signes", "095-10", "signes", "Diagnostic d’un syndrome canalaire", "single", 5,
    "Paresthésies nocturnes du pouce, de l’index et du majeur : nerf comprimé ?",
    ["Nerf médian"],
    ["Poignet", "Carpe", "Trois doigts"],
    "Canal carpien",
    "Le syndrome du canal carpien (compression du nerf médian au poignet) donne des paresthésies nocturnes des 3 premiers doigts, soulagées en secouant la main. Le nerf ulnaire donne des paresthésies des 4e et 5e doigts.",
    HAS_CC, saisie=unique("+Nerf médian", "Nerf ulnaire", "Nerf radial", "Nerf musculocutané")))
C(Carte("rad-w-exam-irm", "095-07", "imagerie", "Examens devant une radiculalgie", "single", 6,
    "Sciatique résistante après 6 semaines, chirurgie envisagée : imagerie ?",
    ["IRM lombaire"],
    ["Hernie", "Préopératoire", "Disque"],
    "Bilan chirurgical",
    "L’imagerie (IRM, ou scanner) est indiquée en urgence en cas de signe d’alerte, et sinon en cas de persistance malgré le traitement, si un geste (infiltration, chirurgie) est envisagé. Pas de radiographie systématique.",
    HAS_LOMB, saisie=unique("+IRM lombaire", "Radiographie du bassin", "Scintigraphie osseuse", "Échographie des parties molles")))
C(Carte("rad-w-cc-enmg", "095-11", "imagerie", "Examens devant un syndrome canalaire", "single", 6,
    "Canal carpien : examen à réaliser avant une chirurgie ?",
    ["ENMG"],
    ["Conduction", "Nerf", "Électrique"],
    "Confirmation",
    "L’électroneuromyogramme confirme le diagnostic, évalue la sévérité et élimine un diagnostic différentiel (radiculopathie C6-C7, polyneuropathie) avant une chirurgie ou en cas de doute.",
    HAS_CC, saisie=unique("+ENMG", "IRM du poignet", "Radiographie du poignet", "Scintigraphie osseuse")))
C(Carte("rad-w-etio-sympto", "095-04", "etiologies", "Étiologies des radiculalgies", "multi", 6,
    "Radiculalgie : signes orientant vers une cause symptomatique ?",
    ["Horaire inflammatoire, fièvre, amaigrissement, cancer"],
    ["Nuit", "Poids", "Terrain"],
    "Drapeaux rouges",
    "Une radiculalgie à horaire inflammatoire, nocturne, avec altération de l’état général, fièvre, antécédent de cancer, âge > 50 ans ou trajet non systématisé évoque une cause symptomatique (métastase, spondylodiscite, tumeur).",
    COFER, saisie=multiple("+Douleur nocturne", "+Amaigrissement", "+Antécédent de cancer", "Douleur calmée par le repos", "Effort de soulèvement déclenchant")))
C(Carte("rad-w-cc-etio", "095-14", "etiologies", "Étiologies des syndromes canalaires", "single", 6,
    "Canal carpien bilatéral chez une femme enceinte au 3e trimestre : cause ?",
    ["Rétention hydrique"],
    ["Œdème", "Grossesse", "Transitoire"],
    "Facteur favorisant",
    "La grossesse favorise le syndrome du canal carpien (rétention hydrosodée), souvent régressif après l’accouchement. Autres facteurs : hypothyroïdie, diabète, polyarthrite, amylose, dialyse, gestes répétés.",
    COFER, saisie=unique("+Rétention hydrique", "Hernie discale cervicale", "Sclérose en plaques", "Syndrome de Guillain-Barré")))
C(Carte("rad-w-defs", "095-01", "maladies", "Définitions", "single", 6,
    "Atteinte d’une racine nerveuse dans le canal rachidien ou le foramen : terme ?",
    ["Radiculopathie"],
    ["Racine", "Foramen", "Dermatome"],
    "Topographie radiculaire",
    "Radiculopathie : atteinte d’une racine (dermatome, myotome, réflexe). Plexopathie : atteinte du plexus (déficit pluriradiculaire d’un membre). Syndrome canalaire : compression d’un tronc nerveux dans un défilé ostéofibreux.",
    CEN, saisie=unique("+Radiculopathie", "Plexopathie", "Mononeuropathie", "Polyneuropathie")))
C(Carte("rad-w-formes-ulnaire", "095-15", "signes", "Formes topographiques", "single", 6,
    "Paresthésies des 4e et 5e doigts, amyotrophie hypothénarienne : site de compression le plus fréquent ?",
    ["Coude"],
    ["Ulnaire", "Gouttière", "Épitrochlée"],
    "Gouttière épitrochléo-olécrânienne",
    "Le nerf ulnaire est le plus souvent comprimé au coude (gouttière épitrochléo-olécrânienne) : paresthésies des 4e-5e doigts, puis déficit des interosseux. Le nerf médian est comprimé au canal carpien.",
    CEN, saisie=unique("+Coude", "Canal carpien", "Creux axillaire", "Tunnel tarsien")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("rad-u-l5", "095-15", "signes", "L5 ou fibulaire commun", "single", 5,
    "Pied tombant avec déficit de l’inversion du pied : atteinte ?",
    ["Radiculopathie L5"],
    ["Tibial postérieur", "Racine", "Lombaire"],
    "Topographie",
    "L’inversion du pied dépend du tibial postérieur (nerf tibial) : un pied tombant avec inversion conservée évoque une atteinte du fibulaire commun ; si l’inversion est aussi déficitaire, il s’agit d’une radiculopathie L5, souvent avec douleur radiculaire.",
    CEN, saisie=unique("+Radiculopathie L5", "Nerf fibulaire commun au col", "Nerf fémoral à l’aine", "Radiculopathie S1 isolée")))
C(Carte("rad-u-ulnaire", "095-15", "mecanismes", "Sites de compression ulnaire", "multi", 5,
    "Nerf ulnaire : sites de compression ?",
    ["Gouttière épitrochléo-olécrânienne", "Loge de Guyon"],
    ["Coude", "Poignet", "Hypothénar"],
    "Ulnaire",
    "Le nerf ulnaire se comprime surtout au coude (gouttière épitrochléo-olécrânienne, aggravation coude fléchi), plus rarement au poignet dans la loge de Guyon.",
    COFER, saisie=multiple("+Gouttière épitrochléo-olécrânienne", "+Loge de Guyon", "Canal carpien", "Col de la fibula", "Canal tarsien")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("rad-s-cc1", "095-10", "signes", "Test de Phalen", "single", 5,
    "Test de Phalen : manœuvre ?",
    ["Flexion forcée du poignet 1 minute"],
    ["Paresthésies", "Médian", "Provocation"],
    "Examen",
    "Canal carpien : paresthésies nocturnes des 3 premiers doigts et de la moitié latérale du 4e ; Phalen : paresthésies en flexion forcée du poignet pendant 1 minute ; Tinel : percussion du canal ; forme évoluée : faiblesse du court abducteur, amyotrophie thénarienne latérale.",
    COFER, saisie=unique("+Flexion forcée du poignet 1 minute", "Percussion du nerf ulnaire au coude", "Extension du coude contre résistance", "Rotation interne de l’épaule")))
C(Carte("rad-s-cc2", "095-10", "signes", "Forme évoluée", "single", 5,
    "Canal carpien évolué : signe moteur ?",
    ["Amyotrophie thénarienne latérale"],
    ["Pouce", "Court abducteur", "Déficit"],
    "Gravité",
    "Les formes évoluées associent un déficit du court abducteur du pouce et une amyotrophie thénarienne latérale : indication chirurgicale.",
    COFER, saisie=unique("+Amyotrophie thénarienne latérale", "Griffe cubitale", "Main tombante", "Amyotrophie hypothénarienne")))
C(Carte("rad-s-ccttt1", "095-17", "prises-en-charge", "Chirurgie du canal carpien", "single", 5,
    "Canal carpien : principe du traitement chirurgical ?",
    ["Section du ligament annulaire"],
    ["Rétinaculum", "Décompression", "Médian"],
    "Chirurgie",
    "Canal carpien non compliqué : attelle nocturne, infiltration de corticoïdes, prise en charge d’un facteur favorisant ; chirurgie (section du ligament annulaire antérieur du carpe, libération du nerf médian) si échec ou forme déficitaire.",
    HAS_CC, saisie=unique("+Section du ligament annulaire", "Transposition du nerf ulnaire", "Arthrodèse du poignet", "Ténotomie des fléchisseurs")))
C(Carte("rad-s-ccttt2", "095-17", "prises-en-charge", "Facteur favorisant", "single", 5,
    "Canal carpien bilatéral chez une femme : facteur favorisant endocrinien à rechercher ?",
    ["Hypothyroïdie"],
    ["TSH", "Myxœdème", "Infiltration"],
    "Cause",
    "Facteurs favorisants du canal carpien : grossesse, hypothyroïdie, diabète, acromégalie, polyarthrite rhumatoïde, amylose, gestes répétés ; leur prise en charge fait partie du traitement.",
    HAS_CC, saisie=unique("+Hypothyroïdie", "Hyperaldostéronisme", "Phéochromocytome", "Hypoparathyroïdie")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("rad-q-cc1", "095-14", "etiologies", "Canal carpien : terrain", "single", 4,
    "Canal carpien : terrain le plus fréquent ?",
    ["Femme vers la ménopause"],
    ["Âge", "Sexe", "Idiopathique"],
    "Terrain",
    "Le syndrome du canal carpien est le plus souvent idiopathique chez la femme vers la ménopause ; causes ou facteurs : grossesse (souvent régressif après l’accouchement), hypothyroïdie, diabète, dialyse, polyarthrite, gestes répétitifs.",
    HAS_CC, saisie=unique("+Femme vers la ménopause", "Homme jeune sportif de haut niveau", "Enfant d’âge scolaire", "Adolescente pratiquant la gymnastique")))
C(Carte("rad-q-cc2", "095-14", "etiologies", "Canal carpien : endocrinien", "multi", 5,
    "Causes endocriniennes ou métaboliques de canal carpien ?",
    ["Hypothyroïdie", "Diabète", "Acromégalie"],
    ["Bilan", "Hormones", "Infiltration"],
    "Causes",
    "Causes de canal carpien à rechercher : hypothyroïdie, diabète, acromégalie, amylose (dialyse), polyarthrite rhumatoïde, grossesse.",
    HAS_CC, saisie=multiple("+Hypothyroïdie", "+Diabète", "+Acromégalie", "Hyperkaliémie", "Insuffisance surrénale lente")))
C(Carte("rad-q-et1", "095-04", "etiologies", "NCB : cause commune", "single", 5,
    "Névralgie cervicobrachiale commune après 50 ans : cause la plus fréquente ?",
    ["Uncarthrose cervicale"],
    ["Foramen", "Dégénératif", "Arthrose"],
    "Cause",
    "Radiculalgies communes : hernie discale (sujet jeune, lombaire surtout), uncarthrose cervicale ou arthrose zygapophysaire (sujet plus âgé) ; un horaire inflammatoire, une fièvre, une altération de l’état général ou un trajet non systématisé évoquent une cause symptomatique.",
    COFER, saisie=unique("+Uncarthrose cervicale", "Métastase vertébrale", "Spondylodiscite", "Tumeur de l’apex")))
C(Carte("rad-q-et2", "095-04", "signes", "Drapeau rouge", "single", 5,
    "Radiculalgie avec douleur nocturne et altération de l’état général : orientation ?",
    ["Cause symptomatique"],
    ["Inflammatoire", "Néoplasie", "Infection"],
    "Orientation",
    "Douleur d’horaire inflammatoire, fièvre, amaigrissement, antécédent de cancer ou trajet non systématisé imposent de chercher une radiculalgie symptomatique (tumeur, infection).",
    HAS_LOMB, saisie=unique("+Cause symptomatique", "Hernie discale commune", "Lombalgie mécanique banale", "Trouble psychosomatique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("rad-j-urg1", "095-06", "signes", "Sciatique paralysante", "single", 5,
    "Sciatique avec déficit moteur côté à 2/5 : forme ?",
    ["Paralysante"],
    ["Motricité", "Chirurgie", "Urgence"],
    "Forme",
    "Urgences devant une radiculalgie : syndrome de la queue de cheval, forme paralysante (déficit < 3/5), forme hyperalgique (douleur résistant aux antalgiques de palier 3) ; fièvre, altération de l’état général ou antécédent de cancer font évoquer une cause symptomatique.",
    HAS_LOMB, saisie=unique("+Paralysante", "Hyperalgique", "Commune non compliquée", "Tronquée")))
C(Carte("rad-j-cc1", "095-12", "signes", "Canal carpien : test", "single", 5,
    "Canal carpien : signe d’atteinte motrice à rechercher ?",
    ["Déficit de l’opposition du pouce"],
    ["Thénar", "Court abducteur", "Médian"],
    "Gravité",
    "Signes de gravité d’un syndrome canalaire : déficit moteur, amyotrophie, déficit sensitif permanent ; ils justifient une décompression chirurgicale sans délai pour éviter des séquelles.",
    HAS_CC, saisie=unique("+Déficit de l’opposition du pouce", "Abolition du réflexe tricipital", "Griffe cubitale", "Main tombante")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("rad-h-def1", "095-01", "maladies", "Plexopathie : définition", "single", 5,
    "Déficit du membre supérieur ne correspondant ni à une racine ni à un tronc : terme ?",
    ["Plexopathie"],
    ["Brachial", "Territoire"],
    "Définition",
    "Syndrome canalaire : compression d’un tronc nerveux dans un défilé ostéo-fibreux (canal carpien). Radiculopathie : atteinte d’une racine dans le canal rachidien ou le foramen, territoire dermatomique. Plexopathie : atteinte du plexus, déficit ne correspondant ni à une racine ni à un tronc.",
    CEN, saisie=unique("+Plexopathie", "Radiculopathie", "Syndrome canalaire", "Polyneuropathie")))
C(Carte("rad-h-topo1", "095-02", "signes", "Radiculalgie L5", "single", 5,
    "Douleur de la face latérale de jambe jusqu’au dos du pied et gros orteil : racine ?",
    ["L5"],
    ["Releveurs", "Dermatome"],
    "Topographie",
    "L5 : face latérale de cuisse et de jambe, dos du pied jusqu’au gros orteil, déficit des releveurs (marche sur les talons), pas de réflexe spécifique. S1 : face postérieure, plante et bord latéral du pied, réflexe achilléen aboli. C6 : bord latéral du membre supérieur jusqu’au pouce, réflexe stylo-radial.",
    COFER, saisie=unique("+L5", "S1", "L4", "L3")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("rad-d-cc1", "095-11", "biologie", "Bilan d’un canal carpien", "multi", 4,
    "Canal carpien : examens biologiques orientés vers une cause ?",
    ["Glycémie, TSH"],
    ["Diabète", "Hypothyroïdie"],
    "Terrain",
    "Canal carpien : diagnostic clinique ; ENMG si doute, gravité ou avant chirurgie (ralentissement de conduction sensitive puis motrice du médian au canal carpien) ; échographie (nerf épaissi). Biologie orientée vers une cause : glycémie, TSH, selon le contexte facteur rhumatoïde ou électrophorèse.",
    HAS_CC, saisie=multiple("+Glycémie", "+TSH", "Troponine", "Lipase", "D-dimères")))
C(Carte("rad-d-cc2", "095-11", "imagerie", "Échographie du médian", "single", 5,
    "Canal carpien : signe échographique ?",
    ["Nerf médian épaissi"],
    ["Section", "Rétinaculum"],
    "Calibre",
    "L’échographie peut montrer un nerf médian épaissi en amont du canal ; l’ENMG confirme le ralentissement de conduction.",
    HAS_CC, saisie=unique("+Nerf médian épaissi", "Calcification du ligament", "Épanchement articulaire du poignet", "Fracture du scaphoïde")))
C(Carte("rad-d-plexo1", "095-03", "signes", "Parsonage-Turner", "single", 4,
    "Douleur intense de l’épaule puis amyotrophie et déficit : diagnostic ?",
    ["Parsonage-Turner"],
    ["Névralgie amyotrophiante", "Plexus brachial"],
    "Séquence",
    "Plexopathie : déficit sensitivo-moteur d’un membre ne correspondant ni à une racine ni à un tronc. Causes : Parsonage-Turner (névralgie amyotrophiante, douleur intense puis déficit), Pancoast-Tobias (tumeur de l’apex, plexus inférieur, bord ulnaire, Horner, lyse costale), radique, tumeur pelvienne pour le plexus lombosacré.",
    CEN, saisie=unique("+Parsonage-Turner", "Capsulite rétractile", "Tendinopathie de la coiffe", "Sclérose latérale amyotrophique")))
C(Carte("rad-d-ttt1", "095-08", "prises-en-charge", "Échec du traitement de la sciatique", "single", 4,
    "Sciatique commune rebelle aux antalgiques : option suivante ?",
    ["Infiltration épidurale"],
    ["Échec", "Rachis"],
    "Étape",
    "Sciatique commune : maintien de l’activité, antalgiques, AINS courts, opioïdes faibles si besoin ; corticoïdes oraux d’effet modeste ; infiltration épidurale en cas d’échec (place limitée) ; chirurgie en urgence si signes de gravité, programmée si échec prolongé.",
    COFER, saisie=unique("+Infiltration épidurale", "Repos strict au lit", "Corticothérapie au long cours", "Chirurgie immédiate")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("rad-b-can2", "095-13", "maladies", "Amyotrophie pure", "single", 5,
    "Amyotrophie de la main sans trouble sensitif : diagnostic à évoquer ?",
    ["Sclérose latérale amyotrophique"],
    ["Fasciculations", "Motoneurone"],
    "Différentiel",
    "Une amyotrophie sans trouble sensitif, avec fasciculations, oriente vers une SLA.",
    CEN, saisie=unique("+Sclérose latérale amyotrophique", "Syndrome du canal carpien", "Neuropathie ulnaire au coude", "Radiculopathie C6")))
C(Carte("rad-b-ex1", "095-07", "imagerie", "IRM de la sciatique", "single", 4,
    "Sciatique commune : indication de l’IRM ?",
    ["Persistance au-delà de 6-8 semaines"],
    ["Hernie", "Chirurgie"],
    "Délai",
    "Radiculalgie : pas d’imagerie d’emblée ; IRM (ou scanner) en urgence en cas de forme compliquée (déficit, syndrome de la queue de cheval, hyperalgie), et sinon en cas de persistance malgré le traitement après 6-8 semaines d’évolution défavorable, si un geste est envisagé. Les radiographies standard n’apportent rien au diagnostic de hernie. L’ENMG est utile en cas de doute sur une plexopathie ou une neuropathie.",
    HAS_LOMB, saisie=unique("+Persistance au-delà de 6-8 semaines", "Dès le premier jour", "Après 1 an", "Après 2 jours")))
C(Carte("rad-b-ex2", "095-07", "imagerie", "Radiographies et hernie", "single", 5,
    "Hernie discale : apport des radiographies standard ?",
    ["Aucun"],
    ["Disque", "Imagerie"],
    "Apport",
    "Les radiographies standard ne montrent pas la hernie.",
    HAS_LOMB, saisie=unique("+Aucun", "Diagnostic de certitude", "Recherche de déficit", "Bilan préopératoire suffisant")))
C(Carte("rad-b-ex3", "095-07", "imagerie", "ENMG", "single", 5,
    "Radiculalgie atypique, doute sur une plexopathie : examen ?",
    ["ENMG"],
    ["Topographie", "Conduction"],
    "Électrophysiologie",
    "L’ENMG localise l’atteinte (racine, plexus, tronc) en cas de doute.",
    CEN, saisie=unique("+ENMG", "Radiographie du bassin", "Scintigraphie osseuse", "Échographie abdominale")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("rad-n-dif1", "095-05", "signes", "Douleur projetée", "single", 4,
    "Lombalgie irradiant à la fesse sans trajet dermatomal : nature ?",
    ["Douleur projetée"],
    ["Non radiculaire", "Genou"],
    "Différentiel",
    "Diagnostics différentiels des radiculalgies : lombalgie avec irradiation sans trajet précis (douleurs projetées non radiculaires), coxopathie, neuropathie tronculaire (méralgie, nerf fibulaire), claudication artérielle, sacro-iliite.",
    COFER, saisie=unique("+Douleur projetée", "Sciatique L5", "Cruralgie L4", "Névralgie S1")))
C(Carte("rad-n-dif2", "095-05", "signes", "Claudication artérielle", "single", 5,
    "Douleur du mollet à la marche, calmée à l’arrêt debout : origine ?",
    ["Artérielle"],
    ["Pouls", "IPS"],
    "Différentiel",
    "La claudication artérielle cède à l’arrêt debout ; la claudication neurogène (canal lombaire étroit) cède assis ou penché en avant.",
    HAS_LOMB, saisie=unique("+Artérielle", "Neurogène", "Radiculaire L5", "Psychogène")))
C(Carte("rad-n-can1", "095-16", "signes", "Méralgie paresthésique", "single", 4,
    "Paresthésies de la face latérale de cuisse avec ceinture serrée : diagnostic ?",
    ["Méralgie paresthésique"],
    ["Cutané latéral", "Grossesse"],
    "Diagnostic",
    "Autres syndromes canalaires : méralgie paresthésique (nerf cutané latéral de la cuisse : obésité, grossesse, ceinture serrée), canal de Guyon (atteinte ulnaire distale épargnant le dos de la main), canal tarsien (nerf tibial), névrome de Morton (entre 3e et 4e métatarsiens), nerf ulnaire au coude.",
    CEN, saisie=unique("+Méralgie paresthésique", "Cruralgie", "Sciatique", "Névrome de Morton")))
C(Carte("rad-n-can2", "095-16", "signes", "Canal de Guyon", "single", 5,
    "Atteinte ulnaire épargnant la sensibilité du dos de la main : site ?",
    ["Canal de Guyon"],
    ["Poignet", "Rameau dorsal"],
    "Site",
    "Au canal de Guyon (poignet), le rameau cutané dorsal, né plus haut, est épargné : la sensibilité du dos de la main est conservée.",
    CEN, saisie=unique("+Canal de Guyon", "Gouttière épitrochléo-olécrânienne", "Canal carpien", "Plexus brachial")))
C(Carte("rad-n-can3", "095-16", "signes", "Névrome de Morton", "single", 4,
    "Douleur plantaire entre 3e et 4e métatarsiens : diagnostic ?",
    ["Névrome de Morton"],
    ["Interdigital", "Chaussures"],
    "Diagnostic",
    "Le névrome de Morton est une compression du nerf interdigital, typiquement entre 3e et 4e métatarsiens.",
    COFER, saisie=unique("+Névrome de Morton", "Syndrome du canal tarsien", "Fracture de fatigue", "Hallux valgus")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("rad-r-irm1", "095-18", "imagerie", "Hernie discale en IRM", "match", 5,
    "Associer terme IRM et définition",
    ["Associer"],
    ["Disque", "T2"],
    "Sémiologie",
    "Disque dégénératif en hyposignal T2 ; protrusion : débord à base large ; extrusion : débord à base étroite, refoulant la racine ; exclusion (séquestration) : fragment libre ; hernies asymptomatiques fréquentes, d’où la confrontation à la clinique.",
    COFER, saisie=appariement(("Protrusion", "Base large"), ("Extrusion", "Base étroite"), ("Fragment libre", "Exclusion"), ("Disque dégénératif", "Hyposignal T2"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("rad-o-her1", "095-19", "imagerie", "Hernie discale et racine comprimée", "match", 4,
    "Hernie discale L4-L5 et racine comprimée : appariez.",
    ["Appariement"],
    ["Foramen", "Récessus"],
    "Topographie",
    "Hernie postéro-latérale L4-L5 : comprime la racine L5 qui descend vers le foramen L5-S1. Hernie foraminale L4-L5 : comprime la racine L4. Hernie postéro-latérale L5-S1 : racine S1.",
    COFER, saisie=appariement(("Postéro-latérale L4-L5", "L5"), ("Foraminale L4-L5", "L4"), ("Postéro-latérale L5-S1", "S1"))))
C(Carte("rad-o-her2", "095-19", "imagerie", "Hernie foraminale", "unique", 4,
    "Hernie foraminale L4-L5 en IRM : racine comprimée ?",
    ["L4"],
    ["Foramen", "Émergence"],
    "Foraminale",
    "Dans le foramen L4-L5 émerge la racine L4 : une hernie foraminale ou extra-foraminale L4-L5 la comprime, alors qu’une hernie postéro-latérale L4-L5 comprime la racine L5 qui descend vers le foramen L5-S1.",
    COFER, saisie=unique("+L4", "L5", "S1", "L3")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("rad-i-can1", "095-09", "mecanismes", "Physiopathologie des syndromes canalaires", "order", 4,
    "Compression nerveuse canalaire : évolution des lésions ?",
    ["Ischémie du nerf", "Démyélinisation", "Perte axonale"],
    ["Défilé", "Conduction"],
    "Étapes",
    "La compression dans un défilé provoque une ischémie du nerf (paresthésies réversibles), puis une démyélinisation (ralentissement de conduction), puis une perte axonale (dénervation, amyotrophie, déficit moteur).",
    CEN, saisie=ordre("Ischémie du nerf", "Démyélinisation", "Perte axonale")))
C(Carte("rad-i-can2", "095-09", "signes", "Syndrome canalaire évolué", "match", 4,
    "Stade de compression et traduction : appariez.",
    ["Appariement"],
    ["EMG", "Nerf"],
    "Traduction",
    "Ischémie : paresthésies réversibles, nocturnes. Démyélinisation : ralentissement de conduction à l’EMG. Perte axonale : dénervation, amyotrophie (éminence thénar dans le canal carpien).",
    COFER, saisie=appariement(("Ischémie", "Paresthésies réversibles"), ("Démyélinisation", "Ralentissement de conduction"), ("Perte axonale", "Amyotrophie"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("rad-p-cc1", "095-14", "etiologies", "Causes du canal carpien", "multiple", 3,
    "Canal carpien : causes à rechercher ?",
    ["Grossesse", "Hypothyroïdie", "Polyarthrite rhumatoïde", "Gestes répétitifs"],
    ["Main", "Médian"],
    "Étiologies",
    "Causes à rechercher : grossesse (souvent régressif après l’accouchement), hypothyroïdie, diabète, acromégalie, amylose, polyarthrite rhumatoïde, séquelle de fracture du poignet, gestes répétitifs (maladie professionnelle, tableau 57).",
    HAS_CC, saisie=multiple("+Grossesse", "+Hypothyroïdie", "+Polyarthrite rhumatoïde", "+Gestes répétitifs", "Hypercholestérolémie", "Asthme")))
C(Carte("rad-p-cc2", "095-17", "prises-en-charge", "Canal carpien non compliqué", "order", 3,
    "Canal carpien non compliqué : ordonnez la stratégie.",
    ["Traiter un facteur favorisant", "Attelle nocturne", "Infiltration de corticoïde", "Libération chirurgicale si échec"],
    ["Main", "Médian"],
    "Stratégie",
    "Prise en charge d’un facteur favorisant, attelle nocturne de repos, infiltration de corticoïde, puis libération chirurgicale du nerf médian si échec, ou d’emblée en cas de signes de gravité (déficit moteur, amyotrophie, déficit sensitif permanent).",
    HAS_CC, saisie=ordre("Traiter un facteur favorisant", "Attelle nocturne", "Infiltration de corticoïde", "Libération chirurgicale si échec")))
C(Carte("rad-p-cc3", "095-17", "prises-en-charge", "Chirurgie d’emblée", "unique", 4,
    "Canal carpien : signe imposant la chirurgie d’emblée ?",
    ["Amyotrophie thénarienne"],
    ["Main", "Gravité"],
    "Gravité",
    "Les signes de gravité (amyotrophie thénarienne, déficit moteur, déficit sensitif permanent) imposent une libération chirurgicale d’emblée.",
    HAS_CC, saisie=unique("+Amyotrophie thénarienne", "Paresthésies nocturnes", "Signe de Tinel positif", "Grossesse en cours")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("rad-n2-top1", "095-02", "signes", "Topographie radiculaire", "match", 3,
    "Racine et territoire douloureux : appariez.",
    ["Appariement"],
    ["Racine", "Dermatome"],
    "Topographie",
    "L5 : face latérale de jambe au dos du pied et gros orteil. S1 : face postérieure de jambe, plante et bord latéral du pied. L4 (cruralgie) : face antérieure de cuisse et jambe. C6 : bord latéral du membre supérieur jusqu’au pouce. C7 : face postérieure jusqu’au majeur. C8 : bord médial jusqu’au 5e doigt.",
    COFER, saisie=appariement(("L5", "Dos du pied"), ("S1", "Bord latéral du pied"), ("C6", "Pouce"), ("C8", "Cinquième doigt"))))
C(Carte("rad-n2-top2", "095-15", "signes", "Inversion du pied", "unique", 4,
    "Pied tombant : signe distinguant L5 d’une paralysie fibulaire ?",
    ["Inversion du pied déficitaire"],
    ["Racine", "Pied"],
    "Topographie",
    "L’inversion du pied dépend du tibial postérieur innervé par le nerf tibial (racine L5) : déficitaire dans une atteinte L5, préservée dans une paralysie fibulaire commune (compression au col de la fibula, jambes croisées), qui ne s’accompagne pas d’une douleur radiculaire.",
    CEN, saisie=unique("+Inversion du pied déficitaire", "Abolition du réflexe achilléen", "Hypoesthésie du dos du pied", "Steppage à la marche")))
C(Carte("rad-n2-eti1", "095-04", "etiologies", "Radiculalgie symptomatique", "multiple", 3,
    "Radiculalgie : drapeaux rouges d’une cause symptomatique ?",
    ["Altération de l’état général", "Douleur nocturne inflammatoire", "Trajet non systématisé", "Antécédent de cancer"],
    ["Racine", "Alerte"],
    "Drapeaux rouges",
    "Fièvre, altération de l’état général, douleur nocturne inflammatoire, trajet non systématisé, antécédent de cancer, âge > 50 ans ou sujet jeune, immunodépression imposent de chercher une radiculalgie symptomatique (tumeur, infection, fracture) plutôt qu’une hernie discale ou une arthrose zygapophysaire.",
    HAS_LOMB, saisie=multiple("+Altération de l’état général", "+Douleur nocturne inflammatoire", "+Trajet non systématisé", "+Antécédent de cancer", "Douleur mécanique impulsive", "Signe de Lasègue à 60°")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("rad-q2-urg1", "095-06", "prises-en-charge", "Radiculalgie : drapeaux rouges", "multiple", 3,
    "Radiculalgie : signes imposant un avis urgent ?",
    ["Déficit moteur", "Troubles sphinctériens", "Douleur résistant au palier 3", "Antécédent de cancer"],
    ["Nerf", "Gravité"],
    "Urgence",
    "Urgence : déficit moteur (≤ 3/5 ou progressif), troubles sphinctériens ou sexuels (queue de cheval), radiculalgie hyperalgique résistant aux antalgiques de palier 3 : avis chirurgical en urgence. Fièvre, altération de l’état général, antécédent de cancer font évoquer une cause symptomatique.",
    HAS_LOMB, saisie=multiple("+Déficit moteur", "+Troubles sphinctériens", "+Douleur résistant au palier 3", "+Antécédent de cancer", "Signe de Lasègue à 60°", "Douleur calmée par le repos")))
C(Carte("rad-q2-grv1", "095-12", "prises-en-charge", "Syndrome canalaire grave", "truefalse", 3,
    "Syndrome canalaire avec signes de gravité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Séquelles"],
    "Gravité",
    "Signes de gravité : déficit moteur, amyotrophie (thénarienne latérale pour le médian), troubles sensitifs permanents, atteinte axonale à l’ENMG. Ils justifient une chirurgie de libération sans attendre l’échec du traitement conservateur, pour éviter des séquelles.",
    HAS_CC, saisie=vrai_faux("V Amyotrophie : chirurgie rapide | Amyotrophie : attelle prolongée", "V Atteinte axonale : signe de gravité | Atteinte axonale : sans portée", "V Sans attendre l’échec du conservateur | Après 6 mois de traitement conservateur")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("rad-r2-ple1", "095-03", "signes", "Plexopathie", "truefalse", 3,
    "Plexopathie : clinique et causes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Membre"],
    "Plexus",
    "Une plexopathie donne un déficit sensitivo-moteur d’un membre ne correspondant ni à une racine ni à un tronc nerveux (déficit pluriradiculaire). Syndrome de Pancoast-Tobias : tumeur de l’apex pulmonaire envahissant le plexus brachial inférieur (C8-T1, bord ulnaire) + Claude Bernard-Horner. Tumeur pelvienne pour le plexus lombosacré.",
    CEN, saisie=vrai_faux("V Déficit pluriradiculaire d’un membre | Déficit d’une racine isolée", "V Pancoast : plexus brachial inférieur | Pancoast : plexus brachial supérieur", "V Bord ulnaire atteint | Pouce atteint en premier")))
C(Carte("rad-r2-def1", "095-01", "maladies", "Canal, racine ou plexus", "match", 2,
    "Nerf, racine, plexus, terme et définition : appariez.",
    ["Appariement"],
    ["Nerf", "Définition"],
    "Définitions",
    "Syndrome canalaire : compression d’un tronc nerveux dans un défilé anatomique ostéo-fibreux (canal carpien). Radiculopathie : atteinte d’une racine, déficit dans le territoire d’un dermatome et d’un myotome. Plexopathie : déficit pluriradiculaire d’un membre, ne correspondant ni à une racine ni à un tronc.",
    CEN, saisie=appariement(("Syndrome canalaire", "Tronc nerveux dans un défilé"), ("Radiculopathie", "Territoire d’un dermatome"), ("Plexopathie", "Déficit pluriradiculaire"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("rad-w2-dd1", "095-05", "maladies", "Différentiels des radiculalgies", "match", 3,
    "Associer chaque diagnostic différentiel d’une sciatique à son indice.",
    ["Appariement"],
    ["Jambe", "Racine"],
    "Différentiels",
    "Diagnostics différentiels des radiculalgies : douleur référée (lombalgie avec irradiation sans trajet précis), canal lombaire étroit (la claudication neurogène), neuropathie tronculaire (nerf fibulaire au col de la fibula), coxopathie, artériopathie, méralgie paresthésique.",
    COFER, saisie=appariement(("Douleur référée", "Irradiation sans trajet précis"), ("Canal lombaire étroit", "Claudication neurogène"), ("Atteinte du nerf fibulaire", "Compression au col de la fibula"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("rad-x2-irm1", "095-18", "imagerie", "IRM de la hernie discale", "truefalse", 2,
    "Hernie discale en IRM : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Disque", "Racine"],
    "IRM",
    "IRM : hernie discale en hyposignal T2 refoulant la racine ; formes : protrusion, extrusion, séquestration (fragment libre). Les hernies asymptomatiques sont fréquentes : l’imagerie n’est interprétée qu’en lien avec la clinique.",
    HAS_LOMB, saisie=vrai_faux("V Hernies asymptomatiques fréquentes | Hernies asymptomatiques exceptionnelles", "V Séquestration : fragment libre | Séquestration : disque intact", "V Confrontation à la clinique | Image suffisante sans clinique")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("rad-z2-cc1", "095-10", "prises-en-charge", "Canal carpien évolué", "unique", 2,
    "Canal carpien avec amyotrophie thénarienne : conduite ?",
    ["Chirurgie de libération"],
    ["Main", "Nerf"],
    "Indication",
    "Canal carpien : paresthésies nocturnes réveillant le patient puis hypoesthésie ; faiblesse du court abducteur et amyotrophie thénarienne = forme déficitaire : EMG et indication chirurgicale (libération du nerf médian).",
    HAS_CC, saisie=unique("+Chirurgie de libération", "Attelle nocturne prolongée", "Abstention", "Infiltration répétée")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("rad-a3-cc1", "095-14", "etiologies", "Canal carpien : causes", "multiple", 2,
    "Canal carpien : causes générales à rechercher ?",
    ["Hypothyroïdie", "Amylose", "Séquelle de fracture du poignet"],
    ["Médian", "Paresthésies"],
    "Causes",
    "Causes de canal carpien : idiopathique (femme vers la ménopause), grossesse (souvent régressif après l’accouchement), hypothyroïdie, diabète, acromégalie, amylose (transthyrétine, dialyse), polyarthrite rhumatoïde, séquelle de fracture du poignet ; maladie professionnelle.",
    HAS_CC, saisie=multiple("+Hypothyroïdie", "+Amylose", "+Séquelle de fracture du poignet", "Hypokaliémie", "Hyperthyroïdie fruste")))
C(Carte("rad-a3-c7", "095-02", "signes", "Radiculalgie C7", "unique", 2,
    "Douleur face postérieure du bras jusqu’au majeur : racine ?",
    ["C7"],
    ["Cervical", "Bras"],
    "Racine",
    "C5 : moignon de l’épaule ; C6 : face antérieure du bras jusqu’au pouce (stylo-radial) ; C7 : face postérieure jusqu’au majeur, déficit du triceps (tricipital) ; C8 : bord ulnaire jusqu’aux 4e-5e doigts (cubito-pronateur). L4 : face antérieure de cuisse ; L5 : dos du pied jusqu’au gros orteil, déficit des releveurs ; S1 : plante, achilléen.",
    COFER, saisie=unique("+C7", "C5", "C6", "C8")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("rad-b3-grav1", "095-12", "signes", "Canal carpien : signes de gravité", "multiple", 2,
    "Canal carpien : signes de gravité ?",
    ["Amyotrophie thénarienne", "Déficit sensitif permanent", "Dénervation à l’ENMG"],
    ["Médian", "Main"],
    "Gravité",
    "Signes de gravité d’un syndrome canalaire : déficit moteur, amyotrophie (thénarienne latérale pour le médian), déficit sensitif permanent, dénervation à l’ENMG. Ils justifient une décompression chirurgicale sans délai pour éviter des séquelles.",
    HAS_CC, saisie=multiple("+Amyotrophie thénarienne", "+Déficit sensitif permanent", "+Dénervation à l’ENMG", "Paresthésies nocturnes", "Signe de Tinel positif")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("rad-c3-irm1", "095-07", "imagerie", "Radiculalgie : imagerie urgente", "multiple", 2,
    "Radiculalgie lombaire : indications d’IRM en urgence ?",
    ["Déficit moteur", "Troubles sphinctériens", "Suspicion de cause tumorale"],
    ["Sciatique", "IRM"],
    "Urgence",
    "Radiculalgie commune : pas d’imagerie d’emblée ; IRM indiquée en urgence en cas de forme compliquée (queue de cheval, déficit moteur, hyperalgique), de suspicion de cause symptomatique (drapeaux rouges), et en dehors de l’urgence si un geste est envisagé ou en cas de persistance malgré le traitement après 6-8 semaines ; les radiographies standard n’apportent rien au diagnostic de hernie.",
    HAS_LOMB, saisie=multiple("+Déficit moteur", "+Troubles sphinctériens", "+Suspicion de cause tumorale", "Sciatique commune de 10 jours", "Lombalgie commune")))
C(Carte("rad-c3-fib1", "095-15", "signes", "Paralysie fibulaire vs L5", "truefalse", 3,
    "Pied tombant : paralysie fibulaire ou L5, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pied", "Nerf"],
    "Différentiel",
    "Paralysie du nerf fibulaire commun (compression au col de la fibula, jambes croisées) : déficit de la flexion dorsale et de l’éversion, inversion conservée ; l’inversion du pied dépend du tibial postérieur innervé par le nerf tibial, déficitaire dans la radiculopathie L5 qui s’accompagne d’une douleur radiculaire. Nerf ulnaire au coude : paresthésies des 4e-5e doigts puis déficit des interosseux. Méralgie paresthésique : nerf cutané latéral de la cuisse.",
    COFER, saisie=vrai_faux("V L5 : inversion déficitaire | L5 : inversion conservée", "V Fibulaire : jambes croisées | Fibulaire : hernie discale", "V L5 : douleur radiculaire | L5 : indolore")))
C(Carte("rad-c3-cc1", "095-17", "etiologies", "Canal carpien : facteurs favorisants", "multiple", 2,
    "Syndrome du canal carpien : facteurs favorisants à traiter ?",
    ["Hypothyroïdie", "Gestes répétés", "Polyarthrite rhumatoïde"],
    ["Poignet", "Nerf"],
    "Facteurs",
    "Syndrome du canal carpien non compliqué : attelle nocturne, infiltration de corticoïde, chirurgie (section du ligament annulaire) si échec ou d’emblée en cas de signes de gravité (amyotrophie thénarienne, déficit sensitif permanent) ; rechercher les facteurs favorisants (hypothyroïdie, diabète, grossesse, polyarthrite rhumatoïde, gestes répétés), leur prise en charge fait partie du traitement.",
    HAS_CC, saisie=multiple("+Hypothyroïdie", "+Gestes répétés", "+Polyarthrite rhumatoïde", "Hernie cervicale C8", "Hypercholestérolémie")))
C(Carte("rad-c3-def1", "095-01", "signes", "Syndrome canalaire : exemples", "multiple", 1,
    "Syndromes canalaires du membre supérieur ?",
    ["Canal carpien", "Nerf ulnaire au coude", "Canal de Guyon"],
    ["Douleur", "Compression"],
    "Exemples",
    "Syndrome canalaire : compression d’un tronc nerveux dans un défilé anatomique ostéo-fibreux (canal carpien, gouttière ulnaire au coude, canal de Guyon) ; radiculopathie : atteinte d’une racine ; plexopathie : atteinte du plexus.",
    CEN, saisie=multiple("+Canal carpien", "+Nerf ulnaire au coude", "+Canal de Guyon", "Névralgie cervicobrachiale C6", "Syndrome du canal tarsien")))
C(Carte("rad-c3-enmg1", "095-11", "imagerie", "Canal carpien : ENMG", "unique", 2,
    "Canal carpien : anomalie attendue à l’ENMG ?",
    ["Ralentissement sensitif au poignet"],
    ["ENMG", "Médian"],
    "Conduction",
    "Canal carpien : diagnostic clinique ; l’électroneuromyogramme confirme le diagnostic (il montre un ralentissement de conduction sensitive du médian au poignet), évalue la gravité, élimine un diagnostic différentiel ; indiqué avant chirurgie ; biologie orientée vers une cause (glycémie, TSH, selon le contexte facteur rhumatoïde) ; échographie : nerf médian épaissi.",
    HAS_CC, saisie=unique("+Ralentissement sensitif au poignet", "Bloc de conduction au coude", "Potentiels de fibrillation diffus", "Atteinte radiculaire C8 avec dénervation")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("rad-d3-diff1", "095-13", "maladies", "Canal carpien : différentiels", "multiple", 2,
    "Canal carpien : diagnostics différentiels ?",
    ["Radiculopathie C6-C7", "Syringomyélie", "Ténosynovite de De Quervain"],
    ["Main", "Nerf"],
    "Différentiels",
    "Différentiels d’un syndrome du canal carpien : radiculopathie C6-C7 (douleur cervicale), polyneuropathie (atteinte distale bilatérale), sclérose latérale amyotrophique ou syringomyélie (amyotrophie sans trouble sensitif), ténosynovite de De Quervain, rhizarthrose.",
    COFER, saisie=multiple("+Radiculopathie C6-C7", "+Syringomyélie", "+Ténosynovite de De Quervain", "Maladie de Dupuytren", "Hallux valgus")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("rad-e3-dd1", "095-05", "maladies", "Sciatique : différentiels", "match", 2,
    "Indice et diagnostic différentiel d’une sciatique : appariez.",
    ["Appariement"],
    ["Jambe", "Douleur"],
    "Différentiels",
    "Diagnostics différentiels d’une radiculalgie : coxopathie (douleur inguinale, rotation interne limitée), sacro-iliite, artériopathie (claudication calmée à l’arrêt debout, pouls abolis), méralgie paresthésique (face latérale de cuisse, nerf cutané latéral), syndrome du piriforme, tendinopathie du moyen fessier, douleur projetée lombaire (sans trajet dermatomal).",
    COFER, saisie=appariement(("Douleur inguinale, rotation interne limitée", "Coxopathie"), ("Paresthésies de la face latérale de cuisse", "Méralgie paresthésique"), ("Claudication calmée à l’arrêt debout", "Artériopathie"), ("Douleur trochantérienne latérale", "Tendinopathie du moyen fessier"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("rad-f3-cc1", "095-14", "etiologies", "Canal carpien : causes locales", "multiple", 2,
    "Canal carpien : causes locales ?",
    ["Ténosynovite rhumatoïde", "Séquelle de fracture du radius", "Microtraumatismes professionnels"],
    ["Poignet", "Nerf"],
    "Causes locales",
    "Causes du syndrome du canal carpien : idiopathique (femme vers la ménopause), locales (fracture du radius distal, ténosynovite : polyarthrite rhumatoïde, kyste, arthrose, chondrocalcinose, microtraumatismes professionnels), générales (grossesse, hypothyroïdie, diabète, acromégalie, amylose, dialyse).",
    COFER, saisie=multiple("+Ténosynovite rhumatoïde", "+Séquelle de fracture du radius", "+Microtraumatismes professionnels", "Hernie discale cervicale", "Hypertension")))
C(Carte("rad-f3-cerv1", "095-02", "signes", "Névralgie cervico-brachiale : C8", "unique", 2,
    "Douleur du bord ulnaire de la main jusqu’à l’auriculaire : racine ?",
    ["C8"],
    ["Bras", "Racine"],
    "Racine",
    "Radiculalgies : L5 (face latérale de jambe, dos du pied, gros orteil, releveurs), S1 (face postérieure, plante, bord latéral du pied, achilléen) ; cervicales : C5 (moignon de l’épaule), C6 (pouce, stylo-radial), C7 (majeur, tricipital), C8 (auriculaire, bord ulnaire, cubito-pronateur) ; douleur dermatomique, impulsive à la toux.",
    CEN, saisie=unique("+C8", "C5", "C6", "C7")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("rad-g3-cub1", "095-10", "signes", "Nerf ulnaire au coude : signes", "multiple", 2,
    "Atteinte du nerf ulnaire au coude : signes ?",
    ["Paresthésies du 5e doigt", "Signe de Froment", "Amyotrophie du premier espace"],
    ["Coude", "Nerf"],
    "Signes",
    "Syndrome du canal cubital (nerf ulnaire au coude) : paresthésies des 4e et 5e doigts, signe de Tinel au coude, déficit des interosseux (signe de Froment, griffe ulnaire), amyotrophie de la loge hypothénar et du 1er espace interosseux ; ENMG pour confirmer.",
    CEN, saisie=multiple("+Paresthésies du 5e doigt", "+Signe de Froment", "+Amyotrophie du premier espace", "Paresthésies du pouce", "Signe de Phalen")))
C(Carte("rad-g3-urg1", "095-06", "prises-en-charge", "Sciatique paralysante : délai", "unique", 3,
    "Sciatique paralysante : conduite ?",
    ["IRM et avis chirurgical urgents"],
    ["Rachis", "Urgence"],
    "Conduite",
    "Radiculalgie : urgences : syndrome de la queue de cheval (troubles sphinctériens, anesthésie en selle), déficit moteur ≤ 3/5 (sciatique paralysante), sciatique hyperalgique résistante aux morphiniques ; conduite : IRM en urgence et avis chirurgical rapide (décompression).",
    HAS_LOMB, saisie=unique("+IRM et avis chirurgical urgents", "Infiltration et contrôle à 6 semaines", "Kinésithérapie et antalgiques", "Repos strict au lit 3 semaines")))
C(Carte("rad-g3-enmg1", "095-12", "imagerie", "Syndrome canalaire : ENMG", "unique", 2,
    "Canal carpien avant chirurgie : examen recommandé ?",
    ["Électroneuromyogramme"],
    ["Poignet", "Nerf"],
    "Examen",
    "Syndrome du canal carpien : diagnostic clinique ; électroneuromyogramme recommandé avant chirurgie (confirmation, sévérité, diagnostic différentiel) ; signes de gravité (déficit sensitif permanent, déficit moteur, amyotrophie thénarienne, anomalies sévères à l’ENMG) : chirurgie de libération.",
    HAS_CC, saisie=unique("+Électroneuromyogramme", "Radiographie du poignet", "IRM cervicale", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("rad-i3-sym1", "095-04", "etiologies", "Radiculalgie symptomatique", "multiple", 2,
    "Radiculalgie : éléments imposant de chercher une cause symptomatique ?",
    ["Trajet non systématisé", "Douleur nocturne", "Fièvre"],
    ["Nerf", "Dos"],
    "Symptomatique",
    "Radiculalgie commune : hernie discale du sujet jeune, arthrose zygapophysaire du sujet âgé ; drapeaux rouges (fièvre, AEG, douleur nocturne, trajet non systématisé) imposant de chercher une radiculalgie symptomatique : infection (spondylodiscite, épidurite), tumeur (métastase, neurinome).",
    COFER, saisie=multiple("+Trajet non systématisé", "+Douleur nocturne", "+Fièvre", "Trajet L5 typique impulsif", "Douleur impulsive à la toux")))
C(Carte("rad-ov2-irm1", "095-19", "imagerie", "Sciatique L5 : hernie en cause", "unique", 3,
    "Sciatique L5 : hernie discale la plus probable en IRM ?",
    ["L4-L5 postéro-latérale"],
    ["Racine", "Disque"],
    "Niveau",
    "Une hernie postéro-latérale comprime la racine qui descend vers le foramen sous-jacent (L4-L5 → L5, L5-S1 → S1) ; une hernie foraminale ou extraforaminale comprime la racine qui sort au même niveau (L4-L5 → L4) ; une sciatique L5 évoque donc d’abord une hernie L4-L5 postéro-latérale, plus rarement L5-S1 foraminale.",
    COFER, saisie=unique("+L4-L5 postéro-latérale", "L5-S1 postéro-latérale", "L4-L5 foraminale", "L3-L4 postéro-latérale")))
C(Carte("rad-i3-cc1", "095-13", "maladies", "Canal carpien : diagnostics différentiels", "match", 3,
    "Associer chaque diagnostic différentiel du canal carpien à son indice",
    ["Appariement"],
    ["Main", "Nerf"],
    "Différentiel",
    "Différentiels d’un syndrome du canal carpien : radiculopathie C6-C7 (douleur cervicale, réflexes modifiés), polyneuropathie (atteinte distale bilatérale), sclérose latérale amyotrophique (amyotrophie sans trouble sensitif, avec fasciculations), rhizarthrose, ténosynovite de De Quervain.",
    CEN, saisie=appariement(("Radiculopathie C6", "Douleur cervicale et réflexe modifié"), ("Sclérose latérale amyotrophique", "Fasciculations sans trouble sensitif"), ("Polyneuropathie", "Atteinte distale bilatérale"), ("Ténosynovite de De Quervain", "Douleur du bord radial du poignet"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("rad-j3-def1", "095-01", "maladies", "Syndrome canalaire, radiculopathie, plexopathie", "match", 2,
    "Associer chaque atteinte à sa définition",
    ["Appariement"],
    ["Nerf", "Territoire"],
    "Définitions",
    "Syndrome canalaire : compression d’un tronc nerveux dans un défilé anatomique ostéo-fibreux (canal carpien) ; radiculopathie : atteinte d’une racine dans le canal rachidien ou le foramen ; plexopathie : déficit ne correspondant ni à une racine ni à un tronc.",
    CEN, saisie=appariement(("Syndrome canalaire", "Tronc nerveux dans un défilé ostéo-fibreux"), ("Radiculopathie", "Racine dans le canal rachidien"), ("Plexopathie", "Ni une racine ni un tronc"))))
C(Carte("rad-j3-can1", "095-16", "maladies", "Autres syndromes canalaires", "match", 3,
    "Associer chaque syndrome canalaire à son nerf",
    ["Appariement"],
    ["Défilé", "Compression"],
    "Canalaires",
    "Autres syndromes canalaires : méralgie paresthésique (nerf cutané latéral de la cuisse, ceinture serrée, brûlures de la face latérale de la cuisse), nerf ulnaire au coude (dos de la main touché par le rameau cutané dorsal) ou au canal de Guyon (atteinte ulnaire distale épargnant le dos de la main), névrome de Morton (nerf interdigital), tunnel tarsien.",
    CEN, saisie=appariement(("Méralgie paresthésique", "Nerf cutané latéral de la cuisse"), ("Canal de Guyon", "Nerf ulnaire au poignet"), ("Névrome de Morton", "Nerf interdigital"), ("Tunnel tarsien", "Nerf tibial"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("rad-k3-phy1", "095-09", "mecanismes", "Syndromes canalaires : physiopathologie", "order", 3,
    "Syndrome canalaire : remettre les étapes dans l’ordre",
    ["Ordre"],
    ["Nerf", "Défilé"],
    "Mécanisme",
    "La compression dans un défilé provoque une ischémie du nerf (paresthésies nocturnes, réversibles), puis une démyélinisation focale (ralentissement de conduction), puis une dégénérescence axonale avec dénervation, déficit moteur et amyotrophie (éminence thénar dans le canal carpien).",
    CEN, saisie=ordre("Ischémie du nerf", "Démyélinisation focale", "Perte axonale", "Amyotrophie")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("rad-l3-top1", "095-02", "signes", "Radiculalgies : topographie", "match", 2,
    "Associer chaque racine à son trajet douloureux",
    ["Appariement"],
    ["Racine", "Douleur"],
    "Topographie",
    "Membre supérieur : C5 moignon de l’épaule ; C6 face antérieure du bras, bord latéral de l’avant-bras jusqu’au pouce (réflexe bicipital, stylo-radial) ; C7 face postérieure jusqu’au majeur (réflexe tricipital) ; C8 bord ulnaire jusqu’aux 4e-5e doigts (réflexe cubito-pronateur) ; membre inférieur : L3-L4 face antérieure de cuisse ; L5 face latérale de jambe, dos du pied jusqu’au gros orteil ; S1 face postérieure, plante, bord latéral du pied.",
    COFER, saisie=appariement(("C6", "Pouce"), ("C7", "Majeur"), ("C8", "4e-5e doigts"), ("L5", "Dos du pied, gros orteil"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("rad-m3-can1", "095-12", "complications", "Syndrome canalaire : gravité", "multiple", 2,
    "Syndrome du canal carpien : signes de gravité ?",
    ["Amyotrophie thénarienne latérale", "Déficit sensitif permanent", "Dénervation à l’ENMG"],
    ["Main", "Nerf"],
    "Gravité",
    "Syndrome du canal carpien : diagnostic clinique ; signes de gravité : déficit moteur, amyotrophie thénarienne latérale pour le médian, troubles sensitifs permanents, anomalies sévères à l’ENMG (dénervation) ; ils justifient une décompression chirurgicale sans délai pour éviter des séquelles ; électroneuromyogramme recommandé avant chirurgie ; diagnostic différentiel : radiculopathie C6-C7.",
    COFER, saisie=multiple("+Amyotrophie thénarienne latérale", "+Déficit sensitif permanent", "+Dénervation à l’ENMG", "Paresthésies nocturnes intermittentes", "Signe de Tinel isolé")))
C(Carte("rad-m3-ccc1", "095-14", "etiologies", "Canal carpien : causes", "multiple", 2,
    "Syndrome du canal carpien : causes à rechercher ?",
    ["Grossesse", "Hypothyroïdie", "Amylose à transthyrétine"],
    ["Main", "Poignet"],
    "Étiologies",
    "Le syndrome du canal carpien est le plus souvent idiopathique chez la femme vers la ménopause ; causes à rechercher : grossesse (souvent régressif après l’accouchement), hypothyroïdie, diabète, acromégalie, amylose (transthyrétine, dialyse), polyarthrite rhumatoïde (ténosynovite), fracture du radius distal, arthrose ; maladie professionnelle (tableau 57, gestes répétés).",
    COFER, saisie=multiple("+Grossesse", "+Hypothyroïdie", "+Amylose à transthyrétine", "Hyperthyroïdie", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("rad-n3-can1", "095-10", "signes", "Syndrome du canal carpien", "multiple", 2,
    "Syndrome du canal carpien : signes évocateurs ?",
    ["Paresthésies nocturnes des 3 premiers doigts", "Test de Phalen positif", "Amyotrophie thénarienne"],
    ["Poignet", "Médian"],
    "Canal carpien",
    "Le syndrome du canal carpien (nerf médian) donne des paresthésies nocturnes des 3 premiers doigts, puis hypoesthésie et faiblesse du court abducteur du pouce avec amyotrophie thénarienne ; test de Phalen (paresthésies en flexion forcée du poignet pendant 1 minute), signe de Tinel ; ENMG pour confirmer avant chirurgie ; le nerf ulnaire au coude donne une atteinte des 4e-5e doigts et une griffe ulnaire.",
    HAS_CC, saisie=multiple("+Paresthésies nocturnes des 3 premiers doigts", "+Test de Phalen positif", "+Amyotrophie thénarienne", "Griffe des 4e et 5e doigts", "Déficit de l’extension du poignet")))
C(Carte("rad-n3-irm1", "095-19", "imagerie", "Hernie discale L4-L5 en IRM", "match", 2,
    "Associer chaque hernie discale à la racine comprimée",
    ["Appariement"],
    ["Disque", "Racine"],
    "Racines",
    "Dans le foramen L4-L5 émerge la racine L4 ; une hernie postéro-latérale L4-L5 comprime la racine L5 qui descend vers le foramen L5-S1, alors qu’une hernie foraminale ou extraforaminale L4-L5 comprime la racine L4 ; une hernie postéro-latérale L5-S1 comprime S1.",
    HAS_LOMB, saisie=appariement(("L4-L5 postéro-latérale", "L5"), ("L4-L5 foraminale", "L4"), ("L5-S1 postéro-latérale", "S1"), ("L2-L3 foraminale", "L2"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("rad-o3-top1", "095-02", "signes", "Radiculalgie : topographies", "match", 2,
    "Associer chaque territoire douloureux à sa racine",
    ["Appariement"],
    ["Racine", "Dermatome"],
    "Topographies",
    "Topographies radiculaires : L3 face antérieure de cuisse (réflexe rotulien), L4 face antérieure de cuisse et de jambe, L5 face latérale de jambe au dos du pied et gros orteil (déficit des releveurs), S1 face postérieure jusqu’au talon et bord latéral du pied (réflexe achilléen) ; C6 bord latéral du membre supérieur jusqu’au pouce (réflexe bicipital), C7 face postérieure jusqu’au majeur (déficit du triceps, réflexe tricipital), C8 bord médial jusqu’à l’auriculaire (réflexe cubito-pronateur).",
    COFER, saisie=appariement(("Face latérale de jambe et dos du pied", "L5"), ("Plante et bord latéral du pied", "S1"), ("Bord latéral du bras jusqu’au pouce", "C6"), ("Face postérieure jusqu’au majeur", "C7"))))
C(Carte("rad-o3-cce1", "095-14", "etiologies", "Canal carpien : causes", "multiple", 2,
    "Canal carpien chez une femme : maladies générales à dépister ?",
    ["Grossesse", "Hypothyroïdie", "Acromégalie", "Amylose"],
    ["Poignet", "Médian"],
    "Étiologies",
    "Le syndrome du canal carpien est le plus souvent idiopathique chez la femme vers la ménopause ; causes à rechercher : grossesse (souvent régressif après l’accouchement), hypothyroïdie, diabète, acromégalie, amylose (dialyse, myélome), polyarthrite rhumatoïde, chondrocalcinose, fracture du radius distal ; autres facteurs : activités manuelles répétées (maladie professionnelle).",
    HAS_CC, saisie=multiple("+Grossesse", "+Hypothyroïdie", "+Acromégalie", "+Amylose", "Hyperthyroïdie", "Maladie de Paget")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("rad-p3-ext1", "095-19", "imagerie", "Hernie discale extraforaminale", "unique", 2,
    "IRM : hernie discale L4-L5 extraforaminale, racine comprimée ?",
    ["L4"],
    ["Rachis", "IRM"],
    "Racine",
    "Hernie discale L4-L5 postéro-latérale (la plus fréquente) : compression de la racine L5 ; hernie foraminale ou extraforaminale L4-L5 : compression de la racine L4, qui émerge dans le foramen L4-L5.",
    HAS_LOMB, saisie=unique("+L4", "L5", "S1", "L3")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("rad-q3-pos1", "095-19", "imagerie", "Hernie L4-L5 : racine selon la position", "truefalse", 2,
    "Hernie discale L4-L5 : racine comprimée selon la position, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "IRM"],
    "Racine",
    "Hernie discale L4-L5 : postéro-latérale (la plus fréquente) : compression de la racine L5 ; foraminale ou extraforaminale : compression de la racine L4, qui émerge dans le foramen L4-L5.",
    HAS_LOMB, saisie=vrai_faux("V Postéro-latérale : L5 | Postéro-latérale : L4", "V Foraminale : L4 | Foraminale : S1", "V Postéro-latérale = forme la plus fréquente | Foraminale = forme la plus fréquente")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("rad-t3-mp1", "095-14", "sante-publique", "Canal carpien : maladie professionnelle", "unique", 2,
    "Canal carpien d’origine professionnelle : tableau de maladie professionnelle ?",
    ["Tableau 57"],
    ["Poignet", "Travail"],
    "Tableau",
    "Causes de canal carpien à rechercher : idiopathique, grossesse (souvent régressif après l’accouchement), hypothyroïdie, diabète, polyarthrite, amylose, acromégalie, activités manuelles répétées (maladie professionnelle, régime général tableau 57).",
    HAS_CC, saisie=unique("+Tableau 57", "Tableau 42", "Tableau 30", "Tableau 98")))
C(Carte("rad-t3-cpl1", "095-06", "signes", "Radiculalgie : formes compliquées", "multiple", 2,
    "Radiculalgie : formes compliquées imposant un avis urgent ?",
    ["Sciatique paralysante", "Sciatique hyperalgique", "Syndrome de la queue de cheval"],
    ["Nerf", "Urgence"],
    "Formes",
    "Situations d’urgence devant une radiculalgie : sciatique paralysante (déficit moteur < 3/5 ou progressif), hyperalgique (résistante aux morphiniques), syndrome de la queue de cheval ou compression médullaire (troubles sphinctériens, anesthésie en selle), signes généraux (altération de l’état général, fièvre) évoquant une cause secondaire.",
    HAS_LOMB, saisie=multiple("+Sciatique paralysante", "+Sciatique hyperalgique", "+Syndrome de la queue de cheval", "Sciatique tronquée", "Lombalgie commune")))
C(Carte("rad-t3-cor1", "095-08", "medicaments", "Sciatique : corticoïdes oraux", "unique", 2,
    "Sciatique commune : efficacité des corticoïdes oraux ?",
    ["Modeste"],
    ["Nerf", "Traitement"],
    "Efficacité",
    "Radiculalgie non compliquée : maintien des activités, antalgiques (paracétamol, AINS en cure courte, opioïdes faibles si besoin) ; les corticoïdes oraux ont un effet modeste ; infiltrations n’ont qu’une place limitée ; pas de repos au lit ; chirurgie en urgence si gravité, à discuter si échec prolongé.",
    HAS_LOMB, saisie=unique("+Modeste", "Majeure, en première intention", "Nulle et dangereuse", "Supérieure à la chirurgie")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("rad-ov1-emg", "095-11", "imagerie", "Pied tombant : localiser l’atteinte", "unique", 3,
    "Pied tombant après jambes croisées prolongées : examen localisant l’atteinte au col de la fibula ?",
    ["Électromyogramme"],
    ["Bloc de conduction", "Nerf fibulaire commun"],
    "Syndrome canalaire",
    "Paralysie du nerf fibulaire commun au col de la fibula : compression (jambes croisées, plâtre, amaigrissement) ; steppage, déficit des releveurs et des éverseurs du pied, hypoesthésie du dos du pied, réflexe achilléen conservé, sans douleur radiculaire ; l’électroneuromyogramme localise le bloc de conduction au col de la fibula et la distingue d’une radiculopathie L5 (IRM lombaire en cas de doute).",
    CEN, saisie=unique("+Électromyogramme", "IRM lombaire", "IRM du genou", "Doppler veineux")))

# --- surapprentissage 2026-12 (S3) ---
C(Carte("rad-ov3-par1", "095-06", "prises-en-charge", "Sciatique paralysante : IRM et chirurgien", "unique", 5,
    "Sciatique, releveurs du pied cotés {1-2}/5 depuis hier : conduite ?",
    ["IRM et avis chirurgical urgents"],
    ["Sciatique paralysante", "Déficit < 3/5"],
    "Décompression précoce",
    "Sciatique paralysante (déficit moteur < 3/5 ou qui s’aggrave), syndrome de la queue de cheval ou sciatique hyperalgique : IRM en urgence et avis chirurgical urgent pour une décompression précoce ; infiltration et kinésithérapie ne concernent que la sciatique commune.",
    HAS_LOMB, saisie=unique("+IRM et avis chirurgical urgents", "Infiltration épidurale", "AINS et réévaluation à 6 semaines", "Immobilisation")))
C(Carte("rad-ov3-qdc1", "095-06", "maladies", "Syndrome de la queue de cheval", "unique", 5,
    "Lombosciatique, anesthésie périnéale, mictions difficiles : diagnostic ?",
    ["Syndrome de la queue de cheval"],
    ["Anesthésie en selle", "Troubles sphinctériens"],
    "Urgence chirurgicale",
    "Syndrome de la queue de cheval (hernie discale volumineuse, tumeur…) : anesthésie en selle, troubles sphinctériens (rétention, incontinence), déficit pluriradiculaire, abolition des réflexes achilléens → IRM et décompression chirurgicale en urgence ; le pronostic sphinctérien dépend du délai.",
    COFER, saisie=unique("+Syndrome de la queue de cheval", "Sciatique hyperalgique", "Cystite aiguë", "Sciatique paralysante")))
C(Carte("rad-ov3-opp1", "095-12", "signes", "Canal carpien : déficit de l’opposition", "unique", 4,
    "Canal carpien, pouce incapable de toucher l’auriculaire : déficit ?",
    ["Déficit de l’opposition du pouce"],
    ["Court abducteur et opposant", "Signe de gravité"],
    "Atteinte motrice du nerf médian",
    "Canal carpien : l’atteinte motrice (déficit de l’opposition et de l’abduction du pouce, amyotrophie thénarienne latérale) est un signe de gravité imposant l’ENMG et une chirurgie rapide ; le nerf ulnaire commande l’abduction du 5e doigt et l’adducteur du pouce (signe de Froment), le nerf radial l’extension du pouce.",
    HAS_CC, saisie=unique("+Déficit de l’opposition du pouce", "Déficit de l’abduction du 5e doigt", "Déficit de l’extension du pouce", "Signe de Froment")))
C(Carte("rad-ov3-act1", "095-08", "prises-en-charge", "Sciatique commune : rester actif", "unique", 6,
    "Sciatique commune depuis {3-10} jours, veut rester au lit : conseil ?",
    ["Maintien de l’activité"],
    ["Repos au lit non recommandé", "Antalgiques adaptés"],
    "Meilleure récupération",
    "Sciatique commune : évolution le plus souvent favorable en quelques semaines ; maintien des activités autant que possible (le repos au lit n’est pas recommandé), antalgiques, AINS sur une courte durée ; pas d’imagerie initiale sans signe d’alerte ; infiltration ou chirurgie discutées après échec.",
    HAS_LOMB, saisie=unique("+Maintien de l’activité", "Repos au lit une semaine", "Immobilisation", "Arrêt du sport pour 3 mois")))
C(Carte("rad-ov3-tsh1", "095-11", "biologie", "Canal carpien bilatéral : TSH", "unique", 6,
    "Canal carpien bilatéral, prise de poids, frilosité : dosage ?",
    ["TSH"],
    ["Hypothyroïdie", "Infiltration myxœdémateuse"],
    "Cause endocrinienne",
    "Canal carpien, surtout bilatéral : rechercher une cause favorisante : hypothyroïdie (TSH), diabète (glycémie), grossesse, polyarthrite rhumatoïde, acromégalie, amylose (dialyse), séquelle de fracture du poignet ; prise de poids et frilosité orientent vers l’hypothyroïdie.",
    HAS_CC, saisie=unique("+TSH", "Calcémie", "Ferritine", "Cortisol libre urinaire")))
C(Carte("rad-ov3-s1", "095-02", "signes", "Topographie S1", "unique", 4,
    "Douleur postérieure de jambe jusqu’au bord externe du pied : racine ?",
    ["S1"],
    ["Réflexe achilléen", "Marche sur la pointe"],
    "Dermatome postérieur",
    "Radiculalgie S1 : fesse, face postérieure de cuisse et de jambe, talon, plante et bord externe du pied jusqu’au 5e orteil, réflexe achilléen aboli, marche sur la pointe difficile ; L5 : face latérale de jambe, dos du pied, gros orteil, marche sur les talons difficile ; L4 : face antérieure de cuisse et de jambe, réflexe rotulien.",
    COFER, saisie=unique("+S1", "L5", "L4", "L3")))
C(Carte("rad-ov3-pan1", "095-03", "imagerie", "Pancoast-Tobias : scanner thoracique", "unique", 6,
    "Tabagisme, douleur ulnaire du bras, ptosis et myosis : examen ?",
    ["Scanner thoracique"],
    ["Syndrome de Claude Bernard-Horner", "Plexus brachial inférieur"],
    "Tumeur de l’apex",
    "Syndrome de Pancoast-Tobias : cancer de l’apex pulmonaire envahissant le plexus brachial inférieur (C8-T1, douleur du bord ulnaire) et la chaîne sympathique (Claude Bernard-Horner : ptosis, myosis, énophtalmie) → scanner thoracique, puis IRM de l’apex et biopsie ; une IRM cervicale chercherait une radiculopathie C8 et un doppler cervical une dissection carotidienne, moins probables ici.",
    CEN, saisie=unique("+Scanner thoracique", "IRM cervicale", "ENMG", "Radiographie de l’épaule")))
C(Carte("rad-ov3-fib1", "095-15", "etiologies", "Pied tombant sous plâtre : nerf fibulaire", "unique", 6,
    "Plâtre cruro-jambier, pied tombant, inversion normale : nerf atteint ?",
    ["Nerf fibulaire commun"],
    ["Compression latérale du genou", "Dos du pied hypoesthésique"],
    "Inversion conservée",
    "Paralysie du nerf fibulaire commun (compression au col de la fibula : plâtre, jambes croisées, amaigrissement) : pied tombant (déficit des releveurs et des éverseurs) avec inversion conservée (nerf tibial), hypoesthésie du dos du pied, réflexes normaux ; une radiculopathie L5 touche aussi l’inversion (tibial postérieur).",
    CEN, saisie=unique("+Nerf fibulaire commun", "Radiculopathie L5", "Nerf tibial", "Nerf sciatique")))
C(Carte("rad-ov3-amy1", "095-14", "etiologies", "Canal carpien du dialysé : amylose", "unique", 5,
    "Hémodialyse depuis {10-20} ans, canal carpien bilatéral : cause ?",
    ["Amylose à β2-microglobuline"],
    ["Dépôts dans le canal carpien", "Dialyse ancienne"],
    "Protéine mal épurée",
    "Canal carpien de l’hémodialysé chronique : amylose à β2-microglobuline (protéine mal épurée par la dialyse), souvent bilatéral, avec arthropathies et kystes osseux ; autres causes générales : hypothyroïdie, diabète, polyarthrite rhumatoïde, acromégalie, grossesse.",
    HAS_CC, saisie=unique("+Amylose à β2-microglobuline", "Hypothyroïdie", "Goutte", "Gestes répétitifs")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-095-01", "095-03", "signes", "Plexus brachial", "unique", 5,
    "Traction du bras chez un nouveau-né, épaule immobile, main active : quel plexus haut ?",
    ["Duchenne-Erb"],
    ["C5-C6", "Dystocie des épaules"],
    "Sémiologie",
    "Paralysie obstétricale haute C5-C6 : bras en rotation interne, main conservée ; basse (Klumpke) C8-T1.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Duchenne-Erb", "Klumpke", "Pancoast", "Parsonage-Turner")))
C(Carte("v70-095-02", "095-08", "prises-en-charge", "Radiculalgie", "unique", 5,
    "Sciatique commune : quand discuter la chirurgie sans déficit ?",
    ["Après 6 à 12 semaines"],
    ["Échec du traitement médical", "Concordance clinique et imagerie"],
    "Délai",
    "Sans urgence, la chirurgie se discute après échec d’un traitement bien conduit de 6 à 12 semaines.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Après 6 à 12 semaines", "D’emblée", "Après 48 heures", "Après 5 ans")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-095-03", "095-03", "maladies", "Plexopathie", "unique", 6,
    "Fourmillements du bord ulnaire, bras levés, pouls qui faiblit : quel syndrome ?",
    ["Défilé thoracobrachial"],
    ["Côte cervicale possible", "Gestes en hauteur"],
    "Diagnostic",
    "Artère, veine ou plexus sont comprimés entre les scalènes, la clavicule et la première côte.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Défilé thoracobrachial", "Canal carpien", "Parsonage-Turner", "Syndrome du nerf radial")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-095-04", "095-08", "medicaments", "Radiculalgie", "unique", 6,
    "Sciatique : quels antalgiques pour la douleur neuropathique rebelle ?",
    ["Gabapentine ou duloxétine"],
    ["Hors poussée aiguë", "Prudence sur les abus"],
    "Traitement",
    "Leur efficacité dans la sciatique reste discutée.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Gabapentine ou duloxétine", "Ergotamine", "Aspirine à forte dose", "Baclofène")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-095-05", "095-04", "maladies", "Radiculalgie", "unique", 7,
    "Radiculalgie brûlante puis éruption vésiculeuse : quelle cause ?",
    ["Zona"],
    ["Dermatome", "Douleur avant l’éruption"],
    "Diagnostic",
    "Antiviral dans les 72 heures chez le sujet de plus de 50 ans.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Zona", "Scorbut", "Diabète", "Sarcoïdose")))
C(Carte("v70-095-06", "095-07", "imagerie", "Radiculalgie", "unique", 7,
    "Cruralgie : quel test clinique de tension la reproduit ?",
    ["Léri"],
    ["Décubitus ventral", "Racine L3 ou L4"],
    "Exploration",
    "Extension de cuisse, genou fléchi.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Léri", "Phalen", "Spurling", "Tinel")))
C(Carte("v70-095-07", "095-08", "medicaments", "Radiculalgie", "unique", 6,
    "Sciatique commune : à partir de quand discuter une infiltration ?",
    ["Après 4 à 6 semaines"],
    ["Échec du traitement oral", "Corticoïde épidural"],
    "Délai",
    "L’exercice doit rester prioritaire.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Après 4 à 6 semaines", "Dès le premier jour", "Dans la journée", "Jamais")))
C(Carte("v70-095-08", "095-17", "medicaments", "Syndromes canalaires", "unique", 7,
    "Nerf ulnaire comprimé au coude : quel conseil d’attitude ?",
    ["Éviter la flexion prolongée"],
    ["Attelle de nuit en extension", "Coussin"],
    "Traitement",
    "La décompression se discute en cas de déficit.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Éviter la flexion prolongée", "Dormir coude plié", "Porter une charge", "Masser au froid")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-095-09", "095-01", "signes", "Nerfs périphériques", "unique", 7,
    "Canal de Guyon : quel nerf y est comprimé ?",
    ["Ulnaire"],
    ["Poignet, bord interne", "Cycliste"],
    "Anatomie",
    "Paume et auriculaire.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Ulnaire", "Médian", "Radial", "Musculocutané")))
C(Carte("v70-095-10", "095-01", "signes", "Nerfs périphériques", "unique", 7,
    "Tarse : quel nerf est comprimé derrière la malléole interne ?",
    ["Tibial"],
    ["Brûlures de la plante", "Marche prolongée"],
    "Anatomie",
    "Signe de Tinel rétromalléolaire.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Tibial", "Fibulaire", "Sural", "Saphène")))
C(Carte("v70-095-11", "095-03", "imagerie", "Plexopathie", "unique", 7,
    "Plexopathie : que montre l’électromyogramme dans plusieurs territoires ?",
    ["Potentiels sensitifs diminués"],
    ["Lésion en aval du ganglion", "Contraire de la racine"],
    "Imagerie",
    "Radiculopathie : sensitif préservé.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Potentiels sensitifs diminués", "Potentiels sensitifs normaux", "Décrément", "Bloc de conduction moteur pur")))
C(Carte("v70-095-12", "095-03", "etiologies", "Plexopathie", "unique", 7,
    "Diabétique, douleur de cuisse puis amyotrophie du quadriceps : quelle atteinte ?",
    ["Plexopathie lombosacrée"],
    ["Amaigrissement", "Début unilatéral"],
    "Étiologie",
    "Amyotrophie diabétique de Bruns-Garland.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Plexopathie lombosacrée", "Neuropathie autonome", "Polyneuropathie sensitive", "Myosite")))
C(Carte("v70-095-13", "095-06", "signes", "Radiculalgie", "unique", 7,
    "Radiculalgie : quel signe urinaire précoce faut-il chercher ?",
    ["Dysurie"],
    ["Ou besoin mal perçu", "Résidu à l’échographie"],
    "Sémiologie",
    "Queue de cheval débutante.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Dysurie", "Polyurie", "Hématurie", "Pollakiurie nocturne ancienne")))
C(Carte("v70-095-14", "095-06", "etiologies", "Radiculalgie", "unique", 7,
    "Sciatique et fièvre : quelle urgence écarter ?",
    ["Épidurite infectieuse"],
    ["IRM rachidienne", "Infiltration récente"],
    "Étiologie",
    "Hémocultures avant antibiotique.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Épidurite infectieuse", "Zona guéri", "Tendinite", "Lumbago")))
C(Carte("v70-095-15", "095-10", "signes", "Syndrome canalaire", "unique", 7,
    "Percuter le nerf reproduit les fourmillements : quel signe ?",
    ["Tinel"],
    ["Poignet, coude ou cheville", "Décharge électrique"],
    "Sémiologie",
    "Sensibilité moyenne.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Tinel", "Froment", "Phalen", "Wartenberg")))
C(Carte("v70-095-16", "095-10", "signes", "Syndrome canalaire", "unique", 7,
    "Fourmillements nocturnes : quel geste soulage le patient ?",
    ["Secouer la main"],
    ["Flick sign", "Réveil en pleine nuit"],
    "Sémiologie",
    "Très évocateur du canal carpien.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Secouer la main", "Serrer le poing", "Lever le pied", "Porter une charge")))
C(Carte("v70-095-17", "095-12", "imagerie", "Syndrome canalaire", "unique", 7,
    "Canal carpien grave : quel ralentissement mesure l’ENMG ?",
    ["Latence motrice distale allongée"],
    ["Nerf médian au poignet", "Dénervation associée"],
    "Imagerie",
    "Perte axonale : pronostic réservé.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Latence motrice distale allongée", "Vitesse axillaire basse", "Ondes delta", "Décrément")))
C(Carte("v70-095-18", "095-12", "signes", "Syndrome canalaire", "unique", 7,
    "Atteinte ulnaire grave au coude : quelle déformation des doigts ?",
    ["Griffe cubitale"],
    ["4e et 5e doigts", "Interosseux atrophiés"],
    "Sémiologie",
    "Signe de Froment associé.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Griffe cubitale", "Main tombante", "Doigt en maillet", "Main de prédicateur")))
C(Carte("v70-095-19", "095-15", "maladies", "Syndrome canalaire", "unique", 7,
    "Méralgie paresthésique : quel nerf est comprimé ?",
    ["Cutané latéral de la cuisse"],
    ["Obésité, ceinture serrée", "Pas de déficit moteur"],
    "Anatomie",
    "Conflit près de l’épine iliaque.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Cutané latéral de la cuisse", "Fémoral", "Obturateur", "Sciatique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-095-20", "095-09", "signes", "Syndromes canalaires", "unique", 7,
    "Canal carpien : quel signe montre une atteinte évoluée ?",
    ["Fonte du thénar"],
    ["Pince faible", "Chirurgie"],
    "Sémiologie",
    "ENMG préopératoire.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Fonte du thénar", "Fourmillements nocturnes", "Froid des doigts", "Douleur du coude")))
C(Carte("v71-095-01", "095-11", "imagerie", "ENMG", "unique", 8,
    "Canal carpien sévère avec amyotrophie : que montre l’ENMG au muscle ?",
    ["Dénervation"],
    ["Aiguille", "Court abducteur du pouce"],
    "Anomalie",
    "Des potentiels de fibrillation signent une perte axonale. La chirurgie ne doit plus attendre.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Dénervation", "Tracé myopathique", "Bloc de jonction", "Tracé normal")))
C(Carte("v71-095-02", "095-11", "biologie", "Canal carpien bilatéral", "unique", 10,
    "Canal carpien bilatéral du sujet âgé et cœur épais : quelle maladie ?",
    ["Amylose à transthyrétine"],
    ["Précession de plusieurs années", "Insuffisance cardiaque"],
    "Maladie",
    "Les dépôts touchent le poignet des années avant le cœur. Une scintigraphie osseuse fixe alors le myocarde.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Amylose à transthyrétine", "Goutte", "Acromégalie", "Sarcoïdose")))
C(Carte("v71-095-03", "095-11", "prises-en-charge", "Canal carpien débutant", "unique", 6,
    "Canal carpien typique et débutant, sans déficit : faut-il un ENMG ?",
    ["Non"],
    ["Diagnostic clinique", "Traitement médical"],
    "Conduite",
    "L’examen est demandé en cas de doute, de déficit ou avant une chirurgie.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Non", "Oui, le jour même", "Oui, avant l’attelle", "Oui, chaque année")))
C(Carte("v71-095-04", "095-11", "imagerie", "Voir le nerf", "unique", 6,
    "Échographie du poignet : quel nerf grossit avant le canal carpien ?",
    ["Nerf médian"],
    ["Surface de plus de 10 mm²", "Rétinaculum"],
    "Nerf",
    "Sa surface augmente à l’entrée du canal. L’examen cherche aussi un kyste ou une ténosynovite.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Nerf médian", "Nerf ulnaire", "Nerf radial", "Nerf musculocutané")))
C(Carte("v71-095-05", "095-11", "imagerie", "Première anomalie", "unique", 7,
    "Compression du médian débutante : quelle conduction ralentit la première ?",
    ["Sensitive au poignet"],
    ["ENMG", "Fibres sensitives fragiles"],
    "Conduction",
    "Les fibres sensitives souffrent avant les fibres motrices.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Sensitive au poignet", "Motrice au coude", "Motrice à l’épaule", "Sensitive à la cheville")))
C(Carte("v71-095-06", "095-11", "imagerie", "Nerf fibulaire", "unique", 6,
    "Steppage après un plâtre serré au genou : quel examen localise la lésion ?",
    ["Électromyogramme"],
    ["Col de la fibula", "Radiculopathie L5 écartée"],
    "Examen",
    "Il sépare une atteinte du nerf fibulaire d’une racine L5 et guide le pronostic.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Électromyogramme", "Artériographie", "Arthroscopie", "Radiographie du pied")))
C(Carte("v71-095-07", "095-11", "imagerie", "Muscle dénervé", "unique", 7,
    "Éminence thénar creusée, activité spontanée au repos à l’EMG : que signifie-t-elle ?",
    ["Dénervation"],
    ["Perte axonale", "Chirurgie rapide"],
    "Signification",
    "L’axone est détruit : la récupération sera lente et incomplète, on opère sans tarder.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Dénervation", "Myopathie", "Myasthénie", "Tétanie")))
C(Carte("v71-095-08", "095-11", "etiologies", "Protéine déposée", "unique", 7,
    "Quelle maladie de dépôt relie canal carpien et parois cardiaques épaisses ?",
    ["Amylose à transthyrétine"],
    ["Scintigraphie osseuse", "Bloc de branche"],
    "Maladie",
    "Les poignets précèdent le cœur de cinq à dix ans. Un traitement existe.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Amylose à transthyrétine", "Sarcoïdose cardiaque", "Maladie de Fabry", "Goutte")))
C(Carte("v71-095-09", "095-11", "prises-en-charge", "Examen inutile au début", "unique", 4,
    "Que vaut l’ENMG devant un canal carpien typique et débutant ?",
    ["Pas nécessaire"],
    ["Avant chirurgie oui", "Doute diagnostique"],
    "Place",
    "Il devient utile avant une chirurgie, en cas de doute ou de déficit.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Pas nécessaire", "Obligatoire avant tout", "Dangereux", "À répéter chaque mois")))
C(Carte("v71-095-10", "095-14", "etiologies", "Mains de la grossesse", "unique", 3,
    "Pourquoi la femme enceinte a-t-elle souvent des fourmis dans les mains ?",
    ["Rétention hydrique"],
    ["Troisième trimestre", "Guérit après l’accouchement"],
    "Raison",
    "Attelles de nuit et patience : l’opération est rarement utile.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Rétention hydrique", "Carence en fer", "Hypoglycémie", "Phlébite")))
C(Carte("v71-095-11", "095-14", "sante-publique", "Terrain du canal carpien", "unique", 3,
    "Quel patient type a un syndrome du canal carpien ?",
    ["Femme de 50 ans"],
    ["Ménopause", "Bilatéral"],
    "Terrain",
    "Sans autre cause, il est dit idiopathique.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Femme de 50 ans", "Homme de 20 ans", "Enfant", "Homme de 85 ans")))
C(Carte("v71-095-12", "095-14", "sante-publique", "Tableau professionnel", "unique", 6,
    "Quel tableau du régime général couvre le canal carpien du travail ?",
    ["57"],
    ["Gestes répétés", "Poignet, épaule, coude"],
    "Tableau",
    "Au régime agricole, c’est le tableau 39.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+57", "30", "42", "98")))
C(Carte("v71-095-13", "095-14", "etiologies", "Dialyse et poignets", "unique", 8,
    "Quelle protéine se dépose dans les poignets des dialysés de longue date ?",
    ["Bêta-2-microglobuline"],
    ["Amylose", "Plus de dix ans"],
    "Protéine",
    "Les membranes modernes et la greffe l’ont rendue rare.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Bêta-2-microglobuline", "Transthyrétine", "Chaîne légère", "Bêta-amyloïde")))
C(Carte("v71-095-14", "095-11", "imagerie", "Nerf ralenti", "unique", 6,
    "Quelle fibre l’électromyogramme trouve-t-il ralentie tôt dans le canal carpien ?",
    ["Conduction sensitive"],
    ["Au poignet", "Avant le thénar"],
    "Conduction",
    "Le retard moteur signe une forme plus avancée.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Conduction sensitive", "Conduction motrice", "Réflexe H", "Onde F du pied")))
C(Carte("v71-095-15", "095-05", "signes", "Douleur ressentie ailleurs", "unique", 6,
    "Comment nomme-t-on une douleur du rachis ressentie à distance sans lésion nerveuse ?",
    ["Douleur projetée"],
    ["Pas de trajet dermatomal", "Fesse ou haut de cuisse"],
    "Nom",
    "Elle vient des articulations ou des disques et ne dépasse guère le genou.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Douleur projetée", "Douleur fantôme", "Douleur neuropathique", "Douleur psychogène")))
C(Carte("v71-095-16", "095-01", "signes", "La racine souffre", "unique", 2,
    "Hernie discale L5-S1, douleur et réflexe achilléen aboli : quel terme anatomique ?",
    ["Radiculopathie"],
    ["Un dermatome, un myotome", "Lasègue"],
    "Terme",
    "Le trajet suit un dermatome.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Radiculopathie", "Myélopathie", "Polyneuropathie", "Mononeuropathie")))
C(Carte("v71-095-17", "095-01", "signes", "Entre racines et troncs", "unique", 4,
    "Tumeur de l’apex pulmonaire, déficit C8 et T1 débordant : quelle atteinte ?",
    ["Plexopathie"],
    ["Plexus brachial", "Pancoast-Tobias"],
    "Atteinte",
    "L’ENMG confirme la topographie.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Plexopathie", "Radiculopathie C6", "Myosite", "Mononeuropathie du radial")))
C(Carte("v71-095-18", "095-01", "signes", "Le canal du pied", "unique", 3,
    "Brûlures de la plante la nuit, Tinel positif sous la malléole médiale : quel nerf ?",
    ["Tibial"],
    ["Canal tarsien", "Branches plantaires"],
    "Nerf",
    "C’est l’équivalent du canal carpien au pied.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Tibial", "Fibulaire", "Sural", "Saphène")))
C(Carte("v71-095-19", "095-03", "maladies", "Le sommet du poumon", "unique", 1,
    "Tumeur de l’apex envahissant C8-T1 et le sympathique : quel syndrome ?",
    ["Syndrome de Pancoast-Tobias"],
    ["Lyse de la première côte", "Tabac"],
    "Éponyme",
    "La première côte est souvent rongée.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Syndrome de Pancoast-Tobias", "Syndrome cave supérieur", "Syndrome de Parsonage-Turner", "Syndrome du canal carpien")))
C(Carte("v71-095-20", "095-03", "maladies", "Une douleur puis une fonte", "unique", 2,
    "Névralgie amyotrophiante de l’épaule : quel éponyme ?",
    ["Parsonage-Turner"],
    ["Après une virose ou une vaccination", "Récupération lente"],
    "Éponyme",
    "La récupération prend un à trois ans.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Parsonage-Turner", "Pancoast-Tobias", "Duchenne-Erb", "Dejerine-Klumpke")))
C(Carte("v71-095-21", "095-03", "imagerie", "Regarder au-dessus de la clavicule", "unique", 1,
    "Douleur du bras d’un fumeur, petite pupille : quel examen montre l’apex ?",
    ["Scanner thoracique"],
    ["Biopsie ensuite", "Radiographie parfois normale"],
    "Examen",
    "La radiographie standard peut manquer la lésion.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Scanner thoracique", "Radiographie du coude", "Doppler huméral", "Échographie du poignet")))
C(Carte("v71-095-22", "095-03", "maladies", "Le pourboire du serveur", "unique", 2,
    "Dystocie des épaules, lésion C5-C6 : quel éponyme pour cette paralysie obstétricale ?",
    ["Duchenne-Erb"],
    ["Bras en rotation interne", "Préhension conservée"],
    "Éponyme",
    "La main garde sa force de préhension.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Duchenne-Erb", "Dejerine-Klumpke", "Parsonage-Turner", "Pancoast-Tobias")))
C(Carte("v71-095-23", "095-03", "maladies", "Un passage trop étroit", "unique", 2,
    "Côte cervicale comprimant nerfs et vaisseaux du bras : quel syndrome ?",
    ["Défilé thoracobrachial"],
    ["Bras levés déclenchants", "Kinésithérapie"],
    "Syndrome",
    "La rééducation est le premier traitement.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Défilé thoracobrachial", "Tunnel cubital", "Canal carpien", "Loge de Guyon")))
C(Carte("v71-095-24", "095-03", "imagerie", "Racine ou plexus", "unique", 3,
    "EMG : quel résultat sensitif situe la lésion après le ganglion spinal ?",
    ["Potentiels sensitifs diminués"],
    ["Ganglion spinal dépassé", "Radiculopathie : normaux"],
    "Résultat",
    "Ils restent normaux dans une radiculopathie.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Potentiels sensitifs diminués", "Potentiels sensitifs normaux", "Décrément à 3 Hz", "Bloc de conduction moteur")))
C(Carte("v71-095-25", "095-03", "maladies", "La cuisse qui fond", "unique", 3,
    "Amyotrophie diabétique douloureuse proximale : quelle atteinte nerveuse ?",
    ["Plexopathie lombosacrée"],
    ["Perte de poids associée", "Amélioration en quelques mois"],
    "Siège",
    "Un amaigrissement précède souvent les troubles.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Plexopathie lombosacrée", "Polyneuropathie distale", "Canal tarsien", "Myélopathie")))
C(Carte("v71-095-26", "095-08", "prises-en-charge", "Rester debout", "unique", 1,
    "Lombosciatique de trois jours : que penser d’une semaine alitée ?",
    ["Non recommandé"],
    ["Activité poursuivie", "Désadaptation"],
    "Avis",
    "Poursuivre ses activités raccourcit l’épisode.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Non recommandé", "Indispensable au début", "Préférable à la marche", "Utile après 60 ans")))
C(Carte("v71-095-27", "095-08", "prises-en-charge", "Au contact de la racine", "unique", 2,
    "Douleur radiculaire à six semaines malgré les comprimés : quel geste local ?",
    ["Infiltration épidurale"],
    ["Corticoïde local", "Arrêt des anticoagulants à discuter"],
    "Geste",
    "Elle dépose un corticoïde près de la racine.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Infiltration épidurale", "Chimionucléolyse à la papaïne", "Mésothérapie", "Ponction lombaire")))
C(Carte("v71-095-28", "095-08", "medicaments", "Une cure courte", "unique", 2,
    "Prednisone quelques jours pour une radiculalgie : quel bénéfice attendre ?",
    ["Modeste"],
    ["Effets indésirables à peser", "Avis au cas par cas"],
    "Bénéfice",
    "Les effets indésirables sont à peser.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Modeste", "Supérieur à la chirurgie", "Durable et complet", "Immédiat")))
C(Carte("v71-095-29", "095-08", "medicaments", "Brûlures et décharges", "unique", 2,
    "Radiculalgie en brûlures et décharges depuis des mois : quelles molécules ?",
    ["Gabapentine ou duloxétine"],
    ["Score DN4", "Doses progressives"],
    "Molécules",
    "Le score DN4 oriente vers ces molécules.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Gabapentine ou duloxétine", "Codéine ou paracétamol", "Baclofène ou diazépam", "Colchicine ou naproxène")))
C(Carte("v71-095-30", "095-12", "imagerie", "Mesurer la conduction", "unique", 1,
    "Canal carpien : quel examen mesure la conduction du nerf médian ?",
    ["Électroneuromyogramme"],
    ["Avant l’intervention", "Gravité et niveau"],
    "Examen",
    "Il précise le siège et la gravité.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Électroneuromyogramme", "IRM du rachis cervical", "Radiographie du poignet", "Échographie")))
C(Carte("v71-095-31", "095-12", "imagerie", "Un temps qui s’allonge", "unique", 3,
    "Nerf médian comprimé au poignet : quel paramètre de l’ENMG s’altère ?",
    ["Latence motrice distale allongée"],
    ["Démyélinisation focale", "Plus de 4 ms"],
    "Paramètre",
    "La valeur dépasse alors 4 millisecondes.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Latence motrice distale allongée", "Amplitude sensitive augmentée", "Réflexe H aboli", "Fibrillation du biceps")))
C(Carte("v71-095-32", "095-12", "signes", "Deux doigts repliés", "unique", 2,
    "Interosseux paralysés, 4e et 5e doigts fléchis : quel aspect de la main ?",
    ["Griffe cubitale"],
    ["Signe de Froment", "Gouttière du coude"],
    "Aspect",
    "Le signe de Froment l’accompagne.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Griffe cubitale", "Main de singe", "Main tombante", "Main d’accoucheur")))
C(Carte("v71-095-33", "095-15", "signes", "Le petit juif", "unique", 1,
    "Petit doigt engourdi après des heures d’appui : à quel niveau le nerf ulnaire souffre-t-il ?",
    ["Coude"],
    ["Gouttière épitrochléo-olécranienne", "Flexion prolongée"],
    "Siège",
    "La flexion prolongée au téléphone réveille les signes.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Coude", "Poignet, au canal carpien", "Aisselle", "Rachis cervical bas")))
C(Carte("v71-095-34", "095-15", "signes", "L’inverseur qui tranche", "unique", 3,
    "Steppage et faiblesse du tibial postérieur : quelle atteinte plutôt que le nerf fibulaire ?",
    ["Radiculopathie L5"],
    ["Inversion touchée", "Moyen fessier aussi"],
    "Atteinte",
    "Le moyen fessier est souvent faible lui aussi.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Radiculopathie L5", "Radiculopathie S1", "Atteinte du nerf fémoral", "Neuropathie du nerf obturateur")))
C(Carte("v71-095-35", "095-15", "mecanismes", "Une ceinture trop serrée", "unique", 2,
    "Brûlures au-dessus du genou, côté externe, sans déficit moteur : quel nerf ?",
    ["Cutané latéral de la cuisse"],
    ["Ligament inguinal", "Obésité, grossesse"],
    "Nerf",
    "Il est comprimé sous le ligament inguinal.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Cutané latéral de la cuisse", "Fémoral", "Sciatique", "Obturateur")))
C(Carte("v71-095-36", "095-17", "prises-en-charge", "Libérer le nerf", "unique", 1,
    "Chirurgie du nerf médian au poignet : quel geste ?",
    ["Section du ligament annulaire"],
    ["Ambulatoire", "Sous anesthésie locorégionale"],
    "Geste",
    "La structure sectionnée s’appelle aussi rétinaculum des fléchisseurs.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Section du ligament annulaire", "Résection du nerf", "Arthrodèse du poignet", "Suture des fléchisseurs")))
C(Carte("v71-095-37", "095-17", "signes", "La base du pouce s’aplatit", "unique", 1,
    "Canal carpien : quel signe d’examen fait renoncer à l’infiltration ?",
    ["Amyotrophie thénarienne"],
    ["Atteinte axonale", "Pince faible"],
    "Signe",
    "La récupération motrice est alors incertaine.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Amyotrophie thénarienne", "Signe de Tinel", "Paresthésies nocturnes", "Signe de Phalen")))
C(Carte("v71-095-38", "095-17", "prises-en-charge", "Le coude au téléphone", "unique", 1,
    "Fourmillements de l’auriculaire au téléphone : quel conseil de posture ?",
    ["Éviter la flexion prolongée"],
    ["Appui sur le coude à limiter", "Attelle nocturne"],
    "Conseil",
    "Une attelle de nuit peut maintenir le coude tendu.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Éviter la flexion prolongée", "Porter un collier cervical", "Dormir les bras levés", "Serrer une balle dix minutes")))
C(Carte("v71-095-39", "095-04", "etiologies", "L’usure du cou", "unique", 2,
    "Trou de conjugaison rétréci par un ostéophyte : quelle cause de douleur du bras ?",
    ["Uncarthrose cervicale"],
    ["Début progressif", "Sujet de plus de 50 ans"],
    "Cause",
    "La hernie molle domine chez le sujet plus jeune.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Uncarthrose cervicale", "Hernie molle", "Côte surnuméraire", "Fracture de l’odontoïde")))
C(Carte("v71-095-40", "095-04", "maladies", "Une douleur suspecte", "unique", 1,
    "Douleur du bras insomniante, amaigrissement, antécédent de cancer du sein : que redouter ?",
    ["Cause symptomatique"],
    ["IRM rapide", "Métastase ou infection"],
    "Orientation",
    "Une IRM doit être faite sans attendre.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Cause symptomatique", "Forme commune par arthrose", "Tendinite du biceps", "Canal carpien")))
C(Carte("v71-095-41", "095-04", "maladies", "Une ceinture de cloques", "unique", 1,
    "Douleur cuisante d’un hémithorax puis cloques en bande : quelle maladie ?",
    ["Zona"],
    ["Réactivation du VZV", "Valaciclovir sous 72 heures"],
    "Maladie",
    "La douleur peut précéder l’éruption de plusieurs jours.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Zona", "Eczéma de contact", "Pemphigoïde", "Herpès labial")))
C(Carte("v71-095-42", "095-10", "signes", "Trois doigts et demi la nuit", "unique", 1,
    "Engourdissement nocturne épargnant l’auriculaire : quel nerf est en cause ?",
    ["Nerf médian"],
    ["Muscles thénariens", "Canal carpien"],
    "Nerf",
    "Il innerve aussi l’opposant du pouce.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Nerf médian", "Nerf ulnaire", "Nerf radial", "Nerf musculocutané")))
C(Carte("v71-095-43", "095-10", "medicaments", "Quand le pouce fond", "unique", 1,
    "Syndrome du canal carpien, atrophie du court abducteur et dénervation à l’EMG : quel traitement ?",
    ["Chirurgie de libération"],
    ["Section du rétinaculum", "Déficit moteur"],
    "Traitement",
    "On sectionne le rétinaculum des fléchisseurs.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Chirurgie de libération", "Attelle nocturne six mois", "Infiltrations répétées", "Kinésithérapie seule")))
C(Carte("v71-095-44", "095-10", "signes", "Taper sur le poignet", "unique", 1,
    "Décharge dans l’index quand on tapote la face antérieure du poignet : quel nom propre ?",
    ["Tinel"],
    ["Percussion", "Repousse nerveuse aussi"],
    "Signe",
    "Il suit aussi la repousse d’un nerf suturé.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Tinel", "Phalen", "Froment", "Wartenberg")))
C(Carte("v71-095-45", "095-16", "signes", "Un jean trop serré", "unique", 1,
    "Nerf cutané latéral comprimé sous l’arcade crurale : quel nom porte ce syndrome ?",
    ["Méralgie paresthésique"],
    ["Pas de déficit moteur", "Obésité, grossesse, ceinture"],
    "Syndrome",
    "Aucun déficit moteur ne l’accompagne.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Méralgie paresthésique", "Cruralgie L4", "Pudendalgie", "Sciatique tronquée")))
C(Carte("v71-095-46", "095-16", "signes", "Le guidon du cycliste", "unique", 2,
    "Faiblesse des interosseux, dos de la main sensible normalement : où le nerf est-il coincé ?",
    ["Canal de Guyon"],
    ["Pisiforme et hamatum", "Rameau dorsal épargné"],
    "Site",
    "Le rameau dorsal naît plus haut, il est donc épargné.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Canal de Guyon", "Gouttière épitrochléo-olécrânienne", "Canal carpien", "Défilé thoracique")))
C(Carte("v71-095-47", "095-10", "signes", "Une minute poignets pliés", "unique", 1,
    "Quelle position provoque les fourmillements d’un canal carpien, et combien de temps la tenir ?",
    ["Flexion forcée du poignet 1 minute"],
    ["Signe de Phalen", "Dos des mains accolés"],
    "Manœuvre",
    "On peut accoler les dos des deux mains.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Flexion forcée du poignet 1 minute", "Extension du coude 10 secondes", "Compression du bras 5 minutes", "Rotation du cou 1 minute")))
C(Carte("v71-095-48", "095-10", "signes", "Le geste de la nuit", "unique", 1,
    "Réveillée par des doigts endormis : que fait-elle d’instinct pour les dégourdir ?",
    ["Secouer la main"],
    ["Signe de Flick", "Assise au bord du lit"],
    "Geste",
    "Ce signe de Flick est très évocateur.",
    ("HAS · Syndrome du canal carpien : prise en charge (2012)", "https://www.has-sante.fr"), saisie=unique("+Secouer la main", "Lever le bras", "Plier le coude", "Serrer le poing")))
C(Carte("v71-095-49", "095-02", "signes", "Le talon ne porte plus", "unique", 1,
    "Sciatique : douleur du dessus du pied, marche sur le talon difficile. Quelle racine ?",
    ["L5"],
    ["Extension du gros orteil faible", "Réflexe achilléen présent"],
    "Racine",
    "Le réflexe achilléen est conservé.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+L5", "L2", "L3", "S1")))
C(Carte("v71-095-50", "095-02", "signes", "Le petit doigt fourmille", "unique", 2,
    "Névralgie cervicobrachiale jusqu’au cinquième doigt, main maladroite : quelle racine ?",
    ["C8"],
    ["Muscles intrinsèques faibles", "Aucun réflexe franc touché"],
    "Racine",
    "Les muscles de la main sont faibles.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+C8", "C4", "C5", "C6")))
