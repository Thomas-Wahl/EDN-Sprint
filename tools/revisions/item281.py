"""Item 281 · Pancréatite chronique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org")

LOT = Lot(items=[281], theme={281: "gastro"}, icone={281: "stomach"}, etiquette={281: "Pancréatite chronique"})
C = LOT.cartes.append

C(Carte("pchr-definition", "281-01", "maladies", "Définition de la pancréatite chronique", "single", 2,
    "Définition d’une pancréatite chronique ?",
    ["Inflammation chronique avec fibrose irréversible"],
    ["Irréversibilité", "Insuffisance exocrine et endocrine"],
    "Destruction progressive",
    "Pancréatite chronique : inflammation chronique du pancréas aboutissant à une fibrose irréversible, avec destruction progressive du parenchyme exocrine (insuffisance pancréatique exocrine, stéatorrhée) puis endocrine (diabète), calcifications et anomalies canalaires. Elle se distingue de la pancréatite aiguë, réversible, même si des poussées aiguës émaillent souvent les premières années.",
    CDU, saisie=unique("+Inflammation chronique et fibrose", "Poussées réversibles", "Tumeur kystique du pancréas", "Atteinte auto-immune")))
C(Carte("pchr-epidemio", "281-02", "sante-publique", "Épidémiologie de la pancréatite chronique", "multi", 3,
    "Épidémiologie de la pancréatite chronique alcoolique ?",
    ["Homme de 40-45 ans"],
    ["Sexe", "Cofacteur"],
    "Terrain",
    "Pancréatite chronique : incidence environ 10 pour 100 000 par an en France ; forme alcoolique typiquement chez l’homme (sex-ratio ≈ 4-5 hommes pour 1 femme) vers 40-45 ans, après plus de 10 ans de consommation importante ; tabagisme associé dans plus de 80 % des cas. Espérance de vie réduite, surtout par les comorbidités de l’alcool et du tabac (cancers ORL, bronchiques, cirrhose) plus que par la pancréatite elle-même.",
    CDU, saisie=multiple("+Prédominance masculine", "+Diagnostic vers 40-45 ans", "+Tabagisme associé très fréquent", "Prédominance chez la femme jeune", "Surtout après 75 ans")))
C(Carte("pchr-cause", "281-03", "etiologies", "Cause principale de pancréatite chronique", "single", 1,
    "Principale cause de pancréatite chronique ?",
    ["Alcool"],
    ["Cofacteur aggravant", "Cofacteur"],
    "Toxique",
    "L’alcool est la principale cause de pancréatite chronique en France (≈ 80 % des cas chez l’homme). Le tabac est un facteur de risque indépendant qui accélère l’évolution (calcifications, insuffisance) et augmente le risque de cancer du pancréas. Le sevrage alcoolique et tabagique est la base de la prise en charge. La lithiase biliaire donne des pancréatites aiguës, pas de pancréatite chronique.",
    CDU, saisie=unique("+Alcool", "Lithiase biliaire", "Hypertriglycéridémie", "Médicaments")))
C(Carte("pchr-rares", "281-04", "etiologies", "Causes rares de pancréatite chronique", "multi", 3,
    "Causes rares de pancréatite chronique ?",
    ["Pancréatite auto-immune"],
    ["Hérédité", "Hypercalcémie"],
    "Hors alcool",
    "Causes rares : génétiques (mutation PRSS1 héréditaire dominante, CFTR, SPINK1), pancréatite auto-immune (type 1 liée aux IgG4, type 2 associée aux MICI ; corticosensible), hypercalcémie chronique (hyperparathyroïdie primaire), obstructive (tumeur, sténose canalaire), pancréatite chronique tropicale. Le cancer du pancréas peut se révéler par une pancréatite. La lithiase biliaire et les médicaments ne donnent pas de pancréatite chronique.",
    CDU, saisie=multiple("+Pancréatite auto-immune", "+Mutation génétique (PRSS1, CFTR)", "+Hyperparathyroïdie primaire", "Lithiase vésiculaire", "Hépatite virale C")))
C(Carte("pchr-douleur", "281-05", "signes", "Douleur de pancréatite chronique", "multi", 2,
    "Caractéristiques de la douleur de pancréatite chronique ?",
    ["Épigastrique transfixiante"],
    ["Postprandiale", "Antéflexion antalgique"],
    "Topographie",
    "Douleur pancréatique : épigastrique ou de l’hypocondre gauche, transfixiante avec irradiation dorsale, intense, déclenchée par les repas (postprandiale, 1 à 3 h) et l’alcool, soulagée par l’antéflexion (position en chien de fusil) et l’aspirine ; elle entraîne une restriction alimentaire et un amaigrissement. Elle tend à s’atténuer après 5-10 ans d’évolution, quand le pancréas « s’éteint » (calcifications, insuffisance).",
    CDU, saisie=multiple("+Irradiation dorsale transfixiante", "+Déclenchée par les repas", "+Soulagée par l’antéflexion", "Soulagée par les repas", "Irradiation à l’épaule droite")))
C(Carte("pchr-complications", "281-06", "complications", "Complications de la pancréatite chronique", "match", 3,
    "Associez chaque complication à sa manifestation.",
    ["Sténose biliaire → ictère, cholestase"],
    ["Pseudokyste", "Hypertension portale segmentaire"],
    "Complications locales",
    "Complications : pseudokystes (douleur, compression, infection, rupture, hémorragie par pseudo-anévrysme), sténose de la voie biliaire principale intrapancréatique (cholestase, ictère), sténose duodénale (vomissements), thrombose de la veine splénique avec hypertension portale segmentaire (varices gastriques isolées, hémorragie digestive), épanchements riches en lipase (ascite, pleurésie), poussées de pancréatite aiguë, cancer du pancréas.",
    CDU, saisie=appariement(("Sténose biliaire", "Ictère cholestatique"), ("Sténose duodénale", "Vomissements postprandiaux"), ("Thrombose veine splénique", "Varices gastriques isolées"), ("Fistule pancréatique", "Ascite riche en lipase"))))
C(Carte("pchr-insuffisances", "281-06", "complications", "Insuffisances exocrine et endocrine", "multi", 2,
    "Manifestations de l’insuffisance pancréatique au stade tardif ?",
    ["Stéatorrhée"],
    ["Amaigrissement", "Glycémie"],
    "Exocrine et endocrine",
    "Insuffisance exocrine : stéatorrhée (selles grasses, abondantes, mastic) quand plus de 90 % de la sécrétion est perdue, amaigrissement, carences en vitamines liposolubles (A, D, E, K). Insuffisance endocrine : diabète insulinoprive (diabète de type 3c), avec risque d’hypoglycémies sévères (carence associée en glucagon). Les deux surviennent en moyenne 10 à 15 ans après le début.",
    CDU, saisie=multiple("+Stéatorrhée", "+Diabète insulinoprive", "+Carence en vitamine D", "Constipation chronique isolée", "Hypercalcémie")))
C(Carte("pchr-biologie", "281-07", "biologie", "Biologie de la pancréatite chronique", "multi", 3,
    "Biologie évocatrice de pancréatite chronique ?",
    ["Élastase fécale basse"],
    ["Glycémie", "Voies biliaires"],
    "Lipase souvent normale",
    "Biologie : lipasémie normale en dehors des poussées ; élastase fécale abaissée (< 200 µg/g) en cas d’insuffisance exocrine ; glycémie à jeun et HbA1c (diabète) ; cholestase (PAL, GGT, bilirubine) en cas de sténose biliaire ; marqueurs d’alcoolisme (VGM, GGT). La stéatorrhée se mesure sur fécalogramme (> 6-7 g/24 h). La lipase n’a aucune valeur diagnostique en dehors d’une poussée.",
    CDU, saisie=multiple("+Élastase fécale abaissée", "+Hyperglycémie", "+Cholestase si sténose biliaire", "Lipasémie > 3N", "Trypsine fécale augmentée")))
C(Carte("pchr-imagerie", "281-08", "imagerie", "Imagerie de la pancréatite chronique", "single", 2,
    "Examen de première intention devant suspicion de pancréatite chronique ?",
    ["Scanner abdominal injecté"],
    ["Calcifications", "Dilatation canalaire"],
    "Tomodensitométrie",
    "Scanner abdominal injecté en première intention : calcifications pancréatiques (pathognomoniques), dilatation irrégulière du canal de Wirsung, atrophie, pseudokystes, complications. Si scanner normal ou douteux (forme précoce) : IRM avec cholangio-pancréato-IRM (anomalies canalaires, test à la sécrétine) et/ou écho-endoscopie (la plus sensible au stade précoce). La radiographie de l’abdomen sans préparation n’est plus recommandée. La CPRE n’est que thérapeutique.",
    CDU, saisie=unique("+Scanner abdominal injecté", "CPRE diagnostique", "Abdomen sans préparation", "Scintigraphie")))
C(Carte("pchr-evolution", "281-09", "complications", "Chronologie de la pancréatite chronique", "order", 3,
    "Ordonnez l’évolution typique de la pancréatite chronique alcoolique.",
    ["Poussées douloureuses et aiguës"],
    ["Calcifications", "Diabète"],
    "Sur 10-20 ans",
    "Chronologie : phase initiale (0-5 ans) dominée par les douleurs et les poussées de pancréatite aiguë, avec pseudokystes ; puis calcifications (5-10 ans) ; enfin insuffisance exocrine (stéatorrhée) et endocrine (diabète) après 10-15 ans, avec atténuation des douleurs. Le risque de cancer du pancréas augmente tout au long de l’évolution.",
    CDU, saisie=ordre("Poussées douloureuses et aiguës", "Calcifications pancréatiques", "Stéatorrhée et diabète", "Extinction de la douleur")))
C(Carte("pchr-pec", "281-10", "prises-en-charge", "Traitement de la pancréatite chronique", "multi", 2,
    "Principes du traitement de la pancréatite chronique ?",
    ["Sevrage alcool et tabac"],
    ["Enzymes", "Insuline"],
    "Prise en charge globale",
    "Prise en charge : sevrage alcoolique et tabagique (ralentit l’évolution, réduit la douleur et le risque de cancer) ; antalgiques par paliers (paracétamol, puis tramadol, prudence avec la morphine) ; traitement endoscopique (extraction de calculs, drainage de pseudokyste, prothèse) ou chirurgical des douleurs rebelles ; insuffisance exocrine : extraits pancréatiques gastroprotégés pendant les repas, sans régime pauvre en graisses, supplémentation vitaminique (D) ; diabète : insuline le plus souvent ; dénutrition et ostéoporose à rechercher.",
    CDU, saisie=multiple("+Sevrage alcoolique et tabagique", "+Extraits pancréatiques aux repas", "+Insulinothérapie si diabète", "Régime sans graisses strict", "Opiacés forts en première intention")))
C(Carte("pchr-extraits", "281-10", "medicaments", "Extraits pancréatiques", "single", 3,
    "Moment de prise des extraits pancréatiques ?",
    ["Pendant les repas"],
    ["Stéatorrhée", "Gélules gastroprotégées"],
    "Avec l’alimentation",
    "Les extraits pancréatiques (lipase gastroprotégée) se prennent pendant les repas et les collations, à dose adaptée à la stéatorrhée et au poids, éventuellement associés à un IPP si réponse insuffisante. L’alimentation reste normale en graisses. L’efficacité s’évalue sur le poids, les selles et l’état nutritionnel.",
    CDU, saisie=unique("+Pendant les repas", "À jeun le matin", "Au coucher", "Lors des poussées")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pchr-definition": "edn-281-01-v58",
    "pchr-complications": "edn-281-06-v58",
    "pchr-epidemio": "lot-281-02",
    "pchr-cause": "lot-281-03",
    "pchr-rares": "lot-281-04",
    "pchr-douleur": "lot-281-05",
    "pchr-biologie": "lot-281-07",
    "pchr-imagerie": "lot-281-08",
    "pchr-evolution": "lot-281-09",
    "pchr-pec": "lot-281-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("pchr-o-dl2", "281-05", "signes", "Évolution de la douleur pancréatique", "unique", 4,
    "Pancréatite chronique : évolution de la douleur avec les années ?",
    ["Atténuation après 5-10 ans"],
    ["Insuffisance", "Calcifications"],
    "Évolution",
    "La douleur tend à s’atténuer après 5-10 ans d’évolution, quand apparaissent les calcifications et les insuffisances exocrine (stéatorrhée) et endocrine (diabète).",
    CDU, saisie=unique("+Atténuation après 5-10 ans", "Majoration progressive", "Disparition après 6 mois", "Douleur dès la naissance")))
C(Carte("pchr-o-eti1", "281-03", "etiologies", "Pancréatite chronique : alcool et tabac", "truefalse", 3,
    "Causes de pancréatite chronique : vrai ou faux ?",
    ["Évaluer"],
    ["Alcool", "Cancer"],
    "Étiologie",
    "Alcool : principale cause (≈ 80 % des cas chez l’homme). Tabac : facteur de risque indépendant qui accélère l’évolution (calcifications) et augmente le risque de cancer du pancréas ; le sevrage alcoolo-tabagique est la base de la prise en charge. La lithiase biliaire donne des pancréatites aiguës, pas chroniques.",
    CDU, saisie=vrai_faux("V Tabac accélère l’évolution | Tabac ralentit l’évolution", "V Lithiase biliaire cause des pancréatites aiguës | Lithiase biliaire cause principale de forme chronique", "V Alcool ≈ 80 % chez l’homme | Alcool ≈ 8 % chez l’homme")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("pchr-l-def1", "281-01", "maladies", "Pancréatite chronique : définition", "truefalse", 3,
    "Évolution d’une pancréatite chronique : vrai ou faux ?",
    ["Évaluer"],
    ["Pancréas", "Fibrose"],
    "Définition",
    "La pancréatite chronique est une inflammation chronique avec fibrose et destruction progressive du parenchyme exocrine, anomalies canalaires et calcifications, aboutissant à une insuffisance pancréatique exocrine puis endocrine. Elle se distingue de la pancréatite aiguë par son irréversibilité, même si des poussées aiguës émaillent souvent les premières années.",
    CDU, saisie=vrai_faux("V Lésions irréversibles | Lésions réversibles à l’arrêt de l’alcool", "V Exocrine puis endocrine | Endocrine puis exocrine", "V Poussées aiguës au début | Poussées aiguës exclues")))
C(Carte("pchr-l-def2", "281-01", "maladies", "Évolution de la pancréatite chronique", "order", 3,
    "Pancréatite chronique alcoolique : chronologie habituelle ?",
    ["Poussées aiguës douloureuses", "Calcifications pancréatiques", "Insuffisance exocrine", "Diabète"],
    ["Pancréas", "Fibrose"],
    "Évolution",
    "Évolution typique : poussées aiguës douloureuses dans les premières années, puis calcifications, insuffisance pancréatique exocrine (stéatorrhée) et enfin endocrine (diabète), souvent après 10 à 20 ans ; la douleur tend à diminuer avec la destruction du parenchyme.",
    CDU, saisie=ordre("Poussées aiguës douloureuses", "Calcifications pancréatiques", "Insuffisance exocrine", "Diabète")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pchr-a-pec1", "281-10", "prises-en-charge", "Extraits pancréatiques", "truefalse", 3,
    "Insuffisance pancréatique exocrine : traitement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Stéatorrhée", "Enzymes"],
    "Substitution",
    "Extraits pancréatiques gastro-protégés pendant les repas, à dose adaptée à la stéatorrhée, éventuellement associés à un IPP si réponse insuffisante ; alimentation normale en graisses ; efficacité jugée sur le poids et la stéatorrhée.",
    CDU, saisie=vrai_faux("V Extraits pris pendant les repas | Extraits pris à jeun le soir", "V Alimentation normale en graisses | Régime pauvre en graisses conseillé", "V Efficacité jugée sur le poids | Efficacité jugée sur la lipasémie")))
C(Carte("pchr-a-pec2", "281-10", "prises-en-charge", "Douleur de pancréatite chronique", "order", 4,
    "Douleur de pancréatite chronique : escalade ?",
    ["Sevrage alcool et tabac", "Antalgiques", "Traitement endoscopique", "Chirurgie"],
    ["Escalade", "Rebelle"],
    "Étapes",
    "Sevrage alcoolo-tabagique et antalgiques d’abord, puis traitement endoscopique (lithotritie, prothèse) ou chirurgical des douleurs rebelles.",
    CDU, saisie=ordre("Sevrage alcool et tabac", "Antalgiques", "Traitement endoscopique", "Chirurgie")))
C(Carte("pchr-a-ima1", "281-08", "imagerie", "Imagerie de pancréatite chronique", "multiple", 3,
    "Pancréatite chronique : signes de scanner évocateurs ?",
    ["Calcifications", "Wirsung dilaté irrégulier", "Atrophie"],
    ["Canal", "Glande"],
    "Tomodensitométrie",
    "Scanner : calcifications pancréatiques, dilatation irrégulière du canal de Wirsung, atrophie. La cholangio-pancréato-IRM et l’écho-endoscopie (la plus sensible au stade précoce) montrent les anomalies canalaires. L’ASP n’est plus recommandé.",
    CDU, saisie=multiple("+Calcifications", "+Wirsung dilaté irrégulier", "+Atrophie", "Pneumopéritoine", "Aérobilie franche")))
C(Carte("pchr-a-ima2", "281-08", "imagerie", "Pancréatite chronique précoce", "unique", 4,
    "Pancréatite chronique débutante : examen le plus sensible ?",
    ["Écho-endoscopie"],
    ["Début", "Précoce"],
    "Sensibilité",
    "Au stade précoce, l’écho-endoscopie est l’examen le plus sensible ; la radiographie d’abdomen sans préparation n’est plus recommandée.",
    CDU, saisie=unique("+Écho-endoscopie", "ASP", "Échographie transabdominale", "Scintigraphie")))
C(Carte("pchr-a-cpl1", "281-06", "maladies", "Complications de pancréatite chronique", "multiple", 3,
    "Pancréatite chronique : complications à reconnaître ?",
    ["Pseudokystes", "Cholestase", "Poussées aiguës"],
    ["Évolution", "Glande"],
    "Complications",
    "Poussées de pancréatite aiguë, pseudokystes, sténose de la voie biliaire principale intrapancréatique (cholestase), épanchements riches en lipase, hémorragie par pseudo-anévrysme ; insuffisance exocrine et diabète vers 10-15 ans.",
    CDU, saisie=multiple("+Pseudokystes", "+Cholestase", "+Poussées aiguës", "Hémochromatose", "Polyglobulie")))
C(Carte("pchr-a-cpl2", "281-06", "seuils", "Stéatorrhée de pancréatite chronique", "unique", 3,
    "Stéatorrhée pancréatique : perte de sécrétion nécessaire ?",
    ["Plus de 90 %"],
    ["Exocrine", "Réserve"],
    "Seuil",
    "La stéatorrhée n’apparaît que quand plus de 90 % de la sécrétion exocrine est perdue ; insuffisance exocrine et diabète surviennent en moyenne 10 à 15 ans après le début.",
    CDU, saisie=unique("+Plus de 90 %", "Plus de 25 %", "Plus de 50 %", "Plus de 10 %")))
C(Carte("pchr-a-bio1", "281-07", "biologie", "Biologie de pancréatite chronique", "truefalse", 3,
    "Biologie de la pancréatite chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fécalogramme", "Lipase"],
    "Biologie",
    "La lipase n’a pas de valeur diagnostique en dehors d’une poussée. La stéatorrhée se mesure sur fécalogramme (> 6-7 g/24 h). Rechercher les marqueurs d’alcoolisme (GGT, VGM, CDT).",
    CDU, saisie=vrai_faux("V Lipase utile seulement en poussée | Lipase élevée en continu diagnostique", "V Stéatorrhée au-delà de 6-7 g/24 h | Stéatorrhée au-delà de 1 g/24 h", "V VGM élevé évoque l’alcool | VGM élevé évoque une carence martiale")))
C(Carte("pchr-a-eti1", "281-04", "etiologies", "Pancréatite auto-immune", "match", 4,
    "Pancréatite auto-immune : type et association ?",
    ["Appariement"],
    ["Auto-immunité", "Corticosensible"],
    "Types",
    "Type 1 : maladie liée aux IgG4, sujet âgé, atteinte multi-organe. Type 2 : sujet jeune, associée aux MICI.",
    CDU, saisie=appariement(("Type 1", "Maladie à IgG4"), ("Type 2", "Maladie inflammatoire intestinale"), ("Hypercalcémie chronique", "Hyperparathyroïdie"))))
C(Carte("pchr-a-eti2", "281-04", "etiologies", "Causes rares de pancréatite chronique", "multiple", 3,
    "Pancréatite chronique sans alcool : étiologies ?",
    ["Hypercalcémie chronique", "Mucoviscidose", "Mutation génétique"],
    ["Rare", "Jeune"],
    "Étiologies",
    "Hors alcool et tabac : hypercalcémie chronique (hyperparathyroïdie), causes génétiques (PRSS1, CFTR), auto-immune, obstructive (sténose canalaire, tumeur). La lithiase biliaire donne des pancréatites aiguës, pas chroniques.",
    CDU, saisie=multiple("+Hypercalcémie chronique", "+Mucoviscidose", "+Mutation génétique", "Lithiase biliaire", "Hypothyroïdie")))
C(Carte("pchr-a-evo1", "281-09", "maladies", "Évolution de pancréatite chronique", "order", 3,
    "Pancréatite chronique alcoolique : chronologie ?",
    ["Douleurs et poussées", "Pseudokystes et cholestase", "Calcifications", "Insuffisance exocrine et diabète"],
    ["Années", "Histoire"],
    "Chronologie",
    "0-5 ans : douleurs et poussées ; 5-10 ans : complications (pseudokystes, cholestase) ; calcifications ; après 10-15 ans : insuffisance exocrine et endocrine, douleur qui s’atténue. Le risque de cancer augmente tout au long de l’évolution.",
    CDU, saisie=ordre("Douleurs et poussées", "Pseudokystes et cholestase", "Calcifications", "Insuffisance exocrine et diabète")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("pchr-c-epi1", "281-02", "sante-publique", "Épidémiologie de la pancréatite chronique", "truefalse", 3,
    "Pancréatite chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alcool", "Incidence"],
    "Épidémiologie",
    "Incidence environ 10 pour 100 000 par an en France, sex-ratio ≈ 4-5 hommes pour 1 femme, souvent après plus de 10 ans de consommation importante d’alcool ; espérance de vie réduite, surtout par les comorbidités de l’alcool et du tabac.",
    CDU, saisie=vrai_faux("V Sex-ratio ≈ 4-5 hommes pour 1 femme | Sex-ratio ≈ 1 homme pour 4 femmes", "V Après plus de 10 ans d’alcool | Après 6 mois d’alcool", "V Décès surtout par comorbidités | Décès surtout par la pancréatite elle-même")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("pchr-x2-dou1", "281-05", "signes", "Douleur de pancréatite chronique", "truefalse", 2,
    "Douleur de pancréatite chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pancréas", "Alcool"],
    "Douleur",
    "Douleur pancréatique : épigastrique ou de l’hypocondre gauche, transfixiante, irradiant dans le dos, calmée par la position en chien de fusil et l’aspirine, déclenchée par les repas ; elle entraîne une restriction alimentaire (amaigrissement). Elle tend à diminuer quand le pancréas « s’éteint » (insuffisance exocrine et endocrine).",
    CDU, saisie=vrai_faux("V Antéflexion antalgique | Antéflexion aggravante", "V Déclenchée par les repas | Calmée par les repas", "V Diminue quand le pancréas s’éteint | Augmente quand le pancréas s’éteint")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pchr-e3-gen1", "281-03", "etiologies", "Pancréatite chronique : causes non alcooliques", "multiple", 2,
    "Pancréatite chronique : causes en dehors de l’alcool ?",
    ["Mutation CFTR", "Pancréatite auto-immune", "Hyperparathyroïdie"],
    ["Pancréas", "Causes"],
    "Causes",
    "Pancréatite chronique : alcool (cause principale, avec le tabac comme cofacteur) ; autres : génétique (PRSS1, SPINK1, CFTR), auto-immune (IgG4), obstructive (tumeur, sténose), hypercalcémie (hyperparathyroïdie), idiopathique ; tabac : facteur de risque indépendant.",
    CDU, saisie=multiple("+Mutation CFTR", "+Pancréatite auto-immune", "+Hyperparathyroïdie", "Lithiase vésiculaire isolée", "Ulcère gastrique")))
C(Carte("pchr-e3-img1", "281-08", "imagerie", "Pancréatite chronique : IRM", "unique", 3,
    "Pancréatite chronique : examen pour l’analyse des canaux pancréatiques ?",
    ["Pancréato-IRM"],
    ["Pancréas", "Imagerie"],
    "Examen",
    "Imagerie de la pancréatite chronique : scanner abdominal injecté en première intention (calcifications, dilatation du Wirsung, atrophie, pseudokystes) ; bili-IRM/pancréato-IRM (analyse canalaire, test à la sécrétine) ; écho-endoscopie (formes débutantes, plus sensible, ponction).",
    CDU, saisie=unique("+Pancréato-IRM", "Radiographie d’abdomen sans préparation", "Échographie abdominale isolée", "Scintigraphie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-281-01", "281-05", "complications", "Pancréatite chronique", "unique", 7,
    "Douleurs épigastriques chroniques alcooliques et tabac : quel cancer survient plus souvent ?",
    ["Adénocarcinome du pancréas"],
    ["Surtout après 20 ans", "Tabac"],
    "Complication",
    "Altération de l’état général : scanner.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Adénocarcinome du pancréas", "Cancer de l’estomac", "Cancer du côlon", "Cancer du rein")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-281-02", "281-03", "etiologies", "Pancréatite chronique", "unique", 7,
    "Pancréatite chronique avant 20 ans, plusieurs cas familiaux : quel gène ?",
    ["PRSS1"],
    ["Trypsinogène cationique", "Aussi SPINK1, CFTR"],
    "Génétique",
    "Risque de cancer majoré.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+PRSS1", "MEN1", "APC", "ATP7B")))
C(Carte("v70-281-03", "281-10", "medicaments", "Pancréatite chronique", "unique", 7,
    "Diabète de la pancréatite chronique : quel risque particulier sous insuline ?",
    ["Hypoglycémie sévère"],
    ["Glucagon effondré aussi", "Apports irréguliers"],
    "Traitement",
    "Objectif HbA1c plus souple.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Hypoglycémie sévère", "Acidocétose constante", "Prise de poids majeure", "Hyperkaliémie")))
C(Carte("v71-281-01", "281-07", "seuils", "Élastase fécale", "unique", 6,
    "Élastase fécale : au-dessous de quel taux évoquer une insuffisance pancréatique exocrine ?",
    ["200 µg/g"],
    ["Selles", "Stéatorrhée"],
    "Seuil",
    "Au-dessous de 200 µg/g de selles. Le dosage est facile, mais peu sensible dans les formes légères et faussement bas en cas de diarrhée liquide.",
    ("HaPanEU, 2017", "https://doi.org/10.1177/2050640616684695"), saisie=unique("+200 µg/g", "20 µg/g", "2 000 µg/g", "5 µg/g")))
C(Carte("v71-281-02", "281-06", "biologie", "Vitamines et pancréas", "unique", 5,
    "Insuffisance pancréatique exocrine : quelles vitamines rechercher en premier ?",
    ["A, D, E et K"],
    ["Graisses", "Ostéoporose"],
    "Carence",
    "Les vitamines liposolubles sont mal absorbées avec les graisses : doser surtout la vitamine D et surveiller l’os.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+A, D, E et K", "B1, B6 et PP", "C et B9", "B2, B5 et B8")))
C(Carte("v71-281-03", "281-04", "medicaments", "Pancréatite auto-immune", "unique", 6,
    "Pancréatite auto-immune : quel traitement donne une réponse rapide ?",
    ["Corticoïdes"],
    ["Pancréas en saucisse", "IgG4"],
    "Traitement",
    "La réponse aux corticoïdes est spectaculaire et fait partie des critères diagnostiques. Écarter d’abord un cancer du pancréas.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Corticoïdes", "Interféron", "Antibiotiques", "Colchicine")))
C(Carte("v71-281-04", "281-04", "biologie", "IgG4", "unique", 6,
    "Pancréatite auto-immune de type 1 : quel dosage sanguin oriente ?",
    ["IgG4"],
    ["Pancréas en saucisse", "Fibrose"],
    "Immunologie",
    "Le type 1 est l’atteinte pancréatique de la maladie à IgG4 : fibrose, atteinte biliaire, salivaire ou rétropéritonéale possible.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+IgG4", "IgE totales", "Alpha-1-antitrypsine", "Complément C4")))
C(Carte("v71-281-05", "281-06", "complications", "Thrombose et pancréatite chronique", "unique", 7,
    "Pancréatite chronique : quelle veine se thrombose le plus souvent ?",
    ["Veine splénique"],
    ["Contact du pancréas", "Splénomégalie"],
    "Complication vasculaire",
    "La veine splénique longe le pancréas. Sa thrombose crée une hypertension portale segmentaire : grosse rate et varices gastriques, foie normal.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Veine splénique", "Veine rénale gauche", "Veine cave inférieure", "Veine iliaque")))
C(Carte("v71-281-06", "281-06", "mecanismes", "Ictère de la pancréatite chronique", "unique", 6,
    "Ictère au cours d’une pancréatite chronique : quel mécanisme évoquer ?",
    ["Compression du cholédoque"],
    ["Tête du pancréas", "Cholestase"],
    "Mécanisme",
    "Le cholédoque traverse la tête du pancréas : fibrose, pseudokyste ou cancer le compriment.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Compression du cholédoque", "Hémolyse aiguë", "Cytolyse virale", "Hyperbilirubinémie de Gilbert")))
C(Carte("v71-281-07", "281-06", "maladies", "Diabète pancréatique", "unique", 7,
    "Diabète secondaire à une pancréatite chronique : quel type dans la classification ?",
    ["Type 3c"],
    ["Destruction des îlots", "Glucagon bas"],
    "Classification",
    "Diabète pancréatoprive, dit de type 3c : défaut d’insuline et de glucagon, donc hypoglycémies sévères possibles.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Type 3c", "Type 1", "Type 2", "Type MODY")))
C(Carte("v71-281-08", "281-10", "medicaments", "Dose d’extraits pancréatiques", "unique", 8,
    "Extraits pancréatiques : quelle dose de lipase par repas principal ?",
    ["40 000 à 50 000 unités"],
    ["Demi-dose aux collations", "Pendant le repas"],
    "Dose",
    "40 000 à 50 000 unités par repas principal, la moitié pour une collation, puis ajuster sur les selles et le poids.",
    ("HaPanEU, 2017", "https://doi.org/10.1177/2050640616684695"), saisie=unique("+40 000 à 50 000 unités", "1 000 à 2 000 unités", "200 000 à 300 000 unités", "5 000 à 8 000 unités")))
C(Carte("v71-281-09", "281-01", "maladies", "Une glande qui durcit", "unique", 1,
    "Alcoolique, calcifications pancréatiques, douleurs après les repas : comment définir sa maladie ?",
    ["Inflammation chronique et fibrose"],
    ["Insuffisance exocrine puis diabète", "Lésions irréversibles"],
    "Définition",
    "Insuffisance exocrine et diabète s’installent ensuite.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Inflammation chronique et fibrose", "Nécrose aiguë et guérison", "Prolifération tumorale", "Infiltration graisseuse seule")))
C(Carte("v71-281-10", "281-03", "etiologies", "Le verre et le pancréas", "unique", 1,
    "Homme de 45 ans, calcifications pancréatiques : quelle cause envisager d’abord ?",
    ["Alcool"],
    ["Tabac, cofacteur", "Dix ans de consommation"],
    "Cause",
    "Le tabac aggrave son effet.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Alcool", "Lithiase vésiculaire", "Mucoviscidose", "Hyperparathyroïdie")))
C(Carte("v71-281-11", "281-03", "etiologies", "Douleurs de famille", "unique", 3,
    "Pancréatites depuis l’âge de dix ans, père et tante atteints : quel gène analyser ?",
    ["PRSS1"],
    ["Trypsinogène", "Transmission dominante"],
    "Gène",
    "Il code le trypsinogène.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+PRSS1", "HFE", "ATP7B", "BRCA1")))
C(Carte("v71-281-12", "281-10", "complications", "Plus d’insuline, plus de glucagon", "unique", 3,
    "Diabète pancréatoprive : pourquoi l’insuline s’y manie-t-elle avec prudence ?",
    ["Hypoglycémie sévère"],
    ["Glucagon absent", "Repas sautés et alcool"],
    "Risque",
    "Les cellules alpha sont détruites avec les cellules bêta.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Hypoglycémie sévère", "Allergie immédiate", "Cétose constante", "Hypertension artérielle")))
C(Carte("v71-281-13", "281-10", "medicaments", "Des gélules au milieu du repas", "unique", 2,
    "Stéatorrhée pancréatique : quelle quantité de lipase apporter à chaque repas principal ?",
    ["40 000 à 50 000 unités"],
    ["Pendant le repas", "Moitié pour une collation"],
    "Quantité",
    "On ajoute un inhibiteur de la pompe à protons si échec.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+40 000 à 50 000 unités", "400 à 500 unités", "1 000 à 2 000 unités", "2 à 3 millions d’unités")))
C(Carte("v71-281-14", "281-05", "complications", "Une douleur ancienne qui change", "unique", 7,
    "Douleur épigastrique ancienne d’un alcoolotabagique, amaigrissement récent : quel cancer craindre ?",
    ["Un cancer du pancréas"],
    ["Tabac et alcool", "Diabète déséquilibré"],
    "Cancer",
    "Le scanner et l’écho-endoscopie cherchent une masse.",
    ("CDU-HGE · Référentiel, item 281 Pancréatite chronique", "https://www.snfge.org"), saisie=unique("+Un cancer du pancréas", "Un cancer de la prostate", "Un lymphome cutané", "Un cancer de la thyroïde")))
