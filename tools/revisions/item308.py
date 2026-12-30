"""Item 308 · Tumeurs du pancréas."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

TNCD = ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd")
CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 308 Tumeurs du pancréas", "https://www.snfge.org")

LOT = Lot(items=[308], theme={308: "gastro"}, icone={308: "onco"}, etiquette={308: "Tumeurs du pancréas"})
C = LOT.cartes.append

C(Carte("tpan-types", "308-01", "maladies", "Types histologiques des tumeurs pancréatiques", "single", 1,
    "Type histologique le plus fréquent des tumeurs malignes du pancréas ?",
    ["Adénocarcinome canalaire"],
    ["Exocrine", "Neuroendocrine"],
    "Origine",
    "Deux grands types de tumeurs solides du pancréas : l’adénocarcinome canalaire, développé aux dépens du pancréas exocrine (plus de 90 % des cancers du pancréas), et les tumeurs neuroendocrines (environ 5 %), issues du pancréas endocrine, fonctionnelles (sécrétantes) ou non. À part, les tumeurs kystiques (TIPMP, cystadénomes séreux et mucineux).",
    CDU, saisie=unique("+Adénocarcinome canalaire", "Tumeur neuroendocrine", "Lymphome pancréatique", "Cystadénome séreux")))
C(Carte("tpan-fdr", "308-02", "etiologies", "Facteurs de risque de l’adénocarcinome pancréatique", "multi", 1,
    "Facteurs de risque de l’adénocarcinome du pancréas ?",
    ["Tabac"],
    ["Antécédent pancréatique", "Génétique"],
    "Facteur modifiable principal",
    "L’adénocarcinome du pancréas est en forte augmentation (environ 15 000 cas par an en France), de très mauvais pronostic (survie à 5 ans inférieure à 10 %). Facteurs de risque : tabac (principal facteur modifiable), obésité, diabète de type 2, pancréatite chronique, TIPMP, prédispositions génétiques (BRCA2, syndrome de Lynch, mélanome familial CDKN2A, Peutz-Jeghers, pancréatite héréditaire). Tumeurs neuroendocrines : sporadiques le plus souvent, parfois NEM1 ou von Hippel-Lindau.",
    CDU, saisie=multiple("+Tabac", "+Pancréatite chronique", "+Mutation BRCA2", "+Obésité", "Infection à Helicobacter pylori", "Consommation de café")))
C(Carte("tpan-clinique", "308-03", "signes", "Signes cliniques des tumeurs pancréatiques", "sort", 2,
    "Tumeur de la tête ou du corps et de la queue du pancréas ?",
    ["Ictère cholestatique : tête"],
    ["Ictère nu", "Douleur solaire"],
    "Localisation",
    "Adénocarcinome de la tête : ictère cholestatique progressif sans fièvre ni douleur (ictère nu), prurit, grosse vésicule palpable (signe de Courvoisier-Terrier), amaigrissement. Corps et queue : douleur épigastrique solaire irradiant dans le dos, calmée par l’antéflexion, amaigrissement, découverte tardive. Signes communs : altération de l’état général, diabète récent ou déséquilibré, thrombose veineuse, pancréatite aiguë inexpliquée. Tumeurs neuroendocrines fonctionnelles : hypoglycémies (insulinome), ulcères multiples et diarrhée (gastrinome).",
    CDU, saisie=tri("Tête", "Corps et queue", a=["Ictère cholestatique", "Grosse vésicule palpable", "Prurit"], b=["Douleur solaire transfixiante", "Antéflexion antalgique", "Diagnostic tardif"])))
C(Carte("tpan-biologie", "308-04", "biologie", "Biologie devant une tumeur du pancréas", "truefalse", 2,
    "Vrai ou faux sur la biologie devant une tumeur du pancréas ?",
    ["CA 19-9 inutile au diagnostic"],
    ["CA 19-9", "Chromogranine A"],
    "Marqueurs",
    "Biologie de l’adénocarcinome : bilan hépatique (cholestase), glycémie, bilan nutritionnel (albumine), hémogramme, hémostase (avant geste), fonction rénale (avant injection). Le CA 19-9 n’a pas de valeur diagnostique (faux positifs en cas de cholestase, négatif chez les sujets Lewis négatifs) ; il est dosé au bilan initial pour le pronostic et le suivi. Tumeurs neuroendocrines : chromogranine A (non spécifique, faussée par les IPP) et dosages hormonaux orientés par la clinique (insuline et peptide C en hypoglycémie, gastrine).",
    TNCD, saisie=vrai_faux("V Le CA 19-9 sert au pronostic et au suivi | Le CA 19-9 sert au dépistage", "V Une cholestase peut élever le CA 19-9 | Une cholestase n’influence pas le CA 19-9", "F Un CA 19-9 normal élimine un cancer du pancréas | Un CA 19-9 normal n’élimine pas un cancer du pancréas", "F La chromogranine A est spécifique des tumeurs pancréatiques | La chromogranine A n’est pas spécifique des tumeurs pancréatiques")))
C(Carte("tpan-imagerie", "308-05", "imagerie", "Imagerie d’une tumeur du pancréas", "order", 2,
    "Ordonnez les examens devant une suspicion d’adénocarcinome pancréatique.",
    ["Scanner thoraco-abdomino-pelvien injecté d’abord"],
    ["Résécabilité", "Preuve histologique"],
    "Scanner",
    "Examen clé : scanner thoraco-abdomino-pelvien injecté en coupes fines (protocole pancréas), qui montre une masse hypodense, apprécie la résécabilité (rapports avec l’artère mésentérique supérieure, le tronc cœliaque, la veine porte et mésentérique) et recherche des métastases (foie, péritoine, poumons). Écho-endoscopie avec ponction : preuve histologique (obligatoire avant chimiothérapie, non indispensable avant une chirurgie d’emblée), petites lésions. IRM hépatique si doute sur des métastases. TEP au 18FDG non systématique ; TEP-DOTATOC pour les tumeurs neuroendocrines.",
    TNCD, saisie=ordre("Scanner thoraco-abdomino-pelvien injecté", "Discussion de la résécabilité", "Écho-endoscopie avec ponction", "Réunion de concertation pluridisciplinaire")))
C(Carte("tpan-kystes", "308-06", "maladies", "Tumeurs kystiques du pancréas", "truefalse", 3,
    "Vrai ou faux sur les tumeurs kystiques du pancréas ?",
    ["Découverte fortuite fréquente à l’imagerie"],
    ["Lésion mucineuse", "Cystadénome séreux"],
    "TIPMP",
    "Les lésions kystiques du pancréas sont fréquentes et souvent de découverte fortuite (prévalence augmentant avec l’âge, plus de 10 % des sujets âgés en IRM). Principales : TIPMP (tumeur intracanalaire papillaire et mucineuse, potentiel de dégénérescence, surtout pour l’atteinte du canal principal), cystadénome séreux (bénin, sans potentiel malin), cystadénome mucineux (femme, corps et queue, potentiel malin), pseudokyste (après pancréatite). Bilan par IRM et écho-endoscopie.",
    CDU, saisie=vrai_faux("V Elles sont souvent de découverte fortuite | Elles sont le plus souvent symptomatiques", "V Une TIPMP du canal principal peut dégénérer | Une TIPMP du canal principal ne dégénère pas", "F Le cystadénome séreux dégénère fréquemment | Le cystadénome séreux ne dégénère quasiment jamais", "F Toute lésion kystique doit être opérée | Une lésion kystique n’est pas toujours opérée")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tpan-clinique": "edn-308-03-v58",
    "tpan-types": "lot-308-01",
    "tpan-fdr": "lot-308-02",
    "tpan-biologie": "lot-308-04",
    "tpan-imagerie": "lot-308-05"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tpan-v-ict", "308-03", "signes", "Signes de l’adénocarcinome pancréatique", "single", 5,
    "Ictère sans douleur, prurit, grosse vésicule palpable : diagnostic ?",
    ["Cancer de la tête du pancréas"],
    ["Courvoisier", "Vésicule", "Cholestase"],
    "Obstacle distal",
    "Adénocarcinome de la tête du pancréas : ictère cholestatique progressif sans fièvre, prurit, grosse vésicule palpable (loi de Courvoisier-Terrier), AEG, diabète récent. Corps et queue : douleur épigastrique transfixiante, AEG, découverte tardive. Scanner TAP en première intention.",
    TNCD, saisie=unique("+Cancer de la tête du pancréas", "Lithiase de la voie biliaire principale", "Hépatite virale aiguë", "Cholécystite aiguë lithiasique")))
C(Carte("tpan-w-bio", "308-04", "biologie", "Biologie des tumeurs du pancréas", "single", 6,
    "Adénocarcinome pancréatique : marqueur tumoral utile au suivi ?",
    ["CA 19-9"],
    ["Marqueur sérique", "Pronostic", "Cholestase"],
    "Marqueur",
    "Tumeur du pancréas : bilan hépatique (cholestase), CA 19-9 (non diagnostique, faussement élevé si cholestase, utile au pronostic et au suivi), glycémie, bilan nutritionnel.",
    TNCD, saisie=unique("+CA 19-9", "PSA", "Alpha-fœtoprotéine", "Antigène carcino-embryonnaire")))
C(Carte("tpan-w-histo", "308-01", "maladies", "Types histologiques des tumeurs du pancréas", "single", 6,
    "Tumeurs du pancréas : deuxième grand type histologique après l’adénocarcinome ?",
    ["Tumeurs neuroendocrines"],
    ["Insulinome", "Gastrinome", "Endocrine"],
    "Origine cellulaire",
    "Deux grands types : adénocarcinome canalaire (≈ 90 % des tumeurs malignes) et tumeurs neuroendocrines (fonctionnelles : insulinome, gastrinome ; ou non fonctionnelles).",
    TNCD, saisie=unique("+Tumeurs neuroendocrines", "Lymphome pancréatique", "Sarcome", "Tumeurs stromales")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("tpan-s-cli1", "308-03", "signes", "Pancréatite révélatrice", "single", 6,
    "Pancréatite aiguë inexpliquée après 50 ans : cause à rechercher ?",
    ["Cancer du pancréas"],
    ["Imagerie", "Obstruction", "Canal"],
    "Circonstances",
    "Adénocarcinome du pancréas : ictère cholestatique (tête), douleurs épigastriques transfixiantes et altération de l’état général (corps et queue), diabète récent, pancréatite aiguë inexpliquée, thrombose ; scanner TAP en première intention ; tumeurs neuroendocrines fonctionnelles : syndromes hormonaux (insulinome, gastrinome).",
    TNCD, saisie=unique("+Cancer du pancréas", "Lithiase vésiculaire certaine", "Traumatisme du pancréas", "Alcoolisme chronique")))
C(Carte("tpan-s-cli2", "308-03", "maladies", "Adénome des cellules bêta", "single", 6,
    "Hypoglycémies à jeun avec insuline inadaptée élevée : tumeur ?",
    ["Adénome des cellules bêta"],
    ["Neuroendocrine", "Whipple", "Jeûne"],
    "Tumeur fonctionnelle",
    "Les tumeurs neuroendocrines pancréatiques fonctionnelles se révèlent par un syndrome hormonal : insulinome (hypoglycémies à jeun, triade de Whipple, insuline inadaptée), gastrinome (ulcères multiples, diarrhée).",
    TNCD, saisie=unique("+Adénome des cellules bêta", "Gastrinome", "Glucagonome", "VIPome")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("tpan-f-ty1", "308-01", "maladies", "Adénocarcinome pancréatique : origine", "single", 5,
    "Adénocarcinome du pancréas : tissu d’origine ?",
    ["Pancréas exocrine"],
    ["Canaux", "Acinus"],
    "Histologie",
    "Deux grands types de tumeurs solides du pancréas : adénocarcinome canalaire (plus de 90 % des cancers du pancréas, développé aux dépens du pancréas exocrine) et tumeurs neuroendocrines (pancréas endocrine, fonctionnelles ou non).",
    TNCD, saisie=unique("+Pancréas exocrine", "Îlots de Langerhans", "Cellules acineuses", "Stroma")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("tpan-d-bio1", "308-04", "biologie", "CA 19-9", "single", 4,
    "CA 19-9 : intérêt au bilan initial d’un adénocarcinome pancréatique ?",
    ["Pronostic et suivi"],
    ["Lewis", "Cholestase"],
    "Usage",
    "Biologie de l’adénocarcinome du pancréas : bilan hépatique (cholestase), glycémie, état nutritionnel ; CA 19-9 non diagnostique, il est dosé au bilan initial pour le pronostic et le suivi : faussement élevé si cholestase, négatif chez les sujets Lewis négatifs. Tumeurs neuroendocrines : chromogranine A et dosages hormonaux orientés par la clinique.",
    TNCD, saisie=unique("+Pronostic et suivi", "Diagnostic de certitude", "Dépistage de population", "Diagnostic différentiel avec la pancréatite")))
C(Carte("tpan-d-bio2", "308-04", "biologie", "CA 19-9 faussement élevé", "single", 5,
    "CA 19-9 élevé : situation bénigne qui l’élève ?",
    ["Cholestase"],
    ["Obstacle", "Biliaire"],
    "Faux positif",
    "Le CA 19-9 est faussement élevé en cas de cholestase ; il est indosable chez les sujets Lewis négatifs.",
    TNCD, saisie=unique("+Cholestase", "Hypothyroïdie", "Anémie ferriprive", "Grossesse")))
C(Carte("tpan-d-bio3", "308-04", "biologie", "Sujets Lewis négatifs", "single", 5,
    "Sujet Lewis négatif : CA 19-9 ?",
    ["Indosable"],
    ["Antigène", "Groupe"],
    "Particularité",
    "Les sujets Lewis négatifs (≈ 5-10 %) ne synthétisent pas le CA 19-9.",
    TNCD, saisie=unique("+Indosable", "Très élevé", "Normal haut", "Doublé")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("tpan-r-img1", "308-05", "imagerie", "Tumeur du pancréas : imagerie", "match", 5,
    "Associer examen et apport dans le cancer du pancréas",
    ["Associer"],
    ["Hypodense", "Mésentérique"],
    "Imagerie",
    "Scanner thoraco-abdomino-pelvien protocole pancréas : masse hypodense, résécabilité (rapports avec l’artère mésentérique supérieure et l’axe porte) ; IRM hépatique si doute sur des métastases ; écho-endoscopie avec biopsie : petites lésions, preuve avant chimiothérapie, non indispensable avant une chirurgie d’emblée ; TEP-DOTATOC pour les tumeurs neuroendocrines.",
    TNCD, saisie=appariement(("Résécabilité", "Scanner protocole pancréas"), ("Doute sur métastases hépatiques", "IRM"), ("Tumeur neuroendocrine", "TEP-DOTATOC"), ("Preuve avant chimiothérapie", "Écho-endoscopie"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tpan-l-epi1", "308-02", "etiologies", "Facteurs de risque du cancer du pancréas", "multiple", 3,
    "Pancréas : facteurs de risque génétiques et toxiques ?",
    ["Tabac", "Mutation BRCA2", "Mélanome familial CDKN2A"],
    ["Pancréas", "Génétique"],
    "Facteurs",
    "Adénocarcinome du pancréas : environ 15 000 cas par an en France, de très mauvais pronostic (survie à 5 ans inférieure à 10 %). Facteurs de risque : tabac (principal facteur modifiable), obésité, diabète, pancréatite chronique, TIPMP, prédispositions génétiques (BRCA2, mélanome familial CDKN2A, Lynch, Peutz-Jeghers). Tumeurs neuroendocrines : NEM1.",
    TNCD, saisie=multiple("+Tabac", "+Mutation BRCA2", "+Mélanome familial CDKN2A", "Hépatite A ancienne", "Consommation de café")))
C(Carte("tpan-l-epi2", "308-02", "seuils", "Pronostic du cancer du pancréas", "unique", 3,
    "Adénocarcinome du pancréas : survie à 5 ans ?",
    ["< 10 %"],
    ["Pancréas", "Mortalité"],
    "Pronostic",
    "Environ 15 000 cas par an en France, survie à 5 ans inférieure à 10 % ; incidence en hausse ; seuls 15-20 % sont résécables au diagnostic.",
    CDU, saisie=unique("+< 10 %", "≈ 50 %", "≈ 80 %", "≈ 30 %")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("tpan-c-sig1", "308-03", "signes", "Adénocarcinome du pancréas", "multiple", 3,
    "Adénocarcinome de la tête du pancréas : signes ?",
    ["Ictère sans douleur", "Grosse vésicule palpable", "Altération de l’état général"],
    ["Cholestase", "Pancréas"],
    "Sémiologie",
    "Ictère cholestatique progressif sans douleur, grosse vésicule palpable (signe de Courvoisier-Terrier), altération de l’état général, douleurs épigastriques transfixiantes, diabète récent ; découverte tardive ; scanner TAP en première intention.",
    TNCD, saisie=multiple("+Ictère sans douleur", "+Grosse vésicule palpable", "+Altération de l’état général", "Fièvre élevée d’emblée", "Ictère fluctuant douloureux")))
C(Carte("tpan-c-sig2", "308-03", "maladies", "Tumeurs neuroendocrines fonctionnelles", "match", 3,
    "Tumeur neuroendocrine pancréatique et syndrome : appariez.",
    ["Appariement"],
    ["Hormones", "Pancréas"],
    "Syndromes",
    "Les tumeurs neuroendocrines pancréatiques fonctionnelles se révèlent par un syndrome hormonal : insulinome (hypoglycémies), gastrinome (ulcères multiples, Zollinger-Ellison), glucagonome (érythème nécrolytique migrateur), VIPome (diarrhée hydrique).",
    TNCD, saisie=appariement(("Insulinome", "Hypoglycémies"), ("Gastrinome", "Ulcères multiples"), ("Glucagonome", "Érythème nécrolytique migrateur"), ("VIPome", "Diarrhée hydrique"))))
C(Carte("tpan-c-sig3", "308-03", "signes", "Signe de Courvoisier-Terrier", "unique", 3,
    "Ictère et grosse vésicule palpable : orientation ?",
    ["Obstacle tumoral bas"],
    ["Cholestase", "Vésicule"],
    "Signe",
    "Le signe de Courvoisier-Terrier (ictère + grosse vésicule) évoque un obstacle tumoral sous la convergence cystique (tête du pancréas, ampullome).",
    CDU, saisie=unique("+Obstacle tumoral bas", "Lithiase cholédocienne", "Hépatite virale", "Cirrhose")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("tpan-r2-typ1", "308-01", "maladies", "Tumeurs du pancréas : types", "truefalse", 3,
    "Tumeurs solides du pancréas : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Histologie"],
    "Deux types",
    "Deux grands types de tumeurs solides du pancréas : adénocarcinome canalaire (exocrine, plus de 90 % des cancers du pancréas) et tumeurs neuroendocrines, issues du pancréas endocrine (environ 5 %). Les tumeurs kystiques (cystadénomes séreux, TIPMP) sont une autre famille.",
    TNCD, saisie=vrai_faux("V Adénocarcinome > 90 % | Adénocarcinome ≈ 30 %", "V Neuroendocrines ≈ 5 % | Neuroendocrines ≈ 50 %", "V Cystadénome séreux : kystique | Cystadénome séreux : solide")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("tpan-a3-cv1", "308-03", "signes", "Signe de Courvoisier-Terrier", "unique", 2,
    "Grosse vésicule palpable chez un patient ictérique : quel signe ?",
    ["Courvoisier-Terrier"],
    ["Ictère", "Vésicule"],
    "Signe",
    "Adénocarcinome de la tête du pancréas : ictère cholestatique sans douleur, prurit, signe de Courvoisier-Terrier (grosse vésicule palpable qui évoque un obstacle tumoral sous la convergence cystique) ; corps et queue : douleur, découverte tardive. Scanner TAP en première intention. Tumeurs neuroendocrines fonctionnelles : syndrome hormonal (insulinome, gastrinome).",
    TNCD, saisie=unique("+Courvoisier-Terrier", "Murphy", "Cullen", "Troisier-Virchow ganglionnaire")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("tpan-c3-bio1", "308-04", "biologie", "Tumeur du pancréas : biologie", "multiple", 2,
    "Tumeur du pancréas : bilan biologique ?",
    ["Bilan hépatique", "Fonction rénale", "Albumine"],
    ["Pancréas", "Biologie"],
    "Bilan",
    "Biologie devant une tumeur du pancréas : bilan hépatique (cholestase), fonction rénale (avant injection), glycémie, état nutritionnel (albumine, bilan nutritionnel), CA 19-9 (pronostic et suivi, inutile au diagnostic ; élevé si cholestase, indosable si Lewis négatif) ; tumeurs neuroendocrines : chromogranine A et dosages hormonaux orientés par la clinique (insuline et peptide C en hypoglycémie).",
    TNCD, saisie=multiple("+Bilan hépatique", "+Fonction rénale", "+Albumine", "Calcitonine en première intention", "TSH")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("tpan-e3-gen1", "308-02", "etiologies", "Pancréas : prédispositions", "multiple", 3,
    "Adénocarcinome du pancréas : situations prédisposantes ?",
    ["Mutation BRCA2", "TIPMP", "Pancréatite chronique"],
    ["Pancréas", "Risque"],
    "Prédispositions",
    "Adénocarcinome du pancréas : incidence en hausse, survie à 5 ans < 10 % ; facteurs de risque : tabac (principal facteur modifiable), obésité, diabète de type 2 (et diabète récent après 50 ans : signe révélateur), pancréatite chronique, TIPMP, prédispositions génétiques (BRCA2, syndrome de Lynch, PALB2, CDKN2A, Peutz-Jeghers, pancréatite héréditaire).",
    TNCD, saisie=multiple("+Mutation BRCA2", "+TIPMP", "+Pancréatite chronique", "Hépatite A ancienne", "Myopie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("tpan-g3-ca1", "308-03", "biologie", "Cancer du pancréas : marqueur", "unique", 2,
    "Adénocarcinome du pancréas : marqueur tumoral de suivi ?",
    ["CA 19-9"],
    ["Pancréas", "Marqueur"],
    "Marqueur",
    "Adénocarcinome du pancréas : ictère sans douleur (tête), douleurs épigastriques transfixiantes, amaigrissement, diabète récent, thrombose veineuse ; scanner thoraco-abdomino-pelvien en premier ; CA 19-9 (suivi, non diagnostique, faussement élevé si cholestase) ; preuve histologique par écho-endoscopie si non opérable.",
    TNCD, saisie=unique("+CA 19-9", "ACE", "AFP", "PSA")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("tpan-l3-cli1", "308-03", "signes", "Cancer du pancréas : clinique", "truefalse", 2,
    "Adénocarcinome du pancréas : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Ictère"],
    "Clinique",
    "Adénocarcinome de la tête du pancréas : ictère cholestatique progressif sans fièvre ni douleur, grosse vésicule palpable qui évoque un obstacle tumoral sous la convergence cystique, prurit, altération de l’état général, douleur épigastrique transfixiante (corps et queue), diabète récent ; scanner TAP en première intention ; CA 19-9 faussement élevé si cholestase ; preuve histologique par écho-endoscopie si non opérable ; tumeurs neuroendocrines fonctionnelles : syndrome hormonal (insulinome, gastrinome).",
    TNCD, saisie=vrai_faux("V Ictère sans fièvre ni douleur | Ictère fébrile douloureux", "V Grosse vésicule palpable | Vésicule scléroatrophique", "F CA 19-9 fiable en cas de cholestase | CA 19-9 faussement élevé en cas de cholestase")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("tpan-o3-cli1", "308-03", "signes", "Cancer du pancréas : signes cliniques", "match", 2,
    "Associer chaque signe à la tumeur pancréatique évoquée",
    ["Appariement"],
    ["Pancréas", "Tumeur"],
    "Clinique",
    "Adénocarcinome de la tête : ictère cholestatique progressif sans fièvre, grosse vésicule palpable qui évoque un obstacle tumoral sous la convergence cystique (signe de Courvoisier-Terrier) ; du corps et de la queue : douleur épigastrique solaire irradiant dans le dos, amaigrissement, découverte tardive ; diabète récent ; scanner TAP en première intention, preuve histologique par écho-endoscopie si non opérable ; les tumeurs neuroendocrines pancréatiques fonctionnelles se révèlent par un syndrome hormonal (insulinome : hypoglycémies ; gastrinome : ulcères multiples).",
    TNCD, saisie=appariement(("Ictère sans fièvre et grosse vésicule", "Adénocarcinome de la tête"), ("Douleur solaire transfixiante", "Adénocarcinome corporéo-caudal"), ("Hypoglycémies à jeun", "Insulinome"), ("Ulcères multiples et diarrhée", "Gastrinome"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("tpan-u3-tipmp1", "308-06", "maladies", "TIPMP : risque", "unique", 2,
    "TIPMP : forme au plus fort risque de dégénérescence ?",
    ["Atteinte du canal principal"],
    ["Pancréas", "Kyste"],
    "Risque",
    "Tumeurs kystiques du pancréas : souvent de découverte fortuite (imagerie), fréquentes avec l’âge ; cystadénome séreux bénin ; cystadénome mucineux (femme) et TIPMP potentiellement malignes ; la TIPMP du canal principal a le plus fort risque de dégénérescence (chirurgie), celle des canaux secondaires est surveillée.",
    TNCD, saisie=unique("+Atteinte du canal principal", "Atteinte des canaux secondaires", "Cystadénome séreux", "Pseudokyste")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-308-01", "308-01", "signes", "Tumeur du pancréas", "unique", 6,
    "Diarrhée, ulcères multiples, hyperacidité majeure : quelle tumeur endocrine ?",
    ["Gastrinome"],
    ["Zollinger-Ellison", "NEM 1"],
    "Sémiologie",
    "Gastrine à jeun très élevée ; IPP à forte dose ; chercher une néoplasie endocrinienne multiple.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Gastrinome", "Insulinome", "Glucagonome", "VIPome")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-308-02", "308-05", "imagerie", "Cancer du pancréas", "unique", 7,
    "Tumeur du pancréas : quel examen recherche les petites métastases du foie ?",
    ["IRM hépatique"],
    ["Séquences de diffusion", "Avant la chirurgie"],
    "Exploration",
    "Elle s’ajoute au scanner thoraco-abdomino-pelvien.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+IRM hépatique", "Coloscopie", "Scintigraphie osseuse", "Échographie rénale")))
C(Carte("v70-308-03", "308-05", "imagerie", "Cancer du pancréas", "unique", 7,
    "Preuve histologique avant chimiothérapie : quel examen guide la ponction ?",
    ["Écho-endoscopie"],
    ["Trajet dans le duodénum", "Aiguille fine"],
    "Exploration",
    "Inutile si la tumeur est d’emblée opérable.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Écho-endoscopie", "Myélographie", "PET-scan", "Laparotomie")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-308-04", "308-04", "biologie", "Tumeur du pancréas", "unique", 8,
    "Masse pancréatique et ictère indolore : quel dosage évite une chirurgie inutile ?",
    ["IgG4"],
    ["Pancréatite auto-immune", "Réponse aux corticoïdes"],
    "Biologie",
    "Aspect « en saucisse » au scanner.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+IgG4", "Lipase", "Alpha-fœtoprotéine", "PSA")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-308-05", "308-01", "maladies", "Tumeurs du pancréas", "unique", 7,
    "Tumeur neuroendocrine du pancréas : quel gène en cas de maladie familiale ?",
    ["MEN1"],
    ["Hypophyse, parathyroïdes", "Ménine"],
    "Génétique",
    "Von Hippel-Lindau aussi.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+MEN1", "CFTR", "APC", "RB1")))
C(Carte("v70-308-06", "308-01", "biologie", "Tumeurs du pancréas", "unique", 7,
    "Tumeur neuroendocrine : quel index mesure sa prolifération ?",
    ["Ki-67"],
    ["Grade G1 à G3", "Mitoses"],
    "Biologie",
    "G1 si < 3 %.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Ki-67", "PD-L1", "Fuhrman", "SBR")))
C(Carte("v70-308-07", "308-01", "maladies", "Tumeurs du pancréas", "unique", 7,
    "Kyste du pancréas communiquant avec le canal de Wirsung : quelle lésion ?",
    ["TIPMP"],
    ["Mucine à la papille", "Potentiel malin"],
    "Diagnostic",
    "Le canal principal dilaté est le plus à risque.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+TIPMP", "Cystadénome séreux", "Pseudokyste", "Kyste hydatique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-308-08", "308-05", "imagerie", "Cancer du pancréas", "unique", 7,
    "Scanner : quel contact artériel rend une tumeur du pancréas non résécable ?",
    ["> 180° de l’artère mésentérique"],
    ["Localement avancé", "Chimiothérapie d’abord"],
    "Seuil",
    "< 180° : borderline.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+> 180° de l’artère mésentérique", "Aucun contact", "Contact du duodénum", "< 90° de la veine splénique")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-308-09", "308-06", "etiologies", "Tumeurs du pancréas", "unique", 7,
    "Femme de 40 ans, kyste unique corps-queue du pancréas, stroma ovarien : quel diagnostic ?",
    ["Cystadénome mucineux"],
    ["Macrokystes", "Risque de dégénérescence"],
    "Étiologie",
    "Exérèse souvent.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 308 Tumeurs du pancréas", "https://www.snfge.org"), saisie=unique("+Cystadénome mucineux", "Hydatide", "Pseudokyste", "TIPMP")))
C(Carte("v71-308-01", "308-05", "prises-en-charge", "Résection de la tête du pancréas", "unique", 6,
    "Cancer de la tête du pancréas résécable : quelle intervention ?",
    ["Duodénopancréatectomie céphalique"],
    ["Opération de Whipple", "Trois anastomoses"],
    "Chirurgie",
    "Résection de la tête, du duodénum, de la voie biliaire basse et parfois de l’antre. Pour la queue : splénopancréatectomie gauche.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Duodénopancréatectomie céphalique", "Splénopancréatectomie caudale", "Gastrectomie totale polaire", "Hépatectomie droite élargie")))
C(Carte("v71-308-02", "308-05", "medicaments", "Après la chirurgie du pancréas", "unique", 8,
    "Adénocarcinome du pancréas opéré, patient en bon état : quelle chimiothérapie ensuite ?",
    ["FOLFIRINOX modifié"],
    ["Six mois", "Adjuvant"],
    "Traitement",
    "FOLFIRINOX modifié pendant 6 mois si l’état général le permet, sinon gemcitabine avec ou sans capécitabine.",
    ("TNCD, 2024", "https://www.snfge.org/tncd"), saisie=unique("+FOLFIRINOX modifié", "R-CHOP", "ABVD", "Méthotrexate seul")))
C(Carte("v71-308-03", "308-05", "prises-en-charge", "Ictère avant chirurgie du pancréas", "unique", 8,
    "Cancer résécable de la tête du pancréas : quelle bilirubine conduit à drainer avant d’opérer ?",
    ["Plus de 250 µmol/L"],
    ["Angiocholite", "Prothèse biliaire"],
    "Seuil",
    "Pas de drainage systématique : seulement si bilirubine > 250 µmol/L, angiocholite, ou chirurgie retardée (chimiothérapie première).",
    ("TNCD, 2024", "https://www.snfge.org/tncd"), saisie=unique("+Plus de 250 µmol/L", "Plus de 30 µmol/L", "Plus de 80 µmol/L", "Plus de 5 µmol/L")))
C(Carte("v71-308-04", "308-03", "signes", "Diabète et pancréas", "unique", 5,
    "Diabète récent après 50 ans avec amaigrissement : quel cancer rechercher ?",
    ["Pancréas"],
    ["Sans surpoids", "Douleur épigastrique"],
    "Orientation",
    "Un diabète qui apparaît ou se déséquilibre sans raison avec perte de poids justifie un scanner du pancréas.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Pancréas", "Prostate", "Thyroïde", "Vessie")))
C(Carte("v71-308-05", "308-03", "signes", "VIPome", "unique", 8,
    "Diarrhée hydrique massive, hypokaliémie, achlorhydrie : quelle tumeur du pancréas ?",
    ["VIPome"],
    ["Choléra pancréatique", "Syndrome de Verner-Morrison"],
    "Tumeur endocrine",
    "Le VIP provoque une diarrhée sécrétoire de plusieurs litres par jour, avec hypokaliémie et acidose.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+VIPome", "Insulinome", "Somatostatinome", "Glucagonome")))
C(Carte("v71-308-06", "308-03", "signes", "Glucagonome", "unique", 8,
    "Diabète et érythème nécrolytique migrateur : quelle tumeur du pancréas ?",
    ["Glucagonome"],
    ["Lésions péri-orificielles", "Amaigrissement"],
    "Tumeur endocrine",
    "Glucagonome : diabète, érythème nécrolytique migrateur, dénutrition, thromboses.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Glucagonome", "Insulinome", "Gastrinome", "VIPome")))
C(Carte("v71-308-07", "308-03", "signes", "Triade de Whipple", "unique", 6,
    "Triade de Whipple de l’insulinome : signes, glycémie basse, et quoi d’autre ?",
    ["Correction par le sucre"],
    ["Malaise à jeun", "Épreuve de jeûne"],
    "Critère",
    "Signes d’hypoglycémie, glycémie basse au même moment, disparition des signes après resucrage.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Correction par le sucre", "Fièvre à chaque malaise", "Douleur transfixiante", "Perte de poids rapide")))
C(Carte("v71-308-08", "308-01", "maladies", "Neuf fois sur dix", "unique", 1,
    "Masse solide de la tête du pancréas : quelle histologie est la plus probable ?",
    ["Adénocarcinome canalaire"],
    ["KRAS muté", "Stroma fibreux"],
    "Type",
    "Une mutation KRAS est presque constante.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Adénocarcinome canalaire", "Carcinome à cellules acineuses", "Lymphome", "Sarcome")))
C(Carte("v71-308-09", "308-01", "maladies", "Des îlots qui s’emballent", "unique", 2,
    "Masse du pancréas prenant fort le contraste au temps artériel : quelle famille ?",
    ["Tumeurs neuroendocrines"],
    ["Souvent non sécrétantes", "Meilleur pronostic"],
    "Famille",
    "Le pronostic est meilleur que celui du cancer canalaire.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Tumeurs neuroendocrines", "Adénocarcinomes", "Tumeurs ampullaires", "Kystes séreux")))
C(Carte("v71-308-10", "308-01", "mecanismes", "Un tissu à enzymes", "unique", 2,
    "Cancer canalaire : de quel compartiment de la glande naît-il ?",
    ["Pancréas exocrine"],
    ["Sécrétion d’enzymes", "Canaux"],
    "Origine",
    "C’est la partie qui sécrète les enzymes digestives.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Pancréas exocrine", "Îlots de Langerhans", "Capsule", "Tissu graisseux")))
C(Carte("v71-308-11", "308-01", "maladies", "Des ulcères qui reviennent", "unique", 2,
    "Ulcères duodénaux rebelles, diarrhée calmée par un IPP : quelle tumeur ?",
    ["Gastrinome"],
    ["Syndrome de Zollinger-Ellison", "Test à la sécrétine"],
    "Tumeur",
    "C’est le syndrome de Zollinger-Ellison.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Gastrinome", "Insulinome", "VIPome", "Glucagonome")))
C(Carte("v71-308-12", "308-01", "sante-publique", "Les trois P", "unique", 3,
    "Pancréas, parathyroïdes, hypophyse touchés dans une famille : quel gène ?",
    ["MEN1"],
    ["Transmission dominante", "Hyperparathyroïdie en premier"],
    "Gène",
    "L’hyperparathyroïdie est souvent la première manifestation.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+MEN1", "RET", "VHL", "BRCA2")))
C(Carte("v71-308-13", "308-01", "scores", "Compter les cellules en division", "unique", 2,
    "Compte rendu d’une tumeur endocrine : quel marqueur nucléaire donne le grade ?",
    ["Ki-67"],
    ["Moins de 3 % : grade 1", "Mitoses"],
    "Marqueur",
    "Moins de 3 % correspond au grade 1.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Ki-67", "CD20", "PSA", "Mélan-A")))
C(Carte("v71-308-14", "308-01", "maladies", "Des bouchons de mucus", "unique", 3,
    "Canal pancréatique dilaté, papille béante laissant sourdre du mucus : quelle lésion ?",
    ["TIPMP"],
    ["Canal principal ou secondaire", "Risque de cancer"],
    "Lésion",
    "L’atteinte du canal principal est souvent opérée.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+TIPMP", "Pseudokyste", "Cystadénome séreux", "Pancréas annulaire")))
C(Carte("v71-308-15", "308-06", "maladies", "Un canal trop large", "unique", 2,
    "Tumeur mucineuse du pancréas, canal de Wirsung à 12 mm : quelle forme fait opérer ?",
    ["Atteinte du canal principal"],
    ["Dégénérescence dans plus de la moitié des cas", "Chirurgie si état général bon"],
    "Forme",
    "La chirurgie se discute si l’état général est bon.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 308 Tumeurs du pancréas", "https://www.snfge.org"), saisie=unique("+Atteinte du canal principal", "Atteinte d’un canal secondaire fin", "Kyste séreux", "Pseudokyste")))
C(Carte("v71-308-16", "308-06", "maladies", "Un kyste au féminin", "unique", 3,
    "Kyste pancréatique à coque épaisse, sans lien avec le Wirsung, chez une femme : quelle tumeur ?",
    ["Cystadénome mucineux"],
    ["ACE élevé dans le liquide", "Potentiel malin, résection"],
    "Diagnostic",
    "On le résèque à cause de son potentiel malin.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 308 Tumeurs du pancréas", "https://www.snfge.org"), saisie=unique("+Cystadénome mucineux", "Cystadénome séreux", "TIPMP", "Tumeur neuroendocrine")))
C(Carte("v71-308-17", "308-04", "biologie", "Suivre, pas dépister", "unique", 1,
    "Pancréas opéré d’un cancer : quel marqueur doser à chaque consultation ?",
    ["CA 19-9"],
    ["Faussement haut en cas d’ictère", "Nul chez les sujets Lewis négatifs"],
    "Marqueur",
    "Il n’a pas sa place dans le dépistage.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+CA 19-9", "CA 15-3", "CA 125", "PSA")))
C(Carte("v71-308-18", "308-04", "biologie", "Un chiffre de départ", "unique", 2,
    "Cancer du pancréas : à quoi sert le dosage du CA 19-9 ?",
    ["Pronostic et suivi"],
    ["Valeur initiale notée", "Cinétique sous traitement"],
    "Intérêt",
    "Une valeur très haute fait craindre des métastases non vues.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Pronostic et suivi", "Dépistage de masse", "Preuve du diagnostic", "Choix du drainage")))
C(Carte("v71-308-19", "308-04", "biologie", "Un faux positif", "unique", 2,
    "CA 19-9 élevé par un simple calcul du cholédoque : quel phénomène l’explique ?",
    ["Cholestase"],
    ["Ictère", "À redoser après drainage"],
    "Phénomène",
    "L’interprétation n’est fiable qu’une fois la bilirubine normalisée.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Cholestase", "Déshydratation", "Hémolyse", "Dénutrition")))
C(Carte("v71-308-20", "308-04", "biologie", "Un marqueur inutile chez certains", "unique", 3,
    "Groupe Lewis négatif : comment est le marqueur du cancer pancréatique ?",
    ["Indosable"],
    ["5 à 10 % de la population", "Antigène non synthétisé"],
    "Résultat",
    "On peut alors suivre l’ACE et l’imagerie.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Indosable", "Très élevé", "Variable d’heure en heure", "Doublé")))
C(Carte("v71-308-21", "308-04", "biologie", "Le faux cancer du pancréas", "unique", 3,
    "Quelle immunoglobuline oriente vers une pancréatite auto-immune ?",
    ["IgG4"],
    ["Pancréas en saucisse", "Corticosensible"],
    "Dosage",
    "Le diagnostic évite une duodénopancréatectomie.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+IgG4", "IgE totales", "IgM", "IgA sécrétoires")))
C(Carte("v71-308-22", "308-05", "imagerie", "Avant le bistouri", "unique", 3,
    "Cancer du pancréas opérable au scanner : quel examen traque des nodules à distance ?",
    ["IRM hépatique"],
    ["Séquence de diffusion", "Moins d’un mois avant l’opération"],
    "Examen",
    "Elle évite une laparotomie inutile à certains patients.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+IRM hépatique", "Scintigraphie hépatobiliaire", "Radiographie d’abdomen", "Écho-Doppler porte")))
C(Carte("v71-308-23", "308-05", "prises-en-charge", "Une aiguille par l’estomac", "unique", 2,
    "Tumeur du pancréas non opérable : comment obtenir des cellules avant la chimiothérapie ?",
    ["Écho-endoscopie"],
    ["Aiguille transgastrique", "Sous sédation"],
    "Moyen",
    "Une métastase hépatique accessible peut aussi être ponctionnée.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Écho-endoscopie", "Cœlioscopie d’emblée", "Brossage gastrique", "Ponction de moelle")))
C(Carte("v71-308-24", "308-05", "imagerie", "Autour de l’artère", "unique", 3,
    "Cancer du pancréas : quel envahissement artériel fait renoncer à la chirurgie ?",
    ["> 180° de l’artère mésentérique"],
    ["Scanner en coupes fines", "Réunion de concertation"],
    "Contact",
    "Une chimiothérapie peut parfois rendre la tumeur opérable.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+> 180° de l’artère mésentérique", "Contact avec le duodénum", "Contact < 90° de la veine porte", "Dilatation du Wirsung")))
C(Carte("v71-308-25", "308-05", "medicaments", "Après la cicatrice", "unique", 2,
    "Pancréatectomie réussie à 60 ans, OMS 0 : quel protocole pendant six mois ?",
    ["FOLFIRINOX modifié"],
    ["Neuropathie à l’oxaliplatine", "Dans les 12 semaines"],
    "Protocole",
    "La gemcitabine-capécitabine convient aux patients plus fragiles.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+FOLFIRINOX modifié", "Bléomycine-étoposide", "Rituximab-CHOP", "Témozolomide")))
C(Carte("v71-308-26", "308-05", "seuils", "Trop jaune pour opérer", "unique", 3,
    "Ictère par cancer de la tête du pancréas : quelle bilirubine justifie une prothèse préopératoire ?",
    ["Plus de 250 µmol/L"],
    ["Angiocholite, autre indication", "CPRE"],
    "Taux",
    "Sans ces situations, drainer d’emblée augmente les complications.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Plus de 250 µmol/L", "Plus de 20 µmol/L", "Plus de 50 µmol/L", "Plus de 100 µmol/L")))
C(Carte("v71-308-27", "308-05", "medicaments", "Une opération de cinq heures", "unique", 1,
    "Ictère nu, petite tumeur devant la veine porte, sans métastase : quelle chirurgie ?",
    ["Duodénopancréatectomie céphalique"],
    ["Trois anastomoses", "Whipple"],
    "Intervention",
    "La fistule pancréatique est la principale complication.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Duodénopancréatectomie céphalique", "Splénopancréatectomie gauche", "Gastrectomie totale", "Hépatectomie droite")))
C(Carte("v71-308-28", "308-03", "maladies", "Malaises avant le petit-déjeuner", "unique", 2,
    "Malaises à jeun calmés par le sucre, peptide C élevé : quelle tumeur ?",
    ["Insulinome"],
    ["Épreuve de jeûne", "Souvent bénigne"],
    "Tumeur",
    "Neuf fois sur dix, elle est unique et bénigne.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Insulinome", "Gastrinome", "Glucagonome", "Somatostatinome")))
C(Carte("v71-308-29", "308-03", "signes", "Une vésicule que l’on palpe", "unique", 2,
    "Peau jaune et vésicule palpable sans douleur : quelle orientation ?",
    ["Obstacle tumoral bas"],
    ["Loi de Courvoisier", "Tête du pancréas"],
    "Orientation",
    "Un calcul donne plutôt une petite vésicule scléreuse.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Obstacle tumoral bas", "Calcul vésiculaire simple", "Hépatite virale", "Hémolyse chronique")))
C(Carte("v71-308-30", "308-03", "maladies", "Le choléra du pancréas", "unique", 3,
    "Six litres de selles aqueuses par jour, potassium à 2,3 : quelle tumeur ?",
    ["VIPome"],
    ["Peptide intestinal vasoactif", "Achlorhydrie"],
    "Tumeur",
    "Les analogues de la somatostatine freinent la diarrhée.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+VIPome", "Insulinome", "Gastrinome", "Cystadénome séreux")))
C(Carte("v71-308-31", "308-03", "signes", "Le troisième critère", "unique", 2,
    "Malaise à jeun avec 0,42 g/L : quel fait complète la triade de Whipple ?",
    ["Correction par le sucre"],
    ["Symptômes puis glycémie basse", "Rapide"],
    "Critère",
    "Sans cette triade, une exploration n’est pas justifiée.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer du pancréas", "https://www.snfge.org/tncd"), saisie=unique("+Correction par le sucre", "Aggravation par le sucre", "Fièvre à 39 °C", "Prise de poids récente")))
