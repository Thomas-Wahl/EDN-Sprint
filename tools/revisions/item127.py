"""Item 127 · Hypertrophie bénigne de la prostate."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CFU = ("Collège français des urologues · Référentiel, item 127 Hypertrophie bénigne de la prostate", "https://www.urofrance.org")
AFU = ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org")

LOT = Lot(items=[127], theme={127: "uro"}, icone={127: "bladder"}, etiquette={127: "HBP"})
C = LOT.cartes.append

C(Carte("hbpr-definition", "127-01", "maladies", "Définition et histoire naturelle", "truefalse", 1,
    "Hypertrophie bénigne de la prostate : vrai ou faux ?",
    ["Hyperplasie de la zone de transition"],
    ["Âge", "Cancer"],
    "Définition",
    "L’HBP est une hyperplasie adénomateuse de la zone de transition (et péri-urétrale) de la prostate, histologiquement présente dès 40 ans et chez la majorité des hommes après 70 ans. Elle n’est cliniquement significative qu’en présence de symptômes du bas appareil urinaire ou de complications. Évolution lente et variable, sans transformation maligne (le cancer naît surtout dans la zone périphérique), mais les deux peuvent coexister.",
    CFU, saisie=vrai_faux("V Elle touche la zone de transition | Elle touche la zone périphérique", "V Sa fréquence augmente avec l’âge | Sa fréquence diminue avec l’âge", "V Elle peut rester asymptomatique | Elle est symptomatique dans la plupart des cas", "F Elle dégénère en cancer | Elle ne dégénère pas en cancer", "F Elle touche surtout l’homme de 30 ans | Elle touche surtout l’homme de plus de 50 ans")))
C(Carte("hbpr-demarche", "127-02", "signes", "Démarche diagnostique", "multi", 1,
    "Démarche diagnostique devant des SBAU évoquant une HBP ?",
    ["IPSS, toucher rectal, BU, résidu, PSA selon contexte"],
    ["Interrogatoire", "Différentiels"],
    "Démarche",
    "Interrogatoire (symptômes de remplissage et de vidange, score IPSS et qualité de vie, calendrier mictionnel, médicaments, antécédents), toucher rectal, examen abdominal (globe) et neurologique, bandelette urinaire, débitmétrie et résidu post-mictionnel, PSA si l’espérance de vie dépasse 10 ans et que le résultat modifie la prise en charge. Éliminer : cancer de la prostate, sténose urétrale, vessie neurologique, infection, tumeur vésicale (hématurie), causes de polyurie.",
    AFU, saisie=multiple("+Score IPSS", "+Toucher rectal", "IRM prostatique d’emblée", "+Mesure du résidu post-mictionnel", "Cystoscopie", "Biopsies prostatiques systématiques")))
C(Carte("hbpr-aigues", "127-03", "complications", "Complications aiguës", "multi", 1,
    "Complications aiguës de l’HBP ?",
    ["Rétention aiguë, infection, hématurie, IRA obstructive"],
    ["Globe", "Sondage"],
    "Complications aiguës",
    "Complications aiguës : rétention aiguë d’urine (globe vésical douloureux, besoin impérieux sans pouvoir uriner ; drainage par sonde urétrale ou cathéter sus-pubien, alpha-bloquant pour faciliter le sevrage de la sonde), infections (prostatite aiguë, orchi-épididymite), hématurie macroscopique (après élimination d’une autre cause), insuffisance rénale aiguë obstructive.",
    CFU, saisie=multiple("+Rétention aiguë d’urine", "+Prostatite aiguë", "Infarctus testiculaire", "+Insuffisance rénale aiguë obstructive", "Cancer de la prostate", "Priapisme")))
C(Carte("hbpr-chroniques", "127-04", "complications", "Complications chroniques", "multi", 3,
    "Complications chroniques de l’HBP ?",
    ["Rétention chronique, lithiase vésicale, insuffisance rénale"],
    ["Rétention", "Vessie de lutte"],
    "Complications chroniques",
    "Complications chroniques : rétention vésicale chronique avec incontinence par regorgement, vessie de lutte (trabéculations), diverticules vésicaux, lithiase vésicale de stase, infections urinaires récidivantes, dilatation bilatérale du haut appareil avec insuffisance rénale chronique obstructive. Elles sont des indications chirurgicales.",
    CFU, saisie=multiple("+Rétention chronique avec regorgement", "Lithiase rénale coralliforme", "+Diverticule vésical", "+Insuffisance rénale chronique obstructive", "Cancer de la vessie induit", "Hypercalcémie")))
C(Carte("hbpr-clinique", "127-05", "signes", "Explorations cliniques", "multi", 1,
    "Toucher rectal typique d’une HBP ?",
    ["Prostate augmentée, souple, régulière, indolore"],
    ["Sillon", "Palpation"],
    "Toucher rectal",
    "Au toucher rectal, la prostate hypertrophique est augmentée de volume, régulière, de consistance souple et élastique, indolore, avec un sillon médian souvent effacé. Une prostate dure, irrégulière ou nodulaire évoque un cancer ; une prostate douloureuse, une prostatite. L’IPSS (0-7 léger, 8-19 modéré, 20-35 sévère) et la question de qualité de vie mesurent la gêne ; le calendrier mictionnel complète l’évaluation.",
    CFU, saisie=multiple("+Prostate augmentée de volume", "Consistance dure et pierreuse", "+Surface régulière", "+Toucher rectal indolore", "Nodule dur pierreux", "Prostate très douloureuse")))
C(Carte("hbpr-premiere", "127-06", "biologie", "Explorations de première intention", "multi", 2,
    "Examens de première intention d’une HBP symptomatique ?",
    ["BU, débitmétrie, résidu, PSA selon contexte"],
    ["Jet", "Vidange"],
    "Première intention",
    "Première intention : bandelette urinaire (± ECBU), débitmétrie (débit maximal < 10-15 mL/s en faveur d’une obstruction), mesure échographique du résidu post-mictionnel, PSA total dans les conditions du dépistage individuel (après information). Créatinine en cas de rétention ou de retentissement suspecté. Sous inhibiteur de la 5-alpha-réductase, le PSA est divisé par deux environ : il faut le multiplier par deux pour l’interpréter.",
    AFU, saisie=multiple("+Bandelette urinaire", "Urétrocystographie", "+Résidu post-mictionnel échographique", "+PSA après information", "IRM prostatique", "Cystoscopie de première intention")))
C(Carte("hbpr-contexte", "127-07", "imagerie", "Explorations selon le contexte", "match", 3,
    "Associez chaque situation à l’examen complémentaire indiqué.",
    ["Hématurie → cystoscopie et uroscanner"],
    ["Urodynamique", "IRM"],
    "Selon contexte",
    "Selon le contexte : échographie réno-vésico-prostatique (volume prostatique avant chirurgie, retentissement sur le haut appareil, lithiase vésicale), créatinine (rétention, dilatation), bilan urodynamique (doute entre obstruction et hypoactivité vésicale, maladie neurologique, avant chirurgie dans certains cas), urétrocystoscopie et uroscanner (hématurie, suspicion de sténose ou de tumeur), IRM prostatique (PSA élevé ou toucher rectal suspect).",
    AFU, saisie=appariement(("Hématurie", "Cystoscopie et uroscanner"), ("PSA élevé", "IRM prostatique"), ("Doute sur une vessie neurologique", "Bilan urodynamique"), ("Préparation chirurgicale", "Échographie du volume prostatique"))))
C(Carte("hbpr-traitement", "127-08", "medicaments", "Principes du traitement", "match", 2,
    "Associez chaque traitement de l’HBP à sa caractéristique.",
    ["Finastéride → réduit le volume prostatique"],
    ["Éjaculation", "Volume"],
    "Traitement",
    "Abstention-surveillance et règles hygiéno-diététiques si symptômes peu gênants. Alpha-1-bloquants (tamsulosine, alfuzosine, silodosine) : effet rapide, hypotension orthostatique, troubles de l’éjaculation. Inhibiteurs de la 5-alpha-réductase (finastéride, dutastéride) : réduction du volume prostatique en 6 mois, baisse du PSA de 50 %, troubles sexuels ; pour les prostates volumineuses. Tadalafil 5 mg, phytothérapie, anticholinergiques si symptômes de remplissage avec résidu faible, associations. Chirurgie (résection transurétrale, énucléation laser, adénomectomie pour les gros volumes) en cas de complication ou d’échec ; effet indésirable fréquent : éjaculation rétrograde.",
    AFU, saisie=appariement(("Tamsulosine", "Effet rapide avec hypotension orthostatique"), ("Finastéride", "Réduction du volume prostatique"), ("Résection transurétrale", "Éjaculation rétrograde fréquente"), ("Adénomectomie voie haute", "Prostate très volumineuse"))))
C(Carte("hbpr-avis", "127-09", "prises-en-charge", "Situations justifiant un avis spécialisé", "multi", 1,
    "Situations justifiant un avis urologique dans l’HBP ?",
    ["Complications, TR suspect, échec du traitement"],
    ["Chirurgie", "PSA"],
    "Avis spécialisé",
    "Avis urologique : complication (rétention aiguë ou chronique, insuffisance rénale, lithiase vésicale, infections récidivantes, hématurie récidivante, diverticule), toucher rectal suspect ou PSA anormal, échec ou intolérance du traitement médical, doute diagnostique (maladie neurologique, résidu important), souhait d’un traitement chirurgical.",
    CFU, saisie=multiple("+Rétention urinaire", "+Toucher rectal suspect", "+Échec du traitement médical", "Nycturie isolée stable", "Symptômes légers bien contrôlés", "Nycturie d’un lever stable")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hbpr-demarche": "hbp-diagnostic"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hbpr-w-cx", "127-03", "complications", "Complications aiguës de l’HBP", "single", 6,
    "HBP, globe vésical douloureux : geste en urgence ?",
    ["Drainage vésical"],
    ["Rétention aiguë", "Sondage", "Cathéter sus-pubien"],
    "Vidange",
    "Rétention aiguë d’urines : drainage vésical en urgence (sonde urétrale ou cathéter sus-pubien), alpha-bloquant avant tentative de retrait. Autres complications aiguës : infection, hématurie.",
    AFU, saisie=unique("+Drainage vésical", "Diurétique", "Antispasmodique", "Résection endoscopique de prostate le jour même")))
C(Carte("hbpr-w-dem", "127-02", "signes", "Démarche diagnostique", "single", 6,
    "SBAU de l’homme : questionnaire pour quantifier les symptômes ?",
    ["IPSS"],
    ["Score", "Qualité de vie", "Sévérité"],
    "Score international",
    "Démarche : interrogatoire avec score IPSS, calendrier mictionnel, toucher rectal, BU, créatinine si suspicion de retentissement, PSA selon le contexte, débitmétrie et résidu.",
    AFU, saisie=unique("+IPSS", "MMSE", "HAD", "Score de Gleason sur biopsie prostatique")))
C(Carte("hbpr-w-expl", "127-05", "signes", "Explorations cliniques", "single", 6,
    "HBP : examen mesurant la qualité du jet urinaire ?",
    ["Débitmétrie"],
    ["Qmax", "Jet faible", "Volume uriné"],
    "Débit",
    "Explorations de l’HBP : débitmétrie (Qmax < 15 mL/s évoque une obstruction), mesure du résidu post-mictionnel par échographie, toucher rectal (prostate augmentée, souple, régulière).",
    CFU, saisie=unique("+Débitmétrie", "Cystoscopie", "Urétrographie", "IRM prostatique multiparamétrique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("hbpr-j-ra1", "127-03", "medicaments", "Sevrage de sonde", "single", 5,
    "Rétention aiguë sur HBP : médicament facilitant l’ablation de la sonde ?",
    ["Alpha-bloquant"],
    ["Col vésical", "Tamsulosine", "Sevrage"],
    "Traitement",
    "Complications aiguës de l’HBP : rétention aiguë (besoin impérieux sans pouvoir uriner, globe), infection (prostatite), hématurie, IRA obstructive ; drainage vésical en urgence (sonde ou cathéter sus-pubien), alpha-bloquant pour faciliter le sevrage de la sonde.",
    AFU, saisie=unique("+Alpha-bloquant", "Anticholinergique", "Morphinique", "Diurétique de l’anse")))
C(Carte("hbpr-j-ra2", "127-03", "methodologie", "Cathéter sus-pubien : CI", "single", 6,
    "Rétention aiguë fébrile sur prostatite : mode de drainage préféré ?",
    ["Cathéter sus-pubien"],
    ["Urètre", "Infection", "Drainage"],
    "Drainage",
    "En cas de prostatite, on préfère le cathéter sus-pubien à la sonde urétrale ; le cathéter est contre-indiqué en cas de troubles de l’hémostase, de vessie non palpable ou de tumeur de vessie.",
    AFU, saisie=unique("+Cathéter sus-pubien", "Sonde urétrale", "Autosondage", "Néphrostomie percutanée bilatérale")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("hbpr-g-dem1", "127-02", "imagerie", "HBP : échographie", "single", 5,
    "SBAU de l’homme : intérêt de l’échographie réno-vésico-prostatique ?",
    ["Résidu post-mictionnel et retentissement"],
    ["Vessie", "Reins"],
    "Indication",
    "Démarche devant des SBAU : interrogatoire (IPSS), toucher rectal, bandelette urinaire, créatininémie si retentissement ; échographie pour le résidu post-mictionnel, le volume prostatique et le retentissement sur le haut appareil ; débitmétrie ; PSA selon le contexte.",
    AFU, saisie=unique("+Résidu post-mictionnel et retentissement", "Diagnostic histologique de cancer de prostate", "Mesure de la pression vésicale", "Recherche de calculs urétéraux")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("hbpr-e-rpm1", "127-05", "imagerie", "Résidu post-mictionnel", "single", 3,
    "HBP : examen mesurant le résidu post-mictionnel ?",
    ["Échographie"],
    ["Vessie", "Rétention", "Volume"],
    "Examen",
    "Explorations de l’HBP : toucher rectal, score IPSS et question de qualité de vie (gêne), débitmétrie, mesure du résidu post-mictionnel par échographie ; calendrier mictionnel.",
    AFU, saisie=unique("+Échographie", "Débitmétrie", "Cystoscopie", "Urétrographie")))
C(Carte("hbpr-e-ipss1", "127-05", "scores", "IPSS", "single", 3,
    "HBP : score évaluant la gêne des symptômes urinaires ?",
    ["IPSS"],
    ["Questionnaire", "Qualité de vie", "Symptômes"],
    "Score",
    "Le score IPSS (0-35) et la question de qualité de vie mesurent la gêne liée aux symptômes du bas appareil urinaire.",
    AFU, saisie=unique("+IPSS", "MMSE", "Gleason", "Glasgow")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("hbp-m-avis1", "127-09", "prises-en-charge", "HBP : avis urologique", "multiple", 5,
    "HBP : situations imposant un avis urologique ?",
    ["Rétention urinaire", "Insuffisance rénale", "Lithiase vésicale", "Infections récidivantes"],
    ["Complication", "Chirurgie"],
    "Indications",
    "Avis urologique si complication (rétention, insuffisance rénale obstructive, lithiase vésicale, infections ou hématurie récidivantes), échec du traitement médical, toucher rectal suspect ou PSA anormal, ou souhait d’un traitement chirurgical.",
    AFU, saisie=multiple("+Rétention urinaire", "+Insuffisance rénale", "+Lithiase vésicale", "+Infections récidivantes", "Pollakiurie nocturne isolée", "Prostate de 30 mL")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("hbpr-r-def1", "127-01", "maladies", "HBP : définition et histoire", "truefalse", 4,
    "HBP, histoire naturelle : vrai ou faux ?",
    ["Évaluer"],
    ["Zone de transition", "Histologie"],
    "Définition",
    "Hyperplasie de la zone de transition et péri-urétrale, histologiquement présente dès 40 ans et chez la majorité des hommes après 70 ans ; cliniquement significative seulement en présence de symptômes du bas appareil urinaire ; évolution lente, sans transformation maligne.",
    AFU, saisie=vrai_faux("V Zone de transition | Zone périphérique", "V Pas de transformation maligne | Transformation maligne fréquente", "V Significative seulement si symptômes | Significative dès qu’elle est histologique")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("hbpr-l-exa1", "127-06", "biologie", "PSA sous inhibiteur de 5-alpha-réductase", "unique", 3,
    "PSA sous finastéride : interprétation ?",
    ["Multiplier par deux"],
    ["Prostate", "Dépistage"],
    "Correction",
    "Sous inhibiteur de la 5-alpha-réductase (finastéride, dutastéride), le PSA baisse d’environ 50 % après 6 mois : il faut le multiplier par deux pour l’interpréter.",
    AFU, saisie=unique("+Multiplier par deux", "Diviser par deux", "Interpréter sans correction", "Ajouter 4 ng/mL")))
C(Carte("hbpr-l-exa2", "127-06", "imagerie", "Bilan initial d’une HBP", "multiple", 3,
    "Hypertrophie bénigne de prostate : examens de première intention ?",
    ["Débitmétrie", "Résidu post-mictionnel", "ECBU"],
    ["Prostate", "Obstruction"],
    "Bilan",
    "Première intention : examen clinique avec toucher rectal, catalogue mictionnel, ECBU (bandelette), débitmétrie (débit maximal < 10-15 mL/s en faveur d’une obstruction), échographie avec résidu post-mictionnel, PSA total dans les conditions du dépistage individuel. Créatinine en cas de rétention.",
    CFU, saisie=multiple("+Débitmétrie", "+Résidu post-mictionnel", "+ECBU", "Cystoscopie d’emblée", "IRM prostatique d’emblée")))
C(Carte("hbpr-l-trt1", "127-08", "medicaments", "Traitements de l’HBP", "match", 3,
    "Traitement et caractéristique : appariez.",
    ["Appariement"],
    ["Prostate", "Urologie"],
    "Traitements",
    "Abstention-surveillance avec règles hygiéno-diététiques si symptômes peu gênants. Alpha-1-bloquants : action rapide, hypotension orthostatique, éjaculation rétrograde. Inhibiteurs de la 5-alpha-réductase : réduction du volume prostatique, baisse du PSA de 50 %, effet en plusieurs mois. Anticholinergiques si symptômes de remplissage avec résidu faible.",
    AFU, saisie=appariement(("Alpha-1-bloquant", "Action rapide, hypotension orthostatique"), ("Inhibiteur de 5-alpha-réductase", "PSA abaissé de moitié"), ("Anticholinergique", "Remplissage, résidu faible"), ("Abstention-surveillance", "Symptômes peu gênants"))))
C(Carte("hbpr-l-cpl1", "127-04", "complications", "Complications chroniques de l’HBP", "multiple", 3,
    "HBP : complications chroniques imposant la chirurgie ?",
    ["Insuffisance rénale obstructive", "Infections urinaires récidivantes", "Lithiase vésicale"],
    ["Prostate", "Obstruction"],
    "Complications",
    "Complications chroniques : vessie de lutte (trabéculations, diverticules), rétention chronique, dilatation bilatérale du haut appareil avec insuffisance rénale chronique obstructive, infections urinaires récidivantes, lithiase vésicale, hématurie récidivante. Elles sont des indications chirurgicales.",
    AFU, saisie=multiple("+Insuffisance rénale obstructive", "+Infections urinaires récidivantes", "+Lithiase vésicale", "Pollakiurie nocturne isolée", "PSA à 3 ng/mL")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("hbpr-a-exp1", "127-07", "imagerie", "HBP : examens selon le contexte", "match", 3,
    "Contexte et examen : appariez.",
    ["Appariement"],
    ["Prostate", "Urologie"],
    "Explorations",
    "Échographie réno-vésico-prostatique : retentissement sur le haut appareil, lithiase vésicale, résidu. Toucher rectal suspect ou PSA élevé : IRM prostatique puis biopsies. Débitmétrie et bilan urodynamique : hypoactivité vésicale suspectée, avant chirurgie. Urétrocystographie ou fibroscopie : suspicion de sténose urétrale.",
    AFU, saisie=appariement(("Toucher rectal suspect", "IRM prostatique"), ("Suspicion de sténose urétrale", "Urétrocystographie"), ("Hypoactivité vésicale suspectée", "Bilan urodynamique"), ("Retentissement sur le haut appareil", "Échographie rénale"))))
C(Carte("hbpr-a-exp2", "127-07", "imagerie", "Échographie dans l’HBP", "multiple", 3,
    "HBP : apports de l’échographie réno-vésico-prostatique ?",
    ["Dilatation du haut appareil", "Lithiase vésicale", "Résidu post-mictionnel"],
    ["Prostate", "Vessie"],
    "Imagerie",
    "L’échographie recherche une dilatation des cavités rénales, une lithiase vésicale, un diverticule, mesure le volume prostatique et le résidu post-mictionnel.",
    AFU, saisie=multiple("+Dilatation du haut appareil", "+Lithiase vésicale", "+Résidu post-mictionnel", "Score de Gleason", "Métastases osseuses")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("hbpr-q2-rau1", "127-03", "complications", "Complications aiguës de l’HBP", "multiple", 3,
    "Complications aiguës d’une hypertrophie bénigne de la prostate ?",
    ["Rétention aiguë d’urine", "Prostatite aiguë", "Hématurie", "Orchi-épididymite"],
    ["Prostate", "Urgence"],
    "Complications",
    "Rétention aiguë d’urine (besoin impérieux sans pouvoir uriner) : drainage par sonde urétrale ou cathéter sus-pubien (contre-indiqué en cas de troubles de l’hémostase). Infections (prostatite, orchi-épididymite), hématurie après élimination d’une autre cause, insuffisance rénale obstructive.",
    AFU, saisie=multiple("+Rétention aiguë d’urine", "+Prostatite aiguë", "+Hématurie", "+Orchi-épididymite", "Cancer de la prostate induit", "Torsion du cordon")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("hbpr-s2-exp1", "127-05", "signes", "HBP : explorations cliniques", "truefalse", 3,
    "Explorations cliniques de l’HBP : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prostate", "Mictions"],
    "Évaluation",
    "Le score IPSS (0-7 léger, 8-19 modéré, 20-35 sévère) et la question de qualité de vie mesurent la gêne liée aux symptômes du bas appareil urinaire ; le calendrier mictionnel complète l’évaluation. Toucher rectal : prostate augmentée, souple, régulière, avec un sillon médian souvent effacé ; un nodule dur évoque un cancer. Débitmétrie : Qmax < 15 mL/s évoque une obstruction.",
    AFU, saisie=vrai_faux("V IPSS 0-7 : léger | IPSS 0-7 : sévère", "V Qmax < 15 mL/s : obstruction | Qmax < 15 mL/s : normal", "V Nodule dur : cancer à évoquer | Nodule dur : HBP typique")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("hbpr-b3-psa1", "127-02", "biologie", "HBP : PSA", "unique", 2,
    "SBAU évoquant une HBP : condition pour doser le PSA ?",
    ["Espérance de vie > 10 ans"],
    ["Prostate", "Urines"],
    "PSA",
    "Démarche : IPSS (symptômes de remplissage et de vidange), toucher rectal, examen abdominal, BU, échographie réno-vésico-prostatique avec résidu post-mictionnel, créatinine si suspicion de retentissement sur le haut appareil ; PSA si l’espérance de vie dépasse 10 ans et que le résultat modifie la prise en charge.",
    AFU, saisie=unique("+Espérance de vie > 10 ans", "Âge < 50 ans", "Prostate > 80 mL", "Antécédent de lithiase urinaire récidivante")))
C(Carte("hbpr-b3-cat1", "127-03", "prises-en-charge", "Rétention aiguë : choix du drainage", "truefalse", 2,
    "Rétention aiguë d’urine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Prostate"],
    "Drainage",
    "Complications aiguës de l’HBP : rétention aiguë (besoin impérieux sans pouvoir uriner, globe), infection, hématurie après élimination d’une autre cause, insuffisance rénale obstructive. Drainage par sonde urétrale ou cathéter sus-pubien (préféré si prostatite) ; le cathéter est contre-indiqué en cas de troubles de l’hémostase ; alpha-bloquant pour faciliter l’ablation.",
    AFU, saisie=vrai_faux("V Cathéter sus-pubien si prostatite | Sonde urétrale si prostatite", "V Cathéter contre-indiqué si trouble de l’hémostase | Cathéter préféré sous anticoagulant", "V Alpha-bloquant avant ablation de sonde | Anticholinergique avant ablation")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hbpr-d3-zone1", "127-01", "mecanismes", "HBP : zone prostatique", "unique", 1,
    "HBP : zone prostatique concernée ?",
    ["Zone de transition"],
    ["Prostate", "Homme âgé"],
    "Zone",
    "L’hypertrophie bénigne de la prostate est une hyperplasie adénomateuse de la zone de transition et péri-urétrale, histologiquement présente dès 40 ans, concernant la majorité des hommes après 70 ans, cliniquement significative seulement en présence de SBAU ; le cancer naît surtout dans la zone périphérique.",
    CFU, saisie=unique("+Zone de transition", "Zone périphérique accessible au toucher rectal", "Zone centrale", "Stroma fibromusculaire antérieur")))
C(Carte("hbpr-d3-hist1", "127-01", "complications", "HBP : complications évolutives", "multiple", 2,
    "HBP : complications évolutives ?",
    ["Rétention aiguë d’urine", "Lithiase vésicale", "Insuffisance rénale obstructive"],
    ["Prostate", "Évolution"],
    "Complications",
    "Histoire naturelle de l’HBP : évolution lente, symptômes variables non corrélés au volume ; complications : rétention aiguë d’urine, rétention chronique avec insuffisance rénale obstructive, infections urinaires, lithiase vésicale, hématurie, diverticules vésicaux ; l’HBP n’évolue pas vers le cancer, mais les deux peuvent coexister.",
    AFU, saisie=multiple("+Rétention aiguë d’urine", "+Lithiase vésicale", "+Insuffisance rénale obstructive", "Transformation en adénocarcinome", "Ostéoporose")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 38) ---
C(Carte("hbpr-f3-cat1", "127-02", "biologie", "SBAU : calendrier mictionnel", "unique", 2,
    "SBAU avec nycturie : outil quantifiant fréquences et volumes ?",
    ["Calendrier mictionnel"],
    ["Prostate", "Miction"],
    "Outil",
    "Démarche devant des SBAU évoquant une HBP : interrogatoire et score IPSS, calendrier mictionnel (fréquences, volumes, polyurie nocturne), toucher rectal, BU (± ECBU), créatinine si rétention, PSA si espérance de vie > 10 ans, échographie avec résidu post-mictionnel, débitmétrie ; cystoscopie et bilan urodynamique selon le contexte.",
    AFU, saisie=unique("+Calendrier mictionnel", "Score IPSS isolé", "Débitmétrie isolée", "Cystoscopie sous anesthésie générale")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("hbpr-j3-avis1", "127-09", "prises-en-charge", "HBP : avis urologique", "multiple", 2,
    "Hypertrophie bénigne de prostate : situations justifiant un avis urologique ?",
    ["Toucher rectal suspect", "Intolérance du traitement médical", "Diverticule vésical"],
    ["Prostate", "Miction"],
    "Avis",
    "Avis urologique : toucher rectal suspect, PSA élevé, doute diagnostique, maladie neurologique, rétention chronique ou résidu important, complications (lithiase ou diverticule vésical, insuffisance rénale, hématurie), intolérance ou échec du traitement médical, souhait d’un traitement chirurgical.",
    AFU, saisie=multiple("+Toucher rectal suspect", "+Intolérance du traitement médical", "+Diverticule vésical", "Pollakiurie nocturne isolée bien tolérée", "PSA normal stable")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("hbpr-l3-dem1", "127-02", "biologie", "HBP : démarche", "multiple", 2,
    "SBAU évoquant une HBP : examens de la démarche initiale ?",
    ["Toucher rectal", "Bandelette urinaire", "Débitmétrie selon le contexte"],
    ["Prostate", "Miction"],
    "Démarche",
    "Démarche devant des SBAU évoquant une HBP : interrogatoire (symptômes de remplissage et de vidange, IPSS), examen abdominal et toucher rectal, bandelette urinaire ou ECBU, PSA si l’espérance de vie dépasse 10 ans et que le résultat modifie la prise en charge, créatinine si suspicion de retentissement sur le haut appareil, échographie réno-vésico-prostatique avec résidu post-mictionnel ; débitmétrie, bilan urodynamique selon le contexte.",
    AFU, saisie=multiple("+Toucher rectal", "+Bandelette urinaire", "+Débitmétrie selon le contexte", "Cystoscopie de première intention", "Urétrographie")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("hbpr-o3-dem1", "127-02", "biologie", "HBP : démarche diagnostique", "multiple", 2,
    "Symptômes du bas appareil évoquant une HBP : bilan recommandé ?",
    ["Score IPSS", "Toucher rectal", "Bandelette urinaire", "Résidu post-mictionnel"],
    ["Prostate", "Miction"],
    "Démarche",
    "Démarche devant des SBAU évoquant une HBP : interrogatoire (symptômes de remplissage et de vidange, score IPSS, calendrier mictionnel), examen abdominal et toucher rectal, bandelette urinaire ou ECBU, PSA si l’espérance de vie dépasse 10 ans et que le résultat modifie la prise en charge, échographie réno-vésico-prostatique avec résidu post-mictionnel, débitmétrie ; créatinine si suspicion de retentissement sur le haut appareil ; bilan urodynamique selon le contexte.",
    AFU, saisie=multiple("+Score IPSS", "+Toucher rectal", "+Bandelette urinaire", "+Résidu post-mictionnel", "Cystoscopie d’emblée", "Biopsie prostatique systématique")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("hbpr-q3-cre1", "127-02", "biologie", "HBP : créatininémie", "unique", 2,
    "Symptômes urinaires évoquant une HBP : quand doser la créatininémie ?",
    ["Si retentissement rénal suspecté"],
    ["Prostate", "Rein"],
    "Créatinine",
    "Démarche devant des SBAU évoquant une HBP : interrogatoire et score IPSS, catalogue mictionnel, toucher rectal, bandelette urinaire ; PSA si le résultat modifie la prise en charge ; débitmétrie et résidu post-mictionnel ; créatinine et échographie rénale si suspicion de retentissement sur le haut appareil ; bilan urodynamique selon le contexte.",
    AFU, saisie=unique("+Si retentissement rénal suspecté", "Dès le premier symptôme urinaire", "En cas d’hématurie macroscopique", "Seulement avant une chirurgie prostatique")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("hbpr-r3-echo1", "127-02", "imagerie", "HBP : imagerie", "unique", 2,
    "SBAU évoquant une HBP : examen d’imagerie de première intention ?",
    ["Échographie réno-vésico-prostatique"],
    ["Prostate", "Vessie"],
    "Imagerie",
    "Démarche devant des SBAU évoquant une HBP : interrogatoire, score IPSS, toucher rectal, bandelette urinaire, PSA si le résultat modifie la prise en charge, catalogue mictionnel ; échographie réno-vésico-prostatique avec résidu post-mictionnel (rénale si suspicion de retentissement sur le haut appareil) ; débitmétrie et bilan urodynamique selon le contexte.",
    AFU, saisie=unique("+Échographie réno-vésico-prostatique", "IRM prostatique", "Scanner abdomino-pelvien injecté d’emblée", "Urographie intraveineuse")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-127-01", "127-03", "signes", "HBP", "unique", 7,
    "Rétention aiguë d’urine : quel signe à la palpation ?",
    ["Matité hypogastrique convexe"],
    ["Envie douloureuse d’uriner", "Volume > 400 mL"],
    "Sémiologie",
    "Bladder scan.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Matité hypogastrique convexe", "Tympanisme", "Contracture", "Masse épigastrique")))
C(Carte("v70-127-02", "127-05", "signes", "HBP", "unique", 7,
    "Troubles urinaires de l’homme : quels symptômes traduisent le remplissage ?",
    ["Pollakiurie, urgenturie"],
    ["Nycturie", "Hyperactivité vésicale"],
    "Sémiologie",
    "Vidange : dysurie, jet faible.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Pollakiurie, urgenturie", "Jet faible, dysurie", "Gouttes retardataires", "Miction en plusieurs temps")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-127-03", "127-01", "mecanismes", "HBP", "unique", 7,
    "HBP : quelle enzyme convertit la testostérone dans la prostate ?",
    ["5-alpha-réductase"],
    ["Finastéride", "PSA divisé par deux"],
    "Seuil",
    "Volume réduit de 20 à 30 %.",
    ("Collège français des urologues · Référentiel, item 127 Hypertrophie bénigne de la prostate", "https://www.urofrance.org"), saisie=unique("+5-alpha-réductase", "Aromatase", "Cyclo-oxygénase", "Phospholipase")))
C(Carte("v70-127-04", "127-06", "signes", "Hypertrophie bénigne de prostate", "unique", 7,
    "Débitmétrie : quel débit maximal évoque un obstacle ?",
    ["< 10 mL/s"],
    ["Volume uriné > 150 mL", "Courbe aplatie"],
    "Seuil",
    "Normal : > 15.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+< 10 mL/s", "< 30 mL/s", "< 60 mL/s", "< 1 mL/s")))
C(Carte("v70-127-05", "127-08", "medicaments", "Hypertrophie bénigne de prostate", "unique", 7,
    "Résection de prostate : quel effet sexuel durable prévenir ?",
    ["Éjaculation rétrograde"],
    ["≈ 70 %", "Urines troubles après le rapport"],
    "Traitement",
    "TURP syndrome : hyponatrémie.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Éjaculation rétrograde", "Priapisme", "Stérilité hormonale", "Perte du désir")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-127-06", "127-04", "complications", "Hypertrophie bénigne de prostate", "unique", 7,
    "Obstacle prostatique ancien : quel aspect de la vessie en échographie ?",
    ["Paroi épaissie, trabéculée"],
    ["Vessie de lutte", "Diverticules"],
    "Complication",
    "Résidu > 100 mL.",
    ("Collège français des urologues · Référentiel, item 127 Hypertrophie bénigne de la prostate", "https://www.urofrance.org"), saisie=unique("+Paroi épaissie, trabéculée", "Paroi fine", "Calcifications diffuses", "Aspect normal")))
C(Carte("v71-127-01", "127-07", "seuils", "Résidu post-mictionnel", "unique", 7,
    "Hypertrophie bénigne de la prostate : à partir de quel volume le résidu post-mictionnel est-il significatif ?",
    ["100 mL"],
    ["Échographie vésicale", "Risque d’infection"],
    "Volume",
    "Un résidu supérieur à 100 mL traduit une vidange incomplète. Une rétention chronique dépasse souvent 300 mL.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+100 mL", "10 mL", "30 mL", "500 mL")))
C(Carte("v71-127-02", "127-08", "complications", "Résection au glycocolle", "unique", 8,
    "Résection transurétrale de prostate au glycocolle : quel trouble ionique redouter ?",
    ["Hyponatrémie"],
    ["Résorption du liquide d’irrigation", "Confusion et troubles visuels"],
    "Trouble",
    "Le liquide hypotonique passe dans les sinus veineux : confusion, nausées, convulsions. L’irrigation au sérum salé (bipolaire) évite ce risque.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Hyponatrémie", "Hyperkaliémie", "Hypercalcémie", "Hypophosphatémie")))
C(Carte("v71-127-03", "127-06", "biologie", "PSA et inhibiteur", "unique", 7,
    "Pourquoi double-t-on le PSA d’un homme sous finastéride ?",
    ["PSA divisé par deux"],
    ["Après six mois", "Dutastéride aussi"],
    "Raison",
    "Une remontée sous traitement est suspecte même si le chiffre reste bas.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+PSA divisé par deux", "PSA augmenté", "Prostate absente", "Dosage impossible")))
C(Carte("v71-127-04", "127-06", "seuils", "Jet mesuré", "unique", 5,
    "Quel débit urinaire maximal est normal chez l’homme ?",
    ["Plus de 15 mL/s"],
    ["Courbe en cloche", "Volume de 150 mL"],
    "Débit",
    "Sous 10 mL/s, un obstacle est probable.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Plus de 15 mL/s", "Moins de 5 mL/s", "Plus de 60 mL/s", "Moins de 1 mL/s")))
C(Carte("v71-127-05", "127-01", "medicaments", "Cible du finastéride", "unique", 5,
    "Quelle enzyme bloque le finastéride ?",
    ["5-alpha-réductase"],
    ["Réduit le volume prostatique", "PSA divisé par deux"],
    "Enzyme",
    "La dihydrotestostérone n’est plus produite dans la prostate.",
    ("Collège français des urologues · Référentiel, item 127 Hypertrophie bénigne de la prostate", "https://www.urofrance.org"), saisie=unique("+5-alpha-réductase", "Aromatase", "17-alpha-hydroxylase", "Phosphodiestérase 5")))
C(Carte("v71-127-06", "127-06", "biologie", "Un chiffre à corriger", "unique", 4,
    "Homme traité par inhibiteur de la 5-alpha-réductase : comment lire son PSA ?",
    ["Multiplier par deux"],
    ["Après six mois", "Toute hausse est suspecte"],
    "Lecture",
    "Le dutastéride impose la même règle.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Multiplier par deux", "Diviser par deux", "Ajouter 4 ng/mL", "Lire sans correction")))
C(Carte("v71-127-07", "127-06", "seuils", "Un jet qui traîne", "unique", 4,
    "Prostate gênante : au-dessous de quel débit urinaire parle-t-on d’obstruction ?",
    ["< 10 mL/s"],
    ["Volume uriné d’au moins 150 mL", "Courbe aplatie"],
    "Débit",
    "Une vessie faible donne le même résultat.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+< 10 mL/s", "< 25 mL/s", "< 40 mL/s", "< 60 mL/s")))
C(Carte("v71-127-08", "127-06", "mecanismes", "Le comprimé qui masque", "unique", 4,
    "Quel effet un traitement par finastéride a-t-il sur le marqueur sanguin prostatique ?",
    ["PSA divisé par deux"],
    ["En six à douze mois", "Volume prostatique réduit aussi"],
    "Effet",
    "L’alfa-bloquant ne modifie pas le dosage.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+PSA divisé par deux", "PSA multiplié par trois", "PSA inchangé", "PSA indétectable")))
C(Carte("v71-127-09", "127-06", "seuils", "Un bon jet", "unique", 4,
    "Débitmétrie masculine : au-dessus de quelle valeur l’écoulement est-il satisfaisant ?",
    ["Plus de 15 mL/s"],
    ["Courbe en cloche", "Zone douteuse au-dessus de 10"],
    "Débit",
    "L’âge abaisse un peu cette valeur.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Plus de 15 mL/s", "Plus de 2 mL/s", "Plus de 5 mL/s", "Plus de 50 mL/s")))
C(Carte("v71-127-10", "127-08", "complications", "L’orgasme sec", "unique", 1,
    "Après une résection endoscopique de prostate, le sperme part dans la vessie : quel nom ?",
    ["Éjaculation rétrograde"],
    ["Col vésical ouvert", "Fertilité diminuée"],
    "Complication",
    "Il faut en prévenir le patient avant l’opération.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Éjaculation rétrograde", "Impuissance d’origine nerveuse", "Azoospermie", "Priapisme")))
C(Carte("v71-127-11", "127-08", "biologie", "Trop de liquide absorbé", "unique", 2,
    "Quel trouble ionique définit le TURP syndrome ?",
    ["Hyponatrémie"],
    ["Résorption du liquide", "Bradycardie"],
    "Trouble",
    "Le sérum physiologique en bipolaire évite ce risque.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Hyponatrémie", "Hyperkaliémie par hémolyse", "Hypercalcémie", "Hypophosphatémie")))
C(Carte("v71-127-12", "127-05", "imagerie", "Uriner dans un entonnoir", "unique", 1,
    "Hypertrophie bénigne : quel examen trace la courbe du volume uriné par seconde ?",
    ["Débitmétrie"],
    ["Qmax inférieur à 15 mL/s", "Au moins 150 mL urinés"],
    "Examen",
    "Il faut uriner au moins 150 mL.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Débitmétrie", "Cystoscopie", "Cystographie", "Scintigraphie rénale")))
C(Carte("v71-127-13", "127-05", "imagerie", "Ce qui reste au fond", "unique", 1,
    "Après la miction, combien reste-t-il dans la vessie d’un prostatique ? Par quel examen le savoir ?",
    ["Échographie"],
    ["Seuil souvent retenu : 100 à 150 mL", "Paroi et prostate vues aussi"],
    "Examen",
    "La paroi vésicale et la prostate sont vues aussi.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Échographie", "Radiographie simple", "Urétroscopie", "Scanner injecté")))
C(Carte("v71-127-14", "127-05", "scores", "Sept questions et un sourire", "unique", 1,
    "Symptômes du bas appareil d’un homme : quel autoquestionnaire de 0 à 35 remplir ?",
    ["IPSS"],
    ["Sept items", "Question de qualité de vie en plus"],
    "Score",
    "Une huitième question porte sur la qualité de vie.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+IPSS", "IIEF-5", "MMSE", "Gleason")))
C(Carte("v71-127-15", "127-05", "signes", "Quand la vessie ne sait pas attendre", "unique", 2,
    "Homme qui court aux toilettes vingt fois par jour, bon jet : quels symptômes ?",
    ["Pollakiurie, urgenturie"],
    ["Phase de stockage", "Hyperactivité du détrusor"],
    "Symptômes",
    "Une hyperactivité du détrusor peut les expliquer.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Pollakiurie, urgenturie", "Dysurie, jet faible", "Gouttes retardataires, attente", "Rétention, globe")))
C(Carte("v71-127-16", "127-03", "signes", "Un dôme mat", "unique", 2,
    "Percuter l’abdomen d’un homme qui n’urine plus : quel résultat au-dessus du pubis ?",
    ["Matité hypogastrique convexe"],
    ["Envie d’uriner à la pression", "Limite supérieure bombée"],
    "Signe",
    "La pression réveille l’envie d’uriner.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Matité hypogastrique convexe", "Tympanisme diffus", "Matité des flancs", "Sonorité pubienne")))
C(Carte("v71-127-17", "127-03", "prises-en-charge", "Vider la vessie d’abord", "unique", 1,
    "Prostate volumineuse, bas-ventre tendu, plus une goutte depuis la nuit : quel geste ?",
    ["Drainage vésical"],
    ["Sonde ou cathéter sus-pubien", "Clamper n’est pas nécessaire"],
    "Geste",
    "On pose une sonde ou un cathéter sus-pubien.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Drainage vésical", "Alphabloquant et retour", "Résection immédiate", "Biopsie prostatique")))
C(Carte("v71-127-18", "127-07", "imagerie", "Ce qui reste après", "unique", 2,
    "HBP : quel volume l’échographie mesure-t-elle quand le patient revient des toilettes ?",
    ["Le résidu post-mictionnel"],
    ["Rétention chronique", "Vessie"],
    "Mesure",
    "Elle cherche aussi une lithiase et une dilatation du haut appareil.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Le résidu post-mictionnel", "Le volume testiculaire", "Le débit rénal", "Le volume d’ascite")))
C(Carte("v71-127-19", "127-07", "imagerie", "Les reins au-dessus de la prostate", "unique", 2,
    "HBP et créatinine en hausse : que chercher à l’échographie ?",
    ["Une dilatation du haut appareil"],
    ["Obstacle chronique", "Drainage"],
    "Lésion",
    "Une lithiase vésicale signe aussi le retentissement.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Une dilatation du haut appareil", "Une sténose de l’artère rénale", "Un kyste de l’ovaire", "Une hydrocèle")))
C(Carte("v71-127-20", "127-07", "imagerie", "Le jet se bifurque", "unique", 3,
    "Suspicion de sténose de l’urètre : quelle imagerie avec contraste ?",
    ["Une urétrocystographie"],
    ["Opacification rétrograde", "Antécédent de sondage"],
    "Imagerie",
    "La débitmétrie montre une courbe en plateau.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Une urétrocystographie", "Une urographie intraveineuse", "Une cholangiographie", "Une hystérographie")))
C(Carte("v71-127-21", "127-07", "imagerie", "La vessie paresseuse", "unique", 3,
    "Diabétique, vidange incomplète, petite prostate : quel examen fonctionnel ?",
    ["Un bilan urodynamique"],
    ["Pression détrusorienne", "Débit"],
    "Examen",
    "Il distingue l’hypoactivité vésicale de l’obstruction.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Un bilan urodynamique", "Un test de Whitaker", "Un uroscanner", "Un PSA libre")))
C(Carte("v71-127-22", "127-01", "complications", "Des pierres dans la réserve", "unique", 2,
    "HBP : quelle complication évolutive se voit à l’échographie comme un calcul ?",
    ["Une lithiase vésicale"],
    ["Stase", "Mictions interrompues"],
    "Complication",
    "C’est une indication opératoire.",
    ("Collège français des urologues · Référentiel, item 127 Hypertrophie bénigne de la prostate", "https://www.urofrance.org"), saisie=unique("+Une lithiase vésicale", "Une varicocèle", "Une hydrocèle", "Un kyste rénal")))
C(Carte("v71-127-23", "127-09", "complications", "Quand la prostate gagne", "unique", 5,
    "HBP : quelles complications font discuter la chirurgie ?",
    ["Rétention, lithiase vésicale, infections récidivantes"],
    ["Échec des alphabloquants", "Rein à protéger"],
    "Complications",
    "L’insuffisance rénale obstructive en est une autre.",
    ("AFU · Recommandations du CTMH sur la prise en charge de l’HBP (2023)", "https://www.urofrance.org"), saisie=unique("+Rétention, lithiase vésicale, infections récidivantes", "Pollakiurie, nycturie, urgenturie", "Jet faible, dysurie, gouttes retardataires", "Âge, volume, PSA stable")))
