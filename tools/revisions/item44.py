"""Item 44 · Tuméfaction pelvienne chez la femme."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr")
PRO = ("CNGOF-SIFUD-PP · Recommandations pour la prise en charge du prolapsus génital (2021)", "https://www.cngof.fr")

LOT = Lot(items=[44], theme={44: "gyn"}, icone={44: "uterus"}, etiquette={44: "Tuméfaction pelvienne"})
C = LOT.cartes.append

C(Carte("tpel-frequentes", "44-01", "etiologies", "Causes fréquentes de tuméfaction pelvienne", "multi", 1,
    "Deux causes les plus fréquentes de tuméfaction pelvienne ?",
    ["Fibrome utérin, kyste ovarien"],
    ["Utérus", "Ovaire"],
    "Fréquence",
    "Les deux causes les plus fréquentes de tuméfaction pelvienne chez la femme sont le fibrome (myome) utérin et le kyste de l’ovaire. Toujours éliminer une grossesse (hCG) devant une masse pelvienne chez une femme en âge de procréer.",
    CNGOF, saisie=multiple("+Fibrome utérin", "+Kyste de l’ovaire", "Cancer du col utérin", "Globe vésical", "Rein pelvien")))
C(Carte("tpel-autres", "44-02", "etiologies", "Autres causes de tuméfaction pelvienne", "sort", 2,
    "Origine gynécologique ou extragynécologique ?",
    ["Globe vésical : extragynécologique"],
    ["Organe", "Grossesse"],
    "Autres causes",
    "Autres causes gynécologiques : grossesse intra-utérine ou extra-utérine, adénomyose, cancer de l’endomètre ou de l’ovaire, hydrosalpinx, pyosalpinx ou abcès tubo-ovarien, endométriome. Causes extragynécologiques : globe vésical (toujours vider la vessie avant l’examen), tumeur du sigmoïde ou du rectum, abcès appendiculaire ou sigmoïdien, rein pelvien, tumeur rétropéritonéale, fécalome.",
    CNGOF, saisie=tri("Gynécologique", "Extragynécologique", a=["Grossesse", "Hydrosalpinx", "Adénomyose"], b=["Globe vésical", "Cancer du sigmoïde", "Rein pelvien", "Abcès appendiculaire"])))
C(Carte("tpel-frequence", "44-03", "sante-publique", "Fréquence des fibromes et kystes", "truefalse", 3,
    "Fibromes et kystes ovariens : vrai ou faux ?",
    ["Fibromes : 20 à 40 % après 35 ans"],
    ["Âge", "Bénignité"],
    "Épidémiologie",
    "Les fibromes sont les tumeurs bénignes les plus fréquentes de la femme : 20 à 40 % des femmes de plus de 35 ans, plus fréquents chez les femmes d’origine africaine, hormonodépendants (régressent après la ménopause). Les kystes fonctionnels de l’ovaire sont très fréquents pendant la période d’activité génitale ; la grande majorité des masses annexielles de la femme non ménopausée sont bénignes. Le risque de malignité d’une masse ovarienne augmente après la ménopause.",
    CNGOF, saisie=vrai_faux("V Les fibromes touchent 20 à 40 % des femmes après 35 ans | Les fibromes touchent moins de 1 % des femmes après 35 ans", "V Les fibromes régressent après la ménopause | Les fibromes augmentent de volume après la ménopause", "V Les masses ovariennes sont surtout bénignes avant la ménopause | Les masses ovariennes sont surtout malignes avant la ménopause", "F Les fibromes se transforment souvent en sarcome | La transformation sarcomateuse d’un fibrome est exceptionnelle", "F Les kystes fonctionnels surviennent après la ménopause | Les kystes fonctionnels surviennent pendant la période d’activité génitale")))
C(Carte("tpel-fibrome-clinique", "44-04", "signes", "Clinique des fibromes", "multi", 1,
    "Signes cliniques évocateurs d’un fibrome utérin ?",
    ["Ménorragies, pesanteur, utérus augmenté irrégulier"],
    ["Saignements", "Toucher vaginal"],
    "Fibrome",
    "Le plus souvent asymptomatique (découverte fortuite). Symptômes : ménorragies (fibromes sous-muqueux ou interstitiels), ménométrorragies, pesanteur pelvienne, signes de compression (pollakiurie, constipation, douleurs), douleurs (nécrobiose), infertilité. Examen : utérus augmenté de volume, irrégulier, ferme, indolore, la masse est solidaire de l’utérus (mouvements transmis au col au toucher vaginal combiné au palper abdominal).",
    CNGOF, saisie=multiple("+Ménorragies", "+Pesanteur pelvienne", "+Masse solidaire de l’utérus", "+Pollakiurie par compression", "Masse séparée de l’utérus par un sillon", "Leucorrhées fétides constantes")))
C(Carte("tpel-fibrome-complications", "44-05", "complications", "Complications des fibromes", "multi", 2,
    "Complications des fibromes utérins ?",
    ["Anémie, nécrobiose, torsion, compression"],
    ["Grossesse", "Fibrome sous-séreux"],
    "Complications",
    "Complications : anémie ferriprive (ménorragies), nécrobiose aseptique (douleur pelvienne aiguë, fièvre modérée, surtout pendant la grossesse), torsion d’un fibrome sous-séreux pédiculé, compression (urétérale avec hydronéphrose, vésicale, rectale, veineuse avec thrombose), accouchement par le col d’un fibrome sous-muqueux pédiculé, infertilité et complications obstétricales (fausses couches, présentation dystocique, hémorragie du post-partum). La transformation en léiomyosarcome est exceptionnelle.",
    CNGOF, saisie=multiple("+Anémie ferriprive", "+Nécrobiose aseptique", "+Torsion d’un fibrome pédiculé", "+Hydronéphrose", "Dégénérescence maligne fréquente", "Hyperthyroïdie")))
C(Carte("tpel-kystes-types", "44-06", "etiologies", "Étiologies des kystes ovariens", "sort", 2,
    "Kyste ovarien fonctionnel ou organique ?",
    ["Kyste dermoïde : organique"],
    ["Cycle", "Tumeur"],
    "Types de kystes",
    "Kystes fonctionnels (dépendants du cycle, régressent spontanément) : kyste folliculaire, kyste du corps jaune (dont corps jaune hémorragique). Kystes organiques (tumeurs) : tératome mature (kyste dermoïde, le plus fréquent avant 30 ans), cystadénome séreux, cystadénome mucineux, endométriome (endométriose), tumeurs frontières et malignes, tumeurs des cordons sexuels.",
    CNGOF, saisie=tri("Fonctionnel", "Organique", a=["Kyste folliculaire", "Kyste du corps jaune"], b=["Kyste dermoïde", "Cystadénome séreux", "Cystadénome mucineux", "Endométriome"])))
C(Carte("tpel-kyste-clinique", "44-07", "signes", "Clinique des kystes ovariens", "multi", 2,
    "Signes cliniques d’un kyste ovarien ?",
    ["Souvent asymptomatique, masse latéro-utérine"],
    ["Toucher vaginal", "Fortuite"],
    "Kyste",
    "Souvent asymptomatique, découvert à une échographie. Symptômes possibles : douleurs ou pesanteur pelvienne, troubles du cycle, dyspareunie, signes de compression, augmentation du volume abdominal (gros kystes). Examen : masse latéro-utérine, séparée de l’utérus par un sillon, mobile indépendamment de lui (mouvements non transmis au col). Rechercher ascite, adénopathies, altération de l’état général (malignité).",
    CNGOF, saisie=multiple("+Masse latéro-utérine", "+Sillon de séparation avec l’utérus", "+Découverte fréquente à l’échographie", "Masse solidaire du col au toucher vaginal", "Ménorragies constantes")))
C(Carte("tpel-fonctionnel-organique", "44-08", "imagerie", "Kyste fonctionnel ou organique", "multi", 1,
    "Arguments pour un kyste fonctionnel de l’ovaire ?",
    ["Uniloculaire, anéchogène, < 6 cm, disparaît"],
    ["Échographie", "3 mois"],
    "Différencier",
    "Kyste fonctionnel : femme en période d’activité génitale, kyste uniloculaire, anéchogène, à paroi fine, sans végétation ni cloison, généralement < 6-8 cm, qui disparaît en moins de 3 mois (contrôle échographique en début de cycle). Kyste organique : persistance > 3 mois, végétations, cloisons, composante solide, contenu échogène (dermoïde, endométriome), femme ménopausée. Une pilule œstroprogestative ne fait pas disparaître un kyste fonctionnel plus vite (CNGOF 2013).",
    CNGOF, saisie=multiple("+Kyste uniloculaire anéchogène", "+Paroi fine sans végétation", "+Disparition au contrôle à 3 mois", "+Femme non ménopausée", "Présence de végétations endokystiques", "Persistance au-delà de 6 mois")))
C(Carte("tpel-kyste-complications", "44-09", "complications", "Complications des kystes ovariens", "multi", 2,
    "Complications des kystes ovariens ?",
    ["Torsion, hémorragie, rupture, malignité"],
    ["Urgence", "Infection"],
    "Complications",
    "Complications : torsion d’annexe (urgence chirurgicale), hémorragie intrakystique (douleur brutale, image échogène), rupture (douleur, hémopéritoine possible), compression des organes de voisinage, infection, dystocie pendant la grossesse, dégénérescence maligne (tumeurs organiques).",
    CNGOF, saisie=multiple("+Torsion d’annexe", "+Hémorragie intrakystique", "+Rupture", "+Compression vésicale", "Ménorragies abondantes", "Accouchement par le col")))
C(Carte("tpel-torsion", "44-10", "complications", "Torsion d’annexe", "multi", 1,
    "Torsion d’annexe : vrais énoncés ?",
    ["Douleur brutale, vomissements, urgence chirurgicale"],
    ["Doppler", "Chirurgie"],
    "Torsion",
    "Torsion d’annexe : douleur pelvienne brutale, intense, latéralisée, avec nausées et vomissements, souvent sans fièvre, chez une femme jeune porteuse d’un kyste (parfois inconnu). Échographie : masse annexielle, ovaire augmenté de volume ; un Doppler normal n’élimine pas le diagnostic. Urgence chirurgicale : cœlioscopie avec détorsion et traitement conservateur de l’ovaire, même s’il paraît nécrotique. Éliminer une grossesse extra-utérine (hCG).",
    CNGOF, saisie=multiple("+Douleur brutale latéralisée", "+Nausées et vomissements", "+Cœlioscopie en urgence", "+Détorsion conservatrice", "Un Doppler normal élimine le diagnostic", "Annexectomie")))
C(Carte("tpel-imagerie", "44-11", "imagerie", "Imagerie d’une tuméfaction pelvienne", "order", 2,
    "Hiérarchisez les examens d’imagerie d’une tuméfaction pelvienne.",
    ["Échographie pelvienne, puis IRM pelvienne"],
    ["Première intention", "Indéterminée"],
    "Imagerie",
    "Première intention : échographie pelvienne par voies abdominale (sus-pubienne) et endovaginale, avec Doppler. Deuxième intention : IRM pelvienne, pour une masse annexielle indéterminée à l’échographie (score O-RADS IRM) ou la cartographie de fibromes avant traitement. Le scanner n’a pas sa place pour caractériser une masse pelvienne (bilan d’extension d’un cancer).",
    CNGOF, saisie=ordre("Échographie pelvienne sus-pubienne et endovaginale", "IRM pelvienne si masse indéterminée", "Scanner seulement pour l’extension d’un cancer")))
C(Carte("tpel-prolapsus-def", "44-12", "maladies", "Définition du prolapsus génital", "single", 1,
    "Prolapsus génital : définition ?",
    ["Saillie des organes pelviens dans le vagin"],
    ["Soutènement", "Vulve"],
    "Prolapsus",
    "Le prolapsus génital est la saillie, permanente ou à l’effort, d’une ou plusieurs parois vaginales (et des organes pelviens qui les soutiennent : vessie, utérus, rectum, intestin) dans la lumière vaginale ou au-delà de la vulve, par défaillance des structures de soutènement (fascias, ligaments, muscles releveurs de l’anus). Facteurs : accouchements par voie basse, âge, ménopause, obésité, efforts de poussée, constipation, toux chronique.",
    PRO, saisie=unique("+Saillie des organes pelviens dans le vagin", "Descente du rectum par l’anus", "Hernie inguinale chez la femme", "Incontinence urinaire d’effort isolée")))
C(Carte("tpel-compartiments", "44-13", "maladies", "Compartiments du prolapsus", "match", 2,
    "Associez chaque prolapsus à son compartiment.",
    ["Cystocèle → antérieur"],
    ["Vessie", "Rectum"],
    "Compartiments",
    "Compartiment antérieur : cystocèle (vessie), urétrocèle. Compartiment moyen (apical) : hystéroptose ou hystérocèle (utérus), prolapsus du dôme vaginal après hystérectomie. Compartiment postérieur : rectocèle (rectum), élytrocèle ou entérocèle (cul-de-sac de Douglas contenant de l’intestin grêle). Quantification par la classification POP-Q ou de Baden-Walker.",
    PRO, saisie=appariement(("Cystocèle", "Compartiment antérieur"), ("Hystéroptose", "Compartiment moyen"), ("Rectocèle", "Compartiment postérieur"))))
C(Carte("tpel-prolapsus-diff", "44-14", "etiologies", "Diagnostics différentiels du prolapsus", "multi", 3,
    "Diagnostics différentiels du prolapsus génital ?",
    ["Kyste vaginal, polype ou fibrome accouché"],
    ["Col", "Anus"],
    "Différentiels",
    "Diagnostics différentiels : kyste vaginal (kyste du canal de Gartner), polype ou fibrome sous-muqueux accouché par le col, allongement hypertrophique du col (col long sans descente de l’utérus), diverticule sous-urétral, tumeur vaginale ou cervicale, prolapsus rectal (extériorisation par l’anus) et hémorroïdes.",
    PRO, saisie=multiple("+Fibrome accouché par le col", "+Kyste du canal de Gartner", "+Allongement hypertrophique du col", "+Prolapsus rectal", "Cystocèle", "Rectocèle")))
C(Carte("tpel-prolapsus-freq", "44-15", "sante-publique", "Fréquence du prolapsus", "single", 3,
    "Prolapsus génital symptomatique : prévalence chez la femme adulte ?",
    ["Environ 5 %"],
    ["Symptômes", "Examen"],
    "Épidémiologie",
    "Un prolapsus est retrouvé à l’examen chez 30 à 50 % des femmes (souvent asymptomatique), mais il n’est symptomatique que chez 3 à 6 % d’entre elles. Le risque d’être opérée d’un prolapsus au cours de la vie est d’environ 10 à 20 %. La prévalence augmente avec l’âge et la parité.",
    PRO, saisie=unique("+Environ 5 %", "Environ 0,1 %", "Environ 50 %", "Environ 90 %")))
C(Carte("tpel-prolapsus-signes", "44-16", "signes", "Signes du prolapsus", "multi", 1,
    "Signes cliniques d’un prolapsus génital ?",
    ["Boule vaginale, pesanteur, troubles urinaires"],
    ["Effort", "Pesanteur"],
    "Signes",
    "Signes : sensation de boule vaginale ou d’extériorisation (signe le plus spécifique), pesanteur pelvienne aggravée en fin de journée, par la station debout et les efforts, soulagée par le décubitus ; troubles urinaires (dysurie, nécessité de réintégrer le prolapsus pour uriner, incontinence d’effort parfois masquée par le prolapsus), troubles anorectaux (dyschésie, manœuvres digitales), troubles sexuels. Examen en position gynécologique, au repos et en poussée, valve par valve.",
    PRO, saisie=multiple("+Sensation de boule vaginale", "+Aggravation en position debout", "+Dysurie", "+Dyschésie", "Aggravation en décubitus", "Fièvre")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tpel-fibrome-complications": "edn-044-05-v54",
    "tpel-prolapsus-signes": "edn-044-16-v54",
    "tpel-frequentes": "lot-044-01",
    "tpel-autres": "lot-044-02",
    "tpel-fibrome-clinique": "lot-044-04",
    "tpel-kystes-types": "lot-044-06",
    "tpel-kyste-clinique": "lot-044-07",
    "tpel-fonctionnel-organique": "lot-044-08",
    "tpel-kyste-complications": "lot-044-09",
    "tpel-torsion": "lot-044-10",
    "tpel-imagerie": "lot-044-11",
    "tpel-prolapsus-def": "lot-044-12",
    "tpel-compartiments": "lot-044-13"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tpel-w-tors", "44-10", "signes", "Torsion d’annexe", "single", 6,
    "Douleur pelvienne brutale avec nausées, kyste ovarien connu : diagnostic à évoquer ?",
    ["Torsion d’annexe"],
    ["Urgence chirurgicale", "Cœlioscopie", "Vomissements"],
    "Complication mécanique",
    "Torsion d’annexe : douleur brutale, latéralisée, avec nausées/vomissements, souvent sur kyste ; échographie (doppler peu fiable) ; cœlioscopie en urgence pour détorsion conservatrice.",
    CNGOF, saisie=unique("+Torsion d’annexe", "Kyste fonctionnel", "Endométriose", "Dysménorrhée primaire de l’adolescente")))
C(Carte("tpel-w-fib", "44-04", "signes", "Fibromes utérins", "single", 6,
    "Symptôme principal des fibromes sous-muqueux ?",
    ["Ménorragies"],
    ["Anémie ferriprive", "Saignement", "Cavité"],
    "Règles abondantes",
    "Fibromes : souvent asymptomatiques ; sous-muqueux = ménorragies, anémie, infertilité ; interstitiels/sous-séreux = pesanteur, compression (pollakiurie, constipation). Utérus augmenté de volume au TV.",
    CNGOF, saisie=unique("+Ménorragies", "Aménorrhée secondaire", "Dyspareunie", "Leucorrhées purulentes avec fièvre")))
C(Carte("tpel-w-kyst", "44-07", "signes", "Kystes ovariens", "single", 6,
    "Masse latéro-utérine au TV : signe en faveur d’une origine annexielle ?",
    ["Sillon entre masse et utérus"],
    ["Toucher vaginal", "Mobilisation", "Séparation"],
    "Indépendance",
    "Masse annexielle au TV : latéro-utérine, séparée de l’utérus par un sillon, ne suivant pas les mouvements utérins. Fibrome : masse solidaire de l’utérus. Échographie pelvienne de première intention.",
    CNGOF, saisie=unique("+Sillon entre masse et utérus", "Masse médiane", "Masse dure", "Masse mobile avec le col")))
C(Carte("tpel-w-prol", "44-16", "signes", "Prolapsus génital", "single", 6,
    "Prolapsus : sensation typique décrite par la patiente ?",
    ["Boule vaginale"],
    ["Pesanteur", "Fin de journée", "Extériorisation"],
    "Ressenti local",
    "Prolapsus : sensation de boule ou de pesanteur vaginale, majorée à l’effort et en fin de journée, troubles urinaires (dysurie, incontinence masquée), anorectaux, sexuels. Examen en poussée.",
    PRO, saisie=unique("+Boule vaginale", "Douleur aiguë pelvienne", "Métrorragies", "Fièvre avec écoulement purulent du col")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("tpel-h-tor1", "044-10", "imagerie", "Torsion : Doppler", "truefalse", 5,
    "Torsion d’annexe, diagnostic et chirurgie : vrai ou faux ?",
    ["Doppler normal n’élimine pas"],
    ["Kyste", "Cœlioscopie"],
    "Diagnostic",
    "Douleur pelvienne brutale avec nausées ou vomissements chez une femme jeune porteuse d’un kyste ; échographie (masse annexielle, ovaire augmenté de volume), mais un Doppler normal n’élimine pas le diagnostic ; cœlioscopie en urgence pour détorsion et conservation de l’ovaire.",
    CNGOF, saisie=vrai_faux("V La cœlioscopie se fait en urgence | La cœlioscopie se programme à distance",
                          "V L’ovaire est conservé si possible | L’ovaire tordu est retiré par principe",
                          "F Un flux Doppler présent élimine la torsion | Un flux Doppler présent n’élimine pas la torsion")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("tpel-d-fib1", "044-04", "signes", "Fibrome au toucher vaginal", "single", 4,
    "Masse pelvienne dont les mouvements sont transmis au col : origine ?",
    ["Utérine"],
    ["Toucher combiné", "Palper"],
    "Solidaire",
    "Fibrome : le plus souvent asymptomatique, découverte fortuite. Symptômes : ménorragies (sous-muqueux), pesanteur ou compression (interstitiels, sous-séreux). Examen : utérus augmenté, irrégulier ; masse dont les mouvements sont transmis au col au toucher vaginal combiné au palper abdominal.",
    CNGOF, saisie=unique("+Utérine", "Ovarienne", "Tubaire", "Digestive")))
C(Carte("tpel-d-fib2", "044-04", "signes", "Fibrome sous-séreux", "single", 5,
    "Fibrome sous-séreux volumineux : symptôme le plus habituel ?",
    ["Pesanteur pelvienne"],
    ["Compression", "Volume"],
    "Localisation",
    "Fibromes interstitiels et sous-séreux : pesanteur, compression (pollakiurie, constipation). Fibromes sous-muqueux : ménorragies, ménométrorragies.",
    CNGOF, saisie=unique("+Pesanteur pelvienne", "Ménorragies abondantes", "Aménorrhée secondaire", "Leucorrhées purulentes")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("tpel-b-pro1", "044-16", "signes", "Prolapsus : symptôme", "single", 4,
    "Prolapsus génital : symptôme typique ?",
    ["Boule vaginale à l’effort"],
    ["Pesanteur", "Décubitus"],
    "Plainte",
    "Prolapsus : sensation de boule vaginale ou de pesanteur pelvienne, majorée à l’effort et en fin de journée, soulagée par le décubitus ; dysurie avec nécessité de réintégrer le prolapsus pour uriner (manœuvres digitales), incontinence d’effort parfois masquée par le prolapsus, dyschésie. Examen en position gynécologique, au repos et en poussée, valves pour chaque étage.",
    PRO, saisie=unique("+Boule vaginale à l’effort", "Douleur lombaire nocturne", "Saignement post-coïtal", "Fièvre et leucorrhées")))
C(Carte("tpel-b-pro2", "044-16", "signes", "Incontinence masquée", "single", 5,
    "Prolapsus : pourquoi l’incontinence d’effort peut être masquée ?",
    ["Effet pelote du prolapsus"],
    ["Coudure", "Urètre"],
    "Mécanisme",
    "Le prolapsus coude l’urètre : l’incontinence d’effort apparaît après réintégration ou chirurgie.",
    PRO, saisie=unique("+Effet pelote du prolapsus", "Hypertonie du détrusor", "Atrophie vaginale", "Infection urinaire")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("tpel-n-et2", "044-01", "biologie", "Masse pelvienne et grossesse", "single", 4,
    "Masse pelvienne chez une femme en âge de procréer : premier examen biologique ?",
    ["hCG"],
    ["Grossesse", "Utérus"],
    "Examen",
    "Devant une masse pelvienne chez une femme en âge de procréer, on élimine d’abord une grossesse par dosage d’hCG.",
    PRO, saisie=unique("+hCG", "CA 125", "ACE", "AFP")))
C(Carte("tpel-n-et3", "044-01", "etiologies", "Masse utérine", "single", 5,
    "Masse pelvienne solidaire de l’utérus, contours bosselés : diagnostic ?",
    ["Fibrome"],
    ["Myome", "Échographie"],
    "Diagnostic",
    "Une masse solidaire de l’utérus, mobile avec lui, aux contours bosselés évoque un fibrome ; une masse latéro-utérine séparée par un sillon évoque une origine annexielle.",
    CNGOF, saisie=unique("+Fibrome", "Kyste ovarien", "Hydrosalpinx", "Fécalome")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("tpel-m-pro2", "044-12", "etiologies", "Facteurs du prolapsus", "multiple", 5,
    "Prolapsus génital : facteurs de risque ?",
    ["Accouchements voie basse", "Âge", "Obésité", "Toux chronique"],
    ["Releveurs", "Pression"],
    "Facteurs",
    "Facteurs : accouchements par voie basse (gros enfant, forceps), âge, ménopause, obésité, hyperpression abdominale (toux chronique, constipation, port de charges).",
    PRO, saisie=multiple("+Accouchements voie basse", "+Âge", "+Obésité", "+Toux chronique", "Césarienne programmée", "Nulliparité")))
C(Carte("tpel-m-cau1", "044-02", "etiologies", "Tuméfaction pelvienne non gynécologique", "multiple", 5,
    "Tuméfaction pelvienne : causes à évoquer ?",
    ["Globe vésical", "Grossesse", "Abcès tubo-ovarien", "Tumeur rétropéritonéale"],
    ["Vessie", "Annexe"],
    "Causes",
    "Autres causes de tuméfaction pelvienne : grossesse intra-utérine ou extra-utérine, globe vésical (vider la vessie avant l’examen), abcès tubo-ovarien, pyosalpinx, tumeur digestive ou rétropéritonéale.",
    CNGOF, saisie=multiple("+Globe vésical", "+Grossesse", "+Abcès tubo-ovarien", "+Tumeur rétropéritonéale", "Kyste sébacé", "Hernie hiatale")))
C(Carte("tpel-m-cau2", "044-02", "prises-en-charge", "Examen pelvien", "single", 4,
    "Avant un examen pelvien pour masse : geste ?",
    ["Vider la vessie"],
    ["Globe", "Piège"],
    "Geste",
    "Vider la vessie avant l’examen pour ne pas confondre un globe avec une masse.",
    CNGOF, saisie=unique("+Vider la vessie", "Lavement rectal", "Jeûne de 6 heures", "Prémédication")))
C(Carte("kov-m-fo1", "044-08", "imagerie", "Kyste fonctionnel ou organique", "match", 5,
    "Associer caractère du kyste et nature",
    ["Associer"],
    ["Échographie", "Cycle"],
    "Orientation",
    "Kyste fonctionnel : femme en période d’activité génitale, uniloculaire, anéchogène, paroi fine, généralement < 6-8 cm, régresse au contrôle échographique en début de cycle (CNGOF 2013). Organique : persiste, cloisons, végétations, composante solide, contenu échogène.",
    CNGOF, saisie=appariement(("Anéchogène, régresse", "Fonctionnel"), ("Composante solide", "Organique"), ("Persiste après 3 mois", "Organique à explorer"))))
C(Carte("kov-m-fo2", "044-08", "imagerie", "Contrôle d’un kyste", "single", 5,
    "Kyste ovarien simple de 4 cm : contrôle quand ?",
    ["En début de cycle"],
    ["Régression", "Fonctionnel"],
    "Moment",
    "Un kyste d’allure fonctionnelle se contrôle par échographie en début de cycle, après les règles, à 2-3 mois.",
    CNGOF, saisie=unique("+En début de cycle", "Au milieu du cycle", "Dans 1 an", "Pendant les règles")))
C(Carte("kov-m-sym1", "044-07", "signes", "Kyste ovarien : clinique", "multiple", 5,
    "Kyste ovarien : symptômes possibles ?",
    ["Pesanteur pelvienne", "Volume abdominal augmenté", "Troubles urinaires"],
    ["Latéro-utérin", "Masse"],
    "Symptômes",
    "Symptômes possibles : pesanteur pelvienne, douleurs, augmentation du volume abdominal, compression (troubles urinaires ou digestifs), altération de l’état général si malin. Examen : masse latéro-utérine ne suivant pas les mouvements utérins. Échographie pelvienne de première intention.",
    CNGOF, saisie=multiple("+Pesanteur pelvienne", "+Volume abdominal augmenté", "+Troubles urinaires", "Masse suivant l’utérus", "Écoulement mammaire")))

# --- couverture 2026-12 (vague 19) ---

# --- couverture 2026-12 (vague 20) ---
C(Carte("tpel-l-kys1", "044-09", "complications", "Complications des kystes ovariens", "match", 3,
    "Complication et signe évocateur : appariez.",
    ["Appariement"],
    ["Annexe", "Ovaire"],
    "Complications",
    "Torsion d’annexe : douleur brutale, nausées, urgence chirurgicale (détorsion cœlioscopique). Hémorragie intrakystique : douleur, image échogène à l’échographie. Rupture : épanchement, hémopéritoine possible. Kystes volumineux : compression des organes de voisinage ; dystocie pendant la grossesse.",
    CNGOF, saisie=appariement(("Torsion", "Douleur brutale avec vomissements"), ("Hémorragie intrakystique", "Contenu échogène"), ("Rupture", "Épanchement péritonéal"), ("Kyste volumineux", "Compression vésicale"))))
C(Carte("tpel-l-kys2", "044-09", "complications", "Torsion d’annexe", "unique", 3,
    "Suspicion de torsion d’annexe : conduite ?",
    ["Cœlioscopie en urgence"],
    ["Ovaire", "Douleur"],
    "Conduite",
    "La torsion d’annexe est une urgence chirurgicale : cœlioscopie en urgence pour détorsion (conservation de l’ovaire même d’aspect nécrotique), sans attendre d’imagerie de confirmation si la clinique est évocatrice.",
    CNGOF, saisie=unique("+Cœlioscopie en urgence", "IRM pelvienne à distance", "Antalgiques et réévaluation à 48 h", "Échographie de contrôle à 3 mois")))
C(Carte("tpel-l-pro1", "044-13", "maladies", "Compartiments du prolapsus", "match", 3,
    "Compartiment et prolapsus : appariez.",
    ["Appariement"],
    ["Périnée", "Vagin"],
    "Compartiments",
    "Antérieur : cystocèle, urétrocèle. Moyen : hystérocèle, prolapsus du dôme vaginal après hystérectomie. Postérieur : rectocèle, élytrocèle (cul-de-sac de Douglas contenant de l’intestin grêle). Quantification par la classification POP-Q ou de Baden-Walker.",
    PRO, saisie=appariement(("Cystocèle", "Compartiment antérieur"), ("Hystérocèle", "Compartiment moyen"), ("Rectocèle", "Compartiment postérieur"))))
C(Carte("tpel-l-pro2", "044-13", "maladies", "Élytrocèle", "unique", 4,
    "Élytrocèle : contenu ?",
    ["Intestin grêle"],
    ["Douglas", "Hernie"],
    "Définition",
    "L’élytrocèle est une hernie du cul-de-sac de Douglas contenant de l’intestin grêle, entre vagin et rectum (compartiment postérieur). Quantification des prolapsus : POP-Q ou Baden-Walker.",
    PRO, saisie=unique("+Intestin grêle", "Vessie", "Rectum", "Utérus")))
C(Carte("tpel-l-fib1", "044-05", "complications", "Complications des fibromes", "truefalse", 3,
    "Fibromes : nécrobiose et transformation, vrai ou faux ?",
    ["Évaluer"],
    ["Myome", "Utérus"],
    "Complications",
    "Complications : hémorragie (ménorragies, anémie), nécrobiose aseptique (douleur pelvienne aiguë, fièvre modérée, surtout pendant la grossesse), torsion d’un myome sous-séreux pédiculé, compression urinaire ou veineuse avec thrombose, dystocie et hémorragie du post-partum. La transformation en léiomyosarcome est exceptionnelle.",
    CNGOF, saisie=vrai_faux("V Transformation maligne exceptionnelle | Transformation maligne fréquente", "V Nécrobiose surtout pendant la grossesse | Nécrobiose surtout après la ménopause", "V Fièvre modérée possible en nécrobiose | Fièvre élevée avec frissons en nécrobiose")))
C(Carte("tpel-l-fib2", "044-05", "complications", "Nécrobiose aseptique", "multiple", 3,
    "Nécrobiose aseptique d’un fibrome : signes ?",
    ["Douleur pelvienne aiguë", "Fièvre modérée", "Augmentation du volume utérin"],
    ["Myome", "Grossesse"],
    "Signes",
    "Nécrobiose aseptique : douleur pelvienne aiguë, fièvre modérée, utérus augmenté de volume et sensible, surtout pendant la grossesse ou sous traitement ; traitement par antalgiques et AINS hors grossesse.",
    CNGOF, saisie=multiple("+Douleur pelvienne aiguë", "+Fièvre modérée", "+Augmentation du volume utérin", "Métrorragies abondantes avec choc", "Défense généralisée")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tpel-a-ima1", "044-11", "imagerie", "Tuméfaction pelvienne : imagerie", "order", 2,
    "Tuméfaction pelvienne : hiérarchie de l’imagerie ?",
    ["Échographie pelvienne", "IRM pelvienne", "Discussion du traitement"],
    ["Ovaire", "Hiérarchie"],
    "Imagerie",
    "Première intention : échographie pelvienne sus-pubienne et endovaginale. Deuxième intention : IRM pelvienne (masse indéterminée avec score O-RADS IRM, cartographie de fibromes avant traitement).",
    CNGOF, saisie=ordre("Échographie pelvienne", "IRM pelvienne", "Discussion du traitement")))
C(Carte("tpel-a-ima2", "044-11", "imagerie", "O-RADS IRM", "unique", 3,
    "Masse annexielle indéterminée en échographie : examen suivant ?",
    ["IRM pelvienne"],
    ["Score", "Deuxième"],
    "Imagerie",
    "L’IRM pelvienne caractérise une masse annexielle indéterminée (score O-RADS IRM) et cartographie les fibromes avant traitement.",
    CNGOF, saisie=unique("+IRM pelvienne", "Scanner thoraco-abdominal", "TEP-scanner", "Radiographie de l’abdomen")))
C(Carte("tpel-a-kys1", "044-06", "etiologies", "Kystes ovariens", "match", 3,
    "Kyste ovarien et caractéristique : appariez.",
    ["Appariement"],
    ["Ovaire", "Organique"],
    "Étiologies",
    "Kystes fonctionnels : dépendants du cycle, régressent spontanément. Tératome mature : tumeur organique la plus fréquente avant 30 ans. Endométriome : contenu « chocolat ». Tumeurs frontières et malignes : épithéliales ; plus rares : tumeurs des cordons sexuels et germinales.",
    CNGOF, saisie=appariement(("Kyste fonctionnel", "Régresse spontanément"), ("Tératome mature", "Fréquent avant 30 ans"), ("Endométriome", "Contenu chocolat"))))
C(Carte("tpel-a-kys2", "044-06", "etiologies", "Kyste fonctionnel", "truefalse", 3,
    "Kystes ovariens : vrai ou faux ?",
    ["Évaluer"],
    ["Cycle", "Contrôle"],
    "Étiologies",
    "Les kystes fonctionnels (folliculaires, corps jaune) dépendent du cycle et régressent spontanément en quelques cycles. Les kystes organiques persistent : tératome mature, cystadénomes, endométriomes, tumeurs frontières et malignes, tumeurs des cordons sexuels.",
    CNGOF, saisie=vrai_faux("V Kyste fonctionnel dépendant du cycle | Kyste fonctionnel indépendant du cycle", "V Tératome mature fréquent avant 30 ans | Tératome mature rare avant 30 ans", "V Tumeurs frontières organiques | Tumeurs frontières fonctionnelles")))
C(Carte("tpel-a-pro1", "044-15", "sante-publique", "Prolapsus : fréquence", "truefalse", 3,
    "Prolapsus génital : vrai ou faux ?",
    ["Évaluer"],
    ["Âge", "Symptômes"],
    "Épidémiologie",
    "Un prolapsus est retrouvé à l’examen chez 30 à 50 % des femmes, mais il n’est symptomatique que chez 3 à 6 % d’entre elles. La prévalence augmente avec l’âge. Le risque d’être opérée d’un prolapsus au cours de la vie est d’environ 10 à 20 %.",
    PRO, saisie=vrai_faux("V Souvent asymptomatique | Habituellement symptomatique", "V Prévalence croissante avec l’âge | Prévalence décroissante avec l’âge", "V Risque opératoire vie entière 10-20 % | Risque opératoire vie entière 60 %")))
C(Carte("tpel-a-pro2", "044-15", "sante-publique", "Prolapsus à l’examen", "unique", 3,
    "Prolapsus retrouvé à l’examen : fréquence chez les femmes ?",
    ["30 à 50 %"],
    ["Examen", "Asymptomatique"],
    "Épidémiologie",
    "Un prolapsus est retrouvé à l’examen chez 30 à 50 % des femmes, mais n’est symptomatique que chez 3 à 6 %.",
    PRO, saisie=unique("+30 à 50 %", "1 à 2 %", "80 à 90 %", "5 à 10 %")))
C(Carte("tpel-a-pro3", "044-15", "sante-publique", "Prolapsus symptomatique", "unique", 3,
    "Prolapsus symptomatique : proportion des femmes ?",
    ["3 à 6 %"],
    ["Gêne", "Examen"],
    "Épidémiologie",
    "Environ 3 à 6 % des femmes ont un prolapsus symptomatique, alors qu’il est visible à l’examen chez 30 à 50 %.",
    PRO, saisie=unique("+3 à 6 %", "30 à 50 %", "Moins de 0,1 %", "Environ 25 %")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("tpel-c-epi1", "044-03", "sante-publique", "Fibromes et kystes ovariens en chiffres", "truefalse", 3,
    "Fibromes : hormones et terrain, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bénin", "Fréquence"],
    "Épidémiologie",
    "Les fibromes sont les tumeurs bénignes les plus fréquentes de la femme, hormonodépendants, plus fréquents chez les femmes d’origine africaine ; la grande majorité des masses annexielles de la femme non ménopausée sont bénignes.",
    CNGOF, saisie=vrai_faux("V Fibromes hormonodépendants | Fibromes indépendants des hormones", "V Plus fréquents chez les femmes d’origine africaine | Plus rares chez les femmes d’origine africaine", "V Masses annexielles avant ménopause surtout bénignes | Masses annexielles avant ménopause surtout malignes")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("tpel-u2-mas1", "044-01", "etiologies", "Masse pelvienne : utérine ou annexielle", "match", 2,
    "Masse pelvienne : associer chaque constatation à son origine probable.",
    ["Appariement"],
    ["Toucher vaginal", "hCG"],
    "Examen combiné",
    "Les deux étiologies les plus fréquentes de tuméfaction pelvienne sont le fibrome utérin et le kyste ovarien. On élimine d’abord une grossesse par dosage d’hCG devant une masse pelvienne chez une femme en âge de procréer. Une masse solidaire de l’utérus (mouvements transmis au col) évoque un fibrome ; une masse latéro-utérine séparée par un sillon évoque une origine annexielle.",
    CNGOF, saisie=appariement(("Mouvements transmis au col", "Fibrome"), ("Séparée de l’utérus par un sillon", "Kyste ovarien"), ("Utérus gravide", "Grossesse"))))
C(Carte("tpel-u2-fib1", "044-04", "signes", "Symptômes des fibromes", "match", 2,
    "Associer chaque localisation de fibrome à sa manifestation typique.",
    ["Appariement"],
    ["Myome", "Gynécologie"],
    "Localisation",
    "Fibromes le plus souvent asymptomatiques (découverte fortuite). Sous-muqueux : ménorragies, infertilité. Interstitiels : ménorragies, augmentation du volume utérin. Sous-séreux : compression (pollakiurie, constipation), masse. À l’examen : masse dont les mouvements sont transmis au col au toucher vaginal combiné au palper abdominal.",
    CNGOF, saisie=appariement(("Sous-muqueux", "Saignements abondants"), ("Sous-séreux", "Compression vésicale"), ("Interstitiel", "Utérus augmenté"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("tpel-w2-pro1", "044-12", "maladies", "Définition du prolapsus génital", "truefalse", 2,
    "Prolapsus génital, mécanisme et types : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Périnée", "Vagin"],
    "Définition",
    "Prolapsus génital : saillie permanente ou à l’effort d’une ou plusieurs parois vaginales (antérieure : cystocèle ; postérieure : rectocèle, élytrocèle ; apicale : hystérocèle) dans la lumière vaginale, voire au-delà de la vulve, par défaillance des structures de soutènement (fascias, ligaments, muscles releveurs de l’anus). Il s’accentue aux efforts de poussée.",
    CNGOF, saisie=vrai_faux("V Défaillance des structures de soutènement | Tumeur de la paroi vaginale", "V Cystocèle : paroi antérieure | Cystocèle : paroi postérieure", "V Majoré par les efforts de poussée | Majoré par le décubitus")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("tpel-y2-dd1", "044-14", "maladies", "Diagnostics différentiels du prolapsus", "match", 3,
    "Associer chaque situation à son diagnostic différentiel du prolapsus.",
    ["Appariement"],
    ["Vagin", "Périnée"],
    "Différentiel",
    "Diagnostics différentiels : allongement hypertrophique du col (col long sans descente de l’utérus), kyste vaginal, diverticule sous-urétral (masse de la paroi antérieure avec écoulement), prolapsus rectal (extériorisation par l’anus) et hémorroïdes.",
    CNGOF, saisie=appariement(("Col long sans descente utérine", "Allongement hypertrophique du col"), ("Masse sous-urétrale avec écoulement", "Diverticule sous-urétral"), ("Extériorisation par l’anus", "Prolapsus rectal"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("tpel-c3-hcg1", "044-01", "biologie", "Masse pelvienne : hCG", "unique", 1,
    "Masse pelvienne, femme non ménopausée : premier dosage ?",
    ["hCG"],
    ["Pelvis", "Masse"],
    "Dosage",
    "Deux causes les plus fréquentes de tuméfaction pelvienne : fibrome utérin et kyste ovarien. On élimine d’abord une grossesse par dosage d’hCG devant une masse pelvienne chez une femme en âge de procréer ; échographie pelvienne ensuite.",
    CNGOF, saisie=unique("+hCG", "CA 125", "Œstradiol", "Testostérone")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("tpel-d3-tors1", "044-10", "prises-en-charge", "Torsion d’annexe : conduite", "multiple", 2,
    "Torsion d’annexe : conduite à tenir ?",
    ["Dosage de l’hCG", "Cœlioscopie en urgence", "Détorsion conservatrice"],
    ["Ovaire", "Pelvis"],
    "Conduite",
    "Torsion d’annexe : douleur pelvienne brutale avec vomissements chez une femme jeune porteuse d’un kyste ; éliminer une grossesse extra-utérine (hCG) ; échographie : ovaire augmenté de volume, masse annexielle ; cœlioscopie en urgence avec détorsion et conservation de l’ovaire même s’il paraît nécrotique.",
    CNGOF, saisie=multiple("+Dosage de l’hCG", "+Cœlioscopie en urgence", "+Détorsion conservatrice", "Ovariectomie si l’ovaire est noir", "Antibiothérapie seule")))
C(Carte("tpel-d3-prol1", "044-16", "signes", "Prolapsus : signes urinaires", "multiple", 2,
    "Prolapsus génital : signes urinaires possibles ?",
    ["Dysurie", "Manœuvres digitales pour uriner", "Incontinence masquée"],
    ["Prolapsus", "Vessie"],
    "Signes",
    "Prolapsus : sensation de boule vaginale, pesanteur soulagée par le décubitus ; signes urinaires : dysurie avec nécessité de réintégrer le prolapsus pour uriner (manœuvres digitales), car le prolapsus coude l’urètre ; l’incontinence d’effort apparaît après réintégration (masquée) ; examen en position gynécologique, en poussée.",
    CNGOF, saisie=multiple("+Dysurie", "+Manœuvres digitales pour uriner", "+Incontinence masquée", "Hématurie macroscopique", "Ictère")))
C(Carte("tpel-d3-kys1", "044-07", "signes", "Masse annexielle : TV", "unique", 2,
    "Masse latéro-utérine au toucher vaginal : argument annexiel ?",
    ["Mouvements non transmis au col"],
    ["Ovaire", "Examen"],
    "Argument",
    "Kyste ovarien : souvent asymptomatique ; pesanteur, douleurs, troubles urinaires, augmentation du volume abdominal, altération de l’état général si malin ; toucher vaginal : masse latéro-utérine séparée de l’utérus par un sillon, mobile indépendamment de lui (mouvements non transmis au col) ; échographie pelvienne de première intention.",
    CNGOF, saisie=unique("+Mouvements non transmis au col", "Masse solidaire de l’utérus", "Saignement au contact du col", "Masse médiane prenant le col et bombant dans le cul-de-sac postérieur")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("tpel-h3-tor1", "044-10", "prises-en-charge", "Torsion d’annexe : conduite", "truefalse", 2,
    "Ovaire tordu : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ovaire", "Douleur"],
    "Torsion",
    "Torsion d’annexe : douleur pelvienne brutale avec nausées/vomissements chez une femme jeune porteuse d’un kyste ; éliminer une grossesse extra-utérine (β-hCG) ; échographie : ovaire augmenté de volume, masse annexielle ; cœlioscopie en urgence avec détorsion et conservation de l’ovaire même s’il paraît nécrotique.",
    CNGOF, saisie=vrai_faux("V Conserver l’ovaire même s’il paraît nécrotique | Retirer l’ovaire s’il paraît nécrotique", "V Éliminer une grossesse extra-utérine | Grossesse extra-utérine non pertinente", "F Doppler normal élimine la torsion | Doppler normal n’élimine pas la torsion")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("tpel-i3-prol1", "044-16", "signes", "Prolapsus génital : clinique", "multiple", 2,
    "Boule vulvaire : symptômes urinaires et horaires typiques ?",
    ["Pesanteur pelvienne en fin de journée", "Réintégration nécessaire pour uriner", "Incontinence masquée"],
    ["Périnée", "Femme"],
    "Clinique",
    "Prolapsus : pesanteur pelvienne aggravée en fin de journée, soulagée par le décubitus, boule vulvaire ; dysurie avec nécessité de réintégrer le prolapsus pour uriner (le prolapsus coude l’urètre) ; l’incontinence d’effort apparaît après réintégration (incontinence masquée) ; examen en position gynécologique, en poussée, valves pour chaque étage.",
    CNGOF, saisie=multiple("+Pesanteur pelvienne en fin de journée", "+Réintégration nécessaire pour uriner", "+Incontinence masquée", "Douleur pelvienne aiguë fébrile", "Prurit vulvaire")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("tpel-j3-kyst1", "044-07", "signes", "Kyste ovarien : clinique", "truefalse", 2,
    "Kyste de l’ovaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ovaire", "Pelvis"],
    "Kyste",
    "Souvent asymptomatique, découvert à une échographie ; symptômes possibles : pesanteur pelvienne, augmentation du volume abdominal pour les gros kystes, compression ; toucher vaginal : masse latéro-utérine mobile indépendamment de lui ; rechercher ascite et altération de l’état général si malin ; échographie pelvienne de première intention.",
    CNGOF, saisie=vrai_faux("V Souvent découvert à l’échographie | Révélé par une douleur aiguë en règle", "V Masse mobile indépendamment de l’utérus | Masse solidaire de l’utérus", "F Ascite sans valeur d’alerte | Ascite évoquant la malignité")))
C(Carte("tpel-j3-tum1", "044-01", "etiologies", "Tuméfaction pelvienne : causes fréquentes", "truefalse", 2,
    "Tuméfaction pelvienne de la femme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pelvis", "Utérus"],
    "Tuméfaction",
    "Les deux causes les plus fréquentes de tuméfaction pelvienne chez la femme sont le fibrome utérin et le kyste ovarien ; une masse solidaire de l’utérus évoque un fibrome, une masse latéro-utérine séparée par un sillon évoque une origine annexielle ; on élimine d’abord une grossesse par dosage d’hCG chez une femme en âge de procréer, échographie pelvienne ensuite.",
    CNGOF, saisie=vrai_faux("V Fibrome et kyste ovarien : causes principales | Cancer de l’ovaire et sarcome : causes principales", "V hCG d’abord chez une femme en âge de procréer | hCG inutile devant une masse pelvienne", "F Masse séparée de l’utérus par un sillon : fibrome | Masse séparée de l’utérus par un sillon : annexe")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("tpel-n3-tor1", "044-10", "signes", "Torsion d’annexe", "multiple", 2,
    "Torsion d’annexe : éléments évocateurs ?",
    ["Douleur brutale latéralisée", "Vomissements", "Kyste ovarien connu"],
    ["Ovaire", "Urgence"],
    "Torsion",
    "Torsion d’annexe : douleur pelvienne brutale latéralisée avec nausées/vomissements chez une femme jeune porteuse d’un kyste ovarien, parfois douleurs paroxystiques récidivantes ; échographie : ovaire augmenté de volume, masse annexielle, Doppler normal n’éliminant pas le diagnostic ; urgence chirurgicale (cœlioscopie de détorsion) pour conserver l’ovaire.",
    CNGOF, saisie=multiple("+Douleur brutale latéralisée", "+Vomissements", "+Kyste ovarien connu", "Fièvre élevée inaugurale", "Métrorragies abondantes")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("tpel-o3-dop1", "044-10", "imagerie", "Torsion d’annexe : échographie", "truefalse", 2,
    "Torsion d’annexe et échographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ovaire", "Doppler"],
    "Échographie",
    "Torsion d’annexe : échographie pelvienne montrant un ovaire augmenté de volume, œdématié, une masse annexielle, parfois un tourbillon vasculaire ; un Doppler normal n’élimine pas le diagnostic ; si suspicion clinique, cœlioscopie en urgence sans retarder par d’autres examens ; détorsion et conservation de l’ovaire.",
    CNGOF, saisie=vrai_faux("V Doppler normal n’élimine pas | Doppler normal élimine", "V Ovaire augmenté de volume | Ovaire atrophique", "F Scanner indispensable avant chirurgie | Cœlioscopie sans délai")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("tpel-p3-sil1", "044-01", "signes", "Tuméfaction pelvienne : origine", "unique", 2,
    "Masse latéro-utérine séparée de l’utérus par un sillon au toucher vaginal : origine ?",
    ["Annexielle"],
    ["Pelvis", "Toucher vaginal"],
    "Origine",
    "Tuméfaction pelvienne de la femme : les deux étiologies les plus fréquentes sont le fibrome utérin (masse solidaire de l’utérus, aux contours bosselés) et le kyste de l’ovaire (masse latéro-utérine séparée de l’utérus par un sillon, d’origine annexielle) ; échographie pelvienne ensuite ; hCG chez la femme en âge de procréer.",
    CNGOF, saisie=unique("+Annexielle", "Utérine", "Digestive", "Péritonéale")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("tpel-q3-tou1", "044-10", "imagerie", "Torsion d’annexe : signe Doppler", "unique", 2,
    "Torsion d’annexe : signe échographique évocateur ?",
    ["Signe du tourbillon"],
    ["Ovaire", "Échographie"],
    "Signe",
    "Torsion d’annexe : douleur pelvienne brutale avec vomissements chez une femme jeune porteuse d’un kyste, parfois douleurs paroxystiques récidivantes ; masse annexielle à l’échographie, parfois un tourbillon vasculaire (whirlpool sign) ; un Doppler normal n’élimine pas le diagnostic : cœlioscopie en urgence.",
    CNGOF, saisie=unique("+Signe du tourbillon", "Signe du croissant", "Signe de Murphy", "Signe du double contour")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("tpel-ov1-kf", "044-08", "maladies", "Image ovarienne simple de la femme jeune", "unique", 3,
    "Image ovarienne anéchogène uniloculaire de 4 cm, femme jeune asymptomatique : diagnostic probable ?",
    ["Kyste fonctionnel"],
    ["Régression", "Cycle"],
    "Échographie",
    "Kyste fonctionnel de l’ovaire : femme en période d’activité génitale, image uniloculaire anéchogène à paroi fine, sans végétation, de moins de 10 cm ; il régresse spontanément en 2 à 3 cycles : contrôle échographique à 3 mois ; une persistance ou une image atypique évoque un kyste organique (dermoïde, endométriome, cystadénome) à explorer par IRM.",
    CNGOF, saisie=unique("+Kyste fonctionnel", "Kyste dermoïde", "Endométriome", "Cystadénome mucineux")))
C(Carte("tpel-ov1-ss", "044-05", "maladies", "Myome pédiculé", "unique", 3,
    "Myome pédiculé, exposé à la torsion, rarement responsable de ménorragies : type ?",
    ["Fibrome sous-séreux"],
    ["FIGO 6-7", "Compression"],
    "Classification",
    "Myomes (classification FIGO) : sous-muqueux (types 0 à 2), responsables de ménorragies et d’infertilité ; interstitiels (3 à 5) ; sous-séreux (6 et 7), parfois pédiculés, peu hémorragiques mais exposés à la torsion, à la nécrobiose et à la compression des organes voisins.",
    CNGOF, saisie=unique("+Fibrome sous-séreux", "Fibrome sous-muqueux", "Fibrome interstitiel", "Polype endométrial")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-044-01", "044-02", "maladies", "Tuméfaction pelvienne", "unique", 7,
    "Aménorrhée, masse médiane de 14 cm, nausées, 27 ans : que penser d’abord ?",
    ["Grossesse"],
    ["β-hCG", "Échographie"],
    "Diagnostic",
    "Le test est fait avant tout examen irradiant.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Grossesse", "Fibrome géant", "Kyste ovarien", "Tumeur de vessie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-044-02", "044-02", "maladies", "Masse pelvienne", "unique", 7,
    "Masse douloureuse fébrile latéro-utérine sous salpingite : quel diagnostic ?",
    ["Abcès tubo-ovarien"],
    ["Échec antibiotique", "Drainage cœlioscopique"],
    "Repère",
    "Au-delà de 3 à 4 cm : drainer.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Abcès tubo-ovarien", "Kyste fonctionnel", "Fibrome", "Tératome")))
C(Carte("v70-044-03", "044-04", "mecanismes", "Fibromes", "unique", 7,
    "Fibromes : que deviennent-ils après la ménopause ?",
    ["Ils régressent"],
    ["Hormonodépendance", "Croissance tardive suspecte"],
    "Mécanisme",
    "Sarcome à évoquer si augmentation.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Ils régressent", "Ils se cancérisent", "Ils doublent", "Ils migrent")))
C(Carte("v70-044-04", "044-04", "signes", "Fibromes", "unique", 7,
    "Fibrome sous-muqueux : quels types de la classification FIGO ?",
    ["0 à 2"],
    ["Hystéroscopie possible", "Ménorragies, infertilité"],
    "Seuil",
    "0 : entièrement intracavitaire.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+0 à 2", "5 à 7", "8", "3 à 6")))
C(Carte("v70-044-05", "044-07", "signes", "Kystes ovariens", "unique", 7,
    "Kyste ovarien : quelle taille expose le plus à la torsion ?",
    ["5 à 10 cm"],
    ["Dermoïde lourd et mobile", "Douleur brutale"],
    "Seuil",
    "Doppler normal n’exclut pas.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+5 à 10 cm", "< 1 cm", "1 à 2 cm", "> 30 cm")))
C(Carte("v70-044-06", "044-08", "imagerie", "Kystes ovariens", "unique", 7,
    "Kyste de l’ovaire avec calcifications et graisse : quel type ?",
    ["Tératome mature"],
    ["Dermoïde", "Poils, dents"],
    "Imagerie",
    "Torsion : principal risque.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Tératome mature", "Fibrome ovarien", "Kyste fonctionnel", "Endométriome")))
C(Carte("v70-044-07", "044-11", "imagerie", "Kystes de l’ovaire", "unique", 7,
    "Kyste ovarien : quel aspect échographique rassure ?",
    ["Anéchogène, paroi fine"],
    ["Uniloculaire", "< 7 cm"],
    "Imagerie",
    "Contrôle à 3 mois.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Anéchogène, paroi fine", "Végétations vascularisées", "Cloisons épaisses", "Ascite")))
C(Carte("v70-044-08", "044-16", "signes", "Prolapsus", "unique", 7,
    "Prolapsus : quel organe descend dans une rectocèle ?",
    ["Rectum"],
    ["Paroi vaginale postérieure", "Manœuvre digitale"],
    "Anatomie",
    "Cystocèle : paroi antérieure.",
    ("CNGOF-SIFUD-PP · Recommandations pour la prise en charge du prolapsus génital (2021)", "https://www.cngof.fr"), saisie=unique("+Rectum", "Vessie", "Ovaire", "Grêle")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-044-09", "044-05", "signes", "Fibromes", "unique", 7,
    "Fibrome de quel type FIGO donne le plus d’hémorragies ?",
    ["Sous-muqueux"],
    ["Types 0 à 2", "Hystéroscopie"],
    "Sémiologie",
    "Résection endoscopique.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Sous-muqueux", "Sous-séreux", "Pédiculé séreux", "Du ligament large")))
C(Carte("v70-044-10", "044-13", "signes", "Prolapsus", "unique", 7,
    "Prolapsus : quel stade POP-Q quand il dépasse l’hymen de plus de 1 cm ?",
    ["III"],
    ["IV : éversion complète", "Pessaire ou chirurgie"],
    "Sémiologie",
    "II : entre −1 et +1 cm.",
    ("CNGOF-SIFUD-PP · Recommandations pour la prise en charge du prolapsus génital (2021)", "https://www.cngof.fr"), saisie=unique("+III", "A", "IV", "VI")))
C(Carte("v71-044-01", "044-02", "prises-en-charge", "Globe vésical", "unique", 4,
    "Masse sus-pubienne mate après un accouchement : quel geste peut la faire disparaître ?",
    ["Vider la vessie"],
    ["Sondage évacuateur", "Matité convexe"],
    "Geste",
    "Une rétention urinaire imite un fibrome ou un kyste. L’anesthésie péridurale la favorise.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Vider la vessie", "Masser l’abdomen", "Vider le côlon", "Changer de position")))
C(Carte("v71-044-02", "044-02", "etiologies", "Utérus gravide", "unique", 3,
    "Utérus gros et mou, retard de règles : quelle cause de masse pelvienne ?",
    ["Grossesse"],
    ["β-hCG", "Femme en âge de procréer"],
    "Cause",
    "Tout examen irradiant ou geste attend le résultat des β-hCG chez une femme en âge de procréer.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Grossesse", "Fibrome", "Cancer du col", "Adénomyose")))
C(Carte("v71-044-03", "044-10", "imagerie", "Les vaisseaux s’enroulent", "unique", 3,
    "Ovaire gros et douloureux : quel aspect du pédicule est évocateur à l’échographie ?",
    ["Signe du tourbillon"],
    ["Doppler couleur", "Un flux conservé ne rassure pas"],
    "Signe",
    "Un flux conservé n’exclut pas la maladie.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Signe du tourbillon", "Image en cocarde digestive", "Signe du croissant", "Double bulle")))
C(Carte("v71-044-04", "044-10", "maladies", "Tout s’est noué d’un coup", "unique", 1,
    "Vomissements, douleur de fosse iliaque, Doppler de l’ovaire sans flux : quel diagnostic ?",
    ["Torsion d’annexe"],
    ["Cœlioscopie en urgence", "Kyste dermoïde"],
    "Diagnostic",
    "Une cœlioscopie en urgence sauve l’ovaire.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Torsion d’annexe", "Colique néphrétique", "Ovulation douloureuse", "Cystite")))
C(Carte("v71-044-05", "044-12", "signes", "Une boule à la vulve", "unique", 1,
    "Pesanteur, boule gênante en fin de journée après trois enfants : que se passe-t-il ?",
    ["Saillie vaginale des organes pelviens"],
    ["Vessie, utérus ou rectum", "Aggravée debout"],
    "Définition",
    "Vessie, utérus ou rectum peuvent être concernés.",
    ("CNGOF-SIFUD-PP · Recommandations pour la prise en charge du prolapsus génital (2021)", "https://www.cngof.fr"), saisie=unique("+Saillie vaginale des organes pelviens", "Tumeur de la vulve", "Fuite urinaire isolée", "Inversion utérine du post-partum")))
C(Carte("v71-044-06", "044-16", "mecanismes", "La fuite masquée", "unique", 3,
    "Fuites qui apparaissent après la pose d’un pessaire : quel phénomène les cachait ?",
    ["Effet pelote du prolapsus"],
    ["Coudure de l’urètre", "À démasquer avant l’opération"],
    "Phénomène",
    "On fait tousser la patiente après avoir refoulé la descente d’organe.",
    ("CNGOF-SIFUD-PP · Recommandations pour la prise en charge du prolapsus génital (2021)", "https://www.cngof.fr"), saisie=unique("+Effet pelote du prolapsus", "Hypertonie du sphincter", "Résidu post-mictionnel nul", "Vessie de petite capacité")))
C(Carte("v71-044-07", "044-16", "signes", "La cloison arrière cède", "unique", 1,
    "Bombement de la paroi vaginale postérieure : quel organe pousse ?",
    ["Rectum"],
    ["Dyschésie", "Manœuvre digitale pour évacuer"],
    "Organe",
    "La patiente appuie parfois dans le vagin pour aller à la selle.",
    ("CNGOF-SIFUD-PP · Recommandations pour la prise en charge du prolapsus génital (2021)", "https://www.cngof.fr"), saisie=unique("+Rectum", "Vessie", "Utérus", "Urètre")))
C(Carte("v71-044-08", "044-01", "signes", "À côté de l’utérus", "unique", 1,
    "Masse pelvienne qui ne bouge pas avec le col : quelle origine ?",
    ["Annexielle"],
    ["Kyste ou hydrosalpinx", "Sillon de séparation"],
    "Origine",
    "Un fibrome sous-séreux pédiculé peut tromper.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Annexielle", "Utérine", "Vésicale", "Rectale")))
C(Carte("v71-044-09", "044-07", "signes", "Un poids en bas", "unique", 1,
    "Kyste ovarien : quelle gêne chronique ressent la patiente ?",
    ["Une pesanteur pelvienne"],
    ["Masse volumineuse", "Pas de fièvre"],
    "Symptôme",
    "Une douleur brutale ferait craindre une torsion.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Une pesanteur pelvienne", "Une brûlure gastrique", "Une crampe du mollet", "Une raideur lombaire")))
C(Carte("v71-044-10", "044-07", "signes", "Sous les doigts", "unique", 2,
    "Kyste de l’ovaire : que retrouve le toucher vaginal ?",
    ["Une masse mobile indépendamment de l’utérus"],
    ["Latérale", "Sillon de séparation"],
    "Constat",
    "Une masse solidaire de l’utérus évoque un fibrome.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Une masse mobile indépendamment de l’utérus", "Un col violacé", "Une cloison épaissie", "Un cul-de-sac bombant et douloureux")))
C(Carte("v71-044-11", "044-08", "maladies", "Une dent dans l’ovaire", "unique", 7,
    "Quelle tumeur ovarienne contient parfois une dent ou des cheveux ?",
    ["Tératome mature"],
    ["Trois feuillets", "Risque de torsion"],
    "Tumeur",
    "On l’appelle aussi kyste dermoïde.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Tératome mature", "Endométriome", "Fibrome ovarien", "Cystadénome séreux")))
C(Carte("v71-044-12", "044-04", "mecanismes", "Privés d’œstrogènes", "unique", 7,
    "Myome utérin et arrêt des cycles : quelle évolution spontanée ?",
    ["Ils régressent"],
    ["Hormonodépendance", "Calcifications"],
    "Évolution",
    "Une croissance tardive doit faire douter du diagnostic.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+Ils régressent", "Ils se cancérisent", "Ils doublent", "Ils migrent")))
C(Carte("v71-044-13", "044-04", "scores", "Ceux que l’on enlève par le col", "unique", 7,
    "FIGO des myomes : quels numéros désignent un contact intracavitaire ?",
    ["0 à 2"],
    ["Hystéroscopie", "Ménorragies"],
    "Numéros",
    "Le type 2 est surtout enfoui dans le muscle.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+0 à 2", "3 à 4", "5 à 6", "7 à 8")))
C(Carte("v71-044-14", "044-07", "complications", "Un pédicule qui tourne", "unique", 7,
    "Torsion d’annexe : quels diamètres de kyste y exposent le plus ?",
    ["5 à 10 cm"],
    ["Tératome souvent", "Pédicule long"],
    "Diamètres",
    "Très volumineux, il est coincé et tourne moins.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 44 Tuméfaction pelvienne ; RPC tumeurs ovariennes présumées bénignes (2013) et fibromes (2011)", "https://www.cngof.fr"), saisie=unique("+5 à 10 cm", "1 à 2 cm", "2 à 3 cm", "20 à 30 cm")))
