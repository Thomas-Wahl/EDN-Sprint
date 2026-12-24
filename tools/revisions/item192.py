"""Item 192 · Pathologies auto-immunes : aspects épidémiologiques, diagnostiques et principes de traitement."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

ASSIM = ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org")
SNFMI = ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org")
GEAI = ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr")

LOT = Lot(items=[192], theme={192: "rhumato"}, icone={192: "immune"}, etiquette={192: "Maladies auto-immunes"})
C = LOT.cartes.append

C(Carte("mai-def", "192-01", "mecanismes", "Définition de l’auto-immunité", "truefalse", 1,
    "Auto-immunité : vrai ou faux ?",
    ["Rupture de tolérance au soi ; physiologique ou pathologique"],
    ["Tolérance", "Autoanticorps naturels"],
    "Définition",
    "L’auto-immunité est une réponse immunitaire adaptative (autoanticorps, lymphocytes T autoréactifs) dirigée contre des constituants du soi, liée à une rupture des mécanismes de tolérance. Une auto-immunité physiologique existe (autoanticorps naturels, de faible affinité, à faible titre). On parle de maladie auto-immune quand cette réponse entraîne des lésions tissulaires ou des troubles fonctionnels. Un autoanticorps isolé ne suffit donc pas au diagnostic.",
    ASSIM, saisie=vrai_faux("V L’auto-immunité résulte d’une rupture de tolérance | L’auto-immunité résulte d’un excès de tolérance", "V Il existe des autoanticorps naturels chez le sujet sain | Les autoanticorps signent une maladie", "V La maladie auto-immune suppose des lésions ou un trouble fonctionnel | La maladie auto-immune existe sans lésion", "F Un autoanticorps détecté définit une maladie auto-immune | Un autoanticorps peut exister sans maladie auto-immune", "F L’auto-immunité est une réaction de l’immunité innée | L’auto-immunité implique l’immunité adaptative")))
C(Carte("mai-epidemio", "192-02", "sante-publique", "Épidémiologie des maladies auto-immunes", "multi", 2,
    "Quelles caractéristiques épidémiologiques des maladies auto-immunes sont exactes ?",
    ["5 à 8 % de la population, prédominance féminine, adulte jeune"],
    ["Sex-ratio", "Multifactoriel"],
    "Épidémiologie",
    "Les maladies auto-immunes touchent environ 5 à 8 % de la population, ce qui en fait une cause majeure de morbidité. Elles prédominent chez la femme (environ trois quarts des cas, jusqu’à 9 femmes pour 1 homme dans le lupus et le Sjögren) et chez l’adulte jeune. Elles sont multifactorielles : terrain génétique (HLA), hormones, facteurs environnementaux (infections, tabac, UV, médicaments). Elles s’associent volontiers entre elles chez un même patient ou dans une même famille.",
    ASSIM, saisie=multiple("+Elles touchent 5 à 8 % de la population", "+Elles prédominent chez la femme", "+Elles débutent souvent chez l’adulte jeune", "+Elles peuvent s’associer chez un même patient", "Elles touchent surtout l’homme âgé", "Elles épargnent les femmes jeunes")))
C(Carte("mai-exemples", "192-03", "maladies", "MAI spécifiques d’organe et systémiques", "sort", 1,
    "Maladie auto-immune spécifique d’organe ou systémique ?",
    ["Organe : thyroïdite, diabète de type 1, Biermer ; systémique : lupus, Sjögren, sclérodermie"],
    ["Un organe", "Plusieurs organes"],
    "Exemples",
    "Spécifiques d’organe : thyroïdite de Hashimoto, maladie de Basedow, diabète de type 1, maladie de Biermer, myasthénie, maladie cœliaque, hépatite auto-immune, cholangite biliaire primitive, vitiligo, maladie d’Addison, pemphigus, purpura thrombopénique immunologique. Systémiques (non spécifiques d’organe) : lupus systémique, syndrome de Sjögren, sclérodermie systémique, myopathies inflammatoires, polyarthrite rhumatoïde, syndrome des antiphospholipides, vascularites à ANCA.",
    SNFMI, saisie=tri("Spécifique d’organe", "Systémique", a=["Thyroïdite de Hashimoto", "Diabète de type 1", "Myasthénie"], b=["Lupus systémique", "Syndrome de Sjögren", "Sclérodermie systémique"])))
C(Carte("mai-anticorps", "192-04", "biologie", "Familles d’autoanticorps", "match", 2,
    "Associe chaque autoanticorps à la maladie qu’il évoque.",
    ["Anti-ADN natif : lupus ; anti-centromère : sclérodermie limitée ; anti-CCP : polyarthrite rhumatoïde"],
    ["AAN", "ANCA"],
    "Autoanticorps",
    "Anticorps antinucléaires (AAN), avec leurs spécificités : anti-ADN natif et anti-Sm (lupus), anti-SSA et anti-SSB (Sjögren, lupus néonatal), anti-centromère (sclérodermie cutanée limitée), anti-topo-isomérase I ou Scl-70 (sclérodermie diffuse), anti-Jo1 (syndrome des antisynthétases), anti-histones (lupus induit). Autres familles : anti-CCP et facteur rhumatoïde (polyarthrite rhumatoïde), ANCA anti-PR3 et anti-MPO (vascularites), antiphospholipides (anticoagulant circulant, anticardiolipine, anti-bêta2-GP1).",
    GEAI, saisie=appariement(("Anti-ADN natif", "Lupus systémique"), ("Anti-centromère", "Sclérodermie cutanée limitée"), ("Anti-CCP", "Polyarthrite rhumatoïde"), ("Anti-SSA", "Syndrome de Sjögren"), ("ANCA anti-PR3", "Granulomatose avec polyangéite"))))
C(Carte("mai-systemiques", "192-05", "signes", "Caractéristiques des MAI systémiques", "multi", 2,
    "Quelles caractéristiques évoquent une maladie auto-immune systémique ?",
    ["Atteinte multiviscérale, signes généraux, AAN, cytopénies, hypergammaglobulinémie"],
    ["Polyarthrite", "Signes vasculaires"],
    "MAI systémiques",
    "Les MAI systémiques associent des atteintes de plusieurs organes : arthralgies ou arthrites, atteintes cutanées (photosensibilité, Raynaud, livedo), sérites, atteinte rénale, neurologique ou pulmonaire, syndrome sec, signes généraux (fièvre, asthénie, amaigrissement). Biologie : syndrome inflammatoire, cytopénies auto-immunes, hypergammaglobulinémie polyclonale, AAN à titre significatif, parfois hypocomplémentémie. Les autoanticorps sont dirigés contre des antigènes ubiquitaires.",
    SNFMI, saisie=multiple("+Atteinte de plusieurs organes", "+Phénomène de Raynaud", "+Anticorps antinucléaires", "+Hypergammaglobulinémie polyclonale", "Atteinte strictement limitée à la thyroïde", "Hypogammaglobulinémie")))
C(Carte("mai-organe", "192-06", "signes", "Caractéristiques des MAI spécifiques d’organe", "match", 2,
    "Associe chaque MAI spécifique d’organe à son autoanticorps et son mécanisme.",
    ["Basedow : anti-récepteur de la TSH stimulant ; myasthénie : anti-récepteur de l’acétylcholine bloquant"],
    ["Stimulant", "Destructeur"],
    "MAI spécifiques d’organe",
    "Les MAI spécifiques d’organe touchent un organe dont les antigènes sont la cible ; elles provoquent une destruction (diabète de type 1 : anti-GAD, anti-IA2 ; thyroïdite de Hashimoto : anti-TPO ; Biermer : anti-facteur intrinsèque), une stimulation (Basedow : anticorps anti-récepteur de la TSH stimulants) ou un blocage fonctionnel (myasthénie : anticorps anti-récepteur de l’acétylcholine). Le traitement est souvent substitutif (insuline, lévothyroxine, vitamine B12).",
    ASSIM, saisie=appariement(("Maladie de Basedow", "Anti-récepteur de la TSH stimulants"), ("Myasthénie", "Anti-récepteur de l’acétylcholine"), ("Diabète de type 1", "Anti-GAD"), ("Maladie de Biermer", "Anti-facteur intrinsèque"), ("Maladie cœliaque", "Anti-transglutaminase IgA"))))
C(Carte("mai-complement", "192-07", "biologie", "Anomalies immunologiques et du complément", "multi", 2,
    "Quelles anomalies immunologiques s’observent dans un lupus actif ?",
    ["Baisse de C3, C4, CH50, anti-ADN élevés, Coombs positif"],
    ["Consommation", "Complexes immuns"],
    "Complément",
    "Dans les maladies à complexes immuns (lupus actif, notamment rénal ; cryoglobulinémie), le complément est consommé : baisse du C3, du C4 et du CH50. Un déficit congénital en C4 ou C1q prédispose au lupus. Autres anomalies : hypergammaglobulinémie polyclonale, cryoglobuline, test de Coombs direct positif, anticorps antiphospholipides, facteur rhumatoïde. Le titre des anti-ADN natifs suit l’activité du lupus.",
    ASSIM, saisie=multiple("+Baisse du C3", "+Baisse du C4", "+Baisse du CH50", "+Anticorps anti-ADN natif élevés", "Augmentation du CH50", "Hausse du C4")))
C(Carte("mai-nfs-eps", "192-08", "biologie", "Hémogramme et électrophorèse", "multi", 1,
    "Quelles anomalies de l’hémogramme et de l’électrophorèse évoquent une MAI systémique ?",
    ["Cytopénies, lymphopénie, hypergammaglobulinémie polyclonale"],
    ["Cytopénies", "Profil électrophorétique"],
    "Hémogramme et électrophorèse",
    "Hémogramme : anémie inflammatoire ou hémolytique auto-immune (Coombs direct positif), leucopénie avec lymphopénie (lupus), neutropénie, thrombopénie auto-immune. Électrophorèse des protéines : hypergammaglobulinémie polyclonale (Sjögren, lupus, hépatite auto-immune), augmentation des alpha-2-globulines en cas d’inflammation. Dans le lupus, la VS est souvent élevée alors que la CRP reste normale hors infection ou sérite. Un pic monoclonal évoque plutôt une hémopathie (à rechercher dans le Sjögren : lymphome).",
    SNFMI, saisie=multiple("+Lymphopénie", "+Anémie hémolytique à Coombs positif", "+Thrombopénie", "+Hypergammaglobulinémie polyclonale", "Hyperéosinophilie majeure", "Polyglobulie")))
C(Carte("mai-titre", "192-09", "biologie", "Titre significatif des anticorps antinucléaires", "single", 2,
    "À partir de quel titre des AAN en immunofluorescence est-on significatif chez l’adulte ?",
    ["1/160"],
    ["Cellules HEp-2", "Faux positifs"],
    "Titre significatif",
    "Les AAN se recherchent par immunofluorescence indirecte sur cellules HEp-2. Chez l’adulte, un titre de 1/160 ou plus est considéré comme significatif ; des titres faibles (1/80) sont fréquents chez le sujet sain, surtout chez la femme et le sujet âgé, et au cours d’infections ou de médicaments. Un AAN positif doit être interprété avec la clinique et suivi de l’identification de la spécificité (anti-ADN natif, anti-ENA). Un AAN négatif rend un lupus très improbable.",
    GEAI, saisie=unique("+1/160", "1/20", "1/40", "1/1 280")))
C(Carte("mai-ttt", "192-10", "medicaments", "Principes du traitement des MAI systémiques", "truefalse", 2,
    "Traitement des maladies auto-immunes systémiques : vrai ou faux ?",
    ["Contrôler les poussées, prévenir les séquelles, limiter l’iatrogénie"],
    ["Hydroxychloroquine", "Vaccins vivants"],
    "Principes",
    "Objectifs : contrôler les poussées, prévenir les rechutes et les séquelles d’organe, limiter la toxicité des traitements, préserver la qualité de vie. Moyens : corticoïdes (avec mesures associées et décroissance), immunosuppresseurs (méthotrexate, azathioprine, mycophénolate, cyclophosphamide), hydroxychloroquine (pilier du lupus), biothérapies (rituximab, bélimumab, anti-TNF, anti-IL-6), immunoglobulines IV, échanges plasmatiques. Mesures générales : vaccinations avant immunosuppression (vaccins vivants contre-indiqués sous immunosuppresseurs), prévention des infections, programmation des grossesses, éducation thérapeutique. Les MAI spécifiques d’organe relèvent souvent d’un traitement substitutif.",
    SNFMI, saisie=vrai_faux("V L’hydroxychloroquine est un pilier du traitement du lupus | L’hydroxychloroquine est contre-indiquée dans le lupus", "V Les vaccins vivants sont contre-indiqués sous immunosuppresseur | Les vaccins vivants sont recommandés sous immunosuppresseur", "V La grossesse doit être programmée en période de rémission | La grossesse est conseillée en pleine poussée", "F Le traitement vise à faire disparaître les autoanticorps | Le traitement ne vise pas à faire disparaître les autoanticorps", "F Les corticoïdes sont poursuivis à forte dose à vie | Les corticoïdes sont diminués à la plus faible dose efficace")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "mai-def": "edn-192-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("mai-v-eps", "192-08", "biologie", "Électrophorèse dans les MAI", "single", 6,
    "Électrophorèse des protéines au cours d’une maladie auto-immune systémique active ?",
    ["Hypergamma polyclonale"],
    ["Plasmocytes", "Dôme", "Inflammation"],
    "Activation lymphocytaire B",
    "Anomalies évocatrices d’une MAI systémique : hémogramme (cytopénies auto-immunes, lymphopénie, anémie inflammatoire ou hémolytique), électrophorèse (hypergammaglobulinémie polyclonale, hyperalpha-2 inflammatoire), VS élevée avec CRP souvent normale dans le lupus.",
    SNFMI, saisie=unique("+Hypergamma polyclonale", "Pic monoclonal étroit", "Hypogammaglobulinémie", "Profil strictement normal")))
C(Carte("mai-v-def", "192-01", "mecanismes", "Définition de l’auto-immunité", "single", 6,
    "Auto-immunité : définition ?",
    ["Rupture de tolérance au soi"],
    ["Autoanticorps", "Lymphocytes", "Soi"],
    "Physiologique ou pathologique",
    "Auto-immunité : rupture de la tolérance immunitaire vis-à-vis du soi. Une auto-immunité physiologique existe (autoanticorps naturels) ; la maladie auto-immune survient quand la réponse entraîne des lésions tissulaires.",
    ASSIM, saisie=unique("+Rupture de tolérance au soi", "Hypersensibilité immédiate", "Réponse anormale à un allergène", "Infection chronique")))
C(Carte("mai-v-org", "192-03", "maladies", "MAI spécifiques d’organe et systémiques", "single", 6,
    "Exemple de maladie auto-immune spécifique d’organe ?",
    ["Thyroïdite de Hashimoto"],
    ["Glande", "Anti-TPO", "Localisé"],
    "Un organe",
    "MAI spécifiques d’organe : thyroïdite de Hashimoto, Basedow, diabète de type 1, maladie de Biermer, myasthénie, maladie cœliaque, hépatite auto-immune. MAI systémiques : lupus, Sjögren, sclérodermie, polyarthrite rhumatoïde, myosites.",
    SNFMI, saisie=unique("+Thyroïdite de Hashimoto", "Lupus érythémateux systémique", "Syndrome de Sjögren", "Sclérodermie")))
C(Carte("mai-w-hemo1", "192-08", "biologie", "Hémogramme et électrophorèse", "single", 6,
    "Lupus actif : anomalie fréquente de l’hémogramme ?",
    ["Lymphopénie"],
    ["Cytopénie", "Lymphocytes", "Activité"],
    "Atteinte hématologique",
    "MAI systémiques : cytopénies auto-immunes (lymphopénie, leucopénie, anémie hémolytique, thrombopénie), anémie inflammatoire ; électrophorèse : hypergammaglobulinémie polyclonale, élévation des α2-globulines si inflammation.",
    SNFMI, saisie=unique("+Lymphopénie", "Polyglobulie", "Hyperéosinophilie", "Hyperlymphocytose monoclonale")))
C(Carte("mai-w-hemo2", "192-08", "biologie", "Hémogramme et électrophorèse", "single", 6,
    "Syndrome de Gougerot-Sjögren : aspect de l’électrophorèse des protéines ?",
    ["Hypergammaglobulinémie polyclonale"],
    ["Dôme", "Lymphocytes B", "Gammaglobulines"],
    "Activation B",
    "L’hypergammaglobulinémie polyclonale (aspect en dôme) traduit l’activation lymphocytaire B des MAI (Sjögren, lupus). Un pic monoclonal doit faire rechercher une hémopathie (lymphome du Sjögren).",
    ASSIM, saisie=unique("+Hypergammaglobulinémie polyclonale", "Pic monoclonal", "Hypogammaglobulinémie", "Bloc bêta-gamma comme dans la cirrhose alcoolique")))
C(Carte("mai-w-def", "192-01", "mecanismes", "Définition", "single", 6,
    "Autoanticorps naturels sans lésion tissulaire : type d’auto-immunité ?",
    ["Physiologique"],
    ["Sujet sain", "Faible affinité", "Normal"],
    "Sans maladie",
    "Auto-immunité physiologique : autoanticorps naturels sans lésion. Maladie auto-immune : rupture de tolérance vis-à-vis d’antigènes du soi, avec réponse (autoanticorps, lymphocytes T autoréactifs) responsable de lésions tissulaires.",
    ASSIM, saisie=unique("+Physiologique", "Pathologique", "Allergique", "Auto-inflammation de l’immunité innée")))
C(Carte("mai-w-ex", "192-03", "maladies", "Exemples de MAI", "single", 6,
    "Maladie auto-immune spécifique d’organe ?",
    ["Maladie de Basedow"],
    ["Thyroïde", "Anti-récepteur de la TSH", "Un organe"],
    "Spécifique d’organe",
    "MAI spécifiques d’organe : Basedow, thyroïdite de Hashimoto, diabète de type 1, myasthénie, maladie de Biermer, maladie cœliaque, hépatite auto-immune. MAI systémiques : lupus, Sjögren, sclérodermie, myosites, polyarthrite rhumatoïde.",
    ASSIM, saisie=unique("+Maladie de Basedow", "Maladie lupique systémique", "Sclérodermie", "Syndrome de Gougerot-Sjögren")))
C(Carte("mai-w-ttt", "192-10", "medicaments", "Traitements des MAI", "single", 6,
    "Lupus systémique : traitement de fond recommandé chez tous ?",
    ["Hydroxychloroquine"],
    ["Antipaludéen", "Fond", "Poussées"],
    "Traitement de base",
    "Lupus : hydroxychloroquine pour tous (réduit poussées et mortalité ; surveillance ophtalmologique), corticoïdes à la dose minimale efficace, immunosuppresseurs selon les atteintes. Objectifs : contrôler l’activité, prévenir les lésions et les effets iatrogènes.",
    SNFMI, saisie=unique("+Hydroxychloroquine", "Méthotrexate", "Rituximab", "Cyclophosphamide intraveineux mensuel")))
C(Carte("mai-w-ac", "192-04", "biologie", "Autoanticorps", "single", 6,
    "Autoanticorps spécifique du lupus systémique ?",
    ["Anti-ADN natif"],
    ["Double brin", "Activité", "Rein"],
    "Spécificité",
    "Autoanticorps évocateurs : anti-ADN natif et anti-Sm (lupus), anti-SSA/SSB (Sjögren, lupus), anti-centromère et anti-Scl70 (sclérodermie), anti-Jo1 (myosite), anti-CCP (polyarthrite rhumatoïde), ANCA (vascularites).",
    GEAI, saisie=unique("+Anti-ADN natif", "Anti-centromère", "Anti-Jo1", "Anti-peptides cycliques citrullinés")))
C(Carte("mai-w-syst", "192-05", "signes", "MAI systémiques", "single", 6,
    "MAI systémique : terrain le plus fréquent ?",
    ["Femme jeune"],
    ["Sex-ratio", "Hormones", "Âge"],
    "Épidémiologie",
    "MAI systémiques : prédominance féminine (lupus ≈ 9 femmes pour 1 homme), début souvent entre 20 et 40 ans ; atteinte multiviscérale (peau, articulations, reins, séreuses), syndrome inflammatoire, autoanticorps antinucléaires.",
    SNFMI, saisie=unique("+Femme jeune", "Homme âgé", "Enfant de moins de 5 ans", "Homme d’âge moyen fumeur")))
C(Carte("mai-w-spec", "192-06", "biologie", "MAI spécifiques d’organe", "single", 6,
    "Maladie de Biermer : autoanticorps caractéristique ?",
    ["Anti-facteur intrinsèque"],
    ["Vitamine B12", "Estomac", "Gastrite"],
    "Marqueur",
    "MAI spécifiques d’organe : autoanticorps dirigés contre un antigène de l’organe : anti-facteur intrinsèque et anti-cellules pariétales (Biermer), anti-transglutaminase (cœliaque), anti-RACh (myasthénie), anti-TPO (Hashimoto), anti-récepteur de la TSH (Basedow).",
    ASSIM, saisie=unique("+Anti-facteur intrinsèque", "Anti-transglutaminase", "Anti-TPO", "Anti-récepteur de l’acétylcholine")))
C(Carte("mai-w-compl", "192-07", "biologie", "Complément", "single", 6,
    "Lupus avec néphropathie active : complément attendu ?",
    ["C3 et C4 bas"],
    ["Consommation", "Complexes immuns", "CH50"],
    "Activité",
    "Lupus actif (surtout rénal) : consommation du complément (C3, C4, CH50 bas) par les complexes immuns, anti-ADN natif élevés. Un déficit constitutionnel en C4 ou C1q favorise le lupus.",
    ASSIM, saisie=unique("+C3 et C4 bas", "C3 normal, C4 normal", "C3 normal et C4 élevé", "CH50 élevé de façon isolée")))
C(Carte("mai-w-titre", "192-09", "seuils", "Titre des anticorps antinucléaires", "single", 6,
    "Anticorps antinucléaires à 1/80 chez un sujet âgé : signification ?",
    ["Faible, souvent non pathologique"],
    ["Âge", "Seuil", "Population générale"],
    "Interprétation",
    "AAN par immunofluorescence : seuil de positivité ≥ 1/160 chez l’adulte (≥ 1/80 chez l’enfant) ; des titres faibles sont fréquents chez le sujet âgé ou sain et ne suffisent pas au diagnostic sans clinique compatible.",
    GEAI, saisie=unique("+Faible, souvent non pathologique", "Lupus certain", "Sclérodermie certaine", "Indication d’une corticothérapie d’emblée")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("mai-j-bio1", "192-08", "biologie", "VS et CRP dissociées", "single", 6,
    "Lupus actif sans infection : profil inflammatoire typique ?",
    ["VS élevée, CRP normale"],
    ["Dissociation", "Infection", "Poussée"],
    "Biologie",
    "Maladies auto-immunes systémiques : cytopénies (lymphopénie, thrombopénie, anémie hémolytique), hypergammaglobulinémie polyclonale, augmentation des alpha-2-globulines en cas d’inflammation ; dans le lupus, la VS est souvent élevée alors que la CRP reste normale hors infection.",
    SNFMI, saisie=unique("+VS élevée, CRP normale", "VS et CRP normales", "CRP très élevée isolée", "Procalcitonine élevée")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("mai-h-ex1", "192-03", "maladies", "MAI hépatiques", "multi", 5,
    "Maladies auto-immunes spécifiques du foie ?",
    ["Hépatite auto-immune", "Cholangite biliaire primitive"],
    ["Organe", "Anticorps"],
    "Exemples",
    "Spécifiques d’organe : thyroïdites (Hashimoto, Basedow), diabète de type 1, Biermer, myasthénie, hépatite auto-immune, cholangite biliaire primitive, maladie cœliaque. Systémiques : lupus, Sjögren, sclérodermie, polyarthrite rhumatoïde, myosites.",
    ASSIM, saisie=multiple("+Hépatite auto-immune", "+Cholangite biliaire primitive", "Hépatite B chronique", "Stéatose métabolique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("mai-f-sys1", "192-05", "biologie", "MAI systémique : antigènes", "single", 6,
    "Maladie auto-immune non spécifique d’organe : cible des autoanticorps ?",
    ["Antigènes ubiquitaires"],
    ["Noyau", "Diffus"],
    "Mécanisme",
    "MAI non spécifiques d’organe (lupus, Sjögren, sclérodermie, myosites) : autoanticorps dirigés contre des antigènes ubiquitaires (AAN), atteinte multiviscérale, signes généraux, syndrome inflammatoire, cytopénies ; femme jeune (lupus ≈ 9 femmes pour 1 homme).",
    SNFMI, saisie=unique("+Antigènes ubiquitaires", "Récepteur de la TSH", "Cellules β du pancréas", "Facteur intrinsèque")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("mai-d-comp1", "192-07", "biologie", "Complément consommé", "single", 4,
    "Lupus actif avec néphropathie : profil du complément ?",
    ["C3 et C4 abaissés"],
    ["Complexes immuns", "Consommation"],
    "Dosage",
    "Dans les maladies à complexes immuns (lupus actif, cryoglobulinémie), le complément est consommé (C3, C4, CH50 bas). Un déficit congénital en C4, C2 ou C1q prédispose au lupus. Le titre des anti-ADN natifs suit l’activité du lupus.",
    ASSIM, saisie=unique("+C3 et C4 abaissés", "C3 et C4 normaux", "C3 normal, C4 augmenté", "CH50 augmenté isolé")))
C(Carte("mai-d-comp2", "192-07", "biologie", "Déficit en C1q", "single", 5,
    "Déficit congénital en C1q : maladie favorisée ?",
    ["Lupus"],
    ["Clairance", "Corps apoptotiques"],
    "Prédisposition",
    "Les déficits des premières fractions (C1q, C4, C2) altèrent la clairance des complexes immuns et des corps apoptotiques : lupus.",
    ASSIM, saisie=unique("+Lupus", "Infections à Neisseria", "Angio-œdème héréditaire", "Hémoglobinurie paroxystique")))
C(Carte("mai-d-comp3", "192-07", "biologie", "Anti-ADN natif", "single", 5,
    "Lupus : anticorps dont le titre suit l’activité ?",
    ["Anti-ADN natif"],
    ["Double brin", "Activité"],
    "Suivi",
    "Les anti-ADN natifs, spécifiques, suivent l’activité (surtout rénale) ; les anti-Sm ne varient pas.",
    ASSIM, saisie=unique("+Anti-ADN natif", "Anti-Sm", "Anticorps antinucléaires", "Anti-SSA")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("mai-b-org1", "192-06", "maladies", "MAI spécifique d’organe", "single", 4,
    "Biermer : autoanticorps caractéristiques ?",
    ["Anti-cellules pariétales"],
    ["Facteur intrinsèque", "Estomac"],
    "Anticorps",
    "Les MAI spécifiques d’organe touchent un organe dont les antigènes sont la cible : autoanticorps dirigés contre un antigène de l’organe, provoquant une destruction (Hashimoto, Biermer, diabète de type 1) ou un blocage/stimulation fonctionnel (myasthénie, Basedow).",
    ASSIM, saisie=unique("+Anti-cellules pariétales", "Anti-TPO", "Anti-GAD", "Anti-récepteur de l’acétylcholine")))
C(Carte("mai-b-org2", "192-06", "maladies", "Blocage fonctionnel", "single", 5,
    "MAI par blocage d’un récepteur : exemple ?",
    ["Myasthénie"],
    ["Acétylcholine", "Jonction"],
    "Mécanisme",
    "Mécanismes des MAI d’organe : destruction (Hashimoto, diabète de type 1, Biermer) ou effet fonctionnel sur un récepteur : blocage (myasthénie) ou stimulation (Basedow).",
    ASSIM, saisie=unique("+Myasthénie", "Thyroïdite de Hashimoto", "Lupus systémique", "Diabète de type 1")))
C(Carte("mai-b-org3", "192-06", "maladies", "Hashimoto", "single", 4,
    "Thyroïdite de Hashimoto : anticorps ?",
    ["Anti-TPO"],
    ["Thyroperoxydase", "Destruction"],
    "Anticorps",
    "Hashimoto : anti-TPO (et anti-thyroglobuline), destruction thyroïdienne, hypothyroïdie.",
    ASSIM, saisie=unique("+Anti-TPO", "Anti-récepteur de la TSH", "Anti-GAD", "Anti-transglutaminase")))
C(Carte("mai-b-aan1", "192-09", "biologie", "Technique des AAN", "single", 4,
    "Recherche d’anticorps antinucléaires : quelle technique de dépistage ?",
    ["Immunofluorescence sur HEp-2"],
    ["Titre", "Aspect"],
    "Technique",
    "Les AAN se recherchent par immunofluorescence indirecte sur cellules HEp-2 (titre et aspect). Des titres faibles sont fréquents chez le sujet sain et le sujet âgé et ne suffisent pas au diagnostic sans clinique compatible ; un AAN négatif rend un lupus très improbable.",
    GEAI, saisie=unique("+Immunofluorescence sur HEp-2", "Western blot", "Électrophorèse", "Culture cellulaire")))
C(Carte("mai-b-aan2", "192-09", "biologie", "AAN négatifs", "single", 4,
    "AAN négatifs : conséquence pour le lupus ?",
    ["Très improbable"],
    ["Sensibilité", "Dépistage"],
    "Valeur",
    "La sensibilité des AAN dans le lupus est très élevée : un AAN négatif rend le lupus très improbable.",
    GEAI, saisie=unique("+Très improbable", "Confirmé", "Inchangé", "Plus probable qu’avant")))
C(Carte("mai-b-aan3", "192-09", "biologie", "AAN à titre faible", "single", 5,
    "AAN à 1/80 chez un sujet âgé asymptomatique : interprétation ?",
    ["Non significatif sans clinique"],
    ["Sujet âgé", "Sujet sain"],
    "Interprétation",
    "Les titres faibles d’AAN sont fréquents chez le sujet sain et âgé : ils doivent être interprétés avec la clinique et ne suffisent pas au diagnostic.",
    SNFMI, saisie=unique("+Non significatif sans clinique", "Lupus certain", "Sclérodermie débutante", "Indication de corticothérapie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("mai-r-tt1", "192-10", "medicaments", "Traitements des maladies auto-immunes", "match", 5,
    "Associer maladie auto-immune et principe de traitement",
    ["Associer"],
    ["Substitutif", "Immunosuppresseur"],
    "Principes",
    "MAI spécifiques d’organe : souvent traitement substitutif (lévothyroxine, insuline) ; MAI systémiques : corticoïdes, immunosuppresseurs, biothérapies (anti-CD20, anti-IL-6, anti-TNF), échanges plasmatiques dans certaines formes graves ; mesures générales : préserver la qualité de vie, prévention de la iatrogénie.",
    SNFMI, saisie=appariement(("Hashimoto", "Lévothyroxine"), ("Diabète de type 1", "Insuline"), ("Artérite à cellules géantes réfractaire", "Anti-IL-6"), ("Vascularite à ANCA grave", "Anti-CD20"))))
C(Carte("mai-r-def1", "192-01", "mecanismes", "Auto-immunité", "truefalse", 4,
    "Autoanticorps physiologiques ou pathologiques : vrai ou faux ?",
    ["Évaluer"],
    ["Soi", "Tolérance"],
    "Définition",
    "Auto-immunité physiologique : autoanticorps naturels de faible affinité, à faible titre, lymphocytes T autoréactifs contrôlés. Maladie auto-immune : réponse immunitaire pathologique dirigée contre des constituants du soi, responsable de lésions tissulaires. Un autoanticorps isolé ne suffit donc pas au diagnostic.",
    ASSIM, saisie=vrai_faux("V Autoanticorps naturels physiologiques | Autoanticorps pathologiques par définition", "V Un autoanticorps isolé ne suffit pas | Un autoanticorps isolé suffit au diagnostic", "V Maladie : lésions tissulaires | Maladie : pas de lésion tissulaire")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("mai-i-epi1", "192-02", "sante-publique", "Maladies auto-immunes : épidémiologie", "multiple", 4,
    "Maladies auto-immunes : épidémiologie ?",
    ["Prévalence d’environ 5 à 8 %", "Femmes dans les trois quarts des cas", "Origine multifactorielle", "Cause majeure de morbidité"],
    ["Sexe", "Environnement"],
    "MAI",
    "Les MAI touchent environ 5 à 8 % de la population, ce qui en fait une cause majeure de morbidité ; les femmes représentent environ trois quarts des cas (jusqu’à 9 femmes pour 1 homme dans le lupus). Elles sont multifactorielles : terrain génétique, facteurs environnementaux, hormonaux.",
    ASSIM, saisie=multiple("+Prévalence d’environ 5 à 8 %", "+Femmes dans les trois quarts des cas", "+Origine multifactorielle", "+Cause majeure de morbidité", "Prédominance masculine", "Cause génétique monogénique dominante")))
C(Carte("mai-i-epi2", "192-02", "seuils", "Lupus : sex-ratio", "unique", 3,
    "Lupus systémique : quel rapport entre les sexes ?",
    ["9 femmes pour 1 homme"],
    ["Sexe", "Hormones"],
    "Sex-ratio",
    "Le lupus a un sex-ratio d’environ 9 femmes pour 1 homme, en période d’activité génitale ; rôle des estrogènes.",
    ASSIM, saisie=unique("+9 femmes pour 1 homme", "1 femme pour 1 homme", "2 hommes pour 1 femme", "3 femmes pour 1 homme")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("mai-c-bio1", "192-08", "biologie", "Électrophorèse des protéines et MAI", "match", 3,
    "Anomalie de l’électrophorèse et signification : appariez.",
    ["Appariement"],
    ["Protéines", "Sérum"],
    "Interprétation",
    "Hausse des alpha-2-globulines : inflammation. Hypergammaglobulinémie polyclonale : activation lymphocytaire B des maladies auto-immunes systémiques (lupus, Sjögren). Pic monoclonal : évoque plutôt une hémopathie (myélome, MGUS).",
    ASSIM, saisie=appariement(("Alpha-2 élevées", "Inflammation"), ("Gammaglobulines polyclonales élevées", "Activation B auto-immune"), ("Pic monoclonal", "Hémopathie"))))
C(Carte("mai-c-bio2", "192-08", "biologie", "Hémogramme des MAI", "multiple", 3,
    "Maladie auto-immune systémique : anomalies évocatrices de l’hémogramme ?",
    ["Lymphopénie", "Anémie hémolytique auto-immune", "Thrombopénie périphérique"],
    ["Cytopénies", "Lupus"],
    "Hémogramme",
    "Anomalies évocatrices d’une MAI systémique : lymphopénie, leucopénie, anémie hémolytique auto-immune (Coombs positif), thrombopénie périphérique, anémie inflammatoire.",
    SNFMI, saisie=multiple("+Lymphopénie", "+Anémie hémolytique auto-immune", "+Thrombopénie périphérique", "Polyglobulie", "Hyperéosinophilie massive")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("mai-r2-car1", "192-05", "signes", "MAI non spécifiques d’organe", "multiple", 2,
    "Caractéristiques communes des MAI non spécifiques d’organe ?",
    ["Prédominance féminine", "Arthralgies", "Syndrome inflammatoire", "AAN positifs"],
    ["Lupus", "Systémique"],
    "Profil",
    "MAI systémiques (lupus, Sjögren, sclérodermie, myosites) : prédominance féminine (lupus ≈ 9 femmes pour 1 homme), début souvent entre 20 et 40 ans, signes généraux, arthralgies, atteinte cutanée, syndrome inflammatoire, AAN à titre significatif (≥ 1/160) puis anticorps spécifiques.",
    SNFMI, saisie=multiple("+Prédominance féminine", "+Arthralgies", "+Syndrome inflammatoire", "+AAN positifs", "Début après 80 ans en règle", "Atteinte limitée à un organe")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("mai-s2-org1", "192-03", "maladies", "MAI spécifiques d’organe ou systémiques", "match", 2,
    "Associer chaque maladie auto-immune à sa cible.",
    ["Appariement"],
    ["Auto-immunité", "Classification"],
    "Exemples",
    "MAI spécifiques d’organe : thyroïdite de Hashimoto, maladie de Basedow, diabète de type 1, vitiligo, pemphigus, myasthénie, purpura thrombopénique immunologique, maladie de Biermer. MAI systémiques : lupus, Sjögren, sclérodermie, myopathies inflammatoires, polyarthrite rhumatoïde, vascularites à ANCA.",
    SNFMI, saisie=appariement(("Maladie de Basedow", "Thyroïde"), ("Pemphigus", "Peau"), ("Myasthénie", "Jonction neuromusculaire"), ("Lupus systémique", "Atteinte systémique"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("mai-u2-aan1", "192-09", "biologie", "Titre significatif des anticorps antinucléaires", "truefalse", 3,
    "Anticorps antinucléaires : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Immunofluorescence", "Lupus"],
    "Titre",
    "Les AAN se recherchent par immunofluorescence indirecte sur cellules HEp-2, suivi de l’identification de la spécificité (anti-ADN natif, anti-ENA). Titre significatif ≥ 1/160 chez l’adulte, ≥ 1/80 chez l’enfant. Des titres faibles sont fréquents chez le sujet sain, le sujet âgé et au cours d’infections ; ils ne suffisent pas au diagnostic sans clinique compatible.",
    ASSIM, saisie=vrai_faux("V Seuil ≥ 1/160 chez l’adulte | Seuil ≥ 1/40 chez l’adulte", "V Titres faibles fréquents chez le sujet sain | Titres faibles spécifiques d’un lupus", "V Immunofluorescence sur cellules HEp-2 | Dépistage par ELISA anti-ADN natif")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("mai-w2-com1", "192-07", "biologie", "Complément et maladies auto-immunes", "truefalse", 3,
    "Complément et maladies auto-immunes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lupus", "C3 C4"],
    "Complément",
    "Dans les maladies à complexes immuns (lupus, cryoglobulinémie), le complément est consommé (C3, C4, CH50 bas). Les déficits des premières fractions (C1q, C2, C4) altèrent la clairance des complexes immuns et favorisent le lupus. Un déficit congénital en C4 est fréquent dans le lupus. Hypergammaglobulinémie polyclonale fréquente dans le lupus et le Sjögren.",
    ASSIM, saisie=vrai_faux("V Complément consommé dans le lupus actif | Complément élevé dans le lupus actif", "V Déficit en C1q favorisant le lupus | Déficit en C1q protecteur du lupus", "V Hypergammaglobulinémie polyclonale dans le Sjögren | Hypogammaglobulinémie typique du Sjögren")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("mai-a3-aan1", "192-05", "biologie", "MAI systémiques : démarche immunologique", "unique", 2,
    "MAI non spécifique d’organe : premier examen immunologique ?",
    ["Anticorps antinucléaires"],
    ["Auto-immun", "Femme"],
    "Dépistage",
    "MAI systémiques : prédominance féminine (lupus ≈ 9 femmes pour 1 homme), début souvent entre 20 et 40 ans, atteinte multiviscérale, évolution par poussées, syndrome inflammatoire ; dépistage par AAN à titre significatif, puis anticorps spécifiques (anti-ADN, anti-ENA).",
    ASSIM, saisie=unique("+Anticorps antinucléaires", "Facteur rhumatoïde", "Anticorps anti-transglutaminase", "Électrophorèse des protéines urinaires")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("mai-d3-org1", "192-06", "biologie", "MAI spécifiques d’organe", "match", 2,
    "Maladie auto-immune et anticorps : appariez.",
    ["Appariement"],
    ["Auto-immunité", "Organe"],
    "Anticorps",
    "MAI spécifiques d’organe : Basedow (anti-récepteur de la TSH stimulant), Hashimoto (anti-TPO), Biermer (anti-facteur intrinsèque, anti-cellules pariétales), myasthénie (anti-récepteur de l’acétylcholine, blocage), diabète de type 1 (anti-GAD, anti-IA2), maladie cœliaque (anti-transglutaminase IgA), cirrhose biliaire primitive (anti-mitochondries M2).",
    ASSIM, saisie=appariement(("Diabète de type 1", "Anti-GAD"), ("Maladie cœliaque", "Anti-transglutaminase"), ("Cholangite biliaire primitive", "Anti-mitochondries M2"), ("Myasthénie", "Anti-récepteur de l’acétylcholine"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("mai-g3-anti1", "192-05", "biologie", "MAI : anticorps spécifiques", "match", 3,
    "Anticorps et maladie auto-immune : appariez.",
    ["Appariement"],
    ["Auto-immunité", "Anticorps"],
    "Anticorps",
    "Maladies auto-immunes non spécifiques d’organe : anticorps antinucléaires (dépistage), puis anticorps spécifiques : anti-ADN natif (lupus), anti-Sm (lupus), anti-SSA/SSB (Gougerot-Sjögren, lupus néonatal), anti-centromère (sclérodermie cutanée limitée), anti-Scl70 (sclérodermie diffuse), anti-Jo1 (syndrome des antisynthétases), anti-CCP (polyarthrite rhumatoïde).",
    ASSIM, saisie=appariement(("Anti-centromère", "Sclérodermie cutanée limitée"), ("Anti-Jo1", "Syndrome des antisynthétases"), ("Anti-SSA", "Gougerot-Sjögren"), ("Anti-ADN natif", "Lupus systémique"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("mai-n3-sys1", "192-05", "maladies", "MAI non spécifiques d’organe", "truefalse", 2,
    "Maladies auto-immunes systémiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Auto-immunité", "Systémique"],
    "Caractéristiques",
    "Les MAI systémiques (non spécifiques d’organe : lupus, syndrome de Sjögren, sclérodermie, myosites, polyarthrite rhumatoïde) associent des atteintes de plusieurs organes ; les autoanticorps sont dirigés contre des antigènes ubiquitaires ; dépistage par AAN à titre significatif (≥ 1/160) ; prédominance féminine (lupus ≈ 9 femmes pour 1 homme), début souvent entre 20 et 40 ans, évolution par poussées.",
    ASSIM, saisie=vrai_faux("V Antigènes ubiquitaires | Antigènes propres à un organe", "V Lupus : forte prédominance féminine | Lupus : prédominance masculine", "F AAN à 1/40 significatifs | AAN ≥ 1/160 significatifs")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-192-01", "192-01", "mecanismes", "Auto-immunité", "unique", 5,
    "Mécanisme qui élimine les lymphocytes T autoréactifs dans le thymus ?",
    ["Sélection négative"],
    ["Tolérance centrale", "Apoptose"],
    "Repère",
    "Le thymus supprime les clones trop réactifs au soi : tolérance centrale.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Sélection négative", "Opsonisation", "Hypermutation", "Commutation isotypique")))
C(Carte("v70-192-02", "192-01", "mecanismes", "Auto-immunité", "unique", 6,
    "Cellules T qui freinent l’auto-immunité en périphérie ?",
    ["Régulatrices"],
    ["FOXP3", "CD4+ CD25+"],
    "Mécanisme",
    "Les Treg FOXP3 maintiennent la tolérance périphérique ; leur déficit donne le syndrome IPEX.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Régulatrices", "Cytotoxiques", "Tueuses", "Mémoire")))
C(Carte("v70-192-03", "192-01", "sante-publique", "Auto-immunité", "unique", 5,
    "Maladies auto-immunes : sexe le plus touché ?",
    ["Femmes"],
    ["Rôle hormonal et génétique", "5 à 8 % de la population"],
    "Santé publique",
    "Environ 8 malades sur 10 sont des femmes, sauf spondyloarthrites (non auto-immunes strictes).",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Femmes", "Hommes", "Égal", "Garçons")))
C(Carte("v70-192-04", "192-03", "maladies", "Auto-immunité", "unique", 5,
    "Maladie auto-immune systémique avec sécheresse des yeux et de la bouche ?",
    ["Syndrome de Sjögren"],
    ["Anti-SSA", "Parotidomégalie"],
    "Diagnostic",
    "Infiltrat lymphocytaire des glandes exocrines ; risque de lymphome.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Syndrome de Sjögren", "Basedow", "Vitiligo", "Maladie cœliaque")))
C(Carte("v70-192-05", "192-03", "maladies", "Auto-immunité", "unique", 5,
    "Maladie auto-immune propre à l’estomac ?",
    ["Maladie de Biermer"],
    ["Carence en B12", "Anti-facteur intrinsèque"],
    "Diagnostic",
    "Gastrite atrophique fundique, anémie macrocytaire ; surveillance endoscopique.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Maladie de Biermer", "Maladie de Whipple", "Lupus", "Maladie cœliaque")))
C(Carte("v70-192-06", "192-04", "biologie", "Auto-anticorps", "unique", 5,
    "Auto-anticorps de la myosite avec atteinte pulmonaire ?",
    ["Anti-JO1"],
    ["Antisynthétases", "Mains de mécanicien"],
    "Biologie",
    "Syndrome des antisynthétases : myosite, pneumopathie interstitielle, polyarthrite, mains de mécanicien.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Anti-JO1", "Anti-CCP", "Anti-TPO", "Anti-GBM")))
C(Carte("v70-192-07", "192-04", "biologie", "Auto-anticorps", "unique", 5,
    "Auto-anticorps de la sclérodermie diffuse ?",
    ["Anti-Scl70"],
    ["Topo-isomérase I", "Fibrose pulmonaire"],
    "Biologie",
    "Anti-Scl70 : forme diffuse et fibrose ; anti-centromère : forme limitée et HTAP.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Anti-Scl70", "Anti-centromère", "Anti-Sm", "Anti-CCP")))
C(Carte("v70-192-08", "192-08", "biologie", "Auto-immunité", "unique", 5,
    "Lupus : quelle cytopénie est due à des anticorps anti-hématies ?",
    ["Anémie hémolytique"],
    ["Coombs IgG et C3d", "Réticulocytes hauts"],
    "Biologie",
    "Critère de lupus : anémie hémolytique à test de Coombs positif.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Anémie hémolytique", "Leucopénie", "Thrombopénie", "Éosinophilie")))
C(Carte("v70-192-09", "192-08", "biologie", "Auto-immunité", "unique", 5,
    "Lupus avec CRP très élevée : que chercher d’abord ?",
    ["Infection"],
    ["CRP habituellement normale", "Sérite possible"],
    "Biologie",
    "La CRP reste basse dans la poussée lupique, sauf sérite : une hausse fait chercher une infection.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Infection", "Grossesse", "Hypothyroïdie", "Carence en fer")))
C(Carte("v70-192-10", "192-10", "prises-en-charge", "Auto-immunité", "unique", 5,
    "Avant un immunosuppresseur : quel point de prévention vérifier ?",
    ["Statut vaccinal"],
    ["Pneumocoque, grippe", "Vivants atténués avant"],
    "Prise en charge",
    "Mettre à jour les vaccins, dépister tuberculose, VHB, VHC, VIH avant l’immunosuppresseur.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Statut vaccinal", "Groupe sanguin", "Acuité visuelle", "Audition")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-192-11", "192-03", "etiologies", "Auto-immunité", "unique", 5,
    "Vitiligo : quelle cellule est détruite ?",
    ["Mélanocyte"],
    ["Taches blanches", "Thyroïdite associée"],
    "Étiologie",
    "Rechercher une dysthyroïdie par dosage de la TSH.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Mélanocyte", "Kératinocyte", "Fibroblaste", "Mastocyte")))
C(Carte("v70-192-12", "192-08", "biologie", "Auto-immunité", "unique", 7,
    "Lupus actif : que deviennent les fractions C3 et C4 ?",
    ["Elles baissent"],
    ["Complexes immuns", "Suivi de l’activité"],
    "Biologie",
    "Un C4 bas isolé peut venir d’un déficit génétique ou d’une cryoglobuline.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Elles baissent", "Elles montent", "Elles restent normales", "Seule C4 monte")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-192-13", "192-01", "etiologies", "Auto-immunité", "unique", 7,
    "Infection à streptocoque puis cardite : quel mécanisme de l’auto-immunité ?",
    ["Mimétisme moléculaire"],
    ["Antigènes communs", "Réaction croisée"],
    "Étiologie",
    "Campylobacter et Guillain-Barré : même principe.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Mimétisme moléculaire", "Déficit en complément", "Mutation du BRCA", "Apoptose normale")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-192-14", "192-01", "mecanismes", "Auto-immunité", "unique", 8,
    "Lymphocytes T régulateurs : quel facteur de transcription ?",
    ["FOXP3"],
    ["Déficit : syndrome IPEX", "CD25 fort"],
    "Mécanisme",
    "AIRE, lui, agit dans la médullaire du thymus.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+FOXP3", "AIRE", "STAT1", "TP53")))
C(Carte("v70-192-15", "192-03", "maladies", "Auto-immunité", "unique", 6,
    "Quelle maladie auto-immune détruit les surrénales ?",
    ["Maladie d’Addison"],
    ["Anticorps anti-21-hydroxylase", "Mélanodermie"],
    "Diagnostic",
    "Chercher aussi Hashimoto et diabète de type 1.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Maladie d’Addison", "Maladie de Cushing", "Syndrome de Conn", "Phéochromocytome")))
C(Carte("v70-192-16", "192-10", "medicaments", "Maladies auto-immunes", "unique", 7,
    "Cyclophosphamide à forte dose : quel produit protège la vessie ?",
    ["Mesna"],
    ["Acroléine", "Hydratation"],
    "Traitement",
    "La cystite hémorragique expose ensuite au cancer urothélial.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Mesna", "Leucovorine", "Acétylcystéine", "Naloxone")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-192-17", "192-04", "biologie", "Auto-immunité", "unique", 7,
    "Connectivite mixte : quel auto-anticorps la définit ?",
    ["Anti-U1-RNP"],
    ["Doigts boudinés", "Raynaud constant"],
    "Biologie",
    "Syndrome de Sharp.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Anti-U1-RNP", "Anti-Sm", "Anti-centromère", "Anti-SSB")))
C(Carte("v70-192-18", "192-08", "biologie", "Auto-immunité", "unique", 7,
    "TCA allongé sans saignement, thromboses répétées : que rechercher dans le plasma ?",
    ["Anticoagulant lupique"],
    ["Non corrigé par le plasma témoin", "Thromboses"],
    "Biologie",
    "À confirmer à 12 semaines.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Anticoagulant lupique", "Anti-facteur VIII", "Déficit en facteur XI", "Héparine résiduelle")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-192-19", "192-08", "biologie", "Lupus", "unique", 7,
    "Lupus en poussée : quelle fraction du complément s’effondre ?",
    ["C3 et C4"],
    ["Dépôts d’immuns complexes", "Rein à surveiller"],
    "Biologie",
    "Suivi de l’activité.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+C3 et C4", "C5 et C9", "C1 inhibiteur seul", "Facteur H")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-192-20", "192-02", "sante-publique", "Maladies auto-immunes", "unique", 7,
    "Quelle maladie auto-immune prédomine chez l’homme ?",
    ["Spondyloarthrite axiale"],
    ["HLA-B27", "Avant 45 ans"],
    "Santé publique",
    "Formes radiographiques : 2 à 3 pour 1.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Spondyloarthrite axiale", "Lupus", "Sjögren", "Hashimoto")))
C(Carte("v71-192-01", "192-05", "prises-en-charge", "Dermatomyosite de l’adulte", "unique", 7,
    "Dermatomyosite de l’adulte : quelle maladie associée rechercher dès le diagnostic ?",
    ["Cancer"],
    ["Érythème héliotrope", "Anticorps anti-TIF1 gamma"],
    "Maladie associée",
    "Le risque est maximal dans les trois ans qui entourent le diagnostic, surtout après 40 ans et avec des anticorps anti-TIF1 gamma.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Cancer", "Sarcoïdose", "Tuberculose", "Maladie cœliaque")))
C(Carte("v71-192-02", "192-10", "prises-en-charge", "Maladies auto-immunes systémiques", "unique", 5,
    "Maladie auto-immune grave : quels sont les deux temps du traitement ?",
    ["Induction puis entretien"],
    ["Rémission", "Prévention des rechutes"],
    "Schéma",
    "Un traitement intense obtient la rémission, un traitement plus léger la maintient et épargne les corticoïdes.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Induction puis entretien", "Attente puis chirurgie", "Curiethérapie puis greffe", "Vaccin puis sérum")))
C(Carte("v71-192-03", "192-10", "medicaments", "Rituximab", "unique", 5,
    "Rituximab : quelle cellule vise-t-il ?",
    ["Lymphocyte B"],
    ["Anti-CD20", "Vascularites à ANCA"],
    "Cible",
    "Il détruit les cellules CD20+, mais épargne les plasmocytes. Les vaccins répondent mal ensuite pendant des mois.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Lymphocyte B", "Lymphocyte T", "Macrophage", "Plaquette")))
C(Carte("v71-192-04", "192-10", "complications", "Immunosuppresseurs", "unique", 7,
    "Corticoïdes à forte dose et cyclophosphamide : quelle infection pulmonaire prévenir ?",
    ["Pneumocystose"],
    ["Cotrimoxazole", "Lymphopénie"],
    "Infection",
    "Le cotrimoxazole à dose prophylactique la prévient. Il faut surveiller la peau et les globules.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Pneumocystose", "Légionellose", "Coqueluche", "Psittacose")))
C(Carte("v71-192-05", "192-10", "medicaments", "Traitement de tous les lupus", "unique", 3,
    "Quel médicament prend-on à vie dans le lupus systémique ?",
    ["Hydroxychloroquine"],
    ["5 mg/kg par jour", "Surveiller la rétine"],
    "Médicament",
    "Il réduit poussées, thromboses et mortalité. On le garde pendant la grossesse.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Hydroxychloroquine", "Prednisone à forte dose", "Colchicine", "Méthotrexate")))
C(Carte("v71-192-06", "192-10", "prises-en-charge", "Avant l’immunosuppresseur", "unique", 4,
    "Que met-on à jour avant de débuter un immunosuppresseur ?",
    ["Vaccins"],
    ["Vivants interdits ensuite", "Pneumocoque, grippe"],
    "Point",
    "On vérifie aussi hépatites B et C, VIH et tuberculose latente.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Vaccins", "Mutuelle", "Lunettes", "Permis de conduire")))
C(Carte("v71-192-07", "192-10", "medicaments", "Vessie protégée", "unique", 6,
    "Quel médicament prévient la cystite hémorragique du cyclophosphamide ?",
    ["Mesna"],
    ["Neutralise l’acroléine", "Boire beaucoup"],
    "Médicament",
    "L’acide folinique sauve, lui, des effets du méthotrexate.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Mesna", "Acide folinique", "Furosémide", "Allopurinol")))
C(Carte("v71-192-08", "192-10", "mecanismes", "Cible du rituximab", "unique", 5,
    "Quelles cellules disparaissent du sang après rituximab ?",
    ["Lymphocytes B"],
    ["CD20", "Six mois au moins"],
    "Cellules",
    "Les plasmocytes, sans CD20, continuent de produire des anticorps.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Lymphocytes B", "Lymphocytes T", "Neutrophiles", "Plaquettes")))
C(Carte("v71-192-09", "192-10", "medicaments", "Champignon opportuniste", "unique", 6,
    "Contre quelle infection donne-t-on du cotrimoxazole avec les immunosuppresseurs ?",
    ["Pneumocystose"],
    ["Corticoïdes à plus de 20 mg", "CD4 bas"],
    "Infection",
    "On le poursuit tant que l’immunosuppression reste forte.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Pneumocystose", "Aspergillose", "Zona", "Candidose")))
C(Carte("v71-192-10", "192-10", "medicaments", "Deux temps", "unique", 4,
    "Comment appelle-t-on la phase qui suit l’induction dans une maladie auto-immune ?",
    ["Entretien"],
    ["Éviter la rechute", "Doses plus faibles"],
    "Phase",
    "On éteint d’abord la maladie, puis on empêche qu’elle reparte.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Entretien", "Sevrage", "Prémédication", "Consolidation chirurgicale")))
C(Carte("v71-192-11", "192-10", "prises-en-charge", "Avant la première perfusion", "unique", 3,
    "Rituximab prévu : que contrôler dans le carnet du patient ?",
    ["Statut vaccinal"],
    ["Vivants interdits ensuite", "Pneumocoque, grippe, hépatite B"],
    "Point",
    "Un vaccin vivant se fait au moins un mois avant.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Statut vaccinal", "Groupe sanguin", "Date de naissance des enfants", "Antécédent de fracture")))
C(Carte("v71-192-12", "192-10", "prises-en-charge", "Une fenêtre à saisir", "unique", 3,
    "Biothérapie programmée dans deux mois : que compléter avant de commencer ?",
    ["Vaccins"],
    ["Vivants d’abord", "Pneumocoque et grippe"],
    "Prévention",
    "Sous traitement, la réponse est moins bonne.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Vaccins", "Soins esthétiques", "Examens d’allergie", "Bilans sportifs")))
C(Carte("v71-192-13", "192-06", "maladies", "Un récepteur occupé", "unique", 3,
    "Autoanticorps qui empêchent l’acétylcholine d’agir : quelle maladie ?",
    ["Myasthénie"],
    ["Ptosis variable", "Fatigabilité"],
    "Maladie",
    "Dans le Basedow, l’anticorps stimule au contraire.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Myasthénie", "Maladie de Basedow", "Sclérose en plaques", "Polymyosite")))
C(Carte("v71-192-14", "192-06", "biologie", "Goitre et anticorps", "unique", 2,
    "Hypothyroïdie avec goitre ferme : quel anticorps demander d’abord ?",
    ["Anti-TPO"],
    ["Infiltrat lymphocytaire", "Positif neuf fois sur dix"],
    "Anticorps",
    "Il est positif dans plus de 90 % des cas.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Anti-TPO", "Anti-récepteur de la TSH", "Anti-insuline", "Anti-GAD")))
C(Carte("v71-192-15", "192-06", "biologie", "Estomac attaqué", "unique", 4,
    "Gastrite atrophique auto-immune : quels anticorps sont les plus sensibles ?",
    ["Anti-cellules pariétales"],
    ["Anti-facteur intrinsèque plus spécifique", "Carence en B12"],
    "Anticorps",
    "L’anti-facteur intrinsèque est plus spécifique.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Anti-cellules pariétales", "Anti-transglutaminase", "Anti-mitochondries", "Anti-muscle lisse")))
C(Carte("v71-192-16", "192-03", "maladies", "Des anticorps qui stimulent", "unique", 2,
    "Goitre, exophtalmie, anticorps anti-récepteur de la TSH : quelle maladie ?",
    ["Maladie de Basedow"],
    ["Spécifique d’organe", "Femme jeune"],
    "Maladie",
    "L’anticorps stimule au lieu de détruire.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Maladie de Basedow", "Maladie de Horton", "Maladie de Crohn", "Maladie de Wegener")))
C(Carte("v71-192-17", "192-03", "maladies", "Tout est sec", "unique", 2,
    "Collyres dix fois par jour, bouche pâteuse, parotides gonflées : quel syndrome ?",
    ["Syndrome de Sjögren"],
    ["Anti-SSA", "Biopsie des glandes salivaires"],
    "Syndrome",
    "Le lymphome est la complication à surveiller.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Syndrome de Sjögren", "Syndrome de CREST", "Syndrome de Goodpasture", "Syndrome de Felty")))
C(Carte("v71-192-18", "192-03", "maladies", "Le facteur manque", "unique", 3,
    "Anticorps anti-facteur intrinsèque, VGM à 118 : quelle maladie ?",
    ["Maladie de Biermer"],
    ["Gastrite atrophique du fundus", "Vitamine B12"],
    "Maladie",
    "On surveille l’estomac par endoscopie.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Maladie de Biermer", "Maladie cœliaque", "Maladie de Crohn", "Maladie de Ménétrier")))
C(Carte("v71-192-19", "192-03", "mecanismes", "Des taches blanches", "unique", 2,
    "Plaques dépigmentées des mains et de la bouche : quelle cellule a disparu ?",
    ["Mélanocyte"],
    ["Lumière de Wood", "Membrane basale"],
    "Cellule",
    "Le vitiligo s’associe aux thyroïdites.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Mélanocyte", "Kératinocyte", "Fibroblaste", "Cellule de Merkel")))
C(Carte("v71-192-20", "192-03", "maladies", "Bronzée et fatiguée", "unique", 3,
    "Anti-21-hydroxylase positifs, mélanodermie, malaises : quelle maladie ?",
    ["Maladie d’Addison"],
    ["Cortex surrénalien", "ACTH élevée"],
    "Maladie",
    "Le cortisol se remplace à vie.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Maladie d’Addison", "Maladie de Cushing", "Maladie de Conn", "Maladie de Basedow")))
C(Carte("v71-192-21", "192-08", "biologie", "Coombs positif", "unique", 1,
    "Coombs direct positif chez une lupique : quelle cytopénie ?",
    ["Anémie hémolytique"],
    ["Haptoglobine basse", "Réticulocytes élevés"],
    "Cytopénie",
    "L’haptoglobine est effondrée.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Anémie hémolytique", "Anémie ferriprive", "Thrombopénie centrale", "Aplasie médullaire")))
C(Carte("v71-192-22", "192-08", "complications", "Fièvre sous cyclophosphamide", "unique", 1,
    "Fièvre d’une lupique sous cyclophosphamide : quelle cause écarter d’abord ?",
    ["Infection"],
    ["CRP très augmentée", "Immunodépression"],
    "Cause",
    "Une CRP franche plaide dans ce sens.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Infection", "Poussée cutanée", "Allergie alimentaire", "Hyperthyroïdie")))
C(Carte("v71-192-23", "192-08", "biologie", "Ni corrigé, ni hémorragique", "unique", 2,
    "Fausses couches et TCA long non corrigé par le témoin : quelle anomalie ?",
    ["Anticoagulant lupique"],
    ["Risque de thrombose", "À recontrôler à 12 semaines"],
    "Anomalie",
    "Il allonge le TCA mais fait thromboser.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Anticoagulant lupique", "Maladie de Willebrand", "Carence en vitamine K", "Déficit en facteur VIII")))
C(Carte("v71-192-24", "192-08", "biologie", "Complément consommé", "unique", 2,
    "Néphrite lupique : quelles protéines du complément sont consommées ?",
    ["C3 et C4"],
    ["Voie classique", "Avec anti-ADN natif"],
    "Protéines",
    "Avec les anti-ADN natif, elles suivent l’activité.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+C3 et C4", "C5a et properdine", "C1-inhibiteur", "IgG et IgA")))
C(Carte("v71-192-25", "192-04", "biologie", "Lié à la néphrite", "unique", 1,
    "Quel auto-anticorps monte avec la néphrite lupique ?",
    ["Anti-ADN natif"],
    ["Test de Farr ou ELISA", "Complément bas"],
    "Anticorps",
    "Son taux suit l’activité de la maladie.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Anti-ADN natif", "Anti-CCP", "Anti-TPO", "Anti-centromère")))
C(Carte("v71-192-26", "192-04", "biologie", "Mains de mécanicien", "unique", 2,
    "Quel anticorps dirigé contre une ARNt synthétase chercher ?",
    ["Anti-JO1"],
    ["Syndrome des antisynthétases", "Raynaud"],
    "Anticorps",
    "Il définit le syndrome des antisynthétases.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Anti-JO1", "Anti-SSB", "Anti-Sm", "Anti-LKM1")))
C(Carte("v71-192-27", "192-04", "biologie", "Peau tendue au-delà des coudes", "unique", 1,
    "Peau épaisse remontant sur le tronc et fibrose pulmonaire : quel auto-anticorps ?",
    ["Anti-Scl70"],
    ["Topo-isomérase", "Forme diffuse"],
    "Anticorps",
    "Il cible la topo-isomérase 1.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Anti-Scl70", "Anti-centromère", "Anti-SSA", "Anti-MPO")))
C(Carte("v71-192-28", "192-04", "biologie", "Doigts boudinés", "unique", 3,
    "Syndrome de Sharp : quel auto-anticorps ?",
    ["Anti-U1-RNP"],
    ["Connectivite mixte", "AAN mouchetés"],
    "Anticorps",
    "Les doigts sont boudinés, le Raynaud constant.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Anti-U1-RNP", "Anti-nucléosome", "Anti-PM-Scl", "Anti-CCP")))
C(Carte("v71-192-29", "192-09", "biologie", "À peine positifs", "unique", 2,
    "Quelle valeur accorder à des anticorps antinucléaires à peine positifs ?",
    ["Faible, souvent non pathologique"],
    ["Seuil de 1/160", "Fréquents après 65 ans"],
    "Valeur",
    "Un sujet sain sur vingt en porte à ce niveau.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Faible, souvent non pathologique", "Certitude de lupus", "Preuve d’une vascularite en poussée évolutive", "Urgence thérapeutique")))
C(Carte("v71-192-30", "192-09", "biologie", "Un résultat qui rassure", "unique", 2,
    "Antinucléaires absents : que devient l’hypothèse d’un lupus systémique ?",
    ["Très improbable"],
    ["Sensibilité de 95 %", "Autre piste"],
    "Probabilité",
    "Leur sensibilité dépasse 95 %.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Très improbable", "Confirmée", "Inchangée", "À traiter par prudence")))
C(Carte("v71-192-31", "192-09", "biologie", "Fatigue et prise de sang", "unique", 2,
    "Antinucléaires positifs découverts sur un bilan de fatigue : que conclure ?",
    ["Non significatif sans clinique"],
    ["Interrogatoire et examen", "Pas de cascade d’examens"],
    "Conclusion",
    "Seuls des signes associés feraient poursuivre.",
    ("GEAI · Recommandations pour la recherche et l’interprétation des autoanticorps", "https://www.geai-immunologie.fr"), saisie=unique("+Non significatif sans clinique", "Lupus débutant à traiter", "Sclérodermie probable à explorer", "Vascularite à biopsier")))
C(Carte("v71-192-32", "192-02", "sante-publique", "Neuf pour une", "unique", 1,
    "Service de médecine interne, dix lupus systémiques : combien de femmes attend-on ?",
    ["9"],
    ["Âge de procréation", "Rôle des estrogènes"],
    "Nombre",
    "La maladie débute surtout à l’âge de procréer.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+9", "2", "5", "6")))
C(Carte("v71-192-33", "192-02", "sante-publique", "L’exception masculine", "unique", 2,
    "Contrairement au lupus, quel rhumatisme inflammatoire touche davantage l’homme jeune ?",
    ["Spondyloarthrite axiale"],
    ["HLA-B27", "Réveils nocturnes"],
    "Rhumatisme",
    "Il est lié au HLA-B27.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Spondyloarthrite axiale", "Polyarthrite rhumatoïde", "Syndrome de Sjögren", "Sclérodermie systémique")))
C(Carte("v71-192-34", "192-07", "maladies", "Des débris non ramassés", "unique", 3,
    "Déficit héréditaire en C1q, C2 ou C4 : quelle maladie auto-immune redouter ?",
    ["Lupus"],
    ["Début précoce", "Corps apoptotiques mal éliminés"],
    "Maladie",
    "Les complexes immuns et les débris cellulaires s’accumulent.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Lupus", "Maladie de Basedow", "Psoriasis", "Diabète de type 1")))
C(Carte("v71-192-35", "192-05", "sante-publique", "Neuf fois sur dix", "unique", 1,
    "Lupus, Sjögren, sclérodermie : quel profil de patient domine ?",
    ["Femme jeune"],
    ["Période d’activité génitale", "Rôle des hormones"],
    "Profil",
    "Le lupus touche neuf femmes pour un homme.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Femme jeune", "Homme âgé", "Garçon prépubère", "Homme jeune fumeur")))
C(Carte("v71-192-36", "192-05", "etiologies", "La paupière lilas alerte", "unique", 1,
    "Dermatomyosite à 60 ans : que faut-il chercher partout ?",
    ["Cancer"],
    ["Ovaire, poumon, sein", "Scanner et TEP"],
    "Association",
    "Le risque est maximal dans les trois ans autour du diagnostic.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Cancer", "Diabète", "Tuberculose", "Allergie")))
C(Carte("v71-192-37", "192-01", "mecanismes", "Le chef des régulateurs", "unique", 8,
    "Syndrome IPEX, lié à l’X : quel gène muté supprime les T régulateurs ?",
    ["FOXP3"],
    ["Entéropathie", "Diabète néonatal"],
    "Gène",
    "Eczéma et endocrinopathies complètent le tableau.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+FOXP3", "AIRE", "FAS", "CTLA-4")))
C(Carte("v71-192-38", "192-01", "mecanismes", "Un sosie bactérien", "unique", 7,
    "Protéine M du streptocoque proche de la myosine : quel mécanisme pathogène ?",
    ["Un mimétisme moléculaire"],
    ["Réaction croisée", "Rhumatisme"],
    "Mécanisme",
    "Il explique aussi certains Guillain-Barré post-Campylobacter.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Un mimétisme moléculaire", "Une anergie clonale", "Une délétion centrale", "Un déficit en complément")))
C(Carte("v71-192-39", "192-01", "mecanismes", "La paix rompue", "unique", 6,
    "Maladies auto-immunes : quel événement initial les définit ?",
    ["Une rupture de tolérance"],
    ["Soi", "Lymphocytes autoréactifs"],
    "Événement",
    "Elle résulte de facteurs génétiques, hormonaux et environnementaux.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Une rupture de tolérance", "Une carence vitaminique", "Une infection chronique obligatoire", "Une mutation unique")))
C(Carte("v71-192-40", "192-01", "mecanismes", "Les casques bleus", "unique", 7,
    "CD4+ CD25+ qui sécrètent IL-10 et TGF-bêta : quel nom ?",
    ["Les cellules T régulatrices"],
    ["Tolérance périphérique", "Suppression"],
    "Nom",
    "Leur déficit complet provoque une auto-immunité du nourrisson.",
    ("Collège des enseignants d’immunologie (ASSIM) · Immunopathologie, item 192", "https://www.assim.refer.org"), saisie=unique("+Les cellules T régulatrices", "Les cellules natural killer", "Les plasmocytes", "Les cellules dendritiques")))
C(Carte("v71-192-41", "192-08", "biologie", "Un stock qui fond", "unique", 6,
    "Glomérulonéphrite lupique en poussée : comment évoluent les composants du complément ?",
    ["Ils baissent"],
    ["Consommation", "CH50"],
    "Évolution",
    "Un déficit constitutionnel en C4 peut fausser la lecture.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+Ils baissent", "Ils augmentent", "Ils ne changent pas", "Ils oscillent chaque jour")))
C(Carte("v71-192-42", "192-08", "biologie", "Deux marqueurs qui divergent", "unique", 6,
    "Poussée de lupus : quelle discordance des marqueurs inflammatoires ?",
    ["VS élevée, CRP normale"],
    ["Hypergammaglobulinémie", "Sérite à part"],
    "Profil",
    "Une CRP franchement haute fait chercher une infection.",
    ("Collège de médecine interne (SNFMI) · Référentiel, maladies auto-immunes systémiques", "https://www.snfmi.org"), saisie=unique("+VS élevée, CRP normale", "VS normale, CRP élevée", "Deux marqueurs effondrés", "VS normale, procalcitonine élevée")))
