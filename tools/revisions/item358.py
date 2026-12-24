"""Item 358 · Pancréatite aiguë."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org")
ATL = ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779")
IAP = ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063")

LOT = Lot(items=[358], theme={358: "gastro"}, icone={358: "stomach"}, etiquette={358: "Pancréatite aiguë"})
C = LOT.cartes.append

C(Carte("panc-def", "358-01", "maladies", "Définition de la pancréatite aiguë", "single", 1,
    "Combien de critères faut-il pour retenir une pancréatite aiguë ?",
    ["2 critères sur 3"],
    ["Atlanta 2012", "Lipase > 3N"],
    "Définition",
    "La pancréatite aiguë est une inflammation aiguë du pancréas. Diagnostic (classification d’Atlanta révisée 2012) : 2 critères sur 3, douleur pancréatique typique, lipasémie > 3 fois la normale, imagerie caractéristique. Avec une douleur typique et une lipase > 3N, aucune imagerie n’est nécessaire au diagnostic. On distingue la forme œdémateuse interstitielle (80 %) et la forme nécrosante.",
    ATL, saisie=unique("+2 critères sur 3", "1 critère sur 3", "Les 3 critères", "4 critères sur 5")))
C(Carte("panc-gravite-immediate", "358-02", "signes", "Gravité immédiate", "multi", 1,
    "Signes de gravité immédiate d’une pancréatite aiguë ?",
    ["Défaillance d’organe : choc, détresse respiratoire, oligurie, confusion"],
    ["Réanimation", "SIRS"],
    "Gravité immédiate",
    "La gravité immédiate repose sur la recherche de défaillances d’organes : hémodynamique (hypotension, choc), respiratoire (polypnée, désaturation, SDRA), rénale (oligurie, créatinine élevée), neurologique (confusion). Elle impose une prise en charge en soins intensifs ou réanimation. Le terrain (âge > 80 ans, obésité, comorbidités) et un SIRS persistant sont aussi des facteurs de gravité. Le taux de lipase n’est pas un marqueur de gravité.",
    CDU, saisie=multiple("+Hypotension artérielle", "+Désaturation en oxygène", "+Oligurie", "+Confusion", "Lipase à 20 fois la normale", "Douleur épigastrique intense")))
C(Carte("panc-diag", "358-03", "signes", "Douleur pancréatique et lipase", "truefalse", 1,
    "Diagnostic de pancréatite aiguë : vrai ou faux ?",
    ["Douleur épigastrique transfixiante, position antalgique, lipase > 3N"],
    ["Amylase abandonnée", "Chien de fusil"],
    "Diagnostic",
    "Douleur pancréatique : épigastrique ou de l’hypochondre droit, brutale, intense, transfixiante (irradiant dans le dos), permanente, soulagée par l’antéflexion (chien de fusil), souvent avec nausées et vomissements. Biologie : lipasémie > 3N dans les 48 premières heures ; son taux n’est corrélé ni à la gravité ni à la cause. L’amylasémie n’est plus recommandée. La lipase peut être élevée dans d’autres situations (insuffisance rénale, perforation, infarctus mésentérique).",
    CDU, saisie=vrai_faux("V La douleur irradie classiquement dans le dos | La douleur irradie classiquement dans la fosse iliaque droite", "V La lipase doit dépasser 3 fois la normale | La lipase doit dépasser 1,5 fois la normale", "F Le taux de lipase prédit la gravité | Le taux de lipase ne prédit pas la gravité", "F L’amylasémie reste l’examen de référence | La lipasémie est l’examen de référence")))
C(Carte("panc-differentiel", "358-04", "maladies", "Diagnostic différentiel des douleurs abdominales", "multi", 2,
    "Diagnostics différentiels à éliminer devant une douleur épigastrique aiguë ?",
    ["Ulcère perforé, infarctus inférieur, infarctus mésentérique, cholécystite, rupture d’anévrisme"],
    ["ECG", "Pneumopéritoine"],
    "Différentiel",
    "Devant une douleur épigastrique aiguë, éliminer : perforation d’ulcère (pneumopéritoine, peut élever la lipase), infarctus du myocarde inférieur (ECG systématique), ischémie mésentérique, cholécystite et angiocholite, occlusion haute, rupture ou fissuration d’anévrisme de l’aorte, colique néphrétique, pneumopathie de la base. Le scanner est utile en cas de doute diagnostique.",
    CDU, saisie=multiple("+Ulcère gastroduodénal perforé", "+Infarctus du myocarde inférieur", "+Ischémie mésentérique", "+Fissuration d’anévrisme de l’aorte", "Migraine abdominale de l’adulte", "Hernie hiatale non compliquée")))
C(Carte("panc-infection", "358-05", "complications", "Infection de nécrose", "single", 3,
    "Fièvre au 15e jour d’une pancréatite nécrosante, gaz dans la nécrose : diagnostic ?",
    ["Infection de la nécrose pancréatique"],
    ["Bulles de gaz", "Ponction"],
    "Complication",
    "L’infection de nécrose survient en général après la première semaine (2 à 4 semaines) : fièvre, sepsis, aggravation clinique ou défaillance d’organe secondaire. Le scanner peut montrer des bulles de gaz dans la nécrose ; une ponction guidée (examen direct et culture) se discute en cas de doute. Germes digestifs surtout (translocation). Antibiothérapie adaptée, drainage différé si possible. Pas d’antibioprophylaxie systématique de la nécrose stérile.",
    IAP, saisie=unique("+Infection des coulées", "Pseudokyste non compliqué", "Thrombose portale isolée", "Récidive de lithiase biliaire")))
C(Carte("panc-biliaire-bio", "358-06", "biologie", "Arguments biologiques pour une origine biliaire", "single", 2,
    "Quel argument biologique précoce oriente vers une pancréatite biliaire ?",
    ["ALAT > 3N dans les 48 premières heures"],
    ["Pic transitoire", "Lithiase"],
    "Biologie",
    "Une élévation précoce et transitoire des ALAT au-delà de 3 fois la normale dans les 48 premières heures est très évocatrice d’une origine biliaire (migration lithiasique). Autres arguments : femme, âge > 50 ans, lithiase vésiculaire à l’échographie, cholestase ou ictère. Les transaminases normales n’éliminent pas la cause biliaire.",
    CDU, saisie=unique("+ALAT > 3N précoces", "Lipase précoce > 10N", "Triglycérides", "CRP > 150 mg/L")))
C(Carte("panc-imagerie", "358-07", "imagerie", "Imagerie de la pancréatite aiguë", "match", 2,
    "Associe chaque examen d’imagerie à son objectif.",
    ["Échographie précoce : lithiase ; scanner 72-96 h : gravité ; scanner immédiat si doute"],
    ["Balthazar", "Bili-IRM"],
    "Imagerie",
    "Échographie abdominale dès l’admission : rechercher une lithiase vésiculaire (cause biliaire). Scanner injecté immédiat seulement en cas de doute diagnostique. Scanner injecté à 72-96 heures pour évaluer la gravité (nécrose, score de Balthazar ou CTSI) : la nécrose n’est pas visible plus tôt. Bili-IRM ou écho-endoscopie pour rechercher une microlithiase ou une cause tumorale lorsque le bilan initial est négatif.",
    CDU, saisie=appariement(("Échographie à l’admission", "Recherche de lithiase vésiculaire"), ("Scanner injecté à 72-96 heures", "Évaluation de la nécrose et de la gravité"), ("Scanner immédiat", "Doute diagnostique"), ("Écho-endoscopie à distance", "Pancréatite sans cause retrouvée"))))
C(Carte("panc-gravite", "358-08", "scores", "Éléments de gravité", "multi", 2,
    "Éléments prédictifs d’une pancréatite aiguë grave ?",
    ["Défaillance d’organe persistante, SIRS persistant, CRP > 150 à 48 h, âge, obésité, nécrose étendue"],
    ["48 heures", "CTSI"],
    "Gravité",
    "Gravité (Atlanta 2012) : forme sévère si défaillance d’organe persistante plus de 48 heures ; modérément sévère si défaillance transitoire ou complication locale. Facteurs prédictifs : terrain (âge > 80 ans, obésité IMC > 30, comorbidités), SIRS persistant, CRP > 150 mg/L à 48 heures, score CTSI élevé au scanner (nécrose étendue). Le score de Ranson n’est plus recommandé en pratique (référence encore citée dans certains supports).",
    ATL, saisie=multiple("+Défaillance d’organe persistant plus de 48 heures", "+CRP supérieure à 150 mg/L à 48 heures", "+Obésité", "+Nécrose étendue au scanner", "Lipase à 50 fois la normale", "Âge de 30 ans")))
C(Carte("panc-tdm-necrose", "358-09", "imagerie", "Scanner d’une pancréatite nécrosante", "single", 3,
    "Scanner injecté à J4 : zones pancréatiques non rehaussées. Signification ?",
    ["Nécrose pancréatique"],
    ["Défaut de rehaussement", "CTSI"],
    "Scanner",
    "Au scanner injecté (temps portal), la nécrose pancréatique se traduit par des zones parenchymateuses non rehaussées par le produit de contraste ; la nécrose peut aussi toucher la graisse péripancréatique (coulées de nécrose). Le score CTSI associe l’inflammation et les collections (Balthazar) au pourcentage de nécrose (< 30 %, 30-50 %, > 50 %). Des bulles de gaz évoquent une infection.",
    CDU, saisie=unique("+Nécrose pancréatique", "Pancréas normal", "Adénocarcinome pancréatique", "Pancréatite chronique calcifiante")))
C(Carte("panc-causes", "358-10", "etiologies", "Deux principales causes", "multi", 1,
    "Deux principales causes de pancréatite aiguë en France ?",
    ["Lithiase biliaire et alcool"],
    ["80 %", "Femme / homme"],
    "Étiologies",
    "Les deux causes principales (environ 80 % des cas) sont la lithiase biliaire (migration d’un calcul, souvent femme de plus de 50 ans) et l’alcool (consommation chronique importante, souvent homme de 40 ans, la pancréatite aiguë révélant souvent une pancréatite chronique). Les autres causes sont à rechercher en l’absence de ces deux causes.",
    CDU, saisie=multiple("+Lithiase biliaire", "+Alcool", "Hypercalcémie", "Médicament", "Hypertriglycéridémie", "Tumeur pancréatique")))
C(Carte("panc-autres-causes", "358-11", "etiologies", "Autres causes de pancréatite aiguë", "multi", 2,
    "Autres causes de pancréatite aiguë à rechercher ?",
    ["Hypertriglycéridémie, hypercalcémie, médicaments, CPRE, tumeur, auto-immune, génétique"],
    ["Triglycérides > 10 g/L", "Après 50 ans"],
    "Étiologies",
    "Autres causes : post-CPRE, hypertriglycéridémie (> 10 g/L ou 11 mmol/L), hypercalcémie (hyperparathyroïdie), médicaments (azathioprine, valproate, œstrogènes, diurétiques, gliptines, etc.), tumeurs du pancréas (adénocarcinome, TIPMP) surtout après 50 ans, pancréatite auto-immune, causes génétiques, traumatisme, infections (oreillons, CMV), pancreas divisum (discuté). Une pancréatite inexpliquée après 50 ans impose de rechercher une tumeur.",
    CDU, saisie=multiple("+Hypertriglycéridémie supérieure à 10 g/L", "+Hyperparathyroïdie primaire", "+Azathioprine", "+Tumeur intracanalaire papillaire et mucineuse", "Hypokaliémie", "Hypothyroïdie")))
C(Carte("panc-symptomatique", "358-12", "prises-en-charge", "Traitement symptomatique", "truefalse", 2,
    "Traitement symptomatique de la pancréatite aiguë : vrai ou faux ?",
    ["Remplissage, analgésie multimodale dont morphiniques, renutrition orale ou entérale précoce"],
    ["Pas d’antibioprophylaxie", "Sonde nasogastrique"],
    "Symptomatique",
    "Hospitalisation ; réhydratation intraveineuse (cristalloïdes, de préférence Ringer lactate, sans excès) ; analgésie multimodale avec morphiniques si besoin ; reprise alimentaire orale précoce dès que la douleur le permet ; en cas de forme sévère, nutrition entérale par sonde nasogastrique ou nasojéjunale préférée à la parentérale ; pas d’antibioprophylaxie ; aspiration gastrique seulement si vomissements incoercibles ou occlusion ; prévention de la thrombose ; réanimation si défaillance d’organe.",
    IAP, saisie=vrai_faux("V Les morphiniques sont autorisés | Les morphiniques sont interdits", "V La nutrition entérale est préférée à la parentérale | La nutrition parentérale est préférée à l’entérale", "F Une antibioprophylaxie est systématique dans les formes nécrosantes | Une antibioprophylaxie n’est pas systématique dans les formes nécrosantes", "F Un jeûne prolongé est nécessaire jusqu’à normalisation de la lipase | L’alimentation reprend sans attendre la normalisation de la lipase")))
C(Carte("panc-biliaire-pec", "358-13", "prises-en-charge", "Prise en charge d’une pancréatite biliaire", "match", 3,
    "Associe chaque situation de pancréatite biliaire au traitement.",
    ["Angiocholite : CPRE urgente ; forme bénigne : cholécystectomie au même séjour"],
    ["Sphinctérotomie", "Récidive"],
    "Pancréatite biliaire",
    "Pancréatite biliaire : CPRE avec sphinctérotomie endoscopique en urgence en cas d’angiocholite associée (ou d’obstacle biliaire persistant avec ictère) ; pas de CPRE systématique sinon. Cholécystectomie pour prévenir la récidive : au cours de la même hospitalisation pour une forme bénigne ; à distance (après régression des collections, souvent après 6 semaines) pour une forme sévère. Sphinctérotomie seule si contre-indication chirurgicale.",
    CDU, saisie=appariement(("Angiocholite associée", "CPRE et sphinctérotomie urgentes"), ("Forme bénigne", "Cholécystectomie au cours du même séjour"), ("Forme sévère avec collections", "Cholécystectomie différée"), ("Patient inopérable", "Sphinctérotomie endoscopique seule"))))
C(Carte("panc-necrose-pec", "358-14", "prises-en-charge", "Prise en charge de la nécrose", "order", 3,
    "Classe la stratégie step-up devant une nécrose infectée.",
    ["Antibiotiques, attente de l’enkystement, drainage percutané ou endoscopique, nécrosectomie si échec"],
    ["4 semaines", "Walled-off necrosis"],
    "Coulées de nécrose",
    "Les coulées de nécrose stériles et asymptomatiques ne se drainent pas. Nécrose infectée : antibiothérapie adaptée, puis stratégie step-up : attendre si possible l’enkystement (nécrose organisée, environ 4 semaines), drainage endoscopique transgastrique (écho-endoscopie) ou radiologique percutané, puis nécrosectomie endoscopique ou chirurgicale mini-invasive en cas d’échec. La chirurgie ouverte précoce est évitée (mortalité élevée).",
    IAP, saisie=ordre("Antibiothérapie adaptée", "Attente de l’enkystement", "Drainage endoscopique ou percutané", "Nécrosectomie si échec")))
C(Carte("panc-pronostic", "358-15", "sante-publique", "Pronostic de la pancréatite aiguë", "match", 3,
    "Associe chaque forme de pancréatite à sa mortalité approximative.",
    ["Bénigne : < 1-2 % ; sévère avec défaillance persistante : 20-30 %"],
    ["80 % bénignes", "Deux pics de décès"],
    "Pronostic",
    "Environ 80 % des pancréatites aiguës sont bénignes (œdémateuses) avec une mortalité très faible (< 1-2 %). Les formes sévères (défaillance d’organe persistante) représentent environ 20 % des cas avec une mortalité de 20 à 30 %. Deux pics de mortalité : précoce (défaillance multiviscérale, première semaine) et tardif (infection de nécrose).",
    CDU, saisie=appariement(("Forme bénigne œdémateuse", "Moins de 2 % de décès"), ("Forme sévère avec défaillance persistante", "20 à 30 % de décès"), ("Décès précoces", "Défaillance multiviscérale"), ("Décès tardifs", "Infection de nécrose"))))
C(Carte("panc-tardives", "358-16", "complications", "Complications tardives", "multi", 2,
    "Complications tardives d’une pancréatite aiguë ?",
    ["Pseudokyste, insuffisance pancréatique exocrine ou endocrine"],
    ["Collection organisée", "Glycémie"],
    "Complications tardives",
    "Les deux principales complications tardives sont les pseudokystes (collections liquidiennes organisées persistant au-delà de 4 semaines, compliquées de compression, infection, hémorragie, rupture) et l’insuffisance pancréatique (diabète, insuffisance exocrine), surtout après une nécrose étendue. Autres : sténoses biliaires ou digestives, thromboses veineuses spléniques ou portales, faux anévrismes.",
    CDU, saisie=multiple("+Pseudokyste pancréatique", "+Diabète", "+Insuffisance pancréatique exocrine", "Cancer du pancréas", "Cirrhose biliaire", "Hyperthyroïdie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "panc-diag": "pa-tableau",
    "panc-causes": "pa-causes",
    "panc-def": "edn-358-01-v58",
    "panc-gravite-immediate": "lot-358-02",
    "panc-differentiel": "lot-358-04",
    "panc-infection": "lot-358-05",
    "panc-biliaire-bio": "lot-358-06",
    "panc-imagerie": "lot-358-07",
    "panc-gravite": "lot-358-08",
    "panc-autres-causes": "lot-358-11",
    "panc-symptomatique": "lot-358-12",
    "panc-biliaire-pec": "lot-358-13",
    "panc-necrose-pec": "lot-358-14",
    "panc-pronostic": "lot-358-15",
    "panc-tardives": "lot-358-16"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("panc-v-grav", "358-02", "complications", "Gravité immédiate de la pancréatite", "single", 6,
    "Pancréatite aiguë, SpO2 88 %, créatinine qui monte malgré remplissage. Orientation ?",
    ["Réanimation"],
    ["Défaillance", "Organe", "Surveillance continue"],
    "Gravité immédiate",
    "Gravité immédiate : défaillance d’organe (choc, détresse respiratoire, insuffisance rénale), SIRS persistant, terrain (âge, obésité, comorbidités). Hospitalisation en réanimation ou soins intensifs. Le scanner à l’admission ne sert pas à évaluer la gravité.",
    ATL, saisie=unique("+Réanimation", "Cholangio-IRM différée", "Sortie avec antalgiques", "Scanner à J7")))
C(Carte("panc-v-lipase", "358-03", "biologie", "Lipase dans la pancréatite", "single", 6,
    "Seuil de lipasémie pour le diagnostic de pancréatite aiguë ?",
    ["3 fois la normale"],
    ["Enzyme", "Multiplication", "Sans amylase"],
    "Avec la douleur typique",
    "Diagnostic de pancréatite aiguë : douleur épigastrique typique (transfixiante, irradiant dans le dos, position antalgique en chien de fusil) et lipasémie > 3 fois la normale. Imagerie seulement si doute diagnostique. Le taux de lipase n’est pas corrélé à la gravité.",
    CDU, saisie=unique("+3 fois la normale", "2 fois la normale", "10 fois la normale", "Normale haute")))
C(Carte("panc-v-ddx", "358-04", "maladies", "Diagnostic différentiel de la douleur épigastrique", "single", 6,
    "Douleur épigastrique, lipase normale, sus-décalage ST en DII, DIII, aVF ?",
    ["Infarctus inférieur"],
    ["Coronaire", "Troponine", "Piège"],
    "Électrocardiogramme",
    "Diagnostics différentiels d’une douleur épigastrique aiguë : infarctus du myocarde inférieur (ECG systématique), ulcère perforé (pneumopéritoine), infarctus mésentérique, colique hépatique, cholécystite, dissection aortique, rupture d’anévrisme.",
    CDU, saisie=unique("+Infarctus inférieur", "Pancréatite aiguë", "Ulcère perforé", "Colique hépatique")))
C(Carte("panc-v-scan", "358-07", "imagerie", "Imagerie de la pancréatite", "truefalse", 6,
    "Imagerie de la pancréatite aiguë : vrai ou faux ?",
    ["Échographie précoce, scanner à 72 h"],
    ["Délai", "Vésicule", "Nécrose"],
    "Chaque examen son but",
    "Échographie précoce : recherche d’une lithiase vésiculaire (cause). Scanner injecté à 72-96 h : évaluation de la nécrose et de la gravité (score CTSI). Scanner immédiat seulement si doute diagnostique. Cholangio-IRM ou écho-endoscopie si cause non trouvée.",
    IAP, saisie=vrai_faux("V Le scanner d’évaluation se fait vers 72-96 h | Le scanner d’évaluation se fait à l’admission",
                          "V L’échographie précoce recherche une lithiase | L’échographie précoce évalue la nécrose",
                          "F Un scanner d’admission évalue bien la nécrose | Un scanner d’admission sous-estime la nécrose")))
C(Carte("panc-v-cause", "358-10", "etiologies", "Causes de pancréatite", "single", 6,
    "Pancréatite chez une femme non buveuse, cytolyse transitoire : cause ?",
    ["Lithiase biliaire"],
    ["Vésicule", "Migration", "Échographie"],
    "Cytolyse précoce",
    "Deux principales causes de pancréatite aiguë en France : lithiase biliaire (femme, cytolyse transitoire précoce, échographie) et alcool (homme, consommation chronique). Autres : hypertriglycéridémie, hypercalcémie, médicaments, post-CPRE, tumeur, causes génétiques.",
    CDU, saisie=unique("+Lithiase biliaire", "Alcool", "Triglycérides", "Médicament")))
C(Carte("panc-w-grav-sirs", "358-02", "signes", "Gravité de la pancréatite", "single", 6,
    "Pancréatite aiguë : signe de gravité immédiate ?",
    ["Défaillance d’organe"],
    ["Rein", "Poumon", "Hémodynamique"],
    "Atteinte systémique",
    "La gravité immédiate est liée aux défaillances d’organes (hémodynamique, respiratoire, rénale) ; une défaillance persistante au-delà de 48 h définit une pancréatite grave.",
    ATL, saisie=unique("+Défaillance d’organe", "Lipase à 10 N", "Douleur intense", "Âge > 40 ans")))
C(Carte("panc-w-diag-lipase", "358-03", "biologie", "Diagnostic de la pancréatite", "single", 6,
    "Seuil de lipase affirmant le diagnostic avec une douleur typique ?",
    ["Plus de 3 fois la normale"],
    ["Enzyme", "Seuil", "Diagnostic"],
    "Critère biologique",
    "Diagnostic : douleur typique et lipase > 3 N ; l’imagerie n’est nécessaire qu’en cas de doute. Le taux de lipase n’est pas corrélé à la gravité.",
    IAP, saisie=unique("+Plus de 3 fois la normale", "Au-dessus de la normale", "10 fois la normale", "Le taux n’a pas de seuil diagnostique")))
C(Carte("panc-w-ddx", "358-04", "maladies", "Diagnostic différentiel", "single", 6,
    "Douleur épigastrique, lipase à 2 N, pneumopéritoine au scanner : diagnostic ?",
    ["Ulcère perforé"],
    ["Air libre", "Chirurgie", "Perforation"],
    "Différentiel chirurgical",
    "Une lipase modérément élevée peut accompagner une perforation d’ulcère, une ischémie mésentérique, une occlusion ; le scanner redresse le diagnostic.",
    CDU, saisie=unique("+Ulcère perforé", "Pancréatite aiguë", "Cholécystite", "Colique néphrétique droite simple")))
C(Carte("panc-w-img-delai", "358-07", "imagerie", "Imagerie de la pancréatite", "single", 6,
    "Pancréatite aiguë : délai optimal du scanner pour évaluer la nécrose ?",
    ["72 à 96 heures"],
    ["Nécrose", "Délai", "Score"],
    "Évaluation différée",
    "Le scanner injecté est réalisé à 72-96 h pour évaluer la nécrose, sous-estimée avant 48 h (score CTSI) ; précoce seulement en cas de doute diagnostique. L’échographie initiale recherche une lithiase biliaire.",
    IAP, saisie=unique("+72 à 96 heures", "Dans la première heure", "Après 3 mois", "Pas de scanner nécessaire")))
C(Carte("panc-w-cause-alcool", "358-10", "etiologies", "Causes de pancréatite", "single", 6,
    "Pancréatite aiguë, échographie et bili-IRM sans lithiase, chez un homme : cause la plus fréquente ?",
    ["Alcool"],
    ["Consommation", "Chronique", "Toxique"],
    "Toxique",
    "Les deux principales causes sont la lithiase biliaire et l’alcool ; puis hypertriglycéridémie, hypercalcémie, médicaments, post-CPRE, tumeur.",
    CDU, saisie=unique("+Alcool", "Hypercalcémie", "Médicament", "Tumeur intracanalaire papillaire mucineuse")))
C(Carte("panc-w-def", "358-01", "maladies", "Définition de la pancréatite", "single", 6,
    "Pancréatite aiguë : définition ?",
    ["Inflammation brutale du pancréas"],
    ["Autodigestion", "Enzymes", "Glande"],
    "Mécanisme",
    "La pancréatite aiguë est une inflammation aiguë du pancréas par activation intrapancréatique des enzymes ; formes œdémateuses (bénignes) ou nécrosantes.",
    ATL, saisie=unique("+Inflammation brutale du pancréas", "Cancer du pancréas", "Fibrose du pancréas", "Diabète de type 1")))
C(Carte("panc-w-grav-crp", "358-08", "biologie", "Gravité de la pancréatite", "single", 6,
    "Pancréatite aiguë : marqueur biologique de gravité à 48 h ?",
    ["CRP supérieure à 150 mg/L"],
    ["Inflammation", "48 heures", "Nécrose"],
    "Marqueur de nécrose",
    "Une CRP > 150 mg/L à 48 h est associée à une pancréatite nécrosante ; scores de gravité : SIRS persistant, défaillance d’organe, CTSI au scanner.",
    IAP, saisie=unique("+CRP supérieure à 150 mg/L", "Lipase très élevée", "Amylase normale", "Hypoglycémie")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("panc-y-ur1", "358-02", "signes", "Défaillances d’organe", "multi", 4,
    "Pancréatite aiguë : défaillances d’organe signant la gravité immédiate ?",
    ["Hypotension persistante", "Créatinine élevée avec oligurie", "Hypoxémie avec polypnée"],
    ["Hémodynamique", "Rein", "SpO2", "Organe"],
    "Défaillance",
    "La gravité immédiate repose sur les défaillances d’organe : hémodynamique (hypotension, choc), respiratoire (hypoxémie, polypnée), rénale (oligurie, créatinine élevée), neurologique. Une défaillance persistant au-delà de 48 h définit la pancréatite grave.",
    CDU, saisie=multiple("+Hypotension persistante", "+Créatinine élevée avec oligurie", "+Hypoxémie avec polypnée", "Lipase à 10 fois la normale", "Douleur épigastrique transfixiante")))
C(Carte("panc-y-ur2", "358-02", "seuils", "Défaillance persistante", "single", 5,
    "Durée d’une défaillance d’organe qui définit une pancréatite aiguë grave ?",
    ["Plus de 48 heures"],
    ["Atlanta", "Persistante", "Durée"],
    "Classification",
    "Selon la classification d’Atlanta révisée, une défaillance d’organe persistant au-delà de 48 h définit la pancréatite aiguë grave ; transitoire (< 48 h), elle définit la forme modérément grave.",
    ATL, saisie=unique("+Plus de 48 heures", "Plus de 6 heures depuis l’admission", "Plus de 7 jours d’évolution", "Plus de 12 heures après la douleur")))
C(Carte("panc-y-ur3", "358-02", "prises-en-charge", "Évaluer la gravité", "truefalse", 5,
    "Évaluation de la gravité d’une pancréatite aiguë à l’admission : vrai ou faux ?",
    ["Vrai"],
    ["Scanner", "Enzyme", "Inflammation"],
    "Gravité",
    "La lipase ne mesure pas la gravité ; le scanner à l’admission sous-estime la nécrose (il se fait à 72-96 h) ; un SIRS persistant et les défaillances d’organe orientent vers une forme grave nécessitant des soins intensifs.",
    CDU, saisie=vrai_faux("V Le taux de lipase n’est pas un marqueur de gravité | Le taux de lipase est le meilleur marqueur de gravité",
                          "V Le scanner initial sous-estime la nécrose | Le scanner initial évalue au mieux la nécrose",
                          "V Un SIRS persistant est un facteur de gravité | Un SIRS persistant est un facteur de bon pronostic")))
C(Carte("panc-y-ur4", "358-02", "prises-en-charge", "Orientation du patient grave", "single", 5,
    "Pancréatite aiguë avec polypnée et défaillance neurologique : orientation ?",
    ["Soins intensifs ou réanimation"],
    ["Surveillance", "Défaillance", "Unité"],
    "Orientation",
    "Toute défaillance d’organe (respiratoire, hémodynamique, rénale, neurologique) impose une prise en charge en soins intensifs ou en réanimation, avec remplissage guidé et surveillance rapprochée.",
    CDU, saisie=unique("+Soins intensifs ou réanimation", "Retour à domicile avec antalgiques", "Hospitalisation en chirurgie digestive", "Cholécystectomie en urgence immédiate")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("panc-u-ecg", "358-04", "imagerie", "Douleur épigastrique", "single", 5,
    "Douleur épigastrique aiguë : examen à faire chez tous les patients ?",
    ["ECG"],
    ["Coronaire", "Inférieur", "Piège"],
    "Différentiel",
    "Devant une douleur épigastrique aiguë : ECG systématique (infarctus inférieur), lipase ; le scanner redresse le diagnostic en cas de doute (ulcère perforé, infarctus mésentérique, dissection, occlusion haute).",
    CDU, saisie=unique("+ECG", "Fibroscopie œsogastrique", "Coloscopie", "IRM lombaire")))
C(Carte("panc-u-lip", "358-04", "biologie", "Lipase non spécifique", "truefalse", 5,
    "Lipase et douleur abdominale : vrai ou faux ?",
    ["Lipase élevée sans pancréatite possible"],
    ["Seuil", "Perforation", "Scanner"],
    "Spécificité",
    "Un ulcère perforé, un infarctus mésentérique ou une occlusion haute peuvent élever la lipase, en général sous 3 N ; le seuil diagnostique de pancréatite est > 3 N ; le scanner tranche en cas de doute.",
    ATL, saisie=vrai_faux("V Un ulcère perforé peut élever la lipase | La lipase reste normale dans un ulcère perforé",
                          "V Le seuil diagnostique de pancréatite est supérieur à 3 N | Le seuil diagnostique de pancréatite est de 1,5 N",
                          "V Le scanner aide en cas de doute diagnostique | Le scanner est inutile en cas de doute")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("panc-j-et1", "358-10", "biologie", "Origine biliaire : ALAT", "single", 5,
    "Pancréatite aiguë : anomalie biologique précoce évocatrice d’origine biliaire ?",
    ["Cytolyse transitoire"],
    ["Transaminases", "Migration", "Lithiase"],
    "Argument",
    "Les deux principales causes de pancréatite aiguë en France sont la lithiase biliaire (femme, cytolyse transitoire précoce, lithiase vésiculaire à l’échographie) et l’alcool (homme, la pancréatite aiguë révélant souvent une pancréatite chronique) ; puis hypertriglycéridémie, hypercalcémie, médicaments, post-CPRE, tumeurs.",
    CDU, saisie=unique("+Cytolyse transitoire", "Hypocalcémie", "Hyperglycémie", "Hypernatrémie")))
C(Carte("panc-j-et2", "358-10", "imagerie", "Échographie biliaire", "single", 4,
    "Pancréatite aiguë : examen à faire d’emblée pour la cause ?",
    ["Échographie abdominale"],
    ["Vésicule", "Lithiase", "Premier"],
    "Examen",
    "L’échographie abdominale précoce recherche une lithiase vésiculaire, cause de la pancréatite biliaire.",
    ATL, saisie=unique("+Échographie abdominale", "IRM pancréatique", "Scanner à H0", "Coloscopie")))
C(Carte("panc-j-def1", "358-01", "seuils", "Lipase : seuil", "single", 3,
    "Pancréatite aiguë : seuil de lipasémie retenu ?",
    ["> 3 fois la normale"],
    ["Critère", "Enzyme", "Atlanta"],
    "Critère",
    "Pancréatite aiguë (classification d’Atlanta révisée 2012) : 2 critères sur 3 parmi douleur typique, lipasémie > 3 fois la normale, imagerie caractéristique.",
    ATL, saisie=unique("+> 3 fois la normale", "> 1,5 fois la normale", "> 10 fois la normale", "Normale")))
C(Carte("panc-j-def2", "358-01", "imagerie", "Scanner : délai", "single", 5,
    "Pancréatite aiguë certaine : délai du scanner pour la gravité ?",
    ["72 à 96 heures"],
    ["Nécrose", "Balthazar", "Différé"],
    "Délai",
    "Quand le diagnostic est certain, le scanner d’évaluation de la gravité (nécrose, score de Balthazar) est réalisé à 72-96 h, car la nécrose n’est pas visible avant ; plus tôt seulement en cas de doute diagnostique.",
    ATL, saisie=unique("+72 à 96 heures", "Dès l’admission", "À 3 semaines", "À 6 mois")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("panc-g-diag1", "358-03", "imagerie", "Pancréatite : scanner", "single", 6,
    "Douleur typique et lipase à 5N : scanner nécessaire au diagnostic ?",
    ["Non, critères déjà réunis"],
    ["Critères", "Imagerie"],
    "Indication",
    "Pancréatite aiguë = douleur typique + lipase > 3N (dans les 48 h) : le diagnostic est acquis sans imagerie ; le scanner est réservé au doute diagnostique, et à 72-96 h pour évaluer la gravité (score CTSI).",
    ATL, saisie=unique("+Non, critères déjà réunis", "Oui, dès l’admission", "Oui, avant la lipase", "Non, IRM en urgence")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("panc-d-grav1", "358-08", "scores", "Atlanta 2012", "single", 4,
    "Pancréatite aiguë sévère (Atlanta 2012) : critère ?",
    ["Défaillance d’organe > 48 h"],
    ["Persistante", "Révisée"],
    "Gravité",
    "Atlanta 2012 : bénigne (ni défaillance ni complication), modérément sévère si défaillance transitoire (< 48 h) ou complication locale, sévère si défaillance d’organe persistante > 48 h. Gravité : SIRS persistant, CRP > 150 mg/L à 48 h, score CTSI élevé au scanner (à 72-96 h). Le score de Ranson n’est plus recommandé en pratique, référence encore citée dans certains supports.",
    ATL, saisie=unique("+Défaillance d’organe > 48 h", "Lipase supérieure à 3 fois la normale", "Douleur épigastrique transfixiante", "CRP à 50 mg/L à l’admission")))
C(Carte("panc-d-grav2", "358-08", "biologie", "CRP et pancréatite", "single", 5,
    "Pancréatite aiguë : seuil de CRP à 48 h signant la gravité ?",
    ["> 150 mg/L"],
    ["Inflammation", "Pronostic"],
    "Seuil",
    "CRP > 150 mg/L à 48 h : marqueur de pancréatite sévère.",
    ATL, saisie=unique("+> 150 mg/L", "> 5 mg/L dès l’admission", "> 20 mg/L à la sortie", "> 1 000 mg/L au 10e jour")))
C(Carte("panc-d-grav3", "358-08", "scores", "Ranson", "single", 5,
    "Score de Ranson : place actuelle ?",
    ["Plus recommandé"],
    ["Historique", "48 heures"],
    "Statut",
    "Le score de Ranson n’est plus recommandé ; on utilise défaillances d’organe, SIRS, CRP, CTSI.",
    ATL, saisie=unique("+Plus recommandé", "Référence actuelle des sociétés savantes", "Score principal validé à l’admission", "Remplace le scanner à 72 heures")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("panc-n-nec1", "358-14", "prises-en-charge", "Coulée de nécrose", "order", 5,
    "Nécrose pancréatique infectée : ordre de la stratégie step-up",
    ["Ordre"],
    ["Enkystement", "Mini-invasive"],
    "Stratégie",
    "Les coulées de nécrose stériles asymptomatiques ne se drainent pas. Nécrose infectée : antibiothérapie, attendre si possible l’enkystement (≈ 4 semaines), puis stratégie step-up : drainage percutané ou endoscopique, puis nécrosectomie endoscopique ou chirurgicale mini-invasive en cas d’échec. La chirurgie ouverte précoce est évitée.",
    IAP, saisie=ordre("Antibiothérapie", "Attente de l’enkystement", "Drainage percutané ou endoscopique", "Nécrosectomie mini-invasive")))
C(Carte("panc-n-nec2", "358-14", "prises-en-charge", "Nécrose stérile", "single", 5,
    "Coulée de nécrose stérile asymptomatique : conduite ?",
    ["Surveillance"],
    ["Drainage", "Résorption"],
    "Conduite",
    "Les coulées de nécrose stériles asymptomatiques ne se drainent pas : surveillance.",
    IAP, saisie=unique("+Surveillance", "Drainage percutané", "Nécrosectomie chirurgicale", "Antibioprophylaxie")))
C(Carte("panc-n-bil1", "358-13", "prises-en-charge", "Pancréatite biliaire : CPRE", "single", 5,
    "Pancréatite biliaire : CPRE en urgence si ?",
    ["Angiocholite"],
    ["Obstacle", "Sphinctérotomie"],
    "Indication",
    "Pancréatite biliaire : CPRE avec sphinctérotomie en urgence si angiocholite ou obstacle biliaire persistant avec ictère ; pas de CPRE systématique sinon. Cholécystectomie pour prévenir la récidive, pendant l’hospitalisation si forme bénigne, après régression des collections (souvent après 6 semaines) si forme sévère ; sphinctérotomie seule si contre-indication chirurgicale.",
    IAP, saisie=unique("+Angiocholite", "Lipase > 10 N", "Douleur persistante", "Âge > 70 ans")))
C(Carte("panc-n-bil2", "358-13", "prises-en-charge", "Cholécystectomie après pancréatite", "single", 5,
    "Pancréatite biliaire bénigne : cholécystectomie quand ?",
    ["Même hospitalisation"],
    ["Récidive", "Lithiase"],
    "Délai",
    "Forme bénigne : cholécystectomie pendant la même hospitalisation ; forme sévère : après régression des collections, souvent après 6 semaines.",
    IAP, saisie=unique("+Même hospitalisation", "Après 6 mois", "Si récidive", "Après 1 an")))
C(Carte("panc-n-inf1", "358-05", "complications", "Infection de nécrose", "multiple", 5,
    "Infection de nécrose pancréatique : arguments ?",
    ["Bulles de gaz au scanner", "Défaillance d’organe secondaire", "Fièvre après J7"],
    ["Semaines", "Collection"],
    "Arguments",
    "L’infection de nécrose survient en général après la première semaine (2 à 4 semaines) : fièvre, défaillance d’organe secondaire, bulles de gaz dans la nécrose au scanner, ponction si doute. Pas d’antibioprophylaxie systématique de la nécrose stérile ; drainage différé si possible.",
    IAP, saisie=multiple("+Bulles de gaz au scanner", "+Défaillance d’organe secondaire", "+Fièvre après J7", "Lipase élevée à J1", "Douleur initiale intense")))
C(Carte("panc-n-inf2", "358-05", "medicaments", "Antibioprophylaxie et nécrose", "single", 5,
    "Nécrose pancréatique stérile : antibioprophylaxie ?",
    ["Non"],
    ["Prévention", "Infection"],
    "Décision",
    "Pas d’antibioprophylaxie systématique de la nécrose stérile.",
    IAP, saisie=unique("+Non", "Oui, carbapénème", "Oui, fluoroquinolone", "Non, sauf si la lipase dépasse 10 N")))
C(Carte("panc-n-bio1", "358-06", "biologie", "Origine biliaire d’une pancréatite", "single", 5,
    "Pancréatite : biologie évocatrice d’une origine biliaire ?",
    ["ALAT > 3 N précoces"],
    ["Migration", "48 heures"],
    "Argument",
    "Une élévation précoce et transitoire des ALAT au-delà de 3 fois la normale dans les 48 premières heures est très évocatrice d’une origine biliaire (migration lithiasique) ; autres arguments : âge, sexe féminin, lithiase vésiculaire à l’échographie. Des transaminases normales n’éliminent pas la cause biliaire.",
    ATL, saisie=unique("+ALAT > 3 N précoces", "Triglycérides > 10 g/L", "Calcémie élevée", "Lipase > 10 N")))
C(Carte("panc-n-bio2", "358-06", "biologie", "Transaminases normales", "truefalse", 5,
    "Origine biliaire d’une pancréatite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lithiase", "Cytolyse"],
    "Arguments",
    "Des transaminases normales n’éliminent pas la cause biliaire ; une cytolyse précoce et transitoire est très évocatrice ; échographie à la recherche d’une lithiase vésiculaire.",
    ATL, saisie=vrai_faux("V Des transaminases normales n’éliminent pas la cause biliaire | Des transaminases normales éliminent la cause biliaire", "V La cytolyse évocatrice est précoce et transitoire | La cytolyse évocatrice est tardive et durable", "V L’échographie recherche une lithiase vésiculaire | Le scanner est le meilleur examen pour la lithiase vésiculaire")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("panc-r-tdm1", "358-09", "imagerie", "Pancréatite nécrosante au scanner", "truefalse", 5,
    "Scanner de pancréatite aiguë : vrai ou faux ?",
    ["Évaluer"],
    ["CTSI", "Temps portal"],
    "Imagerie",
    "Au scanner injecté au temps portal (72-96 h) : nécrose = absence de rehaussement du parenchyme ; la nécrose peut aussi toucher la graisse péripancréatique ; le score CTSI associe l’inflammation (Balthazar) et l’étendue de la nécrose (< 30 %, 30-50 %, > 50 %) ; des bulles de gaz évoquent une infection.",
    ATL, saisie=vrai_faux("V Nécrose : défaut de rehaussement | Nécrose : hyperrehaussement", "V Bulles de gaz : infection | Bulles de gaz : évolution normale", "V Scanner idéalement après 72 h | Scanner idéalement à la 1re heure")))
C(Carte("panc-r-cau1", "358-11", "etiologies", "Autres causes de pancréatite", "multiple", 5,
    "Pancréatite aiguë : causes hors lithiase et alcool ?",
    ["Hypertriglycéridémie", "Hypercalcémie", "Valproate", "Tumeur"],
    ["Divisum", "Après 50 ans"],
    "Étiologies",
    "Hypertriglycéridémie (> 11 mmol/L), hypercalcémie, médicaments (valproate, azathioprine, œstrogènes, diurétiques), post-CPRE, pancreas divisum, pancréatite auto-immune, génétique ; une pancréatite inexpliquée après 50 ans impose de rechercher une tumeur.",
    CDU, saisie=multiple("+Hypertriglycéridémie", "+Hypercalcémie", "+Valproate", "+Tumeur", "Hypokaliémie", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("panc-t-ttt1", "358-12", "prises-en-charge", "Pancréatite aiguë : symptomatique", "truefalse", 4,
    "Pancréatite : soluté, alimentation et aspiration gastrique ?",
    ["Évaluer"],
    ["Ringer", "Analgésie"],
    "Traitement",
    "Hospitalisation, réhydratation intraveineuse (de préférence Ringer lactate, sans excès), analgésie multimodale (morphine si besoin), alimentation orale précoce dès que tolérée (entérale plutôt que parentérale), aspiration gastrique seulement si vomissements incoercibles, prévention de la thrombose ; surveillance continue ou réanimation si défaillance d’organe.",
    ATL, saisie=vrai_faux("V Ringer lactate de préférence | Soluté glucosé de préférence", "V Alimentation orale précoce | Jeûne prolongé indispensable", "V Aspiration gastrique si vomissements incoercibles | Aspiration gastrique d’emblée")))
C(Carte("panc-t-ttt2", "358-12", "prises-en-charge", "Nutrition dans la pancréatite", "single", 4,
    "Pancréatite sévère : voie de nutrition préférée ?",
    ["Entérale"],
    ["Translocation", "Parentérale"],
    "Traitement",
    "Nutrition entérale (sonde nasogastrique ou nasojéjunale) préférée à la parentérale : moins d’infections de nécrose.",
    ATL, saisie=unique("+Entérale", "Parentérale", "Jeûne complet", "Intraveineuse glucosée")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("panc-a-pro1", "358-15", "maladies", "Mortalité de la pancréatite aiguë", "truefalse", 3,
    "Pronostic de la pancréatite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Défaillance", "Nécrose"],
    "Évolution",
    "Forme bénigne (≈ 80 %) avec une mortalité très faible ; forme sévère : deux pics de mortalité, en première semaine (défaillance multiviscérale) puis après (infection de nécrose).",
    CDU, saisie=vrai_faux("V Deux pics de mortalité | Un pic unique tardif", "V Premier pic : défaillance d’organes | Premier pic : infection de nécrose", "V Forme bénigne : mortalité très faible | Forme bénigne : mortalité de 30 %")))
C(Carte("panc-a-pro2", "358-15", "maladies", "Second pic de mortalité", "unique", 3,
    "Pancréatite aiguë sévère : cause du second pic de mortalité ?",
    ["Infection de nécrose"],
    ["Tardif", "Sévère"],
    "Évolution",
    "Premier pic en première semaine (défaillance multiviscérale), second pic par infection de nécrose après 2 à 4 semaines.",
    CDU, saisie=unique("+Infection de nécrose", "Hémorragie dans la nécrose", "Embolie pulmonaire", "Diabète")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("panc-p-def1", "358-01", "maladies", "Définition de la pancréatite aiguë", "truefalse", 3,
    "Pancréatite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Atlanta"],
    "Définition",
    "Classification d’Atlanta révisée 2012 : 2 critères sur 3 (douleur pancréatique typique, lipase > 3 N, imagerie) ; si douleur typique et lipase > 3 N, aucune imagerie n’est nécessaire au diagnostic. On distingue la forme œdémateuse interstitielle et la forme nécrosante ; le scanner d’évaluation de la gravité se fait à 72-96 h, plus tôt seulement en cas de doute diagnostique.",
    ATL, saisie=vrai_faux("V Scanner de gravité à 72-96 h | Scanner de gravité à l’admission", "V Formes œdémateuse et nécrosante | Formes aiguë et suraiguë", "V Deux critères sur trois | Trois critères sur trois")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("panc-u2-inf1", "358-05", "complications", "Infection de nécrose pancréatique", "truefalse", 3,
    "Infection de nécrose pancréatique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréatite", "Collection"],
    "Surinfection",
    "L’infection de nécrose survient en général après la première semaine, souvent 2 à 4 semaines : fièvre, aggravation clinique, gaz dans la nécrose au scanner ; une ponction guidée peut confirmer. Pas d’antibioprophylaxie systématique de la nécrose stérile. Traitement : antibiotiques, drainage différé si possible (step-up : percutané ou endoscopique, puis nécrosectomie).",
    ATL, saisie=vrai_faux("V Survient surtout après la 1re semaine | Survient surtout le 1er jour", "V Gaz dans la nécrose évocateur | Gaz dans la nécrose sans valeur", "V Drainage différé si possible | Nécrosectomie chirurgicale immédiate")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("panc-w2-cho1", "358-13", "prises-en-charge", "Prévention de la récidive biliaire", "unique", 2,
    "Pancréatite biliaire : prévention de la récidive ?",
    ["Cholécystectomie"],
    ["Pancréas", "Lithiase"],
    "Récidive",
    "Cholécystectomie pour prévenir la récidive : au cours de la même hospitalisation si forme bénigne, à distance (souvent après 6 semaines, après régression des collections) si forme sévère. Sphinctérotomie seule si contre-indication chirurgicale.",
    CDU, saisie=unique("+Cholécystectomie", "Sphinctérotomie de principe", "AINS au long cours", "Régime pauvre en graisses")))
C(Carte("panc-w2-cpr1", "358-13", "prises-en-charge", "CPRE et pancréatite biliaire", "truefalse", 3,
    "Pancréatite aiguë biliaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Lithiase"],
    "Indications",
    "CPRE avec sphinctérotomie en cas d’angiocholite ou d’obstacle biliaire persistant avec ictère ; pas de CPRE systématique sinon. Cholécystectomie précoce (même hospitalisation) dans la forme bénigne. Sphinctérotomie seule si contre-indication chirurgicale.",
    CDU, saisie=vrai_faux("V CPRE si angiocholite | CPRE de principe dans la forme bénigne", "V Cholécystectomie précoce si forme bénigne | Cholécystectomie à 6 mois si forme bénigne", "V Sphinctérotomie si contre-indication chirurgicale | Sphinctérotomie interdite après pancréatite")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 32) ---
C(Carte("panc-z2-oh1", "358-10", "etiologies", "Pancréatite alcoolique", "unique", 2,
    "Pancréatite aiguë alcoolique : terrain habituel ?",
    ["Pancréatite chronique sous-jacente"],
    ["Pancréas", "Alcool"],
    "Terrain",
    "Les deux causes principales : lithiase biliaire (migration d’un calcul ; échographie abdominale précoce recherchant une lithiase vésiculaire) et alcool (consommation chronique importante, la pancréatite aiguë révélant souvent une pancréatite chronique). Les autres causes sont à rechercher en l’absence de ces deux causes.",
    CDU, saisie=unique("+Pancréatite chronique sous-jacente", "Prise unique festive", "Abstinence ancienne", "Jeune femme non buveuse sous pilule")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("panc-b3-imag1", "358-03", "imagerie", "Pancréatite : imagerie", "unique", 2,
    "Pancréatite aiguë typique : moment du scanner pour évaluer la gravité ?",
    ["À 72-96 heures"],
    ["Pancréas", "Scanner"],
    "Moment",
    "Diagnostic de pancréatite aiguë : douleur épigastrique transfixiante typique et lipasémie > 3N dans les 48 premières heures ; la lipase peut être élevée dans d’autres situations ; l’imagerie n’est nécessaire qu’en cas de doute diagnostique, et à 72-96 h pour évaluer la gravité (scanner injecté).",
    ATL, saisie=unique("+À 72-96 heures", "À l’admission", "À 6 heures", "À 1 mois de l’épisode aigu")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("panc-d3-inf1", "358-05", "complications", "Nécrose pancréatique infectée", "multiple", 3,
    "Nécrose pancréatique infectée : prise en charge ?",
    ["Antibiothérapie adaptée", "Drainage endoscopique ou percutané", "Différer le drainage si possible"],
    ["Pancréas", "Infection"],
    "Prise en charge",
    "Infection de nécrose pancréatique : fièvre, sepsis après la 1re semaine, bulles de gaz dans la nécrose au scanner, ponction guidée positive ; pas d’antibioprophylaxie de la nécrose stérile ; traitement : antibiothérapie (carbapénème ou pipéracilline-tazobactam), drainage différé (après 4 semaines si possible, nécrose organisée) par voie endoscopique ou percutanée (step-up), nécrosectomie en dernier recours.",
    CDU, saisie=multiple("+Antibiothérapie adaptée", "+Drainage endoscopique ou percutané", "+Différer le drainage si possible", "Nécrosectomie chirurgicale précoce", "Corticoïdes")))
C(Carte("panc-d3-bil1", "358-06", "biologie", "Pancréatite biliaire : biologie", "unique", 2,
    "Pancréatite aiguë : argument biologique d’origine biliaire ?",
    ["ALAT > 3 N dans les 48 h"],
    ["Pancréas", "Voies biliaires"],
    "Argument",
    "Arguments pour une origine biliaire d’une pancréatite aiguë : âge > 50 ans, sexe féminin, élévation précoce et transitoire des ALAT > 3 N dans les 48 premières heures (valeur prédictive positive élevée), cholestase, lithiase vésiculaire à l’échographie ; écho-endoscopie ou bili-IRM si doute.",
    CDU, saisie=unique("+ALAT > 3 N dans les 48 h", "Lipasémie supérieure à 10 fois la normale", "Hypertriglycéridémie supérieure à 10 mmol/L", "CRP > 150 mg/L à 48 h")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("panc-f3-cause1", "358-10", "etiologies", "Pancréatite : deux causes principales", "multiple", 1,
    "Pancréatite aiguë : deux causes les plus fréquentes ?",
    ["Lithiase biliaire", "Alcool"],
    ["Pancréas", "Causes"],
    "Causes",
    "Pancréatite aiguë : causes principales : lithiase biliaire (migration, sujet âgé, femme) et alcool (consommation chronique) ≈ 80 % ; autres : hypertriglycéridémie > 10 g/L, hypercalcémie, médicaments, post-CPRE, tumeur, causes génétiques.",
    CDU, saisie=multiple("+Lithiase biliaire", "+Alcool", "Hypercalcémie", "Hypertriglycéridémie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("panc-g3-grav1", "358-03", "scores", "Pancréatite : gravité biologique", "multiple", 3,
    "Pancréatite aiguë : éléments prédictifs de gravité ?",
    ["CRP élevée à 48 heures", "SIRS persistant", "Défaillance d’organe"],
    ["Pancréas", "Gravité"],
    "Gravité",
    "Pancréatite aiguë : diagnostic : douleur typique + lipase > 3N ; gravité : terrain (âge, obésité, comorbidités), SIRS persistant, défaillance d’organe (score de Marshall), CRP > 150 mg/L à 48 h, scanner à 72-96 h (nécrose, CTSI) ; hospitalisation en réanimation si défaillance.",
    IAP, saisie=multiple("+CRP élevée à 48 heures", "+SIRS persistant", "+Défaillance d’organe", "Taux de lipase initial", "Âge inférieur à 30 ans")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("panc-i3-grav1", "358-08", "scores", "Pancréatite aiguë : gravité", "truefalse", 2,
    "Gravité de la pancréatite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Score"],
    "Atlanta",
    "Classification d’Atlanta 2012 : légère sans défaillance, modérément sévère si défaillance transitoire (< 48 h) ou complication locale, sévère si défaillance persistante ; facteurs prédictifs : SIRS persistant, CRP > 150 mg/L à 48 h, âge, obésité, score CTSI élevé au scanner ; le score de Ranson n’est plus recommandé en pratique (référence encore citée dans certains supports).",
    IAP, saisie=vrai_faux("V Défaillance transitoire : modérément sévère | Défaillance transitoire : sévère", "V Défaillance persistante : sévère | Défaillance persistante : légère", "F Ranson recommandé en pratique | Ranson n’est plus recommandé")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("panc-j3-tard1", "358-16", "complications", "Pancréatite aiguë : complications tardives", "multiple", 2,
    "Pancréatite aiguë : complications tardives ?",
    ["Pseudokyste après 4 semaines", "Insuffisance pancréatique exocrine", "Thrombose veineuse splénique"],
    ["Pancréas", "Évolution"],
    "Tardives",
    "Les deux principales complications tardives sont les pseudokystes (collections liquidiennes organisées persistant au-delà de 4 semaines, compliquées de compression, infection, rupture, hémorragie) et l’insuffisance pancréatique (exocrine, endocrine), surtout après une nécrose étendue ; aussi thromboses veineuses spléniques, sténoses biliaires.",
    CDU, saisie=multiple("+Pseudokyste après 4 semaines", "+Insuffisance pancréatique exocrine", "+Thrombose veineuse splénique", "Cancer du pancréas à 6 mois", "Ulcère duodénal")))
C(Carte("panc-j3-cau1", "358-11", "etiologies", "Pancréatite aiguë : autres causes", "multiple", 3,
    "Pancréatite sans calcul ni alcool : causes à rechercher ?",
    ["Hypertriglycéridémie", "Post-CPRE", "Pancréatite auto-immune"],
    ["Pancréas", "Cause"],
    "Étiologies",
    "Autres causes : hypertriglycéridémie (> 11 mmol/L), hypercalcémie, médicaments (œstrogènes, diurétiques, gliptines, azathioprine), post-CPRE, tumeur (une pancréatite inexpliquée après 50 ans impose de rechercher une tumeur), pancréatite auto-immune, pancreas divisum, infections, traumatisme.",
    CDU, saisie=multiple("+Hypertriglycéridémie", "+Post-CPRE", "+Pancréatite auto-immune", "Hypokaliémie", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("panc-l3-cau1", "358-10", "etiologies", "Pancréatite : deux causes", "truefalse", 2,
    "Deux causes principales de pancréatite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Calcul"],
    "Causes",
    "Les deux causes principales : lithiase biliaire (migration d’un calcul, souvent femme de plus de 50 ans, cytolyse transitoire précoce très évocatrice, échographie abdominale précoce à la recherche d’une lithiase vésiculaire) et alcool (consommation chronique importante, la pancréatite aiguë révélant souvent une pancréatite chronique) ; les autres causes sont à rechercher en l’absence de ces deux causes.",
    CDU, saisie=vrai_faux("V Lithiase : souvent femme de plus de 50 ans | Lithiase : surtout homme jeune", "V Cytolyse transitoire précoce : lithiase | Cytolyse transitoire précoce : alcool", "F Échographie différée pour la lithiase | Échographie précoce pour la lithiase")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("panc-m3-def1", "358-01", "maladies", "Pancréatite aiguë : définition", "truefalse", 2,
    "Définition de la pancréatite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Lipase"],
    "Définition",
    "La pancréatite aiguë est une inflammation aiguë du pancréas par activation intrapancréatique des enzymes ; diagnostic (classification d’Atlanta révisée 2012) : 2 critères sur 3 parmi douleur pancréatique typique, lipasémie > 3N, imagerie caractéristique ; aucune imagerie n’est nécessaire au diagnostic si les deux premiers sont présents ; on distingue la forme œdémateuse interstitielle (la plus fréquente) et la forme nécrosante ; scanner à 72-96 h pour la gravité, plus tôt seulement en cas de doute diagnostique.",
    ATL, saisie=vrai_faux("V 2 critères sur 3 | 3 critères sur 3", "V Forme œdémateuse la plus fréquente | Forme nécrosante la plus fréquente", "F Scanner indispensable au diagnostic | Scanner seulement si doute")))
C(Carte("panc-m3-dg1", "358-03", "biologie", "Pancréatite aiguë : diagnostic", "truefalse", 2,
    "Douleur pancréatique et lipasémie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Douleur"],
    "Diagnostic",
    "Diagnostic de pancréatite aiguë : douleur épigastrique (ou de l’hypochondre droit) brutale, intense, transfixiante, irradiant dans le dos, antalgique en chien de fusil, et lipasémie > 3N dans les 48 premières heures ; la lipase peut être élevée dans d’autres situations (insuffisance rénale, perforation) ; imagerie seulement si doute diagnostique ; le taux de lipase n’est pas corrélé à la gravité ; hospitalisation en réanimation si défaillance.",
    ATL, saisie=vrai_faux("V Lipasémie > 3N | Lipasémie > 1,5N", "V Douleur transfixiante irradiant dans le dos | Douleur à type de colique migrant vers la fosse iliaque", "F Lipase corrélée à la gravité | Lipase non corrélée à la gravité")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("panc-n3-tard1", "358-16", "complications", "Pancréatite aiguë : complications tardives", "truefalse", 2,
    "Pancréatite aiguë : complications tardives, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Collections"],
    "Tardives",
    "Les deux principales complications tardives sont les pseudokystes (collections liquidiennes organisées persistant au-delà de 4 semaines, compliquées de compression, infection, rupture, hémorragie) et la nécrose organisée (walled-off necrosis), surtout après une nécrose étendue ; aussi faux anévrismes, thromboses veineuses spléniques, sténoses biliaires, diabète.",
    ATL, saisie=vrai_faux("V Pseudokyste au-delà de 4 semaines | Pseudokyste dès 48 heures", "V Faux anévrisme possible | Faux anévrisme exclu", "F Pseudokyste sans complication possible | Pseudokyste compressif possible")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("panc-o3-diag1", "358-03", "biologie", "Pancréatite aiguë : lipase", "truefalse", 2,
    "Lipasémie et pancréatite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Enzyme"],
    "Diagnostic",
    "Diagnostic de pancréatite aiguë : douleur épigastrique typique (transfixiante, irradiant dans le dos, intense, position antalgique en chien de fusil) et lipasémie > 3N dans les 48 premières heures ; la lipase peut être élevée dans d’autres situations (insuffisance rénale, perforation d’ulcère, infarctus mésentérique) ; son taux n’est pas corrélé à la gravité ; imagerie seulement si doute diagnostique ; échographie précoce pour la lithiase.",
    ATL, saisie=vrai_faux("V Seuil > 3N | Seuil > 10N", "V Élévation possible dans l’insuffisance rénale | Élévation spécifique du pancréas", "F Taux corrélé à la gravité | Taux non corrélé à la gravité")))
C(Carte("panc-o3-cau1", "358-10", "etiologies", "Pancréatite aiguë : deux causes principales", "match", 2,
    "Associer chaque élément à la cause de pancréatite aiguë évoquée",
    ["Appariement"],
    ["Pancréas", "Cause"],
    "Causes",
    "Les deux causes principales : lithiase biliaire (migration d’un calcul, femme, âge, cytolyse hépatique précoce transitoire, échographie) et alcool (consommation chronique importante, homme, la pancréatite aiguë révélant souvent une pancréatite chronique) ; les autres causes sont à rechercher en l’absence de ces deux causes : hypertriglycéridémie (> 10 g/L), hypercalcémie, médicaments, tumeur, post-CPRE, causes génétiques.",
    CDU, saisie=appariement(("Cytolyse précoce transitoire", "Lithiase biliaire"), ("Calcifications pancréatiques", "Alcool"), ("Triglycérides à 15 g/L", "Hypertriglycéridémie"), ("Après sphinctérotomie endoscopique", "Post-CPRE"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("panc-q3-lip1", "358-03", "biologie", "Lipase élevée hors pancréatite", "multiple", 2,
    "Lipase élevée sans pancréatite aiguë : causes possibles ?",
    ["Insuffisance rénale", "Acidocétose diabétique", "Perforation ou occlusion digestive"],
    ["Enzyme", "Abdomen"],
    "Causes",
    "Pancréatite aiguë : douleur pancréatique typique + lipasémie > 3N suffisent au diagnostic ; la lipase peut être élevée dans d’autres situations (insuffisance rénale, acidocétose diabétique, perforation ou occlusion digestive, infarctus mésentérique, macrolipasémie) ; imagerie seulement si doute diagnostique, scanner à 72-96 h pour la gravité ; hospitalisation en réanimation si défaillance.",
    CDU, saisie=multiple("+Insuffisance rénale", "+Acidocétose diabétique", "+Perforation ou occlusion digestive", "Hypothyroïdie", "Anémie ferriprive")))
C(Carte("panc-q3-cau1", "358-10", "etiologies", "Pancréatite : mécanismes des deux causes", "truefalse", 2,
    "Pancréatite aiguë : mécanismes des deux causes principales, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Abdomen"],
    "Causes",
    "Les deux causes principales de pancréatite aiguë sont la lithiase biliaire (migration d’un calcul dans la voie biliaire principale) et l’alcool (consommation chronique importante, souvent plusieurs années) ; les autres causes (hypertriglycéridémie, hypercalcémie, médicaments, tumeur, post-CPRE) sont à rechercher en l’absence de ces deux causes.",
    CDU, saisie=vrai_faux("V Biliaire : migration d’un calcul | Biliaire : calcul vésiculaire immobile", "V Alcool : consommation chronique importante | Alcool : ivresse isolée suffit", "V Autres causes si ni lithiase ni alcool | Arrêt du bilan sans cause trouvée")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("panc-s3-mg1", "358-02", "scores", "Pancréatite modérément grave", "unique", 2,
    "Pancréatite aiguë, défaillance d’organe résolutive en moins de 48 h : forme ?",
    ["Modérément grave"],
    ["Pancréas", "Défaillance"],
    "Forme",
    "Classification d’Atlanta révisée : forme légère sans défaillance d’organe ni complication ; une défaillance d’organe transitoire (< 48 h) ou une complication locale définit la forme modérément grave ; défaillance persistante (> 48 h : respiratoire, cardiovasculaire, insuffisance rénale) : forme grave, qui impose une prise en charge en soins intensifs.",
    ATL, saisie=unique("+Modérément grave", "Légère, sans complication", "Grave selon Atlanta", "Nécrosante d’emblée")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("panc-t3-img1", "358-03", "imagerie", "Pancréatite typique : imagerie", "unique", 2,
    "Pancréatite aiguë typique, lipase > 3 N : imagerie pour le diagnostic ?",
    ["Aucune, sauf doute"],
    ["Pancréas", "Diagnostic"],
    "Imagerie",
    "Diagnostic de pancréatite aiguë : douleur pancréatique typique et lipase > 3 N suffisent ; la lipase peut être élevée dans d’autres situations ; imagerie seulement si doute diagnostique ; scanner à 72-96 h pour la gravité ; hospitalisation en réanimation si défaillance.",
    CDU, saisie=unique("+Aucune, sauf doute", "Scanner injecté immédiat chez tous les patients", "Bili-IRM systématique dans les 6 heures", "Échographie endoscopique")))
C(Carte("panc-t3-dd1", "358-04", "etiologies", "Douleur épigastrique : causes non digestives", "multiple", 2,
    "Douleur épigastrique aiguë : causes extra-digestives à évoquer ?",
    ["Infarctus inférieur", "Pneumopathie de la base", "Colique néphrétique"],
    ["Épigastre", "Douleur"],
    "Causes",
    "Diagnostics différentiels d’une douleur épigastrique aiguë : ulcère perforé, colique hépatique, cholécystite, infarctus du myocarde inférieur (ECG chez tous), dissection aortique, pneumopathie de la base, colique néphrétique.",
    CDU, saisie=multiple("+Infarctus inférieur", "+Pneumopathie de la base", "+Colique néphrétique", "Ulcère gastrique", "Cholécystite")))

# --- questions nouvelles v69 ---
C(Carte("v69-358-01", "358-07", "imagerie", "Scanner dès l’arrivée", "unique", 5,
    "Pancréatite aiguë : quelle raison de faire un scanner dès l’arrivée ?",
    ["Doute diagnostique"],
    ["Ventre chirurgical possible", "Sinon attendre 72 heures"],
    "Autre urgence à écarter",
    "Précoce, le scanner sous-estime la nécrose : on le réserve d’emblée aux tableaux incertains (perforation, ischémie) ou à un état grave.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Doute diagnostique", "Lipase très élevée", "Jeûne prolongé", "Moins de 40 ans")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-358-01", "358-04", "signes", "Pancréatite aiguë", "unique", 5,
    "Douleur abdominale intense, examen pauvre, fibrillation atriale : que craindre ?",
    ["Ischémie mésentérique"],
    ["Angioscanner", "Lactates"],
    "Exploration",
    "Embolie mésentérique : discordance entre douleur et examen.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Ischémie mésentérique", "Pancréatite débutante", "Colite", "Zona")))
C(Carte("v70-358-02", "358-04", "signes", "Pancréatite aiguë", "unique", 5,
    "Homme de 70 ans, douleur lombaire et malaise, masse battante : quelle urgence ?",
    ["Rupture d’anévrisme aortique"],
    ["Tabac", "Bloc vasculaire"],
    "Sémiologie",
    "Fissuration d’anévrisme de l’aorte abdominale.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Rupture d’anévrisme aortique", "Infarctus splénique", "Hernie étranglée", "Pancréatite aiguë nécrosante")))
C(Carte("v70-358-03", "358-07", "imagerie", "Pancréatite aiguë", "unique", 4,
    "Échographie dans les 48 heures d’une pancréatite : que cherche-t-on ?",
    ["Calculs vésiculaires"],
    ["Origine biliaire", "Dilatation de la voie principale"],
    "Imagerie",
    "Rechercher une lithiase : première cause.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Calculs vésiculaires", "Nécrose du pancréas", "Pseudokyste", "Tumeur du côlon")))
C(Carte("v70-358-04", "358-07", "scores", "Pancréatite aiguë", "unique", 5,
    "Score de Balthazar modifié (CTSI) : que combine-t-il ?",
    ["Coulées et nécrose"],
    ["Scanner injecté", "Sur 10"],
    "Évaluation",
    "Index de sévérité tomodensitométrique : coulées (0-4) + nécrose (0-6).",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Coulées et nécrose", "Âge et lipase", "Calcémie et glycémie", "Poids et tabac")))
C(Carte("v70-358-05", "358-07", "imagerie", "Pancréatite aiguë", "unique", 5,
    "Pancréatite sans cause après premier bilan : quel examen fait-on à distance ?",
    ["Bili-IRM"],
    ["Pancréas divisum, microlithiase", "Écho-endoscopie"],
    "Exploration",
    "Écho-endoscopie et cholangio-pancréato-IRM à distance.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Bili-IRM", "Coloscopie", "Scintigraphie osseuse", "Artériographie")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-358-06", "358-02", "etiologies", "Pancréatite aiguë", "unique", 6,
    "Quel terrain expose à une pancréatite aiguë grave ?",
    ["Obésité"],
    ["IMC > 30", "Inflammation plus forte"],
    "Risque",
    "L’âge et les comorbidités aggravent aussi le pronostic.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Obésité", "Maigreur", "Hypothyroïdie", "Asthme")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-358-07", "358-02", "scores", "Pancréatite aiguë", "unique", 6,
    "Pancréatite aiguë : combien de critères de SIRS au moins annoncent la gravité ?",
    ["2"],
    ["Persistants à 48 heures", "Température, pouls, respiration, leucocytes"],
    "Nombre",
    "Il est plus simple que le score de Ranson.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+2", "1", "4", "6")))
C(Carte("v70-358-08", "358-04", "signes", "Pancréatite aiguë", "unique", 7,
    "Douleur épigastrique : quel élément évoque un ulcère plutôt qu’une pancréatite ?",
    ["Rythmée par les repas"],
    ["Faim douloureuse", "Calmée par l’alimentation"],
    "Sémiologie",
    "Une évolution par poussées de quelques semaines est typique.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Rythmée par les repas", "Barre transfixiante", "Position en chien de fusil", "Lipase à 10 N")))
C(Carte("v70-358-09", "358-07", "imagerie", "Pancréatite aiguë", "unique", 7,
    "Pancréatite lithiasique avec angiocholite : quel geste sous 24 heures ?",
    ["CPRE avec sphinctérotomie"],
    ["Ictère fébrile", "Calcul enclavé"],
    "Imagerie",
    "Sans angiocholite, elle n’est pas urgente.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+CPRE avec sphinctérotomie", "Scanner répété", "Gastrostomie", "Drain thoracique")))
C(Carte("v70-358-10", "358-09", "imagerie", "Pancréatite aiguë nécrosante", "unique", 7,
    "Scanner J15 : bulles de gaz dans une coulée de nécrose : que signifie ?",
    ["Surinfection"],
    ["Fièvre", "Drainage par paliers"],
    "Imagerie",
    "Antibiotique large pénétrant bien la nécrose.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Surinfection", "Hématome ancien", "Pseudokyste simple", "Cancer")))
C(Carte("v70-358-11", "358-09", "imagerie", "Pancréatite aiguë nécrosante", "unique", 7,
    "Pancréatite : collection à paroi propre après 4 semaines, sans débris : quel nom ?",
    ["Pseudokyste"],
    ["Liquide riche en amylase", "Résorption spontanée possible"],
    "Imagerie",
    "Avec débris, on parle de nécrose organisée.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Pseudokyste", "Abcès hépatique", "Cavernome", "Tumeur kystique mucineuse")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-358-12", "358-12", "prises-en-charge", "Pancréatite aiguë", "unique", 7,
    "Pancréatite bénigne : quand reprendre l’alimentation orale ?",
    ["Dès que la douleur cède"],
    ["Repas pauvre en graisses", "Pas de palier liquide obligatoire"],
    "Échéance",
    "En pratique dans les 24 à 72 heures.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Dès que la douleur cède", "Après lipase normale", "Après un scanner normal", "Après cholécystectomie")))
C(Carte("v70-358-13", "358-14", "prises-en-charge", "Pancréatite aiguë", "unique", 7,
    "Pseudokyste du pancréas comprimant l’estomac : quel traitement ?",
    ["Drainage endoscopique"],
    ["Plus de 4 semaines", "Paroi mûre"],
    "Prise en charge",
    "Sans symptôme, simple surveillance.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Drainage endoscopique", "Pancréatectomie totale", "Corticoïdes", "Lithotritie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-358-14", "358-01", "sante-publique", "Pancréatite aiguë", "unique", 6,
    "Pancréatite aiguë : quelle part des formes est nécrosante ?",
    ["Environ 20 %"],
    ["Mortalité surtout là", "Le reste : œdémateux"],
    "Proportion",
    "Forme œdémateuse : guérison en une semaine.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Environ 20 %", "Environ 100 %", "Environ 60 %", "Environ 95 %")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-358-15", "358-02", "signes", "Pancréatite aiguë", "unique", 7,
    "Pancréatite aiguë : quel syndrome inflammatoire persistant annonce la sévérité ?",
    ["SRIS au-delà de 48 h"],
    ["Fréquence, température, leucocytes", "Réévaluer chaque jour"],
    "Sémiologie",
    "CRP supérieure à 150 mg/L à 48 h.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+SRIS au-delà de 48 h", "SRIS d’une heure", "Fièvre isolée", "Leucopénie transitoire")))
C(Carte("v70-358-16", "358-04", "maladies", "Douleurs abdominales", "unique", 7,
    "Épigastralgie et sous-décalage du ST : que faire avant la fibroscopie ?",
    ["Troponine et avis cardiologique"],
    ["Infarctus trompeur", "Diabétique, sujet âgé"],
    "Diagnostic",
    "ECG répété.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Troponine et avis cardiologique", "Antiacide et retour", "Fibroscopie immédiate", "Bili-IRM")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-358-17", "358-05", "sante-publique", "Pancréatite aiguë", "unique", 7,
    "Nécrose infectée : à partir de quand drainer de préférence ?",
    ["Après 4 semaines"],
    ["Collection organisée", "Approche progressive"],
    "Délai",
    "Plus tôt si sepsis non contrôlé.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Après 4 semaines", "Dès J1", "À J2", "Après 6 mois")))
C(Carte("v70-358-18", "358-05", "medicaments", "Pancréatite aiguë", "unique", 7,
    "Nécrose pancréatique infectée : quel antibiotique probabiliste ?",
    ["Carbapénème"],
    ["Bonne diffusion pancréatique", "Bacilles à Gram négatif"],
    "Antibiothérapie",
    "Pas de prophylaxie.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Carbapénème", "Amoxicilline", "Doxycycline", "Glycopeptide seul")))
C(Carte("v70-358-19", "358-08", "imagerie", "Pancréatite", "unique", 7,
    "Pancréatite : quel score scanographique ?",
    ["Balthazar"],
    ["Coulées et nécrose", "À 72 heures"],
    "Évaluation",
    "Index de sévérité sur 10.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Balthazar", "Bosniak", "Fleischner", "Hinchey")))
C(Carte("v70-358-20", "358-08", "complications", "Pancréatite", "unique", 7,
    "Pancréatite : quand craindre l’infection de la nécrose ?",
    ["Après la 2e semaine"],
    ["Bulles d’air au scanner", "Fièvre secondaire"],
    "Délai",
    "Drainage retardé vers la 4e semaine.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Après la 2e semaine", "Première heure", "Premier jour", "Après 6 mois")))
C(Carte("v70-358-21", "358-12", "medicaments", "Pancréatite aiguë", "unique", 7,
    "Pancréatite aiguë : quel débit de réhydratation initial est préféré ?",
    ["Modéré, 1,5 mL/kg/h"],
    ["Essai WATERFALL", "Bolus si hypovolémie"],
    "Traitement",
    "Trop de liquide : surcharge.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Modéré, 1,5 mL/kg/h", "Massif, 10 mL/kg/h", "Aucun", "Restriction hydrique")))
C(Carte("v70-358-22", "358-14", "complications", "Pancréatite aiguë", "unique", 7,
    "Pseudokyste : à partir de quand parle-t-on de paroi constituée ?",
    ["4 semaines"],
    ["Contenu liquidien", "Pancréatite œdémateuse"],
    "Délai",
    "Nécrose : collection organisée.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+4 semaines", "24 heures", "5 jours", "1 an")))
C(Carte("v70-358-23", "358-14", "complications", "Pancréatite aiguë", "unique", 7,
    "Pancréatite, chute brutale d’hémoglobine : quelle complication vasculaire ?",
    ["Pseudoanévrisme rompu"],
    ["Artère splénique", "Embolisation"],
    "Repère",
    "Angioscanner.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Pseudoanévrisme rompu", "Embolie pulmonaire", "Varice du bas œsophage", "Dissection aortique")))
C(Carte("v70-358-24", "358-16", "complications", "Pancréatite aiguë", "unique", 7,
    "Diabète après destruction étendue de la glande exocrine : quel type ?",
    ["Pancréatoprive"],
    ["Glucagon manquant : hypoglycémies", "Insuline"],
    "Complication",
    "Type 3c ; élastase basse.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Pancréatoprive", "Type 1 auto-immun", "Type 2", "MODY")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-358-25", "358-15", "sante-publique", "Pancréatite aiguë", "unique", 7,
    "Pancréatite aiguë : quelle proportion est bénigne ?",
    ["≈ 80 %"],
    ["Guérit en une semaine", "Nécrose : le reste"],
    "Santé publique",
    "Mortalité globale ≈ 5 %.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+≈ 80 %", "≈ 10 %", "≈ 30 %", "≈ 50 %")))
C(Carte("v71-358-01", "358-07", "imagerie", "Doute au départ", "unique", 5,
    "Quand scanner d’emblée un patient suspect de pancréatite aiguë ?",
    ["Doute diagnostique"],
    ["Éliminer une perforation", "Sinon après 72 heures"],
    "Situation",
    "Trop tôt, il sous-estime la nécrose.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Doute diagnostique", "Lipase à dix fois la normale", "Jour férié", "Patient jeune")))
C(Carte("v71-358-02", "358-07", "imagerie", "Voies biliaires à distance", "unique", 6,
    "Quel examen cherche un pancréas divisum ou un microcalcul du cholédoque ?",
    ["Bili-IRM"],
    ["Pancréatite sans cause", "À distance"],
    "Examen",
    "L’écho-endoscopie la complète.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Bili-IRM", "Transit baryté", "Radiographie d’abdomen", "Coloscopie")))
C(Carte("v71-358-03", "358-07", "scores", "Calcul du CTSI", "unique", 7,
    "Quel index scanner additionne coulées et nécrose dans la pancréatite ?",
    ["Balthazar modifié"],
    ["Sur 10", "Scanner injecté"],
    "Index",
    "Au-dessus de 6, la mortalité devient notable.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Balthazar modifié", "Ranson", "Glasgow-Imrie", "APACHE II")))
C(Carte("v71-358-04", "358-07", "prises-en-charge", "Voie biliaire infectée", "unique", 6,
    "Quel geste endoscopique débouche la voie biliaire en urgence ?",
    ["Sphinctérotomie"],
    ["CPRE", "Angiocholite"],
    "Geste",
    "La vésicule s’enlève plus tard, si possible au cours du même séjour.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Sphinctérotomie", "Gastrostomie", "Ligature", "Mucosectomie")))
C(Carte("v71-358-05", "358-15", "complications", "Nécrose infectée", "unique", 5,
    "Quelle complication tardive tue dans la pancréatite sévère ?",
    ["Infection de nécrose"],
    ["Après la deuxième semaine", "Bulles de gaz"],
    "Complication",
    "Drainage d’abord, nécrosectomie ensuite si besoin.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Infection de nécrose", "Hypoglycémie", "Ulcère perforé", "Embolie graisseuse")))
C(Carte("v71-358-06", "358-07", "imagerie", "Chercher la cause d’abord", "unique", 3,
    "Que recherche l’échographie précoce d’une pancréatite aiguë ?",
    ["Calculs vésiculaires"],
    ["Première cause avec l’alcool", "Voie biliaire dilatée"],
    "Cible",
    "La nécrose se juge au scanner.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Calculs vésiculaires", "Coulées de nécrose", "Pseudokystes", "Tumeur du corps")))
C(Carte("v71-358-07", "358-07", "scores", "Deux notes additionnées", "unique", 5,
    "Quels éléments du scanner sont notés pour prédire la gravité d’une pancréatite ?",
    ["Coulées et nécrose"],
    ["Score de 0 à 10", "Après 72 heures"],
    "Éléments",
    "La CRP à 48 heures reste un repère simple.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Coulées et nécrose", "Âge et lipase", "Taille du canal et calculs", "CRP et créatinine")))
C(Carte("v71-358-08", "358-07", "scores", "Un score d’images", "unique", 4,
    "Comment s’appelle l’index tomodensitométrique de sévérité d’une pancréatite ?",
    ["Balthazar modifié"],
    ["Score sur 10", "Injection nécessaire"],
    "Nom",
    "Il se calcule au mieux à J3 ou plus.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Balthazar modifié", "Ranson simplifié", "Child-Pugh", "Glasgow-Blatchford")))
C(Carte("v71-358-09", "358-01", "mecanismes", "La glande se digère", "unique", 1,
    "Autodigestion enzymatique de la glande : quelle maladie définit-elle ?",
    ["Inflammation aiguë du pancréas"],
    ["Lithiase ou alcool", "Trypsine activée"],
    "Définition",
    "Le calcul et l’alcool causent huit cas sur dix.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Inflammation aiguë du pancréas", "Cancer du pancréas", "Fibrose définitive du pancréas", "Infection virale du foie")))
C(Carte("v71-358-10", "358-01", "biologie", "Trois, pas deux", "unique", 1,
    "Douleur épigastrique typique : quelle lipase confirme sans imagerie ?",
    ["> 3 fois la normale"],
    ["Dosage unique", "Pas un reflet de la gravité"],
    "Seuil",
    "Son taux ne reflète pas la gravité.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+> 3 fois la normale", "> 1,2 fois la normale", "> 50 fois la normale", "> 0,5 fois la normale")))
C(Carte("v71-358-11", "358-01", "seuils", "Une fois sur cinq", "unique", 3,
    "Pancréatites aiguës : quelle proportion évolue vers la nécrose ?",
    ["Environ 20 %"],
    ["Scanner à J3", "Risque d’infection"],
    "Proportion",
    "La nécrose s’infecte surtout après la première semaine.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Environ 20 %", "Environ 80 %", "Moins de 1 %", "Environ 60 %")))
C(Carte("v71-358-12", "358-10", "etiologies", "Dix ans d’alcool", "unique", 2,
    "Première poussée douloureuse chez un grand buveur : quelle maladie est déjà là ?",
    ["Pancréatite chronique sous-jacente"],
    ["Calcifications", "Plus de 80 g par jour"],
    "Terrain",
    "Les calcifications apparaissent après plusieurs années.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Pancréatite chronique sous-jacente", "Cancer du pancréas avancé", "Diabète de type 1", "Lithiase")))
C(Carte("v71-358-13", "358-10", "imagerie", "Chercher des calculs", "unique", 1,
    "Lipase très haute : quel examen, dans les 24 heures, cherche la cause biliaire ?",
    ["Échographie abdominale"],
    ["Vésicule", "Dans les 24 heures"],
    "Examen",
    "Le scanner est plus utile après 72 heures.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Échographie abdominale", "Scanner sans injection à J0", "Coloscopie", "Transit baryté")))
C(Carte("v71-358-14", "358-05", "complications", "La mort du deuxième temps", "unique", 2,
    "Pancréatite grave : quelle complication tue surtout après la deuxième semaine ?",
    ["Infection de la nécrose"],
    ["Reprise fébrile", "Défaillance d’organe nouvelle"],
    "Complication",
    "Elle provoque une nouvelle défaillance d’organe.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Infection de la nécrose", "Rupture de l’artère splénique", "Œdème pulmonaire", "Embolie graisseuse")))
C(Carte("v71-358-15", "358-05", "prises-en-charge", "Laisser mûrir", "unique", 3,
    "Coulée pancréatique septique : à quel moment est-elle entourée d’une paroi mûre ?",
    ["Après 4 semaines"],
    ["Collection organisée", "Drainage endoscopique plus sûr"],
    "Délai",
    "Un geste plus précoce saigne davantage.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Après 4 semaines", "Après 4 jours", "Dès la 24e heure", "Après 12 mois")))
C(Carte("v71-358-16", "358-05", "medicaments", "Entrer dans un tissu mort", "unique", 3,
    "Coulée pancréatique à entérobactéries : quelle famille d’antibiotiques y pénètre bien ?",
    ["Carbapénème"],
    ["Bonne diffusion tissulaire", "Couvre les anaérobies"],
    "Famille",
    "L’imipénem en est un exemple.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Carbapénème", "Aminoside en monothérapie", "Macrolide", "Glycopeptide")))
C(Carte("v71-358-17", "358-04", "etiologies", "Une douleur sans signe", "unique", 1,
    "Emboligène connu, ventre atrocement douloureux mais souple : quelle urgence vasculaire ?",
    ["Ischémie mésentérique"],
    ["Angioscanner abdominal", "Lactates parfois normaux au début"],
    "Urgence",
    "Des lactates normaux n’excluent pas le diagnostic.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Ischémie mésentérique", "Colique hépatique", "Appendicite", "Gastrite aiguë")))
C(Carte("v71-358-18", "358-04", "etiologies", "Un malaise et un flanc douloureux", "unique", 1,
    "Première colique néphrétique apparente à 72 ans, hypotendu : quel diagnostic vasculaire exclure ?",
    ["Rupture d’anévrisme aortique"],
    ["Fumeur", "Échographie au lit, bloc immédiat"],
    "Urgence",
    "On porte le patient au bloc sans attendre.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Rupture d’anévrisme aortique", "Dissection carotidienne", "Embolie pulmonaire", "Thrombose de la veine rénale")))
C(Carte("v71-358-19", "358-04", "signes", "Avant et après manger", "unique", 1,
    "Faim douloureuse du creux de l’estomac cédant à l’alimentation : quelle caractéristique d’ulcère ?",
    ["Rythmée par les repas"],
    ["Périodes de plusieurs semaines", "Calmée par les antiacides"],
    "Caractéristique",
    "La crise de pancréatite, elle, est continue.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Rythmée par les repas", "Majorée par la toux", "Permanente jour et nuit", "Déclenchée par la marche")))
C(Carte("v71-358-20", "358-04", "prises-en-charge", "Le cœur d’abord", "unique", 1,
    "Brûlure d’estomac et ECG anormal chez un diabétique : que faire avant l’endoscopie ?",
    ["Troponine et avis cardiologique"],
    ["Infarctus inférieur trompeur", "Endoscopie différée"],
    "Démarche",
    "Un infarctus inférieur peut mimer un ulcère.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Troponine et avis cardiologique", "Antiacide et retour à domicile", "Test respiratoire", "Transit baryté")))
C(Carte("v71-358-21", "358-02", "seuils", "Deux jours qui changent le pronostic", "unique", 3,
    "Insuffisance rénale au cours d’une pancréatite : quelle durée la rend « persistante » ?",
    ["Plus de 48 heures"],
    ["Forme grave", "Mortalité élevée"],
    "Durée",
    "La mortalité dépasse alors 30 %.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Plus de 48 heures", "Plus de 2 heures", "Plus de 12 heures", "Plus de 3 semaines")))
C(Carte("v71-358-22", "358-02", "sante-publique", "Un poids qui aggrave tout", "unique", 2,
    "Quel facteur nutritionnel augmente la mortalité d’une pancréatite aiguë ?",
    ["Obésité"],
    ["IMC supérieur à 30", "Nécrose et insuffisance respiratoire"],
    "Terrain",
    "La graisse viscérale entretient l’inflammation.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Obésité", "Maigreur constitutionnelle", "Régime végétarien", "Jeûne intermittent")))
C(Carte("v71-358-23", "358-02", "maladies", "Ce qui fait basculer", "unique", 2,
    "Classification d’Atlanta : quel événement sépare les formes bénignes des autres ?",
    ["Défaillance d’organe"],
    ["Rein, poumon, circulation", "Score de Marshall"],
    "Événement",
    "Rein, poumon et circulation sont évalués.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Défaillance d’organe", "Hyperlipasémie majeure", "Douleur transfixiante", "Vomissements répétés")))
C(Carte("v71-358-24", "358-02", "maladies", "La catégorie du milieu", "unique", 3,
    "Coulée de nécrose sans défaillance durable : quelle catégorie d’Atlanta ?",
    ["Modérément grave"],
    ["Complication locale", "Défaillance de moins de deux jours"],
    "Catégorie",
    "Une complication locale suffit à y entrer.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Modérément grave", "Bénigne", "Critique", "Chronique")))
C(Carte("v71-358-25", "358-02", "scores", "Pouls, souffle, fièvre, globules blancs", "unique", 2,
    "Fièvre, polypnée, pouls rapide, leucocytose : combien en faut-il pour parler de SIRS ?",
    ["2"],
    ["Pouls au-dessus de 90", "Leucocytes anormaux"],
    "Nombre",
    "Sa persistance prédit une défaillance.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+2", "1", "5", "6")))
C(Carte("v71-358-26", "358-02", "scores", "L’inflammation qui s’installe", "unique", 3,
    "Troisième jour de pancréatite, tachycardie et polypnée qui durent : quel syndrome prédictif ?",
    ["Syndrome de réponse inflammatoire systémique"],
    ["CRP au-dessus de 150", "Scanner à 72 heures"],
    "Syndrome",
    "La CRP à la 48e heure complète l’évaluation.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Syndrome de réponse inflammatoire systémique", "Syndrome de renutrition", "Syndrome de Mendelson", "Syndrome confusionnel nocturne")))
C(Carte("v71-358-27", "358-08", "scores", "Onze critères", "unique", 2,
    "Onze critères sur 48 heures pour une pancréatite : quelle valeur aujourd’hui ?",
    ["Plus recommandé"],
    ["Remplacé par le SIRS", "Calcul trop tardif"],
    "Valeur",
    "Un SIRS qui persiste plus de 48 heures suffit à alerter.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Plus recommandé", "Score de référence", "Obligatoire à l’admission", "Réservé aux enfants")))
C(Carte("v71-358-28", "358-08", "scores", "Les coulées au scanner", "unique", 1,
    "Quel radiologue a donné son nom au score de pancréatite ?",
    ["Balthazar"],
    ["Coulées et nécrose", "Stades A à E"],
    "Score",
    "Le scanner est fait au mieux après 72 heures.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Balthazar", "Forrest", "Bosniak", "Hinchey")))
C(Carte("v71-358-29", "358-08", "complications", "La fièvre qui revient", "unique", 2,
    "Nécrose pancréatique : à partir de quand redouter la surinfection ?",
    ["Après la 2e semaine"],
    ["Bulles de gaz au scanner", "Ponction parfois utile"],
    "Période",
    "Une antibioprophylaxie systématique n’est pas utile.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Après la 2e semaine", "Dès la première heure", "Au deuxième jour", "Après un an")))
C(Carte("v71-358-30", "358-03", "prises-en-charge", "Inutile de scanner aujourd’hui", "unique", 1,
    "Barre épigastrique dans le dos, lipase à 900 : faut-il un scanner pour conclure ?",
    ["Non, diagnostic acquis"],
    ["Deux critères sur trois", "Échographie pour les calculs"],
    "Réponse",
    "Un scanner trop précoce sous-estime la nécrose.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Non, diagnostic acquis", "Oui, toujours", "Oui, avant la perfusion", "Oui, sans injection")))
C(Carte("v71-358-31", "358-03", "imagerie", "Attendre la nécrose", "unique", 2,
    "Pancréatite confirmée lundi : quand programmer le scanner de gravité ?",
    ["À 72-96 heures"],
    ["Nécrose visible", "Score de Balthazar"],
    "Moment",
    "On l’avance seulement en cas de doute ou d’aggravation.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+À 72-96 heures", "À la première heure", "À la troisième semaine", "Après la sortie")))
C(Carte("v71-358-32", "358-03", "imagerie", "Trop d’images nuisent", "unique", 2,
    "Tableau franc et lipase très élevée : quelle place pour l’imagerie initiale ?",
    ["Inutile, sauf doute diagnostique"],
    ["Douleur typique", "Lipase > 3 N"],
    "Place",
    "L’échographie reste faite, mais pour chercher une cause.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Inutile, sauf doute diagnostique", "Obligatoire chez tous", "Réservée aux femmes", "Répétée chaque jour")))
C(Carte("v71-358-33", "358-15", "complications", "Une semaine après, un autre danger", "unique", 2,
    "Pancréatite aiguë : quelle cause pour les décès tardifs ?",
    ["Une infection de nécrose"],
    ["Après deux semaines", "Gaz au scanner"],
    "Cause",
    "Le premier pic, lui, est lié à la défaillance d’organes.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Une infection de nécrose", "Une défaillance multiviscérale initiale", "Une lithiase vésiculaire", "Une hypoglycémie")))
C(Carte("v71-358-34", "358-15", "complications", "La première semaine", "unique", 2,
    "Pronostic de la pancréatite aiguë : à quoi est dû le premier pic de mortalité ?",
    ["Une défaillance d’organes"],
    ["SIRS", "Moins de sept jours"],
    "Cause",
    "Le second pic est infectieux.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Une défaillance d’organes", "Une infection de nécrose", "Un cancer", "Une malnutrition")))
C(Carte("v71-358-35", "358-15", "complications", "Presque toujours guéri", "unique", 1,
    "Forme œdémateuse de pancréatite : quelle mortalité approximative ?",
    ["Moins de 2 % de décès"],
    ["Forme bénigne", "Quatre cas sur cinq"],
    "Mortalité",
    "La forme sévère, elle, tue 20 à 30 % des patients.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Moins de 2 % de décès", "20 à 30 % de décès", "10 à 15 % de décès", "Plus de 50 % de décès")))
C(Carte("v71-358-36", "358-12", "prises-en-charge", "Manger sans attendre la lipase", "unique", 7,
    "Pancréatite bénigne : quel moment choisir pour réalimenter ?",
    ["Dès que la douleur cède"],
    ["Régime léger d’emblée", "Lipase inutile"],
    "Moment",
    "Une alimentation précoce raccourcit le séjour.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Dès que la douleur cède", "Dès que la lipase est normale", "Après 7 jours de jeûne", "Après une IRM de contrôle")))
C(Carte("v71-358-37", "358-12", "medicaments", "Ni trop ni trop peu", "unique", 7,
    "WATERFALL, pancréatite aiguë : quel débit de perfusion est sorti gagnant ?",
    ["Modéré, 1,5 mL/kg/h"],
    ["Ringer lactate", "Surcharge évitée"],
    "Débit",
    "Un bolus de 10 mL/kg précède si le patient est hypovolémique.",
    ("Banks PA et al. Classification of acute pancreatitis 2012: revision of the Atlanta classification. Gut 2013;62:102-11", "https://doi.org/10.1136/gutjnl-2012-302779"), saisie=unique("+Modéré, 1,5 mL/kg/h", "Agressif, 10 mL/kg/h", "Restrictif, 0,2 mL/kg/h", "Agressif, 20 mL/kg/h")))
C(Carte("v71-358-38", "358-09", "imagerie", "Du gaz au mauvais endroit", "unique", 7,
    "Gaz dans une nécrose pancréatique au quinzième jour : que craindre ?",
    ["Surinfection"],
    ["Fièvre qui reprend", "Ponction ou drainage"],
    "Évolution",
    "On débute un carbapénème et on discute le drainage.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Surinfection", "Calcification", "Cicatrisation", "Hémorragie ancienne")))
C(Carte("v71-358-39", "358-09", "maladies", "Un liquide bien entouré", "unique", 7,
    "Collection liquidienne homogène, encapsulée, sans nécrose : quel nom à six semaines ?",
    ["Pseudokyste"],
    ["Pas d’épithélium", "Souvent régressif"],
    "Nom",
    "S’il contient des débris solides, on parle de nécrose organisée.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Pseudokyste", "Nécrose organisée", "Cystadénome", "Abcès froid")))
C(Carte("v71-358-40", "358-14", "seuils", "Le temps de faire une paroi", "unique", 7,
    "Collection aiguë péripancréatique : combien de temps avant qu’une coque l’entoure ?",
    ["4 semaines"],
    ["Classification d’Atlanta", "Pas de drainage précoce"],
    "Délai",
    "Avant ce terme, on évite d’y toucher sauf infection.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+4 semaines", "4 jours", "4 mois", "1 an")))
C(Carte("v71-358-41", "358-14", "complications", "L’artère splénique en danger", "unique", 7,
    "Hémorragie brutale au décours d’une pancréatite nécrosante : quelle lésion artérielle ?",
    ["Pseudoanévrisme rompu"],
    ["Artère splénique", "Embolisation"],
    "Lésion",
    "Le saignement peut sortir par la papille.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Pseudoanévrisme rompu", "Dissection aortique", "Thrombose cave", "Fistule carotidienne")))
C(Carte("v71-358-42", "358-14", "prises-en-charge", "Un trou dans l’estomac", "unique", 7,
    "Collection encapsulée pancréatique responsable de vomissements : quel geste mini-invasif ?",
    ["Drainage endoscopique"],
    ["Prothèse kystogastrique", "Repérage par ultrasons"],
    "Geste",
    "Une collection sans symptôme se surveille.",
    ("IAP/APA evidence-based guidelines for the management of acute pancreatitis. Pancreatology 2013;13:e1-15", "https://doi.org/10.1016/j.pan.2013.07.063"), saisie=unique("+Drainage endoscopique", "Gastrectomie partielle", "Pancréatectomie totale", "Lavage péritonéal")))
C(Carte("v71-358-43", "358-16", "maladies", "Un îlot emporté avec le reste", "unique", 7,
    "Alcool, calcifications, stéatorrhée, puis glycémies à 3 g/L : quel type de diabète ?",
    ["Pancréatoprive"],
    ["Glucagon aussi absent", "Hypoglycémies brutales"],
    "Type",
    "L’insuline est presque toujours nécessaire.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Pancréatoprive", "Type 1 auto-immun", "MODY", "Lipoatrophique")))
C(Carte("v71-358-44", "358-06", "biologie", "Un dosage arrivé trop tard", "unique", 5,
    "Pancréatite, transaminases normales au troisième jour : que dire d’une origine lithiasique ?",
    ["Cause biliaire non éliminée"],
    ["Cytolyse fugace", "Échographie"],
    "Interprétation",
    "Le pic survient dans les 48 premières heures.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Cause biliaire non éliminée", "Cause biliaire exclue", "Origine alcoolique prouvée", "Origine génétique certaine")))
C(Carte("v71-358-45", "358-11", "etiologies", "Un sérum laiteux", "unique", 4,
    "Pancréatite avec sérum lactescent : quelle cause ?",
    ["Hypertriglycéridémie"],
    ["Plus de 10 g/L", "Diabète, alcool"],
    "Cause",
    "Un traitement au long cours prévient la récidive.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Hypertriglycéridémie", "Hyperglycémie", "Hyperuricémie", "Hyperbilirubinémie")))
C(Carte("v71-358-46", "358-11", "etiologies", "Un antiépileptique en cause", "unique", 5,
    "Épileptique, douleur en barre et lipase élevée : quel traitement suspecter ?",
    ["Valproate"],
    ["Arrêt immédiat", "Ammoniémie"],
    "Médicament",
    "Azathioprine et didanosine sont aussi classiques.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Valproate", "Lévétiracétam", "Lamotrigine", "Clobazam")))
C(Carte("v71-358-47", "358-02", "signes", "Quarante-huit heures de trop", "unique", 7,
    "Pancréatite aiguë : quelle durée d’un SRIS annonce une défaillance ?",
    ["SRIS au-delà de 48 h"],
    ["Fièvre, tachycardie, polypnée, leucocytes", "CRP suivie aussi"],
    "Durée",
    "Une défaillance d’organe persistante définit la forme sévère.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+SRIS au-delà de 48 h", "SRIS de quelques minutes", "SRIS disparu en 6 h", "SRIS absent")))
C(Carte("v71-358-48", "358-03", "imagerie", "Une image pour rien", "unique", 6,
    "Épigastralgie typique, lipase à 900 : le scanner est-il exigé pour affirmer le diagnostic ?",
    ["Non, critères déjà réunis"],
    ["Douleur et enzyme suffisent", "Scanner à 72 h ou plus"],
    "Réponse",
    "Un scanner précoce se justifie si le diagnostic est douteux.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 358, pancréatite aiguë", "https://www.snfge.org"), saisie=unique("+Non, critères déjà réunis", "Oui, dans l’heure", "Oui, sans injection", "Oui, avant tout antalgique")))
