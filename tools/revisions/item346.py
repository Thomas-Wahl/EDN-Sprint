"""Item 346 · Convulsions chez le nourrisson et chez l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com")
SFNP = ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr")
AAP = ("American Academy of Pediatrics 2011 · Febrile seizures: clinical practice guideline (Pediatrics)", "https://doi.org/10.1542/peds.2010-3318")

LOT = Lot(items=[346], theme={346: "ped"}, icone={346: "brain"}, etiquette={346: "Convulsions de l’enfant"})
C = LOT.cartes.append

C(Carte("conv-tableaux", "346-01", "signes", "Tableaux de crise du nourrisson", "match", 1,
    "Associe chaque tableau clinique au type de crise.",
    ["Raidissement puis secousses : tonicoclonique ; salves de flexion : spasmes"],
    ["Spasmes", "Crise focale"],
    "Tableaux cliniques",
    "Crise généralisée tonicoclonique : perte de connaissance, phase tonique (raidissement), phase clonique (secousses bilatérales), puis phase résolutive avec hypotonie et confusion. Crise focale (partielle) : clonies d’un hémicorps ou d’un membre, déviation des yeux, avec ou sans altération de la conscience. Spasmes infantiles (syndrome de West, 3 à 12 mois) : contractions brèves en flexion ou extension, en salves, au réveil, avec régression psychomotrice et hypsarythmie à l’EEG : urgence diagnostique. Crise atonique : chute brutale du tonus.",
    PED, saisie=appariement(("Raidissement puis secousses bilatérales", "Crise tonicoclonique généralisée"), ("Secousses d’un hémicorps", "Crise focale"), ("Salves de flexions brèves au réveil", "Spasmes infantiles"), ("Chute brutale du tonus", "Crise atonique"))))
C(Carte("conv-west", "346-01", "maladies", "Spasmes infantiles", "single", 2,
    "Nourrisson de {4-8} mois, salves de flexions au réveil, régression : diagnostic ?",
    ["Syndrome de West"],
    ["Hypsarythmie", "Urgence"],
    "Spasmes infantiles",
    "Le syndrome de West associe spasmes infantiles en salves (souvent pris pour des coliques ou des sursauts), régression ou stagnation psychomotrice et hypsarythmie à l’EEG. Il impose un EEG en urgence (dans la semaine) et un traitement rapide (vigabatrin, corticoïdes), car le pronostic cognitif dépend du délai. Une sclérose tubéreuse de Bourneville est une cause classique.",
    PED, saisie=unique("+Syndrome de West", "Crise fébrile simple", "Reflux gastro-œsophagien", "Spasme du sanglot")))
C(Carte("conv-cch", "346-02", "maladies", "Crise fébrile simple ou complexe", "sort", 1,
    "Critère de crise fébrile simple ou complexe ?",
    ["Simple : généralisée, moins de 15 min, unique, 6 mois-5 ans ; complexe : sinon"],
    ["15 minutes", "Focale"],
    "Définitions",
    "Crise convulsive hyperthermique (fébrile) simple : enfant de 6 mois à 5 ans, fièvre, crise généralisée, durée inférieure à 15 minutes, sans récidive dans les 24 heures, examen neurologique normal après la crise, sans antécédent neurologique. Crise fébrile complexe si au moins un critère manque : âge inférieur à 6 mois (ou au-delà de 5 ans), crise focale, durée de 15 minutes ou plus, récidive dans les 24 heures, déficit postcritique, antécédent neurologique.",
    PED, saisie=tri("Simple", "Complexe", a=["Crise généralisée", "Durée de 3 minutes", "Enfant de 2 ans"], b=["Clonies d’un hémicorps", "Durée de 20 minutes", "Deuxième crise dans les 24 heures", "Déficit postcritique"])))
C(Carte("conv-etiologies", "346-03", "etiologies", "Étiologies des convulsions", "multi", 1,
    "Quelles causes rechercher devant une première crise convulsive d’un nourrisson ?",
    ["Fièvre, méningite, hypoglycémie, hyponatrémie, hypocalcémie, traumatisme, épilepsie"],
    ["Glycémie", "Maltraitance"],
    "Étiologies",
    "Causes à rechercher : crise fébrile (la plus fréquente), infection du système nerveux central (méningite, encéphalite herpétique), troubles métaboliques (hypoglycémie, hyponatrémie, hypocalcémie, hypomagnésémie), traumatisme crânien dont le bébé secoué (hématome sous-dural), intoxication (monoxyde de carbone, médicaments), épilepsie, tumeur, AVC, malformation. La glycémie capillaire est réalisée immédiatement.",
    PED, saisie=multiple("+Méningite", "+Hypoglycémie", "+Hyponatrémie", "+Hématome sous-dural du bébé secoué", "+Intoxication au monoxyde de carbone", "Otite séromuqueuse")))
C(Carte("conv-gravite", "346-04", "signes", "Signes de gravité", "multi", 1,
    "Quels signes de gravité rechercher après une crise convulsive de l’enfant ?",
    ["Crise prolongée, troubles de conscience, déficit, signes méningés, purpura"],
    ["Signes cutanés", "Hypertension intracrânienne"],
    "Gravité",
    "Signes de gravité : crise de plus de 5 minutes ou répétée (état de mal), troubles de conscience persistants, déficit neurologique focal, signes méningés ou fontanelle bombée, purpura (purpura fulminans), signes d’hypertension intracrânienne, détresse respiratoire ou hémodynamique, âge inférieur à 6 mois, contexte de traumatisme ou de suspicion de maltraitance, intoxication. Une hyperthermie isolée bien tolérée chez un enfant de 2 ans réveillé et tonique n’est pas un signe de gravité.",
    PED, saisie=multiple("+Troubles de conscience persistants", "+Purpura", "+Fontanelle bombée", "+Déficit d’un hémicorps", "+Crise de plus de 5 minutes", "Fièvre à 39 °C chez un enfant réveillé et tonique")))
C(Carte("conv-gravite-cas", "346-04", "prises-en-charge", "Crise fébrile et purpura", "single", 1,
    "Enfant, crise fébrile et purpura extensif : premier geste ?",
    ["Ceftriaxone immédiate"],
    ["Purpura fulminans", "Sans délai"],
    "Gravité",
    "Un purpura fébrile avec au moins un élément nécrotique ou ecchymotique de plus de 3 mm fait suspecter un purpura fulminans : injection immédiate d’une céphalosporine de troisième génération (ceftriaxone 50 à 100 mg/kg, IV ou à défaut IM), avant tout examen, puis appel du SAMU et remplissage. La ponction lombaire est différée.",
    PED, saisie=unique("+Ceftriaxone immédiate", "Ponction lombaire immédiate", "Scanner cérébral", "Paracétamol et surveillance")))
C(Carte("conv-ttt", "346-05", "medicaments", "Traitement de première intention", "single", 1,
    "Crise convulsive de plus de 5 minutes chez un enfant de 15 kg : traitement ?",
    ["Midazolam buccal 0,3 mg/kg"],
    ["5 minutes", "Benzodiazépine"],
    "Première intention",
    "Mesures générales : position latérale de sécurité, liberté des voies aériennes, oxygène, glycémie capillaire, ne rien mettre dans la bouche. Si la crise dure plus de 5 minutes : benzodiazépine, midazolam par voie buccale 0,3 mg/kg (maximum 10 mg) ou diazépam intrarectal 0,5 mg/kg (maximum 10 mg), renouvelable une fois après 5 minutes. Persistance : état de mal établi, traitement de deuxième ligne IV (fosphénytoïne, phénobarbital, lévétiracétam ou valproate) et appel du réanimateur. Pour un enfant de 15 kg : midazolam 4,5 mg.",
    SFNP, saisie=unique("+Midazolam buccal 0,3 mg/kg", "Paracétamol IV", "Phénobarbital en première intention", "Diazépam intrarectal 2 mg/kg")))
C(Carte("conv-ttt-ordre", "346-05", "prises-en-charge", "Séquence thérapeutique", "order", 2,
    "Classe les étapes de prise en charge d’une crise qui persiste.",
    ["PLS et glycémie, benzodiazépine à 5 min, 2e benzodiazépine, 2e ligne IV"],
    ["5 minutes", "État de mal"],
    "Séquence",
    "Séquence : mesures de sécurité et glycémie capillaire dès le début ; à 5 minutes, première benzodiazépine (midazolam buccal ou diazépam intrarectal) ; à 10 minutes, deuxième benzodiazépine si la crise persiste ; au-delà, état de mal établi : antiépileptique de deuxième ligne IV et transfert en réanimation. Le paracétamol traite le confort de l’enfant fébrile mais ne prévient pas la récidive des crises.",
    SFNP, saisie=ordre("Position latérale de sécurité et glycémie capillaire", "Première benzodiazépine à 5 minutes", "Deuxième benzodiazépine si la crise persiste", "Antiépileptique de deuxième ligne IV")))
C(Carte("conv-dose", "346-05", "seuils", "Dose de diazépam intrarectal", "slider", 2,
    "Dose de diazépam intrarectal (mg/kg) dans une crise convulsive de l’enfant ?",
    ["0,5"],
    ["Maximum 10 mg", "Intrarectal"],
    "Posologie",
    "Diazépam intrarectal : 0,5 mg/kg, sans dépasser 10 mg, renouvelable une fois. Midazolam buccal : 0,3 mg/kg, sans dépasser 10 mg. Ces doses s’appliquent après 5 minutes de crise.",
    SFNP, saisie=curseur("Diazépam", 0.5, 0.1, 1.5, 0.1, "mg/kg")))
C(Carte("conv-pl-imagerie", "346-06", "imagerie", "Ponction lombaire et imagerie", "sort", 2,
    "Ponction lombaire ou imagerie cérébrale en priorité ?",
    ["PL : signes méningés, avant 6 mois ; imagerie : crise focale, traumatisme, HTIC"],
    ["Avant 6 mois", "Focale"],
    "Indications",
    "Ponction lombaire : signes méningés, troubles de conscience persistants, purpura (après l’antibiothérapie), âge inférieur à 6 mois avec fièvre, à discuter entre 6 et 12 mois si vaccination incomplète ou antibiothérapie préalable. Imagerie cérébrale (IRM, scanner en urgence) : crise focale ou déficit postcritique, signes d’hypertension intracrânienne (avant toute PL), traumatisme crânien ou suspicion de bébé secoué, état de mal, première crise non fébrile anormale. Une crise fébrile simple d’un enfant de 2 ans bien vacciné ne nécessite ni PL ni imagerie.",
    PED, saisie=tri("Ponction lombaire", "Imagerie cérébrale", a=["Nourrisson de 4 mois fébrile après une crise", "Raideur méningée après une crise fébrile", "Somnolence persistante avec fièvre sans signe focal"], b=["Crise focale avec déficit postcritique", "Suspicion de bébé secoué", "Signes d’hypertension intracrânienne"])))
C(Carte("conv-pronostic", "346-07", "complications", "Pronostic d’une crise fébrile simple", "truefalse", 1,
    "Pronostic d’une crise fébrile simple : vrai ou faux ?",
    ["Bénin, récidive dans 30 % des cas, pas de traitement de fond"],
    ["Récidive", "Pas de séquelle"],
    "Pronostic",
    "La crise fébrile simple est bénigne : pas de séquelle neurologique ni cognitive. Elle récidive lors d’une fièvre ultérieure chez environ 30 % des enfants (risque plus élevé si première crise avant 18 mois ou antécédent familial). Le risque d’épilepsie ultérieure est à peine supérieur à celui de la population générale (environ 1 à 2 %), plus élevé en cas de crise complexe. Aucun traitement de fond ni EEG ne sont indiqués ; on explique aux parents la conduite à tenir et on prescrit éventuellement du midazolam buccal. Les antipyrétiques ne préviennent pas la récidive.",
    AAP, saisie=vrai_faux("V Une crise fébrile simple n’entraîne pas de séquelle | Une crise fébrile simple laisse souvent des séquelles", "V Elle récidive chez environ un enfant sur trois | Elle ne récidive pas", "V Un traitement de fond n’est pas indiqué | Un traitement de fond est indiqué", "F Un EEG est indiqué après une crise fébrile simple | Un EEG n’est pas indiqué après une crise fébrile simple", "F Les antipyrétiques préviennent la récidive | Les antipyrétiques ne préviennent pas la récidive")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "conv-cch": "edn-346-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("conv-v-cch", "346-02", "signes", "Crise fébrile simple ou complexe", "single", 5,
    "Enfant de {2-4} ans, crise fébrile de 25 minutes : type ?",
    ["Crise fébrile complexe"],
    ["Durée", "15 minutes", "Classification"],
    "Seuil",
    "Crise fébrile simple : enfant de 6 mois à 5 ans, crise généralisée, durée < 15 minutes, unique sur 24 heures, sans déficit post-critique. Complexe : focale, ou ≥ 15 minutes, ou répétée dans les 24 heures, ou déficit post-critique, ou âge < 6 mois (doit faire discuter une ponction lombaire).",
    PED, saisie=unique("+Crise fébrile complexe", "Crise fébrile simple", "Épilepsie myoclonique bénigne", "Spasmes infantiles en flexion")))
C(Carte("conv-v-etio", "346-03", "etiologies", "Causes de crise du nourrisson", "single", 6,
    "Nourrisson de {2-5} mois, convulsion fébrile : examen à discuter en priorité ?",
    ["Ponction lombaire"],
    ["Âge", "Méningite", "Infection"],
    "Moins de 6 mois",
    "Avant 6 mois, une crise convulsive fébrile n’est pas une crise fébrile simple : une méningite doit être éliminée par ponction lombaire. Causes à rechercher chez le nourrisson : infection du SNC, hypoglycémie, hypocalcémie, hyponatrémie, traumatisme non accidentel, épilepsie.",
    PED, saisie=unique("+Ponction lombaire", "Électroencéphalogramme différé", "IRM cérébrale programmée", "Surveillance simple à domicile")))
C(Carte("conv-w-etio", "346-03", "etiologies", "Étiologies", "single", 6,
    "Nourrisson de {2-5} mois, convulsion fébrile : diagnostic à éliminer ?",
    ["Méningite bactérienne"],
    ["Ponction lombaire", "Âge", "Fièvre"],
    "Cause grave",
    "Causes de convulsions du nourrisson et du jeune enfant : crise fébrile (6 mois-5 ans), infection du système nerveux (méningite, encéphalite herpétique), troubles métaboliques (hypoglycémie, hyponatrémie, hypocalcémie), traumatisme (bébé secoué), intoxication, épilepsie débutante.",
    PED, saisie=unique("+Méningite bactérienne", "Crise fébrile simple", "Spasme du sanglot", "Frissons de la fièvre")))
C(Carte("conv-w-def", "346-02", "maladies", "Crise fébrile simple ou complexe", "single", 6,
    "Crise fébrile : critère qui la rend complexe ?",
    ["Durée > 15 minutes"],
    ["Focale", "Récidive en 24 h", "Temps"],
    "Critère de complexité",
    "Crise fébrile simple : enfant de 6 mois à 5 ans, généralisée, < 15 minutes, unique sur 24 h, sans déficit post-critique. Complexe : focale, > 15 minutes, répétée dans les 24 h, ou déficit post-critique, ou âge < 1 an selon certains.",
    AAP, saisie=unique("+Durée > 15 minutes", "Fièvre à 39 °C", "Âge de 3 ans", "Crise généralisée")))
C(Carte("conv-w-grav1", "346-04", "signes", "Signes de gravité", "single", 6,
    "Enfant après une crise fébrile : signe imposant une ponction lombaire ?",
    ["Syndrome méningé"],
    ["Raideur", "Bombement de fontanelle", "Infection"],
    "Signe d’alerte",
    "Signes de gravité après une crise : troubles de conscience prolongés, déficit post-critique, syndrome méningé, purpura, signes de choc, crise prolongée ou état de mal ; ils imposent une ponction lombaire (si pas de contre-indication) et/ou une imagerie.",
    PED, saisie=unique("+Syndrome méningé", "Fièvre à 39 °C", "Rhinite", "Otite congestive")))
C(Carte("conv-w-grav2", "346-04", "seuils", "Signes de gravité", "single", 6,
    "Crise convulsive de l’enfant : durée définissant un état de mal opérationnel ?",
    ["5 minutes"],
    ["Traitement", "Benzodiazépine", "Urgence"],
    "Seuil d’action",
    "Toute crise de plus de 5 minutes doit être traitée comme un état de mal débutant : benzodiazépine (midazolam buccal ou diazépam intrarectal), répétable une fois, puis antiépileptique IV (fosphénytoïne, phénobarbital, lévétiracétam) si persistance.",
    SFNP, saisie=unique("+5 minutes", "30 min", "1 heure", "2 heures")))
C(Carte("conv-w-tab", "346-01", "signes", "Tableaux cliniques", "single", 6,
    "Syndrome de West : aspect EEG caractéristique ?",
    ["Hypsarythmie"],
    ["Désorganisation", "Ondes lentes", "Pointes diffuses"],
    "Tracé intercritique",
    "Spasmes infantiles (syndrome de West) : salves de spasmes en flexion au réveil, stagnation ou régression psychomotrice, hypsarythmie à l’EEG ; urgence diagnostique et thérapeutique (vigabatrin, corticoïdes).",
    PED, saisie=unique("+Hypsarythmie", "Tracé normal", "Pointes-ondes à 3 Hz", "Pointes centro-temporales de l’épilepsie rolandique")))
C(Carte("conv-w-prono", "346-07", "complications", "Pronostic", "single", 6,
    "Crise fébrile simple : risque de récidive fébrile ?",
    ["≈ 30 %"],
    ["Fréquence", "Âge jeune", "Bénin"],
    "Pronostic",
    "Crise fébrile simple : bon pronostic, sans séquelle neurologique ; récidive ≈ 30 % (plus si premier épisode avant 18 mois ou antécédents familiaux) ; risque d’épilepsie à peine supérieur à la population générale. Pas de traitement de fond ni d’antipyrétique préventif efficace.",
    AAP, saisie=unique("+≈ 30 %", "≈ 1 %", "≈ 90 %", "Rare")))
C(Carte("conv-w-ttt", "346-05", "medicaments", "Prise en charge initiale", "single", 6,
    "Crise convulsive de l’enfant > 5 minutes à domicile : traitement ?",
    ["Midazolam buccal"],
    ["Benzodiazépine", "Voie jugale", "Parents"],
    "Première ligne",
    "Crise > 5 minutes : midazolam par voie buccale (0,3 mg/kg) ou diazépam intrarectal (0,5 mg/kg), répétable une fois après 5 minutes ; PLS, liberté des voies aériennes, oxygène, glycémie capillaire, recherche et traitement de la cause.",
    SFNP, saisie=unique("+Midazolam buccal", "Paracétamol", "Phénobarbital", "Bain froid")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("conv-x-gr1", "346-04", "signes", "Crise convulsive de l’enfant", "multi", 5,
    "Crise convulsive fébrile de l’enfant : signes de gravité ?",
    ["Âge inférieur à 6 mois", "Déficit post-critique", "Signes d’hypertension intracrânienne", "Crise de plus de 5 minutes"],
    ["Âge", "Focalisation", "Durée"],
    "Gravité",
    "Signes de gravité devant une crise de l’enfant : crise prolongée (> 5 minutes) ou répétée, crise focale, déficit post-critique ou neurologique focal, troubles de conscience persistants, syndrome méningé, purpura, signes d’HTIC, âge inférieur à 6 mois.",
    SFNP, saisie=multiple("+Âge inférieur à 6 mois", "+Déficit post-critique", "+Signes d’hypertension intracrânienne", "+Crise de plus de 5 minutes", "Fièvre à 39 °C bien tolérée", "Antécédent familial de crise fébrile")))
C(Carte("conv-x-gr2", "346-04", "prises-en-charge", "Purpura fulminans", "order", 5,
    "Enfant fébrile, crise puis purpura extensif : ordonne la prise en charge.",
    ["Ceftriaxone immédiate"],
    ["Antibiotique", "Transport", "Différé"],
    "Séquence",
    "Un purpura fébrile avec au moins un élément nécrotique ou ecchymotique de plus de 3 mm fait suspecter un purpura fulminans : injection immédiate d’une C3G (ceftriaxone 50 à 100 mg/kg), puis appel du SAMU ; la ponction lombaire est différée.",
    PED, saisie=ordre("Ceftriaxone immédiate", "Appel du SAMU", "Ponction lombaire différée")))
C(Carte("conv-x-gr3", "346-04", "medicaments", "Purpura fulminans", "single", 5,
    "Purpura fulminans de l’enfant : dose de ceftriaxone ?",
    ["50 à 100 mg/kg"],
    ["Poids", "Dose unique", "IM ou IV"],
    "Posologie",
    "Purpura fulminans : ceftriaxone 50 à 100 mg/kg (maximum 1 g en extrahospitalier selon les recommandations, 2 g à l’hôpital) en IV ou IM, immédiatement, avant le transport médicalisé.",
    PED, saisie=unique("+50 à 100 mg/kg", "5 mg/kg", "500 mg/kg", "1 mg/kg")))
C(Carte("conv-x-gr4", "346-04", "prises-en-charge", "Crise fébrile simple", "truefalse", 5,
    "Crise fébrile chez un enfant de {2-4} ans, réveillé, examen normal : vrai ou faux ?",
    ["Vrai"],
    ["Simple", "Méninges", "Retour"],
    "Bénignité",
    "Une hyperthermie isolée bien tolérée chez un enfant de 2 ans réveillé, après une crise brève généralisée, examen normal, évoque une crise fébrile simple : pas de ponction lombaire systématique ni d’EEG ; traitement de la cause de la fièvre et information des parents.",
    SFNP, saisie=vrai_faux("V La ponction lombaire n’est pas systématique | La ponction lombaire est requise chez chaque enfant",
                         "V Un EEG n’est pas nécessaire | Un EEG en urgence est nécessaire",
                         "V L’information des parents est essentielle | L’information des parents est inutile")))
C(Carte("conv-x-gr5", "346-04", "prises-en-charge", "État de mal convulsif de l’enfant", "order", 5,
    "Crise convulsive de l’enfant persistant : ordonne la prise en charge médicamenteuse.",
    ["Benzodiazépine à 5 minutes"],
    ["Midazolam", "Seconde ligne", "Réanimation"],
    "Escalade",
    "Crise > 5 minutes : benzodiazépine (midazolam buccal ou diazépam intrarectal), renouvelable une fois, puis antiépileptique IV de deuxième ligne (lévétiracétam, fosphénytoïne, phénobarbital), puis réanimation si persistance.",
    SFNP, saisie=ordre("Benzodiazépine à 5 minutes", "Seconde dose de benzodiazépine", "Antiépileptique IV", "Réanimation si persistance")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("conv-y-tb1", "346-01", "signes", "Crise tonicoclonique généralisée", "order", 4,
    "Crise tonicoclonique généralisée : ordre des phases ?",
    ["Tonique", "Clonique", "Résolutive"],
    ["Raideur", "Secousses", "Hypotonie"],
    "Phases",
    "Crise généralisée tonicoclonique : perte de connaissance, phase tonique (raidissement), phase clonique (secousses), puis phase résolutive avec hypotonie et respiration stertoreuse.",
    PED, saisie=ordre("Perte de connaissance et phase tonique", "Phase clonique", "Phase résolutive avec hypotonie")))
C(Carte("conv-y-tb2", "346-01", "signes", "Crise focale de l’enfant", "truefalse", 5,
    "Crises focales de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Regard", "Hémicorps", "Conscience"],
    "Focale",
    "Crise focale : signes limités (clonies d’un hémicorps, déviation des yeux et de la tête), avec ou sans altération de la conscience ; une crise fébrile focale est dite complexe.",
    PED, saisie=vrai_faux("V La conscience peut être préservée | La conscience est abolie dans chaque crise focale",
                        "V Une déviation des yeux peut s’observer | Une déviation des yeux élimine une crise",
                        "V Une crise fébrile focale est dite complexe | Une crise fébrile focale est dite simple")))
C(Carte("conv-y-we1", "346-01", "maladies", "Syndrome de West", "truefalse", 5,
    "Syndrome de West : vrai ou faux ?",
    ["Vrai"],
    ["Âge", "Coliques", "EEG"],
    "Spasmes",
    "Syndrome de West : spasmes en flexion en salves, entre 3 et 12 mois, souvent pris pour des coliques, avec stagnation ou régression psychomotrice et hypsarythmie à l’EEG. Urgence diagnostique : il impose un EEG en urgence, car le pronostic cognitif dépend du délai de traitement. Sclérose tubéreuse de Bourneville : cause classique.",
    SFNP, saisie=vrai_faux("V Il débute entre 3 et 12 mois | Il débute entre 6 et 10 ans",
                         "V Les spasmes sont souvent pris pour des coliques | Les spasmes sont pris pour des crises d’asthme",
                         "V Le pronostic cognitif dépend du délai de traitement | Le pronostic cognitif est indépendant du délai")))
C(Carte("conv-y-we2", "346-01", "etiologies", "Cause du syndrome de West", "single", 6,
    "Syndrome de West avec taches achromiques cutanées : cause à évoquer ?",
    ["Sclérose tubéreuse de Bourneville"],
    ["Peau", "Génétique", "Lampe de Wood"],
    "Phacomatose",
    "La sclérose tubéreuse de Bourneville (taches achromiques, tubers corticaux) est une cause classique de syndrome de West.",
    SFNP, saisie=unique("+Sclérose tubéreuse de Bourneville", "Neurofibromatose de type 1", "Maladie de Sturge-Weber", "Syndrome de Rett")))
C(Carte("conv-y-we3", "346-01", "prises-en-charge", "Spasmes du nourrisson", "single", 5,
    "Nourrisson de {4-8} mois, salves de flexions brèves au réveil : examen en urgence ?",
    ["EEG"],
    ["Hypsarythmie", "Spasmes", "Délai"],
    "Urgence diagnostique",
    "Des spasmes en salves chez un nourrisson évoquent un syndrome de West : EEG en urgence (hypsarythmie), car le pronostic cognitif dépend du délai.",
    SFNP, saisie=unique("+EEG", "Échographie abdominale", "Radiographie de thorax", "pH-métrie œsophagienne")))
C(Carte("conv-y-gr1", "346-04", "signes", "Crise et maltraitance", "multi", 5,
    "Crise convulsive du nourrisson : contextes imposant une imagerie cérébrale ?",
    ["Contexte de traumatisme", "Suspicion de maltraitance", "Déficit neurologique focal"],
    ["Bébé secoué", "Chute", "Localisation"],
    "Imagerie",
    "Une crise avec déficit neurologique focal, un contexte de traumatisme ou une suspicion de maltraitance (bébé secoué) imposent une imagerie cérébrale et une hospitalisation.",
    PED, saisie=multiple("+Contexte de traumatisme", "+Suspicion de maltraitance", "+Déficit neurologique focal", "Fièvre isolée bien tolérée à 2 ans", "Antécédent familial de crise fébrile")))
C(Carte("conv-y-gr2", "346-04", "medicaments", "Benzodiazépine de l’enfant", "single", 5,
    "Crise convulsive de l’enfant au domicile depuis 5 minutes : benzodiazépine possible ?",
    ["Midazolam buccal"],
    ["Joue", "Parents", "Muqueuse"],
    "Première ligne",
    "Crise persistant à 5 minutes : benzodiazépine (midazolam buccal ou diazépam intrarectal), puis antiépileptique IV de deuxième ligne si la crise persiste.",
    SFNP, saisie=unique("+Midazolam buccal", "Phénobarbital per os", "Carbamazépine per os", "Valproate per os")))
C(Carte("conv-y-gr3", "346-04", "signes", "Hyperthermie bien tolérée", "truefalse", 5,
    "Crise fébrile de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Fièvre", "Phase", "Cause"],
    "Rassurant",
    "Une hyperthermie isolée bien tolérée chez un enfant de 2 ans réveillé n’est pas un signe de gravité ; on traite la cause de la fièvre. Une détresse respiratoire, un purpura ou un déficit sont des signes de gravité.",
    PED, saisie=vrai_faux("V Une fièvre élevée bien tolérée n’est pas un signe de gravité | Une fièvre à 39 °C est un signe de gravité",
                        "V On traite la cause de la fièvre | Les antipyrétiques préviennent la récidive des crises",
                        "V Une détresse respiratoire est un signe de gravité | Une détresse respiratoire est attendue après chaque crise")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("conv-z-gestes", "346-05", "prises-en-charge", "Gestes pendant la crise", "truefalse", 4,
    "Crise convulsive en cours chez un nourrisson : vrai ou faux ?",
    ["PLS, voies libres, rien en bouche"],
    ["Entourage", "Sécurité", "Chronomètre"],
    "Premiers gestes",
    "Pendant la crise : protéger l’enfant, le mettre en position latérale de sécurité, libérer les voies aériennes, ne rien mettre dans la bouche, noter l’heure de début ; glycémie capillaire et benzodiazépine si la crise dure plus de 5 minutes.",
    SFNP, saisie=vrai_faux("V Il faut libérer les voies aériennes et installer l’enfant en PLS | Il faut maintenir l’enfant sur le dos en immobilisant ses membres",
                           "V Il ne faut rien glisser dans la bouche de l’enfant | Il faut glisser un objet entre les dents de l’enfant",
                           "V L’heure de début de la crise doit être notée | L’heure de début de la crise est sans intérêt pour la décision")))
C(Carte("conv-z-renouv", "346-05", "medicaments", "Crise persistante", "single", 5,
    "Crise persistante 5 minutes après une première benzodiazépine : conduite ?",
    ["Seconde dose de benzodiazépine"],
    ["Renouvellement", "Délai", "Échec"],
    "Deuxième palier",
    "La benzodiazépine (midazolam buccal 0,3 mg/kg ou diazépam intrarectal 0,5 mg/kg, maximum 10 mg) est renouvelable une fois après 5 minutes ; au-delà, on passe aux antiépileptiques de 2e ligne en milieu hospitalier (état de mal).",
    SFNP, saisie=unique("+Seconde dose de benzodiazépine", "Paracétamol intrarectal puis simple surveillance", "Bain tiède prolongé pour refroidir l’enfant", "Phénobarbital per os en attendant les secours")))
C(Carte("conv-z-max", "346-05", "seuils", "Dose de diazépam", "value", 5,
    "Diazépam intrarectal chez l’enfant : dose maximale par administration ?",
    ["10 mg"],
    ["Plafond", "0,5 mg/kg", "Canule"],
    "Limite",
    "Diazépam intrarectal : 0,5 mg/kg, sans dépasser 10 mg par administration ; renouvelable une fois après 5 minutes si la crise persiste.",
    SFNP, saisie=curseur("Dose (mg)", 10, 2, 20, 1, "mg")))
C(Carte("conv-z-para", "346-05", "medicaments", "Paracétamol et convulsions fébriles", "single", 4,
    "Enfant fébrile après une convulsion : intérêt du paracétamol ?",
    ["Confort, sans prévenir la récidive"],
    ["Antipyrétique", "Fièvre", "Récurrence"],
    "Bénéfice attendu",
    "Le paracétamol traite le confort de l’enfant fébrile mais ne prévient pas la récidive des crises fébriles ; il ne remplace pas la benzodiazépine en cas de crise prolongée.",
    SFNP, saisie=unique("+Confort, sans prévenir la récidive", "Prévient efficacement la récidive des crises fébriles", "Remplace la benzodiazépine en cas de crise prolongée", "Contre-indiqué chez le nourrisson après une crise")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("conv-u-cau1", "346-03", "etiologies", "Crise convulsive fébrile", "single", 5,
    "Nourrisson de {2-5} mois, fièvre et crise convulsive : priorité étiologique ?",
    ["Méningite à éliminer"],
    ["Âge", "Ponction lombaire", "SNC"],
    "Âge < 6 mois",
    "Avant 6 mois, une crise avec fièvre n’est pas une crise fébrile simple (définie entre 6 mois et 5 ans) : rechercher une infection du système nerveux central (ponction lombaire) ; la glycémie capillaire est réalisée immédiatement.",
    SFNP, saisie=unique("+Méningite à éliminer", "Crise fébrile simple", "Épilepsie absence", "Spasme du sanglot")))
C(Carte("conv-u-cau2", "346-03", "etiologies", "Causes métaboliques", "multi", 5,
    "Crise convulsive du nourrisson : causes à rechercher ?",
    ["Hypoglycémie", "Hyponatrémie", "Hypocalcémie", "Méningite"],
    ["Glycémie", "Ionogramme", "Infection"],
    "Causes",
    "Causes à rechercher chez le nourrisson : métaboliques (hypoglycémie, hyponatrémie, hypocalcémie), infection du système nerveux central, traumatisme (y compris non accidentel), épilepsie ; la crise fébrile simple concerne les enfants de 6 mois à 5 ans.",
    PED, saisie=multiple("+Hypoglycémie", "+Hyponatrémie", "+Hypocalcémie", "+Méningite", "Hypercholestérolémie", "Carence en vitamine C")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("conv-b-prn1", "346-07", "maladies", "Pronostic des convulsions fébriles", "single", 4,
    "Convulsion fébrile simple : risque d’épilepsie ultérieure ?",
    ["À peine supérieur à la normale"],
    ["Bénin", "Population"],
    "Pronostic",
    "Après une convulsion fébrile simple, le risque d’épilepsie est à peine supérieur à celui de la population générale, sans séquelle neurologique ni cognitive. Récidive dans environ 30 % des cas, plus si premier épisode avant 18 mois. On explique aux parents la conduite à tenir et on prescrit éventuellement du midazolam buccal.",
    PED, saisie=unique("+À peine supérieur à la normale", "Épilepsie dans 50 % des cas", "Retard mental fréquent", "Décès fréquent")))
C(Carte("conv-b-prn2", "346-07", "maladies", "Récidive des convulsions fébriles", "single", 5,
    "Convulsion fébrile : facteur de récidive principal ?",
    ["Premier épisode avant 18 mois"],
    ["Âge", "Récidive"],
    "Facteur",
    "La récidive (≈ 30 %) est plus fréquente si le premier épisode survient avant 18 mois, avec antécédents familiaux ou fièvre peu élevée.",
    SFNP, saisie=unique("+Premier épisode avant 18 mois", "Fièvre à 40 °C", "Sexe féminin", "Vaccination récente")))
C(Carte("conv-b-prn3", "346-07", "prises-en-charge", "Conseils après convulsion fébrile", "single", 4,
    "Après une convulsion fébrile : traitement à remettre aux parents ?",
    ["Midazolam buccal"],
    ["Crise prolongée", "5 minutes"],
    "Prescription",
    "On explique la conduite à tenir (position latérale, ne rien mettre dans la bouche) et on prescrit éventuellement du midazolam buccal si crise > 5 minutes ; pas de traitement de fond ni d’antipyrétique préventif.",
    PED, saisie=unique("+Midazolam buccal", "Valproate au long cours", "Paracétamol préventif quotidien", "Phénobarbital")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("conv-t-pl1", "346-06", "imagerie", "Crise fébrile : examens", "truefalse", 4,
    "Convulsion fébrile du nourrisson : vrai ou faux ?",
    ["Évaluer"],
    ["Simple", "Vaccination"],
    "Indications",
    "Une crise fébrile simple d’un enfant de 2 ans bien vacciné ne nécessite ni PL ni imagerie. PL si signes méningés, troubles de conscience persistants, âge < 6 mois, à discuter avant 12 mois si vaccination incomplète ou antibiothérapie préalable. Scanner en urgence si signes de localisation, troubles de conscience persistants, traumatisme ; IRM à distance si crise focale.",
    PED, saisie=vrai_faux("V Crise simple : ni PL ni imagerie | Crise simple : PL à chaque fois", "V PL à discuter si antibiothérapie préalable | Antibiothérapie préalable rassurante", "V Scanner si troubles de conscience persistants | Scanner pour chaque crise fébrile")))
C(Carte("conv-t-pl2", "346-06", "imagerie", "Ponction lombaire après convulsion", "multiple", 4,
    "Convulsion fébrile : indications de PL ?",
    ["Signes méningés", "Troubles de conscience persistants", "Antibiothérapie préalable"],
    ["Vaccination", "12 mois"],
    "Indications",
    "PL : signes méningés, troubles de conscience persistants, âge < 6 mois, vaccination incomplète avant 12 mois, antibiothérapie préalable.",
    PED, saisie=multiple("+Signes méningés", "+Troubles de conscience persistants", "+Antibiothérapie préalable", "Crise brève chez un enfant de 2 ans", "Antécédent familial de crise fébrile")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("conv-p-eti1", "346-03", "etiologies", "Convulsion fébrile du nourrisson", "truefalse", 3,
    "Crise convulsive fébrile du nourrisson : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Fièvre"],
    "Étiologies",
    "La crise fébrile simple concerne les enfants de 6 mois à 5 ans ; toute crise convulsive fébrile n’est pas une crise fébrile simple : rechercher une infection du système nerveux central (méningite, encéphalite), surtout avant 6 mois ou si crise complexe. La glycémie capillaire est réalisée immédiatement.",
    PED, saisie=vrai_faux("V Crise fébrile simple de 6 mois à 5 ans | Crise fébrile simple de 1 mois à 15 ans", "V Méningite à éliminer selon le contexte | Méningite exclue par la fièvre", "V Glycémie capillaire immédiate | Glycémie inutile si fièvre")))
C(Carte("conv-p-eti2", "346-03", "etiologies", "Convulsions du nourrisson : causes", "multiple", 3,
    "Convulsions du nourrisson : causes à rechercher ?",
    ["Hypoglycémie", "Méningite", "Hématome sous-dural", "Hyponatrémie"],
    ["Nourrisson", "Crise"],
    "Étiologies",
    "Causes à rechercher chez le nourrisson : hypoglycémie, troubles ioniques (hyponatrémie, hypocalcémie), méningite et encéphalite, hématome sous-dural (bébé secoué), intoxication ; puis épilepsie.",
    SFNP, saisie=multiple("+Hypoglycémie", "+Méningite", "+Hématome sous-dural", "+Hyponatrémie", "Reflux gastro-œsophagien simple", "Poussée dentaire")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("conv-c3-par1", "346-07", "prises-en-charge", "Convulsion fébrile : conseils", "multiple", 1,
    "Convulsion fébrile : conseils aux parents ?",
    ["Position latérale de sécurité", "Ne rien mettre dans la bouche", "Midazolam buccal si crise prolongée"],
    ["Enfant", "Fièvre"],
    "Conseils",
    "Crise fébrile simple : bénigne, récidive dans ≈ 30 % (risque plus élevé si première crise avant 18 mois), risque d’épilepsie à peine supérieur à la population, plus élevé en cas de crise complexe ; pas de séquelle neurologique ni cognitive ; on explique aux parents la conduite à tenir (PLS, ne rien mettre dans la bouche, chronométrer) et on prescrit éventuellement du midazolam buccal si crise > 5 minutes.",
    PED, saisie=multiple("+Position latérale de sécurité", "+Ne rien mettre dans la bouche", "+Midazolam buccal si crise prolongée", "Bain froid pendant la crise", "Doigt dans la bouche")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("conv-t3-met1", "346-03", "biologie", "Convulsion du nourrisson : métabolique", "multiple", 2,
    "Convulsion du nourrisson sans fièvre : troubles métaboliques à rechercher ?",
    ["Hypoglycémie", "Hypocalcémie", "Hyponatrémie"],
    ["Nourrisson", "Ions"],
    "Troubles",
    "Causes à rechercher chez le nourrisson qui convulse : rechercher une infection du système nerveux central (méningite, encéphalite herpétique), troubles métaboliques (hypoglycémie, hypocalcémie, hyponatrémie), traumatisme (bébé secoué), causes toxiques, épilepsie ; la convulsion fébrile simple est un diagnostic d’élimination avant 1 an.",
    PED, saisie=multiple("+Hypoglycémie", "+Hypocalcémie", "+Hyponatrémie", "Hyperkaliémie", "Hypertriglycéridémie")))

# --- questions nouvelles v69 ---
C(Carte("v69-346-01", "346-02", "scores", "Deuxième crise du jour", "unique", 4,
    "Deux crises fébriles brèves le même jour : quel type ?",
    ["Complexe"],
    ["Récidive en 24 heures", "Durée ou focalisation comptent aussi"],
    "Un seul critère suffit",
    "Âge < 1 an, durée > 15 minutes, signe focal, récidive dans les 24 heures ou déficit après la crise : un seul de ces éléments fait changer de catégorie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Complexe", "Simple", "État de mal", "Épilepsie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-346-01", "346-02", "maladies", "Convulsion fébrile", "unique", 4,
    "Crise fébrile simple : à quel âge ?",
    ["6 mois à 5 ans"],
    ["Développement normal", "Fièvre ≥ 38 °C"],
    "Repère",
    "Âge > 1 an et < 5 ans classiquement, brève, généralisée, unique.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+6 mois à 5 ans", "Avant 1 mois", "6 à 10 ans", "12 à 18 ans")))
C(Carte("v70-346-02", "346-02", "signes", "Convulsion fébrile", "unique", 4,
    "Convulsion fébrile : quel signe après la crise rend la forme complexe ?",
    ["Déficit focal"],
    ["Paralysie de Todd", "Crise partielle"],
    "Sémiologie",
    "Focale, > 15 min, répétée en 24 h ou déficit postcritique.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Déficit focal", "Sommeil bref", "Pleurs", "Appel de la mère")))
C(Carte("v70-346-03", "346-05", "sante-publique", "Convulsion fébrile", "unique", 4,
    "Convulsion fébrile simple chez un enfant : quel risque de récidiver ?",
    ["Environ 30 %"],
    ["Plus élevé avant 18 mois", "Antécédents familiaux"],
    "Proportion",
    "Un tiers récidive ; épilepsie ultérieure ≈ 1-2 %.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+Environ 30 %", "Environ 1 %", "Environ 80 %", "100 %")))
C(Carte("v70-346-04", "346-05", "prises-en-charge", "Convulsion fébrile", "unique", 4,
    "Convulsion fébrile simple après un an : quel examen systématique ?",
    ["Aucun"],
    ["Examen normal", "Cause de fièvre retrouvée"],
    "Exploration",
    "Ni EEG, ni imagerie, ni ponction lombaire si examen normal.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+Aucun", "EEG", "Scanner", "Ponction lombaire")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-346-05", "346-01", "medicaments", "Syndrome de West", "unique", 7,
    "Spasmes infantiles en flexion : quel antiépileptique donner en première intention ?",
    ["Vigabatrine"],
    ["Hypsarythmie", "Corticoïdes parfois associés"],
    "Traitement",
    "Surveiller le champ visuel. La carbamazépine peut aggraver les spasmes.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Vigabatrine", "Carbamazépine", "Phénytoïne", "Éthosuximide")))
C(Carte("v70-346-06", "346-02", "prises-en-charge", "Crise fébrile", "unique", 7,
    "Crise fébrile avant six mois : quel examen est systématique ?",
    ["Ponction lombaire"],
    ["Signes méningés absents à cet âge", "Âge hors du cadre simple"],
    "Exploration",
    "Entre 6 et 12 mois, il se discute selon la clinique.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Ponction lombaire", "EEG", "Test à la tuberculine", "Fond d’œil")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-346-07", "346-01", "signes", "Convulsions de l’enfant", "unique", 7,
    "Enfant de 8 ans, crise à l’endormissement, bouche déviée : quelle épilepsie ?",
    ["À pointes centrotemporales"],
    ["Conscience conservée", "Guérit à l’adolescence"],
    "Sémiologie",
    "Anciennement « épilepsie rolandique », souvent sans traitement.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+À pointes centrotemporales", "Absences", "Myoclonique juvénile", "Lennox-Gastaut")))
C(Carte("v70-346-08", "346-06", "imagerie", "Convulsions de l’enfant", "unique", 7,
    "Crise fébrile à 14 mois, fontanelle normale, bon état : quel bilan ?",
    ["Aucun"],
    ["Crise simple", "Examen neurologique normal"],
    "Exploration",
    "Il suffit de trouver le foyer de la fièvre.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Aucun", "Scanner", "EEG", "IRM")))
C(Carte("v70-346-09", "346-06", "prises-en-charge", "Convulsions de l’enfant", "unique", 7,
    "Crise fébrile : sous quel âge discuter largement la ponction lombaire ?",
    ["6 mois"],
    ["Signes méningés discrets", "Seuil de prudence"],
    "Repère",
    "Une crise de moins de 6 mois ne relève plus de la crise simple.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+6 mois", "3 ans", "5 ans", "12 ans")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-346-10", "346-02", "signes", "Convulsion fébrile", "unique", 6,
    "Convulsion fébrile : à quel moment de la maladie survient-elle ?",
    ["Premières 24 heures"],
    ["Montée thermique", "Parfois signe révélateur"],
    "Sémiologie",
    "Une crise tardive doit faire chercher une méningite.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Premières 24 heures", "Après 5 jours", "Pendant la convalescence", "Une semaine avant la fièvre")))
C(Carte("v70-346-11", "346-07", "sante-publique", "Convulsion fébrile", "unique", 7,
    "Convulsion fébrile complexe : quel risque d’épilepsie ultérieure ?",
    ["Environ 5 %"],
    ["Forme simple : 1 à 2 %", "Antécédents familiaux"],
    "Proportion",
    "Population générale : environ 0,5 à 1 %.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Environ 5 %", "Environ 50 %", "Environ 90 %", "Environ 30 %")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-346-12", "346-01", "signes", "Convulsions de l’enfant", "unique", 7,
    "Enfant de 6 ans, brèves ruptures de contact répétées : comment les déclencher ?",
    ["Hyperpnée"],
    ["Pointes-ondes à 3 Hz", "Trois minutes de souffle"],
    "Sémiologie",
    "Les absences typiques : éthosuximide ou valproate.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Hyperpnée", "Flexion du cou", "Massage oculaire", "Bain chaud")))
C(Carte("v70-346-13", "346-03", "etiologies", "Convulsions de l’enfant", "unique", 7,
    "Convulsion apyrétique d’un nourrisson nourri de biberons dilués : quelle cause ?",
    ["Hyponatrémie"],
    ["Intoxication à l’eau", "Hypothermie"],
    "Étiologie",
    "Une mesure de lait pour 30 mL d’eau.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Hyponatrémie", "Hypercalcémie", "Hyperkaliémie", "Hypernatrémie")))
C(Carte("v70-346-14", "346-05", "medicaments", "Convulsions de l’enfant", "unique", 7,
    "État de mal de l’enfant après deux benzodiazépines : quel traitement de deuxième ligne ?",
    ["Lévétiracétam IV"],
    ["40 à 60 mg/kg", "Phénytoïne en alternative"],
    "Repère",
    "Trois options équivalentes : lévétiracétam, valproate, fosphénytoïne.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+Lévétiracétam IV", "Paracétamol IV", "Carbamazépine orale", "Morphine IV")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-346-15", "346-06", "biologie", "Convulsions fébriles", "unique", 7,
    "Convulsion fébrile et purpura : quel geste avant la ponction lombaire ?",
    ["Injecter la ceftriaxone"],
    ["Urgence infectieuse", "Extrémité ou choc"],
    "Biologie",
    "Remplissage si besoin.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Injecter la ceftriaxone", "Scanner", "EEG", "Attendre la CRP")))
C(Carte("v70-346-16", "346-06", "imagerie", "Convulsions fébriles", "unique", 7,
    "Crise fébrile avec déficit persistant : quel examen avant la PL ?",
    ["Imagerie cérébrale"],
    ["Signe de focalisation", "Encéphalite herpétique"],
    "Exploration",
    "Aciclovir sans attendre.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Imagerie cérébrale", "Échographie abdominale", "Fond d’œil seul", "Dosage du calcium")))
C(Carte("v71-346-01", "346-01", "maladies", "Il salue au réveil", "unique", 1,
    "Six mois, flexions brusques en série, ne sourit plus : quel syndrome ?",
    ["Syndrome de West"],
    ["Trois éléments", "Urgence thérapeutique"],
    "Diagnostic",
    "Chaque semaine de retard aggrave le pronostic.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Syndrome de West", "Syndrome de Lennox", "Coliques", "Myoclonies du sommeil")))
C(Carte("v71-346-02", "346-01", "imagerie", "Un tracé chaotique", "unique", 1,
    "Ondes lentes et pointes amples, sans organisation, chez un bébé : quel nom ?",
    ["Hypsarythmie"],
    ["Plus nette au sommeil", "Spasmes"],
    "Aspect",
    "Elle est plus nette pendant le sommeil.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Hypsarythmie", "Pointes-ondes à 3 Hz", "Burst-suppression", "Rythme alpha")))
C(Carte("v71-346-03", "346-01", "etiologies", "Des feuilles blanches sur la peau", "unique", 2,
    "Spasmes du nourrisson et rhabdomyome du cœur : quelle maladie génétique ?",
    ["Sclérose tubéreuse de Bourneville"],
    ["Lampe de Wood", "Tubers corticaux"],
    "Maladie",
    "La lampe de Wood révèle les taches achromiques.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Sclérose tubéreuse de Bourneville", "Neurofibromatose de type 1", "Maladie de Sturge-Weber", "Syndrome de Rett")))
C(Carte("v71-346-04", "346-01", "medicaments", "Protéger aussi le champ visuel", "unique", 2,
    "Hypsarythmie confirmée : quel antiépileptique, seul ou avec corticoïdes ?",
    ["Vigabatrine"],
    ["Champ visuel à surveiller", "Très actif si Bourneville"],
    "Médicament",
    "Il peut rétrécir le champ visuel de façon définitive.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Vigabatrine", "Éthosuximide", "Carbamazépine", "Phénytoïne")))
C(Carte("v71-346-05", "346-01", "maladies", "Une bouche de travers la nuit", "unique", 2,
    "Huit ans, réveillé par des clonies du visage, parole impossible, conscient : quelle épilepsie ?",
    ["À pointes centrotemporales"],
    ["Guérit à la puberté", "Examen normal"],
    "Épilepsie",
    "Elle guérit avant l’âge de 16 ans.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+À pointes centrotemporales", "Absences de l’enfant", "Myoclonique juvénile", "Temporale interne")))
C(Carte("v71-346-06", "346-01", "signes", "Souffler pour déclencher", "unique", 1,
    "Consultation pour absences : quelle épreuve simple au bureau ?",
    ["Hyperpnée"],
    ["Trois minutes de respiration ample", "Moulin à vent"],
    "Épreuve",
    "On fait souffler l’enfant trois minutes sur un moulin.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Hyperpnée", "Fixation d’un point", "Manœuvre de Valsalva", "Marche sur les talons")))
C(Carte("v71-346-07", "346-03", "prises-en-charge", "Trop petit pour attendre", "unique", 1,
    "Fièvre et crise convulsive avant 6 mois : quel prélèvement discuter en premier ?",
    ["Ponction lombaire"],
    ["Méningite à éliminer", "Signes méningés souvent absents"],
    "Examen",
    "À cet âge, les signes méningés manquent souvent.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Ponction lombaire", "Myélogramme", "Test de la sueur", "Biopsie musculaire")))
C(Carte("v71-346-08", "346-07", "sante-publique", "Un épisode qui peut revenir", "unique", 2,
    "Première crise fébrile simple à 2 ans : quel risque d’en refaire une annoncer aux parents ?",
    ["≈ 30 %"],
    ["Plus élevé avant 18 mois", "Pas de traitement préventif"],
    "Risque",
    "Il est plus élevé si l’enfant a moins de 18 mois.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+≈ 30 %", "≈ 1 %", "≈ 5 %", "≈ 90 %")))
C(Carte("v71-346-09", "346-07", "sante-publique", "Le mot qui fait peur", "unique", 2,
    "EEG inutile après une forme simple : quel risque d’épilepsie ensuite ?",
    ["À peine supérieur à la normale"],
    ["Environ 1 à 2 %", "EEG inutile"],
    "Risque",
    "Il est d’environ 1 à 2 %, sans besoin d’EEG.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+À peine supérieur à la normale", "Un cas sur deux", "Dix fois celui des autres enfants", "Très élevé avant 10 ans")))
C(Carte("v71-346-10", "346-07", "sante-publique", "Une crise trop longue", "unique", 3,
    "Crise fébrile de vingt-cinq minutes, d’un seul côté : quel risque d’épilepsie ensuite ?",
    ["Environ 5 %"],
    ["EEG et avis neurologique", "Forme complexe"],
    "Risque",
    "Un EEG et un avis spécialisé sont demandés.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Environ 5 %", "Environ 0,1 %", "Environ 40 %", "Environ 80 %")))
C(Carte("v71-346-11", "346-07", "sante-publique", "Plus il est petit", "unique", 2,
    "Nouvelle convulsion fébrile à craindre : quelle donnée du dossier la prédit le mieux ?",
    ["Premier épisode avant 18 mois"],
    ["Antécédent familial aussi", "Fièvre peu élevée"],
    "Facteur",
    "Un antécédent familial pèse aussi.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Premier épisode avant 18 mois", "Fièvre supérieure à 40 °C", "Sexe masculin", "Otite associée")))
C(Carte("v71-346-12", "346-05", "medicaments", "Deuxième essai, même famille", "unique", 2,
    "Dix minutes de secousses malgré une première injection de clonazépam : que faire ensuite ?",
    ["Seconde dose de benzodiazépine"],
    ["Cinq minutes d’écart", "Pas plus de deux doses"],
    "Conduite",
    "On ne dépasse pas deux doses.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+Seconde dose de benzodiazépine", "Surveiller encore dix minutes", "Paracétamol IV", "Phénytoïne orale")))
C(Carte("v71-346-13", "346-05", "seuils", "Dix, pas davantage", "unique", 3,
    "Adolescent de 60 kg, convulsion : quel plafond pour le diazépam rectal ?",
    ["10 mg"],
    ["Dépression respiratoire au-delà", "0,5 mg/kg avant plafond"],
    "Plafond",
    "Au-delà, la dépression respiratoire menace.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+10 mg", "2 mg", "30 mg", "60 mg")))
C(Carte("v71-346-14", "346-05", "medicaments", "Un sirop pour le bien-être", "unique", 2,
    "Crise fébrile terminée, 39,5 °C : que peut-on attendre du paracétamol ?",
    ["Confort, sans prévenir la récidive"],
    ["Information des parents", "Pas d’alternance d’antipyrétiques"],
    "Bénéfice",
    "On évite d’alterner les antipyrétiques.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+Confort, sans prévenir la récidive", "Moins d’épilepsie future", "Arrêt de l’infection", "Protection pendant un an")))
C(Carte("v71-346-15", "346-05", "imagerie", "Laisser le petit tranquille", "unique", 2,
    "Garçon de 2 ans, convulsion fébrile de deux minutes, examen normal ensuite : quel bilan imposer ?",
    ["Aucun"],
    ["Rechercher la cause de la fièvre", "Réassurer les parents"],
    "Bilan",
    "On cherche seulement la cause de la fièvre.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+Aucun", "EEG et IRM", "Ponction lombaire", "Scanner cérébral")))
C(Carte("v71-346-16", "346-05", "medicaments", "Quand deux doses échouent", "unique", 3,
    "Enfant toujours en crise à vingt minutes malgré clonazépam deux fois : quelle perfusion ?",
    ["Lévétiracétam IV"],
    ["Moins d’effets cardiaques que la phénytoïne", "Réanimation prévenue"],
    "Médicament",
    "Il a moins d’effets cardiaques que la phénytoïne.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+Lévétiracétam IV", "Éthosuximide", "Hydrocortisone", "Mannitol")))
C(Carte("v71-346-17", "346-05", "seuils", "Un demi-milligramme", "unique", 2,
    "Convulsion depuis cinq minutes, pas de veine : quelle dose de diazépam, en mg/kg ?",
    ["0,5"],
    ["Voie intrarectale", "Plafond de 10 mg"],
    "Dose",
    "Le plafond est de 10 mg.",
    ("SFNP-GFRUP 2018 · Prise en charge de l’état de mal épileptique de l’enfant ; SRLF-SFMU 2018", "https://www.sfneuroped.fr"), saisie=unique("+0,5", "0,05", "2", "5")))
C(Carte("v71-346-18", "346-04", "signes", "Une nuque qui ne plie pas", "unique", 1,
    "Enfant fébrile qui a convulsé : quel tableau clinique impose la ponction lombaire ?",
    ["Syndrome méningé"],
    ["Raideur, bombement de fontanelle", "Avant un an, seuil bas"],
    "Signe",
    "Avant un an, on la fait facilement.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Syndrome méningé", "Rhinorrhée claire", "Fièvre bien tolérée", "Otite moyenne")))
C(Carte("v71-346-19", "346-04", "medicaments", "Une dose dans la joue", "unique", 2,
    "École, crise de six minutes, ordonnance dans le cartable : quel médicament sans piqûre ?",
    ["Midazolam buccal"],
    ["Seringue préremplie", "Entre gencive et joue"],
    "Médicament",
    "La seringue est préremplie selon l’âge.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Midazolam buccal", "Phénobarbital oral", "Paracétamol rectal", "Valproate en sirop")))
C(Carte("v71-346-20", "346-04", "seuils", "Le chronomètre des parents", "unique", 1,
    "Convulsion d’un enfant qui persiste : après combien de minutes la traiter en état de mal ?",
    ["5 minutes"],
    ["Benzodiazépine à ce moment", "Appel du 15"],
    "Durée",
    "C’est le moment d’administrer la benzodiazépine.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+5 minutes", "30 secondes", "20 minutes", "45 minutes")))
C(Carte("v71-346-21", "346-02", "seuils", "Simple ou complexe", "unique", 1,
    "Convulsion fébrile : à partir de quand n’est-elle plus simple ?",
    ["Durée > 15 minutes"],
    ["Ou crise focale", "Ou répétition dans la journée"],
    "Critère",
    "Au-delà de 5 minutes, on injecte déjà une benzodiazépine.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Durée > 15 minutes", "Durée > 1 minute", "Durée > 60 minutes", "Durée > 5 heures")))
C(Carte("v71-346-22", "346-02", "sante-publique", "Une fenêtre d’âge", "unique", 1,
    "Crises fébriles simples : à quelle tranche d’âge les attendre ?",
    ["6 mois à 5 ans"],
    ["Cerveau immature", "Pic vers 18 mois"],
    "Tranche d’âge",
    "En dehors de cet âge, on cherche une autre cause.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+6 mois à 5 ans", "0 à 3 mois", "6 à 12 ans", "10 à 15 ans")))
C(Carte("v71-346-23", "346-02", "signes", "Un bras qui ne suit pas", "unique", 2,
    "Après une crise fébrile, quel constat impose d’explorer ?",
    ["Déficit focal"],
    ["Paralysie de Todd", "Imagerie discutée"],
    "Constat",
    "Une encéphalite herpétique doit être évoquée.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Déficit focal", "Sommeil de dix minutes", "Pleurs", "Soif")))
C(Carte("v71-346-24", "346-02", "prises-en-charge", "Trop petit pour être rassuré", "unique", 1,
    "Fièvre et convulsion à 4 mois : quel examen ne pas différer ?",
    ["Ponction lombaire"],
    ["Méningite à éliminer", "Glycorachie"],
    "Examen",
    "La raideur de nuque manque souvent à cet âge.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Ponction lombaire", "Électroencéphalogramme", "Échographie abdominale", "Radiographie du crâne")))
C(Carte("v71-346-25", "346-02", "signes", "Le moment critique", "unique", 1,
    "Crise fébrile : quand survient-elle par rapport au début de la fièvre ?",
    ["Premières 24 heures"],
    ["Montée thermique rapide", "Parfois inaugurale"],
    "Moment",
    "Les antipyrétiques n’empêchent pas la crise.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Premières 24 heures", "Cinquième jour", "Convalescence", "Deuxième semaine")))
C(Carte("v71-346-26", "346-06", "imagerie", "Une crise à la crèche", "unique", 7,
    "Convulsion hyperthermique simple à deux ans : quel examen complémentaire ?",
    ["Aucun"],
    ["Crise de trois minutes", "Examen normal"],
    "Bilan",
    "On explique la conduite à tenir en cas de récidive.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Aucun", "Électroencéphalogramme", "IRM cérébrale", "Ponction lombaire")))
C(Carte("v71-346-27", "346-06", "seuils", "Un signe méningé qui manque", "unique", 7,
    "Fièvre et convulsion du tout-petit : avant quel âge ponctionner facilement ?",
    ["6 mois"],
    ["Nuque souple trompeuse", "Fontanelle"],
    "Âge",
    "Un état de mal ou un déficit y conduisent à tout âge.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+6 mois", "3 ans", "5 ans", "10 ans")))
C(Carte("v71-346-28", "346-06", "prises-en-charge", "Des taches et un tremblement", "unique", 7,
    "Taches violacées chez un enfant qui vient de convulser : quel geste d’abord ?",
    ["Injecter la ceftriaxone"],
    ["Remplissage", "Verre transparent"],
    "Geste",
    "La ponction attend que l’état circulatoire soit stable.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Injecter la ceftriaxone", "Doser la procalcitonine", "Donner un antipyrétique", "Enregistrer un EEG")))
C(Carte("v71-346-29", "346-06", "imagerie", "Un bras qui ne bouge plus", "unique", 7,
    "Bras inerte deux heures après une crise fébrile : quel préalable à la ponction ?",
    ["Imagerie cérébrale"],
    ["Engagement", "Herpès"],
    "Préalable",
    "On débute aciclovir et antibiotique sans attendre.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 346", "https://www.sfpediatrie.com"), saisie=unique("+Imagerie cérébrale", "EEG de sommeil", "Électromyogramme", "Échographie de la hanche")))
