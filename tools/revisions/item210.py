"""Item 210 · Pneumopathie interstitielle diffuse."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEP = ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr")
ATS = ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST")

LOT = Lot(items=[210], theme={210: "pneumo"}, icone={210: "lungs"}, etiquette={210: "Pneumopathies interstitielles"})
C = LOT.cartes.append

C(Carte("pid-definition", "210-01", "maladies", "Définition et catégories de PID", "sort", 2,
    "Classez chaque PID : cause identifiée ou PID idiopathique ?",
    ["Fibrose pulmonaire idiopathique → idiopathique"],
    ["Cause", "Interstitium"],
    "Définition et catégories",
    "Les pneumopathies interstitielles diffuses (PID) regroupent des affections atteignant de façon diffuse l’interstitium pulmonaire (espace entre l’épithélium alvéolaire et l’endothélium), avec opacités bilatérales. Catégories : PID de cause connue (connectivites, médicaments, pneumoconioses, pneumopathies d’hypersensibilité, insuffisance cardiaque, lymphangite carcinomateuse, infections), PID idiopathiques (fibrose pulmonaire idiopathique, pneumopathie interstitielle non spécifique idiopathique), sarcoïdose (granulomatose), et formes rares (histiocytose langerhansienne, lymphangioléiomyomatose).",
    CEP, saisie=tri("Cause identifiée", "Idiopathique",
        a=["Asbestose", "Pneumopathie d’hypersensibilité", "PID de la sclérodermie", "Pneumopathie à l’amiodarone"],
        b=["Fibrose pulmonaire idiopathique", "Pneumopathie interstitielle non spécifique idiopathique"])))
C(Carte("pid-pneumoconiose", "210-02", "maladies", "Diagnostic d’une pneumoconiose", "multi", 2,
    "Quels éléments permettent le diagnostic d’une pneumoconiose ?",
    ["Exposition professionnelle, imagerie compatible, latence"],
    ["Cursus laboris", "Silice"],
    "Pneumoconioses",
    "Pneumoconioses : PID secondaires à l’inhalation de particules minérales. Diagnostic : exposition professionnelle prolongée retrouvée au cursus laboris (silice : mineurs, carriers, tailleurs de pierre, prothésistes dentaires, sablage de jeans ; amiante : bâtiment, chantiers navals, freins), longue latence (souvent plus de 10-20 ans), imagerie compatible (silicose : micronodules des sommets, adénopathies calcifiées « en coquille d’œuf », masses pseudo-tumorales ; asbestose : réticulations des bases sous-pleurales associées à des plaques pleurales), recherche de corps asbestosiques au LBA si besoin. Déclaration en maladie professionnelle (tableaux 25 et 30).",
    CEP, saisie=multiple("+Exposition professionnelle prolongée", "+Latence de plusieurs années", "+Plaques pleurales associées à l’asbestose", "+Adénopathies calcifiées en coquille d’œuf dans la silicose", "Début dans les jours suivant l’exposition", "Hémoptysie massive inaugurale")))
C(Carte("pid-hypersensibilite", "210-03", "maladies", "Pneumopathie d’hypersensibilité", "multi", 2,
    "Quels éléments évoquent une pneumopathie d’hypersensibilité ?",
    ["Exposition antigénique, lymphocytose alvéolaire, précipitines"],
    ["Éleveur", "Rythme"],
    "Pneumopathies d’hypersensibilité",
    "Pneumopathie d’hypersensibilité (alvéolite allergique extrinsèque) : réaction immunologique à l’inhalation répétée d’antigènes organiques (poumon d’éleveur d’oiseaux, poumon de fermier : foin moisi, actinomycètes ; humidificateurs). Arguments : exposition identifiée, rythme des symptômes (toux, dyspnée, fièvre quelques heures après l’exposition, amélioration à l’éviction), crépitants, scanner (verre dépoli, micronodules centrolobulaires flous, air trapping), lavage broncho-alvéolaire à lymphocytose marquée, précipitines sériques spécifiques (témoins d’exposition). Traitement : éviction de l’antigène, corticoïdes selon la gravité ; risque de fibrose.",
    CEP, saisie=multiple("+Exposition aux oiseaux ou au foin moisi", "+Symptômes quelques heures après l’exposition", "+Lymphocytose au lavage broncho-alvéolaire", "+Précipitines sériques", "Amélioration lors de l’exposition", "Éosinophilie massive constante")))
C(Carte("pid-secondaires", "210-04", "etiologies", "Causes de PID secondaires", "multi", 1,
    "Quelles causes de PID secondaire rechercher systématiquement ?",
    ["Connectivites, médicaments, expositions, insuffisance cardiaque"],
    ["Médicament", "Connectivite"],
    "Causes secondaires",
    "Causes à rechercher : connectivites (sclérodermie, polyarthrite rhumatoïde, myosites et syndrome des antisynthétases, Sjögren), médicaments (amiodarone, méthotrexate, nitrofurantoïne, bléomycine, immunothérapies ; site Pneumotox), expositions professionnelles et environnementales (amiante, silice, oiseaux, moisissures), radiothérapie, sarcoïdose, insuffisance cardiaque gauche (œdème interstitiel), lymphangite carcinomateuse, infections (pneumocystose chez l’immunodéprimé, tuberculose miliaire).",
    CEP, saisie=multiple("+Amiodarone", "+Sclérodermie systémique", "+Exposition à l’amiante", "+Insuffisance cardiaque gauche", "+Lymphangite carcinomateuse", "Asthme allergique")))
C(Carte("pid-imagerie", "210-05", "imagerie", "Imagerie des PID", "truefalse", 2,
    "Imagerie au cours d’une PID : vrai ou faux ?",
    ["Scanner haute résolution indispensable"],
    ["Coupes fines", "Radiographie"],
    "Indications de l’imagerie",
    "La radiographie de thorax est souvent le premier examen (opacités réticulaires ou nodulaires bilatérales) mais peut être normale. Le scanner thoracique en haute résolution (coupes fines, sans injection, en inspiration, parfois en décubitus ventral et en expiration) est indispensable : il confirme la PID, décrit les lésions élémentaires (verre dépoli, réticulations, rayon de miel, nodules, bronchectasies de traction), leur distribution, oriente l’étiologie et guide le LBA ou la biopsie. Il sert au suivi de l’évolution.",
    CEP, saisie=vrai_faux("V Le scanner haute résolution est indispensable | Le scanner haute résolution est facultatif", "V Une radiographie normale n’élimine pas une PID | Une radiographie normale élimine une PID", "V Le scanner guide le lavage broncho-alvéolaire", "F L’injection de produit de contraste est nécessaire | Le scanner se fait sans injection de produit de contraste", "F L’IRM est l’examen de référence")))
C(Carte("pid-pic", "210-06", "imagerie", "Scanner d’une fibrose pulmonaire idiopathique", "multi", 2,
    "Quels aspects scanographiques caractérisent la pneumopathie interstitielle commune ?",
    ["Rayon de miel basal sous-pleural, bronchectasies de traction"],
    ["Topographie", "Bases"],
    "Scanner de la PIC",
    "La pneumopathie interstitielle commune (PIC, aspect de la fibrose pulmonaire idiopathique) associe au scanner : réticulations et rayon de miel (kystes aériens sous-pleuraux en couches, à parois épaisses), bronchectasies et bronchiolectasies de traction, distribution à prédominance sous-pleurale et basale, hétérogène, avec peu ou pas de verre dépoli. Un aspect typique chez un patient de plus de 60 ans sans cause identifiée permet le diagnostic de FPI sans biopsie, après discussion multidisciplinaire.",
    ATS, saisie=multiple("+Rayon de miel sous-pleural", "+Prédominance basale", "+Bronchectasies de traction", "+Peu de verre dépoli", "Micronodules des sommets", "Atteinte apicale prédominante en verre dépoli")))
C(Carte("pid-strategie", "210-07", "prises-en-charge", "Stratégie diagnostique d’une PID", "order", 2,
    "Classez les étapes de la stratégie diagnostique devant une PID.",
    ["Interrogatoire, scanner, biologie, LBA, DMD"],
    ["Exposition", "Discussion multidisciplinaire"],
    "Stratégie initiale",
    "1) Interrogatoire minutieux (médicaments, expositions professionnelles et domestiques, signes de connectivite, tabac) et examen (crépitants velcro, hippocratisme digital, signes extra-respiratoires). 2) Scanner thoracique haute résolution. 3) Biologie et immunologie orientées, EFR. 4) Selon le cas : fibroscopie avec lavage broncho-alvéolaire (formule cellulaire, infection), biopsies (transbronchique, cryobiopsie, chirurgicale). 5) Discussion multidisciplinaire (pneumologue, radiologue, pathologiste) pour le diagnostic final, notamment de FPI.",
    CEP, saisie=ordre("Interrogatoire sur les expositions et médicaments", "Scanner thoracique haute résolution", "Biologie, immunologie et EFR", "Lavage broncho-alvéolaire ou biopsie si besoin", "Discussion multidisciplinaire")))
C(Carte("pid-efr", "210-08", "methodologie", "EFR au cours des PID", "multi", 2,
    "Quelles anomalies fonctionnelles sont typiques d’une PID fibrosante ?",
    ["Trouble restrictif, DLCO abaissée, désaturation d’effort"],
    ["CPT", "Échanges gazeux"],
    "Intérêt des EFR",
    "EFR typiques d’une PID fibrosante : trouble ventilatoire restrictif (CPT et CVF abaissées, rapport VEMS/CVF normal ou augmenté), baisse de la capacité de diffusion du CO (DLCO, souvent la plus précoce et la plus sensible), hypoxémie et désaturation à l’effort (test de marche de 6 minutes). Les EFR mesurent la gravité et servent au suivi : une baisse de la CVF ≥ 10 % ou de la DLCO ≥ 15 % en un an signe la progression et guide le traitement antifibrosant (nintédanib, pirfénidone).",
    ATS, saisie=multiple("+CPT abaissée", "+DLCO abaissée", "+Désaturation au test de marche", "+Suivi de la CVF pour juger la progression", "VEMS/CVF inférieur à 0,7", "Augmentation de la DLCO")))
C(Carte("pid-biologie", "210-09", "biologie", "Biologie et immunologie devant une PID", "multi", 2,
    "Quels examens biologiques prescrire devant une PID inexpliquée ?",
    ["NFS, CRP, BNP, AAN, FR, anti-CCP, myosite"],
    ["Connectivite", "Précipitines"],
    "Examens biologiques",
    "Bilan de base : NFS (éosinophilie), CRP, créatinine, bilan hépatique, CPK (myosite), BNP (insuffisance cardiaque), calcémie et enzyme de conversion de l’angiotensine (sarcoïdose). Bilan immunologique de connectivite : anticorps antinucléaires (avec anti-ENA, anti-centromère, anti-Scl-70), facteur rhumatoïde et anti-CCP, anticorps des myosites (anti-synthétases dont anti-Jo1, anti-MDA5), ANCA. Selon l’orientation : précipitines sériques (hypersensibilité), sérologie VIH, recherche de Pneumocystis.",
    CEP, saisie=multiple("+Anticorps antinucléaires", "+Facteur rhumatoïde et anti-CCP", "+Anticorps anti-synthétases", "+CPK", "+BNP", "Dosage des IgE totales")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pid-definition": "edn-210-interstitium",
    "pid-pneumoconiose": "edn-210-silice",
    "pid-hypersensibilite": "edn-210-oiseaux",
    "pid-secondaires": "edn-210-amiodarone",
    "pid-imagerie": "edn-210-tdm",
    "pid-strategie": "edn-210-exposition",
    "pid-efr": "edn-210-dlco",
    "pid-biologie": "edn-210-autoanticorps"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("pid-v-cause", "210-01", "etiologies", "Catégories de PID", "single", 6,
    "PID chez un éleveur d’oiseaux, dyspnée après exposition : catégorie ?",
    ["Pneumopathie d’hypersensibilité"],
    ["Antigène", "Exposition", "Inhalation"],
    "Cause identifiée",
    "PID : atteinte de l’interstitium pulmonaire. Catégories : cause identifiée (pneumopathie d’hypersensibilité, pneumoconioses, médicaments, connectivites, infections), granulomatoses (sarcoïdose), PID idiopathiques (fibrose pulmonaire idiopathique), autres. Rechercher toujours une exposition professionnelle et domestique.",
    CEP, saisie=unique("+Pneumopathie d’hypersensibilité", "Fibrose pulmonaire idiopathique", "Sarcoïdose médiastino-pulmonaire", "Lymphangite carcinomateuse")))
C(Carte("pid-w-def", "210-01", "maladies", "Catégories de PID", "single", 6,
    "Pneumopathie interstitielle diffuse : compartiment pulmonaire principalement atteint ?",
    ["Interstitium"],
    ["Septa", "Tissu de soutien", "Alvéoles"],
    "Siège anatomique",
    "PID : atteinte diffuse de l’interstitium pulmonaire (septa interalvéolaires, tissu péribronchovasculaire). Catégories : PID de cause connue, idiopathiques (FPI), granulomatoses (sarcoïdose), autres.",
    CEP, saisie=unique("+Interstitium", "Bronches", "Plèvre", "Vaisseaux pulmonaires")))
C(Carte("pid-w-pneumoc", "210-02", "etiologies", "Pneumoconioses", "single", 6,
    "Diagnostic d’une pneumoconiose : élément indispensable de l’interrogatoire ?",
    ["Exposition professionnelle"],
    ["Amiante", "Silice", "Curriculum laboris"],
    "Anamnèse",
    "Pneumoconiose : exposition professionnelle à des particules minérales (silice, amiante, charbon), parcours professionnel détaillé, scanner évocateur ; maladie professionnelle indemnisable (tableaux 25, 30).",
    CEP, saisie=unique("+Exposition professionnelle", "Tabagisme passif", "Voyage récent", "Prise d’anti-inflammatoires non stéroïdiens")))
C(Carte("pid-w-ph", "210-03", "etiologies", "Pneumopathie d’hypersensibilité", "single", 6,
    "Pneumopathie d’hypersensibilité : argument biologique d’exposition à l’antigène ?",
    ["Précipitines sériques"],
    ["IgG spécifiques", "Antigène", "Exposition"],
    "Sérologie",
    "Pneumopathie d’hypersensibilité (poumon d’éleveur d’oiseaux, de fermier) : exposition à un antigène, précipitines (IgG spécifiques), alvéolite lymphocytaire au LBA, amélioration à l’éviction.",
    CEP, saisie=unique("+Précipitines sériques", "IgE totales", "Éosinophilie sanguine", "Anticorps anti-membrane basale glomérulaire")))
C(Carte("pid-w-img", "210-05", "imagerie", "Imagerie au cours d’une PID", "single", 6,
    "PID : examen d’imagerie de référence ?",
    ["Scanner thoracique haute résolution"],
    ["Coupes fines", "Sans injection", "Rayon de miel"],
    "Examen clé",
    "Scanner thoracique en coupes fines haute résolution (sans injection) : caractérisation des lésions (verre dépoli, réticulations, rayon de miel), orientation étiologique, choix du site de biopsie.",
    ATS, saisie=unique("+Scanner thoracique haute résolution", "IRM thoracique", "TEP au FDG", "Scintigraphie de ventilation et de perfusion")))
C(Carte("pid-w-strat", "210-07", "imagerie", "Stratégie diagnostique des PID", "single", 6,
    "PID inexpliquée après scanner et biologie : examen endoscopique de deuxième ligne ?",
    ["Lavage bronchoalvéolaire"],
    ["Fibroscopie", "Formule cellulaire", "Alvéolite"],
    "Prélèvement",
    "Stratégie : interrogatoire (expositions, médicaments, connectivite), scanner HR, EFR, biologie ; LBA (formule cellulaire, infections) ; biopsie (transbronchique, cryobiopsie, chirurgicale) après discussion multidisciplinaire.",
    CEP, saisie=unique("+Lavage bronchoalvéolaire", "Bronchographie", "Thoracoscopie", "Biopsie pleurale à l’aiguille d’Abrams")))
C(Carte("pid-w-efr", "210-08", "imagerie", "EFR dans les PID", "single", 6,
    "PID fibrosante : anomalie de la diffusion aux EFR ?",
    ["DLCO diminuée"],
    ["Diffusion du CO", "Membrane alvéolocapillaire", "Transfert"],
    "Échange gazeux",
    "PID : trouble ventilatoire restrictif (CPT, CVF diminuées), baisse de la DLCO (souvent précoce), désaturation à l’effort (test de marche de 6 min). La CVF et la DLCO servent au suivi.",
    CEP, saisie=unique("+DLCO diminuée", "VEMS/CVF effondré", "CPT augmentée", "Distension thoracique avec piégeage")))
C(Carte("pid-w-bio", "210-09", "biologie", "Biologie des PID", "single", 6,
    "PID avec phénomène de Raynaud : examen immunologique de première intention ?",
    ["Anticorps antinucléaires"],
    ["Connectivite", "Sclérodermie", "Immunofluorescence"],
    "Auto-immunité",
    "PID : NFS, CRP, créatinine, BNP, anticorps antinucléaires, facteur rhumatoïde, anti-CCP, anticorps des myosites (anti-synthétases), ANCA selon le contexte, précipitines si exposition.",
    CEP, saisie=unique("+Anticorps antinucléaires", "IgE spécifiques", "Antigène p24", "Dosage pondéral des immunoglobulines")))
C(Carte("pid-w-sec", "210-04", "etiologies", "Causes de PID secondaires", "single", 6,
    "PID médicamenteuse : médicament antiarythmique classiquement en cause ?",
    ["Amiodarone"],
    ["Iode", "Toxicité pulmonaire", "Cumulative"],
    "Cause iatrogène",
    "PID médicamenteuses : amiodarone, méthotrexate, nitrofurantoïne, bléomycine, immunothérapies (anti-PD1). Autres causes secondaires : connectivites, expositions professionnelles, sarcoïdose.",
    CEP, saisie=unique("+Amiodarone", "Flécaïnide", "Digoxine", "Bêtabloquant cardiosélectif")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("pid-q-def1", "210-01", "etiologies", "Grandes catégories", "multi", 5,
    "Grandes catégories de PID de cause connue ?",
    ["Médicamenteuses", "Connectivites", "Pneumopathie d’hypersensibilité"],
    ["Cause identifiée", "Classification", "Exposition"],
    "Catégories",
    "Les PID regroupent des affections atteignant de façon diffuse l’interstitium pulmonaire (espace entre l’épithélium alvéolaire et l’endothélium capillaire) : PID de cause connue (médicaments, connectivites, pneumopathie d’hypersensibilité, pneumoconioses, infections, lymphangite), granulomatoses (sarcoïdose) et PID idiopathiques (fibrose pulmonaire idiopathique) ; rechercher une exposition professionnelle.",
    ATS, saisie=multiple("+Médicamenteuses", "+Connectivites", "+Pneumopathie d’hypersensibilité", "Fibrose pulmonaire idiopathique", "Asthme")))
C(Carte("pid-q-def2", "210-01", "etiologies", "PID : sarcoïdose", "single", 5,
    "PID avec adénopathies médiastinales bilatérales symétriques chez un adulte jeune : cause ?",
    ["Sarcoïdose"],
    ["Granulomatose", "Hile", "Épithélioïde"],
    "Cause",
    "La sarcoïdose est la granulomatose la plus fréquente : adénopathies hilaires bilatérales symétriques, parfois infiltrat interstitiel, chez l’adulte jeune.",
    CEP, saisie=unique("+Sarcoïdose", "Fibrose pulmonaire idiopathique", "Asbestose", "Pneumocystose")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("pid-g-pn1", "210-02", "imagerie", "Pneumoconiose : asbestose", "single", 6,
    "Ancien chantier naval, fibrose basale et plaques pleurales calcifiées : diagnostic ?",
    ["Asbestose"],
    ["Amiante", "Plaques"],
    "Pneumoconiose",
    "Pneumoconioses : diagnostic sur exposition professionnelle (parcours détaillé), latence, imagerie compatible (silicose : micronodules des sommets ; asbestose : fibrose basale + plaques pleurales) ; corps asbestosiques au LBA si besoin ; maladie professionnelle indemnisable.",
    CEP, saisie=unique("+Asbestose", "Silicose", "Sarcoïdose", "Bérylliose")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("pid-e-ph1", "210-03", "mecanismes", "Pneumopathie d’hypersensibilité : mécanisme", "single", 4,
    "Pneumopathie d’hypersensibilité : mécanisme ?",
    ["Réaction immunologique à un antigène inhalé"],
    ["Organique", "Répétée", "Alvéolite"],
    "Mécanisme",
    "Pneumopathie d’hypersensibilité (alvéolite allergique extrinsèque) : réaction immunologique à l’inhalation répétée d’antigènes organiques (poumon d’éleveur d’oiseaux, poumon de fermier).",
    ATS, saisie=unique("+Réaction immunologique à un antigène inhalé", "Infection virale", "Toxicité directe", "Dépôt minéral")))
C(Carte("pid-e-ph2", "210-03", "etiologies", "Poumon d’éleveur d’oiseaux", "single", 3,
    "Dyspnée et toux chez un colombophile : diagnostic à évoquer ?",
    ["Pneumopathie d’hypersensibilité"],
    ["Pigeons", "Précipitines", "Exposition"],
    "Diagnostic",
    "Poumon d’éleveur d’oiseaux : forme typique de pneumopathie d’hypersensibilité ; précipitines sériques, lymphocytose au LBA, éviction de l’antigène.",
    ATS, saisie=unique("+Pneumopathie d’hypersensibilité", "Psittacose", "Asthme professionnel", "Silicose")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pid-d-str1", "210-07", "signes", "PID : clinique", "multi", 4,
    "PID fibrosante : signes cliniques évocateurs ?",
    ["Crépitants velcro, hippocratisme digital"],
    ["Bases", "Doigts"],
    "Examen",
    "Stratégie initiale devant une PID : 1) interrogatoire minutieux (expositions, médicaments, signes extra-respiratoires) ; 2) examen (crépitants velcro, hippocratisme digital) ; 3) TDM haute résolution ; 4) EFR avec DLCO, bilan auto-immun ; 5) LBA (formule cellulaire) ; discussion multidisciplinaire pour le diagnostic final, biopsie si besoin.",
    CEP, saisie=multiple("+Crépitants velcro", "+Hippocratisme digital", "Sibilants diffus", "Frottement pleural", "Wheezing expiratoire")))
C(Carte("pid-d-str2", "210-07", "imagerie", "PID : examen clé", "single", 5,
    "PID suspectée : examen d’imagerie clé ?",
    ["Scanner thoracique haute résolution"],
    ["Coupes fines", "Fibrose"],
    "Imagerie",
    "Le scanner haute résolution oriente (PIC, PINS…) ; la discussion multidisciplinaire pose le diagnostic final.",
    CEP, saisie=unique("+Scanner thoracique haute résolution", "Échographie pleurale", "Scintigraphie de ventilation", "IRM cardiaque")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("pid-b-sec1", "210-04", "etiologies", "PID des connectivites", "multiple", 4,
    "Connectivites pourvoyeuses de PID ?",
    ["Polyarthrite rhumatoïde", "Sclérodermie systémique", "Syndrome des antisynthétases"],
    ["Auto-immun", "Myosite"],
    "Causes",
    "Causes de PID secondaires : connectivites (polyarthrite rhumatoïde, sclérodermie, syndrome des antisynthétases), médicaments (site Pneumotox : amiodarone, méthotrexate, bléomycine), expositions (pneumopathie d’hypersensibilité, pneumoconioses), sarcoïdose, et diagnostics différentiels : œdème interstitiel, lymphangite carcinomateuse, pneumocystose chez l’immunodéprimé.",
    CEP, saisie=multiple("+Polyarthrite rhumatoïde", "+Sclérodermie systémique", "+Syndrome des antisynthétases", "Maladie de Basedow", "Diabète de type 1")))
C(Carte("pid-b-sec2", "210-04", "etiologies", "PID médicamenteuse", "single", 4,
    "PID médicamenteuse : base de données de référence ?",
    ["Pneumotox"],
    ["Site", "Amiodarone"],
    "Ressource",
    "Toute PID doit faire rechercher une cause médicamenteuse sur le site Pneumotox (amiodarone, méthotrexate, bléomycine, nitrofurantoïne…).",
    CEP, saisie=unique("+Pneumotox", "Thériaque, rubrique interactions", "Vidal, contre-indications", "Base Orphanet des maladies rares")))
C(Carte("pid-b-sec3", "210-04", "etiologies", "Faux aspect de PID", "single", 5,
    "Opacités interstitielles chez un greffé fébrile : cause à éliminer ?",
    ["Pneumocystose"],
    ["Immunodépression", "LBA"],
    "Infection",
    "Chez l’immunodéprimé, un syndrome interstitiel aigu impose d’éliminer une pneumocystose (LBA) avant de parler de PID.",
    CEP, saisie=unique("+Pneumocystose", "Fibrose pulmonaire idiopathique", "Sarcoïdose de stade IV", "Asbestose")))
C(Carte("pid-b-bio1", "210-09", "biologie", "Bilan immunologique d’une PID", "multiple", 4,
    "PID : examens immunologiques ?",
    ["Anticorps antinucléaires", "Facteur rhumatoïde et anti-CCP", "Anticorps antisynthétases"],
    ["Connectivite", "Myosite"],
    "Immunologie",
    "Bilan de base : NFS, CRP, bilan hépatique et rénal, BNP (insuffisance cardiaque). Bilan immunologique de connectivite : AAN, FR, anti-CCP, anticorps antisynthétases (anti-Jo1) et de myosite, ANCA. Précipitines sériques si pneumopathie d’hypersensibilité ; enzyme de conversion de l’angiotensine si sarcoïdose suspectée.",
    ATS, saisie=multiple("+Anticorps antinucléaires", "+Facteur rhumatoïde et anti-CCP", "+Anticorps antisynthétases", "Sérologie de Lyme", "Anticorps anti-transglutaminase")))
C(Carte("pid-b-bio2", "210-09", "biologie", "Précipitines", "single", 5,
    "PID chez un éleveur d’oiseaux : examen biologique ?",
    ["Précipitines sériques"],
    ["Hypersensibilité", "Antigène"],
    "Examen",
    "Une pneumopathie d’hypersensibilité (éleveur d’oiseaux, poumon de fermier) se documente par les précipitines sériques contre l’antigène suspecté.",
    CEP, saisie=unique("+Précipitines sériques", "Enzyme de conversion de l’angiotensine", "IgE totales et éosinophiles", "Sérologie de la psittacose")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("pid-m-pic1", "210-06", "imagerie", "Scanner de la FPI", "multiple", 5,
    "Pneumopathie interstitielle commune au scanner : signes ?",
    ["Rayon de miel sous-pleural", "Réticulations basales", "Bronchectasies de traction"],
    ["Gradient", "Kystes"],
    "Aspect",
    "La pneumopathie interstitielle commune, aspect de la fibrose pulmonaire idiopathique, associe au scanner des réticulations sous-pleurales à prédominance basale, des bronchectasies de traction et du rayon de miel (kystes aériens sous-pleuraux en couches). Un aspect typique chez un patient de plus de 60 ans sans cause identifiée permet le diagnostic de FPI sans biopsie, après discussion multidisciplinaire.",
    ATS, saisie=multiple("+Rayon de miel sous-pleural", "+Réticulations basales", "+Bronchectasies de traction", "Verre dépoli prédominant", "Nodules centrolobulaires")))
C(Carte("pid-m-pic2", "210-06", "prises-en-charge", "Diagnostic sans biopsie", "single", 5,
    "Aspect typique de PIC, {65-80} ans, sans cause : biopsie ?",
    ["Non nécessaire"],
    ["Multidisciplinaire", "Fibrose"],
    "Décision",
    "Un aspect typique chez un patient de plus de 60 ans sans cause identifiée permet le diagnostic de FPI sans biopsie, après discussion multidisciplinaire.",
    ATS, saisie=unique("+Non nécessaire", "Biopsie chirurgicale", "Biopsie transbronchique", "Cryobiopsie d’emblée")))
C(Carte("pid-m-efr1", "210-08", "biologie", "EFR des PID", "multiple", 5,
    "PID fibrosante : anomalies des EFR ?",
    ["Trouble ventilatoire restrictif", "DLCO abaissée", "VEMS/CVF normal"],
    ["Diffusion", "Volumes"],
    "EFR",
    "EFR typiques d’une PID fibrosante : trouble ventilatoire restrictif (baisse de la CPT et de la CVF), rapport VEMS/CVF normal ou augmenté, baisse de la capacité de diffusion du CO (DLCO). Les EFR mesurent la gravité et le suivi : une baisse de la CVF ≥ 10 % signe une progression et guide le traitement antifibrosant.",
    ATS, saisie=multiple("+Trouble ventilatoire restrictif", "+DLCO abaissée", "+VEMS/CVF normal", "Distension thoracique", "Réversibilité aux bronchodilatateurs")))
C(Carte("pid-m-efr2", "210-08", "seuils", "Progression d’une PID", "single", 5,
    "PID : baisse de CVF signant une progression ?",
    ["≥ 10 %"],
    ["Suivi", "Antifibrosant"],
    "Seuil",
    "Une baisse de la CVF ≥ 10 % (ou ≥ 5 % avec autres critères) signe une progression.",
    ATS, saisie=unique("+≥ 10 %", "≥ 50 %", "≥ 1 %", "≥ 90 %")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("pid-r-tdm1", "210-05", "imagerie", "Scanner dans les PID", "multiple", 4,
    "PID : rôles du scanner thoracique haute résolution ?",
    ["Décrire les lésions élémentaires", "Orienter l’étiologie", "Choisir le site de biopsie", "Suivre l’évolution"],
    ["Décubitus ventral", "Réticulations"],
    "Imagerie",
    "La radiographie montre des opacités réticulaires ou nodulaires bilatérales ; le scanner haute résolution (parfois en décubitus ventral) décrit les lésions élémentaires, oriente l’étiologie (pneumopathie interstitielle commune), guide le choix du site de biopsie ou du lavage, sert au suivi de l’évolution.",
    ATS, saisie=multiple("+Décrire les lésions élémentaires", "+Orienter l’étiologie", "+Choisir le site de biopsie", "+Suivre l’évolution", "Mesurer la DLCO", "Remplacer les EFR")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("pid-n2-def1", "210-01", "maladies", "Pneumopathies interstitielles diffuses", "multiple", 3,
    "Grandes catégories de pneumopathies interstitielles diffuses ?",
    ["Sarcoïdose", "Fibrose pulmonaire idiopathique", "PID des connectivites", "Pneumopathie d’hypersensibilité"],
    ["Interstitium", "Diffus"],
    "Catégories",
    "PID : atteinte diffuse de l’interstitium (espace entre épithélium alvéolaire et endothélium). Causes connues (médicaments, expositions professionnelles ou aviaires, connectivites, infections, lymphangite carcinomateuse), granulomatoses (sarcoïdose, la plus fréquente) et idiopathiques (FPI). Rechercher une exposition professionnelle.",
    ATS, saisie=multiple("+Sarcoïdose", "+Fibrose pulmonaire idiopathique", "+PID des connectivites", "+Pneumopathie d’hypersensibilité", "Bronchectasies localisées", "Emphysème centrolobulaire")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("pid-s2-php1", "210-03", "maladies", "Pneumopathie d’hypersensibilité", "truefalse", 3,
    "Pneumopathie d’hypersensibilité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Antigène", "Poumon"],
    "Alvéolite",
    "Pneumopathie d’hypersensibilité (alvéolite allergique extrinsèque) : réaction immunologique à l’inhalation répétée d’antigènes organiques (poumon de fermier, poumon d’éleveur d’oiseaux). Scanner : micronodules centrolobulaires flous, verre dépoli, piégeage ; LBA : lymphocytose ; précipitines sériques ; amélioration à l’éviction.",
    CEP, saisie=vrai_faux("V Antigènes organiques | Particules minérales", "V Lymphocytose au LBA | Éosinophilie au LBA typique", "V Amélioration à l’éviction | Aggravation à l’éviction")))
C(Carte("pid-s2-pnc1", "210-02", "maladies", "Pneumoconioses", "match", 3,
    "Associer chaque pneumoconiose à son exposition.",
    ["Appariement"],
    ["Travail", "Poussières"],
    "Inhalation minérale",
    "Pneumoconioses : PID secondaires à l’inhalation de particules minérales. Silicose (tailleurs de pierre, mineurs, prothésistes dentaires : micronodules, masses pseudo-tumorales), asbestose (amiante : plaques pleurales, recherche de corps asbestosiques au LBA si besoin), bérylliose (granulomatose). Parcours professionnel détaillé et déclaration en maladie professionnelle.",
    CEP, saisie=appariement(("Silicose", "Tailleur de pierre"), ("Asbestose", "Amiante"), ("Bérylliose", "Industrie aérospatiale"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("pid-a3-exp1", "210-01", "etiologies", "PID : rechercher l’exposition", "multiple", 2,
    "PID de cause connue : expositions à rechercher ?",
    ["Amiante", "Oiseaux", "Amiodarone"],
    ["Interstitium", "Poumon"],
    "Expositions",
    "Les PID regroupent des affections atteignant de façon diffuse l’interstitium (espace entre l’épithélium alvéolaire et l’endothélium) ; causes connues : médicaments, pneumoconioses, pneumopathies d’hypersensibilité, connectivites, sarcoïdose (granulomatose la plus fréquente, adénopathies hilaires bilatérales symétriques) ; idiopathiques : fibrose pulmonaire idiopathique. Rechercher toujours une exposition professionnelle et domestique.",
    CEP, saisie=multiple("+Amiante", "+Oiseaux", "+Amiodarone", "Pollen de graminées", "Acariens de literie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("pid-b3-str1", "210-07", "imagerie", "PID : stratégie", "order", 3,
    "PID : ordonner la démarche diagnostique initiale.",
    ["Ordre"],
    ["PID", "Démarche"],
    "Étapes",
    "Stratégie initiale devant une PID : 1) interrogatoire minutieux (expositions, médicaments, signes extra-respiratoires), 2) scanner thoracique haute résolution, 3) biologie avec bilan auto-immun, 4) lavage bronchoalvéolaire (formule cellulaire) si besoin, puis discussion multidisciplinaire et biopsie éventuelle.",
    ATS, saisie=ordre("Interrogatoire et expositions", "Scanner haute résolution", "Bilan auto-immun", "Lavage bronchoalvéolaire")))
C(Carte("pid-b3-pnc1", "210-02", "etiologies", "Pneumoconioses : expositions", "match", 2,
    "Pneumoconiose et population exposée : appariez.",
    ["Appariement"],
    ["Poussières", "Métier"],
    "Exposition",
    "Pneumoconioses : PID secondaires à l’inhalation de particules minérales ; silicose (mineurs, carriers, prothésistes dentaires ; masses pseudo-tumorales), asbestose (chantiers navals, BTP ; corps asbestosiques au LBA), bérylliose (aéronautique, électronique) ; parcours professionnel détaillé ; déclaration en maladie professionnelle.",
    CEP, saisie=appariement(("Silicose", "Prothésistes dentaires"), ("Asbestose", "Chantiers navals"), ("Bérylliose", "Industrie aéronautique"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("pid-d3-ph1", "210-03", "maladies", "Pneumopathie d’hypersensibilité", "multiple", 2,
    "Pneumopathie d’hypersensibilité : arguments diagnostiques ?",
    ["Lymphocytose au lavage alvéolaire", "Précipitines sériques", "Symptômes rythmés par l’exposition"],
    ["Poumon", "Antigène"],
    "Arguments",
    "Pneumopathie d’hypersensibilité : réaction immunologique à un antigène organique inhalé (oiseaux, foin moisi : poumon de fermier, éleveur d’oiseaux) ; arguments : exposition antigénique, symptômes rythmés par l’exposition, précipitines sériques, lymphocytose au lavage broncho-alvéolaire, verre dépoli et micronodules centrolobulaires avec piégeage expiratoire au scanner ; éviction antigénique.",
    CEP, saisie=multiple("+Lymphocytose au lavage alvéolaire", "+Précipitines sériques", "+Symptômes rythmés par l’exposition", "Éosinophilie sanguine majeure", "Amélioration à l’exposition")))
C(Carte("pid-d3-efr1", "210-08", "signes", "PID : EFR", "multiple", 2,
    "PID fibrosante : anomalies fonctionnelles ?",
    ["CPT diminuée", "DLCO abaissée", "Désaturation au test de marche"],
    ["Poumon", "Fonction"],
    "Anomalies",
    "EFR dans les PID fibrosantes : trouble ventilatoire restrictif (CPT et CVF diminuées, rapport VEMS/CVF normal ou augmenté), DLCO abaissée (anomalie précoce), désaturation à l’effort (test de marche de 6 minutes) ; suivi : baisse de la CVF ≥ 10 % ou de la DLCO ≥ 15 % signe une progression.",
    CEP, saisie=multiple("+CPT diminuée", "+DLCO abaissée", "+Désaturation au test de marche", "Rapport VEMS/CVF effondré", "Hyperinflation")))
C(Carte("pid-d3-med1", "210-04", "medicaments", "PID médicamenteuses", "multiple", 2,
    "Médicaments pourvoyeurs de PID ?",
    ["Amiodarone", "Méthotrexate", "Nitrofurantoïne"],
    ["Poumon", "Iatrogénie"],
    "Médicaments",
    "Causes de PID secondaires à rechercher : connectivites (PR, sclérodermie, myosites), médicaments (amiodarone, méthotrexate, nitrofurantoïne, bléomycine, immunothérapies anti-PD1 ; base Pneumotox), expositions professionnelles et environnementales (amiante, silice, antigènes organiques), insuffisance cardiaque, infections (pneumocystose chez l’immunodéprimé).",
    CEP, saisie=multiple("+Amiodarone", "+Méthotrexate", "+Nitrofurantoïne", "Amoxicilline", "Paracétamol")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("pid-f3-med1", "210-01", "etiologies", "PID médicamenteuses", "multiple", 3,
    "Pneumopathies interstitielles médicamenteuses : molécules en cause ?",
    ["Amiodarone", "Méthotrexate", "Nitrofurantoïne"],
    ["Poumon", "Médicament"],
    "Médicaments",
    "PID : atteinte de l’interstitium pulmonaire ; causes connues : sarcoïdose, pneumopathies d’hypersensibilité (oiseaux, foin moisi), connectivites, pneumoconioses (amiante, silice), médicaments (amiodarone, méthotrexate, nitrofurantoïne, bléomycine, immunothérapies anti-PD-1), infections, lymphangite carcinomateuse ; idiopathiques : fibrose pulmonaire idiopathique (la plus fréquente).",
    CEP, saisie=multiple("+Amiodarone", "+Méthotrexate", "+Nitrofurantoïne", "Paracétamol", "Amoxicilline")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("pid-h3-pnc1", "210-02", "maladies", "Pneumoconioses : diagnostic", "multiple", 3,
    "Pneumoconiose : éléments du diagnostic ?",
    ["Cursus laboris détaillé", "Corps asbestosiques au LBA si besoin", "Déclaration en maladie professionnelle"],
    ["Poumon", "Travail"],
    "Diagnostic",
    "Pneumoconioses (PID secondaires à l’inhalation de particules minérales) : parcours professionnel détaillé (exposition prolongée au cursus laboris : amiante, silice – sablage de jeans –, charbon) ; asbestose : réticulations des bases sous-pleurales associées à des plaques pleurales, corps asbestosiques au LBA si besoin ; silicose : micronodules des sommets, masses pseudo-tumorales ; déclaration en maladie professionnelle.",
    CEP, saisie=multiple("+Cursus laboris détaillé", "+Corps asbestosiques au LBA si besoin", "+Déclaration en maladie professionnelle", "Biopsie pulmonaire chirurgicale en première intention", "Allergie alimentaire")))
C(Carte("pid-h3-pnc2", "210-02", "imagerie", "Asbestose ou silicose : scanner", "match", 3,
    "Associer chaque pneumoconiose à son aspect scanographique",
    ["Appariement"],
    ["Poumon", "Travail"],
    "Imagerie",
    "Asbestose : réticulations des bases sous-pleurales associées à des plaques pleurales ; silicose : micronodules des sommets, masses pseudo-tumorales, adénopathies calcifiées en coquille d’œuf.",
    ATS, saisie=appariement(("Asbestose", "Réticulations des bases avec plaques pleurales"), ("Silicose", "Micronodules des sommets"), ("Silicose évoluée", "Masses pseudo-tumorales"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("pid-i3-strat1", "210-07", "methodologie", "PID : stratégie diagnostique", "order", 3,
    "Pneumopathie interstitielle diffuse : ordonner la démarche initiale",
    ["Ordre"],
    ["Poumon", "Fibrose"],
    "Stratégie",
    "Stratégie initiale devant une PID : 1) interrogatoire minutieux (expositions, médicaments, signes extra-respiratoires) ; 2) examen ; 3) biologie avec bilan auto-immun ; 4) EFR avec DLCO ; scanner haute résolution, LBA (formule cellulaire) selon le cas ; la discussion multidisciplinaire pose le diagnostic final.",
    CEP, saisie=ordre("Interrogatoire minutieux des expositions", "Examen clinique", "Biologie avec bilan auto-immun", "Discussion multidisciplinaire")))
C(Carte("pid-i3-bio1", "210-09", "biologie", "PID : bilan biologique", "multiple", 3,
    "Pneumopathie interstitielle diffuse : bilan biologique ?",
    ["Anticorps antinucléaires", "Précipitines si exposition antigénique", "Enzyme de conversion si sarcoïdose suspectée"],
    ["Poumon", "Fibrose"],
    "Biologie",
    "Bilan biologique d’une PID : bilan de base (NFS, CRP, créatinine, bilan hépatique, BNP si insuffisance cardiaque), bilan immunologique de connectivite (anticorps antinucléaires, facteur rhumatoïde, anti-CCP, ANCA, anticorps des myosites) ; précipitines sériques si pneumopathie d’hypersensibilité suspectée ; enzyme de conversion de l’angiotensine si sarcoïdose suspectée.",
    CEP, saisie=multiple("+Anticorps antinucléaires", "+Précipitines si exposition antigénique", "+Enzyme de conversion si sarcoïdose suspectée", "Sérologie de la toxoplasmose", "Dosage de la calcitonine")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("pid-j3-fpi1", "210-06", "imagerie", "FPI : scanner", "truefalse", 2,
    "Scanner de pneumopathie interstitielle commune : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Fibrose"],
    "PIC",
    "La pneumopathie interstitielle commune : distribution à prédominance sous-pleurale et basale, réticulations, bronchectasies de traction, rayon de miel (kystes aériens sous-pleuraux en couches, à parois épaisses), pas de verre dépoli prédominant ; un aspect typique chez un patient de plus de 60 ans sans cause identifiée permet le diagnostic de FPI sans biopsie après discussion multidisciplinaire.",
    ATS, saisie=vrai_faux("V Prédominance sous-pleurale et basale | Prédominance centrale et apicale", "V Rayon de miel en couches | Rayon de miel absent par définition", "F Verre dépoli prédominant typique | Verre dépoli prédominant atypique")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("pid-l3-def1", "210-01", "maladies", "PID : définition", "truefalse", 2,
    "Pneumopathies interstitielles diffuses : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Interstitium"],
    "PID",
    "Les PID regroupent des affections atteignant de façon diffuse l’interstitium pulmonaire (espace entre l’épithélium alvéolaire et l’endothélium capillaire) ; deux grandes catégories : PID de cause connue (sarcoïdose : granulomatose la plus fréquente avec adénopathies hilaires bilatérales symétriques, médicaments dont immunothérapies anti-PD-1, pneumoconioses, connectivites, infections, cancers) et PID idiopathiques (fibrose pulmonaire idiopathique) ; rechercher une exposition professionnelle.",
    CEP, saisie=vrai_faux("V Sarcoïdose : granulomatose la plus fréquente | Tuberculose : granulomatose la plus fréquente", "V Immunothérapies anti-PD-1 en cause | Immunothérapies anti-PD-1 protectrices", "F Atteinte localisée d’un lobe | Atteinte diffuse de l’interstitium")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("pid-o3-cat1", "210-01", "maladies", "Pneumopathies interstitielles diffuses : catégories", "match", 2,
    "Associer chaque pneumopathie interstitielle à sa catégorie",
    ["Appariement"],
    ["Interstitium", "Poumon"],
    "Catégories",
    "Les PID regroupent des affections atteignant de façon diffuse l’interstitium pulmonaire (espace entre l’épithélium alvéolaire et l’endothélium) ; deux grandes catégories : PID de cause connue (médicaments : nitrofurantoïne, amiodarone, méthotrexate ; expositions professionnelles : asbestose, silicose ; pneumopathie d’hypersensibilité ; connectivites ; sarcoïdose, granulomatose la plus fréquente avec adénopathies hilaires bilatérales symétriques) et idiopathiques (fibrose pulmonaire idiopathique) ; rechercher une exposition professionnelle.",
    CEP, saisie=appariement(("Amiodarone", "Médicamenteuse"), ("Éleveur d’oiseaux", "Pneumopathie d’hypersensibilité"), ("Exposition à l’amiante", "Asbestose"), ("Bilan étiologique négatif, rayon de miel", "Fibrose pulmonaire idiopathique"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("pid-q3-int1", "210-01", "mecanismes", "Interstitium pulmonaire : définition", "unique", 2,
    "Pneumopathie interstitielle diffuse : où se situe l’interstitium pulmonaire ?",
    ["Tissu entre épithélium alvéolaire et capillaires"],
    ["Poumon", "Anatomie"],
    "Définition",
    "Les pneumopathies interstitielles diffuses regroupent des affections atteignant de façon diffuse l’interstitium pulmonaire, espace entre l’épithélium alvéolaire et l’endothélium capillaire, avec opacités bilatérales ; deux grandes catégories : de cause connue (médicaments, expositions professionnelles à rechercher toujours, pneumopathie d’hypersensibilité, sarcoïdose) et idiopathiques (fibrose pulmonaire idiopathique).",
    CEP, saisie=unique("+Tissu entre épithélium alvéolaire et capillaires", "Lumière des alvéoles et des bronchioles terminales", "Paroi des bronches de moyen calibre et leur muqueuse", "Espace entre plèvre viscérale et plèvre pariétale")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("pid-t3-sar1", "210-01", "maladies", "PID : granulomatose fréquente", "unique", 2,
    "Pneumopathies interstitielles diffuses : granulomatose la plus fréquente ?",
    ["Sarcoïdose"],
    ["Poumon", "Granulome"],
    "Granulomatose",
    "PID : atteinte de l’interstitium pulmonaire avec opacités bilatérales ; deux grandes catégories : de cause connue (médicaments, expositions professionnelles ou domestiques, infections, insuffisance cardiaque) et de cause inconnue (fibrose pulmonaire idiopathique, sarcoïdose : granulomatose la plus fréquente avec adénopathies hilaires bilatérales symétriques) ; rechercher toujours une exposition professionnelle.",
    ATS, saisie=unique("+Sarcoïdose", "Tuberculose", "Pneumopathie d’hypersensibilité", "Bérylliose")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-210-01", "210-05", "imagerie", "Pneumopathie interstitielle", "unique", 5,
    "Scanner : rayon de miel sous-pleural et basal, quel diagnostic ?",
    ["Fibrose idiopathique"],
    ["PIC", "Bronchectasies de traction"],
    "Imagerie",
    "Pneumopathie interstitielle commune : rayon de miel basal et périphérique.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Fibrose idiopathique", "Sarcoïdose", "Tuberculose miliaire", "Lymphangite")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-210-02", "210-05", "imagerie", "PID", "unique", 7,
    "Scanner d’une PID : quelle position supplémentaire aide aux bases ?",
    ["Procubitus"],
    ["Efface la gravité", "Anomalies débutantes"],
    "Geste",
    "Coupes fines sans injection.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Procubitus", "Debout", "Assis penché", "Bras le long du corps")))
C(Carte("v70-210-03", "210-05", "imagerie", "PID", "unique", 7,
    "PID : quel aspect évoque une pneumopathie d’hypersensibilité ?",
    ["Mosaïque en trois densités"],
    ["Nodules centrolobulaires flous", "Exposition aux oiseaux"],
    "Imagerie",
    "Piégeage en expiration.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Mosaïque en trois densités", "Rayon de miel basal pur", "Ballonisation", "Cavernes")))
C(Carte("v70-210-04", "210-05", "imagerie", "PID", "unique", 7,
    "PID aiguë sur fibrose connue : quel aspect nouveau au scanner ?",
    ["Verre dépoli diffus"],
    ["Exacerbation", "Aggravation en moins d’un mois"],
    "Imagerie",
    "Éliminer infection et embolie.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Verre dépoli diffus", "Plaque pleurale", "Emphysème bulleux", "Hydropneumothorax")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-210-05", "210-03", "signes", "Pneumopathie d’hypersensibilité", "unique", 7,
    "Fièvre et toux quelques heures après avoir manipulé du foin moisi : quelle maladie ?",
    ["Poumon de fermier"],
    ["Actinomycètes thermophiles", "Hiver"],
    "Sémiologie",
    "Récidive à chaque exposition.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Poumon de fermier", "Asbestose", "Byssinose", "Légionellose")))
C(Carte("v70-210-06", "210-03", "biologie", "Pneumopathie d’hypersensibilité", "unique", 7,
    "Pneumopathie d’hypersensibilité : quel rapport CD4/CD8 au lavage ?",
    ["Bas"],
    ["Lymphocytose > 30 %", "Inverse de la sarcoïdose"],
    "Biologie",
    "Formes fibrosantes moins nettes.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Bas", "Élevé", "Nul", "Identique au sang toujours")))
C(Carte("v70-210-07", "210-07", "imagerie", "PID", "unique", 7,
    "PID : quel aspect scanographique signe une fibrose pulmonaire idiopathique ?",
    ["Rayon de miel basal, sous-pleural"],
    ["Pneumopathie interstitielle commune", "Bronchectasies par traction"],
    "Imagerie",
    "Biopsie alors inutile.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Rayon de miel basal, sous-pleural", "Verre dépoli isolé", "Micronodules des sommets", "Kystes bizarres")))
C(Carte("v71-210-01", "210-02", "biologie", "Bérylliose", "unique", 11,
    "Bérylliose : quel test sanguin la distingue de la sarcoïdose ?",
    ["Test de prolifération lymphocytaire"],
    ["Granulomes identiques", "Prothésiste dentaire, aéronautique"],
    "Test",
    "Il mesure la multiplication des lymphocytes mis au contact du béryllium. L’histologie ne sépare pas les deux maladies.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Test de prolifération lymphocytaire", "Enzyme de conversion", "Interféron gamma", "Calcémie")))
C(Carte("v71-210-02", "210-02", "imagerie", "Silicose", "unique", 7,
    "Silicose : quel aspect particulier des ganglions hilaires ?",
    ["Calcifications en coquille d’œuf"],
    ["Tailleur de pierre", "Liseré périphérique"],
    "Aspect",
    "Seul le pourtour du ganglion se calcifie. On peut aussi le voir dans la sarcoïdose.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Calcifications en coquille d’œuf", "Nécrose centrale", "Aspect en gâteau", "Cavitation")))
C(Carte("v71-210-03", "210-02", "sante-publique", "Interroger le métier", "unique", 3,
    "Fibrose pulmonaire d’un retraité : quel élément du passé reconstituer ?",
    ["Exposition professionnelle"],
    ["Cursus laboris", "Latence de 20 ans"],
    "Élément",
    "Tous les emplois comptent, même brefs et anciens. La réparation en dépend.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Exposition professionnelle", "Vaccinations", "Scolarité", "Voyages récents")))
C(Carte("v71-210-04", "210-02", "maladies", "Calorifugeur", "unique", 5,
    "Calorifugeur retraité, crépitants des bases, rayons de miel : quelle maladie ?",
    ["Asbestose"],
    ["Amiante", "Tableau 30"],
    "Maladie",
    "La fibrose touche les bases. Des plaques pleurales signent souvent l’exposition.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Asbestose", "Silicose", "Bérylliose", "Sidérose")))
C(Carte("v71-210-05", "210-02", "biologie", "Granulomes et métier", "unique", 10,
    "Granulomes chez un prothésiste dentaire : quel test évoque le béryllium ?",
    ["Prolifération lymphocytaire"],
    ["Sarcoïdose mimée", "Aéronautique"],
    "Test",
    "Les lymphocytes sensibilisés se multiplient au contact du métal.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Prolifération lymphocytaire", "Dosage des IgE", "Test à la sueur", "ECA sérique")))
C(Carte("v71-210-06", "210-02", "imagerie", "Coquille d’œuf", "unique", 7,
    "Mineur de fond, ganglions en coquille d’œuf : quelle pneumoconiose ?",
    ["Silicose"],
    ["Silice cristalline", "Risque de tuberculose"],
    "Pneumoconiose",
    "Des opacités des sommets confluent en masses. Le risque de tuberculose et de cancer augmente.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Silicose", "Asbestose", "Stannose", "Bérylliose")))
C(Carte("v71-210-07", "210-02", "imagerie", "Ganglions calcifiés", "unique", 7,
    "Dans quelle pneumoconiose les ganglions des hiles ont-ils un liseré calcaire ?",
    ["Silicose"],
    ["Coquille d’œuf", "Mine, taille de pierre"],
    "Pneumoconiose",
    "Nodules des sommets, risque de tuberculose et de cancer. Tableau 25 du régime général.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Silicose", "Asbestose", "Bérylliose", "Sidérose")))
C(Carte("v71-210-08", "210-02", "imagerie", "Aspect des hiles", "unique", 8,
    "Quel aspect des calcifications ganglionnaires oriente vers la silice ?",
    ["Coquille d’œuf"],
    ["Liseré périphérique", "Sarcoïdose rarement"],
    "Aspect",
    "Le pop-corn évoque un hamartome, le rail des bronches dilatées.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Coquille d’œuf", "Pop-corn", "Rail", "Dendrites")))
C(Carte("v71-210-09", "210-05", "imagerie", "Des coupes très fines", "unique", 1,
    "Coupes millimétriques sans injection : quel examen du poumon ?",
    ["Scanner thoracique haute résolution"],
    ["Coupes millimétriques", "Sans injection"],
    "Examen",
    "L’injection est inutile, sauf doute sur une embolie.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Scanner thoracique haute résolution", "Scintigraphie pulmonaire", "Radiographie de profil", "Écho-endoscopie bronchique")))
C(Carte("v71-210-10", "210-05", "maladies", "Des bulles en rayons", "unique", 1,
    "Homme de 70 ans, crépitants velcro, kystes empilés des bases : quel diagnostic ?",
    ["Fibrose idiopathique"],
    ["Traitement antifibrosant", "Pas de cause retrouvée"],
    "Diagnostic",
    "Le pirfénidone et le nintédanib ralentissent son évolution.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Fibrose idiopathique", "Sarcoïdose", "Asbestose professionnelle", "Pneumopathie organisée")))
C(Carte("v71-210-11", "210-05", "imagerie", "Tourner le patient", "unique", 2,
    "Opacités déclives des bases, doute avec une fibrose débutante : dans quelle position refaire l’acquisition ?",
    ["Procubitus"],
    ["Effet de la pesanteur", "Opacités réversibles"],
    "Position",
    "Les opacités dues à la pesanteur disparaissent alors.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Procubitus", "Décubitus latéral", "Position assise", "Décubitus dorsal")))
C(Carte("v71-210-12", "210-05", "imagerie", "Trois gris différents", "unique", 3,
    "Poumon d’éleveur d’oiseaux au scanner : quel aspect mêle zones claires, normales et denses ?",
    ["Mosaïque en trois densités"],
    ["Piégeage expiratoire", "Verre dépoli par plages"],
    "Aspect",
    "On l’appelle aussi « signe des trois densités ».",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Mosaïque en trois densités", "Lâcher de ballons", "Bronchogramme isolé", "Croissant gazeux")))
C(Carte("v71-210-13", "210-05", "imagerie", "Une aggravation brutale", "unique", 2,
    "Exacerbation aiguë d’une fibrose pulmonaire : quelles opacités apparaissent au scanner ?",
    ["Verre dépoli diffus"],
    ["Hypoxémie en un mois", "Infection et OAP écartés"],
    "Aspect",
    "Le pronostic est sombre, avec une mortalité proche de la moitié.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Verre dépoli diffus", "Calcifications en coquille", "Bulles apicales", "Nodule spiculé")))
C(Carte("v71-210-14", "210-08", "seuils", "Dix points de souffle", "unique", 2,
    "Surveillance fonctionnelle d’une fibrose pulmonaire : quelle chute de capacité vitale forcée alerte ?",
    ["≥ 10 %"],
    ["EFR tous les trois à six mois", "Baisse de la DLCO de 15 % aussi"],
    "Seuil",
    "Une baisse de DLCO de 15 % a la même valeur.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+≥ 10 %", "≥ 1 %", "≥ 50 %", "≥ 75 %")))
C(Carte("v71-210-15", "210-03", "maladies", "Un éleveur de pigeons", "unique", 1,
    "Toux et crépitants le soir de chaque nettoyage de volière : quel diagnostic ?",
    ["Pneumopathie d’hypersensibilité"],
    ["Précipitines", "Lymphocytose alvéolaire"],
    "Diagnostic",
    "On recherche des précipitines sériques.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Pneumopathie d’hypersensibilité", "Asthme professionnel", "Silicose", "BPCO post-tabagique")))
C(Carte("v71-210-16", "210-03", "etiologies", "Un fourrage mal séché", "unique", 1,
    "Actinomycètes thermophiles inhalés à l’étable : quelle maladie donnent-ils ?",
    ["Poumon de fermier"],
    ["Éviction et masque", "Maladie professionnelle"],
    "Maladie",
    "Elle est reconnue comme maladie professionnelle.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Poumon de fermier", "Maladie des silos", "Fièvre Q", "Byssinose")))
C(Carte("v71-210-17", "210-07", "imagerie", "Des coupes d’un millimètre", "unique", 1,
    "Dyspnée d’effort, crépitants velcro, radiographie réticulaire : quel examen classe la pneumopathie ?",
    ["Scanner thoracique haute résolution"],
    ["Coupes fines sans injection", "Décubitus ventral parfois"],
    "Imagerie",
    "Les coupes sont fines et sans injection.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Scanner thoracique haute résolution", "Scintigraphie pulmonaire", "IRM cardiaque", "Radiographie en expiration")))
C(Carte("v71-210-18", "210-07", "imagerie", "Des trous d’abeille", "unique", 2,
    "Homme de 70 ans, fibrose idiopathique probable : quelle image et quelle distribution au scanner ?",
    ["Rayon de miel basal, sous-pleural"],
    ["Bronchectasies de traction", "Aspect de PIC"],
    "Aspect",
    "Des bronchectasies de traction s’y associent.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Rayon de miel basal, sous-pleural", "Verre dépoli des sommets", "Micronodules diffus", "Cavernes apicales")))
C(Carte("v71-210-19", "210-01", "mecanismes", "Entre l’air et le sang", "unique", 1,
    "Fibrose, sarcoïdose, lymphangite : quel compartiment du poumon est atteint ?",
    ["Interstitium"],
    ["DLCO abaissée", "Réticulations au scanner"],
    "Compartiment",
    "Son épaississement gêne la diffusion de l’oxygène.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Interstitium", "Grosses bronches", "Espace pleural", "Lumière alvéolaire seule")))
C(Carte("v71-210-20", "210-01", "mecanismes", "Une frontière de moins d’un micron", "unique", 3,
    "Histologie du poumon : que désigne le terme interstitium ?",
    ["Tissu entre épithélium alvéolaire et capillaires"],
    ["Fibroblastes, collagène, fibres élastiques", "Trajet des lymphatiques"],
    "Définition",
    "Il contient fibroblastes, collagène et lymphatiques.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Tissu entre épithélium alvéolaire et capillaires", "Cartilage entre bronches et trachée", "Liquide entre les deux plèvres", "Muscle autour des bronchioles")))
C(Carte("v71-210-21", "210-04", "medicaments", "Le site qui recense les poumons abîmés", "unique", 2,
    "Fibrose sous amiodarone ou nitrofurantoïne : quel site consulter pour l’imputabilité ?",
    ["Pneumotox"],
    ["Service de Dijon", "Classement par molécule"],
    "Site",
    "Il est tenu par une équipe de Dijon.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Pneumotox", "Orphanet", "Le CRAT", "Theriaque pédiatrique")))
C(Carte("v71-210-22", "210-04", "maladies", "Ne pas confondre avec une fibrose", "unique", 2,
    "Verre dépoli diffus, hypoxémie et tacrolimus : quelle infection opportuniste ?",
    ["Pneumocystose"],
    ["LBA", "Arrêt du cotrimoxazole préventif"],
    "Infection",
    "Le lavage alvéolaire fait le diagnostic.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Pneumocystose", "Candidose bronchique", "Tularémie", "Actinomycose")))
C(Carte("v71-210-23", "210-02", "prises-en-charge", "Raconter toute sa vie de travail", "unique", 2,
    "Suspicion de pneumoconiose : quel recueil est indispensable au diagnostic ?",
    ["Le cursus laboris détaillé"],
    ["Tous les postes", "Dates"],
    "Recueil",
    "La latence est de plusieurs années, parfois après la retraite.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Le cursus laboris détaillé", "Le carnet de vaccination", "L’arbre généalogique", "Le carnet alimentaire")))
C(Carte("v71-210-24", "210-02", "imagerie", "Le tailleur de pierre", "unique", 3,
    "Silicose : quel aspect scanographique des ganglions médiastinaux ?",
    ["Calcifiés en coquille d’œuf"],
    ["Mineur", "Hiles"],
    "Aspect",
    "Les micronodules prédominent aux sommets.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Calcifiés en coquille d’œuf", "Nécrosés et confluents", "Hypervasculaires", "Excavés")))
C(Carte("v71-210-25", "210-02", "imagerie", "Le bas des poumons", "unique", 3,
    "Asbestose : quelle anomalie scanographique avec plaques pleurales ?",
    ["Réticulations des bases"],
    ["Rayons de miel tardif", "Crépitants"],
    "Anomalie",
    "Des corps asbestosiques au LBA confirment l’exposition si besoin.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Réticulations des bases", "Micronodules des sommets", "Cavernes des sommets", "Kystes diffus")))
C(Carte("v71-210-26", "210-02", "imagerie", "Faux cancer du mineur", "unique", 3,
    "Silicose évoluée : que montre le scanner, à distinguer d’un cancer ?",
    ["Des masses pseudo-tumorales"],
    ["Apex", "Rétraction"],
    "Image",
    "Un TEP peut être faussement positif.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Des masses pseudo-tumorales", "Des plaques pleurales isolées", "Un pneumothorax bilatéral", "Une ligne de Kerley")))
C(Carte("v71-210-27", "210-02", "mecanismes", "Trente ans plus tard", "unique", 2,
    "Pneumoconiose : quel délai sépare l’exposition des signes ?",
    ["Une latence de plusieurs années"],
    ["Souvent après la retraite", "Cursus laboris"],
    "Délai",
    "C’est pourquoi on interroge sur les tout premiers métiers.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Une latence de plusieurs années", "Une incubation de deux jours", "Un intervalle de trois semaines", "Aucun intervalle")))
C(Carte("v71-210-28", "210-09", "biologie", "Une grange et des pigeons", "unique", 5,
    "Poumon de fermier : quel dosage confirme le contact avec l’antigène ?",
    ["Précipitines sériques"],
    ["Lymphocytose alvéolaire", "Éviction"],
    "Dosage",
    "Elles prouvent l’exposition, pas la maladie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel de pneumologie, item 210 Pneumopathies interstitielles diffuses", "https://cep.splf.fr"), saisie=unique("+Précipitines sériques", "IgE totales", "Alpha-1-antitrypsine", "Anticorps anti-centromères")))
C(Carte("v71-210-29", "210-06", "prises-en-charge", "Des images qui suffisent", "unique", 5,
    "Rayons de miel typiques à 72 ans, sans cause : que penser d’une biopsie pulmonaire ?",
    ["Non nécessaire"],
    ["Discussion multidisciplinaire", "Scanner haute résolution"],
    "Avis",
    "Le geste peut déclencher une exacerbation.",
    ("ATS/ERS/JRS/ALAT 2022 · Raghu G et al. Idiopathic Pulmonary Fibrosis (an Update) and Progressive Pulmonary Fibrosis in Adults. Am J Respir Crit Care Med 2022;205:e18-47", "https://doi.org/10.1164/rccm.202202-0399ST"), saisie=unique("+Non nécessaire", "Indispensable au traitement", "À répéter chaque année", "À faire en urgence")))
