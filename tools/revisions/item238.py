"""Item 238 · Souffle cardiaque chez l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr")

LOT = Lot(items=[238], theme={238: "ped"}, icone={238: "heart"}, etiquette={238: "Souffle cardiaque de l’enfant"})
C = LOT.cartes.append

C(Carte("soue-semio", "238-01", "signes", "Sémiologie cardiovasculaire de l’enfant", "multi", 2,
    "Éléments de l’examen cardiovasculaire de l’enfant ?",
    ["Pouls fémoraux"],
    ["Fréquence cardiaque selon l’âge", "Hépatomégalie"],
    "Insuffisance cardiaque du nourrisson",
    "Examen : fréquence cardiaque et respiratoire selon les normes pour l’âge, palpation systématique des pouls fémoraux (absents ou faibles : coarctation de l’aorte), pression artérielle aux 4 membres si doute, temps de recoloration, saturation pré- et postductale (cyanose), auscultation (souffle : temps, siège, irradiation, intensité, B2), recherche d’hépatomégalie. Insuffisance cardiaque du nourrisson : polypnée, difficultés et sueurs lors des biberons, stagnation pondérale, tachycardie, hépatomégalie (les œdèmes périphériques sont rares).",
    PED, saisie=multiple("+Palpation des pouls fémoraux", "+Recherche d’hépatomégalie", "+Saturation pré- et postductale", "Œdèmes des membres inférieurs au premier plan", "Recherche de turgescence jugulaire chez le nourrisson")))
C(Carte("soue-ic-nourrisson", "238-01", "signes", "Insuffisance cardiaque du nourrisson", "single", 3,
    "Nourrisson essoufflé aux biberons, sueurs, cassure pondérale : à évoquer ?",
    ["Insuffisance cardiaque"],
    ["Shunt gauche-droite", "Hépatomégalie"],
    "Biberons",
    "Chez le nourrisson, l’insuffisance cardiaque se révèle par des difficultés alimentaires (biberons longs, fractionnés, essoufflement, sueurs), une polypnée, une stagnation pondérale, une tachycardie et une hépatomégalie. Cause typique à 1-3 mois : shunt gauche-droite important (communication interventriculaire large, canal artériel) quand les résistances pulmonaires baissent.",
    PED, saisie=unique("+Insuffisance cardiaque", "Reflux gastro-œsophagien simple", "Bronchiolite", "Allergie aux protéines de lait de vache")))
C(Carte("soue-fonctionnel", "238-02", "signes", "Souffle fonctionnel ou organique", "sort", 2,
    "Classez chaque caractéristique : souffle fonctionnel ou organique ?",
    ["Fonctionnel : varie avec la position"],
    ["Diastolique", "Thrill"],
    "Innocent",
    "Souffle fonctionnel (anorganique, innocent ; très fréquent entre 2 et 6 ans, majoré par la fièvre) : systolique, de faible intensité (≤ 2/6), bref, doux ou vibratoire (souffle de Still), sans irradiation, variant avec la position et la respiration, B1 et B2 normaux, examen par ailleurs normal, enfant asymptomatique. Souffle organique : diastolique ou continu, intensité ≥ 3/6, frémissement (thrill), irradiation, B2 anormal (dédoublé fixe, claqué), clic, symptômes (dyspnée, cyanose, malaise, cassure pondérale), pouls fémoraux anormaux, âge néonatal.",
    PED, saisie=tri("Fonctionnel", "Organique", a=["Systolique doux ≤ 2/6", "Varie avec la position", "Enfant asymptomatique"], b=["Diastolique", "Frémissement palpable", "Pouls fémoraux faibles", "B2 dédoublé fixe"])))
C(Carte("soue-still", "238-02", "signes", "Souffle de Still", "single", 2,
    "Enfant fébrile, souffle systolique vibratoire 2/6 isolé : nature ?",
    ["Souffle fonctionnel"],
    ["Fièvre", "Examen normal"],
    "Innocent",
    "Un souffle systolique doux ou vibratoire (musical : souffle de Still), de faible intensité, mésocardiaque, variant avec la position, majoré par la fièvre ou l’anémie, chez un enfant asymptomatique avec examen normal (pouls fémoraux perçus, croissance normale) est un souffle fonctionnel. Réexaminer à distance de l’épisode fébrile ; échocardiographie seulement en cas de doute ou de signe organique.",
    PED, saisie=unique("+Souffle fonctionnel", "Communication interventriculaire", "Rétrécissement aortique", "Souffle d’endocardite")))
C(Carte("soue-examens", "238-03", "imagerie", "Examens devant un souffle de l’enfant", "multi", 3,
    "Apports des examens de première intention devant un souffle organique ?",
    ["Échocardiographie : diagnostic anatomique"],
    ["ECG", "Imagerie standard"],
    "Examen clé",
    "Si souffle suspect d’organicité : échocardiographie-Doppler transthoracique par un cardiopédiatre (examen clé : anatomie, shunts, gradients, fonction ventriculaire). ECG : hypertrophies ventriculaires ou auriculaires, axe (axe gauche hyperdécalé du canal atrioventriculaire), troubles du rythme ou de conduction. Radiographie de thorax : cardiomégalie (index > 0,6 chez le nourrisson), vascularisation pulmonaire augmentée (shunt) ou diminuée (obstacle droit). Saturation pré- et postductale. Un souffle fonctionnel typique ne justifie aucun examen.",
    PED, saisie=multiple("+Échocardiographie-Doppler", "+ECG : hypertrophie, axe", "+Radiographie : cardiomégalie, vascularisation", "Coronarographie première", "Dosage de troponine")))
C(Carte("soue-etiologies", "238-04", "maladies", "Orientation étiologique des souffles", "match", 3,
    "Associez chaque souffle à sa cardiopathie.",
    ["Holosystolique 4e espace gauche → CIV"],
    ["Continu sous-claviculaire", "B2 dédoublé fixe"],
    "Siège et temps",
    "Communication interventriculaire : souffle holosystolique en rayon de roue, 3e-4e espace intercostal gauche, intense, avec frémissement (petite CIV : souffle intense, bien tolérée, fermeture spontanée fréquente). Communication interauriculaire : souffle systolique éjectionnel au foyer pulmonaire (hyperdébit) avec dédoublement fixe de B2. Canal artériel : souffle continu sous-claviculaire gauche, pouls bondissants. Rétrécissement pulmonaire : souffle systolique éjectionnel au foyer pulmonaire, clic. Rétrécissement aortique : souffle systolique au foyer aortique irradiant aux vaisseaux du cou. Coarctation : souffle systolique interscapulaire, pouls fémoraux faibles, HTA aux membres supérieurs.",
    PED, saisie=appariement(("Communication interventriculaire", "Holosystolique en rayon de roue"), ("Communication interauriculaire", "B2 dédoublé fixe"), ("Canal artériel persistant", "Souffle continu sous-claviculaire"), ("Coarctation de l’aorte", "Pouls fémoraux faibles"))))
C(Carte("soue-coarctation", "238-04", "maladies", "Coarctation de l’aorte", "single", 2,
    "Pouls fémoraux non perçus chez un nouveau-né : à évoquer ?",
    ["Coarctation de l’aorte"],
    ["HTA membres supérieurs", "Échographie urgente"],
    "Pouls fémoraux",
    "L’absence ou la faiblesse des pouls fémoraux, avec un gradient tensionnel entre membres supérieurs (hypertension) et inférieurs, évoque une coarctation de l’aorte ; forme néonatale sévère révélée à la fermeture du canal artériel par un choc cardiogénique (urgence : prostaglandine E1 pour rouvrir le canal, puis chirurgie). D’où la palpation systématique des pouls fémoraux à chaque examen du nourrisson.",
    PED, saisie=unique("+Coarctation de l’aorte", "Communication interauriculaire", "Souffle fonctionnel innocent", "Tétralogie de Fallot")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "soue-fonctionnel": "edn-238-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("soue-o-ic1", "238-01", "signes", "Insuffisance cardiaque du nourrisson", "multiple", 4,
    "Insuffisance cardiaque du nourrisson : signes ?",
    ["Difficultés alimentaires", "Sueurs aux biberons", "Hépatomégalie", "Polypnée"],
    ["Shunt", "Prise de poids"],
    "Nourrisson",
    "Chez le nourrisson, l’insuffisance cardiaque se révèle par des difficultés alimentaires (biberons longs, sueurs), une stagnation pondérale, une polypnée, une tachycardie, une hépatomégalie. Cause typique à 1-3 mois : shunt gauche-droite important (communication interventriculaire large) quand les résistances pulmonaires baissent.",
    PED, saisie=multiple("+Difficultés alimentaires", "+Sueurs aux biberons", "+Hépatomégalie", "+Polypnée", "Œdèmes des membres inférieurs", "Turgescence jugulaire visible")))
C(Carte("soue-o-ic2", "238-01", "maladies", "Insuffisance cardiaque à 2 mois", "unique", 4,
    "Nourrisson de {1-3} mois, insuffisance cardiaque : cause typique ?",
    ["Large communication interventriculaire"],
    ["Résistances pulmonaires", "Shunt"],
    "Cause",
    "À 1-3 mois, la baisse des résistances pulmonaires démasque un shunt gauche-droite important (CIV large, canal atrioventriculaire) : hyperdébit pulmonaire et insuffisance cardiaque. Prendre la pression artérielle aux 4 membres si doute (coarctation).",
    PED, saisie=unique("+Large communication interventriculaire", "Tétralogie de Fallot", "Rétrécissement mitral", "Péricardite constrictive")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("soue-a-exa1", "238-03", "imagerie", "Souffle de l’enfant : examens", "match", 3,
    "Examen et apport : appariez.",
    ["Appariement"],
    ["Organicité", "Cardiopathie"],
    "Examens",
    "Un souffle fonctionnel typique ne justifie aucun examen. Si souffle suspect d’organicité : ECG (axe gauche hyperdécalé du canal atrioventriculaire, hypertrophies), radiographie de thorax (index cardiothoracique > 0,6 chez le nourrisson, vascularisation pulmonaire augmentée), échocardiographie (anatomie, fonction ventriculaire, pressions).",
    PED, saisie=appariement(("ECG", "Axe gauche hyperdécalé"), ("Radiographie de thorax", "Index cardiothoracique"), ("Échocardiographie", "Fonction ventriculaire"))))
C(Carte("soue-a-exa2", "238-03", "imagerie", "Souffle fonctionnel", "unique", 2,
    "Souffle fonctionnel typique de l’enfant : examen ?",
    ["Aucun"],
    ["Innocent", "Clinique"],
    "Conduite",
    "Un souffle fonctionnel typique (systolique, doux, variable, sans signe associé) ne justifie pas d’examen complémentaire.",
    PED, saisie=unique("+Aucun", "Échocardiographie", "IRM cardiaque", "Holter ECG")))
C(Carte("soue-a-exa3", "238-03", "imagerie", "Canal atrioventriculaire", "unique", 3,
    "Nourrisson trisomique avec souffle : anomalie ECG évocatrice de canal atrioventriculaire ?",
    ["Axe gauche hyperdécalé"],
    ["Trisomie", "ECG"],
    "ECG",
    "Le canal atrioventriculaire donne classiquement un axe gauche hyperdécalé à l’ECG ; il est fréquent dans la trisomie 21.",
    PED, saisie=unique("+Axe gauche hyperdécalé", "Onde delta", "QT long", "Sous-décalage du ST")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("soue-c-eti1", "238-04", "maladies", "Souffle organique et cardiopathie", "match", 3,
    "Souffle de l’enfant et cardiopathie : appariez.",
    ["Appariement"],
    ["Auscultation", "Pédiatrie"],
    "Orientation",
    "Souffle systolique éjectionnel au foyer pulmonaire : sténose pulmonaire ou CIA. Souffle systolique au foyer aortique irradiant aux vaisseaux du cou : sténose aortique. Coarctation : gradient tensionnel entre membres supérieurs et inférieurs, pouls fémoraux faibles ; forme néonatale sévère révélée à la fermeture du canal artériel par un choc cardiogénique. CIV musculaire : fermeture spontanée fréquente.",
    PED, saisie=appariement(("Foyer pulmonaire éjectionnel", "Sténose pulmonaire"), ("Foyer aortique irradiant au cou", "Sténose aortique"), ("Pouls fémoraux faibles", "Coarctation de l’aorte"))))
C(Carte("soue-c-eti2", "238-04", "signes", "Pouls fémoraux du nourrisson", "unique", 3,
    "Nourrisson : intérêt de palper les pouls fémoraux à chaque examen ?",
    ["Dépister une coarctation"],
    ["Aorte", "Examen"],
    "Dépistage",
    "La palpation systématique des pouls fémoraux à chaque examen du nourrisson dépiste la coarctation de l’aorte, dont la forme néonatale sévère se révèle par un choc cardiogénique à la fermeture du canal artériel.",
    PED, saisie=unique("+Dépister une coarctation", "Évaluer l’hydratation", "Rechercher une hernie", "Mesurer la fréquence cardiaque")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("soue-x2-shu1", "238-01", "signes", "Shunt gauche-droite du nourrisson", "unique", 3,
    "Shunt gauche-droite démasqué à 1-3 mois : mécanisme ?",
    ["Baisse des résistances pulmonaires"],
    ["Nourrisson", "Cœur"],
    "Mécanisme",
    "Après la naissance, la baisse progressive des résistances pulmonaires démasque un shunt gauche-droite important (CIV large) vers 1-3 mois : insuffisance cardiaque (polypnée, sueurs, difficultés alimentaires, stagnation pondérale). Prendre la PA aux 4 membres si doute de coarctation.",
    PED, saisie=unique("+Baisse des résistances pulmonaires", "Fermeture du canal artériel", "Hausse des résistances pulmonaires", "Ouverture du foramen ovale")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("soue-e3-coa1", "238-01", "signes", "Coarctation : examen", "unique", 2,
    "Nourrisson : pouls fémoraux faibles, pouls huméraux amples ?",
    ["Coarctation de l’aorte"],
    ["Nourrisson", "Pouls"],
    "Diagnostic",
    "Sémiologie cardiovasculaire de l’enfant : fréquence cardiaque et tension adaptées à l’âge, palpation des pouls fémoraux (abolis ou diminués : coarctation de l’aorte), souffle, hépatomégalie, signes d’insuffisance cardiaque du nourrisson (difficultés alimentaires, sueurs, polypnée, cassure pondérale), cyanose.",
    PED, saisie=unique("+Coarctation de l’aorte", "Communication interventriculaire", "Canal artériel persistant", "Tétralogie de Fallot")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("soue-k3-sem1", "238-01", "signes", "Sémiologie cardiovasculaire de l’enfant", "truefalse", 2,
    "Sémiologie cardiovasculaire de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Souffle"],
    "Shunt",
    "Sémiologie : fréquences cardiaque et respiratoire selon les normes pour l’âge, pouls fémoraux, temps de recoloration, PA aux 4 membres si doute (coarctation) ; chez le nourrisson, l’insuffisance cardiaque se révèle par des difficultés alimentaires, sueurs, polypnée, hépatomégalie, mauvaise prise de poids ; cause typique à 1-3 mois : la baisse progressive des résistances pulmonaires démasque un shunt gauche-droite important (CIV).",
    PED, saisie=vrai_faux("V Difficultés alimentaires révélatrices | Difficultés alimentaires sans rapport", "V PA aux 4 membres si doute | PA au bras droit suffisante", "F Shunt démasqué à la naissance | Shunt démasqué vers 1-3 mois")))
C(Carte("v71-238-01", "238-02", "signes", "Souffle innocent", "unique", 4,
    "Souffle innocent de l’enfant : que devient-il en position assise ?",
    ["Il diminue"],
    ["Changement de position", "Fièvre"],
    "Sémiologie",
    "Systolique, bref, doux, sans irradiation, variable avec la position et la fièvre ; bruits du cœur normaux.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Il diminue", "Il devient diastolique", "Il irradie dans le dos", "Il devient continu")))
C(Carte("v71-238-02", "238-02", "signes", "Souffle à explorer", "unique", 4,
    "Enfant : quel caractère d’un souffle affirme son organicité ?",
    ["Diastolique"],
    ["Frémissement", "Irradiation"],
    "Sémiologie",
    "Un souffle diastolique, intense (≥ 3/6), frémissant ou irradiant est organique : échocardiographie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Diastolique", "Systolique bref", "Variable avec la fièvre", "Intensité 2/6")))
C(Carte("v71-238-03", "238-04", "signes", "Canal artériel", "unique", 6,
    "Nourrisson, souffle continu sous-claviculaire gauche, pouls amples : quelle cardiopathie ?",
    ["Canal artériel persistant"],
    ["Ancien prématuré", "Shunt gauche-droite"],
    "Étiologie",
    "Souffle continu « tunnellaire », pouls bondissants. Chez le prématuré : paracétamol ou ibuprofène, sinon fermeture par cathétérisme.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Canal artériel persistant", "Tétralogie de Fallot", "Coarctation de l’aorte", "Sténose pulmonaire")))
C(Carte("v71-238-04", "238-04", "signes", "Communication interatriale", "unique", 7,
    "Enfant asymptomatique, dédoublement fixe du deuxième bruit : quelle cardiopathie ?",
    ["Communication interatriale"],
    ["Souffle pulmonaire", "Shunt modéré"],
    "Étiologie",
    "Le dédoublement large et fixe de B2 au foyer pulmonaire est caractéristique. Fermeture vers 4-5 ans si le shunt est important.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Communication interatriale", "Canal artériel persistant", "Coarctation", "Insuffisance mitrale")))
C(Carte("v71-238-05", "238-04", "signes", "Malaise de Fallot", "unique", 7,
    "Tétralogie de Fallot : quelle position soulage un malaise anoxique ?",
    ["Genoux repliés sur le thorax"],
    ["Cyanose brutale", "Propranolol"],
    "Geste",
    "La flexion des cuisses augmente les résistances systémiques et réduit le shunt droite-gauche. Puis oxygène, morphine, propranolol.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Genoux repliés sur le thorax", "Tête en bas", "Décubitus dorsal strict", "Assise jambes pendantes")))
C(Carte("v71-238-06", "238-01", "seuils", "Saturation du nouveau-né", "unique", 7,
    "Dépistage néonatal des cardiopathies par oxymètre : quelle saturation est anormale ?",
    ["Moins de 95 %"],
    ["Main droite et pied", "Après 24 h"],
    "Seuil",
    "Moins de 95 % ou écart de plus de 3 % entre main droite et pied : à recontrôler puis échocardiographie. Moins de 90 % : avis immédiat.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Moins de 95 %", "Moins de 80 %", "Moins de 99 %", "Moins de 70 %")))
C(Carte("v71-238-07", "238-04", "etiologies", "Cardiopathie cyanogène", "unique", 6,
    "Après la période néonatale, quelle cardiopathie cyanogène est la plus fréquente ?",
    ["Tétralogie de Fallot"],
    ["Sténose pulmonaire", "Malaises anoxiques"],
    "Cardiopathie",
    "Communication interventriculaire, dextroposition de l’aorte, sténose pulmonaire et hypertrophie du ventricule droit.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Tétralogie de Fallot", "Communication interatriale", "Coarctation de l’aorte", "Canal artériel persistant")))
C(Carte("v71-238-08", "238-01", "signes", "Le biberon en trois fois", "unique", 1,
    "Bébé en sueur qui s’arrête de téter et ne grossit plus : quelle maladie évoquer ?",
    ["Insuffisance cardiaque"],
    ["Hépatomégalie", "Tachypnée"],
    "Maladie",
    "On cherche une hépatomégalie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Insuffisance cardiaque", "Mucoviscidose", "Maladie cœliaque", "Allergie au lait")))
C(Carte("v71-238-09", "238-01", "etiologies", "Un trou qui se dévoile", "unique", 2,
    "Souffle, essoufflement et gros foie à 2 mois : quelle malformation cardiaque la plus fréquente ?",
    ["Communication interventriculaire"],
    ["Souffle holosystolique en rayon de roue", "Muette à la naissance"],
    "Malformation",
    "Elle est souvent muette à la naissance.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Communication interventriculaire", "Communication interauriculaire", "Sténose pulmonaire modérée", "Bicuspidie aortique")))
C(Carte("v71-238-10", "238-01", "signes", "Bras forts, jambes faibles", "unique", 1,
    "Nouveau-né gris, pouls bien frappés aux bras, absents à l’aine : quelle malformation ?",
    ["Coarctation de l’aorte"],
    ["Gradient tensionnel bras-jambes", "Fermeture du canal artériel"],
    "Malformation",
    "Elle se démasque quand le canal artériel se ferme.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Coarctation de l’aorte", "Tétralogie de Fallot", "Transposition des gros vaisseaux", "Persistance du canal artériel")))
C(Carte("v71-238-11", "238-01", "mecanismes", "La naissance ne dit rien", "unique", 3,
    "Pourquoi un shunt gauche-droite ne se révèle-t-il qu’après quelques semaines ?",
    ["Baisse des résistances pulmonaires"],
    ["Shunt qui grandit peu à peu", "Hypertension physiologique à la naissance"],
    "Raison",
    "Le shunt grandit alors peu à peu.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+Baisse des résistances pulmonaires", "Croissance de la communication", "Fermeture du foramen ovale", "Hausse de l’hémoglobine")))
C(Carte("v71-238-12", "238-01", "seuils", "Un capteur au pied", "unique", 3,
    "Dépistage à la maternité par oxymètre au pied : sous quelle saturation s’inquiéter ?",
    ["95 %"],
    ["Mesure répétée", "Échographie cardiaque"],
    "Seuil",
    "On répète la mesure avant l’échographie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 238 Souffle cardiaque chez l’enfant", "https://www.cnpu.fr"), saisie=unique("+95 %", "75 %", "85 %", "99 %")))
