"""Item 266 · Polykystose rénale."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUEN = ("CUEN · Référentiel de néphrologie, item 266 Polykystose rénale ; KDIGO · ADPKD (2025)", "https://www.cuen.fr")
PNDS = ("HAS · PNDS Polykystose rénale autosomique dominante (2021)", "https://www.has-sante.fr")

LOT = Lot(items=[266], theme={266: "nephro"}, icone={266: "kidney"}, etiquette={266: "Polykystose rénale"})
C = LOT.cartes.append

C(Carte("pkad-prevalence", "266-01", "sante-publique", "Prévalence de la polykystose", "single", 3,
    "Prévalence de la polykystose rénale autosomique dominante ?",
    ["Environ 1 sur 1 000"],
    ["Maladie génétique rénale la plus fréquente", "Dialyse"],
    "≈ 1/1 000",
    "La polykystose rénale autosomique dominante (PKRAD) touche environ 1 personne sur 1 000 (1/400 à 1/1 000) ; c’est la plus fréquente des maladies rénales héréditaires et la 4e cause d’insuffisance rénale terminale (≈ 7-10 % des patients dialysés ou transplantés).",
    PNDS, saisie=unique("+Environ 1 sur 1 000", "Environ 1 sur 10 000", "Environ 1 sur 100 000", "Environ 1 sur 10")))
C(Carte("pkad-genetique", "266-02", "mecanismes", "Transmission de la polykystose", "multi", 2,
    "Génétique de la polykystose rénale autosomique dominante ?",
    ["Mutation PKD1 majoritaire"],
    ["Risque 50 %", "Deux gènes"],
    "Dominant",
    "Transmission autosomique dominante, pénétrance quasi complète : risque de 50 % pour chaque enfant d’un parent atteint. Gènes : PKD1 (chromosome 16, polycystine 1, ≈ 75-85 % des cas, insuffisance rénale terminale vers 55-58 ans) et PKD2 (chromosome 4, ≈ 15 %, évolution plus lente, IRT vers 75 ans). Néomutations ≈ 10 % (pas d’antécédent familial). Expression variable au sein d’une même famille. À distinguer de la polykystose autosomique récessive de l’enfant (PKHD1).",
    PNDS, saisie=multiple("+Risque de transmission de 50 %", "+PKD1 plus fréquent et plus sévère", "+Néomutations possibles", "Transmission récessive liée à l’X", "Saute une génération")))
C(Carte("pkad-clinique", "266-03", "signes", "Circonstances de diagnostic de la polykystose", "multi", 2,
    "Circonstances de découverte d’une polykystose rénale ?",
    ["Hypertension artérielle"],
    ["Examen des flancs", "Saignement de kyste"],
    "Souvent adulte jeune",
    "Circonstances : dépistage familial, découverte échographique fortuite, hypertension artérielle précoce (souvent avant l’insuffisance rénale, avant 30-35 ans), douleurs lombaires ou abdominales chroniques (volume des reins), hématurie macroscopique (rupture de kyste), infection de kyste, lithiase, gros reins bilatéraux palpables (contact lombaire), insuffisance rénale chronique, kystes hépatiques, rupture d’anévrysme intracrânien.",
    CUEN, saisie=multiple("+Hypertension artérielle précoce", "+Gros reins bilatéraux palpables", "+Hématurie macroscopique", "Syndrome néphrotique pur", "Œdèmes massifs inauguraux")))
C(Carte("pkad-criteres", "266-04", "imagerie", "Critères échographiques de Pei-Ravine", "match", 3,
    "Associez chaque âge au critère échographique (antécédent familial connu).",
    ["15-39 ans → ≥ 3 kystes au total"],
    ["40-59 ans", "≥ 60 ans"],
    "Critères de Pei",
    "Critères échographiques unifiés de Pei, chez un sujet à risque (apparenté au 1er degré d’un patient atteint, génotype inconnu) : 15-39 ans : au moins 3 kystes rénaux, uni- ou bilatéraux ; 40-59 ans : au moins 2 kystes dans chaque rein ; 60 ans et plus : au moins 4 kystes dans chaque rein. Moins de 2 kystes après 40 ans exclut le diagnostic. IRM plus sensible chez le sujet jeune ; test génétique si doute, donneur apparenté ou absence d’antécédent familial.",
    PNDS, saisie=appariement(("15-39 ans", "≥ 3 kystes au total"), ("40-59 ans", "≥ 2 kystes dans chaque rein"), ("≥ 60 ans", "≥ 4 kystes dans chaque rein"))))
C(Carte("pkad-complications", "266-05", "complications", "Complications de la polykystose", "sort", 3,
    "Classez chaque complication : rénale ou extrarénale ?",
    ["Rénale : infection de kyste"],
    ["Anévrysme intracrânien", "Kystes hépatiques"],
    "Atteinte multisystémique",
    "Complications rénales : insuffisance rénale chronique progressive, HTA, hémorragie intrakystique (douleur, hématurie), infection de kyste (fièvre, douleur lombaire, ECBU parfois stérile, TEP-scanner utile ; antibiotiques diffusant dans les kystes : fluoroquinolones), lithiase (urique ou oxalocalcique). Extrarénales : kystes hépatiques (les plus fréquents, surtout femme, œstrogènes), anévrysmes intracrâniens (≈ 10 %, dépistage par angio-IRM si antécédent familial d’anévrysme ou d’hémorragie méningée, ou profession à risque), prolapsus mitral, diverticulose colique, hernies pariétales.",
    CUEN, saisie=tri("Rénale", "Extrarénale", a=["Infection de kyste", "Hémorragie intrakystique", "Lithiase urinaire"], b=["Kystes hépatiques", "Anévrysme intracrânien", "Prolapsus mitral"])))
C(Carte("pkad-anevrysme", "266-05", "complications", "Dépistage des anévrysmes intracrâniens", "single", 3,
    "Polykystose : quand dépister un anévrysme intracrânien ?",
    ["Antécédent familial d’anévrysme ou d’HSA"],
    ["Angio-IRM", "Ciblé"],
    "Dépistage ciblé",
    "Le dépistage des anévrysmes intracrâniens par angio-IRM sans injection n’est pas systématique : il est proposé en cas d’antécédent familial d’anévrysme ou d’hémorragie sous-arachnoïdienne, d’antécédent personnel, de profession à risque (pilote), avant une chirurgie majeure, ou en cas d’anxiété importante. Toute céphalée brutale chez un patient polykystique impose d’éliminer une hémorragie méningée.",
    PNDS, saisie=unique("+Si un parent en a eu un", "Chez chaque patient", "Pas de dépistage nécessaire", "Après la dialyse")))
C(Carte("pkad-traitement", "266-06", "prises-en-charge", "Traitement non spécifique de la polykystose", "multi", 2,
    "Traitement non spécifique de la polykystose rénale ?",
    ["IEC ou ARA2 contre l’HTA"],
    ["Freiner la vasopressine", "Médicaments néphrotoxiques"],
    "Néphroprotection",
    "Traitement non spécifique : contrôle tensionnel strict par IEC ou ARA2 (cible ≤ 130/80 mmHg, plus basse chez le sujet jeune à fonction rénale conservée), boissons abondantes (≈ 2,5-3 L/j, réduit la vasopressine), limitation du sel et des protéines en excès, éviction des néphrotoxiques (AINS, produits de contraste inutiles), traitement des complications (antalgiques sans AINS, fluoroquinolone en cas d’infection de kyste), prise en charge de l’insuffisance rénale chronique et préparation à la suppléance (greffe préemptive à envisager). Traitement spécifique : tolvaptan chez les formes rapidement progressives.",
    PNDS, saisie=multiple("+IEC ou ARA2 contre l’HTA", "+Hydratation abondante", "+Éviter les AINS", "Restriction hydrique stricte", "Ponction des kystes")))
C(Carte("pkad-douleur", "266-06", "medicaments", "Douleur dans la polykystose", "single", 3,
    "Antalgique à éviter chez un patient polykystique ?",
    ["Anti-inflammatoires non stéroïdiens"],
    ["Néphrotoxicité", "Paracétamol"],
    "AINS",
    "Les AINS sont à éviter (néphrotoxicité, aggravation de l’HTA et de l’insuffisance rénale) : douleurs traitées par paracétamol, puis tramadol ou autres antalgiques ; les douleurs chroniques réfractaires liées au volume peuvent justifier ponction-sclérose ou chirurgie de réduction. Une douleur aiguë fait rechercher une hémorragie intrakystique, une infection de kyste ou une colique néphrétique.",
    CUEN, saisie=unique("+AINS au long cours", "Paracétamol", "Tramadol", "Néfopam")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pkad-prevalence": "edn-266-prevalence",
    "pkad-genetique": "edn-266-transmission",
    "pkad-clinique": "edn-266-revelation",
    "pkad-criteres": "edn-266-echo",
    "pkad-complications": "edn-266-anevrisme",
    "pkad-traitement": "edn-266-pression"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("pkad-i-trt2", "266-06", "complications", "Polykystose : douleur aiguë", "multiple", 4,
    "Polykystose : douleur lombaire aiguë, causes ?",
    ["Hémorragie intrakystique", "Infection de kyste", "Lithiase", "Rupture de kyste"],
    ["Fièvre", "Hématurie"],
    "Douleur",
    "Une douleur aiguë fait rechercher une hémorragie intrakystique (± hématurie), une infection de kyste (fièvre, TEP), une lithiase, une rupture de kyste.",
    CUEN, saisie=multiple("+Hémorragie intrakystique", "+Infection de kyste", "+Lithiase", "+Rupture de kyste", "Hypokaliémie", "Hyperparathyroïdie")))
C(Carte("pkad-i-trt3", "266-06", "prises-en-charge", "Polykystose : douleur chronique", "unique", 5,
    "Polykystose : douleurs chroniques réfractaires liées au volume, option ?",
    ["Ponction-sclérose de kyste"],
    ["Volume", "Réfractaire"],
    "Douleur chronique",
    "Les douleurs chroniques réfractaires liées au volume des kystes peuvent justifier une ponction-sclérose, voire une néphrectomie (souvent avant greffe).",
    CUEN, saisie=unique("+Ponction-sclérose de kyste", "AINS au long cours à dose maximale", "Ablation du kyste au laser", "Restriction hydrique")))
C(Carte("pkad-i-dia2", "266-03", "complications", "Polykystose : manifestation extrarénale grave", "unique", 4,
    "Polykystose rénale : complication extrarénale la plus grave ?",
    ["Rupture d’anévrysme intracrânien"],
    ["Céphalée", "Dépistage"],
    "Extrarénal",
    "Les anévrysmes intracrâniens (≈ 10 %, agrégation familiale) peuvent révéler la maladie par une rupture ; dépistage par angio-IRM si antécédent familial d’anévrysme ou profession à risque. Kystes hépatiques fréquents, le plus souvent asymptomatiques.",
    CUEN, saisie=unique("+Rupture d’anévrysme intracrânien", "Kystes hépatiques", "Hernie inguinale", "Prolapsus mitral")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pkad-a-ad1", "266-02", "maladies", "Polykystose autosomique dominante", "truefalse", 2,
    "Polykystose rénale autosomique dominante : vrai ou faux ?",
    ["Évaluer"],
    ["PKD1", "Transmission"],
    "Génétique",
    "Transmission autosomique dominante : risque de 50 % pour chaque enfant d’un parent atteint, pénétrance quasi complète, expression variable au sein d’une même famille. PKD1 (chromosome 16) : forme la plus fréquente et la plus sévère, insuffisance rénale terminale vers 55-58 ans ; PKD2 plus tardive. À distinguer de la polykystose autosomique récessive de l’enfant.",
    PNDS, saisie=vrai_faux("V Risque de 50 % par enfant | Risque de 25 % par enfant", "V PKD1 sur le chromosome 16 | PKD1 sur le chromosome X", "V Expression variable dans la famille | Expression identique dans la famille")))
C(Carte("pkad-a-ad2", "266-02", "maladies", "PKD1 ou PKD2", "match", 3,
    "Gène et évolution : appariez.",
    ["Appariement"],
    ["Polykystose", "Insuffisance rénale"],
    "Génotype",
    "PKD1 (chromosome 16) : forme la plus fréquente, insuffisance rénale terminale vers 55-58 ans. PKD2 (chromosome 4) : forme plus tardive, vers 75 ans. Polykystose récessive (PKHD1) : forme de l’enfant.",
    PNDS, saisie=appariement(("PKD1", "Terminale vers 55-58 ans"), ("PKD2", "Évolution plus tardive"), ("PKHD1", "Forme récessive de l’enfant"))))
C(Carte("pkad-a-ad3", "266-02", "maladies", "Polykystose récessive", "unique", 3,
    "Gros reins kystiques chez un nouveau-né, parents indemnes : diagnostic évoqué ?",
    ["Polykystose autosomique récessive"],
    ["Enfant", "Transmission"],
    "Différentiel",
    "La polykystose autosomique récessive (PKHD1) se révèle chez le nouveau-né ou l’enfant, avec fibrose hépatique ; les parents sont indemnes.",
    PNDS, saisie=unique("+Polykystose autosomique récessive", "Polykystose autosomique dominante PKD2", "Kystes simples", "Néphroblastome")))
C(Carte("pkad-a-dg1", "266-04", "imagerie", "Diagnostic de la polykystose", "truefalse", 3,
    "Diagnostic de polykystose : vrai ou faux ?",
    ["Évaluer"],
    ["Pei", "Échographie"],
    "Diagnostic",
    "Chez un apparenté au 1er degré d’un patient atteint, le diagnostic repose sur l’échographie (critères unifiés de Pei, nombre de kystes selon l’âge) ; IRM plus sensible chez le sujet jeune ; test génétique si doute ou en l’absence d’antécédent familial.",
    PNDS, saisie=vrai_faux("V Critères de Pei selon l’âge | Critères identiques chez l’adulte", "V IRM plus sensible chez le jeune | IRM moins sensible que l’échographie", "V Génétique si absence d’antécédent | Génétique de première intention chez chacun")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("pkad-c-cpl1", "266-05", "complications", "Complications de la polykystose", "multiple", 3,
    "Polykystose rénale autosomique dominante : complications ?",
    ["Infection de kyste", "Hémorragie intrakystique", "Anévrysme intracrânien"],
    ["Rein", "Kystes"],
    "Complications",
    "Insuffisance rénale chronique progressive, HTA, douleur lombaire, hémorragie intrakystique, infection de kyste (ECBU parfois stérile, antibiotiques diffusant dans les kystes comme les fluoroquinolones), lithiase, anévrysmes intracrâniens, kystes hépatiques.",
    CUEN, saisie=multiple("+Infection de kyste", "+Hémorragie intrakystique", "+Anévrysme intracrânien", "Hypotension artérielle", "Thrombopénie")))
C(Carte("pkad-c-cpl2", "266-05", "complications", "Céphalée chez le polykystique", "unique", 3,
    "Polykystique, céphalée brutale : diagnostic à éliminer ?",
    ["Hémorragie méningée"],
    ["Anévrysme", "Urgence"],
    "Urgence",
    "Toute céphalée brutale chez un patient polykystique impose d’éliminer une hémorragie méningée (rupture d’anévrysme) ; le dépistage par angio-IRM sans injection n’est pas systématique (antécédent familial, profession à risque).",
    PNDS, saisie=unique("+Hémorragie méningée", "Migraine", "Sinusite", "Glaucome")))
C(Carte("pkad-c-cpl3", "266-05", "medicaments", "Infection de kyste rénal", "truefalse", 3,
    "Infection de kyste dans la polykystose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Kyste", "Antibiotique"],
    "Traitement",
    "L’ECBU est parfois stérile ; antibiotiques diffusant dans les kystes (fluoroquinolones), durée prolongée ; TEP-scanner utile pour localiser.",
    CUEN, saisie=vrai_faux("V ECBU parfois stérile | ECBU positif dans chaque cas", "V Fluoroquinolones diffusent dans les kystes | Fluoroquinolones ne diffusent pas dans les kystes", "V Antibiothérapie de durée prolongée | Antibiothérapie de durée raccourcie")))
C(Carte("pkad-c-epi1", "266-01", "sante-publique", "Prévalence de la polykystose", "truefalse", 3,
    "Fréquence de la polykystose rénale dominante : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hérédité", "Dialyse"],
    "Épidémiologie",
    "Prévalence ≈ 1/1 000 ; c’est la plus fréquente des maladies rénales héréditaires et la 4e cause d’insuffisance rénale terminale (≈ 7-10 % des patients dialysés ou transplantés).",
    CUEN, saisie=vrai_faux("V Maladie rénale héréditaire la plus fréquente | Maladie rénale héréditaire exceptionnelle", "V ≈ 7-10 % des dialysés | ≈ 50 % des dialysés", "V 4e cause d’IRC terminale | 1re cause d’IRC terminale")))

# --- couverture 2026-12 (vague 31) ---

# --- couverture 2026-12 (vague 37) ---
C(Carte("pkad-e3-dec1", "266-03", "maladies", "Polykystose : transmission", "unique", 2,
    "Polykystose rénale de l’adulte : mode de transmission ?",
    ["Autosomique dominant"],
    ["Rein", "Gènes"],
    "Génétique",
    "Polykystose rénale autosomique dominante (PKD1, PKD2) : circonstances de découverte : HTA, douleurs lombaires, hématurie, infection de kyste, lithiase, insuffisance rénale, gros reins palpables, enquête familiale ; atteintes extrarénales : kystes hépatiques, anévrismes intracrâniens, prolapsus mitral.",
    PNDS, saisie=unique("+Autosomique dominant", "Autosomique récessif", "Lié à l’X récessif", "Mitochondrial")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("pkad-k3-cli1", "266-03", "signes", "Polykystose rénale : circonstances", "multiple", 2,
    "Polykystose rénale autosomique dominante : circonstances de découverte ?",
    ["HTA précoce", "Gros reins palpables", "Hémorragie méningée"],
    ["Rein", "Kystes"],
    "PKRAD",
    "Polykystose rénale autosomique dominante : découverte échographique fortuite ou par dépistage familial, HTA souvent avant l’insuffisance rénale (avant 30-35 ans), douleurs lombaires, hématurie, infection de kyste, gros reins bilatéraux palpables ; kystes hépatiques fréquents ; anévrysmes intracrâniens pouvant révéler la maladie par une rupture : dépistage par angio-IRM si antécédent familial d’anévrysme.",
    PNDS, saisie=multiple("+HTA précoce", "+Gros reins palpables", "+Hémorragie méningée", "Hypokaliémie isolée", "Hypercalcémie")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("pkad-n3-cli1", "266-03", "maladies", "Polykystose rénale : présentation", "match", 2,
    "Associer chaque circonstance à son rôle dans le diagnostic de polykystose rénale",
    ["Appariement"],
    ["Rein", "Kystes"],
    "Présentation",
    "Polykystose rénale autosomique dominante : découverte échographique fortuite ou dépistage familial, HTA souvent avant l’insuffisance rénale (souvent avant 30-35 ans), douleurs lombaires, hématurie, infection ou hémorragie de kyste, lithiase, gros reins palpables ; kystes hépatiques fréquents ; anévrysmes intracrâniens pouvant révéler la maladie par une rupture : dépistage par angio-IRM si antécédent familial d’anévrysme.",
    PNDS, saisie=appariement(("HTA du sujet jeune", "Révélation fréquente"), ("Kystes hépatiques", "Atteinte extrarénale fréquente"), ("Antécédent familial d’anévrysme", "Angio-IRM cérébrale"), ("Parent atteint", "Dépistage échographique"))))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-266-01", "266-03", "signes", "Polykystose rénale", "unique", 7,
    "Polykystose : après 60 ans, combien de kystes par rein exigent les critères échographiques ?",
    ["≥ 4"],
    ["Antécédent familial", "Critères de Ravine-Pei"],
    "Seuil",
    "15-39 ans : ≥ 3 au total.",
    ("HAS · PNDS Polykystose rénale autosomique dominante (2021)", "https://www.has-sante.fr"), saisie=unique("+≥ 4", "≥ 1", "≥ 20", "≥ 50")))
C(Carte("v70-266-02", "266-05", "complications", "Polykystose rénale", "unique", 7,
    "Quel organe, en dehors du rein, porte le plus souvent des kystes ?",
    ["Foie"],
    ["Femme multipare", "Fonction conservée"],
    "Anatomie",
    "Éviter les œstrogènes si nombreux.",
    ("CUEN · Référentiel de néphrologie, item 266 Polykystose rénale ; KDIGO · ADPKD (2025)", "https://www.cuen.fr"), saisie=unique("+Foie", "Poumon", "Cerveau", "Rate")))
C(Carte("v71-266-01", "266-06", "medicaments", "Tolvaptan", "unique", 7,
    "Polykystose rénale d’évolution rapide : quel médicament ralentit la croissance des kystes ?",
    ["Tolvaptan"],
    ["Antagoniste V2", "Polyurie"],
    "Traitement",
    "Antagoniste du récepteur V2 de la vasopressine. Polyurie importante et surveillance mensuelle des transaminases.",
    ("KDIGO, 2025", "https://kdigo.org/guidelines/autosomal-dominant-polycystic-kidney-disease-adpkd/"), saisie=unique("+Tolvaptan", "Furosémide", "Allopurinol", "Desmopressine")))
C(Carte("v71-266-02", "266-06", "complications", "Surveillance du tolvaptan", "unique", 8,
    "Tolvaptan dans la polykystose : quel bilan surveiller chaque mois au début ?",
    ["Transaminases"],
    ["Toxicité hépatique", "18 premiers mois"],
    "Surveillance",
    "Bilan hépatique mensuel pendant 18 mois, puis tous les 3 mois. Boire à volonté pour compenser la polyurie.",
    ("CUEN · Référentiel de néphrologie, item 266 Polykystose rénale ; KDIGO · ADPKD (2025)", "https://www.cuen.fr"), saisie=unique("+Transaminases", "Lipase", "Uricémie", "CPK")))
C(Carte("v71-266-03", "266-05", "germes", "Antibiotique d’un kyste infecté", "unique", 7,
    "Infection de kyste rénal : quelle classe d’antibiotiques pénètre bien dans le kyste ?",
    ["Fluoroquinolones"],
    ["Lipophile", "Plusieurs semaines"],
    "Diffusion",
    "Les molécules lipophiles diffusent dans les kystes : fluoroquinolone ou cotrimoxazole, 3 à 6 semaines selon les prélèvements.",
    ("CUEN · Référentiel de néphrologie, item 266 Polykystose rénale ; KDIGO · ADPKD (2025)", "https://www.cuen.fr"), saisie=unique("+Fluoroquinolones", "Aminosides", "Pénicillines", "Glycopeptides")))
