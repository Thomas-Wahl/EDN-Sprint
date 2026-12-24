"""Item 96 · Neuropathies périphériques."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr")
HAS = ("HAS · Prescription des examens complémentaires dans les polyneuropathies (2007)", "https://www.has-sante.fr")

LOT = Lot(items=[96], theme={96: "neuro"}, icone={96: "brain"}, etiquette={96: "Neuropathies périphériques"})
C = LOT.cartes.append

C(Carte("npp-classification", "96-01", "maladies", "Classification des neuropathies", "match", 1,
    "Associez chaque type de neuropathie à sa définition.",
    ["Polyneuropathie → distale, symétrique, longueur-dépendante"],
    ["Topographie", "Racines"],
    "Classification",
    "Classification topographique : mononeuropathie (atteinte d’un seul tronc nerveux), mononeuropathie multiple ou multinévrite (plusieurs troncs, asymétrique et asynchrone), polyneuropathie (atteinte distale, bilatérale, symétrique, longueur-dépendante), polyradiculonévrite (atteinte des racines et des troncs, proximale et distale, aréflexie diffuse), neuronopathie (atteinte du corps cellulaire, sensitive : ganglionopathie, non longueur-dépendante). Mécanisme précisé par l’ENMG : axonal ou démyélinisant.",
    CEN, saisie=appariement(("Polyneuropathie", "Distale, symétrique, longueur-dépendante"), ("Mononeuropathie multiple", "Plusieurs troncs, asymétrique, asynchrone"), ("Polyradiculonévrite", "Proximale et distale avec aréflexie diffuse"), ("Mononeuropathie", "Un seul tronc nerveux"), ("Neuronopathie sensitive", "Atteinte ganglionnaire non longueur-dépendante"))))
C(Carte("npp-diagnostic", "96-02", "signes", "Diagnostic d’une neuropathie périphérique", "multi", 1,
    "Signes cliniques d’une atteinte neurologique périphérique ?",
    ["Troubles sensitifs, déficit, aréflexie, amyotrophie"],
    ["ROT", "Profil évolutif"],
    "Diagnostic",
    "Syndrome neurogène périphérique : troubles sensitifs subjectifs (paresthésies, douleurs neuropathiques, brûlures) et objectifs (hypoesthésie, atteinte proprioceptive), déficit moteur avec amyotrophie et parfois fasciculations, hypo- ou aréflexie ostéotendineuse, troubles trophiques (maux perforants), dysautonomie (hypotension orthostatique, troubles sudoraux, digestifs, érectiles). Démarche : préciser la topographie, le profil évolutif (aigu < 4 semaines, subaigu, chronique), puis confirmer et caractériser par l’ENMG, et rechercher l’étiologie.",
    CEN, saisie=multiple("+Aréflexie ostéotendineuse", "+Paresthésies distales", "+Amyotrophie", "+Hypotension orthostatique", "Signe de Babinski", "Réflexes vifs et polycinétiques")))
C(Carte("npp-formes", "96-03", "signes", "Diagnostic des grandes formes", "sort", 2,
    "Polyneuropathie ou polyradiculonévrite ?",
    ["Aréflexie globale avec atteinte proximale : polyradiculonévrite"],
    ["Distal", "Proximal"],
    "Formes",
    "Polyneuropathie : début aux pieds, extension ascendante, troubles « en chaussettes » puis « en gants » quand ils atteignent les genoux, achilléens abolis en premier. Polyradiculonévrite (Guillain-Barré, PIDC) : atteinte proximale et distale, aréflexie diffuse, souvent motrice, dissociation albuminocytologique dans le LCS. Mononeuropathie : territoire d’un nerf (médian au canal carpien, ulnaire au coude, fibulaire au col de la fibula avec steppage). Mononeuropathie multiple : territoires de plusieurs nerfs, asymétrique.",
    CEN, saisie=tri("Polyneuropathie", "Polyradiculonévrite", a=["Troubles en chaussettes", "Achilléens abolis en premier", "Évolution longueur-dépendante"], b=["Déficit proximal et distal", "Aréflexie diffuse", "Dissociation albuminocytologique"])))
C(Carte("npp-neuronopathie", "96-04", "signes", "Neuronopathie sensitive", "multi", 3,
    "Arguments pour une neuronopathie sensitive ?",
    ["Ataxie proprioceptive asymétrique, membres supérieurs"],
    ["Ganglion", "Non longueur-dépendant"],
    "Neuronopathie",
    "Neuronopathie sensitive (ganglionopathie) : atteinte non longueur-dépendante, souvent asymétrique, touchant tôt les membres supérieurs et parfois la face, ataxie proprioceptive marquée (pseudo-athétose), aréflexie diffuse, sans déficit moteur. ENMG : abolition diffuse des potentiels sensitifs, y compris proximaux, avec potentiels moteurs normaux. Causes : syndrome de Gougerot-Sjögren, paranéoplasique (anti-Hu, cancer bronchique à petites cellules), cisplatine, surdosage en vitamine B6.",
    CEN, saisie=multiple("+Ataxie proprioceptive", "+Atteinte précoce des membres supérieurs", "+Absence de déficit moteur", "+Potentiels sensitifs abolis de façon diffuse", "Atteinte strictement longueur-dépendante", "Fasciculations diffuses")))
C(Carte("npp-sla", "96-05", "maladies", "Neuropathie ou sclérose latérale amyotrophique", "sort", 1,
    "Neuropathie périphérique ou SLA ?",
    ["Fasciculations et réflexes vifs : SLA"],
    ["Sensitif", "Central"],
    "Différencier",
    "SLA : atteinte motrice pure, sans trouble sensitif, associant signes périphériques (déficit, amyotrophie, crampes, fasciculations) et centraux (réflexes vifs dans un territoire amyotrophié, signe de Babinski), atteinte bulbaire possible, extension progressive. Neuropathie périphérique : troubles sensitifs fréquents, réflexes diminués ou abolis, pas de signe pyramidal. L’ENMG est discriminant (atteinte motrice diffuse avec potentiels sensitifs normaux dans la SLA).",
    CEN, saisie=tri("Neuropathie périphérique", "SLA", a=["Paresthésies distales", "Aréflexie", "Hypoesthésie en chaussettes"], b=["Fasciculations diffuses", "Réflexes vifs dans un muscle amyotrophié", "Signe de Babinski"])))
C(Carte("npp-axonale", "96-06", "etiologies", "Polyneuropathies axonales fréquentes", "multi", 1,
    "Causes principales de polyneuropathie axonale longueur-dépendante ?",
    ["Diabète, alcool, médicaments, carences"],
    ["Fréquence", "Toxiques"],
    "Causes fréquentes",
    "Causes principales : diabète (première cause), alcool (avec carences vitaminiques), médicaments neurotoxiques (chimiothérapies : vincristine, sels de platine, taxanes, bortézomib ; thalidomide ; isoniazide sans vitamine B6 ; métronidazole au long cours ; colchicine), insuffisance rénale chronique, carence en vitamine B12 ou B1, hypothyroïdie, infection par le VIH, gammapathie monoclonale. Environ 20 % restent idiopathiques.",
    CEN, saisie=multiple("+Diabète", "+Alcoolisme chronique", "+Vincristine", "+Carence en vitamine B12", "Hypercholestérolémie", "Hypertension artérielle")))
C(Carte("npp-axonale-rare", "96-07", "etiologies", "Polyneuropathies axonales rares", "multi", 3,
    "Causes plus rares de polyneuropathie axonale longueur-dépendante ?",
    ["Amylose, toxiques industriels, génétique"],
    ["Dépôts", "Héréditaire"],
    "Causes rares",
    "Causes plus rares : amylose (héréditaire à transthyrétine, avec dysautonomie et atteinte cardiaque ; AL), cryoglobulinémie, sarcoïdose, maladie cœliaque, lèpre, porphyrie aiguë, toxiques industriels (arsenic, thallium, n-hexane, plomb à prédominance motrice), syndrome paranéoplasique, formes héréditaires (maladie de Charcot-Marie-Tooth de type 2), vascularite lorsque les multinévrites deviennent confluentes.",
    CEN, saisie=multiple("+Amylose à transthyrétine", "+Intoxication à l’arsenic", "+Charcot-Marie-Tooth de type 2", "+Cryoglobulinémie", "Hypertriglycéridémie", "Asthme allergique")))
C(Carte("npp-demyelinisante", "96-08", "etiologies", "Polyneuropathies démyélinisantes", "sort", 3,
    "Neuropathie démyélinisante acquise ou héréditaire ?",
    ["Charcot-Marie-Tooth 1 : héréditaire"],
    ["Inflammatoire", "Génétique"],
    "Démyélinisantes",
    "Acquises : syndrome de Guillain-Barré (polyradiculonévrite aiguë), polyradiculonévrite inflammatoire démyélinisante chronique (PIDC), neuropathie à IgM anti-MAG (gammapathie), syndrome POEMS, neuropathie motrice multifocale à blocs de conduction, diphtérie. Héréditaires : Charcot-Marie-Tooth de type 1 (duplication PMP22, pieds creux, ralentissement homogène des vitesses), neuropathie héréditaire avec hypersensibilité à la pression (HNPP, délétion PMP22).",
    CEN, saisie=tri("Acquise", "Héréditaire", a=["Syndrome de Guillain-Barré", "PIDC", "Neuropathie à IgM anti-MAG"], b=["Charcot-Marie-Tooth de type 1", "Hypersensibilité héréditaire à la pression"])))
C(Carte("npp-neuronopathie-causes", "96-09", "etiologies", "Étiologies des neuronopathies", "multi", 3,
    "Causes de neuronopathie sensitive ?",
    ["Sjögren, paranéoplasique anti-Hu, cisplatine"],
    ["Cancer", "Auto-immun"],
    "Neuronopathies",
    "Causes de neuronopathie sensitive : syndrome de Gougerot-Sjögren, syndrome paranéoplasique (anticorps anti-Hu, cancer bronchique à petites cellules surtout : scanner thoracique, TEP), toxiques (cisplatine, surdosage en vitamine B6), infections (VIH), ataxie de Friedreich, formes idiopathiques. La SLA est une neuronopathie motrice.",
    CEN, saisie=multiple("+Syndrome de Gougerot-Sjögren", "+Syndrome paranéoplasique anti-Hu", "+Cisplatine", "+Surdosage en vitamine B6", "Canal carpien bilatéral", "Diabète équilibré")))
C(Carte("npp-multinevrite-causes", "96-10", "etiologies", "Étiologies des mononeuropathies multiples", "multi", 2,
    "Causes de mononeuropathie multiple ?",
    ["Vascularites, diabète, lèpre, sarcoïdose"],
    ["Vascularite", "Infection"],
    "Multinévrites",
    "Causes : vascularites nécrosantes (périartérite noueuse, granulomatose éosinophilique avec polyangéite, polyangéite microscopique, granulomatose avec polyangéite, cryoglobulinémie, vascularite des connectivites : lupus, polyarthrite rhumatoïde, Sjögren), diabète, infections (lèpre, VIH, VHB et VHC, maladie de Lyme), sarcoïdose, neuropathie héréditaire avec hypersensibilité à la pression, lymphome.",
    CEN, saisie=multiple("+Périartérite noueuse", "+Granulomatose éosinophilique avec polyangéite", "+Lèpre", "+Cryoglobulinémie", "Carence isolée en vitamine D", "Hypothyroïdie fruste")))
C(Carte("npp-multinevrite-urgence", "96-11", "prises-en-charge", "Urgence des mononeuropathies multiples", "multi", 1,
    "Mononeuropathie multiple d’installation rapide : conduite à tenir ?",
    ["Urgence : vascularite à rechercher, biopsie, corticoïdes"],
    ["Preuve histologique", "Pronostic"],
    "Risque de séquelles",
    "Une mononeuropathie multiple d’installation aiguë ou subaiguë est une vascularite jusqu’à preuve du contraire : urgence diagnostique et thérapeutique, car l’ischémie nerveuse entraîne des lésions axonales définitives et la vascularite peut menacer d’autres organes (rein, cœur, tube digestif). Bilan rapide : ENMG, CRP, ANCA, cryoglobulinémie, complément, sérologies VHB, VHC et VIH, créatinine et protéinurie, biopsie neuromusculaire ; puis corticoïdes ± immunosuppresseurs (cyclophosphamide, rituximab) sans délai.",
    CEN, saisie=multiple("+Rechercher une vascularite en urgence", "+Doser les ANCA et la cryoglobulinémie", "+Biopsie neuromusculaire", "+Corticothérapie rapide si vascularite", "Surveillance simple à 6 mois", "Attendre une aggravation avant d’explorer")))
C(Carte("npp-examens", "96-12", "biologie", "Stratégie des examens complémentaires", "multi", 2,
    "Bilan biologique de première intention d’une polyneuropathie ?",
    ["Glycémie, NFS, créatinine, TSH, B12, électrophorèse"],
    ["Première intention", "ENMG"],
    "Examens",
    "Première intention (HAS) : glycémie à jeun (± HbA1c, HGPO), NFS avec VGM, créatinine, transaminases et GGT, TSH, vitamine B12 (et folates), électrophorèse et immunofixation des protéines sériques, CRP ; sérologies VIH et VHC selon le contexte. L’ENMG n’est pas indispensable pour une polyneuropathie sensitive distale typique d’étiologie évidente (diabète) ; il l’est dans les autres cas. Deuxième intention selon l’orientation : ponction lombaire (démyélinisante), anticorps (anti-MAG, anti-gangliosides, anti-Hu), biopsie neuromusculaire, génétique, imagerie.",
    HAS, saisie=multiple("+Glycémie à jeun", "+TSH", "+Vitamine B12", "+Électrophorèse des protéines sériques", "Biopsie neuromusculaire", "IRM cérébrale")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "npp-axonale": "edn-096-06-v58",
    "npp-multinevrite-causes": "edn-096-10-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("npp-w-mnm", "96-11", "maladies", "Urgence des mononeuropathies multiples", "single", 6,
    "Mononeuropathie multiple aiguë avec AEG : cause urgente à rechercher ?",
    ["Vascularite"],
    ["Biopsie neuromusculaire", "ANCA", "Périartérite noueuse"],
    "Cause inflammatoire",
    "Mononeuropathie multiple d’installation rapide = urgence : rechercher une vascularite nécrosante (PAN, vascularites à ANCA, cryoglobulinémie) par biopsie neuromusculaire ; corticoïdes ± immunosuppresseurs.",
    CEN, saisie=unique("+Vascularite", "Diabète", "Alcoolisme", "B12 basse")))
C(Carte("npp-w-diag", "96-02", "biologie", "Diagnostic d’une neuropathie périphérique", "single", 6,
    "Examen complémentaire clé confirmant une neuropathie périphérique ?",
    ["Électroneuromyogramme"],
    ["Conduction", "Axonal ou démyélinisant", "ENMG"],
    "Exploration électrique",
    "L’ENMG confirme l’atteinte périphérique, précise sa topographie et son type (axonal ou démyélinisant). Il est inutile devant une polyneuropathie typique chez un diabétique.",
    HAS, saisie=unique("+Électroneuromyogramme", "IRM médullaire", "Électroencéphalogramme", "Ponction lombaire avec dosage des protéines")))
C(Carte("npp-w-poly", "96-03", "signes", "Polyneuropathie longueur-dépendante", "single", 6,
    "Polyneuropathie : topographie typique des troubles sensitifs ?",
    ["En chaussettes puis en gants"],
    ["Distal", "Symétrique", "Longueur des fibres"],
    "Gradient distal",
    "Polyneuropathie longueur-dépendante : symétrique, distale, débutant aux pieds (chaussettes) puis atteignant les mains quand les troubles remontent aux genoux ; aréflexie achilléenne précoce.",
    CEN, saisie=unique("+En chaussettes puis en gants", "Hémicorps", "Niveau sensitif", "Mononévrite")))
C(Carte("npp-w-sla", "96-05", "signes", "Neuropathie ou SLA", "single", 6,
    "Déficit moteur avec réflexes vifs et fasciculations, sans trouble sensitif : diagnostic ?",
    ["Sclérose latérale amyotrophique"],
    ["Atteinte mixte", "Fasciculations", "Motoneurones"],
    "Central et périphérique",
    "SLA : atteinte motrice pure, associant signes centraux (réflexes vifs, Babinski) et périphériques (amyotrophie, fasciculations), sans trouble sensitif. Neuropathie : réflexes abolis, troubles sensitifs.",
    CEN, saisie=unique("+Sclérose latérale amyotrophique", "Polyneuropathie diabétique", "Syndrome du canal carpien", "Guillain-Barré")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("npp-h-diag1", "096-02", "methodologie", "ENMG : indication", "truefalse", 5,
    "Neuropathie périphérique : vrai ou faux ?",
    ["ENMG inutile si polyneuropathie diabétique typique"],
    ["Démyélinisation", "Axonal"],
    "Démarche",
    "Clinique : troubles sensitifs, déficit moteur, aréflexie, amyotrophie, selon une topographie (mono, multinévrite, polyneuropathie longueur-dépendante). L’ENMG confirme l’atteinte et distingue axonal et démyélinisant ; il est inutile devant une polyneuropathie typique chez un diabétique.",
    CEN, saisie=vrai_faux("V L’ENMG distingue atteinte axonale et démyélinisante | L’ENMG ne distingue pas atteinte axonale et démyélinisante",
                          "V La polyneuropathie est longueur-dépendante | La polyneuropathie débute à la racine des membres",
                          "F Une multinévrite est symétrique d’emblée | Une multinévrite est asymétrique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("npp-g-mnm1", "096-11", "methodologie", "Multinévrite : biopsie", "single", 6,
    "Mononeuropathie multiple, suspicion de vascularite : examen histologique ?",
    ["Biopsie neuromusculaire"],
    ["Nerf", "Vaisseaux"],
    "Preuve",
    "Mononeuropathie multiple d’installation rapide : urgence (vascularite jusqu’à preuve du contraire, lésions axonales ischémiques) : EMG, bilan (ANCA, cryoglobuline, hépatites), biopsie neuromusculaire, corticothérapie rapide.",
    CEN, saisie=unique("+Biopsie neuromusculaire", "Biopsie des glandes salivaires", "Biopsie ostéomédullaire", "Biopsie cutanée")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("npp-d-poly1", "096-03", "signes", "Gants et chaussettes", "single", 4,
    "Polyneuropathie : quand les mains sont-elles atteintes ?",
    ["Troubles remontés aux genoux"],
    ["Longueur", "Ascendant"],
    "Seuil",
    "Polyneuropathie longueur-dépendante : début aux pieds, extension ascendante symétrique, atteinte des mains (« en gants ») quand les troubles remontent aux genoux. Mononeuropathie : territoire d’un nerf (médian au canal carpien). Mononeuropathie multiple : territoires de plusieurs nerfs, asymétrique.",
    CEN, saisie=unique("+Troubles remontés aux genoux", "Dès le début", "Atteinte des chevilles", "Après dix ans d’évolution")))
C(Carte("npp-d-sla1", "096-05", "biologie", "ENMG de la SLA", "single", 4,
    "SLA : potentiels sensitifs à l’ENMG ?",
    ["Normaux"],
    ["Motrice pure", "Discriminant"],
    "Sensitif",
    "SLA : atteinte motrice pure (centrale et périphérique), atteinte bulbaire possible, extension progressive, sans trouble sensitif ; ENMG : atteinte motrice diffuse avec potentiels sensitifs normaux. Neuropathie : troubles sensitifs fréquents, potentiels sensitifs diminués.",
    CEN, saisie=unique("+Normaux", "Abolis", "Diminués", "Retardés")))
C(Carte("npp-d-ax1", "096-06", "etiologies", "Neuropathies toxiques", "multi", 4,
    "Médicaments responsables de polyneuropathie axonale ?",
    ["Sels de platine, métronidazole au long cours"],
    ["Toxique", "Chimiothérapie"],
    "Iatrogène",
    "Polyneuropathies axonales longueur-dépendantes : diabète (première cause), alcool, médicaments (sels de platine, vincristine, taxanes, métronidazole au long cours, isoniazide), carences (B12, B1), insuffisance rénale, gammapathie monoclonale, VIH ; environ 20 % restent idiopathiques.",
    CEN, saisie=multiple("+Sels de platine", "+Métronidazole au long cours", "+Vincristine", "Paracétamol", "Oméprazole")))
C(Carte("npp-d-ax2", "096-06", "etiologies", "Part idiopathique", "single", 5,
    "Polyneuropathie axonale : part restant idiopathique ?",
    ["≈ 20 %"],
    ["Sans cause", "Bilan"],
    "Part",
    "Malgré le bilan (glycémie, alcool, médicaments, B12, électrophorèse, TSH, créatinine), environ 20 % des polyneuropathies axonales restent idiopathiques.",
    CEN, saisie=unique("+≈ 20 %", "≈ 1 %", "≈ 60 %", "≈ 90 %")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("npp-b-mm2", "096-10", "etiologies", "HNPP", "single", 5,
    "Paralysies tronculaires récidivantes après compressions minimes : diagnostic ?",
    ["Neuropathie héréditaire avec hypersensibilité à la pression"],
    ["PMP22", "Familial"],
    "Génétique",
    "HNPP : délétion PMP22, paralysies tronculaires récidivantes après compressions minimes.",
    CEN, saisie=unique("+Neuropathie héréditaire avec hypersensibilité à la pression", "Sclérose latérale amyotrophique", "Myasthénie", "Syndrome de Guillain-Barré")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("npp-t-cls1", "096-01", "maladies", "Types de neuropathies", "match", 3,
    "Neuropathie : définition topographique ?",
    ["Appariement"],
    ["Topographie", "Nerfs"],
    "Classification",
    "Classification topographique : mononeuropathie (un tronc nerveux), multinévrite (plusieurs troncs, asymétrique), polyneuropathie (bilatérale, symétrique, longueur-dépendante), polyradiculonévrite (racines et nerfs). Mécanisme précisé par l’ENMG : axonal, démyélinisant ; neuronopathie : atteinte du corps cellulaire.",
    CEN, saisie=appariement(("Un tronc nerveux", "Mononeuropathie"), ("Plusieurs troncs, asymétrique", "Multinévrite"), ("Symétrique, distale", "Polyneuropathie"), ("Corps cellulaire", "Neuronopathie"))))
C(Carte("npp-t-cls2", "096-01", "imagerie", "ENMG des neuropathies", "match", 4,
    "ENMG : mécanisme ?",
    ["Appariement"],
    ["Vitesses", "Amplitudes"],
    "Mécanisme",
    "Atteinte axonale : baisse des amplitudes, vitesses conservées. Atteinte démyélinisante : ralentissement des vitesses de conduction, blocs de conduction, allongement des latences distales.",
    CEN, saisie=appariement(("Amplitudes effondrées", "Axonale"), ("Vitesses ralenties", "Démyélinisante"), ("Potentiels sensitifs normaux malgré déficit", "Radiculaire"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("npp-i-rar1", "096-07", "etiologies", "Polyneuropathies axonales rares", "multiple", 5,
    "Axonale distale, bilan courant négatif : étiologies rares ?",
    ["Porphyrie aiguë", "Maladie cœliaque", "Syndrome paranéoplasique", "Intoxication au plomb"],
    ["Rare", "Bilan de seconde ligne"],
    "Axonale",
    "Causes plus rares des polyneuropathies axonales longueur-dépendantes : vascularite (multinévrite devenue confluente), plomb (prédominance motrice), porphyrie aiguë, maladie cœliaque, syndrome paranéoplasique, amylose (atteinte cardiaque associée).",
    CEN, saisie=multiple("+Porphyrie aiguë", "+Maladie cœliaque", "+Syndrome paranéoplasique", "+Intoxication au plomb", "Neuropathie motrice multifocale", "Polyradiculonévrite aiguë")))
C(Carte("npp-i-rar2", "096-07", "etiologies", "Multinévrite confluente", "unique", 5,
    "Multinévrites devenues confluentes : cause à évoquer ?",
    ["Vascularite"],
    ["Asymétrie initiale", "Urgence"],
    "Confluence",
    "Une vascularite peut donner une polyneuropathie d’allure longueur-dépendante lorsque les multinévrites deviennent confluentes : rechercher l’asymétrie au début, biopsie neuromusculaire.",
    CEN, saisie=unique("+Vascularite", "Diabète de type 2 ancien", "Carence en vitamine B12 isolée", "Maladie de Charcot-Marie-Tooth")))
C(Carte("npp-i-rar3", "096-07", "etiologies", "Neuropathie et cœur", "unique", 5,
    "Polyneuropathie axonale avec atteinte cardiaque : cause ?",
    ["Amylose"],
    ["Transthyrétine", "Dysautonomie"],
    "Infiltrative",
    "Amylose (héréditaire à transthyrétine ou AL) : polyneuropathie axonale longueur-dépendante, petites fibres, dysautonomie, atteinte cardiaque (cardiomyopathie infiltrative), canal carpien bilatéral.",
    CEN, saisie=unique("+Amylose", "Intoxication au plomb", "Maladie cœliaque", "Porphyrie aiguë intermittente")))
C(Carte("npp-i-neu2", "096-09", "maladies", "Neuronopathie motrice", "unique", 4,
    "Neuronopathie motrice la plus connue ?",
    ["Sclérose latérale amyotrophique"],
    ["Corne antérieure", "Fasciculations"],
    "Motoneurone",
    "La SLA est une neuronopathie motrice (atteinte du motoneurone central et périphérique). Autres neuronopathies motrices : amyotrophie spinale, maladie de Kennedy.",
    CEN, saisie=unique("+Sclérose latérale amyotrophique", "Syndrome de Guillain-Barré chronique récidivant", "Neuropathie diabétique", "Ataxie de Friedreich")))
C(Carte("npp-i-neu3", "096-09", "imagerie", "Neuronopathie paranéoplasique", "unique", 5,
    "Neuronopathie sensitive anti-Hu : examen à faire ?",
    ["Scanner thoracique"],
    ["Petites cellules", "Tabac"],
    "Cancer",
    "Anti-Hu : neuronopathie sensitive paranéoplasique, surtout cancer bronchique à petites cellules ; scanner thoracique (puis TEP si négatif) et surveillance répétée.",
    CEN, saisie=unique("+Scanner thoracique", "IRM lombaire", "Échographie abdominale", "Biopsie musculaire")))
C(Carte("npp-i-gan1", "096-04", "signes", "Neuronopathie sensitive : clinique", "multiple", 5,
    "Neuronopathie sensitive : signes ?",
    ["Ataxie proprioceptive", "Pseudo-athétose", "Atteinte non longueur-dépendante", "Aréflexie diffuse"],
    ["Asymétrie", "Proximal"],
    "Ganglion",
    "Neuronopathie sensitive : atteinte non longueur-dépendante, souvent asymétrique, y compris proximale (face, tronc), ataxie proprioceptive, pseudo-athétose, aréflexie diffuse, sans déficit moteur.",
    CEN, saisie=multiple("+Ataxie proprioceptive", "+Pseudo-athétose", "+Atteinte non longueur-dépendante", "+Aréflexie diffuse", "Déficit moteur distal marqué", "Fasciculations diffuses")))
C(Carte("npp-i-gan2", "096-04", "signes", "Neuronopathie : distribution", "vrai_faux", 5,
    "Neuronopathie sensitive : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ganglion", "Distribution"],
    "Neuronopathie",
    "La neuronopathie sensitive est non longueur-dépendante : les troubles peuvent toucher les membres supérieurs, la face et le tronc d’emblée, souvent de façon asymétrique. Le déficit moteur est absent.",
    CEN, saisie=vrai_faux("V Troubles sensitifs proximaux possibles | Troubles sensitifs proximaux exclus", "V Début souvent asymétrique | Début souvent symétrique distal", "F Déficit moteur au premier plan | Déficit moteur au second plan", "V Membres supérieurs touchés tôt | Membres supérieurs touchés tard")))
C(Carte("npp-i-dem1", "096-08", "etiologies", "Polyneuropathies démyélinisantes", "match", 5,
    "Neuropathie démyélinisante et indice : appariez.",
    ["Appariement"],
    ["Héréditaire", "Acquise"],
    "Démyélinisation",
    "Charcot-Marie-Tooth 1A : duplication PMP22, pieds creux, ralentissement homogène des vitesses. PIDC : polyradiculonévrite chronique, > 8 semaines. Guillain-Barré : polyradiculonévrite aiguë. NMM : blocs de conduction moteurs.",
    CEN, saisie=appariement(("Charcot-Marie-Tooth 1A", "Duplication PMP22"), ("PIDC", "Évolution au-delà de 8 semaines"), ("Guillain-Barré", "Installation en moins de 4 semaines"), ("Neuropathie motrice multifocale", "Blocs de conduction moteurs"))))
C(Carte("npp-i-dem2", "096-08", "signes", "Neuropathie héréditaire démyélinisante", "multiple", 5,
    "Charcot-Marie-Tooth démyélinisante : indices ?",
    ["Pieds creux", "Ralentissement homogène des vitesses", "Histoire familiale", "Évolution lente"],
    ["PMP22", "Héréditaire"],
    "CMT1A",
    "CMT1A (duplication PMP22) : pieds creux, orteils en griffe, amyotrophie distale en mollet de coq, évolution lente, histoire familiale ; ENMG : ralentissement homogène et diffus des vitesses de conduction (contrairement aux formes acquises, hétérogènes avec blocs).",
    CEN, saisie=multiple("+Pieds creux", "+Ralentissement homogène des vitesses", "+Histoire familiale", "+Évolution lente", "Blocs de conduction multifocaux", "Hyperprotéinorachie franche")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("npp-l-exa1", "096-12", "imagerie", "Stratégie d’examens dans les neuropathies", "match", 4,
    "Examen et place dans le bilan : appariez.",
    ["Appariement"],
    ["Nerf", "Bilan"],
    "Stratégie",
    "Première intention : glycémie, HbA1c, NFS, créatinine, bilan hépatique, TSH, électrophorèse des protéines, vitamine B12, ENMG. L’ENMG n’est pas indispensable pour une polyneuropathie sensitive distale typique d’étiologie évidente (diabète). Deuxième intention selon l’orientation : ponction lombaire, anti-gangliosides, anti-MAG, biopsie neuromusculaire.",
    CEN, saisie=appariement(("Électrophorèse des protéines", "Première intention"), ("Anti-gangliosides", "Deuxième intention"), ("Biopsie neuromusculaire", "Dernier recours ciblé"))))
C(Carte("npp-l-exa2", "096-12", "imagerie", "ENMG facultatif", "unique", 4,
    "Polyneuropathie : situation où l’ENMG n’est pas indispensable ?",
    ["Sensitive distale typique chez un diabétique"],
    ["Nerf", "Bilan"],
    "Indication",
    "L’ENMG n’est pas indispensable pour une polyneuropathie sensitive distale symétrique typique d’étiologie évidente (diabète, alcool) ; il est nécessaire en cas de forme atypique (motrice, asymétrique, rapide, proximale).",
    CEN, saisie=unique("+Sensitive distale typique chez un diabétique", "Atteinte motrice asymétrique", "Évolution rapide en quelques semaines avec ataxie", "Atteinte proximale prédominante")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("npp-r2-mnm1", "096-11", "prises-en-charge", "Multinévrite : urgence", "truefalse", 3,
    "Mononeuropathie multiple subaiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Vascularite"],
    "Urgence",
    "Une mononeuropathie multiple subaiguë est une vascularite jusqu’à preuve du contraire : urgence diagnostique (biopsie neuromusculaire) et thérapeutique (corticoïdes ± immunosuppresseurs), car l’ischémie nerveuse entraîne des lésions axonales définitives et la vascularite peut menacer d’autres organes.",
    CEN, saisie=vrai_faux("V Vascularite jusqu’à preuve du contraire | Diabète jusqu’à preuve du contraire", "V Lésions axonales définitives | Lésions réversibles en règle", "V Biopsie neuromusculaire | Biopsie inutile")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("npp-s2-sla1", "096-05", "signes", "Neuropathie ou SLA ?", "match", 3,
    "Associer chaque élément à la neuropathie ou à la SLA.",
    ["Appariement"],
    ["Moteur", "Électrophysiologie"],
    "Distinction",
    "SLA : atteinte motrice pure (centrale et périphérique : fasciculations, amyotrophie, réflexes vifs), atteinte bulbaire possible, extension progressive, sensibilité normale, potentiels sensitifs normaux. Neuropathie périphérique : troubles sensitifs fréquents, aréflexie, potentiels sensitifs diminués. L’ENMG est discriminant.",
    CEN, saisie=appariement(("Réflexes vifs et fasciculations", "SLA"), ("Potentiels sensitifs diminués", "Neuropathie périphérique"), ("Examen qui tranche", "ENMG"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("npp-u2-typ1", "096-03", "signes", "Types de neuropathies", "match", 2,
    "Associer chaque neuropathie à sa topographie.",
    ["Appariement"],
    ["Neuropathie", "ENMG"],
    "Topographie",
    "Mononeuropathie : territoire d’un nerf (médian au canal carpien). Mononeuropathie multiple : territoires de plusieurs nerfs, asymétrique (vascularite). Polyneuropathie : longueur-dépendante, symétrique, début aux pieds. Polyradiculonévrite (Guillain-Barré) : extension ascendante symétrique, atteinte proximale et distale, aréflexie.",
    CEN, saisie=appariement(("Mononeuropathie", "Territoire d’un nerf"), ("Mononeuropathie multiple", "Plusieurs nerfs asymétriques"), ("Polyneuropathie", "Distale symétrique aux pieds"), ("Polyradiculonévrite", "Proximale et distale ascendante"))))
C(Carte("npp-u2-axo1", "096-06", "etiologies", "Polyneuropathies axonales", "multiple", 2,
    "Causes de polyneuropathie axonale longueur-dépendante ?",
    ["Diabète", "Alcool", "Insuffisance rénale", "Gammapathie monoclonale"],
    ["Pieds", "Sensitif"],
    "Causes principales",
    "Polyneuropathies axonales longueur-dépendantes : diabète (première cause), alcool, insuffisance rénale, carence en B12, médicaments (chimiothérapies), hypothyroïdie, VIH, gammapathie monoclonale. Malgré le bilan, une part reste idiopathique. Le Guillain-Barré est démyélinisant et aigu.",
    CEN, saisie=multiple("+Diabète", "+Alcool", "+Insuffisance rénale", "+Gammapathie monoclonale", "Syndrome de Guillain-Barré", "Sclérose en plaques")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("npp-y2-neu1", "096-09", "etiologies", "Causes de neuronopathie", "match", 3,
    "Associer chaque neuronopathie à sa cause.",
    ["Appariement"],
    ["Neurone", "Ganglion"],
    "Causes",
    "Neuronopathie sensitive : paranéoplasique (anti-Hu, cancer bronchique à petites cellules surtout), Gougerot-Sjögren, cisplatine, ataxie de Friedreich. Neuronopathie motrice : SLA (atteinte associée du motoneurone central), maladie de Kennedy, amyotrophie spinale.",
    CEN, saisie=appariement(("Anti-Hu", "Neuronopathie sensitive paranéoplasique"), ("Atteinte du motoneurone central associée", "SLA"), ("Gynécomastie et atteinte bulbaire", "Maladie de Kennedy"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("npp-c3-vasc1", "096-11", "biologie", "Mononeuropathie multiple : bilan", "multiple", 2,
    "Mononeuropathie multiple aiguë : bilan étiologique urgent ?",
    ["ANCA", "Cryoglobulinémie", "Sérologies VHB et VHC"],
    ["Vascularite", "Nerf"],
    "Bilan",
    "Mononeuropathie multiple d’installation rapide : urgence diagnostique et thérapeutique car la vascularite peut menacer d’autres organes (rein, tube digestif, cœur) ; bilan : ANCA, cryoglobulinémie, sérologies VHB et VHC, VIH, biopsie neuromusculaire ; puis corticoïdes ± immunosuppresseurs.",
    CEN, saisie=multiple("+ANCA", "+Cryoglobulinémie", "+Sérologies VHB et VHC", "Dosage de la vitamine D", "Électroencéphalogramme")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("npp-e3-topo1", "096-03", "signes", "Neuropathies : topographie", "match", 2,
    "Type de neuropathie et topographie : appariez.",
    ["Appariement"],
    ["Nerfs", "Topographie"],
    "Topographie",
    "Diagnostic des neuropathies périphériques : polyneuropathie (bilatérale, symétrique, distale, longueur-dépendante : chaussettes puis gants quand les troubles atteignent les genoux), mononeuropathie (un tronc nerveux), multinévrite (plusieurs troncs, asymétrique, asynchrone : vascularite), polyradiculonévrite (atteinte proximale et distale, aréflexie globale : Guillain-Barré).",
    CEN, saisie=appariement(("Polyneuropathie", "Distale symétrique"), ("Multinévrite", "Plusieurs troncs asymétriques"), ("Polyradiculonévrite", "Proximale et distale"), ("Mononeuropathie", "Tronc nerveux isolé"))))
C(Carte("npp-e3-rare1", "096-07", "etiologies", "Polyneuropathies rares", "match", 3,
    "Indice et cause rare de polyneuropathie axonale : appariez.",
    ["Appariement"],
    ["Nerfs", "Causes"],
    "Causes",
    "Polyneuropathies axonales longueur-dépendantes plus rares : amylose (atteinte cardiaque, dysautonomie, canal carpien bilatéral : TTR), toxiques industriels (n-hexane, plomb, arsenic), médicaments (chimiothérapies : vincristine, platines, taxanes ; isoniazide), génétique (Charcot-Marie-Tooth : pieds creux, histoire familiale), porphyrie, VIH.",
    CEN, saisie=appariement(("Pieds creux et histoire familiale", "Charcot-Marie-Tooth"), ("Cardiopathie et dysautonomie", "Amylose"), ("Chimiothérapie par vincristine", "Neuropathie toxique"), ("Douleurs abdominales et urines foncées", "Porphyrie"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("npp-g3-bil1", "096-06", "biologie", "Polyneuropathie : bilan de première intention", "multiple", 2,
    "Polyneuropathie axonale longueur-dépendante : bilan biologique initial ?",
    ["Glycémie et HbA1c", "Vitamine B12", "Électrophorèse des protéines"],
    ["Nerf", "Bilan"],
    "Bilan",
    "Polyneuropathie axonale longueur-dépendante : causes : diabète, alcool, médicaments (sels de platine, vincristine, métronidazole), insuffisance rénale, carence B12, hypothyroïdie, gammapathie, VIH ; bilan : glycémie à jeun et HbA1c, NFS-VGM, créatinine, TSH, vitamine B12, électrophorèse des protéines, transaminases et GGT.",
    HAS, saisie=multiple("+Glycémie et HbA1c", "+Vitamine B12", "+Électrophorèse des protéines", "Anticorps anti-NMDA", "Ponction lombaire systématique")))
C(Carte("npp-g3-mm1", "096-10", "maladies", "Mononeuropathie multiple : vascularite", "unique", 3,
    "Mononeuropathie multiple douloureuse, AEG, asthme : diagnostic ?",
    ["Granulomatose éosinophilique avec polyangéite"],
    ["Nerf", "Vascularite"],
    "Diagnostic",
    "Mononeuropathie multiple : atteintes tronculaires asymétriques successives ; causes : vascularites (périartérite noueuse, granulomatose éosinophilique avec polyangéite si asthme et hyperéosinophilie, cryoglobulinémie), diabète, lèpre, sarcoïdose, neuropathie héréditaire avec hypersensibilité à la pression ; biopsie neuromusculaire.",
    CEN, saisie=unique("+Granulomatose éosinophilique avec polyangéite", "Polyneuropathie alcoolique", "Syndrome du canal carpien", "Sclérose latérale amyotrophique à début bulbaire")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("npp-h3-mnm1", "096-11", "prises-en-charge", "Mononeuropathie multiple : urgence", "truefalse", 2,
    "Mononeuropathie multiple rapide : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Vascularite"],
    "Urgence",
    "Mononeuropathie multiple d’installation rapide = urgence diagnostique et thérapeutique car la vascularite peut menacer d’autres organes (rein, tube digestif) : créatinine, protéinurie, ANCA, cryoglobuline, complément ; biopsie neuromusculaire ; puis corticoïdes ± immunosuppresseurs.",
    CEN, saisie=vrai_faux("V Urgence diagnostique et thérapeutique | Bilan programmé sans urgence", "V Rechercher une atteinte rénale | Atteinte rénale non pertinente", "F Abstention puis réévaluation à 3 mois | Corticoïdes ± immunosuppresseurs")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("npp-k3-exc1", "096-12", "biologie", "Neuropathie périphérique : examens", "truefalse", 2,
    "Examens devant une polyneuropathie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Pieds"],
    "Stratégie",
    "Bilan de première intention : glycémie ± HbA1c, NFS, créatinine, bilan hépatique (transaminases), TSH, B12, électrophorèse et immunofixation des protéines sériques, sérologies VIH selon le contexte ; l’ENMG n’est pas indispensable pour une polyneuropathie sensitive distale symétrique typique d’étiologie évidente, il est nécessaire en cas de forme atypique ; ponction lombaire si suspicion de polyradiculonévrite.",
    CEN, saisie=vrai_faux("V ENMG inutile si forme typique d’étiologie évidente | ENMG indispensable même si diabète évident", "V Immunofixation des protéines | Immunofixation sans intérêt", "F Ponction lombaire de routine | Ponction lombaire si polyradiculonévrite")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("npp-n3-mnm1", "096-10", "etiologies", "Mononeuropathies multiples : causes", "multiple", 2,
    "Mononeuropathie multiple : étiologies principales ?",
    ["Vascularite nécrosante", "Diabète", "Lèpre", "Neuropathie avec hypersensibilité à la pression"],
    ["Nerfs", "Asymétrie"],
    "Causes",
    "Mononeuropathie multiple : atteintes tronculaires asymétriques successives ; causes : vascularites nécrosantes (périartérite noueuse, granulomatoses, cryoglobulinémie, polyarthrite rhumatoïde), diabète, lèpre, maladie de Lyme, VIH, sarcoïdose ; neuropathie héréditaire avec hypersensibilité à la pression (délétion PMP22) : paralysies tronculaires récidivantes après compressions minimes.",
    CEN, saisie=multiple("+Vascularite nécrosante", "+Diabète", "+Lèpre", "+Neuropathie avec hypersensibilité à la pression", "Carence en vitamine B12", "Syndrome du canal carpien isolé")))
C(Carte("npp-n3-urg1", "096-11", "prises-en-charge", "Mononeuropathie multiple : urgence", "truefalse", 2,
    "Mononeuropathie multiple aiguë : urgence, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerfs", "Vascularite"],
    "Urgence",
    "Une mononeuropathie multiple d’installation aiguë est une urgence diagnostique et thérapeutique car la vascularite peut menacer d’autres organes (rein, tube digestif, cœur) : bilan urgent (CRP, créatinine, protéinurie, ANCA, cryoglobulinémie, complément, sérologies VHB, VHC, VIH), ENMG, biopsie neuromusculaire, puis corticothérapie et immunosuppresseurs selon la cause.",
    CEN, saisie=vrai_faux("V Urgence diagnostique | Bilan programmé à 6 mois", "V Créatinine et protéinurie | Bilan rénal inutile", "F Biopsie neuromusculaire sans intérêt | Biopsie neuromusculaire utile")))
C(Carte("npp-n3-pnax1", "096-06", "etiologies", "Polyneuropathie longueur-dépendante : causes", "multiple", 2,
    "Polyneuropathie axonale longueur-dépendante : causes principales ?",
    ["Diabète", "Alcoolisme chronique", "Métronidazole au long cours", "Carence en vitamine B12"],
    ["Nerfs", "Pieds"],
    "Causes",
    "Polyneuropathies axonales longueur-dépendantes : diabète (première cause), alcool, insuffisance rénale chronique, carence en B12, hypothyroïdie, médicaments (chimiothérapies, métronidazole au long cours, isoniazide), VIH, gammapathie monoclonale ; malgré le bilan, environ 20 % restent idiopathiques ; le Guillain-Barré est démyélinisant, aigu et non longueur-dépendant.",
    CEN, saisie=multiple("+Diabète", "+Alcoolisme chronique", "+Métronidazole au long cours", "+Carence en vitamine B12", "Syndrome de Guillain-Barré", "Hypothyroïdie fruste")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("npp-p3-mnm1", "096-10", "etiologies", "Mononeuropathie multiple : contextes", "match", 2,
    "Mononeuropathie multiple : relier chaque contexte à la cause",
    ["Appariement"],
    ["Nerf", "Asymétrie"],
    "Étiologies",
    "Mononeuropathies multiples (atteintes tronculaires asymétriques successives) : vascularites (périartérite noueuse, granulomatose éosinophilique avec polyangéite, cryoglobulinémie), diabète, polyarthrite rhumatoïde, sarcoïdose, lèpre, maladie de Lyme, VIH ; neuropathie héréditaire avec hypersensibilité à la pression (délétion PMP22) : paralysies tronculaires récidivantes après compressions minimes.",
    CEN, saisie=appariement(("Asthme et hyperéosinophilie", "Granulomatose éosinophilique avec polyangéite"), ("Hépatite C, purpura des membres", "Cryoglobulinémie"), ("Érythème migrant après une piqûre de tique", "Maladie de Lyme"), ("Paralysies après compressions minimes", "Délétion PMP22"))))
C(Carte("npp-p3-pnl1", "096-06", "etiologies", "Polyneuropathie axonale : causes", "truefalse", 2,
    "Polyneuropathie axonale longueur-dépendante : première cause, Guillain-Barré et part idiopathique, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Pieds"],
    "Causes",
    "Polyneuropathies axonales longueur-dépendantes : causes principales diabète (première cause), alcool, médicaments neurotoxiques (sels de platine, métronidazole), carences (B12), insuffisance rénale, hypothyroïdie, gammapathie, VIH ; malgré le bilan, environ 20 % restent idiopathiques ; le Guillain-Barré est démyélinisant, non longueur-dépendant.",
    CEN, saisie=vrai_faux("V Diabète première cause | Diabète cause rare", "F Guillain-Barré typiquement axonal longueur-dépendant | Guillain-Barré typiquement démyélinisant", "V Environ 20 % idiopathiques | Moins de 1 % idiopathiques")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("npp-ov1-emg", "096-05", "imagerie", "SLA : examen de la dénervation", "unique", 3,
    "Suspicion de sclérose latérale amyotrophique : examen montrant une dénervation diffuse ?",
    ["Électromyogramme"],
    ["Neurone moteur", "Fasciculations"],
    "Exploration",
    "Sclérose latérale amyotrophique : atteinte combinée du motoneurone central (réflexes vifs, signe de Babinski) et périphérique (amyotrophie, fasciculations, crampes), sans trouble sensitif ; l’électroneuromyogramme confirme une dénervation active et chronique diffuse avec des conductions sensitives normales ; l’IRM médullaire élimine une myélopathie cervicarthrosique ; la ponction lombaire est normale.",
    CEN, saisie=unique("+Électromyogramme", "IRM cérébrale", "Ponction lombaire", "Biopsie musculaire")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-096-01", "096-02", "signes", "Neuropathie", "unique", 5,
    "Neuropathie : perte de la perception du diapason, quelles fibres atteintes ?",
    ["Grosses fibres"],
    ["Ataxie", "Aréflexie"],
    "Sémiologie",
    "Grosses fibres : vibration, position, réflexes ; petites fibres : douleur, température, système autonome.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Grosses fibres", "Petites fibres", "Fibres C", "Fibres sympathiques")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-096-02", "096-02", "signes", "Neuropathie périphérique", "unique", 7,
    "Neuropathie des petites fibres : que montre l’électroneuromyogramme ?",
    ["Un tracé normal"],
    ["Brûlures distales", "Biopsie de peau"],
    "Sémiologie",
    "Les petites fibres échappent à la stimulation électrique.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Un tracé normal", "Un bloc de conduction", "Une perte des ondes F", "Un ralentissement")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-096-03", "096-01", "signes", "Neuropathies périphériques", "unique", 7,
    "Polyneuropathie longueur-dépendante : où débute-t-elle ?",
    ["Aux pieds"],
    ["Symétrique", "Extension en chaussettes"],
    "Sémiologie",
    "Les fibres les plus longues d’abord.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Aux pieds", "Aux mains", "Au tronc", "Au visage")))
C(Carte("v70-096-04", "096-01", "maladies", "Neuropathies périphériques", "unique", 7,
    "Vitesses de conduction très ralenties : quel type d’atteinte ?",
    ["Démyélinisante"],
    ["Latences allongées", "Blocs de conduction"],
    "Diagnostic",
    "Exemple : Guillain-Barré.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Démyélinisante", "Axonale", "Neuronale", "Musculaire")))
C(Carte("v70-096-05", "096-01", "signes", "Neuropathies périphériques", "unique", 7,
    "Neuronopathie sensitive : quel trouble de l’équilibre domine ?",
    ["Ataxie proprioceptive"],
    ["Atteinte du ganglion spinal", "Force conservée"],
    "Sémiologie",
    "Penser à un cancer ou à Sjögren.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Ataxie proprioceptive", "Vertige rotatoire", "Parkinsonisme", "Steppage")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-096-06", "096-02", "biologie", "Neuropathie périphérique", "unique", 7,
    "Polyneuropathie : quels examens sanguins en premier ?",
    ["Glycémie, TSH, B12, électrophorèse"],
    ["Diabète et alcool d’abord", "Avec créatinine, NFS"],
    "Biologie",
    "Sérologie VIH selon contexte.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Glycémie, TSH, B12, électrophorèse", "PSA, CA 19-9, AFP", "Troponine, BNP, lactates", "Anti-CCP, HLA-B27")))
C(Carte("v70-096-07", "096-03", "etiologies", "Neuropathie périphérique", "unique", 7,
    "Pied tombant puis main tombante, amaigrissement, purpura : quel groupe de maladies ?",
    ["Vascularites"],
    ["Mononeuropathie multiple", "Biopsie neuromusculaire"],
    "Étiologie",
    "PAN, GEPA, cryoglobulinémie.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Vascularites", "Myopathies", "Leucodystrophies", "Radiculopathies discales")))
C(Carte("v70-096-08", "096-05", "signes", "SLA", "unique", 7,
    "SLA : quel signe de langue ?",
    ["Fasciculations, amyotrophie"],
    ["Dysarthrie, fausses routes", "Sensibilité normale"],
    "Sémiologie",
    "Forme bulbaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Fasciculations, amyotrophie", "Déviation isolée", "Dépapillation", "Macroglossie")))
C(Carte("v70-096-09", "096-05", "medicaments", "SLA", "unique", 7,
    "SLA : quel médicament prolonge la survie ?",
    ["Riluzole"],
    ["Anti-glutamate", "Transaminases à surveiller"],
    "Traitement",
    "Gain de quelques mois.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Riluzole", "Donépézil", "Baclofène", "Rivastigmine")))
C(Carte("v70-096-10", "096-07", "etiologies", "Polyneuropathies", "unique", 7,
    "Neuropathie, macroglossie, cardiomyopathie : quelle cause ?",
    ["Amylose AL"],
    ["Chaînes légères libres", "Hypotension orthostatique"],
    "Étiologie",
    "Biopsie de glandes salivaires.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Amylose AL", "Diabète", "Alcool", "Saturnisme")))
C(Carte("v70-096-11", "096-08", "biologie", "Polyneuropathies", "unique", 7,
    "PIDC : quelle anomalie du liquide cérébrospinal ?",
    ["Protéines hautes, cellules normales"],
    ["Dissociation albumino-cytologique", "Évolution > 2 mois"],
    "Biologie",
    "Immunoglobulines, corticoïdes, échanges.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Protéines hautes, cellules normales", "Hypoglycorachie", "Pléiocytose", "Sang")))
C(Carte("v70-096-12", "096-10", "etiologies", "Neuropathies", "unique", 7,
    "Paralysies au passage des canaux après une simple pression : quel gène ?",
    ["PMP22"],
    ["Délétion", "Neuropathie tomaculaire"],
    "Génétique",
    "Duplication : Charcot-Marie-Tooth 1A.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+PMP22", "SMN1", "DMPK", "HTT")))
C(Carte("v71-096-01", "096-03", "etiologies", "Nerfs touchés un à un", "unique", 6,
    "Quel groupe de maladies donne une mononeuropathie multiple ?",
    ["Vascularites"],
    ["Asymétrique", "Douleurs brutales"],
    "Groupe",
    "Chaque nerf souffre d’ischémie à son tour.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Vascularites", "Myopathies", "Carences vitaminiques", "Dystrophies")))
C(Carte("v71-096-02", "096-01", "signes", "Les fibres les plus longues", "unique", 1,
    "Neuropathie diabétique : où commencent les fourmillements ?",
    ["Aux pieds"],
    ["Symétrique, en chaussettes", "Perte du réflexe achilléen"],
    "Siège",
    "Les mains sont prises quand le trouble atteint les genoux.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Aux pieds", "Au visage", "Aux épaules", "Au tronc")))
C(Carte("v71-096-03", "096-01", "imagerie", "Blocs de conduction", "unique", 2,
    "Blocs de conduction à l’ENMG : quel type de neuropathie ?",
    ["Démyélinisante"],
    ["Latences allongées", "Guillain-Barré classique"],
    "Type",
    "La gaine est touchée, l’axone est d’abord épargné.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Démyélinisante", "Axonale", "Neuronale motrice", "Musculaire")))
C(Carte("v71-096-04", "096-01", "signes", "Les yeux fermés, il tombe", "unique", 2,
    "Romberg positif et force normale : quel trouble de l’équilibre ?",
    ["Ataxie proprioceptive"],
    ["Talonnement", "Aggravée dans le noir"],
    "Trouble",
    "La vue compensait le sens de position perdu.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Ataxie proprioceptive", "Ataxie cérébelleuse", "Syndrome extrapyramidal", "Paraparésie spastique")))
C(Carte("v71-096-05", "096-11", "etiologies", "Plusieurs nerfs, l’un après l’autre", "unique", 1,
    "Pied tombant puis main tombante, fièvre, amaigrissement : quelle cause ?",
    ["Vascularite"],
    ["Biopsie neuromusculaire", "ANCA"],
    "Cause",
    "Un traitement rapide limite les séquelles.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Vascularite", "Carence en vitamine B12", "Compression répétée", "Diabète débutant")))
C(Carte("v71-096-06", "096-05", "imagerie", "Le sensitif épargné", "unique", 2,
    "Maladie de Charcot : quels potentiels sensitifs trouve-t-on à l’électrophysiologie ?",
    ["Normaux"],
    ["Atteinte motrice pure", "Dénervation diffuse"],
    "Résultat",
    "Leur altération oriente vers un autre diagnostic.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Normaux", "Abolis", "Ralentis", "Diminués")))
C(Carte("v71-096-07", "096-05", "imagerie", "Des muscles dénervés", "unique", 1,
    "Fasciculations et amyotrophie : quel examen prouve la dénervation dans plusieurs territoires ?",
    ["Électromyogramme"],
    ["Régions bulbaire, cervicale, lombaire", "Aiguille"],
    "Examen",
    "Il cherche une atteinte de plusieurs régions, même muettes.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Électromyogramme", "Électroencéphalogramme", "Potentiels évoqués visuels", "Biopsie cutanée")))
C(Carte("v71-096-08", "096-05", "medicaments", "Quelques mois gagnés", "unique", 1,
    "Maladie de Charcot : quel antiglutamate prescrire ?",
    ["Riluzole"],
    ["Transaminases à surveiller", "Gain modeste"],
    "Médicament",
    "Les transaminases se surveillent.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Riluzole", "Mémantine", "Baclofène", "Pyridostigmine")))
C(Carte("v71-096-09", "096-02", "imagerie", "Des aiguilles et des chocs brefs", "unique", 1,
    "Axonal ou démyélinisant : quel examen classe une neuropathie périphérique ?",
    ["Électroneuromyogramme"],
    ["Vitesses de conduction", "Amplitudes motrices et sensitives"],
    "Examen",
    "Il précise aussi la topographie et la sévérité.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Électroneuromyogramme", "Potentiels évoqués auditifs", "IRM cérébrale", "Électroencéphalogramme")))
C(Carte("v71-096-10", "096-02", "mecanismes", "Le diapason ne vibre plus", "unique", 2,
    "Ataxie, aréflexie et sens vibratoire perdu : quelles fibres souffrent ?",
    ["Grosses fibres myélinisées"],
    ["Signe de Romberg", "ENMG perturbé"],
    "Fibres",
    "La proprioception et la vibration empruntent la même voie.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Grosses fibres myélinisées", "Petites fibres amyéliniques", "Fibres sympathiques", "Fibres pyramidales")))
C(Carte("v71-096-11", "096-02", "imagerie", "Un résultat qui ne rassure pas", "unique", 3,
    "Brûlures des pieds et biopsie cutanée anormale : que montrait l’ENMG ?",
    ["Un tracé normal"],
    ["Fibres trop fines pour être enregistrées", "Peau étudiée"],
    "Résultat",
    "L’examen explore uniquement les fibres de gros calibre.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Un tracé normal", "Un bloc de conduction", "Une dénervation diffuse", "Des potentiels polyphasiques")))
C(Carte("v71-096-12", "096-02", "biologie", "Quatre tubes pour commencer", "unique", 2,
    "Paresthésies symétriques des pieds sans cause évidente : quel bilan sanguin initial ?",
    ["Glycémie, TSH, B12, électrophorèse"],
    ["Causes carentielles et métaboliques", "Sérologies selon le contexte"],
    "Bilan",
    "L’alcool et les toxiques se cherchent à l’interrogatoire.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Glycémie, TSH, B12, électrophorèse", "Troponine, BNP, D-dimères, lactate", "PSA, ACE, CA 19-9, AFP", "Cortisol, ACTH, LH, FSH")))
C(Carte("v71-096-13", "096-07", "etiologies", "Un nerf, puis un autre, puis tous", "unique", 3,
    "Atteintes asymétriques de plusieurs troncs nerveux, fièvre et purpura : quelle cause ?",
    ["Vascularite"],
    ["Biopsie neuromusculaire", "Corticoïdes rapidement"],
    "Cause",
    "Les vaisseaux des nerfs sont occlus par l’inflammation.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+Vascularite", "Carence en B12", "Canal étroit", "Botulisme")))
C(Carte("v71-096-14", "096-10", "mecanismes", "Un gène de la myéline", "unique", 7,
    "Neuropathie par hypersensibilité à la pression : quel gène est délété ?",
    ["PMP22"],
    ["Chromosome 17", "Transmission dominante"],
    "Gène",
    "Sa duplication donne la maladie de Charcot-Marie-Tooth 1A.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+PMP22", "SMN1", "DMD", "HTT")))
C(Carte("v71-096-15", "096-03", "signes", "De bas en haut", "unique", 6,
    "Diabète ancien : comment progresse la perte de sensibilité ?",
    ["En chaussettes puis en gants"],
    ["Longueur-dépendante", "Symétrique"],
    "Progression",
    "Les fibres les plus longues souffrent les premières.",
    ("Collège des enseignants de neurologie · Référentiel, item 96 Neuropathies périphériques", "https://www.cen-neurologie.fr"), saisie=unique("+En chaussettes puis en gants", "En selle puis en ceinture", "D’un hémicorps à l’autre", "En bande sur le thorax")))
