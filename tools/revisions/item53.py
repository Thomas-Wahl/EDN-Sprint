"""Item 53 · Retard de croissance staturopondérale."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com")
SFEDP = ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org")
HASC = ("HAS · PNDS syndrome de Turner (2021) et maladie cœliaque", "https://www.has-sante.fr")

LOT = Lot(items=[53], theme={53: "ped"}, icone={53: "growth"}, etiquette={53: "Retard de croissance"})
C = LOT.cartes.append

C(Carte("rcsp-vitesse", "53-01", "seuils", "Vitesse de croissance normale", "match", 1,
    "Associe chaque période à la croissance staturale normale.",
    ["1re année : 25 cm ; 2e année : 10-12 cm ; de 4 ans à la puberté : 5-6 cm/an"],
    ["25 cm", "Pic pubertaire"],
    "Croissance normale",
    "Taille de naissance environ 50 cm ; gain d’environ 25 cm la première année, 10 à 12 cm la deuxième, environ 7 à 8 cm la troisième, puis 5 à 6 cm par an jusqu’à la puberté. Pic pubertaire : environ 8 cm par an chez la fille (vers 12 ans) et 10 cm par an chez le garçon (vers 14 ans). Le poids de naissance (environ 3,3 kg) double vers 5 mois et triple à 1 an. Les courbes de référence françaises AFPA-CRESS-Inserm (2018) servent au suivi.",
    SFEDP, saisie=appariement(("Première année", "Environ 25 cm"), ("Deuxième année", "10 à 12 cm"), ("De 4 ans à la puberté", "5 à 6 cm par an"), ("Pic pubertaire du garçon", "Environ 10 cm par an"))))
C(Carte("rcsp-cible", "53-01", "scores", "Taille cible génétique", "single", 2,
    "Taille cible d’une fille : père 180 cm, mère 166 cm ?",
    ["166,5 cm"],
    ["± 13 cm", "Couloir familial"],
    "Taille cible",
    "La taille cible génétique se calcule ainsi : (taille du père + taille de la mère + 13) / 2 pour un garçon, (taille du père + taille de la mère − 13) / 2 pour une fille, avec un intervalle d’environ ± 8,5 cm. Ici : (180 + 166 − 13) / 2 = 166,5 cm. Une taille qui s’écarte de plus de 2 DS de la taille cible doit être explorée, même si elle reste dans les normes de la population.",
    SFEDP, saisie=unique("+166,5 cm", "173 cm", "160 cm", "179,5 cm")))
C(Carte("rcsp-diag", "53-02", "signes", "Définition du retard de croissance", "multi", 1,
    "Quels critères définissent un retard de croissance staturale ?",
    ["Taille < −2 DS, ralentissement de la vitesse, écart à la taille cible"],
    ["Infléchissement", "Carnet de santé"],
    "Diagnostic",
    "Un retard statural est défini par une taille inférieure à −2 DS pour l’âge et le sexe, ou par un ralentissement de la vitesse de croissance (cassure de la courbe avec perte d’au moins 1 DS ou d’un couloir), ou par une taille nettement inférieure à la taille cible génétique (écart supérieur à 2 DS). La courbe, construite à partir du carnet de santé, est indispensable : un point isolé ne suffit pas. Une cassure, même si la taille reste dans les normes, est plus inquiétante qu’une petite taille régulière.",
    SFEDP, saisie=multiple("+Taille inférieure à −2 DS", "+Cassure de la courbe de taille", "+Taille très inférieure à la taille cible", "+Analyse de la courbe sur le carnet de santé", "Taille à −1 DS régulière depuis la naissance dans une famille de petite taille", "Taille stable au 50e percentile")))
C(Carte("rcsp-demarche", "53-02", "prises-en-charge", "Démarche devant un retard de croissance", "order", 2,
    "Classe la démarche devant un enfant de petite taille.",
    ["Courbes de taille et poids, comparer à la taille cible, examen clinique, examens orientés"],
    ["Poids et taille", "Âge osseux"],
    "Démarche",
    "La démarche commence par la reconstitution des courbes de taille, de poids et d’IMC, puis la comparaison avec la taille cible génétique et l’analyse de la chronologie (le poids a-t-il fléchi avant la taille ?). Interrogatoire (naissance, RCIU, alimentation, symptômes digestifs, maladie chronique, contexte psychosocial) et examen clinique (proportions, dysmorphie, puberté, signes de maladie chronique). Puis examens orientés : NFS, CRP, ionogramme, créatinine, ferritine, IgA anti-transglutaminase, TSH et T4 libre, IGF-1, caryotype chez la fille, âge osseux.",
    PED, saisie=ordre("Construire les courbes de taille, de poids et d’IMC", "Calculer la taille cible génétique", "Préciser la chronologie poids-taille", "Examen clinique complet", "Examens complémentaires orientés")))
C(Carte("rcsp-ponderal", "53-03", "etiologies", "Retard pondéral isolé ou antérieur", "multi", 2,
    "Retard pondéral précédant le retard statural : quelles causes évoquer ?",
    ["Carence d’apports, malabsorption, maladie chronique, négligence"],
    ["Malabsorption digestive", "IMC bas"],
    "Retard pondéral",
    "Quand le poids fléchit avant la taille (IMC bas), on évoque une carence d’apports (erreurs diététiques, négligence, troubles de l’oralité, anorexie mentale), une malabsorption (maladie cœliaque, mucoviscidose, maladie de Crohn) ou une maladie chronique (cardiopathie, insuffisance rénale, infection chronique). Bilan : NFS, CRP, ferritine, albumine, IgA anti-transglutaminase avec IgA totales, test de la sueur selon le contexte, calprotectine fécale, évaluation des apports et du contexte social.",
    HASC, saisie=multiple("+Maladie cœliaque", "+Mucoviscidose", "+Maladie de Crohn", "+Négligence", "Déficit en hormone de croissance isolé", "Hypothyroïdie isolée")))
C(Carte("rcsp-statural", "53-04", "etiologies", "Retard statural prédominant", "multi", 2,
    "Retard statural avec poids conservé : quelles causes rechercher ?",
    ["Déficit en GH, hypothyroïdie, Cushing, Turner, maladie osseuse constitutionnelle"],
    ["IMC normal ou élevé", "Caryotype"],
    "Retard statural prédominant",
    "Un retard statural avec poids conservé ou augmenté (IMC normal ou élevé) oriente vers une cause endocrinienne : déficit en hormone de croissance, hypothyroïdie, hypercorticisme (prise de poids avec arrêt de la croissance, très évocateur), pseudo-hypoparathyroïdie ; vers un syndrome de Turner (caryotype chez toute fille de petite taille inexpliquée), une maladie osseuse constitutionnelle (disproportion, déficit SHOX), un RCIU sans rattrapage, ou un retard constitutionnel de croissance et de puberté (vitesse normale, âge osseux retardé, antécédents familiaux).",
    SFEDP, saisie=multiple("+Déficit en hormone de croissance", "+Hypothyroïdie", "+Syndrome de Cushing", "+Syndrome de Turner", "Anorexie mentale", "Négligence alimentaire grave")))
C(Carte("rcsp-turner", "53-04", "biologie", "Fille de petite taille", "single", 1,
    "Retard statural isolé à −2,5 DS chez une fille : examen à ne pas oublier ?",
    ["Caryotype"],
    ["Turner", "Pas toujours de dysmorphie"],
    "Retard statural chez la fille",
    "Le syndrome de Turner (45,X ou mosaïque) peut se résumer à une petite taille, sans dysmorphie évidente ni retard pubertaire à cet âge : un caryotype est indiqué chez toute fille dont la petite taille n’est pas expliquée. Le diagnostic permet un traitement par hormone de croissance, le dépistage des atteintes cardiaques (coarctation, bicuspidie), rénales et auditives, et l’induction pubertaire.",
    HASC, saisie=unique("+Caryotype", "IRM hypophysaire", "Test de la sueur", "Échographie pelvienne")))
C(Carte("rcsp-age-osseux", "53-05", "imagerie", "Détermination de l’âge osseux", "single", 1,
    "Quel examen détermine l’âge osseux chez l’enfant ?",
    ["Radiographie de la main et du poignet gauches"],
    ["Greulich et Pyle", "Hémisquelette avant 2 ans"],
    "Âge osseux",
    "Après 2 ans, l’âge osseux se détermine sur une radiographie de face de la main et du poignet gauches, comparée à l’atlas de Greulich et Pyle. Avant 1 à 2 ans, on utilise une radiographie de l’hémisquelette gauche (méthode de Lefebvre et Koifman) ou du genou. Un âge osseux retardé (déficit en GH, hypothyroïdie, retard constitutionnel, carences) témoigne d’un potentiel de croissance résiduel ; un âge osseux avancé oriente vers une puberté précoce ou une obésité.",
    PED, saisie=unique("+Main et poignet gauches", "Radiographie du bassin de face", "IRM du genou", "Scanner du crâne sans injection")))
C(Carte("rcsp-age-osseux-interp", "53-05", "imagerie", "Interprétation de l’âge osseux", "sort", 2,
    "Âge osseux retardé ou avancé ?",
    ["Retardé : déficit en GH, hypothyroïdie, retard constitutionnel ; avancé : puberté précoce, obésité"],
    ["Potentiel de croissance", "Atlas"],
    "Interprétation",
    "Âge osseux retardé : déficit en hormone de croissance, hypothyroïdie, hypercorticisme, carences et maladies chroniques, retard constitutionnel de croissance et de puberté. Âge osseux avancé : puberté précoce, hyperandrogénie (hyperplasie congénitale des surrénales), obésité, hyperthyroïdie. Dans la petite taille familiale, l’âge osseux correspond à l’âge civil.",
    PED, saisie=tri("Âge osseux retardé", "Âge osseux avancé", a=["Hypothyroïdie", "Déficit en hormone de croissance", "Retard constitutionnel de croissance et de puberté"], b=["Puberté précoce centrale", "Hyperplasie congénitale des surrénales", "Obésité"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "rcsp-vitesse": "edn-053-01-v58",
    "rcsp-diag": "lot-053-02",
    "rcsp-ponderal": "lot-053-03",
    "rcsp-statural": "lot-053-04",
    "rcsp-age-osseux": "lot-053-05"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("rcsp-v-cassure", "053-02", "etiologies", "Retard de croissance staturale", "single", 6,
    "Enfant, cassure de la courbe de taille, poids conservé : orientation ?",
    ["Cause endocrinienne"],
    ["Hormone de croissance", "Thyroïde", "Cortisol"],
    "Poids préservé",
    "Diagnostic d’un retard statural : taille < −2 DS, ralentissement de la vitesse de croissance, écart à la taille cible. Cassure staturale avec poids conservé (IMC qui augmente) : cause endocrinienne (déficit en GH, hypothyroïdie, hypercorticisme). Retard pondéral d’abord : cause nutritionnelle ou digestive.",
    PED, saisie=unique("+Cause endocrinienne", "Carence d’apports", "Maladie cœliaque", "Petite taille familiale")))
C(Carte("rcsp-v-vit", "053-01", "seuils", "Croissance normale de l’enfant", "truefalse", 6,
    "Croissance staturale normale de l’enfant : vrai ou faux ?",
    ["25 cm puis 5-6 cm par an"],
    ["Nourrisson", "Enfance", "Parents"],
    "Vitesses",
    "Croissance normale : environ 25 cm la première année, 10-12 cm la deuxième, puis 5-6 cm par an de 4 ans à la puberté, avec pic pubertaire. Taille cible : moyenne des tailles parentales ± 6,5 cm selon le sexe.",
    SFEDP, saisie=vrai_faux("V L’enfant grandit d’environ 25 cm la première année | L’enfant grandit d’environ 10 cm la première année",
                            "V De 4 ans à la puberté, il grandit de 5-6 cm par an | De 4 ans à la puberté, il grandit de 12 cm par an",
                            "F La taille cible ne dépend pas des parents | La taille cible dépend de la taille des parents")))
C(Carte("rcsp-v-pond", "053-03", "etiologies", "Retard pondéral", "single", 6,
    "Retard pondéral puis statural, diarrhée chronique, ballonnement. Évoquer ?",
    ["Maladie cœliaque"],
    ["Gluten", "Anticorps", "Malabsorption"],
    "Digestif",
    "Retard pondéral isolé ou précédant le retard statural : carence d’apports (négligence, troubles alimentaires), malabsorption (maladie cœliaque, mucoviscidose, MICI), maladie chronique (cardiaque, rénale, respiratoire), causes psychosociales.",
    HASC, saisie=unique("+Maladie cœliaque", "Déficit en hormone de croissance", "Hypothyroïdie", "Syndrome de Turner")))
C(Carte("rcsp-w-diag1", "053-02", "seuils", "Retard de croissance", "single", 6,
    "Petite taille : seuil en déviations standard ?",
    ["< −2 DS"],
    ["Courbe", "Âge et sexe", "Taille"],
    "Seuil",
    "Retard statural : taille < −2 DS pour l’âge et le sexe, ou ralentissement de la vitesse de croissance (cassure, perte ≥ 1 DS), ou taille nettement inférieure à la taille cible parentale.",
    SFEDP, saisie=unique("+< −2 DS", "< −0,5 DS", "< −5 DS", "< 50e percentile")))
C(Carte("rcsp-w-diag2", "053-02", "signes", "Retard de croissance", "single", 6,
    "Retard statural, poids infléchi avant la taille : orientation ?",
    ["Cause nutritionnelle ou digestive"],
    ["Malabsorption", "Cœliaque", "Apports"],
    "Profil de courbe",
    "Retard statural avec poids conservé (IMC qui augmente) : cause endocrinienne (hypothyroïdie, déficit en GH, hypercorticisme). Retard pondéral précédant le statural : cause nutritionnelle ou digestive (maladie cœliaque, MICI), maladie chronique, carence affective.",
    PED, saisie=unique("+Cause nutritionnelle ou digestive", "Déficit en GH", "Hypothyroïdie", "Petite taille constitutionnelle familiale")))
C(Carte("rcsp-w-diag3", "053-02", "biologie", "Retard de croissance", "single", 6,
    "Fille de petite taille inexpliquée : examen génétique à faire ?",
    ["Caryotype"],
    ["Turner", "45,X", "Fille"],
    "Cause chromosomique",
    "Toute petite taille inexpliquée chez une fille impose un caryotype (syndrome de Turner, parfois sans dysmorphie). Bilan de première intention : NFS, ionogramme, créatinine, bilan hépatique, anticorps anti-transglutaminase et IgA, TSH, T4, IGF-1, âge osseux.",
    HASC, saisie=unique("+Caryotype", "Séquençage BRCA", "Test de la sueur", "Recherche de mutation JAK2")))
C(Carte("rcsp-w-norm", "053-01", "seuils", "Croissance normale", "single", 6,
    "Vitesse de croissance normale entre 4 ans et la puberté ?",
    ["≈ 5 à 6 cm/an"],
    ["Prépubertaire", "Régulière", "Couloir"],
    "Vitesse normale",
    "Croissance normale : ≈ 25 cm la 1re année, 10-12 cm la 2e, puis ≈ 5-6 cm/an jusqu’à la puberté (pic pubertaire ≈ 8-10 cm/an). L’enfant suit son couloir de croissance ; la taille cible dépend de la taille des parents.",
    SFEDP, saisie=unique("+≈ 5 à 6 cm/an", "≈ 1 cm/an", "≈ 15 cm/an", "≈ 25 cm/an comme la première année")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("rcsp-x-dg1", "053-02", "signes", "Retard de croissance", "truefalse", 5,
    "Diagnostic d’un retard de croissance : vrai ou faux ?",
    ["Vrai"],
    ["Courbe", "Vitesse", "Mesure"],
    "Principes",
    "Le diagnostic repose sur la courbe : taille < −2 DS, ou ralentissement de la vitesse de croissance (cassure) même si la taille reste dans les normes, ou écart à la taille cible parentale. Un point isolé ne suffit pas.",
    PED, saisie=vrai_faux("V Une cassure compte même si la taille reste normale | Une cassure compte si la taille passe sous −2 DS",
                         "V Un point isolé ne suffit pas | Une mesure isolée suffit au diagnostic",
                         "V La taille cible parentale est prise en compte | La taille des parents n’a pas d’intérêt")))
C(Carte("rcsp-x-dg2", "053-02", "etiologies", "Retard de croissance", "sort", 5,
    "Range chaque cause selon la cinétique poids-taille habituelle.",
    ["Maladie cœliaque"],
    ["Poids d’abord", "Taille d’abord"],
    "Orientation",
    "Retard pondéral précédant le statural : cause nutritionnelle ou digestive (maladie cœliaque, MICI), maladie chronique, carence affective (contexte psychosocial). Retard statural avec poids conservé : cause endocrinienne (déficit en GH, hypothyroïdie, hypercorticisme) ou génétique (syndrome de Turner).",
    PED, saisie=tri("Poids infléchi d’abord", "Taille infléchie, poids conservé", a=("Maladie cœliaque", "Carence affective", "Maladie de Crohn"), b=("Déficit en hormone de croissance", "Hypothyroïdie", "Hypercorticisme"))))
C(Carte("rcsp-x-dg3", "053-02", "biologie", "Retard de croissance", "multi", 5,
    "Retard statural : examens de première intention ?",
    ["Anticorps anti-transglutaminase", "TSH et T4", "IGF-1", "Âge osseux"],
    ["Intestin", "Thyroïde", "GH", "Radiographie"],
    "Bilan",
    "Bilan de première intention d’un retard statural : NFS, CRP, ionogramme, créatinine, ferritine, anticorps anti-transglutaminase (avec IgA totales), TSH et T4, IGF-1, âge osseux ; caryotype chez la fille (syndrome de Turner).",
    HASC, saisie=multiple("+Anticorps anti-transglutaminase", "+TSH et T4", "+IGF-1", "+Âge osseux", "IRM cérébrale d’emblée", "Électromyogramme")))
C(Carte("rcsp-x-dg4", "053-02", "etiologies", "Retard de croissance", "single", 5,
    "Enfant au retard staturo-pondéral, contexte familial difficile, rattrapage en hospitalisation : cause ?",
    ["Carence affective"],
    ["Psychosocial", "Environnement", "Rattrapage"],
    "Cause psychosociale",
    "La carence affective (nanisme psychosocial) donne un retard staturo-pondéral avec rattrapage rapide lorsque l’enfant change de milieu ; le contexte psychosocial est à explorer devant tout retard pondéral précédant le statural.",
    PED, saisie=unique("+Carence affective", "Déficit en hormone de croissance", "Syndrome de Turner", "Hypothyroïdie congénitale")))
C(Carte("rcsp-x-dg5", "053-02", "etiologies", "Retard de croissance", "single", 5,
    "Fille, petite taille isolée inexpliquée, cubitus valgus : diagnostic à éliminer ?",
    ["Syndrome de Turner"],
    ["Caryotype", "Chromosome X", "Fille"],
    "Cause génétique",
    "Toute petite taille inexpliquée chez une fille impose un caryotype pour rechercher un syndrome de Turner (45,X ou mosaïque), même sans dysmorphie évidente.",
    PED, saisie=unique("+Syndrome de Turner", "Maladie cœliaque", "Hypothyroïdie", "Retard simple de croissance et de puberté")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("rcsp-z-vit", "053-04", "signes", "Vitesse de croissance", "single", 4,
    "Petite taille : élément le plus évocateur d’une cause organique ?",
    ["Cassure de la vitesse de croissance"],
    ["Courbe", "Infléchissement", "Carnet"],
    "Courbe",
    "Devant une petite taille, l’infléchissement (cassure) de la courbe staturale oriente vers une cause organique (endocrinienne surtout si le poids est conservé) ; une croissance régulière sur un couloir bas évoque une petite taille familiale ou constitutionnelle.",
    PED, saisie=unique("+Cassure de la vitesse de croissance", "Taille parentale basse avec courbe régulière", "Âge osseux discrètement retardé isolé", "Poids de naissance dans la moyenne")))
C(Carte("rcsp-z-cible", "053-04", "signes", "Taille cible", "single", 4,
    "Enfant à −2 DS sur un couloir régulier, parents petits : hypothèse ?",
    ["Taille conforme à la cible génétique"],
    ["Hérédité", "Couloir", "Parents"],
    "Concordance parentale",
    "La taille cible parentale (moyenne des tailles des parents ± 6,5 cm selon le sexe) se compare au couloir de l’enfant ; un couloir bas régulier, concordant avec la taille cible, évoque une petite taille familiale.",
    PED, saisie=unique("+Taille conforme à la cible génétique", "Déficit en hormone de croissance", "Hypothyroïdie acquise", "Maladie cœliaque fruste")))
C(Carte("rcsp-z-bilan", "053-04", "biologie", "Bilan du retard statural", "multi", 5,
    "Retard statural prédominant : bilan de première intention ?",
    ["Âge osseux", "TSH et T4 libre", "IGF-1", "Anticorps antitransglutaminase"],
    ["Main gauche", "Thyroïde", "Somatotrope", "Cœliaquie"],
    "Bilan initial",
    "Bilan de première intention d’un retard statural : radiographie de la main gauche (âge osseux), NFS, ionogramme, créatinine, TSH et T4 libre, IGF-1, anticorps anti-transglutaminase IgA (avec IgA totales), caryotype chez la fille ; tests de stimulation de la GH en second temps.",
    HASC, saisie=multiple("+Âge osseux", "+TSH et T4 libre", "+IGF-1", "+Anticorps antitransglutaminase", "IRM hypophysaire d’emblée", "Électromyogramme")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("rcsp-u-tc", "053-04", "seuils", "Taille cible parentale", "value", 5,
    "Taille cible : écart ajouté ou retiré à la moyenne parentale selon le sexe ?",
    ["6,5 cm"],
    ["Garçon", "Fille", "Moyenne des parents"],
    "Formule",
    "Taille cible = moyenne des tailles du père et de la mère, + 6,5 cm pour un garçon, − 6,5 cm pour une fille ; on la compare au couloir de l’enfant.",
    SFEDP, saisie=curseur("Écart (cm)", 6.5, 0.5, 15, 0.5, "cm")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("rcsp-q-pon1", "053-03", "biologie", "Maladie cœliaque : dépistage", "single", 5,
    "Suspicion de maladie cœliaque : dosage de dépistage ?",
    ["IgA anti-transglutaminase"],
    ["Sérologie", "IgA totales", "Gluten"],
    "Dépistage",
    "Quand le poids fléchit avant la taille, chercher une carence d’apports, une malabsorption (maladie cœliaque : IgA anti-transglutaminase avec IgA totales ; mucoviscidose : test de la sueur selon le contexte), une maladie chronique (MICI, cardiopathie, néphropathie), une négligence.",
    SFEDP, saisie=unique("+IgA anti-transglutaminase", "Anticorps antinucléaires", "Calprotectine", "IgE totales et spécifiques")))
C(Carte("rcsp-q-pon2", "053-03", "biologie", "Mucoviscidose", "single", 5,
    "Retard pondéral, infections respiratoires récidivantes, selles grasses : examen ?",
    ["Test de la sueur"],
    ["Chlore", "Sudoral", "CFTR"],
    "Examen",
    "Un retard pondéral avec stéatorrhée et infections respiratoires récidivantes fait évoquer une mucoviscidose : test de la sueur.",
    PED, saisie=unique("+Test de la sueur", "Échographie cardiaque", "Caryotype", "IRM hypophysaire")))
C(Carte("rcsp-q-pon3", "053-03", "signes", "Poids avant taille", "single", 4,
    "Cassure pondérale précédant la cassure staturale : orientation ?",
    ["Cause nutritionnelle ou digestive"],
    ["Courbe", "Apports", "Absorption"],
    "Orientation",
    "Une cassure pondérale qui précède la cassure staturale oriente vers une cause nutritionnelle, digestive ou une maladie chronique ; à l’inverse, un retard statural isolé avec poids conservé évoque une cause endocrinienne.",
    PED, saisie=unique("+Cause nutritionnelle ou digestive", "Déficit en hormone de croissance", "Petite taille familiale", "Hypothyroïdie acquise auto-immune de l’enfant")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("rcsp-g-cr1", "053-01", "seuils", "Taille cible : écart", "single", 5,
    "Écart à la taille cible imposant une exploration ?",
    ["Plus de 2 DS"],
    ["Courbes", "Parents"],
    "Croissance",
    "Croissance normale : ≈ 25 cm la 1re année, 10-12 cm la 2e, puis 5-6 cm/an jusqu’à la puberté ; courbes de référence françaises AFPA-CRESS-Inserm. Une taille qui s’écarte de plus de 2 DS de la taille cible, ou un infléchissement, doit être explorée.",
    PED, saisie=unique("+Plus de 2 DS", "Plus de 0,5 DS", "Plus de 5 DS", "Plus de 1 cm")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("rcsp-f-ao1", "053-05", "methodologie", "Âge osseux : référence", "single", 5,
    "Radiographie de main gauche : référence pour lire l’âge osseux ?",
    ["Atlas de Greulich et Pyle"],
    ["Comparaison", "Référentiel"],
    "Lecture",
    "Âge osseux : radiographie de la main et du poignet gauches de face, comparée à l’atlas de Greulich et Pyle ; un âge osseux retardé témoigne d’un potentiel de croissance résiduel (retard constitutionnel, déficit en GH, hypothyroïdie) ; normal dans la petite taille familiale.",
    PED, saisie=unique("+Atlas de Greulich et Pyle", "Courbes de Sempé", "Score de Tanner", "Indice de Risser")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("rcsp-c-sta1", "053-04", "biologie", "Bilan d’un retard statural", "multiple", 3,
    "Petite taille : examens biologiques initiaux ?",
    ["IgA anti-transglutaminase", "TSH et T4 libre", "IGF-1", "Caryotype chez la fille"],
    ["Croissance", "Enfant"],
    "Bilan",
    "Bilan de première intention : NFS, ionogramme, créatinine, IgA anti-transglutaminase (et IgA totales), TSH et T4 libre, IGF-1, radiographie de la main (âge osseux), caryotype chez toute fille dont la petite taille n’est pas expliquée (Turner) ; tests de stimulation de la GH en second temps.",
    SFEDP, saisie=multiple("+IgA anti-transglutaminase", "+TSH et T4 libre", "+IGF-1", "+Caryotype chez la fille", "Tests de stimulation de GH", "IRM cérébrale")))
C(Carte("rcsp-c-sta2", "053-04", "maladies", "Fille de petite taille", "unique", 3,
    "Fille, petite taille inexpliquée sans dysmorphie : examen ?",
    ["Caryotype"],
    ["Turner", "Croissance"],
    "Réflexe",
    "Un caryotype est indiqué chez toute fille dont la petite taille n’est pas expliquée, même sans dysmorphie évidente ni retard pubertaire à cet âge (syndrome de Turner).",
    SFEDP, saisie=unique("+Caryotype", "Échographie pelvienne", "Dosage de cortisol", "Âge osseux isolé")))
C(Carte("rcsp-c-sta3", "053-04", "signes", "Cassure de la courbe staturale", "truefalse", 3,
    "Retard statural : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Courbe", "Organique"],
    "Orientation",
    "Une cassure de la courbe staturale oriente vers une cause organique ; un retard statural avec poids conservé évoque une cause endocrinienne ; les tests de stimulation de la GH viennent en second temps.",
    PED, saisie=vrai_faux("V Cassure staturale : cause organique | Cassure staturale : petite taille familiale", "V Poids conservé : piste endocrinienne | Poids conservé : piste digestive", "V Tests GH en second temps | Tests GH en première intention")))
C(Carte("rcsp-c-sta4", "053-04", "etiologies", "Causes endocriniennes de petite taille", "multiple", 3,
    "Retard statural à poids conservé : causes endocriniennes ?",
    ["Déficit en GH", "Hypothyroïdie", "Hypercorticisme"],
    ["Hormones", "Croissance"],
    "Étiologies",
    "Un retard statural avec poids conservé (ou surpoids) évoque une cause endocrinienne : déficit en hormone de croissance, hypothyroïdie, hypercorticisme (dont corticothérapie prolongée).",
    SFEDP, saisie=multiple("+Déficit en GH", "+Hypothyroïdie", "+Hypercorticisme", "Maladie cœliaque", "Mucoviscidose")))
C(Carte("rcsp-c-pon1", "053-03", "etiologies", "Retard pondéral précédant la taille", "multiple", 3,
    "Le poids fléchit avant la taille : causes à évoquer ?",
    ["Maladie cœliaque", "Mucoviscidose", "Apports insuffisants"],
    ["Courbe", "Nutrition"],
    "Étiologies",
    "Quand le poids fléchit avant la taille : apports insuffisants (erreurs diététiques, carence affective), malabsorption (maladie cœliaque, mucoviscidose si infections respiratoires récidivantes), maladie chronique (MICI, cardiopathie, néphropathie).",
    PED, saisie=multiple("+Maladie cœliaque", "+Mucoviscidose", "+Apports insuffisants", "Déficit en GH isolé", "Hypothyroïdie isolée")))
C(Carte("rcsp-c-pon2", "053-03", "maladies", "Infections respiratoires et cassure pondérale", "unique", 3,
    "Cassure pondérale et infections respiratoires récidivantes : diagnostic à évoquer ?",
    ["Mucoviscidose"],
    ["Malabsorption", "Bronches"],
    "Orientation",
    "Un retard pondéral avec infections respiratoires récidivantes fait évoquer une mucoviscidose (test de la sueur).",
    PED, saisie=unique("+Mucoviscidose", "Asthme allergique", "Reflux gastro-œsophagien", "Déficit en GH")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("rcsp-q2-ao1", "053-05", "imagerie", "Âge osseux", "match", 3,
    "Âge de l’enfant et radiographie de l’âge osseux : appariez.",
    ["Appariement"],
    ["Os", "Croissance"],
    "Méthode",
    "Avant 1 à 2 ans : radiographie du genou et du pied (Lefebvre / Sénécal). Après 2 ans : main et poignet gauches de face (Greulich et Pyle). Âge osseux normal dans la petite taille familiale ; retardé dans les maladies chroniques, carences, déficits hormonaux ; avancé dans la puberté précoce.",
    PED, saisie=appariement(("Avant 2 ans", "Genou et pied"), ("Après 2 ans", "Main et poignet gauches"), ("Puberté précoce", "Âge osseux avancé"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("rcsp-z2-tc1", "053-01", "seuils", "Taille cible", "unique", 2,
    "Taille cible d’un garçon : formule ?",
    ["(Père + mère + 13) / 2"],
    ["Croissance", "Parents"],
    "Formule",
    "Taille cible : (taille du père + taille de la mère + 13) / 2 pour un garçon, (− 13) pour une fille. Taille de naissance environ 50 cm ; +25 cm la 1re année, 10-12 cm la 2e, environ 7 à 8 cm la 3e puis 5-6 cm/an ; poids doublé vers 5 mois. Courbes de référence AFPA-CRESS-Inserm.",
    PED, saisie=unique("+(Père + mère + 13) / 2", "(Père + mère − 13) / 2", "Père + mère / 2", "(Père + mère) × 1,1")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("rcsp-b3-sta1", "053-03", "etiologies", "Retard statural isolé : causes endocriniennes", "unique", 2,
    "Retard statural avec poids conservé : orientation ?",
    ["Cause endocrinienne"],
    ["Croissance", "Courbe"],
    "Orientation",
    "Quand le poids fléchit avant la taille : cause nutritionnelle ou digestive (carence d’apport, erreurs diététiques, troubles de l’oralité, maladie cœliaque, mucoviscidose, MICI). Un retard statural isolé avec poids conservé évoque une cause endocrinienne (hypothyroïdie, déficit en GH, hypercorticisme).",
    PED, saisie=unique("+Cause endocrinienne", "Carence d’apport", "Maladie cœliaque", "Mucoviscidose à révélation tardive")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("rcsp-f3-cour1", "053-01", "methodologie", "Courbe de croissance : canal", "unique", 2,
    "Croissance normale : changement de couloir acceptable ?",
    ["Aucun franchissement de plus d’une DS"],
    ["Enfant", "Taille"],
    "Couloir",
    "Croissance normale : 25 cm la 1re année, 10-12 cm la 2e, puis 5-6 cm/an jusqu’à la puberté ; l’enfant suit un couloir sur la courbe (en DS) ; une cassure (franchissement de plus d’un couloir, soit > 1 DS) ou un écart > 2 DS à la taille cible imposent une exploration ; taille cible = (père + mère ± 13)/2.",
    PED, saisie=unique("+Aucun franchissement de plus d’une DS", "Franchissement de deux DS", "Perte de 3 DS en un an", "Changement de couloir à chaque visite")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("rcsp-g3-pond1", "053-03", "biologie", "Retard pondéral : bilan de première intention", "multiple", 2,
    "Retard pondéral isolé de l’enfant : examens de première intention ?",
    ["IgA anti-transglutaminase", "IgA totales", "NFS et ferritine"],
    ["Croissance", "Enfant"],
    "Bilan",
    "Retard pondéral : enquête alimentaire et courbes d’abord ; bilan orienté : NFS, ferritine, albumine, CRP, IgA anti-transglutaminase avec IgA totales, ionogramme et créatinine, ECBU (infection urinaire chronique), test de la sueur selon contexte.",
    PED, saisie=multiple("+IgA anti-transglutaminase", "+IgA totales", "+NFS et ferritine", "IRM hypophysaire", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("rcsp-l3-pon1", "053-03", "etiologies", "Retard pondéral", "truefalse", 2,
    "Retard pondéral de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poids", "Courbe"],
    "Pondéral",
    "Une cassure pondérale qui précède la cassure staturale oriente vers une cause nutritionnelle : apports insuffisants (erreurs diététiques, troubles de l’oralité, négligence) ou pertes (malabsorption : maladie cœliaque, mucoviscidose ; infection urinaire chronique, maladie chronique) ; un retard statural isolé avec poids conservé évoque une cause endocrinienne.",
    PED, saisie=vrai_faux("V Poids fléchissant avant la taille : cause nutritionnelle | Poids fléchissant avant la taille : cause endocrinienne", "V Infection urinaire chronique | Énurésie primaire", "F Retard statural isolé à poids conservé : cause nutritionnelle | Retard statural isolé à poids conservé : cause endocrinienne")))
C(Carte("rcsp-l3-cro1", "053-01", "seuils", "Croissance normale", "match", 2,
    "Associer chaque repère de croissance normale à sa valeur",
    ["Appariement"],
    ["Enfant", "Taille"],
    "Repères",
    "Croissance normale : taille de naissance environ 50 cm, environ 25 cm la 1re année, 10 cm la 2e, environ 7 à 8 cm la 3e, puis 5-6 cm/an jusqu’à la puberté ; poids doublé vers 5 mois, triplé à 1 an ; taille cible garçon = (taille du père + taille de la mère + 13) / 2, avec un intervalle d’environ ± 8,5 cm ; courbes de référence françaises AFPA-CRESS-Inserm ; une cassure est anormale même si elle reste dans les normes de la population.",
    PED, saisie=appariement(("Taille de naissance", "≈ 50 cm"), ("Gain la 1re année", "≈ 25 cm"), ("Poids doublé", "Vers 5 mois"), ("Taille cible", "± 8,5 cm"))))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-053-01", "053-01", "mecanismes", "Croissance", "unique", 4,
    "Hormone qui domine la croissance de 3 ans à la puberté ?",
    ["GH"],
    ["Relayée par l’IGF-1", "Carrefour enfance"],
    "Biologie",
    "Avant 3 ans : nutrition ; de 3 ans à la puberté : GH et hormones thyroïdiennes ; puis stéroïdes sexuels.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+GH", "Testostérone", "Insuline", "Aldostérone")))
C(Carte("v70-053-02", "053-01", "mecanismes", "Croissance", "unique", 4,
    "Facteur principal de la croissance pendant la première année ?",
    ["Nutrition"],
    ["Insuline et IGF", "Prise de poids"],
    "Mécanisme",
    "La croissance de la première année dépend surtout des apports nutritionnels.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Nutrition", "Stéroïdes sexuels", "Hormone de croissance seule", "Activité physique")))
C(Carte("v70-053-03", "053-01", "signes", "Croissance", "unique", 4,
    "Périmètre crânien moyen à la naissance ?",
    ["35 cm"],
    ["Terme normal", "Taille/2 + 10"],
    "Seuil",
    "Le périmètre crânien est de 35 cm à la naissance, 47 cm à 1 an.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+35 cm", "25 cm", "42 cm", "47 cm")))
C(Carte("v70-053-04", "053-01", "signes", "Croissance", "unique", 4,
    "Poids de naissance triplé : à quel âge ?",
    ["1 an"],
    ["Doublé vers 5 mois", "Environ 10 kg"],
    "Repère",
    "Le poids double vers 5 mois, triple à 1 an, quadruple vers 2 ans.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+1 an", "5 mois", "2 ans", "3 ans")))
C(Carte("v70-053-05", "053-02", "etiologies", "Retard de croissance", "unique", 5,
    "Petite taille avec frein de croissance et prise de poids : hormone en excès ?",
    ["Cortisol"],
    ["Obésité facio-tronculaire", "Retard statural"],
    "Biologie",
    "Taille cassée et poids qui monte : hypercorticisme, hypothyroïdie ou déficit en GH.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Cortisol", "GH", "T4", "Insuline")))
C(Carte("v70-053-06", "053-02", "biologie", "Retard de croissance", "unique", 5,
    "Petite taille et anti-transglutaminase positifs : maladie ?",
    ["Maladie cœliaque"],
    ["IgA totales", "Biopsie duodénale ou titre élevé"],
    "Biologie",
    "La maladie cœliaque peut se révéler par un retard statural isolé : anti-transglutaminase IgA avec dosage des IgA totales.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Maladie cœliaque", "Maladie de Crohn", "Mucoviscidose", "Déficit en GH")))
C(Carte("v70-053-07", "053-02", "imagerie", "Retard de croissance", "unique", 5,
    "Déficit en GH confirmé : quel examen d’imagerie systématique ?",
    ["IRM hypophysaire"],
    ["Craniopharyngiome", "Interruption de tige"],
    "Exploration",
    "Un déficit en GH impose une IRM à la recherche d’un craniopharyngiome ou d’une interruption de tige pituitaire.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+IRM hypophysaire", "Échographie rénale", "Scanner thoracique", "Scintigraphie thyroïdienne")))
C(Carte("v70-053-08", "053-05", "imagerie", "Âge osseux", "unique", 5,
    "Âge osseux très retardé, cassure de taille : quel dosage en premier ?",
    ["TSH et T4L"],
    ["Hypothyroïdie", "Constipation, frilosité"],
    "Biologie",
    "Un retard osseux net avec cassure oriente vers une hypothyroïdie ou un déficit en GH.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+TSH et T4L", "Ferritine", "CRP", "Vitamine D")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-053-09", "053-02", "signes", "Retard de croissance", "unique", 4,
    "Petite taille : comment calculer la taille cible d’un garçon ?",
    ["Moyenne des parents + 6,5 cm"],
    ["Tanner", "Fille : on retranche"],
    "Sémiologie",
    "Garçon : +6,5 ; fille : −6,5.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Moyenne des parents + 6,5 cm", "Moyenne des parents − 6,5 cm", "Taille du père seule", "Taille à 2 ans × 3")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-053-10", "053-01", "seuils", "Croissance normale", "unique", 3,
    "Taille de naissance doublée : à quel âge ?",
    ["4 ans"],
    ["Environ un mètre", "Croissance régulière"],
    "Repère",
    "50 cm à la naissance, 75 cm à 1 an, 1 mètre à 4 ans.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+4 ans", "1 an", "2 ans", "7 ans")))
C(Carte("v70-053-11", "053-02", "medicaments", "Retard de croissance", "unique", 6,
    "Né petit, sans rattrapage à 4 ans, -3 DS : quel traitement discuter ?",
    ["Hormone de croissance"],
    ["Autorisation spécifique", "Parents de taille normale"],
    "Repère",
    "L’indication existe à partir de 4 ans si la taille reste sous -2,5 DS.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Hormone de croissance", "Testostérone", "Lévothyroxine", "Régime hypercalorique")))
C(Carte("v70-053-12", "053-02", "maladies", "Retard de croissance", "unique", 5,
    "Petite taille, membres courts, tronc normal, front bombé : quel diagnostic ?",
    ["Achondroplasie"],
    ["Disproportion", "Mutation de FGFR3"],
    "Repère",
    "Petite taille disproportionnée : maladie osseuse constitutionnelle.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Achondroplasie", "Déficit en GH", "Hypothyroïdie", "Syndrome de Turner")))
C(Carte("v70-053-13", "053-05", "seuils", "Âge osseux", "unique", 7,
    "Sésamoïde du pouce visible chez une fille : quel âge osseux ?",
    ["11 ans"],
    ["Radiographie de main", "Début de la puberté"],
    "Repère",
    "Il apparaît à 11 ans d’âge osseux chez la fille et 13 ans chez le garçon.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+11 ans", "6 ans", "8 ans", "16 ans")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-053-14", "053-01", "seuils", "Croissance", "unique", 6,
    "Croissance : quel est le gain de taille pendant la première année ?",
    ["25 cm"],
    ["De 50 à 75 cm", "Nutrition"],
    "Seuil",
    "Deuxième année : environ 12 cm.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+25 cm", "5 cm", "12 cm", "45 cm")))
C(Carte("v70-053-15", "053-05", "imagerie", "Âge osseux", "unique", 6,
    "Fille de 6 ans, âge osseux de 9 ans : quelle cause ?",
    ["Puberté précoce"],
    ["Croissance accélérée", "Petite taille finale"],
    "Imagerie",
    "L’hypothyroïdie et le déficit en GH le retardent.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Puberté précoce", "Hypothyroïdie", "Corticothérapie", "Maladie cœliaque")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-053-16", "053-02", "imagerie", "Retard de croissance", "unique", 7,
    "Enfant de petite taille : quel cliché mesure la maturation osseuse ?",
    ["Main et poignet gauches"],
    ["Atlas de Greulich et Pyle", "Âge osseux"],
    "Imagerie",
    "Retard harmonieux : retard simple de croissance.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Main et poignet gauches", "Bassin de face", "Crâne de profil", "Genou droit")))
C(Carte("v70-053-17", "053-02", "etiologies", "Retard de croissance", "unique", 7,
    "Petite taille, puberté tardive du père, vitesse normale : quelle cause ?",
    ["Retard simple de croissance"],
    ["Maturation osseuse tardive", "Taille finale normale"],
    "Étiologie",
    "Rattrapage à la puberté.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Retard simple de croissance", "Maladie cœliaque", "Hypothyroïdie", "Syndrome de Turner")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-053-18", "053-01", "imagerie", "Croissance", "unique", 7,
    "Âge osseux : quelle radiographie demander ?",
    ["Main et poignet gauches"],
    ["Atlas de Greulich et Pyle", "Une seule incidence"],
    "Imagerie",
    "Comparé à l’âge civil.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Main et poignet gauches", "Genou droit", "Rachis entier", "Crâne")))
C(Carte("v70-053-19", "053-01", "mecanismes", "Croissance", "unique", 7,
    "Quelle hormone soude les cartilages de conjugaison ?",
    ["Œstradiol"],
    ["Chez le garçon aussi, par aromatisation", "Fin de puberté"],
    "Biologie",
    "Déficit en aromatase : grande taille.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Œstradiol", "GH", "Cortisol", "Prolactine")))
C(Carte("v70-053-20", "053-02", "signes", "Retard de croissance", "unique", 7,
    "Nanisme : quelle mesure distingue formes harmonieuse et dysharmonieuse ?",
    ["Taille assise"],
    ["Rapport tronc-membres", "Envergure"],
    "Sémiologie",
    "Radiographies du squelette si anomalie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Taille assise", "Périmètre abdominal", "Poids de naissance", "Tour de bras")))
C(Carte("v71-053-01", "053-02", "etiologies", "La courbe casse, l’enfant s’arrondit", "unique", 1,
    "Taille qui stagne, poids qui monte : quelle origine ?",
    ["Cause endocrinienne"],
    ["TSH, IGF-1, cortisol", "Âge osseux en retard"],
    "Orientation",
    "Hypothyroïdie, déficit en GH et hypercorticisme sont à chercher.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Cause endocrinienne", "Malabsorption intestinale", "Carence d’apport", "Mucoviscidose")))
C(Carte("v71-053-02", "053-02", "etiologies", "D’abord la balance", "unique", 1,
    "Poids qui stagne puis taille qui ralentit : quelle origine ?",
    ["Cause nutritionnelle ou digestive"],
    ["Maladie cœliaque", "Apports insuffisants"],
    "Orientation",
    "Anti-transglutaminase et test de la sueur font partie du bilan.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Cause nutritionnelle ou digestive", "Déficit hormonal hypophysaire", "Hypothyroïdie", "Achondroplasie")))
C(Carte("v71-053-03", "053-02", "etiologies", "Grandir à l’hôpital", "unique", 1,
    "Enfant qui grandit dès qu’il quitte sa maison : quelle cause ?",
    ["Carence affective"],
    ["Nanisme psychosocial", "Protection de l’enfance"],
    "Cause",
    "Le bilan social est indispensable.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Carence affective", "Déficit congénital en GH", "Allergie au lait", "Rachitisme")))
C(Carte("v71-053-04", "053-02", "maladies", "Une coarctation et un cou large", "unique", 2,
    "Fille avec coarctation de l’aorte et petite taille : quel syndrome ?",
    ["Syndrome de Turner"],
    ["Lymphœdème néonatal", "FSH élevée"],
    "Syndrome",
    "L’hormone de croissance améliore la taille finale.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Syndrome de Turner", "Syndrome de Noonan", "Syndrome de Silver-Russell", "Syndrome de Down")))
C(Carte("v71-053-05", "053-02", "biologie", "Rond et trapu", "unique", 2,
    "Obésité de l’enfant avec cassure staturale : quelle hormone mesurer sur 24 heures ?",
    ["Cortisol"],
    ["Vergetures", "Corticoïdes cachés"],
    "Hormone",
    "Une obésité commune, elle, accélère la croissance.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Cortisol", "Ghréline", "Insuline", "Testostérone")))
C(Carte("v71-053-06", "053-02", "maladies", "Pâtes, pain et taille", "unique", 1,
    "Retard de croissance et anémie ferriprive résistante : quelle maladie digestive ?",
    ["Maladie cœliaque"],
    ["Gluten", "Biopsie ou anticorps très élevés"],
    "Maladie",
    "Le régime sans gluten relance la croissance.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Maladie cœliaque", "Reflux gastro-œsophagien", "Maladie de Hirschsprung", "Giardiose")))
C(Carte("v71-053-07", "053-02", "imagerie", "Regarder la glande", "unique", 1,
    "Déficit en hormone de croissance prouvé : que rechercher par quelle imagerie ?",
    ["IRM hypophysaire"],
    ["Craniopharyngiome", "Interruption de tige"],
    "Imagerie",
    "Une tumeur doit être écartée avant de traiter.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+IRM hypophysaire", "Scanner des surrénales", "Radiographie du crâne", "Échographie du cou")))
C(Carte("v71-053-08", "053-02", "medicaments", "Une piqûre chaque soir", "unique", 1,
    "Déficit somatotrope de l’enfant : quel traitement substitutif ?",
    ["Hormone de croissance"],
    ["Injection quotidienne", "Suivi de l’IGF-1"],
    "Traitement",
    "Le traitement s’arrête en fin de croissance.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Hormone de croissance", "Œstrogènes à faible dose", "Testostérone retard", "Corticoïdes")))
C(Carte("v71-053-09", "053-02", "maladies", "Membres courts, tête grande", "unique", 1,
    "Mutation FGFR3, membres courts, grosse tête : quel diagnostic ?",
    ["Achondroplasie"],
    ["Taille assise conservée", "Canal rachidien étroit"],
    "Diagnostic",
    "L’intelligence est normale.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Achondroplasie", "Ostéogenèse imparfaite", "Rachitisme carentiel", "Hypothyroïdie")))
C(Carte("v71-053-10", "053-02", "imagerie", "Le cliché de la maturation", "unique", 1,
    "Âge osseux selon Greulich et Pyle : que radiographie-t-on ?",
    ["Main et poignet gauches"],
    ["Atlas de référence", "Points d’ossification"],
    "Région",
    "L’atlas donne une précision d’environ six mois à un an.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Main et poignet gauches", "Genou et cheville droits", "Crâne de profil", "Bassin de face")))
C(Carte("v71-053-11", "053-02", "maladies", "Pousser plus tard que les copains", "unique", 2,
    "Âge osseux égal à l’âge statural, vitesse normale : quel diagnostic ?",
    ["Retard simple de croissance"],
    ["Père pubère à 16 ans", "Rattrapage spontané"],
    "Diagnostic",
    "La taille finale rejoint la taille cible.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Retard simple de croissance", "Déficit complet en GH", "Puberté précoce", "Turner en mosaïque")))
C(Carte("v71-053-12", "053-02", "signes", "Mesurer assis", "unique", 2,
    "Quelle mesure révèle un tronc normal et des membres courts ?",
    ["Taille assise"],
    ["Rapport avec la stature", "Chondrodysplasie"],
    "Mesure",
    "Un rapport élevé signe des membres courts.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Taille assise", "Périmètre crânien", "Tour de taille", "Envergure seule")))
C(Carte("v71-053-13", "053-02", "biologie", "Quarante-six chromosomes ou pas", "unique", 1,
    "Quel examen affirme un syndrome de Turner ?",
    ["Caryotype"],
    ["45,X", "Mosaïque"],
    "Examen",
    "Un hygroma ou une coarctation peuvent aussi le faire demander.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Caryotype", "Échographie des ovaires", "Dosage de FSH", "Âge osseux")))
C(Carte("v71-053-14", "053-02", "seuils", "Où commence la petite taille", "unique", 1,
    "Sur les courbes de croissance, sous quel seuil parler de petite taille ?",
    ["< −2 DS"],
    ["Troisième percentile environ", "Comparaison à la taille cible"],
    "Seuil",
    "Une cassure de la courbe compte autant que le seuil.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+< −2 DS", "< −1 DS", "< −3 DS", "< −4 DS")))
C(Carte("v71-053-15", "053-05", "imagerie", "Comparer à un album", "unique", 2,
    "Radiographie de la main d’un enfant petit : à quel recueil d’images la comparer ?",
    ["Atlas de Greulich et Pyle"],
    ["Main et poignet gauches", "Points d’ossification"],
    "Référence",
    "On compare les points d’ossification.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+Atlas de Greulich et Pyle", "Courbes de l’OMS", "Échelle de Tanner", "Atlas de Netter")))
C(Carte("v71-053-16", "053-05", "biologie", "La thyroïde freine l’os", "unique", 2,
    "Fille qui ne grandit plus, âge osseux très retardé, constipation : quel bilan hormonal d’abord ?",
    ["TSH et T4L"],
    ["Hypothyroïdie acquise", "Prise de poids associée"],
    "Dosage",
    "Une hypothyroïdie acquise freine la croissance.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+TSH et T4L", "FSH et LH", "Cortisol et ACTH", "Prolactine et hCG")))
C(Carte("v71-053-17", "053-05", "imagerie", "Un grain d’os près du pouce", "unique", 3,
    "Petit os rond apparu près du pouce, chez une fille : quel âge osseux ?",
    ["11 ans"],
    ["Treize ans chez le garçon", "Début de la puberté"],
    "Âge osseux",
    "Chez le garçon, c’est 13 ans.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 53", "https://www.sfpediatrie.com"), saisie=unique("+11 ans", "5 ans", "8 ans", "16 ans")))
C(Carte("v71-053-18", "053-01", "seuils", "Vitesse de croisière", "unique", 1,
    "Enfant de 7 ans : combien de centimètres gagne-t-il par an s’il va bien ?",
    ["≈ 5 à 6 cm/an"],
    ["Entre 4 ans et la puberté", "Ralentit juste avant"],
    "Vitesse",
    "Elle ralentit juste avant la puberté.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+≈ 5 à 6 cm/an", "≈ 1 à 2 cm/an", "≈ 10 à 12 cm/an", "≈ 20 cm/an")))
C(Carte("v71-053-19", "053-01", "seuils", "Loin des parents", "unique", 2,
    "Enfant trop petit pour sa famille : quel écart à la taille cible explorer ?",
    ["Plus de 2 DS"],
    ["Même sans être sous la courbe", "Âge osseux"],
    "Écart",
    "On explore même si la taille reste dans les normes.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Plus de 2 DS", "Plus de 0,2 DS", "Plus de 0,5 DS", "Plus de 6 DS")))
C(Carte("v71-053-20", "053-01", "mecanismes", "Bien nourri, bien grandi", "unique", 2,
    "Bébé de 6 mois : qu’est-ce qui commande surtout ses centimètres gagnés ?",
    ["Nutrition"],
    ["Avant le relais hormonal", "Fonction placentaire auparavant"],
    "Facteur",
    "L’hormone de croissance prend ensuite le relais.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Nutrition", "Hormones sexuelles", "Hormone de croissance", "Exercice physique")))
C(Carte("v71-053-21", "053-01", "seuils", "Le tour de tête du premier jour", "unique", 1,
    "Nouveau-né à terme : quel périmètre crânien mesure-t-on en moyenne ?",
    ["35 cm"],
    ["Demi-taille plus dix", "Mesure répétée chaque mois"],
    "Valeur",
    "On le mesure à chaque consultation.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+35 cm", "25 cm", "30 cm", "42 cm")))
C(Carte("v71-053-22", "053-01", "seuils", "Trois fois son poids", "unique", 1,
    "Bébé de 3,3 kg à la naissance : à quel âge pèse-t-il environ 10 kg ?",
    ["1 an"],
    ["Doublé vers 5 mois", "Ralentissement ensuite"],
    "Âge",
    "Il a doublé vers 5 mois.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+1 an", "3 mois", "6 mois", "3 ans")))
C(Carte("v71-053-23", "053-01", "seuils", "Un couloir à respecter", "unique", 2,
    "Courbe de taille d’un enfant : quelle déviation reste acceptable ?",
    ["Aucun franchissement de plus d’une DS"],
    ["Croissance régulière", "Croiser taille et poids"],
    "Règle",
    "La croissance suit un couloir régulier.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Aucun franchissement de plus d’une DS", "Perte d’une DS par an", "Changement de trois couloirs", "Perte de 2 DS à 5 ans")))
C(Carte("v71-053-24", "053-01", "seuils", "Deux fois sa taille", "unique", 2,
    "Né à 50 cm, il mesure aujourd’hui un mètre : quel âge a-t-il environ ?",
    ["4 ans"],
    ["Entrée en maternelle", "Puis 5 à 6 cm par an"],
    "Âge",
    "Il gagne ensuite 5 à 6 cm par an.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+4 ans", "1 an", "2 ans", "8 ans")))
C(Carte("v71-053-25", "053-01", "seuils", "La moitié d’une naissance", "unique", 2,
    "De la naissance au premier anniversaire : combien de centimètres un bébé gagne-t-il ?",
    ["25 cm"],
    ["De 50 à 75 cm", "La vitesse la plus forte"],
    "Gain",
    "C’est la vitesse la plus forte de la vie extra-utérine.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+25 cm", "5 cm", "12 cm", "45 cm")))
C(Carte("v71-053-26", "053-01", "imagerie", "Une main qui dit l’âge", "unique", 1,
    "Enfant trop petit : quelle radiographie renseigne sur sa maturation ?",
    ["Main et poignet gauches"],
    ["Atlas de Greulich et Pyle", "Points d’ossification"],
    "Cliché",
    "On compare à l’atlas de Greulich et Pyle.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Main et poignet gauches", "Bassin de face", "Crâne de profil", "Pied droit")))
C(Carte("v71-053-27", "053-01", "mecanismes", "L’hormone qui ferme la croissance", "unique", 3,
    "Même chez le garçon, quelle hormone sexuelle ferme les cartilages de croissance ?",
    ["Œstradiol"],
    ["Aromatisation de la testostérone", "Déficit : grande taille"],
    "Hormone",
    "Elle provient chez lui de la testostérone.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Œstradiol", "Progestérone", "FSH", "Prolactine")))
C(Carte("v71-053-28", "053-04", "signes", "La courbe décroche", "unique", 1,
    "Enfant dont la taille change de couloir : que traduit cette anomalie ?",
    ["Cassure de la vitesse de croissance"],
    ["Tumeur ou maladie chronique à chercher", "Carnet de santé"],
    "Anomalie",
    "Elle impose de chercher une tumeur de la région hypophysaire.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Cassure de la vitesse de croissance", "Retard pubertaire simple", "Petite taille constitutionnelle", "Avance staturale")))
C(Carte("v71-053-29", "053-04", "seuils", "Père, mère, puis un ajustement", "unique", 2,
    "Tanner : combien ajouter pour un garçon à la taille moyenne des parents ?",
    ["6,5 cm"],
    ["À retrancher chez la fille", "Taille cible génétique"],
    "Ajustement",
    "Pour une fille, on retranche la même valeur.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+6,5 cm", "1,5 cm", "10 cm", "13 cm")))
C(Carte("v71-053-30", "053-04", "etiologies", "Tel père, tel fils", "unique", 1,
    "Enfant petit, vitesse régulière, âge osseux normal, parents petits : quelle cause ?",
    ["Petite taille familiale"],
    ["Taille cible basse", "Examen normal"],
    "Cause",
    "La surveillance suffit.",
    ("SFEDP · Courbes de croissance AFPA-CRESS-Inserm 2018 et démarche devant une petite taille", "https://www.sfedp.org"), saisie=unique("+Petite taille familiale", "Petite taille par déficit hormonal", "Petite taille syndromique", "Petite taille par malnutrition")))
