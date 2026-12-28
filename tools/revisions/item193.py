"""Item 193 · Vascularites systémiques."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEMI = ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org")
CHCC = ("Chapel Hill 2012 · Jennette JC et al. Revised International Chapel Hill Consensus Conference Nomenclature of Vasculitides. Arthritis Rheum 2013;65:1-11", "https://doi.org/10.1002/art.37715")

LOT = Lot(items=[193], theme={193: "rhumato"}, icone={193: "immune"}, etiquette={193: "Vascularites"})
C = LOT.cartes.append

C(Carte("vasc-definition", "193-01", "maladies", "Définition d’une vascularite", "single", 1,
    "Comment définit-on une vascularite ?",
    ["Inflammation de la paroi des vaisseaux"],
    ["Vaisseau", "Ischémie"],
    "Définition",
    "Une vascularite est une maladie caractérisée par une inflammation de la paroi des vaisseaux sanguins (artères, capillaires, veines), avec infiltrat inflammatoire et souvent nécrose, entraînant sténose ou occlusion (ischémie, infarctus), anévrysme ou rupture (hémorragie). Elle peut être primitive ou secondaire (infection, cancer, médicament, connectivite). Les manifestations dépendent de la taille et du siège des vaisseaux atteints.",
    CEMI, saisie=unique("+Inflammation de la paroi d’un vaisseau", "Thrombose veineuse récidivante idiopathique", "Athérosclérose diffuse", "Spasme artériel réversible")))
C(Carte("vasc-types", "193-02", "maladies", "Classification de Chapel Hill", "match", 2,
    "Associez chaque vascularite à la taille des vaisseaux atteints.",
    ["Artérite à cellules géantes → gros vaisseaux"],
    ["Taille", "ANCA"],
    "Principaux types",
    "Classification de Chapel Hill 2012. Gros vaisseaux : artérite à cellules géantes (Horton), artérite de Takayasu. Vaisseaux de moyen calibre : périartérite noueuse (PAN), maladie de Kawasaki. Petits vaisseaux associés aux ANCA : granulomatose avec polyangéite (Wegener), polyangéite microscopique, granulomatose éosinophilique avec polyangéite (Churg-Strauss). Petits vaisseaux à complexes immuns : vascularite à IgA (purpura rhumatoïde), cryoglobulinémique, anti-MBG. Vaisseaux de taille variable : maladie de Behçet.",
    CHCC, saisie=appariement(("Artérite à cellules géantes", "Gros vaisseaux"), ("Périartérite noueuse", "Vaisseaux de moyen calibre"), ("Polyangéite microscopique", "Petits vaisseaux, ANCA"), ("Vascularite à IgA", "Petits vaisseaux, complexes immuns"), ("Maladie de Behçet", "Vaisseaux de taille variable"))))
C(Carte("vasc-signes", "193-03", "signes", "Signes évocateurs de vascularite", "multi", 1,
    "Quels signes doivent faire évoquer une vascularite systémique ?",
    ["Purpura vasculaire, mononévrite multiple, glomérulonéphrite, AEG"],
    ["Multisystémique", "Neuropathie"],
    "Signes évocateurs",
    "Évoquer une vascularite devant une atteinte multisystémique avec signes généraux (fièvre, amaigrissement, asthénie) et syndrome inflammatoire, et surtout : purpura vasculaire, mononévrite multiple (déficits sensitivomoteurs asymétriques des troncs nerveux), glomérulonéphrite (hématurie, protéinurie, insuffisance rénale), hémorragie intra-alvéolaire, arthralgies et myalgies, livedo, nodules sous-cutanés, ulcérations ou nécroses digitales, douleurs abdominales (ischémie mésentérique), sinusite chronique croûteuse, asthme tardif avec hyperéosinophilie (EGPA), claudication de la mâchoire et céphalées (Horton).",
    CEMI, saisie=multiple("+Purpura vasculaire", "+Mononévrite multiple", "+Hématurie avec protéinurie", "+Hémorragie intra-alvéolaire", "Polyneuropathie longueur-dépendante isolée du diabétique", "Acné")))
C(Carte("vasc-differentiels", "193-04", "maladies", "Diagnostics différentiels des vascularites", "multi", 2,
    "Quels diagnostics éliminer avant de retenir une vascularite primitive ?",
    ["Endocardite, emboles de cholestérol, SAPL, cancer"],
    ["Infection", "Pseudo-vascularite"],
    "Diagnostics différentiels",
    "Avant de retenir une vascularite primitive (et d’introduire des immunosuppresseurs), éliminer : endocardite infectieuse (hémocultures, échocardiographie : purpura, glomérulonéphrite, emboles), emboles de cholestérol (après geste endovasculaire ou anticoagulation : livedo, orteils pourpres, éosinophilie, insuffisance rénale), syndrome des antiphospholipides, myxome de l’oreillette, infections virales (VHB, VHC, VIH), cancers et hémopathies (vascularites paranéoplasiques), toxiques et médicaments (cocaïne lévamisolée, propylthiouracile), connectivites (lupus).",
    CEMI, saisie=multiple("+Endocardite infectieuse", "+Emboles de cholestérol", "+Syndrome des antiphospholipides", "+Myxome de l’oreillette", "Lymphangite carcinomateuse pulmonaire isolée", "Migraine")))
C(Carte("vasc-organes", "193-05", "imagerie", "Organes cibles et outils diagnostiques", "match", 2,
    "Associez chaque vascularite à l’examen qui en apporte la preuve.",
    ["Horton → biopsie d’artère temporale"],
    ["Biopsie", "Angiographie"],
    "Organes cibles et moyens diagnostiques",
    "La preuve repose sur l’histologie d’un organe atteint accessible (peau, nerf et muscle, rein, artère temporale, muqueuse nasale) ou sur l’imagerie vasculaire. Horton : biopsie d’artère temporale (panartérite granulomateuse avec cellules géantes) ou écho-Doppler (signe du halo), TEP-TDM pour l’aortite. Takayasu : angioscanner ou angio-IRM de l’aorte et de ses branches. PAN : biopsie neuromusculaire, angiographie (microanévrysmes rénaux et digestifs). Vascularites à ANCA : biopsie rénale (glomérulonéphrite nécrosante pauci-immune à croissants), ORL. Vascularite à IgA : biopsie cutanée avec dépôts d’IgA.",
    CEMI, saisie=appariement(("Artérite à cellules géantes", "Biopsie d’artère temporale"), ("Artérite de Takayasu", "Angioscanner de l’aorte et des troncs supra-aortiques"), ("Périartérite noueuse", "Microanévrysmes à l’angiographie"), ("Polyangéite microscopique", "Biopsie rénale à croissants"))))
C(Carte("vasc-purpura", "193-06", "signes", "Purpura vasculaire", "multi", 1,
    "Quelles caractéristiques distinguent un purpura vasculaire d’un purpura thrombopénique ?",
    ["Infiltré, palpable, déclive, polymorphe"],
    ["Palpation", "Déclive"],
    "Purpura vasculaire",
    "Le purpura vasculaire est infiltré (palpable), prédominant aux zones déclives (membres inférieurs, chevilles), aggravé par l’orthostatisme, polymorphe (pétéchies, papules, nodules, éléments nécrotiques ou bulleux), évoluant par poussées successives d’âges différents, ne s’effaçant pas à la vitropression, sans atteinte muqueuse hémorragique, avec plaquettes normales. Le purpura thrombopénique est plan, non infiltré, diffus, avec ecchymoses et bulles hémorragiques muqueuses. Histologie : vascularite leucocytoclasique.",
    CEMI, saisie=multiple("+Infiltré à la palpation", "+Prédominant aux membres inférieurs", "+Polymorphe avec éléments nécrotiques", "+Évoluant par poussées", "Bulles hémorragiques buccales", "Plat, non palpable, pétéchial diffus")))
C(Carte("vasc-purpura-photo", "193-07", "signes", "Reconnaître un purpura vasculaire", "single", 2,
    "Lésions pourpres palpables des chevilles, en poussées, plaquettes normales : diagnostic ?",
    ["Purpura vasculaire"],
    ["Plaquettes normales", "Palpable"],
    "Atteinte des petits vaisseaux",
    "Des lésions purpuriques palpables, en relief, prédominant aux chevilles et aux jambes, avec des éléments d’âges différents et parfois des pétéchies confluentes ou une nécrose centrale, chez un patient à plaquettes normales, correspondent à un purpura vasculaire. Chez l’enfant, il évoque une vascularite à IgA (purpura rhumatoïde) ; chez l’adulte, une cryoglobulinémie, une vascularite à ANCA ou à IgA, une endocardite ou une vascularite médicamenteuse. Bilan : BU (atteinte rénale), créatinine, biopsie cutanée avec immunofluorescence.",
    CEMI, saisie=unique("+Purpura vasculaire", "Purpura thrombopénique immunologique", "Purpura sénile de Bateman", "Ecchymoses traumatiques")))
C(Carte("vasc-examens", "193-08", "biologie", "Bilan devant une suspicion de vascularite", "multi", 2,
    "Quels examens réaliser en première intention devant une suspicion de vascularite ?",
    ["NFS, CRP, créatinine, BU, hémocultures, sérologies"],
    ["Retentissement", "Infection"],
    "Examens à réaliser",
    "Bilan d’extension et de retentissement : NFS (éosinophilie), CRP, créatininémie, bandelette urinaire puis protéinurie et sédiment (hématurie, cylindres), bilan hépatique, CPK, radiographie ou scanner thoracique, ECG et échocardiographie selon le contexte, ENMG si atteinte neurologique. Diagnostic différentiel et étiologique : hémocultures, sérologies VHB, VHC, VIH. Examens immunologiques orientés. Une bandelette urinaire est indispensable chez tout patient suspect (glomérulonéphrite asymptomatique).",
    CEMI, saisie=multiple("+Bandelette urinaire", "+Créatininémie", "+Hémocultures", "+Sérologies VHB, VHC et VIH", "Coloscopie", "Échographie thyroïdienne")))
C(Carte("vasc-immuno", "193-09", "biologie", "Examens immunologiques des vascularites", "match", 2,
    "Associez chaque examen immunologique à la vascularite qu’il oriente.",
    ["Anti-PR3 → granulomatose avec polyangéite"],
    ["ANCA", "Cryoglobuline"],
    "Examens immunologiques",
    "ANCA (immunofluorescence et ELISA) : anti-PR3 (aspect cytoplasmique, c-ANCA) dans la granulomatose avec polyangéite ; anti-MPO (aspect périnucléaire, p-ANCA) dans la polyangéite microscopique et la moitié des EGPA. Cryoglobulinémie (prélèvement à 37 °C) avec complément abaissé (C4 effondré) : vascularite cryoglobulinémique, souvent liée au VHC. Anticorps anti-membrane basale glomérulaire : maladie anti-MBG (Goodpasture). Facteur rhumatoïde, anticorps antinucléaires selon le contexte.",
    CEMI, saisie=appariement(("ANCA anti-PR3", "Granulomatose avec polyangéite"), ("ANCA anti-MPO", "Polyangéite microscopique"), ("Cryoglobuline avec C4 effondré", "Vascularite cryoglobulinémique"), ("Anticorps anti-MBG", "Syndrome de Goodpasture"))))
C(Carte("vasc-pec", "193-10", "prises-en-charge", "Principes de traitement des vascularites", "truefalse", 2,
    "Traitement des vascularites systémiques : vrai ou faux ?",
    ["Corticoïdes ± immunosuppresseur selon la gravité"],
    ["Induction", "Entretien"],
    "Principes de prise en charge",
    "Traitement adapté au type et à la gravité : corticothérapie (bolus puis voie orale), associée dans les formes graves à un immunosuppresseur d’induction (rituximab ou cyclophosphamide pour les vascularites à ANCA), puis traitement d’entretien (rituximab, azathioprine) pour limiter les rechutes. Vascularite secondaire : traiter la cause (antiviraux dans la PAN liée au VHB, arrêt du médicament). Échanges plasmatiques dans la maladie anti-MBG. Mesures associées : prévention de la pneumocystose (cotrimoxazole), de l’ostéoporose, vaccinations, éducation, ALD.",
    CEMI, saisie=vrai_faux("V Les formes graves associent corticoïdes et immunosuppresseur", "V La PAN liée au VHB se traite par antiviral | La PAN liée au VHB se traite par immunosuppresseurs", "V Une prophylaxie de la pneumocystose est associée | Une prophylaxie de la pneumocystose est inutile", "F Les corticoïdes suffisent dans les formes graves", "F Le traitement s’arrête dès la rémission sans entretien | Un traitement d’entretien suit la rémission")))
C(Carte("vasc-pronostic", "193-11", "scores", "Facteurs pronostiques des vascularites", "multi", 3,
    "Quels éléments du Five Factor Score sont de mauvais pronostic ?",
    ["Âge > 65 ans, cardiaque, rénal, digestif"],
    ["FFS", "Âge"],
    "Facteurs pronostiques",
    "Five Factor Score révisé (2009) pour PAN, polyangéite microscopique, EGPA et GPA : âge > 65 ans, insuffisance cardiaque, insuffisance rénale (créatinine > 150 µmol/L), atteinte digestive grave, et absence d’atteinte ORL (pour GPA et EGPA). Chaque item compte un point ; un score ≥ 1 justifie un immunosuppresseur. Autres éléments de gravité : hémorragie intra-alvéolaire, atteinte neurologique centrale, atteinte ophtalmique (Horton : cécité). Les rechutes sont fréquentes dans les vascularites à ANCA (surtout anti-PR3).",
    CEMI, saisie=multiple("+Âge supérieur à 65 ans", "+Insuffisance cardiaque", "+Créatininémie supérieure à 150 µmol/L", "+Atteinte digestive grave", "Présence d’une atteinte ORL", "Âge inférieur à 40 ans")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "vasc-definition": "edn-193-01-v58",
    "vasc-pec": "edn-193-10-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("vasc-v-mono", "193-03", "signes", "Signes évocateurs de vascularite", "single", 5,
    "AEG, purpura des jambes, déficit du sciatique poplité externe puis du nerf ulnaire : atteinte ?",
    ["Mononévrite multiple"],
    ["Nerfs", "Asymétrique", "Ischémie"],
    "Atteinte successive",
    "Signes évocateurs de vascularite : altération de l’état général, purpura vasculaire, mononévrite multiple (atteinte asymétrique et successive de troncs nerveux), glomérulonéphrite, hémorragie alvéolaire, nodules, livedo, ischémie digitale. Confirmation histologique si possible.",
    CEMI, saisie=unique("+Mononévrite multiple", "Polyneuropathie longueur-dépendante", "Syndrome de Guillain-Barré", "Sclérose latérale amyotrophique")))
C(Carte("vasc-v-purp", "193-06", "signes", "Purpura vasculaire", "truefalse", 5,
    "Examen d’un purpura vasculaire : vrai ou faux ?",
    ["Infiltré, déclive, polymorphe"],
    ["Palpation", "Jambes", "Vaisseau"],
    "Inflammation pariétale",
    "Purpura vasculaire : infiltré (palpable), prédominant aux zones déclives, polymorphe (pétéchies, nécrose), évoluant par poussées, sans thrombopénie. Le purpura thrombopénique est plan, non infiltré, avec ecchymoses et saignements muqueux possibles.",
    CEMI, saisie=vrai_faux("V Il est infiltré à la palpation | Il est plan à la palpation",
                           "V Il prédomine aux membres inférieurs | Il prédomine au visage",
                           "V La numération plaquettaire est normale | La numération plaquettaire est effondrée")))
C(Carte("vasc-w-mono", "193-03", "signes", "Signes évocateurs de vascularite", "single", 6,
    "Signe neurologique très évocateur de vascularite systémique ?",
    ["Mononeuropathie multiple"],
    ["Asymétrique", "Nerfs périphériques", "Déficit"],
    "Atteinte du système nerveux périphérique",
    "Évocateurs de vascularite : AEG, purpura vasculaire, mononeuropathie multiple, glomérulonéphrite, hémorragie alvéolaire, nodules sous-cutanés, ischémie digitale, signes ORL.",
    CEMI, saisie=unique("+Mononeuropathie multiple", "Tremblement de repos", "Syndrome extrapyramidal", "Hémianopsie latérale homonyme isolée")))
C(Carte("vasc-w-purp", "193-06", "signes", "Purpura vasculaire", "single", 6,
    "Purpura vasculaire : caractéristique à l’examen ?",
    ["Infiltré, palpable"],
    ["Déclive", "Poussées", "Plaquettes normales"],
    "Palpation",
    "Purpura vasculaire : infiltré (palpable), déclive, en poussées, polymorphe (nécrotique), plaquettes normales. Purpura thrombopénique : plan, non infiltré, avec saignements muqueux.",
    CEMI, saisie=unique("+Infiltré, palpable", "Plan, non infiltré", "Avec bulles hémorragiques buccales", "Localisé au visage avec plaquettes basses")))
C(Carte("vasc-w-def", "193-01", "maladies", "Définition des vascularites", "single", 6,
    "Classification des vascularites systémiques : critère principal de Chapel Hill ?",
    ["Taille des vaisseaux atteints"],
    ["Gros", "Moyens", "Petits"],
    "Calibre",
    "Chapel Hill 2012 : classement selon la taille des vaisseaux (gros : Takayasu, Horton ; moyens : PAN, Kawasaki ; petits : ANCA, immuns complexes).",
    CHCC, saisie=unique("+Taille des vaisseaux atteints", "Âge du patient", "Présence d’ANCA", "Gravité selon le Five Factor Score révisé")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("vasc-y-sg1", "193-03", "signes", "Mononeuropathie multiple", "truefalse", 5,
    "Mononeuropathie multiple : vrai ou faux ?",
    ["Vrai"],
    ["Asymétrie", "Troncs", "Successive"],
    "Neurologie",
    "Mononeuropathie multiple : atteinte successive de troncs nerveux, déficits sensitivomoteurs asymétriques, très évocatrice de vascularite systémique ; confirmation histologique si possible (biopsie neuromusculaire).",
    CEMI, saisie=vrai_faux("V Les déficits sont asymétriques | Les déficits sont symétriques et distaux",
                         "V Les troncs nerveux sont atteints successivement | L’atteinte est d’emblée médullaire",
                         "V Elle évoque une vascularite | Elle élimine une vascularite")))
C(Carte("vasc-y-sg2", "193-03", "signes", "Orientation selon les signes", "match", 5,
    "Associez le signe à la vascularite évoquée.",
    ["Sinusite croûteuse : granulomatose avec polyangéite", "Asthme tardif et éosinophilie : granulomatose éosinophilique"],
    ["ORL", "Éosinophiles", "ANCA"],
    "Orientation",
    "Sinusite chronique croûteuse, atteinte pulmonaire et rénale : granulomatose avec polyangéite. Asthme tardif avec hyperéosinophilie : granulomatose éosinophilique avec polyangéite. Mononévrite et AEG : périartérite noueuse.",
    CHCC, saisie=appariement(("Sinusite chronique croûteuse", "Granulomatose avec polyangéite"), ("Asthme tardif avec hyperéosinophilie", "Granulomatose éosinophilique avec polyangéite"), ("Mononévrite multiple et hépatite B", "Périartérite noueuse"))))
C(Carte("vasc-y-sg3", "193-03", "signes", "Atteinte multisystémique", "multi", 4,
    "Signes généraux et d’organe faisant évoquer une vascularite ?",
    ["Altération de l’état général", "Syndrome inflammatoire", "Insuffisance rénale avec hématurie", "Purpura infiltré"],
    ["Rein", "Peau", "Inflammation"],
    "Multisystémique",
    "Évoquer une vascularite devant une atteinte multisystémique avec signes généraux : altération de l’état général, fièvre, syndrome inflammatoire, purpura infiltré, mononévrite multiple, glomérulonéphrite (insuffisance rénale, hématurie), atteinte ORL ou pulmonaire.",
    CEMI, saisie=multiple("+Altération de l’état général", "+Syndrome inflammatoire", "+Insuffisance rénale avec hématurie", "Hypertension isolée", "Hypothyroïdie isolée", "Myopie")))
C(Carte("vasc-y-sg4", "193-03", "biologie", "Confirmation d’une vascularite", "single", 5,
    "Suspicion de vascularite des petits vaisseaux : examen de confirmation ?",
    ["Biopsie d’un organe atteint"],
    ["Histologie", "Peau", "Rein"],
    "Preuve",
    "La confirmation est histologique si possible : biopsie d’un organe atteint (peau, nerf et muscle, rein), complétée par les ANCA.",
    CEMI, saisie=unique("+Biopsie d’un organe atteint", "Scintigraphie osseuse", "Électrocardiogramme", "Échographie thyroïdienne et cervicale bilatérale")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("vasc-h-def1", "193-01", "maladies", "Vascularites : classification", "single", 5,
    "Granulomatose avec polyangéite : taille des vaisseaux atteints ?",
    ["Petits vaisseaux"],
    ["Chapel Hill", "ANCA"],
    "Classification",
    "Vascularite : inflammation de la paroi vasculaire. Chapel Hill 2012 classe selon la taille : gros vaisseaux (Horton, Takayasu), moyens (périartérite noueuse, Kawasaki), petits (vascularites à ANCA, à complexes immuns). Les manifestations dépendent de la taille atteinte.",
    CHCC, saisie=unique("+Petits vaisseaux", "Gros vaisseaux", "Vaisseaux de moyen calibre", "Veines profondes")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("vasc-f-pur1", "193-06", "signes", "Purpura vasculaire : muqueuses", "single", 6,
    "Purpura vasculaire : atteinte muqueuse attendue ?",
    ["Absente en général"],
    ["Bouche", "Thrombopénie"],
    "Distinction",
    "Purpura vasculaire : infiltré, palpable, déclive, polymorphe, évoluant par poussées successives d’éléments d’âges différents, sans atteinte muqueuse hémorragique ; le purpura thrombopénique est plan, non infiltré, avec saignements muqueux possibles (bulles buccales).",
    CEMI, saisie=unique("+Absente en général", "Bulles hémorragiques buccales", "Épistaxis abondantes", "Gingivorragies")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("vasc-n-dif2", "193-04", "maladies", "Emboles de cholestérol", "single", 5,
    "Orteils pourpres et insuffisance rénale après coronarographie : diagnostic ?",
    ["Emboles de cholestérol"],
    ["Livedo", "Éosinophilie"],
    "Diagnostic",
    "Après geste endovasculaire : orteils pourpres, livedo, insuffisance rénale, éosinophilie → emboles de cholestérol, à distinguer d’une vascularite.",
    CEMI, saisie=unique("+Emboles de cholestérol", "Polyartérite noueuse", "Néphropathie aux produits iodés", "Cryoglobulinémie")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("vasc-m-ex1", "193-08", "biologie", "Bilan d’une vascularite", "multiple", 5,
    "Suspicion de vascularite : examens ?",
    ["ANCA", "Bandelette urinaire", "Biopsie", "Cryoglobulinémie"],
    ["Extension", "Immunologie"],
    "Bilan",
    "Bilan : NFS, CRP, créatinine, bandelette urinaire et protéinurie, bilan hépatique ; examens immunologiques orientés (ANCA, cryoglobulinémie, complément, sérologies VHB, VHC, VIH) ; bilan d’extension (scanner thoracique, ENMG si atteinte neurologique, échocardiographie selon le contexte) ; preuve histologique (biopsie).",
    CEMI, saisie=multiple("+ANCA", "+Bandelette urinaire", "+Biopsie", "+Cryoglobulinémie", "Scintigraphie osseuse", "Électroencéphalogramme")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("vasc-r-pre1", "193-05", "biologie", "Preuve des vascularites", "match", 5,
    "Associer vascularite et moyen diagnostique",
    ["Associer"],
    ["Histologie", "Organe"],
    "Moyens",
    "La preuve repose sur l’histologie d’un organe atteint accessible ou sur l’imagerie vasculaire : granulomatose avec polyangéite : biopsie de muqueuse nasale ou rénale (glomérulonéphrite nécrosante pauci-immune à croissants) ; vascularite à IgA : biopsie cutanée avec dépôts d’IgA ; Takayasu : angio-IRM de l’aorte ; artérite à cellules géantes : biopsie d’artère temporale ou écho-doppler.",
    CEMI, saisie=appariement(("Vascularite à IgA", "Biopsie cutanée"), ("Takayasu", "Angio-IRM aortique"), ("Granulomatose avec polyangéite", "Biopsie nasale"), ("Artérite à cellules géantes", "Biopsie temporale"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("vasc-t-imm1", "193-09", "biologie", "Immunologie des vascularites", "match", 4,
    "Vascularite : examen immunologique ?",
    ["Appariement"],
    ["Fluorescence", "ELISA"],
    "Examens",
    "ANCA : aspect cytoplasmique (c-ANCA, anti-PR3 : granulomatose avec polyangéite), aspect périnucléaire (p-ANCA, anti-MPO : polyangéite microscopique, la moitié des EGPA). Anticorps anti-membrane basale glomérulaire (Goodpasture). Cryoglobulinémie (prélèvement à 37 °C). Complément, anticorps antinucléaires selon le contexte.",
    CEMI, saisie=appariement(("Anti-PR3", "Granulomatose avec polyangéite"), ("Anti-MPO", "Polyangéite microscopique"), ("Anti-MBG", "Goodpasture"), ("Prélèvement à 37 °C", "Cryoglobuline"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("vasc-o-ffs1", "193-11", "scores", "Five Factor Score révisé", "multiple", 4,
    "Five Factor Score révisé (2011) : items ?",
    ["Âge > 65 ans", "Insuffisance rénale", "Atteinte cardiaque", "Atteinte digestive grave"],
    ["Pronostic", "Vascularite"],
    "FFS",
    "FFS 2011 : âge > 65 ans, insuffisance cardiaque, atteinte digestive grave, insuffisance rénale (créatinine > 150 µmol/L), absence d’atteinte ORL (pour GPA et EGPA) ; chaque item compte un point ; un score ≥ 1 justifie un immunosuppresseur. Autres facteurs de gravité : hémorragie intra-alvéolaire, atteinte neurologique centrale.",
    CEMI, saisie=multiple("+Âge > 65 ans", "+Insuffisance rénale", "+Atteinte cardiaque", "+Atteinte digestive grave", "Purpura vasculaire", "Arthralgies")))
C(Carte("vasc-o-ffs2", "193-11", "scores", "FFS et traitement", "unique", 4,
    "Vascularite nécrosante, FFS = 1 : traitement ?",
    ["Corticoïdes et immunosuppresseur"],
    ["Pronostic", "Cyclophosphamide"],
    "Décision",
    "Un FFS ≥ 1 justifie l’association corticoïdes et immunosuppresseur (cyclophosphamide ou rituximab) ; les rechutes sont fréquentes dans les vascularites à ANCA, d’où un traitement d’entretien.",
    CEMI, saisie=unique("+Corticoïdes et immunosuppresseur", "Abstention thérapeutique et surveillance clinique", "AINS en monothérapie", "Colchicine au long cours")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("vasc-i-pur1", "193-07", "signes", "Purpura vasculaire : aspect", "multiple", 4,
    "Purpura vasculaire : caractéristiques ?",
    ["Infiltré à la palpation", "Prédominant aux chevilles", "Éléments d’âges différents", "Nécrose centrale possible"],
    ["Plaquettes normales", "Biopsie"],
    "Vascularite",
    "Purpura vasculaire, chez un patient à plaquettes normales : infiltré, palpable, prédominant aux membres inférieurs et aux chevilles, déclive, en poussées avec éléments d’âges différents, parfois pétéchies confluentes, nécrose centrale. Biopsie cutanée avec immunofluorescence (IgA dans la vascularite à IgA).",
    CEMI, saisie=multiple("+Infiltré à la palpation", "+Prédominant aux chevilles", "+Éléments d’âges différents", "+Nécrose centrale possible", "Thrombopénie profonde", "Hémorragies muqueuses")))
C(Carte("vasc-i-pur2", "193-07", "biologie", "Purpura vasculaire : biopsie", "unique", 4,
    "Purpura vasculaire : examen de confirmation ?",
    ["Biopsie avec immunofluorescence"],
    ["IgA", "Lésion récente"],
    "Histologie",
    "Biopsie cutanée d’une lésion récente avec immunofluorescence directe : vascularite leucocytoclasique, dépôts d’IgA (vascularite à IgA) ou de C3 et IgM (cryoglobulinémie).",
    CEMI, saisie=unique("+Biopsie avec immunofluorescence", "Myélogramme", "Capillaroscopie", "Échographie-doppler artérielle des membres")))
C(Carte("vasc-i-typ1", "193-02", "maladies", "Vascularites : classification", "match", 4,
    "Vascularite et calibre : appariez.",
    ["Appariement"],
    ["Chapel Hill", "Classification"],
    "Calibre",
    "Classification de Chapel Hill 2012 : gros vaisseaux (Horton, Takayasu) ; moyens vaisseaux (périartérite noueuse, Kawasaki) ; petits vaisseaux associés aux ANCA (granulomatose avec polyangéite, polyangéite microscopique, granulomatose éosinophilique avec polyangéite ex-Churg-Strauss) ou à complexes immuns (vascularite à IgA ex-purpura rhumatoïde, cryoglobulinémique).",
    CHCC, saisie=appariement(("Artérite de Takayasu", "Gros vaisseaux"), ("Périartérite noueuse", "Moyens vaisseaux"), ("Granulomatose avec polyangéite", "Petits vaisseaux, ANCA"), ("Vascularite à IgA", "Petits vaisseaux, complexes immuns"))))
C(Carte("vasc-i-typ2", "193-02", "maladies", "Vascularites à ANCA", "multiple", 4,
    "Vascularites associées aux ANCA ?",
    ["Granulomatose avec polyangéite", "Polyangéite microscopique", "Granulomatose éosinophilique avec polyangéite"],
    ["Petits vaisseaux", "Chapel Hill"],
    "ANCA",
    "Vascularites des petits vaisseaux associées aux ANCA : granulomatose avec polyangéite (Wegener), polyangéite microscopique, granulomatose éosinophilique avec polyangéite (Churg-Strauss). La vascularite à IgA et cryoglobulinémique sont à complexes immuns.",
    CHCC, saisie=multiple("+Granulomatose avec polyangéite", "+Polyangéite microscopique", "+Granulomatose éosinophilique avec polyangéite", "Vascularite à IgA", "Maladie de Kawasaki")))
C(Carte("vasc-i-typ3", "193-02", "maladies", "Ancien nom : Churg-Strauss", "unique", 3,
    "Nom actuel du syndrome de Churg-Strauss ?",
    ["Granulomatose éosinophilique avec polyangéite"],
    ["Asthme", "Éosinophilie"],
    "Nomenclature",
    "Chapel Hill 2012 : Churg-Strauss = granulomatose éosinophilique avec polyangéite (asthme, hyperéosinophilie) ; Wegener = granulomatose avec polyangéite ; purpura rhumatoïde = vascularite à IgA.",
    CHCC, saisie=unique("+Granulomatose éosinophilique avec polyangéite", "Polyangéite microscopique", "Vascularite à IgA", "Périartérite noueuse")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("vasc-l-trt1", "193-10", "prises-en-charge", "Traitement des vascularites", "match", 4,
    "Situation et traitement : appariez.",
    ["Appariement"],
    ["Vaisseaux", "Immunosuppression"],
    "Principes",
    "Vascularites systémiques graves : corticoïdes associés à un immunosuppresseur (rituximab ou cyclophosphamide pour les vascularites à ANCA), puis entretien pour limiter les rechutes. Échanges plasmatiques dans la maladie anti-MBG. Vascularite secondaire : traiter la cause (arrêt du médicament, traitement antiviral pour l’hépatite B ou C).",
    CEMI, saisie=appariement(("Maladie anti-MBG", "Échanges plasmatiques"), ("Vascularite à ANCA grave", "Rituximab ou cyclophosphamide"), ("Vascularite médicamenteuse", "Arrêt du médicament"), ("Vascularite liée au VHC", "Antiviral"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("vasc-n2-cal1", "193-01", "maladies", "Classification des vascularites", "match", 3,
    "Calibre des vaisseaux et vascularite : appariez.",
    ["Appariement"],
    ["Vaisseau", "Calibre"],
    "Chapel Hill",
    "Vascularite = inflammation de la paroi vasculaire entraînant sténose, occlusion ou anévrisme ; primitive ou secondaire. Gros vaisseaux : artérite à cellules géantes, Takayasu. Moyens : périartérite noueuse, Kawasaki. Petits (capillaires) : vascularites à ANCA, à immuns complexes (IgA, cryoglobulinémie).",
    CHCC, saisie=appariement(("Gros vaisseaux", "Takayasu"), ("Moyens vaisseaux", "Périartérite noueuse"), ("Petits vaisseaux", "Purpura rhumatoïde"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("vasc-w2-bil1", "193-08", "biologie", "Bilan d’une vascularite", "multiple", 3,
    "Suspicion de vascularite : examens à réaliser ?",
    ["ANCA, cryoglobulinémie, complément", "Créatinine, protéinurie, sédiment urinaire", "Sérologies VHB, VHC, VIH", "Biopsie d’un organe atteint"],
    ["Vaisseaux", "Inflammation"],
    "Bilan",
    "Suspicion de vascularite : bilan inflammatoire, créatinine, bandelette, protéinurie et sédiment urinaire, bilan hépatique ; examens immunologiques orientés (ANCA, cryoglobulinémie, complément, AAN, sérologies VHB, VHC, VIH) ; bilan d’extension (scanner thoracique, ENMG si atteinte neurologique, échocardiographie selon le contexte) ; preuve histologique par biopsie d’un organe atteint.",
    CEMI, saisie=multiple("+ANCA, cryoglobulinémie, complément", "+Créatinine, protéinurie, sédiment urinaire", "+Sérologies VHB, VHC, VIH", "+Biopsie d’un organe atteint", "Myélogramme de principe", "Dosage de la TSH seul")))

# --- couverture 2026-12 (vague 31) ---

# --- couverture 2026-12 (vague 33) ---
C(Carte("vasc-a3-gc1", "193-01", "maladies", "Vascularite des gros vaisseaux", "unique", 2,
    "Vascularite des gros vaisseaux du sujet de plus de 50 ans ?",
    ["Artérite à cellules géantes"],
    ["Chapel", "Paroi"],
    "Gros",
    "Vascularite : inflammation de la paroi des vaisseaux ; classification de Chapel Hill selon la taille : gros (artérite à cellules géantes, Takayasu), moyens (périartérite noueuse, Kawasaki), petits (ANCA, immuns complexes). Elle peut être primitive ou secondaire (infections, médicaments, cancers).",
    CHCC, saisie=unique("+Artérite à cellules géantes", "Périartérite noueuse", "Granulomatose avec polyangéite", "Vascularite à IgA")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("vasc-b3-orth1", "193-06", "signes", "Purpura vasculaire : topographie", "multiple", 2,
    "Purpura vasculaire : caractéristiques cliniques ?",
    ["Aggravé par l’orthostatisme", "Ne s’efface pas à la vitropression", "Infiltré à la palpation"],
    ["Purpura", "Peau"],
    "Aspect",
    "Purpura vasculaire (vascularite leucocytoclasique) : infiltré, palpable, déclive, aggravé par l’orthostatisme, polymorphe (pétéchies, nécrose), ne s’effaçant pas à la vitropression, sans atteinte muqueuse hémorragique ; le purpura thrombopénique est plan, avec saignements muqueux possibles (bulles buccales).",
    CEMI, saisie=multiple("+Aggravé par l’orthostatisme", "+Ne s’efface pas à la vitropression", "+Infiltré à la palpation", "Bulles hémorragiques buccales", "Effacé à la vitropression")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("vasc-c3-emb1", "193-04", "etiologies", "Emboles de cholestérol : contexte", "multiple", 3,
    "Emboles de cholestérol : signes évocateurs ?",
    ["Orteils pourpres", "Insuffisance rénale", "Éosinophilie"],
    ["Artère", "Peau"],
    "Signes",
    "Avant de retenir une vascularite primitive et d’introduire des immunosuppresseurs, éliminer endocardite, emboles de cholestérol (après geste endovasculaire ou anticoagulation : orteils pourpres, livedo, insuffisance rénale, éosinophilie), vascularites médicamenteuses, infectieuses (VHB, VHC), vascularites paranéoplasiques, myxome.",
    CEMI, saisie=multiple("+Orteils pourpres", "+Insuffisance rénale", "+Éosinophilie", "Anticorps antinucléaires élevés", "Hypocalcémie")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("vasc-e3-pv1", "193-07", "signes", "Purpura vasculaire : aspect", "multiple", 2,
    "Purpura vasculaire : aspect clinique typique ?",
    ["Infiltré", "Déclive", "Évolution par poussées"],
    ["Peau", "Vaisseaux"],
    "Aspect",
    "Purpura vasculaire (vascularite des petits vaisseaux) : purpura infiltré (palpable), déclive (membres inférieurs, chevilles), en poussées, parfois nécrotique, polymorphe (pétéchies, papules, nodules, livedo), plaquettes normales ; confirmation par biopsie cutanée avec immunofluorescence (IgA dans la vascularite à IgA).",
    CEMI, saisie=multiple("+Infiltré", "+Déclive", "+Évolution par poussées", "Disparaît à la vitropression", "Bulles hémorragiques buccales")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("vasc-f3-anca1", "193-01", "biologie", "Vascularites : ANCA", "match", 3,
    "Vascularite et ANCA associés : appariez.",
    ["Appariement"],
    ["Vaisseaux", "Anticorps"],
    "Auto-immunité",
    "Vascularites (Chapel Hill, selon la taille des vaisseaux) : gros (artérite à cellules géantes, Takayasu), moyens (périartérite noueuse, Kawasaki), petits : à ANCA (granulomatose avec polyangéite : c-ANCA anti-PR3 ; polyangéite microscopique : p-ANCA anti-MPO ; granulomatose éosinophilique avec polyangéite : p-ANCA dans 30-40 %) ou à complexes immuns (IgA, cryoglobulinémie).",
    CEMI, saisie=appariement(("Granulomatose avec polyangéite", "Anti-PR3"), ("Polyangéite microscopique", "Anti-MPO"), ("Périartérite noueuse", "Absence d’ANCA"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("vasc-h3-pur1", "193-06", "signes", "Purpura vasculaire ou thrombopénique", "truefalse", 2,
    "Purpura vasculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Vaisseaux"],
    "Caractères",
    "Purpura vasculaire (vascularite leucocytoclasique) : infiltré, palpable, prédominant aux zones déclives (chevilles), évoluant par poussées d’éléments d’âges différents, sans atteinte muqueuse hémorragique ; purpura thrombopénique : pétéchies planes, ecchymoses, bulles buccales hémorragiques et saignements muqueux possibles.",
    CEMI, saisie=vrai_faux("V Prédomine aux zones déclives | Prédomine au visage", "V Sans atteinte muqueuse hémorragique | Bulles buccales hémorragiques fréquentes", "F Lésions planes non palpables | Lésions infiltrées palpables")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("vasc-i3-dd1", "193-04", "maladies", "Pseudo-vascularites", "multiple", 3,
    "Suspicion de vascularite : diagnostics différentiels à éliminer ?",
    ["Endocardite infectieuse", "Emboles de cholestérol", "Cocaïne lévamisolée"],
    ["Vaisseaux", "Purpura"],
    "Différentiel",
    "Avant de retenir une vascularite primitive et d’introduire des immunosuppresseurs : éliminer une endocardite infectieuse, des emboles de cholestérol (orteils pourpres après geste endovasculaire), une cocaïne lévamisolée, des vascularites paranéoplasiques ou médicamenteuses, un syndrome des antiphospholipides.",
    CEMI, saisie=multiple("+Endocardite infectieuse", "+Emboles de cholestérol", "+Cocaïne lévamisolée", "Artérite de Takayasu", "Granulomatose avec polyangéite")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("vasc-k3-pur1", "193-07", "signes", "Purpura vasculaire", "truefalse", 2,
    "Purpura vasculaire, plaquettes et biopsie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Vascularite"],
    "Purpura",
    "Purpura vasculaire infiltré, palpable, prédominant aux membres inférieurs (déclive), en poussées avec éléments d’âges différents, parfois des pétéchies confluentes et nécrose, chez un patient à plaquettes normales : vascularite des petits vaisseaux (IgA, cryoglobulinémie, ANCA) ; rechercher une atteinte rénale ; biopsie cutanée d’une lésion récente avec immunofluorescence directe.",
    CEMI, saisie=vrai_faux("V Plaquettes normales | Plaquettes effondrées", "V Prédominant aux membres inférieurs | Prédominant au visage", "F Biopsie d’une lésion ancienne | Biopsie d’une lésion récente")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("vasc-m3-def1", "193-01", "maladies", "Vascularite : définition", "truefalse", 2,
    "Définition des vascularites systémiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vaisseau", "Inflammation"],
    "Vascularite",
    "Une vascularite est une maladie caractérisée par une inflammation de la paroi des vaisseaux sanguins, avec risque d’occlusion (ischémie) ou de rupture (anévrisme, hémorragie) ; elle peut être primitive ou secondaire (infection, médicament, connectivite, cancer) ; Chapel Hill 2012 classe selon la taille des vaisseaux (gros, moyens, petits vaisseaux dont capillaires) et le mécanisme (ANCA : p-ANCA anti-MPO dans 30-40 % de certaines formes ; immuns complexes).",
    CHCC, saisie=vrai_faux("V Classée selon la taille des vaisseaux | Classée selon l’âge du patient", "V Primitive ou secondaire | Secondaire exclue par définition", "F Inflammation des vaisseaux lymphatiques | Inflammation de la paroi des vaisseaux")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("vasc-n3-dd1", "193-04", "etiologies", "Vascularite : diagnostics différentiels", "match", 2,
    "Associer chaque tableau à son diagnostic différentiel de vascularite",
    ["Appariement"],
    ["Vaisseaux", "Mimes"],
    "Différentiels",
    "Avant de retenir une vascularite primitive et d’introduire des immunosuppresseurs, éliminer : endocardite infectieuse, emboles de cholestérol (orteils pourpres, livedo, insuffisance rénale après geste endovasculaire), syndrome des antiphospholipides, myxome de l’oreillette, vascularites médicamenteuses, vascularites paranéoplasiques, infections (VHB, VHC).",
    CEMI, saisie=appariement(("Orteils pourpres après coronarographie", "Emboles de cholestérol"), ("Fièvre et souffle valvulaire", "Endocardite infectieuse"), ("Thromboses et fausses couches", "Syndrome des antiphospholipides"), ("Purpura sous propylthiouracile", "Vascularite médicamenteuse"))))

# --- couverture 2026-12 (vague 52) ---
C(Carte("vasc-t3-leu1", "193-06", "maladies", "Purpura vasculaire : histologie", "unique", 2,
    "Purpura vasculaire : lésion histologique typique ?",
    ["Leucocytoclasie avec nécrose fibrinoïde"],
    ["Peau", "Vaisseaux"],
    "Histologie",
    "Purpura vasculaire : infiltré, palpable, déclive (membres inférieurs, chevilles), polymorphe (pétéchies avec ecchymoses, nécrose), par poussées ; biopsie : vascularite leucocytoclasique ; à distinguer du purpura thrombopénique.",
    CEMI, saisie=unique("+Leucocytoclasie avec nécrose fibrinoïde", "Thrombose capillaire non inflammatoire", "Granulome épithélioïde giganto-cellulaire", "Fibrose")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-193-01", "193-05", "maladies", "Vascularites", "unique", 6,
    "Vascularite des gros vaisseaux avant 40 ans : organe-cible ?",
    ["Aorte et ses branches"],
    ["Takayasu", "Asymétrie des pouls"],
    "Anatomie",
    "Takayasu touche l’aorte, les sous-clavières, carotides, rénales.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Aorte et ses branches", "Artérioles rétiniennes", "Capillaires cutanés", "Artère temporale")))
C(Carte("v70-193-02", "193-09", "biologie", "Vascularites", "unique", 5,
    "Purpura, C4 effondré et facteur rhumatoïde : que doser ?",
    ["Cryoglobuline"],
    ["Transport à 37 °C", "Hépatite C"],
    "Biologie",
    "C4 bas avec purpura et FR : cryoglobulinémie mixte, chercher VHC et hémopathie.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Cryoglobuline", "ANCA", "Anti-CCP", "IgE")))
C(Carte("v70-193-03", "193-10", "medicaments", "Vascularites", "unique", 5,
    "Vascularite à ANCA avec hémorragie alvéolaire : traitement d’attaque ?",
    ["Corticoïdes et rituximab"],
    ["Ou cyclophosphamide", "Urgence"],
    "Repère",
    "Bolus de corticoïdes puis dose réduite, avec rituximab ou cyclophosphamide.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Corticoïdes et rituximab", "Méthotrexate seul", "Antifongique", "Antibiotique et colchicine")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-193-04", "193-03", "signes", "Vascularite", "unique", 6,
    "Vascularite avec lésion en selle des cartilages du nez : laquelle ?",
    ["Granulomatose avec polyangéite"],
    ["Croûtes nasales", "Anti-PR3"],
    "Sémiologie",
    "Hémorragie alvéolaire et glomérulonéphrite complètent la triade ORL, poumon, rein.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Granulomatose avec polyangéite", "Périartérite noueuse", "Maladie de Horton", "Kawasaki")))
C(Carte("v70-193-05", "193-03", "signes", "Vascularite", "unique", 6,
    "Aphtes buccaux et génitaux avec uvéite : quelle vascularite ?",
    ["Maladie de Behçet"],
    ["Route de la soie", "HLA-B51"],
    "Sémiologie",
    "Risque de thrombose veineuse et d’anévrisme pulmonaire.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Maladie de Behçet", "Maladie de Horton", "Takayasu", "Périartérite noueuse")))
C(Carte("v70-193-06", "193-06", "signes", "Purpura vasculaire", "unique", 5,
    "Purpura des jambes : quelle position l’aggrave ?",
    ["Debout"],
    ["Orthostatisme", "Régresse au repos"],
    "Geste",
    "Le purpura vasculaire évolue par poussées déclenchées par la station debout.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Debout", "Allongé", "Assis jambes levées", "Couché sur le côté")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-193-07", "193-06", "signes", "Purpura vasculaire", "unique", 7,
    "Purpura vasculaire : quelle autre lésion ressemble à un filet violet des jambes ?",
    ["Livedo"],
    ["Mailles ouvertes", "Vaisseaux de moyen calibre"],
    "Sémiologie",
    "Un livedo infiltré et ramifié est toujours pathologique.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Livedo", "Eczéma", "Pityriasis", "Vitiligo")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-193-08", "193-10", "medicaments", "Vascularites", "unique", 7,
    "Vascularite systémique : quelle prophylaxie sous forte immunosuppression ?",
    ["Cotrimoxazole"],
    ["Pneumocystose", "Rituximab ou cyclophosphamide"],
    "Traitement",
    "Aussi vaccin pneumocoque.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Cotrimoxazole", "Aspirine", "Fluconazole seul", "Oseltamivir")))
C(Carte("v70-193-09", "193-10", "medicaments", "Vascularites", "unique", 7,
    "Vascularite à ANCA en rémission : combien de mois d’entretien minimal ?",
    ["18 à 24"],
    ["Rituximab semestriel ou azathioprine", "Rechutes fréquentes"],
    "Nombre",
    "Plus long si PR3 positif.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+18 à 24", "1", "3", "60")))
C(Carte("v70-193-10", "193-10", "sante-publique", "Vascularites", "unique", 7,
    "Vascularite des vaisseaux moyens avec hépatite B : quel traitement en premier ?",
    ["Antiviral"],
    ["Échanges plasmatiques associés", "Corticoïdes très brefs"],
    "Santé publique",
    "Contrôle de la réplication.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Antiviral", "Méthotrexate", "Cyclophosphamide", "Antibiotique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-193-11", "193-02", "signes", "Vascularites", "unique", 7,
    "Asthme, éosinophilie, multinévrite : quelle vascularite ?",
    ["GEPA"],
    ["p-ANCA dans 40 %", "Petits vaisseaux"],
    "Sémiologie",
    "Cœur : pronostic.",
    ("Chapel Hill 2012 · Jennette JC et al. Revised International Chapel Hill Consensus Conference Nomenclature of Vasculitides. Arthritis Rheum 2013;65:1-11", "https://doi.org/10.1002/art.37715"), saisie=unique("+GEPA", "Horton", "Behçet", "PAN")))
C(Carte("v70-193-12", "193-04", "maladies", "Vascularites", "unique", 7,
    "Fragments d’éosinophiles, livedo et rein après une artériographie : quel mécanisme ?",
    ["Embolies de cholestérol"],
    ["Orteils bleus, pouls présents", "Fond d’œil"],
    "Diagnostic",
    "Anticoagulants à arrêter.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Embolies de cholestérol", "Allergie à l’iode", "Vascularite à ANCA", "Sepsis")))
C(Carte("v70-193-13", "193-05", "biologie", "Vascularites", "unique", 7,
    "Périartérite noueuse : quel virus rechercher ?",
    ["VHB"],
    ["Artères de moyen calibre", "Microanévrismes"],
    "Microbiologie",
    "VHC : cryoglobulinémie.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+VHB", "VHC", "HPV", "CMV")))
C(Carte("v70-193-14", "193-11", "signes", "Vascularites", "unique", 7,
    "Five Factor Score : que signifie un score à 0 ?",
    ["Bon pronostic, corticoïdes seuls"],
    ["PAN, GEPA", "Survie à 5 ans ≈ 90 %"],
    "Évaluation",
    "≥ 1 : immunosuppresseur.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Bon pronostic, corticoïdes seuls", "Greffe urgente", "Décès certain", "Échanges plasmatiques")))
C(Carte("v70-193-15", "193-11", "signes", "Vascularites", "unique", 7,
    "Five Factor Score : quelle atteinte ORL change le pronostic ?",
    ["Son absence est défavorable"],
    ["Révision de 2009", "Rhinosinusite, polypose"],
    "Évaluation",
    "GEPA et GPA.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Son absence est défavorable", "Sa présence est défavorable", "Elle ne compte pas", "Elle impose une greffe")))
C(Carte("v71-193-01", "193-08", "biologie", "Périartérite noueuse", "unique", 7,
    "Périartérite noueuse : quelle sérologie virale demander systématiquement ?",
    ["Hépatite B"],
    ["Microanévrismes", "ANCA négatifs"],
    "Virus",
    "Une forme de périartérite noueuse est liée au virus de l’hépatite B : son traitement associe antiviral, corticoïdes courts et échanges plasmatiques.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Hépatite B", "Hépatite E", "Rubéole", "Parvovirus B19")))
C(Carte("v71-193-02", "193-08", "imagerie", "Biopsie cutanée", "unique", 8,
    "Purpura vasculaire : quel âge doit avoir la lésion à biopsier ?",
    ["Moins de 48 heures"],
    ["Vascularite leucocytoclasique", "Immunofluorescence"],
    "Âge",
    "Une lésion récente montre la nécrose fibrinoïde et les dépôts d’IgA. Ensuite les images deviennent banales.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Moins de 48 heures", "Plus d’une semaine", "Un mois", "Stade cicatriciel")))
C(Carte("v71-193-03", "193-08", "biologie", "Virus et artères", "unique", 7,
    "HTA, mononévrites et douleurs des testicules : quel virus chercher ?",
    ["Hépatite B"],
    ["Périartérite noueuse", "ANCA négatifs"],
    "Virus",
    "La vaccination a raréfié cette forme. On associe antiviraux, corticoïdes et échanges plasmatiques.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Hépatite B", "Hépatite A", "Rougeole", "Rotavirus")))
C(Carte("v71-193-04", "193-08", "imagerie", "Bonne lésion", "unique", 7,
    "Biopsie d’un purpura infiltré : quelle ancienneté de lésion choisir ?",
    ["Moins de 48 heures"],
    ["Immunofluorescence", "Dépôts d’IgA"],
    "Ancienneté",
    "Après deux jours, les immunoglobulines disparaissent et l’image devient banale.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Moins de 48 heures", "Plus d’une semaine", "Plus d’un mois", "Cicatricielle")))
C(Carte("v71-193-05", "193-04", "complications", "Orteils bleus", "unique", 6,
    "Quelle complication donne des orteils bleus après un cathétérisme artériel ?",
    ["Embolies de cholestérol"],
    ["Pouls conservés", "Insuffisance rénale progressive"],
    "Complication",
    "Des cristaux se détachent des plaques de l’aorte.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Embolies de cholestérol", "Phlébite", "Engelures", "Érythermalgie")))
C(Carte("v71-193-06", "193-01", "mecanismes", "Mur du vaisseau", "unique", 2,
    "Que montre une biopsie d’artère temporale positive ?",
    ["Inflammation de la paroi vasculaire"],
    ["Cellules et nécrose", "Lumière rétrécie"],
    "Lésion",
    "Elle aboutit à l’ischémie ou à l’anévrisme.",
    ("Chapel Hill 2012 · Jennette JC et al. Revised International Chapel Hill Consensus Conference Nomenclature of Vasculitides. Arthritis Rheum 2013;65:1-11", "https://doi.org/10.1002/art.37715"), saisie=unique("+Inflammation de la paroi vasculaire", "Dépôt de cholestérol", "Caillot isolé", "Dilatation simple")))
C(Carte("v71-193-07", "193-01", "maladies", "Tempe douloureuse", "unique", 3,
    "Quelle vascularite peut rendre aveugle après 50 ans ?",
    ["Artérite à cellules géantes"],
    ["Maladie de Horton", "Gros vaisseaux"],
    "Vascularite",
    "Corticoïdes le jour même, avant la biopsie.",
    ("Chapel Hill 2012 · Jennette JC et al. Revised International Chapel Hill Consensus Conference Nomenclature of Vasculitides. Arthritis Rheum 2013;65:1-11", "https://doi.org/10.1002/art.37715"), saisie=unique("+Artérite à cellules géantes", "Maladie de Behçet", "Périartérite noueuse", "Vascularite à IgA")))
C(Carte("v71-193-08", "193-06", "signes", "Sous le doigt", "unique", 2,
    "Quel trait clinique oppose le purpura des vascularites à celui des thrombopénies ?",
    ["Infiltré, palpable"],
    ["Jambes", "Plaquettes normales"],
    "Trait",
    "La biopsie d’une lésion récente confirme la vascularite.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Infiltré, palpable", "Plan, maculeux", "Ecchymotique, étendu", "Muqueux, avec bulles buccales")))
C(Carte("v71-193-09", "193-06", "signes", "Pas de sang dans la bouche", "unique", 4,
    "Purpura par vascularite : comment est l’atteinte de la bouche ?",
    ["Absente en général"],
    ["Plaquettes normales", "Prédominance aux jambes"],
    "Atteinte muqueuse",
    "Des bulles buccales font craindre une thrombopénie.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Absente en général", "Bulleuse et hémorragique", "Gingivale, hypertrophique", "Pétéchiale, étendue à tout le palais")))
C(Carte("v71-193-10", "193-06", "biologie", "Poussière de noyaux", "unique", 4,
    "Polynucléaires fragmentés autour des petits vaisseaux du derme : quel diagnostic histologique ?",
    ["Vascularite leucocytoclasique"],
    ["Nécrose fibrinoïde", "Lésion de moins de 48 heures"],
    "Histologie",
    "L’immunofluorescence cherche des dépôts d’IgA.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Vascularite leucocytoclasique", "Panniculite septale", "Amylose cutanée", "Granulome caséeux")))
C(Carte("v71-193-11", "193-06", "signes", "Un filet violet", "unique", 3,
    "Vascularite cutanée : quel dessin en mailles accompagne le purpura ?",
    ["Livedo"],
    ["Mailles violacées", "Nodules possibles"],
    "Lésion",
    "Un aspect en mailles ouvertes est plus inquiétant.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Livedo", "Érythème noueux", "Lichen", "Pityriasis")))
C(Carte("v71-193-12", "193-06", "signes", "Une posture à éviter", "unique", 1,
    "Purpura vasculaire des jambes : quelle posture provoque de nouvelles poussées ?",
    ["Debout"],
    ["Zones déclives", "Repos au lit utile"],
    "Posture",
    "La pression dans les petits vaisseaux y est plus forte.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Debout", "Couché sur le ventre", "Jambes surélevées", "Accroupi")))
C(Carte("v71-193-13", "193-09", "biologie", "Ce qui précipite au froid", "unique", 2,
    "Vascularite cutanée des jambes, hépatite C, C4 très bas : quel dosage transporter à 37 °C ?",
    ["Cryoglobuline"],
    ["Type II ou III", "Acral, au froid"],
    "Dosage",
    "Le tube doit rester à 37 °C.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Cryoglobuline", "Anti-GBM", "Enzyme de conversion", "Complément C3 seul")))
C(Carte("v71-193-14", "193-03", "signes", "Un nerf, puis un autre", "unique", 2,
    "Pied tombant puis main tombante, asymétriques et douloureux : quel type d’atteinte ?",
    ["Mononeuropathie multiple"],
    ["Installation successive", "Nerfs éloignés"],
    "Atteinte",
    "Une vascularite nécrosante est à chercher vite.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Mononeuropathie multiple", "Polyneuropathie longueur-dépendante", "Radiculopathie lombaire", "Myopathie inflammatoire")))
C(Carte("v71-193-15", "193-03", "prises-en-charge", "Voir la paroi du vaisseau", "unique", 2,
    "ANCA positifs et purpura : quel examen apporte la preuve histologique ?",
    ["Biopsie d’un organe atteint"],
    ["Peau, rein ou nerf", "Sans retarder le traitement"],
    "Preuve",
    "La peau est le site le plus simple à prélever.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Biopsie d’un organe atteint", "Biopsie de moelle osseuse", "Biopsie hépatique", "Biopsie d’une peau saine")))
C(Carte("v71-193-16", "193-03", "maladies", "Croûtes, sinus et poumons", "unique", 2,
    "Rhinite croûteuse, nodules pulmonaires excavés, c-ANCA : quelle vascularite ?",
    ["Granulomatose avec polyangéite"],
    ["Anti-PR3", "Cloison nasale fragile"],
    "Vascularite",
    "Le rein doit être surveillé de près.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Granulomatose avec polyangéite", "Périartérite noueuse", "Maladie de Horton", "Cryoglobulinémie mixte")))
C(Carte("v71-193-17", "193-03", "maladies", "La route de la soie", "unique", 2,
    "Thromboses veineuses et uvéite à hypopion chez un homme turc : quelle maladie ?",
    ["Maladie de Behçet"],
    ["HLA-B51", "Pathergie"],
    "Maladie",
    "Les aphtes en sont le signe presque constant.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Maladie de Behçet", "Maladie de Takayasu", "Maladie de Kawasaki", "Maladie de Buerger")))
C(Carte("v71-193-18", "193-11", "medicaments", "Le cœur est touché", "unique", 2,
    "Périartérite noueuse avec cardiomyopathie : quel traitement d’attaque ?",
    ["Corticoïdes et immunosuppresseur"],
    ["Mauvais pronostic", "Cyclophosphamide"],
    "Attaque",
    "L’atteinte cardiaque compte dans le score pronostique.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Corticoïdes et immunosuppresseur", "Colchicine et repos", "Aspirine et statine", "Antibiotique et drainage")))
C(Carte("v71-193-19", "193-11", "scores", "Aucun organe vital menacé", "unique", 3,
    "Vascularite sans critère de gravité au score de Guillevin : que prévoir ?",
    ["Bon pronostic, corticoïdes seuls"],
    ["FFS nul", "Ni rein, ni cœur, ni tube digestif"],
    "Conséquence",
    "On évite l’immunosuppresseur d’emblée.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Bon pronostic, corticoïdes seuls", "Mauvais pronostic, cyclophosphamide", "Pronostic réservé, greffe rapide", "Guérison spontanée, sans traitement")))
C(Carte("v71-193-20", "193-11", "scores", "Le nez qui rassure", "unique", 3,
    "GPA et GEPA concernées, version de 2009 : quel rôle pronostique ?",
    ["Son absence est défavorable"],
    ["GPA et GEPA concernées", "Version de 2009"],
    "Rôle",
    "C’est un paradoxe : un nez malade accompagne des formes moins graves.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Son absence est défavorable", "Sa présence est défavorable", "Son poids est nul", "Sa présence double le score")))
C(Carte("v71-193-21", "193-10", "medicaments", "Attaquer fort et vite", "unique", 2,
    "Granulomatose avec polyangéite menaçant le pronostic vital : quelle association d’induction ?",
    ["Corticoïdes et rituximab"],
    ["Cyclophosphamide en alternative", "Prévenir la pneumocystose"],
    "Association",
    "Le cyclophosphamide reste une alternative.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Corticoïdes et rituximab", "Colchicine et aspirine", "Méthotrexate et sulfasalazine", "Hydroxychloroquine et AINS")))
C(Carte("v71-193-22", "193-10", "medicaments", "Un sulfamide qui veille", "unique", 2,
    "Rituximab et prednisone à forte dose : quel médicament contre la pneumocystose ?",
    ["Cotrimoxazole"],
    ["Un comprimé faible par jour", "Allergie : atovaquone"],
    "Médicament",
    "L’atovaquone est une solution en cas d’allergie.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Cotrimoxazole", "Amoxicilline", "Fluconazole", "Isoniazide")))
C(Carte("v71-193-23", "193-10", "seuils", "Tenir la rémission", "unique", 3,
    "Perfusion semestrielle, rechutes plus fréquentes avec anti-PR3 : quelle durée ?",
    ["18 à 24 mois"],
    ["Perfusion semestrielle", "Rechutes plus fréquentes avec anti-PR3"],
    "Durée",
    "Une perfusion est faite tous les six mois.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+18 à 24 mois", "3 à 6 mois", "6 à 9 mois", "8 à 10 ans")))
C(Carte("v71-193-24", "193-10", "medicaments", "Traiter le virus avant tout", "unique", 3,
    "Périartérite noueuse avec antigène HBs : quel médicament est au centre du traitement ?",
    ["Antiviral"],
    ["Échanges plasmatiques", "Corticoïdes brefs"],
    "Classe",
    "Les corticoïdes sont donnés sur une durée courte.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Antiviral", "Anti-TNF", "Antifongique", "Antipaludéen")))
C(Carte("v71-193-25", "193-08", "biologie", "Tremper un bâtonnet", "unique", 1,
    "Suspicion de vascularite : quel examen de l’urine faire au lit du malade ?",
    ["Une bandelette urinaire"],
    ["Hématurie, protéinurie", "Rein silencieux"],
    "Examen",
    "La créatininémie complète la recherche d’une atteinte rénale.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Une bandelette urinaire", "Un dosage du sodium urinaire", "Un test de grossesse", "Une clairance à l’inuline")))
C(Carte("v71-193-26", "193-08", "biologie", "Trois virus à éliminer", "unique", 2,
    "Suspicion de vascularite : quels examens virologiques en première intention ?",
    ["Sérologies VHB, VHC et VIH"],
    ["Périartérite noueuse", "Cryoglobulinémie"],
    "Examens",
    "Des hémocultures éliminent une endocardite qui peut tout mimer.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Sérologies VHB, VHC et VIH", "Sérologies VHA, VHE et rubéole", "Sérologies grippe et VRS", "Sérologies rougeole et oreillons")))
C(Carte("v71-193-27", "193-04", "signes", "Le pied violet, le pouls présent", "unique", 2,
    "Emboles de cholestérol : quel signe aux pieds ?",
    ["Des orteils pourpres"],
    ["Pouls conservés", "Après artériographie"],
    "Signe",
    "L’éosinophilie et l’insuffisance rénale complètent le tableau.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Des orteils pourpres", "Des ongles striés", "Des œdèmes blancs", "Des mycoses interdigitales")))
C(Carte("v71-193-28", "193-05", "signes", "La femme sans pouls", "unique", 6,
    "Takayasu : quels vaisseaux sont enflammés ?",
    ["Aorte et ses branches"],
    ["Pouls abolis", "Souffles"],
    "Vaisseaux",
    "L’artérite temporale touche aussi ces vaisseaux, mais après 50 ans.",
    ("Collège des enseignants de médecine interne (CEMI) · Référentiel, item 193 Vascularites systémiques", "https://www.snfmi.org"), saisie=unique("+Aorte et ses branches", "Artérioles et capillaires", "Veines profondes des jambes", "Artères digitales")))
C(Carte("v71-193-29", "193-02", "maladies", "Le nez, les bronches, les nerfs", "unique", 6,
    "Anticorps anti-MPO, polypose nasale et éosinophilie : quelle vascularite ?",
    ["La GEPA"],
    ["Asthme tardif", "Infiltrats labiles"],
    "Vascularite",
    "L’atteinte cardiaque en fait la gravité.",
    ("Chapel Hill 2012 · Jennette JC et al. Revised International Chapel Hill Consensus Conference Nomenclature of Vasculitides. Arthritis Rheum 2013;65:1-11", "https://doi.org/10.1002/art.37715"), saisie=unique("+La GEPA", "La PAN", "La maladie de Horton", "La maladie de Behçet")))
