"""Item 199 · Syndrome douloureux régional complexe (ex-algodystrophie)."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

COFER = ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org")
BUDAPEST = ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020")
SFETD = ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org")
ANSM = ("ANSM · Calcitonine, restriction des indications (2013)", "https://ansm.sante.fr")

LOT = Lot(items=[199], theme={199: "rhumato"}, icone={199: "joint"}, etiquette={199: "SDRC"})
C = LOT.cartes.append

C(Carte("sdrc-types", "199-01", "maladies", "Types de SDRC", "match", 1,
    "Associe chaque type de SDRC à sa définition.",
    ["Type 1 : sans lésion nerveuse ; type 2 : avec"],
    ["Ancienne algodystrophie", "Ancienne causalgie"],
    "Lésion nerveuse",
    "Le SDRC remplace les anciens termes d’algodystrophie et de causalgie. Type 1 (ex-algodystrophie) : sans lésion nerveuse identifiée, environ 90 % des cas. Type 2 (ex-causalgie) : après lésion d’un tronc nerveux identifié, la douleur débordant le territoire du nerf.",
    BUDAPEST, saisie=appariement(("SDRC de type 1", "Sans lésion nerveuse identifiée"), ("SDRC de type 2", "Après lésion d’un nerf identifié"),
                                 ("Ancien nom du type 1", "Algodystrophie"), ("Ancien nom du type 2", "Causalgie"))))
C(Carte("sdrc-def", "199-01", "maladies", "Définition du SDRC", "multi", 2,
    "Éléments de la définition du SDRC ?",
    ["Douleur disproportionnée, régionale, troubles vasomoteurs, sudoraux, moteurs"],
    ["Pas de territoire nerveux", "Critères de Budapest"],
    "Définition",
    "SDRC : douleur continue, régionale (ne correspondant pas à un territoire nerveux ou radiculaire), disproportionnée par rapport à l’événement initial, associée à des troubles sensitifs, vasomoteurs, sudoraux, œdémateux, moteurs et trophiques, sans autre diagnostic qui l’explique.",
    BUDAPEST, saisie=multiple("+Douleur disproportionnée à l’événement initial", "Topographie tronculaire", "+Troubles vasomoteurs", "+Aucun autre diagnostic plus probable",
                              "Douleur limitée à un dermatome", "Syndrome inflammatoire biologique")))
C(Carte("sdrc-budapest", "199-01", "signes", "Critères de Budapest", "match", 2,
    "Associe chaque catégorie des critères de Budapest à un signe.",
    ["Sensitive, vasomotrice, sudomotrice, motrice-trophique"],
    ["Symptômes dans 3 catégories", "Signes dans 2 catégories"],
    "Catégorie",
    "Critères de Budapest : douleur disproportionnée ; au moins un symptôme rapporté dans 3 des 4 catégories et au moins un signe à l’examen dans 2 des 4 : sensitive (allodynie, hyperalgésie), vasomotrice (asymétrie de température ou de couleur), sudomotrice et œdème, motrice et trophique (raideur, faiblesse, tremblement, modification des poils, ongles, peau) ; aucun autre diagnostic.",
    BUDAPEST, saisie=appariement(("Sensitive", "Allodynie"), ("Vasomotrice", "Asymétrie de température"), ("Sudomotrice", "Hypersudation"),
                                 ("Motrice et trophique", "Ongles cassants et raideur"))))
C(Carte("sdrc-terme", "199-01", "maladies", "Ancienne règle ou règle actuelle ?", "sort", 2,
    "Ancienne règle ou règle actuelle ? Range chaque énoncé sur le SDRC.",
    ["Ancien : algodystrophie, calcitonine ; actuel : Budapest, rééducation"],
    ["Terminologie IASP", "Calcitonine restreinte en 2013"],
    "Date",
    "Anciennes pratiques : terme d’algodystrophie, traitement par calcitonine (indication retirée en 2013 par l’ANSM en raison d’un risque de cancer au long cours), immobilisation antalgique. Pratique actuelle : terme de SDRC et critères de Budapest, rééducation active précoce non douloureuse, antalgiques adaptés, bisphosphonates IV discutés en centre spécialisé.",
    ANSM, saisie=tri("Ancienne règle", "Règle actuelle", a=["Calcitonine en première intention", "Repos et immobilisation stricte"],
                     b=["Critères de Budapest", "Rééducation active sous le seuil douloureux"])))

C(Carte("sdrc-epid", "199-02", "sante-publique", "Épidémiologie et physiopathologie", "truefalse", 3,
    "SDRC : vrai ou faux ?",
    ["Femme, 40-60 ans, mécanismes multiples"],
    ["Inflammation neurogène", "Sensibilisation centrale"],
    "Mécanismes multiples",
    "Le SDRC touche surtout la femme (3 pour 1), entre 40 et 60 ans, plus rarement l’enfant. Il complique jusqu’à quelques pour cent des fractures du poignet. Physiopathologie multifactorielle : inflammation neurogène, sensibilisation périphérique et centrale, dysfonction du système nerveux autonome, réorganisation corticale. Aucun profil psychologique n’en est la cause.",
    COFER, saisie=vrai_faux("V Il touche plus souvent la femme | Il touche plus souvent l’homme", "V La sensibilisation centrale y participe | La sensibilisation centrale n’y participe pas", "F Il s’agit d’un trouble psychogène | Ce n’est pas un trouble psychogène",
                            "V Il peut toucher l’enfant | Il ne touche pas l’enfant")))

C(Carte("sdrc-fdr", "199-03", "etiologies", "Facteurs déclenchants", "multi", 1,
    "Facteurs déclenchants d’un SDRC ?",
    ["Fracture, chirurgie, immobilisation, AVC, grossesse"],
    ["Traumatisme du membre supérieur", "Parfois aucun"],
    "Traumatisme",
    "Facteurs déclenchants : traumatisme (fracture du poignet ou de la cheville, entorse, même minime), chirurgie (orthopédique, canal carpien), immobilisation prolongée ou plâtre serré, causes neurologiques (AVC avec syndrome épaule-main, lésion médullaire), infarctus du myocarde, grossesse (hanche au 3e trimestre), médicaments (phénobarbital, isoniazide). Aucun facteur dans environ 10 % des cas.",
    COFER, saisie=multiple("+Fracture du poignet", "+Chirurgie du canal carpien", "+Hémiplégie après AVC", "Psoriasis cutané", "Hypertension artérielle", "Psoriasis")))
C(Carte("sdrc-medic", "199-03", "medicaments", "SDRC médicamenteux", "multi", 3,
    "Médicaments pouvant favoriser un SDRC ?",
    ["Phénobarbital, isoniazide"],
    ["Rare", "Souvent bilatéral"],
    "Barbituriques",
    "Certains médicaments favorisent le SDRC : barbituriques (phénobarbital), isoniazide, et plus rarement d’autres. Ces formes sont souvent bilatérales, notamment aux épaules.",
    COFER, saisie=multiple("+Phénobarbital", "+Isoniazide", "Paracétamol", "Amoxicilline")))
C(Carte("sdrc-prev", "199-03", "prises-en-charge", "Prévention du SDRC", "truefalse", 3,
    "Prévention du SDRC après fracture : vrai ou faux ?",
    ["Plâtre non serré, mobilisation précoce, antalgie"],
    ["Surveillance du plâtre", "Vitamine C discutée"],
    "Mobilisation précoce",
    "Prévention : éviter un plâtre trop serré et l’immobilisation excessive, mobiliser précocement les articulations libres, traiter la douleur. La vitamine C après fracture du poignet a été proposée sur d’anciens essais mais son intérêt n’est pas confirmé par les méta-analyses récentes : les recommandations divergent.",
    COFER, saisie=vrai_faux("V Un plâtre trop serré est un facteur de risque | Un plâtre trop serré protège du SDRC", "V Les doigts libres sont mobilisés tôt | Les doigts libres sont immobilisés", "F L’immobilisation prolongée protège du SDRC | L’immobilisation prolongée favorise le SDRC",
                            "V La douleur postopératoire est traitée | La douleur postopératoire est laissée sans traitement")))

C(Carte("sdrc-diag", "199-04", "prises-en-charge", "Démarche diagnostique", "truefalse", 1,
    "Diagnostic d’un SDRC : vrai ou faux ?",
    ["Clinique, biologie normale, éliminer d’autres causes"],
    ["Critères de Budapest", "Imagerie non indispensable"],
    "Clinique",
    "Le diagnostic est clinique (critères de Budapest). La biologie est normale (pas de syndrome inflammatoire) : un syndrome inflammatoire fait chercher une autre cause. L’imagerie n’est pas indispensable si le tableau est typique ; elle sert surtout au diagnostic différentiel.",
    BUDAPEST, saisie=vrai_faux("V Le diagnostic est clinique | Le diagnostic repose sur la scintigraphie", "V La CRP est normale | La CRP est très élevée", "F La scintigraphie est indispensable | La scintigraphie n’est pas indispensable", "V C’est un diagnostic d’élimination | Il n’y a pas de diagnostic différentiel à éliminer")))
C(Carte("sdrc-ddx", "199-04", "maladies", "Diagnostics différentiels", "multi", 2,
    "Diagnostics à éliminer devant un SDRC du pied ?",
    ["Arthrite septique, TVP, fracture de fatigue, ostéonécrose"],
    ["Biologie inflammatoire", "Imagerie ciblée"],
    "Autre cause",
    "À éliminer : infection (arthrite septique, ostéite, notamment après chirurgie), thrombose veineuse profonde, fracture de fatigue ou non consolidée, ostéonécrose, arthrite inflammatoire ou microcristalline, compression nerveuse. Biologie inflammatoire, écho-Doppler et imagerie sont orientés par la clinique.",
    COFER, saisie=multiple("+Arthrite septique", "+Thrombose veineuse profonde", "Fracture de la diaphyse fémorale", "+Arthrite goutteuse", "Hallux valgus", "Hypothyroïdie")))
C(Carte("sdrc-bio", "199-04", "biologie", "Biologie du SDRC", "single", 2,
    "Biologie attendue dans un SDRC de type 1 ?",
    ["Normale"],
    ["Pas de syndrome inflammatoire", "Diagnostic clinique"],
    "Biologie sans apport",
    "La biologie est normale dans le SDRC : VS et CRP normales, bilan phosphocalcique normal. Un syndrome inflammatoire doit faire chercher une infection, une arthrite ou une autre cause.",
    COFER, saisie=unique("+Normale", "CRP élevée", "Hypercalcémie", "Hyperleucocytose")))

C(Carte("sdrc-phases", "199-05", "signes", "Phase chaude ou phase froide ?", "sort", 1,
    "Range chaque signe : phase chaude ou phase froide ?",
    ["Chaude : œdème, rougeur, chaleur ; froide : pâleur, rétraction"],
    ["Évolution non obligatoire", "Formes froides d’emblée"],
    "Température",
    "Phase chaude (pseudo-inflammatoire) : douleur, œdème, chaleur, rougeur, hypersudation, raideur. Phase froide (dystrophique) : peau froide, pâle ou cyanique, atrophie cutanée et musculaire, rétractions capsulo-ligamentaires, raideur. L’évolution d’une phase à l’autre n’est pas obligatoire ; des formes sont froides d’emblée, surtout chez l’enfant.",
    COFER, saisie=tri("Phase chaude", "Phase froide", a=["Œdème", "Peau chaude et rouge", "Hypersudation"],
                      b=["Peau froide et cyanique", "Rétraction capsulaire", "Atrophie cutanée"])))
C(Carte("sdrc-formes", "199-05", "maladies", "Formes cliniques", "match", 2,
    "Associe chaque forme de SDRC à son contexte.",
    ["Épaule-main, hanche de la grossesse, enfant"],
    ["Localisations", "Contexte"],
    "Terrain",
    "Syndrome épaule-main : après AVC ou infarctus, atteinte de l’épaule et de la main homolatérales. Hanche : femme enceinte au 3e trimestre (ostéoporose transitoire), boiterie et douleur, IRM. Enfant et adolescente : forme souvent froide d’emblée, au pied, bon pronostic. Formes parcellaires : un ou deux rayons d’une main ou d’un pied.",
    COFER, saisie=appariement(("Syndrome épaule-main", "Après un AVC"), ("SDRC de hanche", "Troisième trimestre de grossesse"),
                              ("Forme froide d’emblée", "Adolescente"), ("Forme parcellaire", "Un ou deux rayons"))))
C(Carte("sdrc-evol", "199-05", "complications", "Évolution du SDRC", "truefalse", 2,
    "Évolution du SDRC : vrai ou faux ?",
    ["Guérison en 12 à 24 mois le plus souvent"],
    ["Séquelles possibles", "Récidives rares"],
    "Lente et favorable",
    "L’évolution est le plus souvent favorable en 12 à 24 mois, mais lente. Des séquelles (raideur, rétractions, douleurs chroniques) sont possibles, surtout à la main. La prise en charge précoce améliore le pronostic.",
    COFER, saisie=vrai_faux("V L’évolution prend souvent 1 à 2 ans | L’évolution prend moins d’une semaine", "V Des rétractions peuvent persister | Les rétractions ne persistent pas", "F Il guérit toujours en 1 mois | Il ne guérit pas toujours en 1 mois", "V La rééducation précoce améliore le pronostic | La rééducation précoce aggrave le pronostic")))

C(Carte("sdrc-imagerie", "199-06", "imagerie", "Imagerie du SDRC", "match", 2,
    "Associe chaque imagerie à son aspect dans le SDRC.",
    ["Radio : déminéralisation ; scintigraphie : hyperfixation ; IRM : œdème"],
    ["Retard radiologique", "Interligne respecté"],
    "Examen",
    "Radiographie : normale au début, puis déminéralisation hétérogène mouchetée après 3 à 4 semaines, interlignes articulaires respectés. Scintigraphie osseuse : hyperfixation précoce aux 3 temps en phase chaude (parfois hypofixation chez l’enfant). IRM : œdème médullaire osseux (hyposignal T1, hypersignal T2), utile à la hanche pour éliminer une ostéonécrose.",
    COFER, saisie=appariement(("Radiographie standard", "Déminéralisation mouchetée"), ("Scintigraphie osseuse", "Hyperfixation aux 3 temps"),
                              ("IRM", "Œdème médullaire osseux"))))
C(Carte("sdrc-radio", "199-06", "imagerie", "Radiographie du SDRC", "truefalse", 2,
    "Radiographie standard dans le SDRC : vrai ou faux ?",
    ["Retardée, déminéralisation, interligne normal"],
    ["3 à 4 semaines", "Pincement : autre diagnostic"],
    "Interligne respecté",
    "Les radiographies sont normales au début. Une déminéralisation hétérogène, mouchetée, sous-chondrale apparaît après 3 à 4 semaines. Les interlignes articulaires sont respectés : un pincement ou une érosion orientent vers une arthrite.",
    COFER, saisie=vrai_faux("V Elle peut être normale au début | Elle est anormale d’emblée", "V L’interligne est respecté | L’interligne est pincé", "F Un pincement articulaire est typique | Le pincement articulaire est absent", "V La déminéralisation est mouchetée | La déminéralisation est homogène et diffuse")))

C(Carte("sdrc-ttt", "199-07", "prises-en-charge", "Prise en charge du SDRC", "multi", 1,
    "Principes de prise en charge du SDRC ?",
    ["Rééducation précoce indolore, antalgiques, prise en charge pluridisciplinaire"],
    ["Rééducation douce", "Mobiliser précocement"],
    "Rééducation",
    "Prise en charge précoce et pluridisciplinaire : rééducation active et passive sous le seuil de la douleur (kinésithérapie, balnéothérapie, bains écossais, thérapie miroir, imagerie motrice), éviter l’immobilisation, antalgiques adaptés (antalgiques des douleurs neuropathiques si besoin), éducation et soutien psychologique. Bisphosphonates IV ou blocs anesthésiques discutés en centre de la douleur.",
    SFETD, saisie=multiple("+Kinésithérapie sous le seuil de la douleur", "+Antalgiques adaptés", "Immobiliser au long cours", "+Soutien psychologique",
                           "Immobilisation plâtrée prolongée", "Rééducation intensive malgré la douleur")))
C(Carte("sdrc-ttt-medic", "199-07", "medicaments", "Traitements médicamenteux", "truefalse", 3,
    "Traitements médicamenteux du SDRC : vrai ou faux ?",
    ["Antalgiques, neuropathiques, bisphosphonates IV discutés"],
    ["Calcitonine abandonnée", "Corticoïdes courts parfois"],
    "Pas de calcitonine",
    "Antalgiques de palier 1 ou 2, médicaments des douleurs neuropathiques (gabapentinoïdes, antidépresseurs tricycliques), bisphosphonates IV en phase chaude (hors AMM en France), courte corticothérapie parfois. La calcitonine n’est plus utilisée (risque de cancer au long cours, indication retirée en 2013).",
    ANSM, saisie=vrai_faux("V Les bisphosphonates IV peuvent être discutés | Les bisphosphonates IV sont contre-indiqués", "F La calcitonine est le traitement de référence | La calcitonine n’est plus recommandée", "V Les antalgiques neuropathiques sont utilisables | Les antalgiques neuropathiques sont contre-indiqués",
                           "V La prise en charge est pluridisciplinaire | La prise en charge repose sur un intervenant unique")))

LOT.combos += [("SDRC en pratique", ["sdrc-def", "sdrc-fdr", "sdrc-diag", "sdrc-phases", "sdrc-ttt"])]

# --- variantes 2026-12 ---
C(Carte("sdrc-v-budapest", "199-04", "scores", "Critères diagnostiques du SDRC", "single", 6,
    "Critères diagnostiques cliniques du syndrome douloureux régional complexe ?",
    ["Critères de Budapest"],
    ["Clinique", "Quatre catégories", "Exclusion"],
    "Diagnostic clinique",
    "Critères de Budapest : douleur disproportionnée, symptômes et signes dans au moins 3 (symptômes) et 2 (signes) des 4 catégories (sensitive, vasomotrice, sudomotrice-œdème, motrice-trophique), sans autre diagnostic expliquant mieux le tableau.",
    BUDAPEST, saisie=unique("+Critères de Budapest", "Critères de Rome IV", "Critères de Jones", "Critères de Duke modifiés")))
C(Carte("sdrc-v-demarche", "199-04", "biologie", "Démarche devant un SDRC", "truefalse", 6,
    "Démarche diagnostique devant un SDRC : vrai ou faux ?",
    ["Clinique, biologie normale, imagerie d’appoint"],
    ["Inflammation", "Œdème", "Examen"],
    "Éliminer",
    "Le diagnostic de SDRC est clinique. La biologie est normale (sinon chercher une autre cause). Radiographie (déminéralisation tardive), IRM (œdème osseux) ou scintigraphie (hyperfixation) en appoint ou pour éliminer un diagnostic différentiel (arthrite septique, fracture de fatigue, ostéonécrose, TVP).",
    COFER, saisie=vrai_faux("V La biologie est normale dans le SDRC | La biologie est inflammatoire dans le SDRC",
                            "V Une IRM peut montrer un œdème osseux | Une IRM est normale dans le SDRC",
                            "F Le diagnostic repose sur la scintigraphie | Le diagnostic repose sur la clinique")))
C(Carte("sdrc-v-fdr", "199-03", "etiologies", "Facteurs favorisants du SDRC", "single", 6,
    "Facteur déclenchant le plus fréquent d’un SDRC ?",
    ["Fracture"],
    ["Traumatisme", "Immobilisation", "Membre"],
    "Déclencheur",
    "Facteurs favorisants : traumatisme (fracture, surtout du poignet et de la cheville, entorse), chirurgie, immobilisation prolongée ou plâtre serré, AVC, grossesse, médicaments (phénobarbital, isoniazide). Parfois aucun facteur.",
    COFER, saisie=unique("+Fracture", "Infection virale", "Vaccination", "Effort sportif")))
C(Carte("sdrc-w-diag1", "199-04", "scores", "Démarche diagnostique", "single", 6,
    "SDRC : critères diagnostiques cliniques de référence ?",
    ["Critères de Budapest"],
    ["Quatre catégories", "Signes et symptômes", "Clinique"],
    "Diagnostic clinique",
    "Critères de Budapest : douleur continue disproportionnée à l’événement initial ; symptômes dans ≥ 3 des 4 catégories (sensitive, vasomotrice, sudomotrice/œdème, motrice/trophique) ; signes à l’examen dans ≥ 2 catégories ; absence d’autre diagnostic expliquant mieux le tableau.",
    BUDAPEST, saisie=unique("+Critères de Budapest", "Critères de Jones", "Critères de Duke", "Critères ACR/EULAR de 2010")))
C(Carte("sdrc-w-diag2", "199-04", "signes", "Démarche diagnostique", "single", 6,
    "SDRC : caractère de la douleur ?",
    ["Disproportionnée au traumatisme"],
    ["Allodynie", "Hyperalgésie", "Intensité"],
    "Critère central",
    "SDRC : douleur continue, disproportionnée par rapport à l’événement initial, avec allodynie ou hyperalgésie, ne suivant pas un territoire nerveux, associée à des troubles vasomoteurs, sudoraux, œdème et troubles moteurs ou trophiques.",
    BUDAPEST, saisie=unique("+Disproportionnée au traumatisme", "Proportionnelle à la lésion", "Limitée à un dermatome", "Strictement intermittente et nocturne")))
C(Carte("sdrc-ov2-bud1", "199-04", "signes", "Budapest : symptômes rapportés", "unique", 3,
    "SDRC selon Budapest : catégories de symptômes rapportés nécessaires ?",
    ["Au moins 3 sur 4"],
    ["Plainte", "Douleur"],
    "Anamnèse",
    "Critères de Budapest : douleur continue disproportionnée ; au moins un symptôme rapporté dans 3 des 4 catégories (sensitive, vasomotrice, sudomotrice/œdème, motrice/trophique) ; au moins un signe à l’examen dans 2 catégories ou plus ; pas d’autre diagnostic expliquant mieux le tableau ; biologie normale, imagerie seulement si le tableau est atypique.",
    BUDAPEST, saisie=unique("+Au moins 3 sur 4", "Au moins 1 sur 4", "Au moins 2 sur 4", "Les 4 catégories")))
C(Carte("sdrc-w-diag4", "199-04", "signes", "Démarche diagnostique", "single", 6,
    "SDRC : différence entre type 1 et type 2 ?",
    ["Lésion nerveuse identifiée dans le type 2"],
    ["Nerf", "Causalgie", "Classification"],
    "Nomenclature",
    "SDRC de type 1 (ex-algodystrophie) : sans lésion nerveuse identifiée. SDRC de type 2 (ex-causalgie) : avec lésion d’un nerf périphérique identifiée. Mêmes critères cliniques par ailleurs.",
    SFETD, saisie=unique("+Lésion nerveuse identifiée dans le type 2", "Fièvre dans le type 2", "Membre supérieur dans le type 1", "Âge supérieur à cinquante ans dans le type 2")))
C(Carte("sdrc-w-fdr1", "199-03", "etiologies", "Facteurs favorisants", "single", 6,
    "SDRC : intervention de la main classiquement déclenchante ?",
    ["Chirurgie du canal carpien"],
    ["Opération", "Poignet", "Décompression"],
    "Geste opératoire",
    "Facteurs déclenchants : traumatisme (fracture du radius distal, entorse), chirurgie (canal carpien, prothèse), immobilisation prolongée, AVC, infarctus du myocarde, grossesse ; parfois aucun. Médicaments : barbituriques, isoniazide, antiprotéases.",
    COFER, saisie=unique("+Chirurgie du canal carpien", "Appendicectomie", "Cholécystectomie", "Cure de hernie inguinale par cœlioscopie")))
C(Carte("sdrc-w-fdr2", "199-03", "etiologies", "Facteurs favorisants", "single", 6,
    "SDRC : facteur lié à la prise en charge d’une fracture ?",
    ["Plâtre trop serré"],
    ["Immobilisation", "Compression", "Douleur précoce"],
    "Facteur iatrogène",
    "Facteurs favorisants : immobilisation prolongée ou trop serrée, douleur aiguë mal contrôlée, femme, terrain anxieux (non démontré comme cause). Prévention : mobilisation précoce, analgésie efficace, contrôle des plâtres.",
    COFER, saisie=unique("+Plâtre trop serré", "Mobilisation précoce", "Antalgie efficace", "Kinésithérapie active dès la consolidation")))
C(Carte("sdrc-w-fdr3", "199-03", "medicaments", "Facteurs favorisants", "single", 6,
    "Médicament favorisant un SDRC ?",
    ["Phénobarbital"],
    ["Barbiturique", "Antiépileptique", "Iatrogène"],
    "Cause médicamenteuse",
    "Médicaments favorisant un SDRC : barbituriques (phénobarbital), isoniazide, antiprotéases, inhibiteurs de la calcineurine (ciclosporine, tacrolimus : syndrome douloureux des membres inférieurs).",
    COFER, saisie=unique("+Phénobarbital", "Paracétamol", "Amoxicilline", "Oméprazole à dose standard")))
C(Carte("sdrc-w-def1", "199-01", "maladies", "Définition", "single", 6,
    "Ancien nom du SDRC de type 1 ?",
    ["Algodystrophie"],
    ["Terminologie", "Algoneurodystrophie", "Sudeck"],
    "Nom historique",
    "SDRC de type 1 : anciennement algodystrophie, algoneurodystrophie, maladie de Sudeck, syndrome épaule-main. SDRC de type 2 : causalgie.",
    SFETD, saisie=unique("+Algodystrophie", "Causalgie", "Fibromyalgie", "Ostéonécrose aseptique")))
C(Carte("sdrc-w-def2", "199-01", "maladies", "Définition", "single", 6,
    "SDRC : définition ?",
    ["Douleur régionale disproportionnée post-événement"],
    ["Membre", "Neurovégétatif", "Persistance"],
    "Syndrome",
    "SDRC : syndrome douloureux régional, le plus souvent d’un membre, survenant après un événement déclenchant, avec douleur disproportionnée et troubles sensitifs, vasomoteurs, sudomoteurs, moteurs et trophiques, sans autre diagnostic.",
    SFETD, saisie=unique("+Douleur régionale disproportionnée post-événement", "Inflammation articulaire", "Infection osseuse", "Polyneuropathie distale sensitive longueur-dépendante")))
C(Carte("sdrc-w-ttt", "199-07", "prises-en-charge", "Prise en charge", "single", 6,
    "SDRC : pilier de la prise en charge ?",
    ["Rééducation sous le seuil douloureux"],
    ["Mobilisation", "Kinésithérapie", "Non douloureuse"],
    "Traitement physique",
    "Prise en charge : rééducation douce, active, infradouloureuse (physiothérapie, balnéothérapie, imagerie motrice, thérapie miroir), antalgiques adaptés à la douleur neuropathique, éducation ; bisphosphonates IV dans certaines formes ; calcitonine retirée.",
    SFETD, saisie=unique("+Rééducation sous le seuil douloureux", "Immobilisation stricte", "Calcitonine", "Repos complet du membre atteint pendant un mois")))
C(Carte("sdrc-w-img", "199-06", "imagerie", "Imagerie", "single", 6,
    "SDRC : aspect radiographique possible après quelques semaines ?",
    ["Déminéralisation hétérogène mouchetée"],
    ["Retard", "Os", "Pommelé"],
    "Signe radiographique",
    "Imagerie du SDRC : radiographie normale au début puis déminéralisation hétérogène (mouchetée) sans atteinte de l’interligne ; scintigraphie (hyperfixation) et IRM (œdème osseux) utiles en cas de doute ou pour éliminer un diagnostic différentiel.",
    COFER, saisie=unique("+Déminéralisation hétérogène mouchetée", "Pincement articulaire", "Érosions marginales", "Ostéophytose marginale avec géodes sous-chondrales")))
C(Carte("sdrc-w-prev", "199-02", "mecanismes", "Prévalence et physiopathologie", "single", 6,
    "SDRC : mécanisme physiopathologique principal ?",
    ["Sensibilisation centrale et périphérique"],
    ["Nociception", "Système nerveux", "Inflammation neurogène"],
    "Mécanisme",
    "Physiopathologie multifactorielle : inflammation neurogène, sensibilisation périphérique et centrale de la douleur, dysrégulation du système nerveux autonome, réorganisation corticale. Plus fréquent chez la femme (≈ 3:1), entre 40 et 70 ans.",
    SFETD, saisie=unique("+Sensibilisation centrale et périphérique", "Infection osseuse", "Dépôts de cristaux", "Thrombose artérielle distale du membre atteint")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("sdrc-y-de1", "199-01", "maladies", "Critères de Budapest", "truefalse", 5,
    "Critères de Budapest du SDRC : vrai ou faux ?",
    ["Vrai"],
    ["Catégories", "Plainte", "Examen"],
    "Diagnostic",
    "Budapest : douleur continue disproportionnée à l’événement initial ; au moins un symptôme rapporté dans 3 des 4 catégories (sensitive, vasomotrice, sudomotrice/œdème, motrice/trophique) et au moins un signe à l’examen dans 2 des 4 ; aucun autre diagnostic n’explique mieux le tableau.",
    BUDAPEST, saisie=vrai_faux("V Il faut un symptôme rapporté dans 3 catégories sur 4 | Il suffit d’un symptôme rapporté dans 1 catégorie sur 4",
                               "V Il faut un signe à l’examen dans 2 catégories sur 4 | Un signe à l’examen n’est pas nécessaire",
                               "V La douleur est disproportionnée à l’événement initial | La douleur est proportionnée à la lésion initiale")))
C(Carte("sdrc-y-de2", "199-01", "signes", "Topographie de la douleur", "single", 5,
    "SDRC : topographie de la douleur ?",
    ["Régionale, hors territoire nerveux"],
    ["Débordement", "Nerf", "Distal"],
    "Topographie",
    "La douleur du SDRC est régionale, à prédominance distale, et ne correspond pas à un territoire nerveux ou à un dermatome : même dans le type 2 (lésion nerveuse), elle déborde le territoire du nerf lésé.",
    COFER, saisie=unique("+Régionale, hors territoire nerveux", "Strictement limitée à un dermatome", "Diffuse aux quatre membres d’emblée", "Limitée au trajet d’une racine lombaire")))
C(Carte("sdrc-y-de3", "199-01", "signes", "Signes trophiques", "multi", 5,
    "SDRC : signes de la catégorie motrice et trophique ?",
    ["Modification des poils", "Troubles des ongles", "Raideur"],
    ["Phanères", "Peau", "Mobilité"],
    "Trophicité",
    "Catégorie motrice/trophique des critères de Budapest : diminution de la mobilité, faiblesse, tremblement, dystonie, et modifications trophiques des poils, des ongles et de la peau.",
    BUDAPEST, saisie=multiple("+Modification des poils", "+Troubles des ongles", "+Raideur articulaire", "Adénopathies régionales", "Fièvre au long cours")))
C(Carte("sdrc-y-de4", "199-01", "medicaments", "Calcitonine retirée", "single", 6,
    "SDRC : pourquoi la calcitonine n’est-elle plus indiquée ?",
    ["Risque de cancer au long cours"],
    ["ANSM", "2013", "Retrait"],
    "Sécurité",
    "L’ANSM a retiré l’indication de la calcitonine dans l’algodystrophie en 2013 en raison d’un risque de cancer lors d’un usage prolongé ; les bisphosphonates IV sont discutés en centre spécialisé.",
    ANSM, saisie=unique("+Risque de cancer au long cours", "Risque de dépendance aux opioïdes", "Allergie croisée avec la pénicilline", "Toxicité rénale aiguë fréquente")))
C(Carte("sdrc-y-fa1", "199-03", "etiologies", "Causes neurologiques", "multi", 5,
    "Causes neurologiques pouvant déclencher un SDRC ?",
    ["AVC", "Lésion médullaire", "Lésion nerveuse"],
    ["Cerveau", "Rachis", "Périphérie"],
    "Déclencheurs",
    "Facteurs déclenchants neurologiques : AVC (syndrome épaule-main de l’hémiplégique), lésion médullaire, atteinte d’un nerf périphérique (type 2). Autres : traumatismes même minimes, chirurgie, infarctus du myocarde, grossesse.",
    COFER, saisie=multiple("+AVC avec hémiplégie", "+Traumatisme médullaire", "+Plaie d’un nerf périphérique", "Migraine avec aura", "Syndrome des jambes sans repos")))
C(Carte("sdrc-y-fa2", "199-03", "etiologies", "Facteurs favorisants", "truefalse", 5,
    "Facteurs favorisant un SDRC : vrai ou faux ?",
    ["Vrai"],
    ["Traumatisme", "Cœur", "Douleur"],
    "Terrain",
    "Un traumatisme même minime, une douleur aiguë mal contrôlée et l’immobilisation favorisent le SDRC ; l’infarctus du myocarde et l’AVC peuvent donner un syndrome épaule-main ; l’intérêt de la vitamine C après fracture du poignet n’est pas confirmé.",
    COFER, saisie=vrai_faux("V Un traumatisme minime peut suffire | Un traumatisme majeur est indispensable",
                            "V Une douleur aiguë mal contrôlée favorise le SDRC | Une douleur aiguë mal contrôlée protège du SDRC",
                            "V L’infarctus du myocarde peut se compliquer d’un syndrome épaule-main | L’infarctus du myocarde protège du syndrome épaule-main")))
C(Carte("sdrc-y-fa3", "199-03", "etiologies", "Fracture déclenchante", "single", 4,
    "Fracture la plus classiquement suivie d’un SDRC du membre supérieur ?",
    ["Fracture du radius distal"],
    ["Poignet", "Chute", "Pouteau-Colles"],
    "Déclencheur",
    "La fracture de l’extrémité distale du radius est le déclencheur classique du SDRC du membre supérieur ; plâtre trop serré et immobilisation prolongée augmentent le risque.",
    COFER, saisie=unique("+Fracture du radius distal", "Fracture de la clavicule déplacée", "Fracture du col fémoral", "Fracture de côte isolée")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("sdrc-z-dm1", "199-04", "biologie", "Syndrome inflammatoire", "single", 5,
    "Suspicion de SDRC du pied avec CRP élevée : interprétation ?",
    ["Chercher une autre cause"],
    ["Inflammation", "Infection", "Diagnostic différentiel"],
    "Démarche",
    "Le SDRC a une biologie normale (bilan inflammatoire et phosphocalcique) ; un syndrome inflammatoire fait chercher une autre cause (arthrite septique, ostéite). L’imagerie n’est pas indispensable si le tableau est typique.",
    COFER, saisie=unique("+Chercher une autre cause", "Confirme le SDRC", "Indique des bisphosphonates", "Signe un SDRC de type 2")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("sdrc-e-bloc1", "199-07", "prises-en-charge", "SDRC : blocs", "single", 6,
    "SDRC rebelle : où discuter des blocs anesthésiques ?",
    ["Centre de la douleur"],
    ["Pluridisciplinaire", "Spécialisé", "Rebelle"],
    "Lieu",
    "SDRC : rééducation sous le seuil douloureux, antalgiques de palier 1, traitements des douleurs neuropathiques, bisphosphonates IV discutés ; blocs anesthésiques discutés en centre de la douleur.",
    SFETD, saisie=unique("+Centre de la douleur", "Cabinet du médecin traitant", "Service d’urgence", "Pharmacie")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("sdrc-b-img1", "199-06", "imagerie", "Radiographie du SDRC", "single", 4,
    "SDRC : délai d’apparition de la déminéralisation radiographique ?",
    ["3 à 4 semaines"],
    ["Mouchetée", "Retard"],
    "Délai",
    "La radiographie est normale au début ; une déminéralisation hétérogène sous-chondrale apparaît après 3 à 4 semaines. Interligne préservé : un pincement ou une érosion orientent vers une arthrite. Scintigraphie et IRM utiles en cas de doute, l’IRM à la hanche pour éliminer une ostéonécrose.",
    COFER, saisie=unique("+3 à 4 semaines", "24 heures", "6 mois", "1 an après le début")))
C(Carte("sdrc-b-img2", "199-06", "imagerie", "IRM de hanche", "single", 5,
    "Suspicion de SDRC de hanche : intérêt de l’IRM ?",
    ["Éliminer une ostéonécrose"],
    ["Diagnostic différentiel", "Œdème"],
    "Rôle",
    "À la hanche, l’IRM sert surtout à éliminer une ostéonécrose ou une fracture de fatigue ; l’imagerie du SDRC vise un diagnostic différentiel.",
    COFER, saisie=unique("+Éliminer une ostéonécrose", "Mesurer la douleur", "Guider une infiltration", "Remplacer les critères de Budapest")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("sdrc-m-for1", "199-05", "maladies", "Formes du SDRC", "multiple", 5,
    "SDRC : formes cliniques ?",
    ["Ostéoporose transitoire de hanche", "Forme pseudo-inflammatoire", "Forme dystrophique", "Douleurs chroniques"],
    ["Algodystrophie", "Grossesse"],
    "Formes",
    "Formes : chaude pseudo-inflammatoire puis froide dystrophique, ostéoporose transitoire de hanche (femme enceinte au 3e trimestre), formes parcellaires, formes musculaires ; évolution vers des douleurs chroniques possible.",
    COFER, saisie=multiple("+Ostéoporose transitoire de hanche", "+Forme pseudo-inflammatoire", "+Forme dystrophique", "+Douleurs chroniques", "Forme hémorragique", "Forme tumorale")))
C(Carte("sdrc-m-for2", "199-05", "maladies", "Ostéoporose transitoire de grossesse", "single", 5,
    "Femme enceinte au 3e trimestre, coxalgie : évoquer ?",
    ["Ostéoporose transitoire de hanche"],
    ["Algodystrophie", "IRM"],
    "Diagnostic",
    "L’ostéoporose transitoire de hanche est une forme de SDRC de la femme enceinte au 3e trimestre ; risque de fracture du col.",
    COFER, saisie=unique("+Ostéoporose transitoire de hanche", "Arthrite septique", "Coxarthrose", "Ostéonécrose drépanocytaire")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("sdrc-i-epi1", "199-02", "mecanismes", "SDRC : physiopathologie", "multiple", 4,
    "SDRC : mécanismes ?",
    ["Inflammation neurogène", "Dysfonction du système nerveux autonome", "Sensibilisation centrale", "Réorganisation corticale"],
    ["Poignet", "Multifactoriel"],
    "SDRC",
    "SDRC : jusqu’à quelques pour cent des fractures du poignet ; femmes 3 pour 1. Physiopathologie multifactorielle : inflammation neurogène, dysfonction du système nerveux autonome, sensibilisation périphérique et centrale, réorganisation corticale. Aucun profil psychologique n’en est la cause.",
    BUDAPEST, saisie=multiple("+Inflammation neurogène", "+Dysfonction du système nerveux autonome", "+Sensibilisation centrale", "+Réorganisation corticale", "Profil psychologique hystérique", "Infection bactérienne latente")))
C(Carte("sdrc-i-epi2", "199-02", "sante-publique", "SDRC : épidémiologie", "vrai_faux", 4,
    "Algodystrophie : terrain et causes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fracture", "Sex-ratio"],
    "Épidémiologie",
    "Le SDRC complique jusqu’à quelques pour cent des fractures du poignet ; prédominance féminine (3 pour 1) ; aucun profil psychologique n’en est la cause.",
    BUDAPEST, saisie=vrai_faux("V Prédominance féminine | Prédominance masculine", "F Profil psychologique causal | Profil psychologique non causal", "V Complication possible des fractures du poignet | Complication inconnue des fractures du poignet")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("sdrc-z2-bud1", "199-04", "signes", "Critères de Budapest", "unique", 3,
    "Critères de Budapest : signes requis à l’examen ?",
    ["Au moins 2 catégories"],
    ["Douleur", "Membre"],
    "Critères",
    "Critères de Budapest : douleur continue disproportionnée à l’événement initial, symptômes dans ≥ 3 des 4 catégories (sensitive, vasomotrice, sudomotrice/œdème, motrice/trophique), signes à l’examen dans ≥ 2 catégories, absence d’autre diagnostic expliquant mieux le tableau. Biologie et bilan phosphocalcique normaux ; l’imagerie n’est pas indispensable si le tableau est typique.",
    BUDAPEST, saisie=unique("+Au moins 2 catégories", "Au moins 4 catégories", "Une catégorie", "Examen normal accepté")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("sdrc-b3-reed1", "199-07", "prises-en-charge", "SDRC : techniques de rééducation", "multiple", 2,
    "Syndrome douloureux régional complexe : techniques de rééducation ?",
    ["Thérapie miroir", "Bains écossais", "Imagerie motrice graduée"],
    ["Douleur", "Membre"],
    "Rééducation",
    "SDRC : rééducation précoce sous le seuil douloureux (pilier), bains écossais, thérapie miroir, imagerie motrice graduée, désensibilisation ; antalgiques de palier 1, traitements des douleurs neuropathiques ; bisphosphonates discutés ; calcitonine : indication retirée en 2013 (risque de cancer au long cours) ; prise en charge en centre de la douleur si rebelle.",
    SFETD, saisie=multiple("+Thérapie miroir", "+Bains écossais", "+Imagerie motrice graduée", "Immobilisation plâtrée prolongée", "Repos strict")))
C(Carte("sdrc-b3-calc1", "199-07", "medicaments", "SDRC : calcitonine", "unique", 3,
    "Calcitonine dans le SDRC : raison du retrait de l’indication ?",
    ["Risque de cancer au long cours"],
    ["Douleur", "Médicament"],
    "Retrait",
    "La calcitonine n’est plus indiquée dans le SDRC (indication retirée en 2013) en raison d’un risque de cancer au long cours ; traitement fondé sur la rééducation et les antalgiques.",
    ANSM, saisie=unique("+Risque de cancer au long cours", "Hypocalcémie mortelle", "Allergie croisée au poisson", "Inefficacité démontrée par un essai")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("sdrc-r3-dg1", "199-04", "imagerie", "SDRC typique : examens", "unique", 2,
    "SDRC de tableau typique : examen complémentaire indispensable au diagnostic ?",
    ["Aucun (diagnostic clinique)"],
    ["Douleur", "Membre"],
    "Diagnostic",
    "Le diagnostic de SDRC est clinique (critères de Budapest : douleur continue disproportionnée à l’événement initial, symptômes dans au moins 3 des 4 catégories, signes dans au moins 2, absence d’autre diagnostic expliquant mieux le tableau) ; l’imagerie n’est pas indispensable si le tableau est typique ; la biologie est normale (CRP normale).",
    COFER, saisie=unique("+Aucun (diagnostic clinique)", "Scintigraphie osseuse systématique", "IRM du membre atteint", "Électromyogramme")))
C(Carte("sdrc-r3-fav1", "199-03", "etiologies", "SDRC : facteurs favorisants", "truefalse", 2,
    "SDRC : immobilisation, vitamine C et causes neurologiques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Douleur", "Fracture"],
    "Facteurs",
    "Facteurs favorisants du SDRC : traumatisme (fracture du poignet surtout), chirurgie, immobilisation prolongée ou plâtre serré ; facteurs déclenchants neurologiques (AVC, lésion médullaire) ; certains médicaments ; la vitamine C après fracture du poignet a été proposée sur d’anciens essais mais son efficacité n’est pas confirmée.",
    COFER, saisie=vrai_faux("V Immobilisation prolongée favorisante | Immobilisation prolongée protectrice", "V Vitamine C sans preuve solide | Vitamine C de prévention recommandée", "V Un AVC peut déclencher un SDRC | Un AVC n’a pas de lien avec le SDRC")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("sdrc-ov1-scin", "199-06", "imagerie", "SDRC : hyperfixation aux trois temps", "unique", 3,
    "Syndrome douloureux régional complexe : examen montrant une hyperfixation aux trois temps ?",
    ["Scintigraphie osseuse"],
    ["Technétium", "Phase chaude"],
    "Imagerie",
    "SDRC de type 1 : diagnostic clinique (critères de Budapest) ; la scintigraphie osseuse montre une hyperfixation précoce et diffuse aux trois temps, l’IRM un œdème osseux, la radiographie une déminéralisation hétérogène tardive (après 3 à 4 semaines) ; l’imagerie sert surtout en cas de doute.",
    COFER, saisie=unique("+Scintigraphie osseuse", "IRM", "Radiographie", "Échographie")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("sdrc-ov4-dx1", "199-04", "maladies", "SDRC de type 1 après fracture du poignet", "unique", 6,
    "Fracture du poignet, main œdématiée, douleur disproportionnée, nerfs indemnes : diagnostic ?",
    ["SDRC de type 1"],
    ["Douleur disproportionnée", "Troubles vasomoteurs"],
    "Pas de lésion nerveuse",
    "SDRC de type 1 (ancienne algodystrophie) : douleur régionale continue, disproportionnée à l’événement déclenchant (fracture du radius distal, entorse, chirurgie), avec troubles sensitifs, vasomoteurs, sudoraux ou œdème, et moteurs ou trophiques, sans lésion nerveuse identifiée ; diagnostic clinique (critères de Budapest), biologie normale. Type 2 : même tableau après une lésion nerveuse identifiée.",
    COFER, saisie=unique("+SDRC de type 1", "Syndrome des loges", "Arthrite septique", "Syndrome du canal carpien")))
C(Carte("sdrc-ov4-type2", "199-01", "maladies", "SDRC de type 2 : lésion nerveuse", "unique", 7,
    "Section du nerf médian, puis main brûlante, œdématiée, moite : diagnostic ?",
    ["SDRC de type 2"],
    ["Lésion nerveuse identifiée", "Troubles vasomoteurs"],
    "Nerf lésé",
    "SDRC de type 2 (ancienne causalgie) : douleur régionale disproportionnée avec troubles vasomoteurs, sudoraux, œdème et troubles trophiques, après une lésion nerveuse identifiée, la douleur débordant le territoire du nerf. Sans lésion nerveuse identifiée : type 1. Prise en charge identique : antalgiques adaptés aux douleurs neuropathiques, rééducation sous le seuil douloureux.",
    SFETD, saisie=unique("+SDRC de type 2", "SDRC de type 1", "Névrome", "Syndrome du canal carpien")))
C(Carte("sdrc-ov4-rx1", "199-06", "imagerie", "SDRC débutant : radiographie normale", "unique", 6,
    "Entorse à J{7-10}, pied œdématié, douleur disproportionnée : aspect radiographique ?",
    ["Normale à ce stade"],
    ["Délai d’apparition", "3 à 4 semaines"],
    "Trop tôt",
    "SDRC : la radiographie est normale les premières semaines ; une déminéralisation hétérogène, mouchetée, sans pincement articulaire ni érosion, apparaît après 3 à 4 semaines. Le diagnostic reste clinique (critères de Budapest) ; scintigraphie et IRM sont réservées aux formes atypiques et au diagnostic différentiel.",
    COFER, saisie=unique("+Normale à ce stade", "Déminéralisation hétérogène mouchetée", "Pincement articulaire", "Ostéolyse")))
C(Carte("sdrc-ov4-hanche1", "199-05", "maladies", "SDRC de hanche du 3e trimestre", "unique", 5,
    "Grossesse de {28-36} SA, douleur de hanche mécanique progressive, boiterie : diagnostic ?",
    ["Ostéoporose transitoire"],
    ["Forme de SDRC", "IRM : œdème osseux"],
    "3e trimestre de grossesse",
    "Ostéoporose transitoire de hanche : forme de SDRC du 3e trimestre de grossesse ou de l’homme d’âge moyen, douleur mécanique de hanche et boiterie, radiographie normale puis déminéralisation de la tête fémorale ; IRM : œdème osseux diffus de la tête et du col, sans le liseré de l’ostéonécrose. Évolution favorable en quelques mois sous décharge et antalgiques.",
    COFER, saisie=unique("+Ostéoporose transitoire", "Ostéonécrose de la tête fémorale", "Coxite infectieuse", "Fracture de fatigue")))
C(Carte("sdrc-ov4-avc1", "199-03", "maladies", "SDRC du membre parétique après AVC", "unique", 7,
    "Hémiplégie {droite|gauche} après AVC, épaule douloureuse, main œdématiée : diagnostic ?",
    ["SDRC de type 1"],
    ["Syndrome épaule-main", "Membre parétique"],
    "Après AVC",
    "Après un AVC, le membre supérieur parétique peut développer un SDRC de type 1 (syndrome épaule-main) : épaule douloureuse et enraidie, main œdématiée, chaude puis froide, troubles vasomoteurs. Éliminer une thrombose veineuse et une subluxation de l’épaule ; prévention par le positionnement du bras et une mobilisation douce précoce.",
    SFETD, saisie=unique("+SDRC de type 1", "Capsulite rétractile", "Subluxation gléno-humérale", "Thrombose veineuse profonde")))
C(Carte("sdrc-ov4-froid1", "199-05", "maladies", "SDRC : forme froide tardive", "unique", 5,
    "SDRC {6-12} mois après fracture de cheville, pied froid, cyanosé : présentation ?",
    ["Forme froide"],
    ["Phase dystrophique", "Évolution tardive"],
    "Troubles trophiques",
    "SDRC : forme pseudo-inflammatoire (chaude) avec œdème, chaleur, rougeur, hypersudation ; forme froide ou dystrophique, souvent tardive : peau froide, cyanosée, fine, troubles des phanères, raideur articulaire et rétractions. Les deux phases ne se succèdent pas toujours ; la forme froide a un moins bon pronostic fonctionnel.",
    COFER, saisie=unique("+Forme froide", "Forme pseudo-inflammatoire", "Ostéoporose transitoire", "Forme migratrice")))

# --- questions nouvelles v69 ---
C(Carte("v69-199-01", "199-04", "signes", "Asymétrie à mesurer", "unique", 5,
    "SDRC : quelle asymétrie mesurer entre les deux membres ?",
    ["Température de la peau"],
    ["Signe vasomoteur", "Phase chaude ou froide"],
    "Au dos de la main",
    "Une différence de température ou de couleur entre les deux côtés fait partie des signes vasomoteurs des critères de Budapest.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Température de la peau", "Tension artérielle", "Saturation en oxygène", "Longueur osseuse")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-199-01", "199-01", "mecanismes", "SDRC", "unique", 5,
    "SDRC : quels symptômes accompagnent la douleur ?",
    ["Vasomoteurs, sudoraux, trophiques"],
    ["Sensoriels et moteurs aussi", "Budapest"],
    "Mécanisme",
    "Quatre catégories : sensoriels, vasomoteurs, sudomoteurs/œdème, moteurs/trophiques.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Vasomoteurs, sudoraux, trophiques", "Cognitifs", "Respiratoires", "Digestifs, urinaires, visuels")))
C(Carte("v70-199-02", "199-01", "signes", "SDRC", "unique", 5,
    "SDRC : douleur provoquée par le frôlement du drap ?",
    ["Allodynie"],
    ["Stimulus non douloureux", "Sensoriel"],
    "Sémiologie",
    "Allodynie : douleur par un stimulus normalement non douloureux ; hyperalgésie : réponse exagérée.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Allodynie", "Hyperalgésie primaire", "Paresthésie", "Anesthésie")))
C(Carte("v70-199-03", "199-01", "sante-publique", "SDRC", "unique", 5,
    "SDRC : terrain le plus fréquent ?",
    ["Femme de 40 à 60 ans"],
    ["Trois fois plus que les hommes", "Membre supérieur"],
    "Risque",
    "Prédominance féminine (3/1), pic vers 50 ans, membre supérieur plus souvent.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Femme de 40 à 60 ans", "Homme diabétique âgé", "Homme de 90 ans", "Garçon de 8 ans")))
C(Carte("v70-199-04", "199-01", "maladies", "SDRC", "unique", 5,
    "Causalgie : à quel type de SDRC correspond-elle ?",
    ["Type 2"],
    ["Lésion d’un nerf", "Brûlure"],
    "Diagnostic",
    "Type 2 (causalgie) : lésion nerveuse identifiée ; type 1 (algodystrophie) : aucune.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Type 2", "Type 1", "Type 3", "Aucun")))
C(Carte("v70-199-05", "199-01", "mecanismes", "SDRC", "unique", 5,
    "SDRC : pourquoi l’immobilité l’entretient-elle ?",
    ["Mésusage cortical du membre"],
    ["Représentation cérébrale altérée", "Thérapie miroir"],
    "Mécanisme",
    "Sous-utilisation et négligence modifient la carte corticale : remettre en mouvement.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Mésusage cortical du membre", "Infection osseuse chronique", "Déficit en calcium", "Ischémie aiguë")))
C(Carte("v70-199-06", "199-03", "medicaments", "SDRC", "unique", 5,
    "Vitamine C après fracture du poignet : quel intérêt discuté ?",
    ["Réduire le risque de SDRC"],
    ["500 mg/j, 50 jours", "Niveau de preuve modeste"],
    "Nutrition",
    "Vitamine C 500 mg/j pendant 50 jours : réduction possible, données discutées.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Réduire le risque de SDRC", "Accélérer la consolidation", "Éviter l’infection", "Traiter la douleur")))
C(Carte("v70-199-07", "199-03", "etiologies", "SDRC", "unique", 5,
    "SDRC : dans quelle proportion aucun facteur déclenchant n’est retrouvé ?",
    ["5 à 10 %"],
    ["Formes primitives", "Chercher traumatisme minime"],
    "Fréquence",
    "Un facteur déclenchant est trouvé dans plus de 90 % des cas.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+5 à 10 %", "75 %", "50 %", "90 %")))
C(Carte("v70-199-08", "199-03", "etiologies", "SDRC", "unique", 5,
    "SDRC du pied : cause traumatique la plus banale ?",
    ["Entorse de cheville"],
    ["Sans fracture", "Immobilisation"],
    "Étiologie",
    "Même un traumatisme mineur suffit : la gravité n’est pas liée au risque.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Entorse de cheville", "Fracture du crâne", "Lombalgie", "Plaie du mollet")))
C(Carte("v70-199-09", "199-03", "etiologies", "SDRC", "unique", 5,
    "SDRC : la gravité du traumatisme prédit-elle le risque ?",
    ["Non"],
    ["Entorse bénigne possible", "Douleur initiale intense"],
    "Principe",
    "Le risque n’est pas proportionnel au traumatisme ; la douleur initiale intense, si.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Non", "Non, sauf chez l’enfant", "Oui, proportionnel", "Oui, si fracture ouverte")))
C(Carte("v70-199-10", "199-03", "prises-en-charge", "SDRC", "unique", 5,
    "Douleur > 5/10 une semaine après une fracture du poignet : que faire ?",
    ["Desserrer, traiter, revoir"],
    ["Facteur prédictif", "Antalgie efficace"],
    "Prise en charge",
    "Une douleur intense la première semaine prédit le SDRC : contrôler le plâtre et l’antalgie.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Desserrer, traiter, revoir", "Attendre 6 semaines", "Resserrer le plâtre une semaine", "Replâtrer serré")))
C(Carte("v70-199-11", "199-03", "sante-publique", "SDRC", "unique", 5,
    "SDRC : l’origine est-elle purement psychologique ?",
    ["Non"],
    ["Anxiété possible mais non causale", "Ne pas culpabiliser"],
    "Principe",
    "L’anxiété peut aggraver mais ne cause pas le SDRC : l’expliquer au patient.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Non", "Non, sauf dépression connue", "Oui, si anxiété", "Oui, chez la femme")))
C(Carte("v70-199-12", "199-04", "scores", "SDRC", "unique", 5,
    "Critères de Budapest : combien de catégories de symptômes et signes ?",
    ["4"],
    ["Sensoriel, vasomoteur", "sudomoteur, moteur"],
    "Nombre",
    "3 symptômes sur 4 catégories rapportés et 2 signes sur 4 constatés.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+4", "2", "7", "11")))
C(Carte("v70-199-13", "199-04", "signes", "SDRC", "unique", 5,
    "SDRC débutant : aspect de la main ?",
    ["Rouge, chaude, gonflée"],
    ["Sueurs", "Pseudo-inflammatoire"],
    "Sémiologie",
    "Phase chaude : œdème, rougeur, sueurs ; phase froide : peau pâle, atrophie, raideur.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Rouge, chaude, gonflée", "Blanche et sèche", "Noire", "Normale")))
C(Carte("v70-199-14", "199-04", "signes", "SDRC", "unique", 5,
    "SDRC phase froide : aspect de la main ?",
    ["Pâle, atrophique, raide"],
    ["Ongles striés", "Rétraction"],
    "Sémiologie",
    "Phase tardive : peau fine, froide, ongles cassants, rétraction capsulo-ligamentaire.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Pâle, atrophique, raide", "Rouge et moite", "Bulleuse", "Purulente")))
C(Carte("v70-199-15", "199-04", "maladies", "SDRC", "unique", 5,
    "Genou chaud et enflé, fièvre : à éliminer avant de parler de SDRC ?",
    ["Arthrite septique"],
    ["Ponction", "CRP élevée"],
    "Diagnostic",
    "Fièvre, adénopathie ou CRP élevée ne cadrent pas avec un SDRC.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Arthrite septique", "Tendinite", "Fibromyalgie", "Entorse")))
C(Carte("v70-199-16", "199-04", "maladies", "SDRC", "unique", 5,
    "Mollet gonflé sous plâtre : que chercher avant d’évoquer un SDRC ?",
    ["Thrombose veineuse"],
    ["Écho-Doppler", "Immobilisation"],
    "Diagnostic",
    "L’œdème d’un membre immobilisé doit faire chercher une phlébite.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Thrombose veineuse", "Varices", "Lymphome", "Lymphœdème primitif")))
C(Carte("v70-199-17", "199-04", "biologie", "SDRC", "unique", 5,
    "Vitesse de sédimentation dans un SDRC non compliqué ?",
    ["Normale"],
    ["Pas de syndrome inflammatoire", "Contraste clinique"],
    "Biologie",
    "Contraste entre l’aspect inflammatoire local et une biologie normale.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Normale", "Très élevée", "Nulle", "Doublée chaque semaine")))
C(Carte("v70-199-18", "199-04", "signes", "SDRC", "unique", 5,
    "SDRC : épanchement articulaire analysé, liquide attendu ?",
    ["Mécanique"],
    ["< 2 000 éléments/mm³", "Pas de cristal"],
    "Sémiologie",
    "Un épanchement est possible ; le liquide est mécanique, pauvre en cellules.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Mécanique", "Purulent", "Hémorragique", "Inflammatoire")))
C(Carte("v70-199-19", "199-04", "maladies", "SDRC", "unique", 5,
    "Douleur du pied, os fissuré par la marche : diagnostic différentiel du SDRC ?",
    ["Fracture de fatigue"],
    ["Surcharge", "IRM"],
    "Diagnostic",
    "La fissure osseuse donne douleur mécanique et œdème osseux à l’IRM.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Fracture de fatigue", "Tendinite d’Achille", "Sciatique", "Verrue")))
C(Carte("v70-199-20", "199-04", "prises-en-charge", "SDRC", "unique", 5,
    "SDRC évoqué : quel critère reste obligatoire à la fin de la démarche ?",
    ["Aucun autre diagnostic n’explique"],
    ["Budapest", "Élimination"],
    "Prise en charge",
    "Quatrième critère de Budapest : rien d’autre n’explique mieux les signes.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Aucun autre diagnostic n’explique", "Avis du chirurgien", "Une scintigraphie doit être positive", "Bilan psychiatrique")))
C(Carte("v70-199-21", "199-05", "maladies", "SDRC", "unique", 5,
    "SDRC de l’enfant : siège le plus touché ?",
    ["Pied et cheville"],
    ["Fille de 10-13 ans", "Forme froide"],
    "Anatomie",
    "Chez l’enfant : fille, pied et cheville, forme froide d’emblée, bon pronostic.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Pied et cheville", "Épaule", "Hanche et genou", "Mâchoire")))
C(Carte("v70-199-22", "199-06", "imagerie", "SDRC", "unique", 5,
    "IRM précoce d’un SDRC : signal osseux ?",
    ["Œdème médullaire"],
    ["Hypersignal T2", "Inconstant"],
    "Imagerie",
    "Hypersignal T2 de la moelle, multifocal, sans trait ni destruction.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Œdème médullaire", "Fracture nette", "Séquestre", "Tumeur")))
C(Carte("v70-199-23", "199-07", "medicaments", "SDRC", "unique", 5,
    "SDRC : traitement physique contre-indiqué ?",
    ["Mobilisation forcée douloureuse"],
    ["Infradouloureux", "Aggravation"],
    "Repère",
    "La rééducation reste sous le seuil douloureux, sinon elle entretient le SDRC.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+Mobilisation forcée douloureuse", "Marche en piscine", "Balnéothérapie en eau tiède", "Ergothérapie")))
C(Carte("v70-199-24", "199-07", "sante-publique", "SDRC", "unique", 5,
    "SDRC : que dire de l’évolution au patient ?",
    ["Guérison lente, 12 à 24 mois"],
    ["Favorable le plus souvent", "Séquelles possibles"],
    "Santé publique",
    "Évolution souvent favorable en 1 à 2 ans, séquelles de raideur ou douleur possibles.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+Guérison lente, 12 à 24 mois", "Guérison en 1 à 2 semaines", "Maladie toujours incurable", "Paralysie définitive")))
C(Carte("v70-199-25", "199-07", "prises-en-charge", "SDRC", "unique", 5,
    "SDRC : l’immobilisation est-elle un traitement ?",
    ["Non, effet aggravant"],
    ["Mobilisation précoce", "Décharge partielle possible"],
    "Principe",
    "L’immobilisation entretient le SDRC : bouger tôt, orthèse seulement transitoire.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+Non, effet aggravant", "Non, sauf plâtre de 3 mois", "Oui, 6 semaines", "Oui, par attelle rigide")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-199-26", "199-05", "signes", "SDRC", "unique", 5,
    "Algodystrophie : comment nommer l’ancien syndrome épaule-main ?",
    ["SDRC de type 1"],
    ["Sans lésion nerveuse", "Après traumatisme"],
    "Sémiologie",
    "Le type 2 (causalgie) suit une lésion nerveuse identifiée.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+SDRC de type 1", "Capsulite septique", "Neuropathie ulnaire", "Fibromyalgie")))
C(Carte("v70-199-27", "199-06", "biologie", "SDRC", "unique", 4,
    "Syndrome douloureux régional complexe : que vaut la CRP ?",
    ["Normale"],
    ["Pas de syndrome inflammatoire", "Contraste avec l’aspect local"],
    "Biologie",
    "Une CRP élevée fait chercher une infection ou une arthrite.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Normale", "> 100 mg/L", "Triplée", "Très élevée la nuit")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-199-28", "199-07", "prises-en-charge", "SDRC", "unique", 7,
    "Fracture du poignet : quelle vitamine a été étudiée pour prévenir le SDRC ?",
    ["Vitamine C"],
    ["500 mg par jour", "Preuves discutées"],
    "Nutrition",
    "La mobilisation précoce reste le principal moyen.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+Vitamine C", "Vitamine B9", "Vitamine K", "Vitamine B1")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-199-29", "199-05", "mecanismes", "SDRC", "unique", 7,
    "SDRC de type 2 : qu’est-ce qui le distingue ?",
    ["Une lésion nerveuse"],
    ["Causalgie", "Territoire dépassé"],
    "Mécanisme",
    "Le type 1 survient sans atteinte nerveuse identifiée.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Une lésion nerveuse", "Une infection", "Une fracture ouverte", "Une immobilisation longue")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-199-30", "199-06", "imagerie", "SDRC", "unique", 6,
    "SDRC suspecté : quel cliché demander en premier ?",
    ["Radiographies comparatives"],
    ["Les deux côtés", "Interligne conservé"],
    "Imagerie",
    "Le diagnostic reste clinique, selon les critères de Budapest.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Radiographies comparatives", "TEP-scanner", "Arthroscanner", "Artériographie")))
C(Carte("v70-199-31", "199-07", "prises-en-charge", "SDRC", "unique", 7,
    "SDRC : combien de guérisons spontanées à un an environ ?",
    ["Environ 80 %"],
    ["Régression lente", "Séquelles dans 10 % des cas"],
    "Proportion",
    "Annoncer une durée de 12 à 24 mois.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+Environ 80 %", "Environ 5 %", "Environ 20 %", "Environ 100 %")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-199-32", "199-01", "signes", "SDRC", "unique", 7,
    "SDRC : quel terme désigne une sensation de membre étranger ?",
    ["Négligence du membre"],
    ["Trouble du schéma corporel", "Mouvement lent"],
    "Sémiologie",
    "Imagerie motrice et miroir utiles.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Négligence du membre", "Héminégligence spatiale", "Agnosie visuelle", "Cécité corticale")))
C(Carte("v70-199-33", "199-01", "maladies", "SDRC", "unique", 7,
    "SDRC : après quel délai médian débute-t-il après un traumatisme ?",
    ["Quelques semaines"],
    ["Souvent au retrait du plâtre", "Douleur qui ne décroît pas"],
    "Diagnostic",
    "Une nouvelle évaluation à 3 mois.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Quelques semaines", "Quelques minutes", "Deux ans", "Quelques secondes")))
C(Carte("v70-199-34", "199-01", "maladies", "SDRC", "unique", 7,
    "SDRC : quel segment d’un membre est le plus souvent touché ?",
    ["Extrémité distale"],
    ["Main ou pied", "Épaule plus rarement"],
    "Anatomie",
    "Syndrome épaule-main possible.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Extrémité distale", "Racine du membre", "Diaphyse", "Milieu de cuisse")))
C(Carte("v70-199-35", "199-03", "etiologies", "SDRC", "unique", 7,
    "SDRC : quel facteur psychologique majore le risque ?",
    ["Anxiété"],
    ["Peur du mouvement", "Catastrophisme"],
    "Étiologie",
    "Pas de personnalité prédisposante démontrée.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Anxiété", "Schizophrénie", "Hypocondrie délirante", "Trouble bipolaire")))
C(Carte("v70-199-36", "199-03", "etiologies", "SDRC", "unique", 7,
    "SDRC sans traumatisme : quelle affection viscérale peut le précéder ?",
    ["Infarctus du myocarde"],
    ["Syndrome épaule-main", "Côté gauche"],
    "Étiologie",
    "Aujourd’hui rare avec la mobilisation précoce.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Infarctus du myocarde", "Appendicite", "Cystite", "Otite")))
C(Carte("v70-199-37", "199-03", "sante-publique", "SDRC", "unique", 7,
    "Fracture du poignet : quelle consigne prévient la raideur et le SDRC ?",
    ["Bouger les doigts tôt"],
    ["Dès le premier jour", "Main surélevée"],
    "Santé publique",
    "Et traiter la douleur.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Bouger les doigts tôt", "Garder la main pendante", "Porter des charges", "Bander les doigts")))
C(Carte("v70-199-38", "199-04", "imagerie", "SDRC", "unique", 7,
    "Scintigraphie d’un SDRC débutant : quel aspect ?",
    ["Hyperfixation régionale"],
    ["Aux trois temps", "Déborde l’articulation"],
    "Imagerie",
    "Inutile si le tableau est typique.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Hyperfixation régionale", "Hypofixation rachidienne", "Fixation diffuse du squelette", "Fixation thyroïdienne")))
C(Carte("v70-199-39", "199-04", "signes", "SDRC", "unique", 7,
    "SDRC : où chercher les troubles trophiques sur la main ?",
    ["Ongles, poils, peau"],
    ["Quatrième catégorie de Budapest", "Comparer au côté sain"],
    "Sémiologie",
    "Quatrième catégorie avec la motricité.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Ongles, poils, peau", "Paupières et lèvres", "Gencives et dents", "Cartilage et tendons")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-199-40", "199-02", "etiologies", "SDRC", "unique", 7,
    "SDRC : quel facteur déclenchant est le plus fréquent ?",
    ["Traumatisme"],
    ["Fracture du poignet", "Même minime"],
    "Risque",
    "Chirurgie ensuite.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Traumatisme", "Infection", "Vaccination", "Régime")))
C(Carte("v70-199-41", "199-02", "sante-publique", "SDRC", "unique", 7,
    "SDRC : à quel âge est-il le plus fréquent ?",
    ["50 à 70 ans"],
    ["Trois femmes pour un homme", "Membre supérieur"],
    "Repère",
    "L’enfant est surtout atteint au pied.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+50 à 70 ans", "10 à 15 ans", "20 à 25 ans", "Après 90 ans")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-199-42", "199-05", "signes", "Syndrome douloureux régional complexe", "unique", 7,
    "SDRC après infarctus, coude épargné : quelle forme clinique bipolaire ?",
    ["Syndrome épaule-main"],
    ["Membre supérieur", "Deux articulations à distance"],
    "Sémiologie",
    "La rééducation évite la capsulite.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Syndrome épaule-main", "Syndrome de Volkmann", "Syndrome du défilé", "Maladie de Dupuytren")))
C(Carte("v71-199-01", "199-01", "signes", "Distribution de la douleur", "unique", 6,
    "Main entière douloureuse après une fracture du poignet : quelle distribution ?",
    ["Régionale, hors territoire nerveux"],
    ["SDRC", "Disproportionnée"],
    "Distribution",
    "La douleur déborde tout territoire tronculaire ou radiculaire. Un territoire précis ferait chercher une compression.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Régionale, hors territoire nerveux", "Limitée au nerf médian", "Limitée à une racine", "Limitée à un doigt")))
C(Carte("v71-199-02", "199-01", "signes", "Troubles vasomoteurs", "unique", 5,
    "Main tantôt rouge et chaude, tantôt froide et bleue : quels troubles ?",
    ["Vasomoteurs"],
    ["Asymétrie de température", "Budapest"],
    "Troubles",
    "Une différence de plus de 1 °C avec l’autre côté est un argument. Une phase chaude précède souvent une phase froide.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Vasomoteurs", "Moteurs", "Trophiques", "Sudoraux")))
C(Carte("v71-199-03", "199-01", "signes", "Allodynie", "unique", 4,
    "Un coton effleurant la peau fait mal : quel terme ?",
    ["Allodynie"],
    ["Stimulus normalement indolore", "Douleur neuropathique"],
    "Terme",
    "L’hyperalgésie est une réponse exagérée à un stimulus déjà douloureux.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Allodynie", "Hyperalgésie", "Anesthésie", "Causalgie")))
C(Carte("v71-199-04", "199-01", "signes", "Négligence du membre", "unique", 7,
    "« Cette main n’est plus la mienne » après une entorse : quel phénomène ?",
    ["Négligence du membre"],
    ["SDRC", "Thérapie en miroir"],
    "Phénomène",
    "Le cerveau intègre mal le membre douloureux. La thérapie en miroir vise ce trouble.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Négligence du membre", "Simulation", "Hémiplégie", "Membre fantôme")))
C(Carte("v71-199-05", "199-01", "medicaments", "Médicament abandonné", "unique", 8,
    "Calcitonine au long cours : quel risque a fait abandonner ce traitement ?",
    ["Risque de cancer"],
    ["Agence européenne, 2012", "Usage court seulement"],
    "Risque",
    "Le bénéfice dans le SDRC était faible. La rééducation non douloureuse reste la base.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Risque de cancer", "Risque d’addiction", "Risque de surdité", "Risque de cataracte")))
C(Carte("v71-199-06", "199-01", "sante-publique", "Qui est touché", "unique", 4,
    "SDRC : quel profil de patient rencontre-t-on le plus ?",
    ["Femme de 40 à 60 ans"],
    ["Trois femmes pour un homme", "Après fracture"],
    "Profil",
    "Le poignet après fracture est la localisation classique.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Femme de 40 à 60 ans", "Garçon de 5 à 10 ans", "Homme de 20 à 30 ans", "Homme de plus de 80 ans")))
C(Carte("v71-199-07", "199-01", "mecanismes", "Main qui ne sert plus", "unique", 8,
    "Membre trop protégé : quel changement cérébral entretient la douleur ?",
    ["Mésusage cortical"],
    ["Représentation du membre", "Miroir"],
    "Changement",
    "La zone du cortex qui représente la main rétrécit. Bouger tôt et sans douleur la restaure.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Mésusage cortical", "Atrophie hippocampique", "Démyélinisation", "Hypertension intracrânienne")))
C(Carte("v71-199-08", "199-01", "signes", "Délai d’apparition", "unique", 5,
    "Fracture du poignet : quand voit-on apparaître un SDRC ?",
    ["Quelques semaines après"],
    ["Souvent au retrait du plâtre", "Gonflement"],
    "Délai",
    "Une douleur excessive sous plâtre doit d’abord faire vérifier un syndrome des loges ou une compression.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Quelques semaines après", "Quelques minutes après", "Un an après", "Dix ans après")))
C(Carte("v71-199-09", "199-01", "signes", "Siège", "unique", 4,
    "SDRC : pourquoi parle-t-on de syndrome épaule-main ou de pied ?",
    ["Atteinte de l’extrémité distale"],
    ["Main, pied", "Déborde la lésion"],
    "Siège",
    "La douleur touche surtout main ou pied, quel que soit le point de départ.",
    ("Harden RN et al. · Critères de Budapest validés (Pain 2010)", "https://doi.org/10.1016/j.pain.2010.04.020"), saisie=unique("+Atteinte de l’extrémité distale", "Atteinte du tronc", "Atteinte du visage", "Atteinte du bassin")))
C(Carte("v71-199-10", "199-07", "sante-publique", "Un an après", "unique", 5,
    "Quelle part des SDRC guérit en un an environ ?",
    ["80 %"],
    ["Guérison lente", "Rééducation"],
    "Part",
    "Rassurer sur l’évolution fait partie du traitement.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+80 %", "5 %", "15 %", "30 %")))
C(Carte("v71-199-11", "199-07", "medicaments", "Vitamine du poignet", "unique", 6,
    "Quelle vitamine d’agrumes pourrait prévenir une algodystrophie ?",
    ["Vitamine C"],
    ["500 mg par jour", "Preuve discutée"],
    "Vitamine",
    "Une immobilisation courte et la mobilisation des doigts comptent davantage.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+Vitamine C", "Vitamine A", "Vitamine K", "Vitamine B6")))
C(Carte("v71-199-12", "199-07", "prises-en-charge", "Forcer fait mal", "unique", 3,
    "Quelle kinésithérapie aggrave un SDRC ?",
    ["Mobilisation forcée"],
    ["Rester sous le seuil de la douleur", "Pas de repos strict"],
    "Technique",
    "On progresse par petites étapes non douloureuses.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+Mobilisation forcée", "Balnéothérapie", "Thérapie miroir", "Imagerie motrice")))
C(Carte("v71-199-13", "199-07", "prises-en-charge", "Le miroir", "unique", 5,
    "Quelle technique fait bouger la main saine devant une glace ?",
    ["Thérapie miroir"],
    ["Tromper le cerveau", "SDRC, membre fantôme"],
    "Technique",
    "Elle s’intègre à l’imagerie motrice graduée.",
    ("SFETD · Syndrome douloureux régional complexe", "https://www.sfetd-douleur.org"), saisie=unique("+Thérapie miroir", "Hypnose", "Biofeedback", "Électrothérapie")))
