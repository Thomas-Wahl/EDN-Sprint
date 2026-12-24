"""Item 221 · Athérome : épidémiologie et physiopathologie. Le malade polyathéromateux."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEMV = ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr")
ESC = ("ESC 2021 · Guidelines on cardiovascular disease prevention in clinical practice ; ESC/EAS 2019 dyslipidaemias", "https://doi.org/10.1093/eurheartj/ehab484")
SPF = ("Santé publique France · Maladies cardiovasculaires et accident vasculaire cérébral", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[221], theme={221: "cardio"}, icone={221: "heart"}, etiquette={221: "Athérome"})
C = LOT.cartes.append

C(Carte("athr-definition", "221-01", "maladies", "Définition de l’athérome", "truefalse", 1,
    "Athérome (définition OMS) : vrai ou faux ?",
    ["Remaniement de l’intima des grosses et moyennes artères"],
    ["Intima", "Lipides"],
    "Définition",
    "Définition OMS : association variable de remaniements de l’intima des artères de gros et moyen calibre, consistant en une accumulation focale de lipides, de glucides complexes, de sang et de produits sanguins, de tissus fibreux et de dépôts calcaires, accompagnée de modifications de la média. L’athérosclérose est la maladie artérielle la plus fréquente et la première cause de mortalité cardiovasculaire.",
    CEMV, saisie=vrai_faux("V Il touche l’intima | Il touche l’adventice", "V Il concerne les artères de gros et moyen calibre | Il concerne les veines", "V Il comporte des lipides et du tissu fibreux | Il ne comporte pas de lipides", "F Il touche surtout les capillaires", "F Il épargne la média | Elle retentit sur la média")))
C(Carte("athr-polyatherome", "221-02", "maladies", "Malade polyathéromateux", "single", 1,
    "Définition du malade polyathéromateux ?",
    ["Atteinte d’au moins deux territoires artériels"],
    ["Plusieurs atteintes", "Asymptomatique"],
    "Polyathérome",
    "Le malade polyathéromateux présente une atteinte athéromateuse d’au moins deux territoires artériels distincts (coronaire, cérébrovasculaire, membres inférieurs, aorte, rénal, digestif), symptomatique ou non. Toute localisation impose la recherche des autres, et le risque cardiovasculaire est très élevé (récidive et décès cardiovasculaire augmentent avec le nombre de territoires atteints).",
    CEMV, saisie=unique("+≥ 2 territoires artériels atteints", "Plaque unique très sténosante", "Trois facteurs de risque sans lésion visible", "Athérome coronaire tritronculaire")))
C(Carte("athr-prevalence", "221-03", "sante-publique", "Prévalence de l’athérome", "truefalse", 3,
    "Prévalence de l’athérome : vrai ou faux ?",
    ["Lésions infracliniques très fréquentes après 50 ans"],
    ["Infraclinique", "Polyvasculaire"],
    "Épidémiologie",
    "L’athérome débute dès l’enfance (stries lipidiques) et les lésions infracliniques sont très fréquentes après 50 ans (plaques carotidiennes chez plus de la moitié des sujets de 65 ans, AOMI asymptomatique à IPS bas chez 10 à 20 % des plus de 65 ans). Une atteinte polyvasculaire est retrouvée chez environ un patient athéromateux symptomatique sur six à un sur quatre (registre REACH). L’incidence augmente avec l’âge, le tabac, le diabète.",
    CEMV, saisie=vrai_faux("V Les stries lipidiques apparaissent dès l’enfance | Les stries lipidiques apparaissent après 60 ans", "V Les plaques carotidiennes sont fréquentes après 65 ans | Les plaques carotidiennes sont rares après 65 ans", "V L’atteinte polyvasculaire est fréquente | L’atteinte polyvasculaire est exceptionnelle", "F L’athérome est rare avant 80 ans", "F L’AOMI est le plus souvent symptomatique | L’AOMI est souvent asymptomatique")))
C(Carte("athr-tendances", "221-04", "sante-publique", "Tendances de mortalité et morbidité", "multi", 3,
    "Tendances épidémiologiques des maladies athéromateuses en France ?",
    ["Mortalité coronaire en baisse, AVC première cause de handicap"],
    ["Femmes", "Séquelles"],
    "Tendances",
    "Les maladies cardiovasculaires sont la 2e cause de décès en France après les cancers (1re chez la femme et le sujet âgé). La mortalité par cardiopathie ischémique a fortement diminué depuis les années 1980 (prévention, prise en charge de l’infarctus, revascularisation), mais l’incidence augmente chez les femmes jeunes. L’AVC est la première cause de handicap acquis de l’adulte, la deuxième cause de démence et une cause majeure de décès (première chez la femme). L’AOMI progresse avec le vieillissement et le diabète. Dans le monde, les maladies cardiovasculaires sont la première cause de mortalité.",
    SPF, saisie=multiple("Hausse de la mortalité coronaire depuis 1980", "+AVC première cause de handicap acquis", "+Deuxième cause de décès en France", "+Première cause de mortalité mondiale", "Hausse continue de la mortalité coronaire en France", "AVC devenus exceptionnels")))
C(Carte("athr-formation", "221-05", "mecanismes", "Formation et évolution de la plaque", "order", 2,
    "Ordonnez les étapes de la formation de la plaque d’athérome.",
    ["Dysfonction endothéliale, LDL oxydées, cellules spumeuses, chape"],
    ["Macrophages", "Rupture"],
    "Formation",
    "1) Dysfonction endothéliale. 2) Pénétration et oxydation des LDL dans l’intima. 3) Recrutement des monocytes (molécules d’adhésion), transformés en macrophages qui captent les LDL oxydées et deviennent des cellules spumeuses (strie lipidique). 4) Migration et prolifération des cellules musculaires lisses de la média, synthèse de matrice : chape fibreuse recouvrant un cœur lipidique (plaque fibrolipidique). 5) Évolution : croissance lente (sténose), remodelage, calcification, ou rupture ou érosion de la plaque avec thrombose (accident aigu).",
    CEMV, saisie=ordre("Dysfonction endothéliale", "Oxydation des LDL dans l’intima", "Formation de cellules spumeuses", "Constitution d’une chape fibreuse", "Rupture de plaque et thrombose")))
C(Carte("athr-particularites", "221-06", "mecanismes", "Particularités physiopathologiques", "sort", 3,
    "Caractéristique d’une plaque stable ou instable ?",
    ["Chape fine : plaque instable"],
    ["Chape", "Inflammation"],
    "Plaque",
    "Cibles : artères de gros et moyen calibre, aux zones de bifurcation et de courbure (flux turbulent, faibles forces de cisaillement). Intervenants : endothélium, LDL, monocytes et macrophages, lymphocytes T, cellules musculaires lisses, plaquettes. Plaque instable (vulnérable) : chape fibreuse fine, large cœur lipidique nécrotique, inflammation intense (macrophages, métalloprotéases), à risque de rupture et de thrombose, même si peu sténosante. Plaque stable : chape épaisse, fibreuse, riche en cellules musculaires lisses, souvent sténosante et responsable d’ischémie d’effort.",
    CEMV, saisie=tri("Plaque stable", "Plaque instable", a=["Chape fibreuse épaisse", "Riche en cellules musculaires lisses", "Ischémie d’effort"], b=["Chape fibreuse fine", "Large cœur lipidique", "Inflammation macrophagique"])))
C(Carte("athr-localisations", "221-07", "maladies", "Localisations préférentielles", "multi", 1,
    "Localisations préférentielles de l’athérome ?",
    ["Coronaires, bifurcation carotidienne, aorte, membres inférieurs"],
    ["Turbulences du flux", "Ostium"],
    "Localisations",
    "Localisations préférentielles : artères coronaires, bifurcation carotidienne, aorte abdominale sous-rénale, artères iliaques et fémoro-poplitées, ostium des artères rénales et digestives (mésentériques), artères vertébrales et intracrâniennes. Les membres supérieurs sont rarement touchés (sauf artère sous-clavière proximale).",
    CEMV, saisie=multiple("+Bifurcation carotidienne", "+Aorte abdominale sous-rénale", "+Artères coronaires", "Artères digitales", "Artères radiales", "Capillaires pulmonaires")))
C(Carte("athr-imagerie", "221-08", "imagerie", "Stratégie d’exploration", "multi", 2,
    "Recherche d’autres localisations chez un patient athéromateux ?",
    ["Examen clinique, IPS, écho-Doppler, ECG"],
    ["Dépistage", "Anévrisme"],
    "Exploration",
    "Chez un patient ayant une localisation athéromateuse : examen clinique (pouls, souffles, pression artérielle aux deux bras), index de pression systolique (AOMI si < 0,9 ; artères incompressibles si > 1,4), ECG de repos, écho-Doppler des troncs supra-aortiques selon le contexte, échographie de l’aorte abdominale (anévrisme, surtout chez l’homme fumeur de 65 à 75 ans), test d’ischémie myocardique selon les symptômes. Angioscanner, angio-IRM ou artériographie seulement avant une revascularisation.",
    CEMV, saisie=multiple("+Index de pression systolique", "+ECG de repos", "Échographie thyroïdienne", "+Écho-Doppler des troncs supra-aortiques selon le contexte", "Coronarographie", "Artériographie diagnostique de première intention")))
C(Carte("athr-pec", "221-09", "medicaments", "Prise en charge du polyathéromateux", "multi", 1,
    "Principes de prise en charge du malade polyathéromateux ?",
    ["Arrêt du tabac, statine, antiagrégant, contrôle tensionnel"],
    ["LDL", "Aspirine"],
    "Traitement",
    "Contrôle de tous les facteurs de risque : arrêt du tabac (prioritaire), activité physique, alimentation de type méditerranéen, contrôle du poids. Statine de forte intensité avec cible de LDL-cholestérol < 0,55 g/L (1,4 mmol/L) et baisse ≥ 50 % (ESC 2019 ; la HAS 2017 retient encore < 0,70 g/L chez le patient à très haut risque), ajout d’ézétimibe ou d’anti-PCSK9 si besoin. Antiagrégant plaquettaire au long cours (aspirine ou clopidogrel). Contrôle tensionnel, IEC ou ARA2 selon le contexte, équilibre du diabète (iSGLT2 ou aGLP-1 si atteinte cardiovasculaire), vaccination antigrippale, revascularisation selon les indications.",
    ESC, saisie=multiple("+Sevrage tabagique", "+Statine de forte intensité", "+Antiagrégant plaquettaire au long cours", "Contrôle de la glycémie capillaire quotidien", "Anticoagulant oral", "Arrêt de l’activité physique")))
C(Carte("athr-etp", "221-10", "prises-en-charge", "Éducation thérapeutique", "multi", 2,
    "Objectifs de l’éducation thérapeutique du patient athéromateux ?",
    ["Comprendre, observance, signes d’alerte, hygiène de vie"],
    ["Alerte", "Plan d’action"],
    "ETP",
    "L’éducation thérapeutique aide le patient à comprendre sa maladie et ses traitements, à adhérer au traitement (antiagrégant, statine : ne pas arrêter seul), à reconnaître les signes d’alerte et à réagir (douleur thoracique, signes d’AVC : appel du 15), à modifier son mode de vie (sevrage tabagique, marche régulière, alimentation), à surveiller ses pieds (diabète, AOMI). Programme structuré : diagnostic éducatif, objectifs partagés, séances individuelles ou collectives, évaluation.",
    CEMV, saisie=multiple("+Reconnaître les signes d’alerte d’un AVC", "Arrêter l’antiagrégant avant chaque soin dentaire", "+Programme d’activité physique", "+Diagnostic éducatif initial", "Arrêt de la statine si LDL bas", "Repos strict après un infarctus")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "athr-definition": "edn-221-01-v58",
    "athr-polyatherome": "edn-221-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("athr-w-pec", "221-09", "medicaments", "Prise en charge du polyathéromateux", "single", 6,
    "Polyathéromateux : objectif de LDL-cholestérol (ESC) ?",
    ["< 0,55 g/L"],
    ["Très haut risque", "Statine", "Baisse ≥ 50 %"],
    "Cible lipidique",
    "Très haut risque cardiovasculaire : LDL < 0,55 g/L (1,4 mmol/L) et baisse ≥ 50 % ; statine forte dose ± ézétimibe ± anti-PCSK9, antiagrégant, arrêt du tabac, activité physique, contrôle tensionnel.",
    ESC, saisie=unique("+< 0,55 g/L", "< 1,6 g/L", "< 1,9 g/L", "< 1,3 g/L chez le sujet de plus de 70 ans")))
C(Carte("athr-w-loc", "221-07", "maladies", "Localisations de l’athérome", "single", 6,
    "Site préférentiel de l’athérome sur l’axe carotidien ?",
    ["Bifurcation carotidienne"],
    ["Flux turbulent", "Bulbe", "Division"],
    "Zone de division",
    "L’athérome siège aux zones de turbulence (bifurcations, courbures) : bifurcation carotidienne, coronaires proximales, aorte abdominale sous-rénale, bifurcation iliaque, artères fémorales et rénales (ostium).",
    CEMV, saisie=unique("+Bifurcation carotidienne", "Carotide interne intracrânienne", "Artère ophtalmique", "Segment distal de la carotide externe faciale")))
C(Carte("athr-w-def", "221-01", "maladies", "Définition de l’athérome", "single", 6,
    "Couche artérielle où se constitue la plaque d’athérome ?",
    ["Intima"],
    ["Paroi", "Endothélium", "Lipides"],
    "Couche interne",
    "Athérome (OMS) : remaniement de l’intima des artères de gros et moyen calibre, accumulation de lipides, glucides, sang, tissu fibreux et dépôts calcaires, avec modification de la média.",
    CEMV, saisie=unique("+Intima", "Adventice", "Média", "Vasa vasorum de la couche externe")))
C(Carte("athr-w-poly", "221-02", "maladies", "Malade polyathéromateux", "single", 6,
    "Patient coronarien : territoire à dépister par l’index de pression systolique ?",
    ["Membres inférieurs"],
    ["Cheville", "Bras", "Doppler"],
    "Territoire périphérique",
    "Polyathéromateux : atteinte d’au moins deux territoires artériels. Chez un patient athéromateux, dépister les autres localisations : IPS pour l’AOMI des membres inférieurs, écho-doppler des troncs supra-aortiques selon le contexte, aorte abdominale.",
    CEMV, saisie=unique("+Membres inférieurs", "Carotides", "Artères rénales", "Aorte thoracique ascendante")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("athr-s-pec1", "221-09", "medicaments", "Hypolipémiant", "single", 5,
    "Polyathéromateux sous statine forte dose, LDL au-dessus de l’objectif : ajout ?",
    ["Ézétimibe"],
    ["Absorption", "Intestin", "Association"],
    "Escalade",
    "Polyathéromateux (très haut risque) : arrêt du tabac, activité physique, statine forte dose ± ézétimibe ± anti-PCSK9 pour un LDL < 0,55 g/L (ESC ; la HAS 2017 retient < 0,70 g/L), antiagrégant, contrôle tensionnel et glycémique (aGLP-1 ou iSGLT2 si atteinte cardiovasculaire chez le diabétique).",
    ESC, saisie=unique("+Ézétimibe", "Fénofibrate", "Oméga-3", "Levure de riz rouge")))
C(Carte("athr-s-pec2", "221-09", "medicaments", "Diabétique polyathéromateux", "single", 6,
    "Diabétique de type 2 avec maladie cardiovasculaire : classes à bénéfice démontré ?",
    ["aGLP-1 ou iSGLT2"],
    ["Cardioprotection", "Glycémie", "Événements"],
    "Diabète",
    "Chez le diabétique de type 2 avec maladie cardiovasculaire avérée, un agoniste du GLP-1 ou un iSGLT2 est recommandé pour leur bénéfice cardiovasculaire démontré, indépendamment de l’HbA1c.",
    ESC, saisie=unique("+aGLP-1 ou iSGLT2", "Sulfamides hypoglycémiants", "Glinides", "Inhibiteurs de l’alpha-glucosidase")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("athr-f-loc1", "221-07", "maladies", "Athérome : membre supérieur", "single", 6,
    "Athérome du membre supérieur : localisation la plus fréquente ?",
    ["Artère sous-clavière proximale"],
    ["Vol", "Bras"],
    "Localisation",
    "L’athérome siège aux zones de turbulence (bifurcations, courbures) : coronaires, bifurcation carotidienne, aorte abdominale, artères rénales, iliaques et fémorales ; les membres supérieurs sont rarement touchés, sauf l’artère sous-clavière proximale (vol sous-clavier).",
    CEMV, saisie=unique("+Artère sous-clavière proximale", "Artère radiale", "Arcade palmaire", "Artère humérale distale")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("athr-d-poly2", "221-02", "imagerie", "Dépistage des autres localisations", "multi", 5,
    "Artériopathie des membres inférieurs : autres localisations à dépister ?",
    ["Coronaires, carotides, aorte abdominale"],
    ["IPS", "Doppler"],
    "Dépistage",
    "Une localisation impose de dépister les autres : ECG et interrogatoire coronarien, écho-doppler des troncs supra-aortiques selon le contexte, échographie de l’aorte abdominale.",
    ESC, saisie=multiple("+Coronaires", "+Carotides", "+Aorte abdominale", "Artères temporales", "Veines jugulaires")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("athr-r-def1", "221-01", "maladies", "Définition de l’athérome", "truefalse", 4,
    "Athérome, siège et composition : vrai ou faux ?",
    ["Évaluer"],
    ["Intima", "Plaque"],
    "Définition",
    "Association variable de remaniements de l’intima des artères de gros et moyen calibre, consistant en une accumulation focale de lipides, de glucides complexes, de sang et de produits sanguins, de tissu fibreux et de dépôts calcaires, accompagnée de modifications de la média. L’athérosclérose est la maladie artérielle la plus fréquente et la première cause de mortalité cardiovasculaire.",
    CEMV, saisie=vrai_faux("V Remaniement de l’intima | Remaniement limité à l’adventice", "V Artères de gros et moyen calibre | Capillaires", "V Accumulation focale de lipides | Accumulation diffuse de calcium sans lipide")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("athr-t-img1", "221-08", "imagerie", "Recherche d’autres localisations", "match", 4,
    "Maladie athéromateuse : examen de dépistage ?",
    ["Appariement"],
    ["Polyvasculaire", "Localisation"],
    "Stratégie",
    "Chez un patient ayant une localisation athéromateuse, rechercher les autres : IPS (AOMI si < 0,9, artères incompressibles si > 1,4), écho-Doppler des troncs supra-aortiques, échographie de l’aorte abdominale (anévrysme, surtout chez l’homme fumeur de 65 à 75 ans), pression artérielle aux deux bras (sténose sous-clavière), test d’ischémie myocardique selon les symptômes.",
    ESC, saisie=appariement(("AOMI", "IPS < 0,9"), ("Anévrysme aortique", "Échographie abdominale"), ("Sténose sous-clavière", "PA aux deux bras"), ("Artères incompressibles", "IPS > 1,4"))))
C(Carte("athr-t-img2", "221-08", "imagerie", "Dépistage de l’anévrysme aortique", "single", 4,
    "Échographie de l’aorte abdominale : population cible ?",
    ["Homme fumeur de 65-75 ans"],
    ["Anévrysme", "Dépistage"],
    "Stratégie",
    "Dépistage de l’anévrysme de l’aorte abdominale : échographie surtout chez l’homme fumeur ou ancien fumeur de 65 à 75 ans, et chez les patients athéromateux.",
    ESC, saisie=unique("+Homme fumeur de 65-75 ans", "Femme de 40 ans", "Enfant hypertendu", "Sportif de 30 ans sans antécédent")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("athr-l-pla1", "221-05", "mecanismes", "Formation de la plaque d’athérome", "order", 3,
    "Athérogenèse : étapes ?",
    ["Dysfonction endothéliale", "Pénétration des LDL", "Recrutement des monocytes", "Cellules spumeuses", "Chape fibreuse"],
    ["Artère", "Lipides"],
    "Étapes",
    "1) Dysfonction endothéliale ; 2) pénétration et oxydation des LDL dans l’intima ; 3) recrutement des monocytes (molécules d’adhésion), transformés en macrophages qui captent les LDL oxydées → cellules spumeuses (strie lipidique) ; 4) prolifération des cellules musculaires lisses de la média migrant dans l’intima → chape fibreuse ; 5) plaque compliquée (rupture, thrombose).",
    CEMV, saisie=ordre("Dysfonction endothéliale", "Pénétration des LDL", "Recrutement des monocytes", "Cellules spumeuses", "Chape fibreuse")))
C(Carte("athr-l-pla2", "221-05", "mecanismes", "Cellules de la plaque", "match", 3,
    "Cellule et rôle dans la plaque : appariez.",
    ["Appariement"],
    ["Artère", "Intima"],
    "Cellules",
    "Macrophages : captent les LDL oxydées et deviennent des cellules spumeuses (strie lipidique). Cellules musculaires lisses de la média : migrent et prolifèrent dans l’intima, forment la chape fibreuse. Cellules endothéliales : expriment les molécules d’adhésion qui recrutent les monocytes.",
    CEMV, saisie=appariement(("Macrophage", "Cellule spumeuse"), ("Cellule musculaire lisse", "Chape fibreuse"), ("Cellule endothéliale", "Molécules d’adhésion"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("athr-a-sit1", "221-06", "mecanismes", "Sites de l’athérome", "multiple", 3,
    "Athérome : sites de prédilection ?",
    ["Zones de bifurcation", "Artères de gros et moyen calibre", "Zones de faibles forces de cisaillement"],
    ["Flux", "Plaque"],
    "Localisation",
    "L’athérome touche les artères de gros et moyen calibre, aux zones de bifurcation et de courbure, où le flux est turbulent avec de faibles forces de cisaillement (carotide interne à son origine, coronaires proximales, aorte abdominale). Une plaque à chape fibreuse mince est à risque de rupture.",
    CEMV, saisie=multiple("+Zones de bifurcation", "+Artères de gros et moyen calibre", "+Zones de faibles forces de cisaillement", "Capillaires", "Veines superficielles")))
C(Carte("athr-a-sit2", "221-06", "mecanismes", "Plaque vulnérable", "unique", 3,
    "Plaque d’athérome à risque de rupture : caractéristique ?",
    ["Chape fibreuse mince"],
    ["Lipides", "Inflammation"],
    "Plaque",
    "La plaque vulnérable a une chape fibreuse mince, un gros cœur lipidique et une inflammation riche en macrophages ; sa rupture déclenche la thrombose.",
    CEMV, saisie=unique("+Chape fibreuse mince", "Calcification homogène épaisse", "Petit cœur lipidique", "Absence de macrophages")))
C(Carte("athr-a-sit3", "221-06", "mecanismes", "Hémodynamique et athérome", "truefalse", 3,
    "Athérome et flux sanguin : vrai ou faux ?",
    ["Évaluer"],
    ["Cisaillement", "Bifurcation"],
    "Hémodynamique",
    "L’athérome se développe là où le flux est turbulent et les forces de cisaillement faibles (bifurcations) ; un cisaillement laminaire élevé est protecteur pour l’endothélium.",
    CEMV, saisie=vrai_faux("V Faible cisaillement favorisant | Faible cisaillement protecteur", "V Flux turbulent favorisant | Flux turbulent protecteur", "V Bifurcations exposées | Bifurcations épargnées")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("athr-c-pec1", "221-09", "medicaments", "Cible de LDL du polyathéromateux", "unique", 3,
    "Patient à très haut risque cardiovasculaire (ESC) : cible de LDL ?",
    ["< 0,55 g/L"],
    ["Cholestérol", "Statine"],
    "Cible",
    "ESC 2019 : LDL < 0,55 g/L (1,4 mmol/L) et baisse d’au moins 50 % ; la HAS 2017 retient encore < 0,70 g/L chez le patient à très haut risque ; statine forte dose, ézétimibe, puis anti-PCSK9 si besoin.",
    ESC, saisie=unique("+< 0,55 g/L", "< 1,90 g/L", "< 1,30 g/L", "< 1,60 g/L")))
C(Carte("athr-c-pec2", "221-09", "medicaments", "Traitement du polyathéromateux", "multiple", 3,
    "Patient polyathéromateux : traitement de fond ?",
    ["Antiagrégant plaquettaire", "Statine forte dose", "IEC ou ARA2"],
    ["Prévention secondaire", "Athérome"],
    "Traitement",
    "Contrôle de tous les facteurs de risque (tabac, HTA, diabète), antiagrégant plaquettaire, statine forte dose ± ézétimibe ± anti-PCSK9, IEC ou ARA2 ; chez le diabétique de type 2 avec maladie cardiovasculaire avérée : iSGLT2 ou agoniste du GLP-1.",
    ESC, saisie=multiple("+Antiagrégant plaquettaire", "+Statine forte dose", "+IEC ou ARA2", "AVK au long cours", "Fibrate en monothérapie")))
C(Carte("athr-c-pec3", "221-09", "medicaments", "Diabétique avec maladie cardiovasculaire", "unique", 3,
    "Diabète de type 2 avec maladie cardiovasculaire avérée : classe à associer ?",
    ["iSGLT2 ou agoniste du GLP-1"],
    ["Diabète", "Bénéfice"],
    "Choix",
    "Chez le diabétique de type 2 avec maladie cardiovasculaire avérée, un iSGLT2 ou un agoniste du GLP-1 à bénéfice cardiovasculaire démontré est recommandé.",
    ESC, saisie=unique("+iSGLT2 ou agoniste du GLP-1", "Sulfamide hypoglycémiant", "Glinide", "Acarbose")))
C(Carte("athr-c-epi1", "221-04", "sante-publique", "Tendances cardiovasculaires", "truefalse", 3,
    "Maladies cardiovasculaires en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Mortalité", "Tendances"],
    "Épidémiologie",
    "La mortalité par cardiopathie ischémique a fortement diminué depuis les années 1980 (prévention, prise en charge de l’infarctus, revascularisation), mais l’incidence augmente chez les femmes jeunes ; l’AOMI progresse avec le vieillissement ; gradient nord-sud.",
    SPF, saisie=vrai_faux("V Mortalité coronaire en baisse depuis 1980 | Mortalité coronaire en hausse depuis 1980", "V Incidence en hausse chez les femmes jeunes | Incidence en baisse chez les femmes jeunes", "V AOMI progresse avec le vieillissement | AOMI recule avec le vieillissement")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("athr-s2-pol1", "221-02", "prises-en-charge", "Malade polyathéromateux", "truefalse", 2,
    "Athérome de plusieurs territoires : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Athérome", "Risque"],
    "Définition",
    "Polyathéromateux : atteinte d’au moins deux territoires artériels (coronaire, cérébrovasculaire, membres inférieurs, aorte, rénal). Le risque cardiovasculaire est très élevé ; les événements et décès cardiovasculaires augmentent avec le nombre de territoires atteints. Toute localisation impose de dépister les autres (ECG, IPS, écho-doppler des troncs supra-aortiques selon le contexte).",
    CEMV, saisie=vrai_faux("V Au moins deux territoires | Au moins cinq territoires", "V Une localisation : chercher les autres | Une localisation : dépistage inutile", "V Risque croissant avec les territoires | Risque indépendant du nombre")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("athr-y2-img1", "221-08", "imagerie", "Imagerie devant une maladie athéromateuse", "truefalse", 2,
    "Patient athéromateux : explorations, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Artère", "Plaque"],
    "Bilan",
    "Chez un patient ayant une localisation athéromateuse : rechercher les autres (écho-doppler des troncs supra-aortiques, IPS et écho-doppler des membres inférieurs, échographie de l’aorte abdominale chez l’homme fumeur), test d’ischémie myocardique selon les symptômes ; artériographie seulement avant une revascularisation.",
    CEMV, saisie=vrai_faux("V Artériographie avant revascularisation | Artériographie en première intention", "V IPS de dépistage | IPS sans intérêt", "V Test d’ischémie selon symptômes | Coronarographie de dépistage d’emblée")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("athr-a3-pcsk1", "221-09", "medicaments", "Polyathéromateux : escalade hypolipémiante", "order", 2,
    "Polyathéromateux, LDL hors cible : ordonnez l’escalade hypolipémiante.",
    ["Ordre"],
    ["Athérome", "Cholestérol"],
    "Escalade",
    "Polyathéromateux : contrôle de tous les facteurs de risque (tabac, activité physique, PA, diabète), antiagrégant, statine forte dose, puis ézétimibe, puis anti-PCSK9 si besoin ; très haut risque cardiovasculaire : LDL < 0,55 g/L. Diabète de type 2 avec maladie cardiovasculaire avérée : iSGLT2 ou aGLP-1.",
    ESC, saisie=ordre("Statine à forte dose", "Ajout de l’ézétimibe", "Ajout d’un anti-PCSK9")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("athr-c3-poly1", "221-02", "sante-publique", "Polyathéromateux : pronostic", "vrai_faux", 2,
    "Polyathéromateux : définition et pronostic, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Athérome", "Risque"],
    "Pronostic",
    "Malade polyathéromateux : atteinte d’au moins deux territoires artériels (coronaire, cérébrovasculaire, membres inférieurs, aorte, rénal) ; les événements et le décès cardiovasculaire augmentent avec le nombre de territoires atteints, et le risque cardiovasculaire est très élevé ; toute localisation impose la recherche des autres (ECG, IPS, écho-doppler des troncs supra-aortiques selon le contexte).",
    CEMV, saisie=vrai_faux("V Au moins deux territoires atteints | Un territoire suffit", "V Risque cardiovasculaire très élevé | Risque cardiovasculaire modéré", "F Pronostic indépendant du nombre de territoires | Pronostic aggravé par le nombre de territoires")))
C(Carte("athr-c3-turb1", "221-07", "mecanismes", "Athérome : turbulences", "unique", 2,
    "Athérome : où siègent préférentiellement les plaques ?",
    ["Bifurcations et courbures"],
    ["Artère", "Plaque"],
    "Siège",
    "L’athérome siège aux zones de turbulence : bifurcations et courbures (bifurcation carotidienne, origine des artères rénales, coronaires proximales, aorte abdominale sous-rénale, artères iliaques et fémoro-poplitées, mésentériques) ; les membres supérieurs sont rarement touchés (sous-clavière proximale).",
    CEMV, saisie=unique("+Bifurcations et courbures", "Artères de petit calibre distales", "Segments artériels rectilignes", "Veines de gros calibre")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("athr-d3-plaq1", "221-01", "mecanismes", "Plaque d’athérome : composition", "multiple", 2,
    "Plaque d’athérome : composants ?",
    ["Cœur lipidique", "Chape fibreuse", "Cellules spumeuses"],
    ["Artère", "Plaque"],
    "Composants",
    "Athérome (OMS) : association variable de remaniements de l’intima des grosses et moyennes artères, consistant en une accumulation locale de lipides, de glucides complexes, de sang et de produits sanguins, de tissu fibreux et de dépôts calcaires, accompagnée de modifications de la média ; plaque : cœur lipidique (cellules spumeuses) et chape fibreuse.",
    CEMV, saisie=multiple("+Cœur lipidique", "+Chape fibreuse", "+Cellules spumeuses", "Dépôts amyloïdes", "Cristaux d’urate")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("athr-h3-pec1", "221-09", "prises-en-charge", "Polyathéromateux : cibles", "truefalse", 3,
    "Patient polyathéromateux : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Artères", "Cholestérol"],
    "Cibles",
    "Polyathéromateux = très haut risque cardiovasculaire : contrôle de tous les facteurs de risque ; statine de forte intensité avec cible LDL < 0,55 g/L (1,4 mmol/L) selon l’ESC, la HAS 2017 retenant < 0,70 g/L ; antiagrégant ; arrêt du tabac, activité physique, alimentation de type méditerranéen ; diabétique de type 2 avec maladie cardiovasculaire avérée : iSGLT2 ou aGLP-1.",
    ESC, saisie=vrai_faux("V Cible LDL < 0,55 g/L selon l’ESC | Cible LDL < 1,30 g/L selon l’ESC", "V Alimentation de type méditerranéen | Régime hyperprotéiné", "F Statine de faible intensité | Statine de forte intensité")))
C(Carte("athr-h3-loc1", "221-07", "maladies", "Athérome : localisations", "truefalse", 2,
    "Localisations de l’athérome : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Artères", "Plaque"],
    "Localisations",
    "L’athérome siège aux zones de turbulence (bifurcations) : carotides, coronaires, aorte abdominale sous-rénale, artères digestives (mésentériques), rénales, iliaques et fémoro-poplitées ; les membres supérieurs sont rarement touchés, sauf artère sous-clavière proximale.",
    CEMV, saisie=vrai_faux("V Aorte abdominale sous-rénale | Aorte abdominale sus-rénale", "V Zones de turbulence | Segments rectilignes", "F Membres supérieurs souvent touchés | Membres supérieurs rarement touchés")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("athr-i3-etp1", "221-10", "prises-en-charge", "ETP du patient athéromateux", "multiple", 2,
    "Patient coronarien en atelier d’ETP : compétences à acquérir ?",
    ["Reconnaître une douleur thoracique d’alerte", "Appeler le 15", "Marche régulière"],
    ["Artères", "Patient"],
    "ETP",
    "L’éducation thérapeutique aide le patient à comprendre sa maladie, à adhérer au traitement, à modifier son mode de vie (sevrage tabagique, marche régulière, alimentation) et à reconnaître les signes d’alerte (douleur thoracique : appel du 15).",
    CEMV, saisie=multiple("+Reconnaître une douleur thoracique d’alerte", "+Appeler le 15", "+Marche régulière", "Arrêter de lui-même les antiagrégants", "Reprendre le tabac en cas de stress")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("athr-n3-pec1", "221-09", "prises-en-charge", "Polyathéromateux : prise en charge", "multiple", 2,
    "Patient polyathéromateux : mesures thérapeutiques recommandées ?",
    ["Antiagrégant plaquettaire au long cours", "Statine à forte dose", "Arrêt du tabac"],
    ["Artères", "Risque"],
    "Polyathérome",
    "Polyathéromateux = très haut risque cardiovasculaire : contrôle de tous les facteurs de risque (arrêt du tabac, activité physique, régime), antiagrégant plaquettaire au long cours, statine forte dose avec cible LDL-c < 0,55 g/L (1,4 mmol/L, ESC) — la HAS 2017 retient encore < 0,70 g/L —, puis ézétimibe puis anti-PCSK9 si besoin ; IEC ; chez le diabétique de type 2 avec maladie cardiovasculaire avérée : agoniste du GLP-1 ou iSGLT2.",
    ESC, saisie=multiple("+Antiagrégant plaquettaire au long cours", "+Statine à forte dose", "+Arrêt du tabac", "Anticoagulant oral au long cours", "Repos strict")))
C(Carte("athr-n3-etp1", "221-10", "prises-en-charge", "Éducation thérapeutique de l’athéromateux", "multiple", 2,
    "Patient athéromateux : objectifs de l’éducation thérapeutique ?",
    ["Reconnaître une douleur thoracique d’alerte", "Surveiller ses pieds", "Adhérer au traitement", "Arrêter le tabac"],
    ["Éducation", "Patient"],
    "ETP",
    "L’éducation thérapeutique aide le patient à comprendre sa maladie, à adhérer au traitement, à modifier son mode de vie (sevrage tabagique, alimentation, activité physique), à surveiller ses pieds (artériopathie, diabète), à reconnaître les signes d’alerte (douleur thoracique, déficit neurologique) ; objectifs partagés, séances individuelles ou collectives.",
    CEMV, saisie=multiple("+Reconnaître une douleur thoracique d’alerte", "+Surveiller ses pieds", "+Adhérer au traitement", "+Arrêter le tabac", "Arrêter l’antiagrégant de sa propre initiative", "Reprendre le tabac à doses réduites")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("athr-o3-ldl1", "221-09", "seuils", "Polyathéromateux : cible de LDL", "match", 2,
    "Associer chaque référentiel à sa cible de LDL-c chez le polyathéromateux",
    ["Appariement"],
    ["Cholestérol", "Cible"],
    "Cibles",
    "Polyathéromateux = très haut risque cardiovasculaire : cible LDL-c < 0,55 g/L (1,4 mmol/L) et réduction ≥ 50 % selon l’ESC ; la HAS 2017 retient encore < 0,70 g/L chez le patient à très haut risque ; stratégie : statine forte dose, puis ézétimibe, puis anti-PCSK9 si besoin.",
    ESC, saisie=appariement(("ESC très haut risque", "< 0,55 g/L"), ("HAS 2017 très haut risque", "< 0,70 g/L"), ("Statine insuffisante", "Ajout d’ézétimibe"), ("Cible non atteinte sous statine et ézétimibe", "Anti-PCSK9"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("athr-u3-ini1", "221-03", "mecanismes", "Athérome : début", "unique", 2,
    "Athérome : âge d’apparition des premières stries lipidiques ?",
    ["Enfance"],
    ["Artère", "Âge"],
    "Début",
    "Prévalence de l’athérome : stries lipidiques dès l’enfance et l’adolescence, plaques infracliniques très fréquentes chez l’adulte (carotides, coronaires, calcifications), atteinte souvent polyvasculaire (rechercher les autres territoires) ; la maladie athéromateuse est la première cause de mortalité cardiovasculaire.",
    CEMV, saisie=unique("+Enfance", "Après 60 ans", "Après la ménopause seulement", "Après le premier infarctus")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-221-01", "221-07", "imagerie", "Athérome", "unique", 6,
    "Quelle artère coronaire a le segment le plus grave s’il se bouche ?",
    ["Tronc commun gauche"],
    ["Deux tiers du myocarde", "Pontage ou stent"],
    "Anatomie",
    "Sus-décalage en aVR avec sous-décalage diffus.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Tronc commun gauche", "Circonflexe distale", "Diagonale", "Rétroventriculaire")))
C(Carte("v70-221-02", "221-07", "etiologies", "Athérome", "unique", 7,
    "HTA résistante d’un fumeur athéromateux : quelle artère viser ?",
    ["Rénale"],
    ["Ostium", "Souffle abdominal"],
    "Anatomie",
    "La dysplasie fibromusculaire, elle, touche la femme jeune.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Rénale", "Splénique", "Fémorale", "Hépatique")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-221-03", "221-01", "mecanismes", "Athérome", "unique", 7,
    "Athérome : quelle cellule devient spumeuse en captant le LDL oxydé ?",
    ["Macrophage"],
    ["Récepteurs scavengers", "Strie lipidique"],
    "Mécanisme",
    "Les cellules musculaires lisses en donnent aussi une partie.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Macrophage", "Plaquette", "Fibroblaste", "Mastocyte")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-221-04", "221-01", "mecanismes", "Athérome", "unique", 7,
    "Plaque d’athérome vulnérable : quel aspect ?",
    ["Chape mince, cœur lipidique"],
    ["Macrophages nombreux", "Rupture"],
    "Mécanisme",
    "Sténose souvent modérée.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Chape mince, cœur lipidique", "Chape épaisse fibreuse", "Calcification massive", "Strie sans lipides")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-221-05", "221-04", "sante-publique", "Athérome", "unique", 7,
    "France : première cause de mortalité, tous sexes confondus ?",
    ["Cancers"],
    ["Puis maladies cardiovasculaires", "Femmes : écart plus faible"],
    "Santé publique",
    "≈ 170 000 décès par an.",
    ("Santé publique France · Maladies cardiovasculaires et accident vasculaire cérébral", "https://www.santepubliquefrance.fr"), saisie=unique("+Cancers", "AVC", "Accidents", "Infections")))
C(Carte("v70-221-06", "221-05", "mecanismes", "Athérome", "unique", 7,
    "Plaque rompue : que se passe-t-il aussitôt ?",
    ["Thrombose"],
    ["Contact du cœur lipidique et du sang", "SCA"],
    "Mécanisme",
    "Antiagrégants.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Thrombose", "Spasme isolé", "Dilatation", "Régression")))
C(Carte("v71-221-01", "221-04", "sante-publique", "Devant le cœur", "unique", 1,
    "Quelle famille de maladies tue le plus en France depuis 2004 ?",
    ["Cancers"],
    ["Devant les maladies cardiovasculaires", "Tabac"],
    "Famille",
    "Chez la femme, le cœur et les vaisseaux restent devant.",
    ("Santé publique France · Maladies cardiovasculaires et accident vasculaire cérébral", "https://www.santepubliquefrance.fr"), saisie=unique("+Cancers", "Maladies infectieuses", "Suicides", "Accidents de la route")))
C(Carte("v71-221-02", "221-01", "mecanismes", "Sous l’endothélium", "unique", 1,
    "Dépôt lipidique et chape fibreuse : dans quelle tunique de l’artère siègent-ils ?",
    ["Intima"],
    ["Entre endothélium et limitante élastique interne", "Épaississement progressif"],
    "Tunique",
    "Elle est bordée par la limitante élastique interne.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Intima", "Média", "Adventice", "Vasa vasorum")))
C(Carte("v71-221-03", "221-01", "mecanismes", "Un éboueur débordé", "unique", 2,
    "Monocyte entré dans la paroi artérielle, gorgé de LDL oxydé : quelle cellule est-il devenu ?",
    ["Macrophage"],
    ["Récepteurs éboueurs", "Stries lipidiques"],
    "Cellule",
    "Ses récepteurs éboueurs ne se saturent pas.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Macrophage", "Fibroblaste", "Lymphocyte B", "Mastocyte")))
C(Carte("v71-221-04", "221-07", "etiologies", "Un souffle à l’ombilic", "unique", 7,
    "OAP flash et trois antihypertenseurs, créatinine montée sous IEC : quelle artère imager ?",
    ["L’artère rénale"],
    ["Souffle abdominal", "Sténose"],
    "Artère",
    "L’angioplastie se discute dans ces formes instables.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+L’artère rénale", "L’artère mésentérique", "L’artère sous-clavière", "L’artère carotide")))
C(Carte("v71-221-05", "221-02", "signes", "Où l’athérome bouche le plus", "unique", 7,
    "AOMI : quel territoire touche-t-elle par définition ?",
    ["Membres inférieurs"],
    ["Claudication", "IPS"],
    "Territoire",
    "Le tabac en est le premier facteur.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Membres inférieurs", "Membres supérieurs", "Mésentère", "Cou")))
C(Carte("v71-221-06", "221-07", "imagerie", "L’artère qui vole", "unique", 6,
    "Vol vertébral : quel vaisseau est rétréci ?",
    ["Artère sous-clavière proximale"],
    ["Côté gauche surtout", "Asymétrie tensionnelle"],
    "Vaisseau",
    "L’effort du bras provoque alors un vertige.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Artère sous-clavière proximale", "Artère carotide externe", "Artère humérale distale", "Artère vertébrale distale")))
C(Carte("v71-221-07", "221-07", "complications", "Le segment des veuves", "unique", 6,
    "Interventriculaire antérieure et circonflexe : de quel segment naissent-elles ?",
    ["Tronc commun gauche"],
    ["Mort subite possible", "Pontage souvent discuté"],
    "Segment",
    "Une sténose de 50 % y est déjà significative.",
    ("Collège des enseignants de médecine vasculaire et de cardiologie · Référentiel, item 221 Athérome", "https://www.cemv.fr"), saisie=unique("+Tronc commun gauche", "Coronaire droite moyenne", "Première diagonale", "Marginale du bord gauche")))
