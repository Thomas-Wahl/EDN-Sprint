"""Item 239 · Acrosyndromes."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CEMV = ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr")
ACR = ("ACR/EULAR 2013 · Critères de classification de la sclérodermie systémique", "https://doi.org/10.1136/annrheumdis-2013-204424")
SNFMI = ("SNFMI · Société nationale française de médecine interne", "https://www.snfmi.org")
CEDEF = ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org")

LOT = Lot(items=[239], theme={239: "cardio"}, icone={239: "joint"}, etiquette={239: "Acrosyndromes"})
C = LOT.cartes.append

C(Carte("acro-def", "239-01", "maladies", "Définitions des acrosyndromes", "match", 2,
    "Associe chaque acrosyndrome à sa définition",
    ["Raynaud : paroxystique, déclenché par le froid"],
    ["Paroxystique ou permanent", "Douloureux ou non"],
    "Définitions",
    "Raynaud : acrosyndrome vasculaire paroxystique déclenché par le froid, avec phase syncopale. Acrocyanose : cyanose permanente, indolore, des extrémités. Érythermalgie : crises de rougeur, chaleur et brûlure déclenchées par la chaleur. Ischémie digitale : douleur et cyanose permanentes, risque de nécrose. Engelure : lésions inflammatoires dues au froid humide.",
    CEMV, saisie=appariement(("Doigts blancs au froid, par crises", "Phénomène de Raynaud"), ("Mains froides et bleues en permanence, indolores", "Acrocyanose"),
                             ("Pieds rouges et brûlants à la chaleur", "Érythermalgie"), ("Doigt bleu, douloureux, permanent", "Ischémie digitale"))))
C(Carte("acro-def2", "239-01", "maladies", "Paroxystique ou permanent", "sort", 2,
    "Range chaque acrosyndrome : paroxystique ou permanent ?",
    ["Paroxystiques : Raynaud, érythermalgie"],
    ["Crises ou continu", "Urgence si permanent et douloureux"],
    "Temporalité",
    "Paroxystiques : phénomène de Raynaud, érythermalgie. Permanents : acrocyanose (indolore, bénigne), ischémie digitale (douloureuse, urgence). Les engelures évoluent sur quelques semaines en saison froide.",
    CEMV, saisie=tri("Paroxystique", "Permanent", a=["Phénomène de Raynaud", "Érythermalgie"], b=["Acrocyanose", "Ischémie digitale"])))
C(Carte("acro-raynaud", "239-02", "signes", "Phases du phénomène de Raynaud", "order", 1,
    "Ordonne les phases du phénomène de Raynaud",
    ["Syncopale, asphyxique, hyperhémique"],
    ["Phase blanche obligatoire", "Froid ou émotion"],
    "Trois phases",
    "Phase syncopale : doigts blancs, exsangues, froids, bien délimités, hypoesthésiques (obligatoire au diagnostic). Phase asphyxique : cyanose. Phase hyperhémique : rougeur douloureuse de recoloration. Seule la phase syncopale est indispensable.",
    CEMV, saisie=ordre("Syncopale (blanche)", "Asphyxique (bleue)", "Hyperhémique (rouge)"),
    precisions=[P("Phase indispensable au diagnostic ?", ["Syncopale", "Phase syncopale", "Phase blanche"])]))
C(Carte("acro-erythermalgie", "239-02", "maladies", "Érythermalgie", "multi", 3,
    "Caractéristiques de l’érythermalgie ?",
    ["Crises de brûlure, rougeur, chaleur, soulagées par le froid"],
    ["Pieds surtout", "Syndrome myéloprolifératif"],
    "Facteur déclenchant",
    "Érythermalgie : crises de douleurs brûlantes avec rougeur et chaleur des extrémités (pieds surtout), déclenchées par la chaleur, l’effort ou la station debout, soulagées par le froid. Rechercher un syndrome myéloprolifératif (thrombocytémie essentielle, Vaquez) : NFS ; l’aspirine est alors efficace.",
    CEMV, saisie=multiple("+Douleur à type de brûlure", "+Soulagée par l’eau froide", "+Déclenchée par la chaleur", "+Rechercher une thrombocytémie", "Déclenchée par le froid", "Pâleur digitale en trois phases")))
C(Carte("acro-acrocyanose", "239-02", "maladies", "Acrocyanose", "truefalse", 2,
    "Vrai ou faux sur l’acrocyanose",
    ["Permanente, indolore, bénigne"],
    ["Femme jeune mince", "Hyperhidrose"],
    "Bénigne",
    "L’acrocyanose est une cyanose permanente, indolore, des mains et des pieds, aggravée par le froid, souvent avec hyperhidrose, chez la femme jeune mince (penser à l’anorexie mentale). Pouls normaux, pas de trouble trophique ; aucun examen n’est nécessaire.",
    CEMV, saisie=vrai_faux("V Elle est indolore | Elle est très douloureuse", "V Les pouls sont normaux | Les pouls sont abolis", "F Elle évolue vers la nécrose digitale | Elle n’évolue pas vers la nécrose digitale", "V Elle peut accompagner une anorexie mentale | Elle exclut une anorexie mentale")))
C(Carte("acro-ischemie", "239-02", "maladies", "Ischémie digitale", "multi", 3,
    "Causes d’ischémie digitale permanente ?",
    ["Embolie, sclérodermie, Buerger, microtraumatismes, toxiques"],
    ["Urgence", "Manœuvre d’Allen, écho-Doppler"],
    "Causes",
    "Ischémie digitale : douleur, cyanose fixe, froideur, risque de nécrose. Causes : embolie (cardiaque, anévrysme), athérome, sclérodermie, thromboangéite oblitérante (Buerger, fumeur jeune), vascularites, syndrome du marteau hypothénar, cryoglobulinémie, toxiques (cocaïne, dérivés de l’ergot).",
    CEMV, saisie=multiple("+Embolie d’origine cardiaque", "+Thromboangéite oblitérante", "+Syndrome du marteau hypothénar", "+Dérivés de l’ergot de seigle", "Acrocyanose", "Engelures")))
C(Carte("acro-primsec", "239-03", "signes", "Raynaud primitif ou secondaire", "sort", 2,
    "Range chaque élément : en faveur d’un Raynaud primitif ou secondaire ?",
    ["Primitif : jeune femme, pouce épargné, examen normal"],
    ["Capillaroscopie", "Troubles trophiques"],
    "Primitif ou secondaire",
    "Primitif (maladie de Raynaud) : femme jeune, début à l’adolescence, antécédents familiaux, atteinte bilatérale symétrique, pouce épargné, pas de trouble trophique, capillaroscopie et AAN normaux. Secondaire : début après 40 ans ou chez l’homme, atteinte asymétrique ou du pouce, ulcérations ou cicatrices pulpaires, signes de connectivite, capillaroscopie anormale.",
    CEMV, saisie=tri("Primitif", "Secondaire", a=["Début à 15 ans", "Pouces épargnés", "Antécédents familiaux"],
                     b=["Début à 55 ans", "Ulcération pulpaire", "Mégacapillaires"])))
C(Carte("acro-sec-causes", "239-03", "etiologies", "Causes de Raynaud secondaire", "multi", 2,
    "Causes de phénomène de Raynaud secondaire ?",
    ["Sclérodermie, médicaments, vibrations, compressions"],
    ["Médicaments vasoconstricteurs", "Engins vibrants"],
    "Secondaire",
    "Causes : connectivites (sclérodermie systémique surtout, lupus, Sjögren), médicaments (bêtabloquants, dérivés de l’ergot, chimiothérapies, triptans), maladie des engins vibrants, syndrome du défilé thoraco-brachial, cryoglobulinémie, hypothyroïdie.",
    CEMV, saisie=multiple("+Sclérodermie systémique", "+Bêtabloquant", "+Usage d’un marteau-piqueur", "+Lupus", "Inhibiteur calcique", "Dérivés nitrés")))
C(Carte("acro-primsec2", "239-03", "signes", "Signes d’alerte d’un Raynaud", "truefalse", 3,
    "Vrai ou faux sur l’orientation d’un phénomène de Raynaud",
    ["Atteinte du pouce : secondaire"],
    ["Examen des pulpes", "Interrogatoire médicamenteux"],
    "Alerte",
    "Évoquent une cause secondaire : début tardif, homme, asymétrie, atteinte du pouce, troubles trophiques, crises prolongées ou très douloureuses, signes extra-digitaux (arthralgies, sclérodactylie, dysphagie), Allen pathologique.",
    CEMV, saisie=vrai_faux("V L’atteinte du pouce oriente vers une forme secondaire | L’atteinte du pouce oriente vers une forme primitive", "V Un début après 40 ans doit inquiéter | Un début après 40 ans est typique d’une forme primitive",
                           "F Un Raynaud symétrique de la jeune fille impose un scanner | Un Raynaud symétrique de la jeune fille ne nécessite pas de scanner", "V Une dysphagie oriente vers une sclérodermie | Une dysphagie oriente vers une forme primitive")))
C(Carte("acro-sclero", "239-04", "signes", "Signes cutanés de la sclérodermie", "multi", 3,
    "Signes dermatologiques de la sclérodermie systémique ?",
    ["Sclérodactylie, télangiectasies, calcinose, ulcérations pulpaires"],
    ["Critères ACR/EULAR 2013", "Doigts boudinés"],
    "Sclérose",
    "Sclérodermie : doigts boudinés, sclérodactylie, sclérose cutanée remontant au-delà des métacarpophalangiennes, ulcérations et cicatrices pulpaires déprimées, télangiectasies, calcinose sous-cutanée, microstomie, dyschromie.",
    ACR, saisie=multiple("+Sclérodactylie", "+Télangiectasies", "+Calcinose", "+Cicatrices pulpaires déprimées", "Vésicules prurigineuses", "Bulles tendues")))
C(Carte("acro-allen", "239-05", "methodologie", "Manœuvre d’Allen", "order", 3,
    "Ordonne la réalisation de la manœuvre d’Allen",
    ["Compresser radiale et ulnaire, poing, relâcher une artère"],
    ["Tester chaque artère", "Recoloration en moins de 5 s"],
    "Allen",
    "Compression simultanée des artères radiale et ulnaire, ouverture-fermeture du poing pour blanchir la paume, relâchement d’une seule artère : la paume doit se recolorer en quelques secondes. Un retard signe une occlusion de l’arcade ou de l’artère relâchée. On teste ensuite l’autre artère.",
    CEMV, saisie=ordre("Comprimer radiale et ulnaire", "Fermer et ouvrir le poing", "Relâcher une seule artère", "Observer la recoloration")))
C(Carte("acro-photo", "239-06", "signes", "Phase syncopale", "multi", 1,
    "Aspect d’un doigt en phase syncopale de Raynaud ?",
    ["Blanc, exsangue, bien délimité, froid"],
    ["Démarcation franche", "Un ou plusieurs doigts"],
    "Couleur",
    "Phase syncopale : un ou plusieurs doigts blancs, exsangues, froids, insensibles, avec une limite nette avec la peau saine, durant quelques minutes.",
    CEMV, saisie=multiple("+Doigt blanc exsangue", "+Limite nette", "+Froid et hypoesthésique", "Rougeur chaude", "Cyanose permanente")))
C(Carte("acro-photo2", "239-06", "signes", "Raynaud ou ischémie", "single", 3,
    "Doigt blanc par crises de 10 minutes au froid, recoloration complète ensuite ?",
    ["Phénomène de Raynaud"],
    ["Recoloration", "Paroxystique"],
    "Réversible",
    "Le phénomène de Raynaud est réversible et paroxystique : après la crise, le doigt redevient normal. Une ischémie digitale est permanente et douloureuse.",
    CEMV, saisie=unique("+Phénomène de Raynaud", "Ischémie digitale", "Acrocyanose", "Engelure")))
C(Carte("acro-engelure", "239-07", "maladies", "Engelures", "multi", 2,
    "Caractéristiques des engelures ?",
    ["Papules violacées des doigts et orteils, froid humide"],
    ["Automne-hiver", "Lupus engelure en diagnostic différentiel"],
    "Exposition non gelante",
    "Engelures : papules ou nodules violacés, œdémateux, prurigineux ou douloureux, des doigts et orteils, apparaissant en saison froide et humide (froid non gelant), chez la femme jeune ; guérison spontanée. Diagnostic différentiel : lupus engelure.",
    CEDEF, saisie=multiple("+Lésions violacées des orteils", "+Froid humide", "+Prurit ou douleur", "+Saison froide", "Gel des tissus avec nécrose", "Survenue estivale")))
C(Carte("acro-allen2", "239-08", "signes", "Interprétation de la manœuvre d’Allen", "single", 4,
    "Artère radiale relâchée, paume pâle 15 secondes : interprétation ?",
    ["Occlusion radiale ou de l’arcade"],
    ["Recoloration normale rapide", "Avant ponction radiale"],
    "Retard",
    "Si, après relâchement de l’artère radiale, la paume reste pâle au-delà de quelques secondes, l’artère radiale ou l’arcade palmaire est occluse. La manœuvre se fait aussi avant une ponction ou un cathétérisme radial.",
    CEMV, saisie=unique("+Occlusion radiale ou palmaire", "Occlusion ulnaire isolée", "Test normal", "Phénomène de Raynaud primitif")))
C(Carte("acro-bilan", "239-09", "biologie", "AAN et capillaroscopie", "multi", 2,
    "Bilan de première intention devant un phénomène de Raynaud ?",
    ["Capillaroscopie et anticorps antinucléaires"],
    ["Distinguer primitif et secondaire", "Mégacapillaires"],
    "Microcirculation",
    "Devant un phénomène de Raynaud, capillaroscopie péri-unguéale et anticorps antinucléaires distinguent primitif et secondaire : mégacapillaires, raréfaction ou hémorragies évoquent une sclérodermie. NFS, CRP et autres examens selon le contexte.",
    CEMV, saisie=multiple("+Capillaroscopie péri-unguéale", "+Anticorps antinucléaires", "Artériographie des membres supérieurs", "Scanner thoracique")))

LOT.combos += [
    ("Raynaud", ["acro-raynaud", "acro-primsec", "acro-sec-causes", "acro-bilan", "acro-sclero"]),
    ("Autres acrosyndromes", ["acro-def", "acro-erythermalgie", "acro-acrocyanose", "acro-engelure", "acro-ischemie"]),
]

# --- variantes 2026-12 ---
C(Carte("acro-v-sec", "239-03", "signes", "Raynaud secondaire", "multi", 5,
    "Phénomène de Raynaud : éléments orientant vers une forme secondaire ?",
    ["Début tardif, ulcérations, capillaroscopie anormale"],
    ["Âge", "Pulpe", "Mégacapillaires"],
    "Rechercher une cause",
    "En faveur d’un Raynaud secondaire : début après 40 ans, homme, atteinte asymétrique ou du pouce, troubles trophiques (ulcérations pulpaires, nécrose), signes de connectivite, capillaroscopie anormale, anticorps antinucléaires positifs. Primitif : femme jeune, antécédents familiaux, examen normal.",
    CEMV, saisie=multiple("+Début après 40 ans", "+Ulcérations pulpaires", "+Capillaroscopie anormale", "Antécédent familial de Raynaud", "Atteinte symétrique épargnant le pouce")))
C(Carte("acro-v-def", "239-01", "maladies", "Définition des acrosyndromes", "single", 5,
    "Extrémités rouges, chaudes et brûlantes, déclenchées par la chaleur ?",
    ["Érythermalgie"],
    ["Brûlure", "Froid soulage", "Vasodilatation"],
    "Rouge et chaud",
    "Érythermalgie : accès de rougeur, chaleur et douleur brûlante des extrémités, déclenchés par la chaleur ou l’effort et soulagés par le froid (primitive ou secondaire à un syndrome myéloprolifératif). Raynaud : paroxystique, au froid. Acrocyanose : permanente, bleue, froide, indolore. Engelures : lésions inflammatoires au froid humide.",
    CEMV, saisie=unique("+Érythermalgie", "Acrocyanose", "Engelures", "Phénomène de Raynaud")))
C(Carte("acro-v-syncope", "239-06", "signes", "Phase syncopale du Raynaud", "truefalse", 5,
    "Phase syncopale d’un phénomène de Raynaud : vrai ou faux ?",
    ["Doigt blanc, froid, bien délimité"],
    ["Limite", "Température", "Extrémité"],
    "Spasme",
    "Phase syncopale : un ou plusieurs doigts deviennent blancs, exsangues, froids et engourdis, avec une limite nette, souvent épargnant le pouce dans la forme primitive. Elle peut être suivie d’une phase asphyxique (bleue) puis hyperhémique (rouge, douloureuse).",
    CEMV, saisie=vrai_faux("V La zone blanche est nettement délimitée | La zone blanche se fond progressivement",
                           "V Le doigt est froid et engourdi | Le doigt est chaud et engourdi",
                           "F La pâleur gagne l’avant-bras et le bras | La pâleur touche un ou plusieurs doigts")))
C(Carte("acro-v-sclero", "239-04", "signes", "Peau de la sclérodermie", "truefalse", 6,
    "Signes cutanés de la sclérodermie systémique : vrai ou faux ?",
    ["Sclérodactylie, télangiectasies, calcinose"],
    ["Peau", "Vaisseaux", "Dépôts"],
    "Hors Raynaud",
    "Signes dermatologiques : sclérodactylie (épaississement cutané des doigts), extension proximale dans la forme diffuse, télangiectasies (visage, mains), calcinose sous-cutanée (doigts), ulcérations pulpaires et cicatrices déprimées, microstomie, troubles pigmentaires.",
    SNFMI, saisie=vrai_faux("V Les télangiectasies sont fréquentes dans la sclérodermie | Les télangiectasies sont rares dans la sclérodermie",
                            "V L’épaississement cutané des doigts compte dans les critères | L’épaississement cutané des doigts ne compte pas dans les critères",
                            "F La calcinose touche surtout le tronc | La calcinose touche surtout les doigts")))
C(Carte("acro-v-allen", "239-05", "signes", "Manœuvre d’Allen", "single", 6,
    "Manœuvre d’Allen, artère ulnaire relâchée : résultat anormal ?",
    ["Main restant pâle"],
    ["Ulnaire", "Délai", "Arcade"],
    "Perméabilité",
    "Manœuvre d’Allen : comprimer les artères radiale et ulnaire, faire ouvrir et fermer le poing jusqu’à blanchiment, relâcher une seule artère. Recoloration en moins de 5-7 secondes : normale. Main qui reste pâle : artère relâchée ou arcade palmaire non fonctionnelle (avant ponction radiale, prélèvement de l’artère radiale).",
    CEMV, saisie=unique("+Main restant pâle", "Recoloration en 5 secondes", "Pouls radial ample", "Rougeur immédiate")))
C(Carte("acro-v-capillaro", "239-09", "imagerie", "Capillaroscopie anormale", "single", 6,
    "Raynaud et mégacapillaires en capillaroscopie. Diagnostic à évoquer ?",
    ["Sclérodermie systémique"],
    ["Microvaisseaux", "Anticorps", "Connectivite"],
    "Raynaud secondaire",
    "Capillaroscopie et anticorps antinucléaires sont indiqués devant tout phénomène de Raynaud pour dépister une connectivite. Mégacapillaires, raréfaction capillaire et hémorragies évoquent une microangiopathie organique : sclérodermie systémique (anticorps anticentromère, anti-Scl70, anti-ARN polymérase III), dermatomyosite, connectivite mixte.",
    ACR, saisie=unique("+Sclérodermie systémique", "Acrocyanose essentielle", "Syndrome du canal carpien", "Maladie de Buerger")))
C(Carte("acro-w-sec-pouce", "239-03", "signes", "Raynaud secondaire", "single", 6,
    "Phénomène de Raynaud : élément évoquant une forme secondaire ?",
    ["Atteinte des pouces"],
    ["Asymétrie", "Distribution", "Doigts"],
    "Topographie",
    "Arguments pour un Raynaud secondaire : début après 40 ans, sexe masculin, atteinte des pouces, asymétrie, troubles trophiques, anomalies à l’examen, capillaroscopie anormale, AAN positifs.",
    CEMV, saisie=unique("+Atteinte des pouces", "Début à 15 ans", "Antécédent familial", "Femme jeune avec examen clinique normal")))
C(Carte("acro-w-sec-vibr", "239-03", "etiologies", "Raynaud secondaire", "single", 6,
    "Raynaud unilatéral chez un utilisateur de marteau-piqueur : cause ?",
    ["Maladie des vibrations"],
    ["Profession", "Outils", "Main dominante"],
    "Exposition professionnelle",
    "Les engins vibrants (marteau-piqueur, tronçonneuse) peuvent causer un Raynaud secondaire, souvent asymétrique, reconnu en maladie professionnelle. Autres causes : sclérodermie, médicaments, compressions.",
    CEMV, saisie=unique("+Maladie des vibrations", "Raynaud primitif", "Acrocyanose", "Engelures du travailleur en extérieur")))
C(Carte("acro-w-sec-med", "239-03", "medicaments", "Raynaud médicamenteux", "single", 6,
    "Médicament pouvant induire ou aggraver un phénomène de Raynaud ?",
    ["Bêtabloquant"],
    ["Vasoconstriction", "Cardiologie", "Effet indésirable"],
    "Iatrogénie",
    "Médicaments vasoconstricteurs en cause : bêtabloquants (y compris collyres), dérivés de l’ergot de seigle, triptans, sympathomimétiques, certaines chimiothérapies (bléomycine).",
    CEMV, saisie=unique("+Bêtabloquant", "Inhibiteur calcique", "Paracétamol", "Inhibiteur de la pompe à protons")))
C(Carte("acro-w-def-acrocy", "239-01", "maladies", "Acrosyndromes", "single", 6,
    "Mains bleutées, froides, moites, en permanence, indolores, jeune femme mince : diagnostic ?",
    ["Acrocyanose"],
    ["Permanent", "Bénin", "Hyperhidrose"],
    "Acrosyndrome permanent",
    "L’acrocyanose est un acrosyndrome permanent, indolore, bénin, aggravé par le froid, souvent chez la femme jeune mince. Le Raynaud est paroxystique.",
    CEMV, saisie=unique("+Acrocyanose", "Phénomène de Raynaud", "Érythermalgie", "Ischémie digitale permanente")))
C(Carte("acro-w-def-isch", "239-01", "maladies", "Ischémie digitale", "single", 6,
    "Doigt froid, douloureux, pâle de façon permanente avec nécrose pulpaire : nom ?",
    ["Ischémie digitale"],
    ["Urgence", "Artère", "Nécrose"],
    "Acrosyndrome permanent grave",
    "L’ischémie digitale permanente (doigt froid, pâle ou cyanosé, douloureux, avec troubles trophiques) est une urgence diagnostique : embolie, sclérodermie, Buerger, microtraumatismes, toxiques.",
    CEMV, saisie=unique("+Ischémie digitale", "Phénomène de Raynaud", "Acrocyanose", "Engelure")))
C(Carte("acro-w-photo-delim", "239-06", "signes", "Phase syncopale", "single", 6,
    "Phase syncopale du Raynaud : aspect de la limite entre zone blanche et peau saine ?",
    ["Nette"],
    ["Démarcation", "Frontière", "Aspect"],
    "Bord",
    "En phase syncopale, un ou plusieurs doigts deviennent blancs, froids, insensibles, avec une démarcation nette ; puis phase asphyxique (cyanose) et phase hyperhémique (rougeur, douleur).",
    CEMV, saisie=unique("+Nette", "Floue", "Diffuse", "Progressive et mal limitée")))
C(Carte("acro-w-photo-duree", "239-06", "signes", "Phase syncopale", "single", 6,
    "Durée habituelle de la phase syncopale d’un Raynaud ?",
    ["Quelques minutes"],
    ["Crise", "Froid", "Réchauffement"],
    "Paroxysme",
    "La phase syncopale dure quelques minutes (souvent moins de 30), déclenchée par le froid ou l’émotion, avec recoloration complète au réchauffement.",
    CEMV, saisie=unique("+Quelques minutes", "Plusieurs jours", "Plusieurs semaines", "Permanente sans recoloration")))
C(Carte("acro-w-sclero-tel", "239-04", "signes", "Signes cutanés de la sclérodermie", "single", 6,
    "Sclérodermie systémique : lésions vasculaires cutanées du visage et des mains ?",
    ["Télangiectasies"],
    ["Macules", "Visage", "Vaisseaux"],
    "Dilatations",
    "Signes cutanés de la sclérodermie : sclérodactylie, télangiectasies, calcinose sous-cutanée, ulcérations pulpaires, cicatrices déprimées, microstomie.",
    ACR, saisie=unique("+Télangiectasies", "Livedo réticulaire", "Érythème noueux", "Purpura vasculaire infiltré")))
C(Carte("acro-w-allen-normal", "239-05", "methodologie", "Manœuvre d’Allen", "single", 6,
    "Manœuvre d’Allen : résultat normal après relâchement d’une artère ?",
    ["Recoloration rapide"],
    ["Secondes", "Paume", "Perméabilité"],
    "Arcade fonctionnelle",
    "On comprime radiale et ulnaire, le patient serre le poing puis ouvre la main (pâle), on relâche une artère : une recoloration en moins de 5 à 10 secondes atteste la perméabilité de cette artère et de l’arcade.",
    CEMV, saisie=unique("+Recoloration rapide", "Pâleur persistante", "Cyanose", "Rougeur douloureuse avec œdème")))
C(Carte("acro-w-bilan-aan", "239-09", "biologie", "Bilan d’un Raynaud", "single", 6,
    "Phénomène de Raynaud : examen biologique de première intention ?",
    ["Anticorps antinucléaires"],
    ["Auto-immunité", "Immunofluorescence", "Connectivite"],
    "Dépistage",
    "Devant un phénomène de Raynaud, capillaroscopie et anticorps antinucléaires sont les examens de première intention pour dépister une connectivite (sclérodermie systémique surtout).",
    SNFMI, saisie=unique("+Anticorps antinucléaires", "Facteur rhumatoïde", "Sérologie VIH", "Électrophorèse des protéines sériques")))
C(Carte("acro-w-raynaud-phases", "239-02", "signes", "Phénomène de Raynaud", "single", 6,
    "Troisième phase du phénomène de Raynaud ?",
    ["Hyperhémique"],
    ["Rougeur", "Douleur", "Recoloration"],
    "Phase finale",
    "Le Raynaud évolue en trois phases : syncopale (blanche), asphyxique (cyanique) puis hyperhémique (rouge, douloureuse) ; seule la phase syncopale est indispensable au diagnostic.",
    CEMV, saisie=unique("+Hyperhémique", "Syncopale", "Asphyxique", "Nécrotique avec ulcération")))
C(Carte("acro-w-eryth-froid", "239-02", "signes", "Érythermalgie", "single", 6,
    "Érythermalgie : facteur qui soulage les crises ?",
    ["Le froid"],
    ["Bain", "Eau", "Rafraîchir"],
    "Soulagement",
    "L’érythermalgie associe crises de brûlures, rougeur et chaleur des extrémités, déclenchées par la chaleur ou l’effort et soulagées par le froid ; elle peut être secondaire à un syndrome myéloprolifératif.",
    CEMV, saisie=unique("+Le froid", "La chaleur", "L’effort", "La position déclive des membres")))
C(Carte("acro-w-eryth-smp", "239-02", "etiologies", "Érythermalgie secondaire", "single", 6,
    "Érythermalgie avec plaquettes à 900 G/L : cause à rechercher ?",
    ["Syndrome myéloprolifératif"],
    ["Thrombocytémie", "JAK2", "Hématologie"],
    "Hémopathie",
    "Une érythermalgie secondaire fait rechercher un syndrome myéloprolifératif (thrombocytémie essentielle, polyglobulie de Vaquez), qui répond à l’aspirine.",
    CEMV, saisie=unique("+Syndrome myéloprolifératif", "Sclérodermie", "Hypothyroïdie", "Carence martiale avec thrombocytose réactive")))
C(Carte("acro-w-engelure", "239-07", "maladies", "Engelures", "single", 6,
    "Papules violacées douloureuses des orteils après exposition au froid humide : diagnostic ?",
    ["Engelures"],
    ["Hiver", "Prurit", "Humidité"],
    "Acrosyndrome saisonnier",
    "Les engelures sont des papules ou plaques violacées, prurigineuses ou douloureuses, des doigts et orteils, après exposition au froid humide ; elles régressent en 2 à 3 semaines.",
    CEDEF, saisie=unique("+Engelures", "Phénomène de Raynaud", "Érythermalgie", "Ischémie digitale par embolie")))
C(Carte("acro-w-allen-ind", "239-08", "methodologie", "Manœuvre d’Allen", "single", 6,
    "Situation où la manœuvre d’Allen est réalisée avant le geste ?",
    ["Ponction artérielle radiale"],
    ["Gaz du sang", "Cathéter", "Poignet"],
    "Suppléance ulnaire",
    "La manœuvre d’Allen vérifie la suppléance par l’artère ulnaire avant une ponction ou un cathétérisme radial, et explore une ischémie digitale (occlusion radiale, ulnaire ou de l’arcade).",
    CEMV, saisie=unique("+Ponction artérielle radiale", "Prise de sang veineuse", "Injection sous-cutanée", "Pose d’une voie veineuse au pli du coude")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("acro-u-allen1", "239-05", "seuils", "Manœuvre d’Allen", "value", 5,
    "Manœuvre d’Allen : délai maximal de recoloration normale de la paume (s) ?",
    ["7 secondes"],
    ["Perméabilité", "Arcade palmaire", "Chronomètre"],
    "Lecture",
    "Après blanchiment de la paume (ouverture-fermeture du poing, artères radiale et ulnaire comprimées), on relâche une artère : une recoloration en moins de 5 à 7 secondes atteste sa perméabilité ; un retard signe une occlusion. On teste ensuite l’autre artère.",
    CEMV, saisie=curseur("Délai (s)", 7, 1, 30, 1, "s")))
C(Carte("acro-u-allen2", "239-05", "signes", "Manœuvre d’Allen", "truefalse", 5,
    "Manœuvre d’Allen : vrai ou faux ?",
    ["Comprimer, blanchir, relâcher une artère"],
    ["Poing", "Paume", "Arcade"],
    "Technique",
    "Technique : comprimer les artères radiale et ulnaire au poignet, faire ouvrir et fermer le poing pour blanchir la paume, relâcher une artère et chronométrer la recoloration, puis recommencer avec l’autre artère.",
    CEMV, saisie=vrai_faux("V Les deux artères sont comprimées au départ | L’artère radiale est comprimée et l’ulnaire laissée libre",
                           "V Le patient ouvre et ferme le poing pour blanchir la paume | Le patient garde la main immobile et détendue",
                           "V On teste ensuite l’autre artère | On teste une artère, l’autre étant déduite")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("acro-g-def1", "239-01", "signes", "Raynaud : phases", "order", 5,
    "Phénomène de Raynaud : ordonne les phases typiques.",
    ["Syncopale, asphyxique, hyperémique"],
    ["Couleurs", "Froid"],
    "Séquence",
    "Raynaud : acrosyndrome paroxystique déclenché par le froid ; phase syncopale (doigts blancs, exsangues), puis asphyxique (bleue), puis hyperémique (rouge, douloureuse) ; la phase syncopale est indispensable au diagnostic.",
    CEMV, saisie=ordre("Phase syncopale blanche", "Phase asphyxique bleue", "Phase hyperémique rouge")))
C(Carte("acro-g-eng1", "239-07", "maladies", "Engelures : diagnostic différentiel", "single", 6,
    "Lésions type engelures hors saison froide, fièvre, arthralgies : maladie à rechercher ?",
    ["Lupus systémique"],
    ["Atypique", "Auto-immun"],
    "Différentiel",
    "Engelures : papules ou nodules violacés, douloureux ou prurigineux, des doigts et orteils, après exposition au froid humide, régressant en 2-3 semaines ; formes atypiques ou persistantes : rechercher un lupus (lupus-engelures).",
    CEDEF, saisie=unique("+Lupus systémique", "Psoriasis palmo-plantaire", "Gale commune", "Eczéma dyshidrosique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("acro-f-all1", "239-08", "signes", "Allen : test normal", "single", 5,
    "Manœuvre d’Allen : artère radiale comprimée, recoloration en 4 secondes : conclusion ?",
    ["Suppléance ulnaire correcte"],
    ["Arcade", "Recoloration"],
    "Interprétation",
    "Manœuvre d’Allen : compression des deux artères, vidange de la main, puis relâchement d’une artère ; recoloration rapide (< 5-7 s) = perméabilité ; paume pâle au-delà de quelques secondes = occlusion. Vérifie la suppléance ulnaire avant ponction radiale et explore une ischémie digitale.",
    CEMV, saisie=unique("+Suppléance ulnaire correcte", "Occlusion ulnaire", "Syndrome de Raynaud", "Occlusion radiale")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("acro-m-cap1", "239-09", "imagerie", "Capillaroscopie dans le Raynaud", "multiple", 5,
    "Raynaud : signes capillaroscopiques de microangiopathie organique ?",
    ["Mégacapillaires", "Hémorragies", "Raréfaction capillaire"],
    ["Sclérodermie", "Secondaire"],
    "Capillaroscopie",
    "Raynaud secondaire : mégacapillaires, hémorragies, raréfaction capillaire (microangiopathie organique, sclérodermie, connectivite mixte). Bilan : AAN (anti-centromère, anti-Scl70, anti-ARN polymérase III, anti-U1-RNP), autres examens selon le contexte.",
    CEMV, saisie=multiple("+Mégacapillaires", "+Hémorragies", "+Raréfaction capillaire", "Anses fines régulières", "Densité normale")))
C(Carte("acro-m-aan1", "239-09", "biologie", "Anticorps et sclérodermie", "match", 5,
    "Associer anticorps et connectivite",
    ["Associer"],
    ["Raynaud", "Profil"],
    "Immunologie",
    "Anti-centromère : sclérodermie cutanée limitée ; anti-Scl70 (topo-isomérase I) : forme diffuse, atteinte pulmonaire ; anti-ARN polymérase III : forme diffuse, crise rénale ; anti-U1-RNP : connectivite mixte.",
    SNFMI, saisie=appariement(("Anti-centromère", "Sclérodermie limitée"), ("Anti-Scl70", "Fibrose pulmonaire"), ("Anti-ARN polymérase III", "Crise rénale"), ("Anti-U1-RNP", "Connectivite mixte"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("acro-c-ray1", "239-06", "signes", "Phases du Raynaud", "order", 2,
    "Phénomène de Raynaud : phases ?",
    ["Phase syncopale", "Phase asphyxique", "Recoloration"],
    ["Doigts", "Froid"],
    "Phases",
    "Phase syncopale (doigts blancs, souvent épargnant le pouce dans la forme primitive), puis phase asphyxique (cyanose), puis recoloration complète au réchauffement : le doigt redevient normal. Une ischémie digitale permanente n’est pas un Raynaud.",
    CEMV, saisie=ordre("Phase syncopale", "Phase asphyxique", "Recoloration")))
C(Carte("acro-c-ray2", "239-06", "signes", "Raynaud ou ischémie", "truefalse", 3,
    "Raynaud primitif : pouce et réchauffement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Doigts", "Froid"],
    "Sémiologie",
    "Phase syncopale paroxystique déclenchée par le froid, souvent épargnant le pouce dans la forme primitive, avec recoloration complète au réchauffement ; une ischémie digitale permanente oriente vers une autre cause (thrombose, embolie, vascularite).",
    CEMV, saisie=vrai_faux("V Pouce souvent épargné si primitif | Pouce constamment atteint si primitif", "V Recoloration complète au réchauffement | Pâleur persistante après réchauffement", "V Ischémie permanente : autre cause | Ischémie permanente : Raynaud typique")))
C(Carte("acro-c-ray3", "239-06", "signes", "Raynaud secondaire", "multiple", 3,
    "Raynaud : arguments pour une forme secondaire ?",
    ["Atteinte du pouce", "Ulcérations digitales", "Début après 40 ans"],
    ["Sclérodermie", "Capillaroscopie"],
    "Orientation",
    "Forme secondaire : début après 40 ans, atteinte asymétrique ou du pouce, ulcérations ou nécrose digitales, capillaroscopie anormale, anticorps antinucléaires (sclérodermie).",
    SNFMI, saisie=multiple("+Atteinte du pouce", "+Ulcérations digitales", "+Début après 40 ans", "Femme jeune", "Antécédent familial de Raynaud")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("acro-p-def1", "239-01", "maladies", "Acrosyndromes", "match", 3,
    "Description et acrosyndrome : appariez.",
    ["Appariement"],
    ["Extrémités", "Froid"],
    "Définitions",
    "Doigts blancs puis bleus puis rouges au froid : phénomène de Raynaud. Extrémités froides, bleues, permanentes, souvent chez la femme jeune mince : acrocyanose. Douleur brûlante des extrémités soulagée par le froid, parfois secondaire à un syndrome myéloprolifératif : érythermalgie. Lésions inflammatoires dues au froid humide, évoluant sur quelques semaines : engelures.",
    CEMV, saisie=appariement(("Doigts blancs paroxystiques au froid", "Phénomène de Raynaud"), ("Mains bleues et froides permanentes", "Acrocyanose"), ("Brûlure soulagée par le froid", "Érythermalgie"), ("Lésions dues au froid humide", "Engelures"))))
C(Carte("acro-p-def2", "239-01", "etiologies", "Érythermalgie", "unique", 4,
    "Érythermalgie secondaire : cause à rechercher ?",
    ["Syndrome myéloprolifératif"],
    ["Extrémités", "Brûlure"],
    "Étiologie",
    "L’érythermalgie (douleur brûlante des extrémités avec rougeur, aggravée par la chaleur, soulagée par le froid) peut être secondaire à un syndrome myéloprolifératif (thrombocytémie essentielle, sensible à l’aspirine).",
    CEMV, saisie=unique("+Syndrome myéloprolifératif", "Hypothyroïdie", "Maladie de Basedow", "Lupus cutané")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("acro-s2-all1", "239-08", "signes", "Manœuvre d’Allen", "order", 3,
    "Manœuvre d’Allen : ordonner les étapes.",
    ["Ordre"],
    ["Main", "Artère"],
    "Technique",
    "Manœuvre d’Allen : compression des deux artères (radiale et ulnaire) au poignet, vidange de la main par fermetures répétées du poing, ouverture (paume pâle), puis relâchement d’une artère : recoloration rapide si l’arcade palmaire est perméable ; la paume reste pâle au-delà de quelques secondes si l’artère relâchée est occluse. Elle explore une ischémie digitale et précède une ponction radiale.",
    CEMV, saisie=ordre("Compression des deux artères", "Vidange de la main", "Ouverture de la paume pâle", "Relâchement d’une artère", "Observation de la recoloration")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("acro-u2-eng1", "239-07", "signes", "Engelures", "truefalse", 2,
    "Engelures : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Froid", "Orteils"],
    "Acrosyndrome",
    "Engelures : papules ou nodules violacés, œdémateux, prurigineux ou douloureux, des doigts et orteils, après exposition au froid humide, surtout chez la femme jeune ; elles régressent en 2 à 3 semaines, guérison spontanée. Diagnostic différentiel : lupus engelure (chilblain lupus), à évoquer si persistance.",
    CEMV, saisie=vrai_faux("V Froid humide déclenchant | Chaleur sèche déclenchante", "V Régression en 2 à 3 semaines | Persistance de plusieurs années habituelle", "V Lésions œdémateuses prurigineuses | Lésions nécrotiques d’emblée")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("acro-z2-ray1", "239-02", "signes", "Phase indispensable du Raynaud", "unique", 2,
    "Phénomène de Raynaud : phase indispensable au diagnostic ?",
    ["Phase syncopale"],
    ["Doigts", "Froid"],
    "Phase",
    "Le Raynaud évolue en trois phases : syncopale (doigts blancs, bien délimités, la seule obligatoire au diagnostic), asphyxique (cyanose), hyperhémique (rougeur douloureuse). Acrocyanose : permanente, indolore, chez la femme jeune mince.",
    CEMV, saisie=unique("+Phase syncopale", "Phase asphyxique", "Phase hyperhémique", "Phase de récupération")))
C(Carte("acro-z2-ray2", "239-03", "sante-publique", "Raynaud professionnel", "multiple", 2,
    "Phénomène de Raynaud secondaire : causes professionnelles ou mécaniques ?",
    ["Engins vibrants", "Défilé thoraco-brachial", "Dérivés de l’ergot"],
    ["Doigts", "Vibrations"],
    "Exposition",
    "Évoquent une cause secondaire : début tardif, atteinte du pouce, asymétrie, ulcérations, anticorps antinucléaires positifs, capillaroscopie anormale. Causes : sclérodermie, maladie des engins vibrants (reconnue en maladie professionnelle), syndrome du défilé thoraco-brachial, médicaments vasoconstricteurs (bêtabloquants, dérivés de l’ergot, triptans).",
    CEMV, saisie=multiple("+Engins vibrants", "+Défilé thoraco-brachial", "+Dérivés de l’ergot", "Chaleur ambiante", "Port de gants")))
C(Carte("acro-z2-scl1", "239-04", "signes", "Formes cutanées de sclérodermie", "match", 2,
    "Associer chaque signe cutané à la forme de sclérodermie.",
    ["Appariement"],
    ["Peau", "Fibrose"],
    "Formes",
    "Sclérodermie systémique : sclérodactylie, télangiectasies, calcinose, ulcérations digitales, troubles pigmentaires. Forme cutanée limitée : sclérose distale ne dépassant pas les coudes et genoux. Forme diffuse : sclérose cutanée remontant au-delà des métacarpophalangiennes avec extension proximale (tronc).",
    CEMV, saisie=appariement(("Sclérose du tronc", "Forme diffuse"), ("Sclérose distale aux doigts", "Forme limitée"), ("Dépôts calciques sous-cutanés", "Calcinose"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("acro-g3-ray1", "239-04", "signes", "Raynaud secondaire : signes d’alerte", "multiple", 2,
    "Phénomène de Raynaud : éléments en faveur d’une forme secondaire ?",
    ["Ulcérations digitales", "Mégacapillaires à la capillaroscopie", "Début après 40 ans"],
    ["Main", "Vaisseaux"],
    "Alerte",
    "Phénomène de Raynaud : primaire (femme jeune, bilatéral, symétrique, sans trouble trophique, capillaroscopie normale) ou secondaire : début tardif après 40 ans, asymétrique, ulcérations ou nécroses digitales, sclérodactylie, capillaroscopie anormale (mégacapillaires), anticorps antinucléaires positifs (sclérodermie systémique).",
    CEMV, saisie=multiple("+Ulcérations digitales", "+Mégacapillaires à la capillaroscopie", "+Début après 40 ans", "Début à l’adolescence symétrique", "Antécédent familial de Raynaud")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("acro-j3-all1", "239-08", "signes", "Manœuvre d’Allen", "order", 2,
    "Manœuvre d’Allen : remettre les étapes dans l’ordre",
    ["Ordre"],
    ["Main", "Poignet"],
    "Allen",
    "Manœuvre d’Allen : compression des artères radiale et ulnaire au poignet, vidange de la main par fermetures répétées du poing, ouverture de la main pâle, relâchement d’une artère : recoloration normale en moins de 5-7 s ; la paume reste pâle au-delà si l’artère relâchée est occluse ; vérifie la suppléance ulnaire avant ponction radiale et explore une ischémie digitale.",
    CEMV, saisie=ordre("Compression des deux artères au poignet", "Vidange de la main par fermetures du poing", "Ouverture de la main pâle", "Relâchement d’une artère", "Recoloration attendue en moins de 5-7 s")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("acro-m3-scl1", "239-04", "signes", "Sclérodermie : peau", "truefalse", 2,
    "Sclérose cutanée limitée ou diffuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Sclérose"],
    "Cutané",
    "Sclérodermie systémique (femme, anticorps antinucléaires positifs) : sclérose cutanée débutant aux doigts (sclérodactylie), forme cutanée limitée (sclérose distale ne dépassant pas les coudes, anti-centromère) ou diffuse (sclérose cutanée remontant au-delà des coudes avec extension proximale et au tronc, anti-Scl70) ; télangiectasies, calcinose, ulcérations pulpaires, troubles pigmentaires ; phénomène de Raynaud quasi constant.",
    ACR, saisie=vrai_faux("V Forme limitée : sclérose distale aux coudes | Forme limitée : sclérose du tronc", "V Ulcérations pulpaires | Ulcères de jambe veineux", "F Forme diffuse : anti-centromère | Forme diffuse : anti-Scl70")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("acro-r3-pha1", "239-02", "signes", "Raynaud : ordre des phases", "order", 2,
    "Phénomène de Raynaud : remettre les phases de la crise dans l’ordre",
    ["Ordre"],
    ["Doigts", "Froid"],
    "Phases",
    "Le Raynaud évolue en trois phases : phase syncopale (doigts blancs, froids, bien délimités, indispensable au diagnostic), puis phase asphyxique (doigts bleus, inconstante), puis phase hyperhémique (doigts rouges, douloureux) ; déclenché par le froid ou l’émotion ; forme primitive typique chez la femme jeune mince.",
    CEMV, saisie=ordre("Phase syncopale (doigts blancs)", "Phase asphyxique (doigts bleus)", "Phase hyperhémique (doigts rouges)")))
C(Carte("acro-r3-pri1", "239-03", "signes", "Raynaud primitif : caractéristiques", "multiple", 2,
    "Phénomène de Raynaud primitif : caractéristiques habituelles ?",
    ["Femme jeune", "Bilatéral et symétrique", "Capillaroscopie normale"],
    ["Doigts", "Mains"],
    "Primitif",
    "Raynaud primitif (maladie de Raynaud) : femme jeune, début avant 30 ans, bilatéral et symétrique, épargnant les pouces, sans trouble trophique, capillaroscopie normale, anticorps antinucléaires négatifs ; évoquent une cause secondaire : début tardif, unilatéral, troubles trophiques, capillaroscopie anormale, anticorps antinucléaires positifs, exposition aux vibrations, médicaments vasoconstricteurs.",
    CEMV, saisie=multiple("+Femme jeune", "+Bilatéral et symétrique", "+Capillaroscopie normale", "Nécroses digitales", "Début après 50 ans")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("acro-t3-dif1", "239-04", "maladies", "Sclérodermie diffuse : extension", "unique", 2,
    "Sclérodermie systémique : extension cutanée définissant la forme diffuse ?",
    ["Au-delà des coudes et genoux"],
    ["Peau", "Sclérose"],
    "Extension",
    "Signes dermatologiques de la sclérodermie systémique : sclérodactylie, sclérose cutanée remontant au-delà des métacarpophalangiennes avec extension proximale dans la forme diffuse (au-delà des coudes et genoux, tronc), télangiectasies, ulcérations pulpaires, calcinose ; phénomène de Raynaud quasi constant ; anticorps antinucléaires positifs.",
    ACR, saisie=unique("+Au-delà des coudes et genoux", "Doigts seuls, en aval des métacarpophalangiennes", "Visage seul", "Pieds seuls")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("acro-ov4-prim1", "239-03", "maladies", "Raynaud de la femme jeune, pouces épargnés, examen normal : forme primitive probable", "unique", 5,
    "Jeune femme, doigts blancs au froid, pouces épargnés, examen normal : orientation ?",
    ["Raynaud primitif probable"],
    ["Début jeune", "Atteinte symétrique sans le pouce"],
    "Examen clinique normal",
    "Phénomène de Raynaud de la femme jeune, bilatéral et symétrique, épargnant les pouces, sans ulcération ni anomalie d’examen : forme primitive (maladie de Raynaud) probable, la plus fréquente. Elle se confirme par une capillaroscopie normale et des anticorps antinucléaires négatifs. Évoquent une forme secondaire : début après 40 ans, atteinte des pouces, asymétrie, ulcérations ou nécroses pulpaires, signes de connectivite, capillaroscopie anormale.",
    CEMV, saisie=unique("+Raynaud primitif probable", "Raynaud secondaire probable", "Acrocyanose", "Érythermalgie")))
C(Carte("acro-ov4-sec1", "239-09", "imagerie", "Raynaud suspect d’être secondaire : capillaroscopie péri-unguéale", "unique", 7,
    "Raynaud apparu à {40-60} ans, atteinte des pouces : examen morphologique clé ?",
    ["Capillaroscopie"],
    ["Microangiopathie organique", "Lit unguéal"],
    "Forme secondaire suspectée",
    "Un phénomène de Raynaud d’apparition tardive ou atteignant les pouces fait suspecter une forme secondaire : la capillaroscopie péri-unguéale recherche une microangiopathie organique (mégacapillaires, hémorragies, raréfaction capillaire), évocatrice de sclérodermie systémique, avec le dosage des anticorps antinucléaires. L’écho-doppler artériel est réservé aux formes asymétriques ou avec anomalie des pouls.",
    CEMV, saisie=unique("+Capillaroscopie", "Artériographie des mains", "Biopsie cutanée", "Scanner thoracique")))
C(Carte("acro-ov4-isch1", "239-02", "maladies", "Ischémie digitale du jeune gros fumeur : thromboangéite oblitérante", "unique", 5,
    "Adulte jeune, gros fumeur, nécrose pulpaire, pouls distaux abolis, phlébites superficielles : diagnostic ?",
    ["Thromboangéite oblitérante"],
    ["Tabac", "Artériopathie distale du sujet jeune"],
    "Atteinte distale du jeune fumeur",
    "Ischémie digitale du sujet jeune gros fumeur, avec abolition des pouls distaux, phénomène de Raynaud et phlébites superficielles : thromboangéite oblitérante (maladie de Léo Buerger), artériopathie inflammatoire distale des membres. L’arrêt total et définitif du tabac est le seul traitement qui stabilise la maladie ; artériographie pour le bilan, prostacycline (iloprost) dans les ischémies sévères.",
    CEMV, saisie=unique("+Thromboangéite oblitérante", "Sclérodermie systémique", "Embolie d’origine cardiaque", "Phénomène de Raynaud primitif")))
C(Carte("acro-ov4-emb1", "239-02", "etiologies", "Ischémie digitale brutale en fibrillation atriale : embolie d’origine cardiaque", "unique", 5,
    "FA sans anticoagulant, doigt brutalement froid, pâle, douloureux : cause ?",
    ["Embolie d’origine cardiaque"],
    ["Début brutal", "Cardiopathie emboligène"],
    "Ischémie aiguë unilatérale",
    "Ischémie digitale aiguë, brutale et unilatérale chez un patient en fibrillation atriale non anticoagulée : embolie d’origine cardiaque jusqu’à preuve du contraire. Urgence : anticoagulation, écho-doppler et recherche de la source (échocardiographie), revascularisation selon l’étendue. Autres sources d’embolie digitale : sténose ou anévrisme de l’artère subclavière (défilé thoraco-brachial), athérome.",
    CEMV, saisie=unique("+Embolie d’origine cardiaque", "Thromboangéite oblitérante", "Phénomène de Raynaud secondaire", "Acrocyanose")))
C(Carte("acro-ov4-ssc1", "239-04", "maladies", "Raynaud, doigts boudinés, anti-centromère : sclérodermie cutanée limitée", "unique", 5,
    "Raynaud, doigts boudinés, anticorps anti-centromère : diagnostic ?",
    ["Sclérodermie systémique cutanée limitée"],
    ["Syndrome CREST", "Sclérose distale"],
    "Profil d’anticorps",
    "Phénomène de Raynaud, doigts boudinés et anticorps anti-centromère : sclérodermie systémique cutanée limitée (sclérose cutanée distale, sans dépasser coudes et genoux), exposée à une hypertension artérielle pulmonaire tardive. Les anticorps anti-topo-isomérase I (anti-Scl-70) orientent vers la forme cutanée diffuse, à risque de pneumopathie interstitielle, et les anti-ARN polymérase III vers la crise rénale.",
    ACR, saisie=unique("+Sclérodermie systémique cutanée limitée", "Sclérodermie systémique cutanée diffuse", "Lupus systémique", "Dermatomyosite")))
C(Carte("acro-ov4-defile1", "239-03", "etiologies", "Raynaud unilatéral positionnel avec souffle sous-clavier : défilé thoraco-brachial", "unique", 5,
    "Raynaud unilatéral aggravé bras levés, souffle sous-clavier : cause ?",
    ["Défilé thoraco-brachial"],
    ["Compression positionnelle", "Côte cervicale possible"],
    "Raynaud unilatéral positionnel",
    "Un phénomène de Raynaud unilatéral, aggravé par l’élévation des bras, avec souffle sous-clavier, évoque un syndrome du défilé thoraco-brachial : compression de l’artère subclavière (côte cervicale, hypertrophie des scalènes), avec risque d’anévrisme post-sténotique et d’embolies digitales. Manœuvres posturales et écho-doppler dynamique, puis angioscanner avant une éventuelle chirurgie de décompression.",
    CEMV, saisie=unique("+Défilé thoraco-brachial", "Maladie des vibrations", "Thromboangéite oblitérante", "Sclérodermie systémique")))
C(Carte("acro-ov4-lupus1", "239-03", "maladies", "Raynaud, arthralgies et éruption photosensible : lupus systémique", "unique", 5,
    "Raynaud, arthralgies, éruption photosensible du visage : cause ?",
    ["Lupus érythémateux systémique"],
    ["Connectivite", "Anticorps anti-ADN natif"],
    "Atteinte cutanée photosensible",
    "Phénomène de Raynaud avec arthralgies et éruption photosensible du visage chez une femme jeune : lupus érythémateux systémique, l’une des connectivites responsables de Raynaud secondaire (avec la sclérodermie systémique, le syndrome de Sharp, le syndrome de Gougerot-Sjögren, la dermatomyosite). Anticorps antinucléaires, anti-ADN natif, complément, hémogramme et protéinurie orientent le bilan.",
    SNFMI, saisie=unique("+Lupus érythémateux systémique", "Sclérodermie systémique cutanée diffuse", "Polyarthrite rhumatoïde", "Arthrite réactionnelle")))
C(Carte("acro-ov4-cryo1", "239-03", "biologie", "Raynaud, purpura vasculaire et hépatite C : cryoglobulinémie", "unique", 5,
    "Hépatite C chronique, purpura des jambes, Raynaud : examen à demander ?",
    ["Recherche de cryoglobulinémie"],
    ["Vascularite des petits vaisseaux", "Prélèvement maintenu à 37 °C"],
    "Purpura vasculaire",
    "Purpura vasculaire des membres inférieurs, phénomène de Raynaud et hépatite C : cryoglobulinémie mixte, vascularite des petits vaisseaux, à rechercher sur un prélèvement acheminé à 37 °C. Elle peut s’accompagner d’arthralgies, de neuropathie et de glomérulonéphrite. Traitement de la cause (antiviraux à action directe), voire rituximab dans les formes graves.",
    SNFMI, saisie=unique("+Recherche de cryoglobulinémie", "Artériographie des deux membres supérieurs", "Biopsie musculaire", "Échographie cardiaque")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-239-01", "239-01", "maladies", "Acrosyndromes", "unique", 5,
    "Orteil bleu et douloureux, pouls présents, après cathétérisme artériel : cause ?",
    ["Emboles de cholestérol"],
    ["Livedo", "Insuffisance rénale"],
    "Diagnostic",
    "Les cristaux migrent depuis l’aorte : orteil pourpre, livedo, éosinophilie, créatinine en hausse.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Emboles de cholestérol", "Phlébite superficielle", "Acrocyanose", "Engelure")))
C(Carte("v70-239-02", "239-01", "maladies", "Acrosyndromes", "unique", 5,
    "Acrocyanose : comment évolue-t-elle dans le temps ?",
    ["En continu"],
    ["Raynaud par crises", "Mains moites"],
    "Diagnostic",
    "Paroxystiques : Raynaud, érythermalgie ; permanents : acrocyanose, engelures, ischémie digitale.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+En continu", "À l’effort seulement", "Par crises nocturnes", "Un seul épisode estival")))
C(Carte("v70-239-03", "239-01", "maladies", "Acrosyndromes", "unique", 5,
    "Doigt brusquement douloureux et bleu, sans cause : nom ?",
    ["Apoplexie digitale"],
    ["Bénin", "Doigt bleu quelques jours"],
    "Diagnostic",
    "Rupture d’une veinule : douleur vive, ecchymose palmaire, régression en quelques jours.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Apoplexie digitale", "Artérite digitale", "Embolie", "Sclérodactylie")))
C(Carte("v70-239-04", "239-01", "signes", "Acrosyndromes", "unique", 5,
    "Phénomène de Raynaud : ordre des couleurs ?",
    ["Blanc, bleu, rouge"],
    ["Trois temps", "Froid déclencheur"],
    "Sémiologie",
    "Phase blanche indispensable, bleue et rouge inconstantes.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Blanc, bleu, rouge", "Rouge, blanc, bleu", "Bleu, rouge, blanc", "Rouge, bleu, blanc")))
C(Carte("v70-239-05", "239-01", "sante-publique", "Acrosyndromes", "unique", 5,
    "Phénomène de Raynaud : fréquence chez la femme ?",
    ["Environ 10 %"],
    ["Souvent primitif", "Climat froid"],
    "Proportion",
    "≈ 5-15 % des femmes ; dans 80 à 90 % des cas, primitif.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Environ 10 %", "Environ 0,1 %", "Environ 50 %", "Environ 80 %")))
C(Carte("v70-239-06", "239-02", "signes", "Acrosyndromes", "unique", 5,
    "Engelure : moment d’apparition des lésions après le froid ?",
    ["Quelques heures"],
    ["Prurit au réchauffement", "Orteils"],
    "Sémiologie",
    "Papules œdémateuses prurigineuses 12-24 h après l’exposition au froid humide.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Quelques heures", "Une minute", "Six mois", "Dix ans")))
C(Carte("v70-239-07", "239-02", "signes", "Acrosyndromes", "unique", 5,
    "Ischémie digitale : à quoi la distinguer d’un Raynaud ?",
    ["Permanence"],
    ["Douleur continue", "Nécrose possible"],
    "Sémiologie",
    "L’ischémie digitale est fixe, douloureuse, au-delà d’une heure ou permanente : urgence.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Permanence", "Couleur blanche", "Froideur", "Siège")))
C(Carte("v70-239-08", "239-02", "medicaments", "Acrosyndromes", "unique", 5,
    "Érythermalgie sur syndrome myéloprolifératif : traitement efficace ?",
    ["Aspirine"],
    ["Soulagement rapide", "JAK2"],
    "Repère",
    "Réponse spectaculaire à l’aspirine : argument pour une thrombocytémie.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Aspirine", "Bêtabloquant", "Gabapentine seule", "Corticoïde")))
C(Carte("v70-239-09", "239-02", "signes", "Acrosyndromes", "unique", 5,
    "Acrocyanose : douleur ou non ?",
    ["Indolore"],
    ["Mains froides et moites", "Adolescente"],
    "Sémiologie",
    "Bénigne, indolore, permanente : aucun bilan si isolée.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Indolore", "Très douloureuse", "Brûlante", "Pulsatile")))
C(Carte("v70-239-10", "239-02", "prises-en-charge", "Acrosyndromes", "unique", 5,
    "Acrocyanose typique isolée : quel bilan ?",
    ["Aucun"],
    ["Rassurer", "Protection du froid"],
    "Exploration",
    "Diagnostic clinique, évolution bénigne, pas de traitement.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Aucun", "Angioscanner", "Capillaroscopie", "Biopsie")))
C(Carte("v70-239-11", "239-02", "signes", "Acrosyndromes", "unique", 5,
    "Nécrose ou ulcère pulpaire : compatible avec un Raynaud primitif ?",
    ["Non, secondaire"],
    ["Trouble trophique", "Sclérodermie"],
    "Principe",
    "Tout trouble trophique impose de chercher sclérodermie, artériopathie, thrombophilie.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Non, secondaire", "Non, mycose", "Oui, chez l’enfant", "Oui, en hiver")))
C(Carte("v70-239-12", "239-03", "biologie", "Acrosyndromes", "unique", 5,
    "Raynaud d’allure primitive : bilan minimal ?",
    ["Capillaroscopie et AAN"],
    ["HAS, consensus", "Suivi si anormal"],
    "Exploration",
    "Capillaroscopie et anticorps antinucléaires : normaux, on parle de Raynaud primitif.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Capillaroscopie et AAN", "Coronarographie et TSH", "Myélogramme", "Aucun jamais")))
C(Carte("v70-239-13", "239-03", "imagerie", "Acrosyndromes", "unique", 5,
    "Capillaroscopie évocatrice de sclérodermie ?",
    ["Mégacapillaires"],
    ["Zones avasculaires", "Hémorragies"],
    "Imagerie",
    "Mégacapillaires et raréfaction : risque élevé d’évolution vers la sclérodermie.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Mégacapillaires", "Capillaires fins et réguliers", "Absence de lit", "Pigment")))
C(Carte("v70-239-14", "239-03", "signes", "Acrosyndromes", "unique", 5,
    "Raynaud secondaire : signe cutané des doigts à chercher ?",
    ["Sclérodactylie"],
    ["Peau tendue", "Télangiectasies"],
    "Sémiologie",
    "Doigts boudinés, sclérodactylie, calcinose, télangiectasies : sclérodermie.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Sclérodactylie", "Hippocratisme", "Verrues", "Nodules d’Heberden")))
C(Carte("v70-239-15", "239-03", "signes", "Acrosyndromes", "unique", 5,
    "Âge de début rassurant d’un Raynaud ?",
    ["Avant 35 ans"],
    ["Femme", "Antécédents familiaux"],
    "Repère",
    "Primitif : femme jeune, familial, bilatéral, pouces épargnés, sans nécrose.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Avant 35 ans", "Après 50 ans", "Après 70 ans", "À 60 ans")))
C(Carte("v70-239-16", "239-03", "etiologies", "Acrosyndromes", "unique", 5,
    "Raynaud d’un seul côté : ce que cela impose ?",
    ["Bilan artériel"],
    ["Doppler", "Côte cervicale"],
    "Étiologie",
    "L’unilatéralité fait rechercher une cause locorégionale : artériopathie, défilé, marteau hypothénar.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Bilan artériel", "Aucun examen", "Test psychologique", "Dosage du fer")))
C(Carte("v70-239-17", "239-05", "signes", "Manœuvre d’Allen", "unique", 5,
    "Manœuvre d’Allen : délai normal de recoloration ?",
    ["< 10 secondes"],
    ["Artère relâchée une par une", "Paume"],
    "Seuil",
    "Au-delà de 10-15 s, arcade palmaire non fonctionnelle.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+< 10 secondes", "< 1 minute", "< 5 minutes", "< 0,1 seconde")))
C(Carte("v70-239-18", "239-06", "signes", "Photo de Raynaud", "unique", 5,
    "Photo : doigts blancs, pouces roses. En faveur de quelle forme ?",
    ["Primitive"],
    ["Bilatérale", "Pouces épargnés"],
    "Sémiologie",
    "L’épargne des pouces plaide pour la forme primitive.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Primitive", "Secondaire", "Professionnelle", "Embolique")))
C(Carte("v70-239-19", "239-06", "mecanismes", "Photo de Raynaud", "unique", 5,
    "Photo de doigts blancs : phénomène vasculaire en cause ?",
    ["Vasospasme"],
    ["Artérioles", "Froid"],
    "Mécanisme",
    "Vasoconstriction paroxystique des artères digitales au froid ou à l’émotion.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Vasospasme", "Thrombose", "Dilatation", "Lymphœdème")))
C(Carte("v70-239-20", "239-06", "signes", "Photo de Raynaud", "unique", 5,
    "Doigt photographié en phase cyanique : couleur ?",
    ["Bleue"],
    ["Désoxygénation", "Phase 2"],
    "Sémiologie",
    "Phase asphyxique : stase veineuse, bleu ; puis phase hyperhémique rouge.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Bleue", "Blanche", "Noire", "Jaune")))
C(Carte("v70-239-21", "239-06", "medicaments", "Photo de Raynaud", "unique", 5,
    "Raynaud gênant : médicament de première intention ?",
    ["Nifédipine"],
    ["Dihydropyridine", "Protection du froid d’abord"],
    "Traitement",
    "Mesures : gants, arrêt du tabac ; puis inhibiteur calcique dihydropyridine.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Nifédipine", "Bêtabloquant", "Triptan", "Corticoïde")))
C(Carte("v70-239-22", "239-06", "prises-en-charge", "Photo de Raynaud", "unique", 5,
    "Raynaud : mesure prioritaire non médicamenteuse ?",
    ["Gants et arrêt du tabac"],
    ["Protection thermique", "Vasoconstricteurs évités"],
    "Prise en charge",
    "Se protéger du froid (tout le corps), arrêter le tabac, éviter vasoconstricteurs.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Gants et arrêt du tabac", "Régime sans sel", "Sport de contact", "Bains froids quotidiens")))
C(Carte("v70-239-23", "239-07", "signes", "Engelure", "unique", 5,
    "Photo d’engelures : siège typique ?",
    ["Orteils et doigts"],
    ["Oreilles, nez aussi", "Face dorsale"],
    "Anatomie",
    "Faces dorsales des doigts et orteils, talons, oreilles.",
    ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org"), saisie=unique("+Orteils et doigts", "Genoux et coudes", "Tronc", "Paumes seules")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-239-24", "239-05", "signes", "Acrosyndromes", "unique", 4,
    "Avant une ponction de quelle artère fait-on la manœuvre d’Allen ?",
    ["Radiale"],
    ["Gaz du sang", "Arcade palmaire"],
    "Anatomie",
    "Vérifie la suppléance ulnaire avant ponction radiale.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Radiale", "Fémorale", "Brachiale", "Pédieuse")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-239-25", "239-01", "etiologies", "Acrosyndrome", "unique", 6,
    "Engelures et doigts violets d’un adolescent en 2020 : quel virus discuté ?",
    ["SARS-CoV-2"],
    ["Interféron de type I", "Orteils"],
    "Microbiologie",
    "Lésions acrales bénignes observées pendant la première vague.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+SARS-CoV-2", "Rougeole", "Hépatite A", "Rotavirus")))
C(Carte("v70-239-26", "239-06", "etiologies", "Phénomène de Raynaud", "unique", 5,
    "Quel métier à outils vibrants favorise un phénomène de Raynaud ?",
    ["Bûcheron"],
    ["Tronçonneuse", "Maladie professionnelle 69"],
    "Étiologie",
    "Marteau-piqueur et ponceuse aussi ; atteinte de la main dominante.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Bûcheron", "Infirmier", "Comptable", "Vendeur")))
C(Carte("v70-239-27", "239-09", "biologie", "Sclérodermie", "unique", 6,
    "Raynaud, doigts boudinés et capillaroscopie : quelle anomalie typique ?",
    ["Mégacapillaires"],
    ["Désertification", "Grande spécificité"],
    "Biologie",
    "Leur présence annonce une sclérodermie avec les anticorps spécifiques.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Mégacapillaires", "Capillaires en épingle normaux", "Angiomes stellaires", "Drusen")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-239-28", "239-05", "prises-en-charge", "Manœuvre d’Allen", "unique", 6,
    "Manœuvre d’Allen : combien d’artères comprime-t-on au poignet ?",
    ["Deux"],
    ["Radiale et ulnaire", "Poing serré"],
    "Geste",
    "On relâche ensuite l’une des deux.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Deux", "Une", "Trois", "Quatre")))
C(Carte("v70-239-29", "239-07", "prises-en-charge", "Engelures", "unique", 6,
    "Engelures : quelle prévention est la plus utile ?",
    ["Protéger du froid"],
    ["Gants, chaussettes sèches", "Rechute chaque hiver"],
    "Prise en charge",
    "Dermocorticoïde ou nifédipine si formes gênantes.",
    ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org"), saisie=unique("+Protéger du froid", "Bas de contention", "Soleil intense", "Antihistaminique")))
C(Carte("v70-239-30", "239-08", "signes", "Manœuvre d’Allen", "unique", 6,
    "Vidéo : la main se recolore en 4 secondes, qu’en conclure ?",
    ["Arcade palmaire perméable"],
    ["Ponction radiale possible", "Moins de dix secondes"],
    "Sémiologie",
    "Un délai de plus de 15 secondes est pathologique.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Arcade palmaire perméable", "Occlusion ulnaire", "Compression nerveuse", "Ischémie aiguë")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-239-31", "239-09", "biologie", "Phénomène de Raynaud", "unique", 7,
    "Raynaud, points isolés en nombre fixe sur cellules Hep-2 : quel anticorps ?",
    ["Anti-centromère"],
    ["Sclérodermie cutanée limitée", "HTAP à dépister"],
    "Biologie",
    "L’anti-Scl70 expose surtout à la fibrose pulmonaire.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Anti-centromère", "Anti-Scl70", "Anti-ADN natif", "Anti-mitochondrie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-239-32", "239-01", "signes", "Acrosyndrome", "unique", 7,
    "Acrorhigose : que ressent le patient ?",
    ["Froideur sans changement de couleur"],
    ["Bénigne, fréquente", "Pouls présents"],
    "Sémiologie",
    "Aucun bilan nécessaire.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Froideur sans changement de couleur", "Brûlure avec rougeur", "Douleur avec ulcère", "Prurit avec papules")))
C(Carte("v70-239-33", "239-01", "signes", "Acrosyndrome", "unique", 7,
    "Engelures : quelle est leur lésion typique ?",
    ["Papules violacées prurigineuses"],
    ["Dos des orteils ou des doigts", "Froid humide"],
    "Sémiologie",
    "Durent 2 à 3 semaines.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Papules violacées prurigineuses", "Pustules jaunes", "Ulcère creusant", "Télangiectasies")))
C(Carte("v70-239-34", "239-06", "etiologies", "Acrosyndrome", "unique", 7,
    "Raynaud : quels médicaments antimigraineux peuvent l’aggraver ?",
    ["Triptans et ergotés"],
    ["Vasoconstriction", "Aussi les bêtabloquants"],
    "Étiologie",
    "Les arrêter avant tout traitement.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Triptans et ergotés", "Topiramate et amitriptyline", "Anti-CGRP et magnésium", "Paracétamol et caféine")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-239-35", "239-02", "signes", "Acrosyndromes", "unique", 7,
    "Érythermalgie : quels signes pendant la crise ?",
    ["Rougeur, chaleur, brûlure"],
    ["Pieds surtout", "Déclenchée par le chaud"],
    "Sémiologie",
    "Patient qui trempe ses pieds dans l’eau.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Rougeur, chaleur, brûlure", "Pâleur, froid, engourdissement", "Cyanose indolore", "Prurit isolé")))
C(Carte("v70-239-36", "239-02", "signes", "Acrosyndromes", "unique", 7,
    "Hématome spontané du doigt : quel début est typique ?",
    ["Douleur vive en coup de fouet"],
    ["Face palmaire", "Bénin, régresse en jours"],
    "Sémiologie",
    "Maladie d’Achenbach.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Douleur vive en coup de fouet", "Prurit progressif", "Fièvre", "Insensibilité prolongée")))
C(Carte("v70-239-37", "239-02", "signes", "Acrosyndromes", "unique", 7,
    "Orteils bleus après une coronarographie, pouls présents : quel diagnostic ?",
    ["Embolies de cholestérol"],
    ["Livedo", "Éosinophilie, insuffisance rénale"],
    "Sémiologie",
    "Arrêt des anticoagulants à discuter.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Embolies de cholestérol", "Goutte", "Engelures", "Érysipèle")))
C(Carte("v70-239-38", "239-02", "signes", "Acrosyndromes", "unique", 7,
    "Acrocyanose : quel terrain est typique ?",
    ["Jeune femme mince"],
    ["Mains moites et froides", "Permanente"],
    "Risque",
    "Aucun traitement nécessaire.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Jeune femme mince", "Homme obèse", "Nouveau-né prématuré", "Fumeur de 60 ans")))
C(Carte("v70-239-39", "239-03", "etiologies", "Phénomène de Raynaud", "unique", 7,
    "Phénomène de Raynaud : quelles chimiothérapies peuvent l’induire ?",
    ["Bléomycine"],
    ["Aussi cisplatine, vinblastine", "Homme jeune, tumeur testiculaire"],
    "Étiologie",
    "Peut persister des années.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Bléomycine", "Tamoxifène", "Méthotrexate", "Imatinib")))
C(Carte("v70-239-40", "239-03", "etiologies", "Phénomène de Raynaud", "unique", 7,
    "Syndrome du marteau hypothénar : quelle artère est lésée ?",
    ["Ulnaire"],
    ["Coups répétés avec la paume", "Doigts IV et V"],
    "Anatomie",
    "Test d’Allen anormal.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Ulnaire", "Radiale", "Humérale", "Sous-clavière")))
C(Carte("v70-239-41", "239-03", "imagerie", "Phénomène de Raynaud", "unique", 7,
    "Raynaud avec pouls radial absent d’un côté : quel examen demander ?",
    ["Écho-Doppler artériel"],
    ["Atteinte des gros troncs", "Asymétrie tensionnelle"],
    "Exploration",
    "Puis angioscanner.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Écho-Doppler artériel", "Capillaroscopie seule", "Radiographie du poignet", "Électromyogramme")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-239-42", "239-04", "signes", "Sclérodermie", "unique", 7,
    "Sclérodermie : que devient l’ouverture de la bouche ?",
    ["Réduite"],
    ["Plis péribuccaux", "Soins dentaires difficiles"],
    "Sémiologie",
    "Microstomie.",
    ("ACR/EULAR 2013 · Critères de classification de la sclérodermie systémique", "https://doi.org/10.1136/annrheumdis-2013-204424"), saisie=unique("+Réduite", "Augmentée", "Asymétrique", "Douloureuse seulement")))
C(Carte("v70-239-43", "239-05", "sante-publique", "Manœuvre d’Allen", "unique", 7,
    "Manœuvre d’Allen : où comprime-t-on ?",
    ["Radiale et ulnaire"],
    ["Au poignet", "Main serrée puis ouverte"],
    "Geste",
    "Libérer un vaisseau à la fois.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Radiale et ulnaire", "Brachiale et axillaire", "Radiale seule", "Sous-clavière")))
C(Carte("v71-239-01", "239-09", "imagerie", "Vaisseaux de l’ongle", "unique", 5,
    "Que montre la capillaroscopie d’une sclérodermie débutante ?",
    ["Mégacapillaires"],
    ["Raynaud", "Plages désertes"],
    "Anomalie",
    "Leur absence chez une femme jeune rassure sur un Raynaud primitif.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Mégacapillaires", "Capillaires fins et réguliers", "Télangiectasies en étoile", "Ischémie du lit")))
C(Carte("v71-239-02", "239-09", "biologie", "Points comptés", "unique", 7,
    "Quelle forme de sclérodermie va avec les anticorps anti-centromère ?",
    ["Forme cutanée limitée"],
    ["Hypertension pulmonaire", "Évolution lente"],
    "Forme",
    "Les anti-Scl70 vont avec la forme diffuse et la fibrose pulmonaire.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Forme cutanée limitée", "Forme diffuse", "Forme en plaques", "Forme en coup de sabre")))
C(Carte("v71-239-03", "239-08", "scores", "Main qui rosit", "unique", 5,
    "Quelle artère assure le relais quand la radiale est comprimée ?",
    ["Artère ulnaire"],
    ["Manœuvre d’Allen", "Moins de 7 secondes"],
    "Artère",
    "Retour après plus de 15 secondes : relais insuffisant.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Artère ulnaire", "Artère interosseuse", "Artère axillaire", "Artère brachiale")))
C(Carte("v71-239-04", "239-08", "scores", "Avant de piquer", "unique", 4,
    "Pour quel prélèvement vérifie-t-on d’abord la circulation de la main ?",
    ["Ponction artérielle radiale"],
    ["Gaz du sang", "Coronarographie"],
    "Geste",
    "Sa valeur prédictive est discutée, mais elle reste enseignée.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Ponction artérielle radiale", "Prise de sang veineuse", "Infiltration du coude", "Perfusion du pied")))
C(Carte("v71-239-05", "239-09", "maladies", "Doigts cartonnés", "unique", 4,
    "Quelle maladie épaissit la peau des doigts et fibrose le poumon ?",
    ["Sclérodermie systémique"],
    ["Raynaud", "Reflux"],
    "Maladie",
    "L’IEC a transformé le pronostic de sa crise rénale.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Sclérodermie systémique", "Dermatomyosite", "Lupus", "Polyarthrite rhumatoïde")))
C(Carte("v71-239-06", "239-09", "biologie", "CREST", "unique", 5,
    "Quel anticorps accompagne le syndrome CREST ?",
    ["Anti-centromère"],
    ["Calcinose", "Télangiectasies"],
    "Anticorps",
    "Il va avec un risque d’HTAP plus que de fibrose.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Anti-centromère", "Anti-Scl70", "Anti-Sm", "Anti-Jo1")))
C(Carte("v71-239-07", "239-09", "maladies", "Mains, visage et HTAP", "unique", 6,
    "Quelle sclérodermie expose surtout à l’HTAP tardive ?",
    ["Forme cutanée limitée"],
    ["Pas d’atteinte des bras", "Anciennement CREST"],
    "Forme",
    "Une échographie cardiaque annuelle la dépiste.",
    ("Collège des enseignants de médecine vasculaire · Référentiel", "https://www.portail-vasculaire.fr"), saisie=unique("+Forme cutanée limitée", "Forme cutanée diffuse", "Forme en plaques", "Forme linéaire")))
