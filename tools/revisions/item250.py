"""Item 250 · Dénutrition chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

HAS19 = ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr")
HAS21 = ("HAS-FFN 2021 · Diagnostic de la dénutrition chez la personne de 70 ans et plus", "https://www.has-sante.fr")
CEN = ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org")

LOT = Lot(items=[250], theme={250: "endo"}, icone={250: "metabolism"}, etiquette={250: "Dénutrition"})
C = LOT.cartes.append

C(Carte("dnut-epidemio", "250-01", "sante-publique", "Épidémiologie de la dénutrition", "truefalse", 2,
    "Épidémiologie de la dénutrition : vrai ou faux ?",
    ["Fréquente à l’hôpital et en EHPAD, sous-diagnostiquée"],
    ["Hôpital", "EHPAD"],
    "Épidémiologie",
    "La dénutrition touche environ 2 millions de personnes en France : 20 à 40 % des patients hospitalisés (davantage en gériatrie et en cancérologie), 15 à 40 % des résidents d’EHPAD, 4 à 10 % des personnes âgées vivant à domicile, et 10 à 20 % des enfants hospitalisés. Elle reste largement sous-diagnostiquée, d’où la pesée systématique à chaque consultation et à l’admission. L’obésité n’exclut pas la dénutrition.",
    HAS19, saisie=vrai_faux("V La dénutrition touche une forte proportion des patients hospitalisés | La dénutrition est rare chez les patients hospitalisés", "V Elle est fréquente en EHPAD | Elle est rare en EHPAD", "V Un patient obèse peut être dénutri | Un patient obèse ne peut pas être dénutri", "F Elle a disparu dans les pays riches | Elle reste fréquente dans les pays riches", "F Elle ne concerne pas l’enfant hospitalisé | Elle concerne aussi l’enfant hospitalisé")))
C(Carte("dnut-fdr-adulte", "250-02", "etiologies", "Facteurs de risque chez l’adulte", "multi", 2,
    "Quels facteurs favorisent la dénutrition chez l’adulte ?",
    ["Maladies chroniques, cancer, isolement, troubles bucco-dentaires, dépression, alcool"],
    ["Apports", "Besoins accrus"],
    "Facteurs de risque",
    "La dénutrition résulte d’une baisse des apports (anorexie, troubles bucco-dentaires, dysphagie, régimes restrictifs, dépression, démence, isolement, précarité, alcool, polymédication), d’une malabsorption (maladies digestives, chirurgie digestive) ou d’une augmentation des besoins (cancer, infection, inflammation chronique, insuffisances d’organe, escarres, chirurgie). Plusieurs facteurs s’associent souvent.",
    CEN, saisie=multiple("+Cancer évolutif", "+Isolement social", "+Mauvais état dentaire", "+Dépression", "+Régime sans sel strict", "Activité physique régulière")))
C(Carte("dnut-fdr-enfant", "250-03", "etiologies", "Facteurs de risque chez l’enfant", "multi", 2,
    "Quels facteurs favorisent la dénutrition chez l’enfant ?",
    ["Maladie chronique, malabsorption, négligence, précarité, anorexie mentale"],
    ["Malabsorption", "Contexte familial"],
    "Facteurs de risque pédiatriques",
    "Chez l’enfant : maladies chroniques (mucoviscidose, cardiopathie congénitale, insuffisance rénale, MICI, cancer, encéphalopathie avec troubles de déglutition), malabsorption (maladie cœliaque), prématurité et pathologies néonatales, troubles de l’oralité, négligence ou maltraitance, précarité, régimes d’exclusion inadaptés, anorexie mentale à l’adolescence.",
    CEN, saisie=multiple("+Mucoviscidose", "+Maladie cœliaque", "+Négligence parentale", "+Anorexie mentale à l’adolescence", "Allaitement maternel exclusif six mois", "Diversification débutée à 5 mois")))
C(Carte("dnut-consequences", "250-04", "complications", "Conséquences de la dénutrition", "multi", 1,
    "Quelles sont les conséquences de la dénutrition ?",
    ["Infections, escarres, sarcopénie, chutes, perte d’autonomie, mortalité accrue"],
    ["Immunodépression", "Durée de séjour"],
    "Conséquences",
    "La dénutrition entraîne : immunodépression et infections, retard de cicatrisation et escarres, sarcopénie, chutes et fractures, perte d’autonomie, asthénie, toxicité accrue des médicaments (hypoalbuminémie), complications postopératoires, allongement des durées d’hospitalisation, réhospitalisations et surmortalité. Chez l’enfant : retard de croissance staturopondérale et pubertaire, retentissement cognitif.",
    CEN, saisie=multiple("+Infections", "+Escarres", "+Chutes", "+Surmortalité", "+Retard de croissance chez l’enfant", "Hypertension artérielle")))
C(Carte("dnut-enfant", "250-05", "signes", "Critères diagnostiques chez l’enfant", "multi", 1,
    "Quels critères phénotypiques définissent une dénutrition chez l’enfant ?",
    ["Perte de poids, IMC bas, stagnation pondérale, ralentissement statural"],
    ["Carnet de santé", "Critère étiologique"],
    "Diagnostic chez l’enfant",
    "Le diagnostic repose sur au moins un critère phénotypique et au moins un critère étiologique. Phénotypiques : perte de poids d’au moins 5 % en 1 mois ou 10 % en 6 mois ou par rapport au poids habituel, IMC inférieur à la courbe IOTF 18,5, stagnation pondérale (infléchissement de la courbe de poids), réduction de la masse ou de la fonction musculaire, ralentissement de la vitesse de croissance staturale. Étiologiques : réduction des apports, absorption réduite, situation d’agression. Les courbes de croissance sont indispensables.",
    HAS19, saisie=multiple("+Perte de poids d’au moins 5 % en 1 mois", "+IMC sous la courbe IOTF 18,5", "+Stagnation pondérale", "+Ralentissement de la vitesse de croissance staturale", "Albuminémie basse isolée", "Taille supérieure au 97e percentile")))
C(Carte("dnut-adulte", "250-06", "signes", "Critères diagnostiques de l’adulte de moins de 70 ans", "sort", 1,
    "Critère phénotypique ou étiologique de dénutrition (adulte) ?",
    ["Phénotypiques : poids, IMC < 18,5, muscle ; étiologiques : apports, absorption, agression"],
    ["Un de chaque", "IMC 18,5"],
    "Diagnostic chez l’adulte",
    "Diagnostic (HAS 2019) : au moins 1 critère phénotypique (perte de poids d’au moins 5 % en 1 mois ou 10 % en 6 mois ou par rapport au poids habituel avant la maladie ; IMC inférieur à 18,5 kg/m² ; réduction quantifiée de la masse ou de la fonction musculaire) et au moins 1 critère étiologique (réduction des apports d’au moins 50 % pendant plus d’une semaine ou toute réduction pendant plus de 2 semaines ; absorption réduite ; situation d’agression : inflammation, cancer, infection). Dénutrition sévère : IMC ≤ 17, perte de poids d’au moins 10 % en 1 mois ou 15 % en 6 mois, albuminémie ≤ 30 g/L.",
    HAS19, saisie=tri("Critère phénotypique", "Critère étiologique", a=["Perte de 6 % du poids en 1 mois", "IMC à 17,8 kg/m²", "Force de préhension diminuée"], b=["Apports réduits de moitié depuis 10 jours", "Maladie de Crohn avec malabsorption", "Cancer évolutif"])))
C(Carte("dnut-agee", "250-07", "seuils", "Seuil d’IMC après 70 ans", "single", 1,
    "Seuil d’IMC définissant la dénutrition après 70 ans ?",
    ["IMC inférieur à 22"],
    ["70 ans", "Sévère < 20"],
    "Diagnostic après 70 ans",
    "Chez la personne de 70 ans et plus (HAS 2021), les critères sont les mêmes que chez l’adulte, sauf le seuil d’IMC : inférieur à 22 kg/m² (critère phénotypique). Dénutrition sévère : IMC inférieur à 20, perte de poids d’au moins 10 % en 1 mois ou 15 % en 6 mois, albuminémie inférieure à 30 g/L. Le MNA reste un outil de dépistage, pas de diagnostic. Ancienne règle : MNA et albuminémie < 35 g/L entraient dans les critères (HAS 2007).",
    HAS21, saisie=unique("+IMC inférieur à 22", "IMC inférieur à 18,5", "IMC inférieur à 17", "IMC inférieur à 25")))
C(Carte("dnut-examens", "250-08", "biologie", "Examens complémentaires de la dénutrition", "truefalse", 2,
    "Examens de la dénutrition : vrai ou faux ?",
    ["Albumine pour la sévérité, CRP pour l’interpréter, mesure musculaire"],
    ["Albumine", "Impédancemétrie"],
    "Examens",
    "Le diagnostic de dénutrition est clinique. L’albuminémie (avec la CRP pour l’interpréter, car l’inflammation l’abaisse) sert à évaluer la sévérité, pas à poser le diagnostic. La masse et la fonction musculaires se quantifient par la force de préhension, la vitesse de marche, l’impédancemétrie, l’absorptiométrie (DEXA) ou le scanner (surface musculaire en L3). La préalbumine (transthyrétine) n’est plus un critère diagnostique.",
    HAS19, saisie=vrai_faux("V L’albuminémie sert à grader la sévérité | L’albuminémie suffit à poser le diagnostic", "V La CRP aide à interpréter l’albuminémie | La CRP n’aide pas à interpréter l’albuminémie", "V La force de préhension évalue la fonction musculaire | La force de préhension évalue l’état d’hydratation", "F Une albuminémie normale élimine une dénutrition | Une albuminémie normale n’élimine pas une dénutrition", "F La préalbumine est un critère diagnostique | La préalbumine n’est plus un critère diagnostique")))
C(Carte("dnut-ttt", "250-09", "prises-en-charge", "Stratégie de renutrition", "order", 2,
    "Classe les modes de renutrition du moins au plus invasif.",
    ["Conseils et enrichissement, compléments oraux, nutrition entérale, nutrition parentérale"],
    ["Tube digestif fonctionnel", "Sonde"],
    "Principes",
    "La renutrition est graduée : conseils diététiques et enrichissement de l’alimentation, puis compléments nutritionnels oraux (en général 2 par jour, entre les repas), puis nutrition entérale par sonde nasogastrique (ou gastrostomie si la durée prévue dépasse 4 à 6 semaines) si le tube digestif est fonctionnel mais les apports oraux insuffisants, et nutrition parentérale (voie veineuse centrale) seulement si le tube digestif n’est pas utilisable. Quand l’intestin fonctionne, on l’utilise : l’entérale est préférée à la parentérale.",
    CEN, saisie=ordre("Conseils et enrichissement de l’alimentation", "Compléments nutritionnels oraux", "Nutrition entérale par sonde", "Nutrition parentérale")))
C(Carte("dnut-renutrition", "250-10", "complications", "Syndrome de renutrition inappropriée", "multi", 2,
    "Quelles mesures préviennent le syndrome de renutrition inappropriée ?",
    ["Débuter à faible apport, vitamine B1, phosphore, potassium, magnésium, surveillance"],
    ["Hypophosphatémie", "Thiamine"],
    "Syndrome de renutrition",
    "Le syndrome de renutrition inappropriée survient dans les premiers jours d’une renutrition chez un patient sévèrement dénutri : l’insuline fait entrer phosphore, potassium et magnésium dans les cellules (hypophosphatémie, hypokaliémie, hypomagnésémie) et consomme la thiamine, avec insuffisance cardiaque, troubles du rythme, œdèmes, détresse respiratoire, confusion, encéphalopathie de Gayet-Wernicke. Prévention : repérer les patients à risque (IMC < 16, perte de poids > 15 %, apports quasi nuls depuis plus de 10 jours, ionogramme bas avant la renutrition), débuter à 10 kcal/kg/j (5 si risque extrême) puis augmenter progressivement, thiamine avant la renutrition, supplémentation en phosphore, potassium et magnésium, surveillance quotidienne du ionogramme et de la phosphorémie.",
    CEN, saisie=multiple("+Débuter à 10 kcal/kg/j", "+Vitamine B1 avant la renutrition", "+Supplémentation en phosphore", "+Surveillance quotidienne de la phosphorémie", "Apport calorique maximal dès le premier jour", "Perfusion rapide de glucosé à 30 %")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dnut-enfant": "edn-250-05-v58",
    "dnut-adulte": "edn-250-06-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dnut-v-enf", "250-05", "signes", "Dénutrition de l’enfant", "single", 6,
    "Enfant : signe de dénutrition sur la courbe de croissance ?",
    ["Cassure pondérale"],
    ["Courbe", "Stagnation", "Couloir"],
    "Changer de couloir",
    "Dénutrition de l’enfant : critères phénotypiques (perte de poids, IMC bas pour l’âge, stagnation ou cassure de la courbe pondérale, ralentissement de la croissance staturale) et étiologiques (apports insuffisants, malabsorption, maladie chronique).",
    CEN, saisie=unique("+Cassure pondérale", "Taille au 50e percentile", "IMC au 75e percentile", "Périmètre crânien normal")))
C(Carte("dnut-v-adulte", "250-06", "scores", "Critères de dénutrition de l’adulte", "truefalse", 6,
    "Dénutrition de l’adulte de moins de 70 ans : vrai ou faux ?",
    ["Un phénotypique et un étiologique"],
    ["Poids", "Cause", "Sévérité"],
    "HAS 2019",
    "Diagnostic (HAS 2019) : au moins un critère phénotypique (perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois, IMC < 18,5, réduction de la masse musculaire) et au moins un critère étiologique (réduction des apports, absorption réduite, agression). L’albuminémie sert à grader la sévérité.",
    CEN, saisie=vrai_faux("V Le diagnostic associe un critère phénotypique et un étiologique | Le diagnostic repose sur deux critères phénotypiques",
                          "V Une perte de 5 % du poids en 1 mois est un critère | Une perte de 5 % du poids en 1 an est un critère",
                          "F L’albumine est un critère diagnostique | L’albumine est un critère de sévérité")))
C(Carte("dnut-v-agee", "250-07", "seuils", "Dénutrition sévère du sujet âgé", "single", 6,
    "Après 70 ans, albuminémie définissant une dénutrition sévère ?",
    ["< 30 g/L"],
    ["Protéine", "Sévérité", "Inflammation"],
    "Grade",
    "Personne âgée de 70 ans ou plus : dénutrition si un critère phénotypique (perte de poids, IMC < 22, sarcopénie) et un étiologique. Sévère si IMC < 20, perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois, ou albuminémie < 30 g/L.",
    CEN, saisie=unique("+< 30 g/L", "< 38 g/L", "< 45 g/L", "< 50 g/L")))
C(Carte("dnut-v-csq", "250-04", "complications", "Conséquences de la dénutrition", "single", 6,
    "Conséquence musculaire de la dénutrition chez la personne âgée ?",
    ["Sarcopénie"],
    ["Masse", "Force", "Chutes"],
    "Fonte",
    "Conséquences de la dénutrition : sarcopénie, chutes, perte d’autonomie, infections (immunodépression), escarres, retard de cicatrisation, complications postopératoires, allongement de l’hospitalisation, mortalité accrue.",
    CEN, saisie=unique("+Sarcopénie", "Myasthénie acquise", "Rhabdomyolyse", "Myosite")))
C(Carte("dnut-w-enf-imc", "250-05", "seuils", "Dénutrition de l’enfant", "single", 6,
    "Enfant : seuil d’IMC définissant une dénutrition ?",
    ["< courbe IOTF 18,5"],
    ["Courbe de corpulence", "Âge et sexe", "Phénotype"],
    "Référence internationale",
    "Critères phénotypiques de dénutrition chez l’enfant (HAS 2019) : perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois, IMC < courbe IOTF 18,5, stagnation pondérale, réduction de la masse ou de la fonction musculaire. Associer au moins un critère étiologique.",
    CEN, saisie=unique("+< courbe IOTF 18,5", "< 3e percentile de taille", "< courbe IOTF 25", "IMC inférieur à 22 comme chez le sujet âgé")))
C(Carte("dnut-w-enf-sev", "250-05", "seuils", "Dénutrition de l’enfant", "single", 6,
    "Enfant : IMC définissant une dénutrition sévère ?",
    ["≤ courbe IOTF 17"],
    ["Sévérité", "Corpulence", "Courbe"],
    "Seuil de sévérité",
    "Dénutrition sévère chez l’enfant : IMC ≤ courbe IOTF 17, perte de poids ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois, ou infléchissement de la courbe de taille.",
    CEN, saisie=unique("+≤ courbe IOTF 17", "≤ courbe IOTF 18,5", "≤ courbe IOTF 25", "Taille inférieure au troisième percentile")))
C(Carte("dnut-w-ad-perte", "250-06", "seuils", "Dénutrition de l’adulte", "single", 6,
    "Adulte < 70 ans : perte de poids critère de dénutrition en 6 mois ?",
    ["≥ 10 %"],
    ["Phénotype", "Poids habituel", "Six mois"],
    "Critère phénotypique",
    "Dénutrition de l’adulte (HAS 2019) : au moins 1 critère phénotypique (perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou ≥ 10 % par rapport au poids habituel, IMC < 18,5, réduction de la masse ou fonction musculaire) et 1 critère étiologique.",
    CEN, saisie=unique("+≥ 10 %", "≥ 2 %", "≥ 30 %", "≥ 1 %")))
C(Carte("dnut-w-ad-etio", "250-06", "etiologies", "Dénutrition de l’adulte", "single", 6,
    "Critère étiologique de dénutrition de l’adulte ?",
    ["Situation d’agression"],
    ["Inflammation", "Cause", "Hypercatabolisme"],
    "Cause de la dénutrition",
    "Critères étiologiques : réduction des apports (≥ 50 % pendant > 1 semaine ou toute réduction > 2 semaines), absorption réduite (malabsorption, chirurgie digestive), situation d’agression (inflammation aiguë ou chronique, cancer, infection).",
    CEN, saisie=unique("+Situation d’agression", "IMC < 18,5", "Perte de poids de 10 %", "Réduction de la force de préhension")))
C(Carte("dnut-w-age-imc", "250-07", "seuils", "Dénutrition du sujet âgé", "single", 6,
    "Après 70 ans : IMC définissant une dénutrition sévère ?",
    ["< 20"],
    ["Sujet âgé", "Sévérité", "Corpulence"],
    "Seuil de sévérité gériatrique",
    "Dénutrition après 70 ans (HAS 2021) : IMC < 22, perte ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois, sarcopénie confirmée. Sévère : IMC < 20, perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois, albuminémie < 30 g/L.",
    CEN, saisie=unique("+< 20", "< 22", "< 18,5", "< 17 comme chez l’adulte jeune")))
C(Carte("dnut-w-age-alb", "250-07", "seuils", "Dénutrition du sujet âgé", "single", 6,
    "Après 70 ans : albuminémie critère de dénutrition modérée ?",
    ["30 à 35 g/L"],
    ["Dosage", "Sévérité", "Protéine"],
    "Gradation",
    "Chez la personne âgée, l’albuminémie sert à grader la sévérité : 30-35 g/L (modérée), < 30 g/L (sévère). Elle ne pose pas seule le diagnostic et s’interprète selon l’inflammation (CRP).",
    CEN, saisie=unique("+30 à 35 g/L", "40 à 45 g/L", "< 20 g/L", "> 45 g/L")))
C(Carte("dnut-w-cno", "250-09", "prises-en-charge", "Complémentation et nutrition artificielle", "single", 6,
    "Tube digestif fonctionnel, apports oraux insuffisants malgré CNO : nutrition à choisir ?",
    ["Nutrition entérale"],
    ["Sonde", "Voie digestive", "Physiologique"],
    "Si le tube digestif fonctionne",
    "Stratégie : conseils et enrichissement, puis compléments nutritionnels oraux (2 par jour, ≥ 400 kcal et/ou ≥ 30 g de protéines), puis nutrition entérale si tube digestif fonctionnel, parentérale seulement si voie digestive impossible ou insuffisante.",
    CEN, saisie=unique("+Nutrition entérale", "Nutrition parentérale", "Perfusion de glucosé", "Arrêt de la nutrition et réévaluation à un mois")))
C(Carte("dnut-w-sri", "250-10", "biologie", "Syndrome de renutrition", "single", 6,
    "Anomalie biologique caractéristique du syndrome de renutrition inappropriée ?",
    ["Hypophosphatémie"],
    ["Ion intracellulaire", "Insuline", "Premiers jours"],
    "Marqueur biologique",
    "Syndrome de renutrition inappropriée : hypophosphatémie (± hypokaliémie, hypomagnésémie), rétention hydrosodée, carence en thiamine. Prévention : thiamine avant la renutrition, apports progressifs (10-15 kcal/kg/j au début si haut risque), surveillance et supplémentation en phosphore, potassium, magnésium.",
    CEN, saisie=unique("+Hypophosphatémie", "Hyperkaliémie", "Hypercalcémie", "Hypernatrémie")))
C(Carte("dnut-w-exam", "250-08", "methodologie", "Examens de la dénutrition", "single", 6,
    "Examen simple mesurant la fonction musculaire dans la dénutrition ?",
    ["Force de préhension"],
    ["Dynamomètre", "Main", "Sarcopénie"],
    "Fonction",
    "Examens : poids, IMC, impédancemétrie ou DEXA (masse musculaire), force de préhension au dynamomètre et vitesse de marche (fonction), albuminémie (sévérité) et CRP pour l’interpréter.",
    CEN, saisie=unique("+Force de préhension", "Dosage de la préalbumine", "Électromyogramme", "Biopsie musculaire du quadriceps")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("dnut-z-perte", "250-07", "seuils", "Dénutrition sévère après 70 ans", "single", 5,
    "Après 70 ans : perte de poids en 1 mois définissant une dénutrition sévère ?",
    ["≥ 10 %"],
    ["Cinétique", "Sévérité", "Pesée"],
    "Perte rapide",
    "Après 70 ans (HAS 2021), la dénutrition est sévère si IMC < 20, perte de poids ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois (ou par rapport au poids habituel), ou albuminémie < 30 g/L.",
    HAS21, saisie=unique("+≥ 10 %", "≥ 2 %", "≥ 3 %", "≥ 5 %")))
C(Carte("dnut-z-crit", "250-07", "scores", "Diagnostic de la dénutrition après 70 ans", "truefalse", 5,
    "Dénutrition de la personne de 70 ans ou plus : vrai ou faux ?",
    ["Phénotypique + étiologique"],
    ["HAS 2021", "Association", "Sévérité"],
    "Critères",
    "Après 70 ans, le diagnostic associe au moins un critère phénotypique (perte de poids, IMC < 22, sarcopénie confirmée) et au moins un critère étiologique (apports réduits, absorption réduite, agression) ; l’albuminémie sert à grader la sévérité ; le MNA reste un outil de dépistage.",
    HAS21, saisie=vrai_faux("V Le diagnostic associe un critère phénotypique et un critère étiologique | Le diagnostic repose sur l’albuminémie isolée",
                            "V L’albuminémie sert à grader la sévérité | L’albuminémie sert à poser le diagnostic positif",
                            "V Le MNA sert au dépistage | Le MNA suffit à poser le diagnostic")))
C(Carte("dnut-z-sarco", "250-07", "signes", "Critères phénotypiques après 70 ans", "single", 5,
    "Après 70 ans : critère phénotypique de dénutrition, hors poids et IMC ?",
    ["Sarcopénie confirmée"],
    ["Force", "Préhension", "Muscle"],
    "Phénotype",
    "Critères phénotypiques après 70 ans : perte de poids (≥ 5 % en 1 mois, ≥ 10 % en 6 mois ou par rapport au poids habituel), IMC < 22, sarcopénie confirmée (force et masse ou performance musculaires réduites).",
    HAS21, saisie=unique("+Sarcopénie confirmée", "Hypoalbuminémie isolée à 34 g/L", "Hypocholestérolémie modérée", "Anémie ferriprive chronique")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("dnut-u-enf1", "250-05", "scores", "Dénutrition de l’enfant", "truefalse", 5,
    "Dénutrition de l’enfant (HAS 2019) : vrai ou faux ?",
    ["Phénotypique + étiologique"],
    ["Courbes", "Association", "Critères"],
    "Critères",
    "Chez l’enfant, le diagnostic repose sur au moins un critère phénotypique (perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou par rapport au poids habituel, IMC < IOTF 18,5, stagnation pondérale ou ralentissement de la croissance staturale) et au moins un critère étiologique.",
    HAS19, saisie=vrai_faux("V Il faut associer un critère phénotypique et un critère étiologique | Un critère étiologique isolé suffit",
                            "V Une perte de 10 % en 6 mois est un critère phénotypique | Une perte de 10 % en 6 mois est physiologique",
                            "V Un ralentissement de la croissance staturale est un critère | La croissance staturale est sans intérêt")))
C(Carte("dnut-u-enf2", "250-05", "seuils", "IMC de l’enfant", "single", 5,
    "Dénutrition de l’enfant : critère phénotypique de perte de poids ?",
    ["≥ 5 % en 1 mois"],
    ["Cinétique", "Courbe", "Phénotype"],
    "Perte pondérale",
    "HAS 2019, enfant : critères phénotypiques = perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois (ou par rapport au poids habituel), IMC < courbe IOTF 18,5, stagnation ou infléchissement de la courbe ; IOTF 17 = dénutrition sévère.",
    HAS19, saisie=unique("+≥ 5 % en 1 mois", "≥ 2 % en 1 mois", "≥ 2 % en 6 mois", "≥ 1 % en 1 semaine")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("dnut-h-csq1", "250-04", "complications", "Dénutrition : médicaments", "truefalse", 5,
    "Conséquences de la dénutrition : vrai ou faux ?",
    ["Toxicité médicamenteuse accrue"],
    ["Albumine", "Fraction libre"],
    "Pronostic",
    "Dénutrition : infections, escarres et retard de cicatrisation, sarcopénie, chutes, perte d’autonomie, toxicité accrue des médicaments (hypoalbuminémie : fraction libre augmentée), allongement des durées d’hospitalisation, surmortalité.",
    HAS21, saisie=vrai_faux("V Elle retarde la cicatrisation | Elle accélère la cicatrisation",
                          "V Elle allonge la durée d’hospitalisation | Elle raccourcit la durée d’hospitalisation",
                          "F Elle diminue la fraction libre des médicaments liés à l’albumine | Elle augmente la fraction libre des médicaments liés à l’albumine")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dnut-d-ren2", "250-10", "prises-en-charge", "Prévention de la renutrition", "single", 5,
    "Patient à haut risque de renutrition : apport initial ?",
    ["10-15 kcal/kg/j"],
    ["Progressif", "Haut risque"],
    "Apports",
    "Débuter à 10-15 kcal/kg/j, augmenter progressivement, thiamine avant les glucides, surveiller phosphore, potassium, magnésium.",
    HAS19, saisie=unique("+10-15 kcal/kg/j", "40-45 kcal/kg/j", "60 kcal/kg/j", "0 kcal/kg/j")))
C(Carte("dnut-d-ren3", "250-10", "prises-en-charge", "Vitamine B1", "single", 5,
    "Renutrition à risque : vitamine à donner avant les glucides ?",
    ["Vitamine B1"],
    ["Gayet-Wernicke", "B1"],
    "Vitamine",
    "La thiamine prévient l’encéphalopathie de Gayet-Wernicke déclenchée par l’apport de glucides.",
    HAS19, saisie=unique("+Vitamine B1", "Vitamine D", "Vitamine K", "Vitamine C")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dnut-b-voi1", "250-09", "prises-en-charge", "Nutrition entérale", "single", 4,
    "Nutrition entérale prévue plus de 6 semaines : voie ?",
    ["Gastrostomie"],
    ["Durée", "Sonde"],
    "Voie",
    "Complémentation orale (≥ 400 kcal et/ou ≥ 30 g de protéines par jour) en premier ; nutrition entérale si le tube digestif est fonctionnel mais les apports oraux insuffisants, par sonde nasogastrique ou gastrostomie si la durée prévue dépasse 4 à 6 semaines ; nutrition parentérale seulement si la voie digestive est impossible ou non utilisable, souvent par voie veineuse centrale.",
    HAS19, saisie=unique("+Gastrostomie", "Sonde nasogastrique pour une année", "Voie veineuse périphérique", "Compléments oraux enrichis")))
C(Carte("dnut-b-voi2", "250-09", "prises-en-charge", "Compléments oraux", "single", 4,
    "Compléments nutritionnels oraux : apport visé ?",
    ["≥ 400 kcal ou ≥ 30 g de protéines"],
    ["Par jour", "Collation"],
    "Apport",
    "Les compléments nutritionnels oraux doivent apporter au moins 400 kcal et/ou 30 g de protéines par jour, en plus des repas.",
    HAS19, saisie=unique("+≥ 400 kcal ou ≥ 30 g de protéines", "≥ 100 kcal par jour", "≥ 2 000 kcal par jour", "≥ 5 g de protéines")))
C(Carte("dnut-b-voi3", "250-09", "prises-en-charge", "Nutrition parentérale", "single", 5,
    "Nutrition parentérale : indication ?",
    ["Tube digestif inutilisable"],
    ["Occlusion", "Grêle court"],
    "Indication",
    "La nutrition parentérale est réservée aux situations où le tube digestif n’est pas utilisable (occlusion, grêle court, fistule à haut débit) ; la voie entérale lui est préférée quand elle est possible.",
    CEN, saisie=unique("+Tube digestif inutilisable", "Anorexie avec tube digestif sain", "Préférence du patient", "Dénutrition modérée")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dnut-m-crit1", "250-06", "seuils", "Dénutrition : critère phénotypique", "single", 4,
    "Adulte < 70 ans : perte de poids pour la dénutrition ?",
    ["≥ 5 % en 1 mois"],
    ["Phénotype", "Poids"],
    "Critères HAS",
    "Dénutrition (adulte < 70 ans) : au moins 1 critère phénotypique (perte ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou par rapport au poids habituel ; IMC < 18,5 ; réduction quantifiée de la masse ou de la fonction musculaire) et 1 critère étiologique (apports ≥ 50 % réduits > 1 semaine ou toute réduction > 2 semaines ; absorption réduite ; agression).",
    HAS19, saisie=unique("+≥ 5 % en 1 mois", "≥ 2 % en 1 an", "≥ 3 % en 6 mois", "≥ 1 % en 1 mois")))
C(Carte("dnut-m-crit2", "250-06", "seuils", "Dénutrition sévère < 70 ans", "multiple", 5,
    "Adulte < 70 ans : critères de dénutrition sévère ?",
    ["IMC ≤ 17", "Perte ≥ 10 % en 1 mois", "Albumine ≤ 30 g/L"],
    ["Sévérité", "Adulte"],
    "Sévérité",
    "Dénutrition sévère (< 70 ans) : IMC ≤ 17 ; perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois ou par rapport au poids habituel ; albuminémie ≤ 30 g/L.",
    HAS19, saisie=multiple("+IMC ≤ 17", "+Perte ≥ 10 % en 1 mois", "+Albumine ≤ 30 g/L", "IMC < 21", "Albumine < 38 g/L")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dnut-o-fdr1", "250-02", "etiologies", "Dénutrition de l’adulte : facteurs", "multiple", 3,
    "Dénutrition de l’adulte : facteurs de risque ?",
    ["Anorexie", "Chirurgie digestive", "Insuffisances d’organe", "Cancer"],
    ["Apports", "Besoins"],
    "Facteurs",
    "La dénutrition résulte d’une baisse des apports (anorexie, troubles de déglutition, isolement, régimes restrictifs) et/ou d’une augmentation des besoins ou des pertes (cancer, infection, insuffisances d’organe, chirurgie digestive, malabsorption). Plusieurs facteurs s’associent souvent.",
    HAS19, saisie=multiple("+Anorexie", "+Chirurgie digestive", "+Insuffisances d’organe", "+Cancer", "Activité physique modérée", "Hypothyroïdie traitée")))
C(Carte("dnut-o-fdr2", "250-03", "etiologies", "Dénutrition de l’enfant : facteurs", "multiple", 4,
    "Dénutrition de l’enfant : situations à risque ?",
    ["Encéphalopathie avec troubles de déglutition", "Cardiopathie congénitale", "Régimes d’exclusion inadaptés", "Troubles de l’oralité"],
    ["Croissance", "Courbe"],
    "Enfant",
    "Enfant : pathologies néonatales (prématurité), encéphalopathie avec troubles de déglutition, cardiopathie congénitale, mucoviscidose, insuffisance rénale, MICI, cancers, régimes d’exclusion inadaptés, troubles de l’oralité, carences psychosociales.",
    HAS21, saisie=multiple("+Encéphalopathie avec troubles de déglutition", "+Cardiopathie congénitale", "+Régimes d’exclusion inadaptés", "+Troubles de l’oralité", "Allaitement maternel", "Diversification à 5 mois")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("dnut-a-epi1", "250-01", "sante-publique", "Dénutrition : épidémiologie", "match", 3,
    "Population et prévalence de la dénutrition : appariez.",
    ["Appariement"],
    ["Fréquence", "Âge"],
    "Épidémiologie",
    "La dénutrition touche environ 2 millions de personnes en France : 4 à 10 % des personnes âgées vivant à domicile, 15 à 40 % des résidents d’EHPAD, 20 à 40 % des patients hospitalisés, d’où la pesée systématique à chaque consultation. L’obésité n’exclut pas la dénutrition.",
    HAS21, saisie=appariement(("Âgés à domicile", "4 à 10 %"), ("Résidents d’EHPAD", "15 à 40 %"), ("Hospitalisés", "20 à 40 %"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dnut-w2-voi1", "250-09", "prises-en-charge", "Voies de renutrition", "match", 2,
    "Associer chaque situation à la voie de nutrition adaptée.",
    ["Appariement"],
    ["Dénutrition", "Apports"],
    "Gradation",
    "La renutrition est graduée : conseils et enrichissement, compléments nutritionnels oraux (en général 2 par jour), nutrition entérale quand l’intestin fonctionne et que la voie orale est insuffisante (sonde nasogastrique, gastrostomie), nutrition parentérale si le tube digestif est inutilisable (occlusion, fistule à haut débit, grêle court), sur voie veineuse centrale ; la voie entérale lui est préférée quand elle est possible.",
    HAS19, saisie=appariement(("Apports oraux insuffisants, intestin fonctionnel", "Nutrition entérale"), ("Fistule digestive à haut débit", "Nutrition parentérale"), ("Dénutrition modérée qui mange", "Compléments oraux"))))
C(Carte("dnut-w2-sri1", "250-10", "complications", "Syndrome de renutrition inappropriée", "truefalse", 3,
    "Syndrome de renutrition inappropriée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dénutrition", "Phosphore"],
    "Prévention",
    "Le syndrome de renutrition inappropriée survient dans les premiers jours d’une renutrition chez un patient sévèrement dénutri : l’insuline fait entrer phosphore, potassium et magnésium dans les cellules (hypophosphorémie, hypokaliémie, insuffisance cardiaque, rétention hydrosodée). Risque si IMC < 16, perte de poids > 15 % en 3-6 mois, apports quasi nuls depuis plus de 10 jours. Prévention : apports progressifs, thiamine avant (prévient l’encéphalopathie de Gayet-Wernicke déclenchée par l’apport de glucides), surveillance du phosphore.",
    HAS19, saisie=vrai_faux("V Hypophosphorémie | Hyperphosphorémie", "V Thiamine avant les glucides | Thiamine après une semaine de renutrition", "V Apports progressifs | Apports maximaux dès le premier jour")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("dnut-a3-mna1", "250-07", "scores", "Dénutrition : MNA", "unique", 2,
    "MNA chez la personne âgée : rôle ?",
    ["Outil de dépistage"],
    ["Nutrition", "Âgé"],
    "Rôle",
    "Personne âgée de 70 ans ou plus : diagnostic par ≥ 1 critère phénotypique (perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou par rapport au poids habituel, IMC < 22, sarcopénie confirmée) et ≥ 1 critère étiologique ; sévère : IMC < 20, perte ≥ 10 % en 1 mois ou 15 % en 6 mois, albumine < 30 g/L. Le MNA reste un outil de dépistage.",
    HAS21, saisie=unique("+Outil de dépistage", "Critère étiologique", "Mesure de la masse musculaire", "Critère phénotypique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dnut-e3-adu1", "250-02", "etiologies", "Dénutrition de l’adulte : médicaments", "multiple", 2,
    "Dénutrition de l’adulte : causes iatrogènes ?",
    ["Régime restrictif prolongé", "Chimiothérapie", "Polymédication"],
    ["Nutrition", "Médicament"],
    "Causes",
    "Facteurs de risque de dénutrition de l’adulte : maladies chroniques (cancer, insuffisance d’organe, MICI), hypercatabolisme (infection, chirurgie), troubles de déglutition, isolement, précarité, dépression, alcool ; causes iatrogènes : polymédication, chimiothérapie, régimes restrictifs prolongés, jeûne périopératoire, traitements anorexigènes.",
    HAS19, saisie=multiple("+Régime restrictif prolongé", "+Chimiothérapie", "+Polymédication", "Activité physique adaptée", "Repas réguliers")))
C(Carte("dnut-e3-enf1", "250-03", "etiologies", "Dénutrition de l’enfant : causes", "match", 2,
    "Mécanisme de dénutrition de l’enfant et exemple : appariez.",
    ["Appariement"],
    ["Enfant", "Croissance"],
    "Mécanismes",
    "Dénutrition de l’enfant : apports insuffisants (négligence, troubles de l’oralité, encéphalopathie avec troubles de déglutition, précarité), malabsorption (maladie cœliaque, mucoviscidose), besoins accrus (cardiopathie congénitale, cancer, infections chroniques), pertes (MICI).",
    HAS21, saisie=appariement(("Apports insuffisants", "Troubles de déglutition"), ("Malabsorption", "Mucoviscidose"), ("Besoins accrus", "Cardiopathie congénitale"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dnut-g3-ren1", "250-07", "complications", "Renutrition : syndrome de renutrition", "multiple", 3,
    "Syndrome de renutrition inappropriée : anomalies biologiques ?",
    ["Hypophosphatémie", "Hypokaliémie", "Hypomagnésémie"],
    ["Nutrition", "Électrolytes"],
    "Renutrition",
    "Syndrome de renutrition inappropriée (dénutrition sévère renourrie trop vite) : hypophosphatémie (principal), hypokaliémie, hypomagnésémie, carence en thiamine, rétention hydrosodée, insuffisance cardiaque, troubles du rythme ; prévention : apports progressifs, supplémentation en phosphore, potassium, vitamine B1, surveillance quotidienne.",
    HAS19, saisie=multiple("+Hypophosphatémie", "+Hypokaliémie", "+Hypomagnésémie", "Hypercalcémie", "Hyperphosphatémie")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("dnut-k3-fdr1", "250-02", "etiologies", "Dénutrition de l’adulte : facteurs de risque", "match", 2,
    "Associer chaque facteur de dénutrition à son mécanisme",
    ["Appariement"],
    ["Poids", "Amaigrissement"],
    "Mécanismes",
    "La dénutrition résulte d’une baisse des apports (troubles bucco-dentaires, régimes restrictifs prolongés, jeûne périopératoire, dépression, isolement) ou d’une augmentation des besoins (cancer, infection, escarres, BPCO) ou d’une malabsorption ; causes iatrogènes ; plusieurs facteurs s’associent souvent.",
    HAS19, saisie=appariement(("Troubles bucco-dentaires", "Baisse des apports"), ("Escarres étendues", "Hausse des besoins"), ("Maladie cœliaque", "Malabsorption"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("dnut-l3-imc1", "250-07", "seuils", "Dénutrition après 70 ans : IMC", "single", 2,
    "Dénutrition à partir de 70 ans : seuil d’IMC parmi les critères phénotypiques ?",
    ["< 22 kg/m²"],
    ["Âgé", "Poids"],
    "Seuil",
    "HAS 2021, personne de 70 ans et plus : critères phénotypiques = perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou par rapport au poids habituel avant la maladie, IMC < 22 kg/m², sarcopénie confirmée ; dénutrition sévère : IMC < 20, perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois, albuminémie < 30 g/L ; le MNA reste un outil de dépistage ; une dénutrition sévère renourrie trop vite expose au syndrome de renutrition.",
    HAS21, saisie=unique("+< 22 kg/m²", "< 18,5 kg/m²", "< 25 kg/m²", "< 17 kg/m²")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("dnut-o3-crit1", "250-07", "seuils", "Dénutrition après 70 ans : seuils de perte de poids", "match", 2,
    "Après 70 ans : associer chaque critère au degré de dénutrition",
    ["Appariement"],
    ["Nutrition", "Sujet âgé"],
    "Seuils",
    "Chez la personne âgée de 70 ans et plus (HAS 2021), critère phénotypique : perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou ≥ 10 % par rapport au poids habituel avant la maladie ; dénutrition sévère : perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois ou ≥ 15 % par rapport au poids habituel ; le MNA reste un outil de dépistage ; une dénutrition sévère renourrie trop vite expose au syndrome de renutrition.",
    HAS21, saisie=appariement(("Perte de 6 % en 1 mois", "Dénutrition modérée"), ("Perte de 12 % en 1 mois", "Dénutrition sévère"), ("IMC à 21 kg/m² après 70 ans", "Critère phénotypique"), ("Perte de 3 % en 6 mois", "Pas de critère de perte de poids"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("dnut-q3-ref1", "250-07", "seuils", "Dénutrition après 70 ans : critères", "truefalse", 2,
    "Dénutrition après 70 ans : poids de référence, sarcopénie et renutrition, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nutrition", "Sujet âgé"],
    "Critères",
    "Dénutrition de la personne âgée de 70 ans ou plus (HAS 2021) : au moins un critère phénotypique (perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou par rapport au poids habituel avant la maladie, IMC < 22, sarcopénie confirmée avec force et performances musculaires réduites) et un critère étiologique ; une dénutrition sévère renourrie trop vite expose au syndrome de renutrition inappropriée.",
    HAS21, saisie=vrai_faux("V Perte de poids rapportée au poids habituel | Perte de poids rapportée au poids idéal théorique", "V Renutrition trop rapide : syndrome de renutrition | Renutrition rapide sans risque", "V Sarcopénie confirmée = critère phénotypique | Sarcopénie sans valeur diagnostique")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("dnut-s3-enf1", "250-05", "scores", "Dénutrition de l’enfant : repérage", "unique", 2,
    "Dénutrition de l’enfant : outil principal de repérage ?",
    ["Courbes de croissance"],
    ["Enfant", "Nutrition"],
    "Repérage",
    "Dénutrition de l’enfant (HAS 2019) : repérage sur les courbes de croissance (poids, taille, IMC : infléchissement ou cassure) ; critères phénotypiques (perte de poids, IMC bas, stagnation pondérale, réduction de la masse ou de la fonction musculaire) et étiologiques ; dénutrition sévère chez l’enfant selon l’IMC et la perte de poids.",
    HAS19, saisie=unique("+Courbes de croissance", "MNA (Mini Nutritional Assessment)", "NRS 2002", "Score de Glasgow")))
C(Carte("dnut-s3-eti1", "250-06", "seuils", "Dénutrition de l’adulte : critères étiologiques", "truefalse", 2,
    "Dénutrition de l’adulte : critères étiologiques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nutrition", "Adulte"],
    "Étiologie",
    "Dénutrition de l’adulte de moins de 70 ans (HAS 2019) : au moins un critère phénotypique (perte de poids par rapport au poids habituel, IMC < 18,5, réduction quantifiée de la masse ou de la fonction musculaire) et au moins un critère étiologique : réduction des apports d’au moins 50 % pendant plus d’une semaine ou toute réduction > 2 semaines, absorption réduite, situation d’agression (inflammation).",
    HAS19, saisie=vrai_faux("V Apports réduits de 50 % plus d’une semaine | Apports réduits de 50 % un seul jour", "V Toute réduction des apports plus de 2 semaines | Réduction des apports sans valeur", "V Situation d’agression inflammatoire | Inflammation sans valeur diagnostique")))
C(Carte("dnut-s3-age1", "250-07", "seuils", "Dénutrition sévère après 70 ans : IMC", "unique", 2,
    "Personne âgée de 70 ans ou plus : seuil d’IMC de dénutrition sévère ?",
    ["< 20"],
    ["Sujet âgé", "IMC"],
    "Sévérité",
    "Dénutrition de la personne âgée de 70 ans ou plus (HAS 2021) : les critères sont les mêmes que chez l’adulte sauf le seuil d’IMC (< 22 pour le diagnostic, < 20 pour la forme sévère) ; sarcopénie confirmée (force et performance musculaires réduites) ; une dénutrition sévère renourrie trop vite expose au syndrome de renutrition inappropriée.",
    HAS21, saisie=unique("+< 20", "< 17", "< 22", "< 18,5")))

# --- questions nouvelles v69 ---
C(Carte("v69-250-01", "250-04", "medicaments", "Albumine et médicaments", "unique", 6,
    "Dénutri, médicament très lié à l’albumine : quel risque ?",
    ["Surdosage"],
    ["Fraction libre augmentée", "AVK, phénytoïne"],
    "Plus de produit actif",
    "Quand l’albumine baisse, la fraction libre et active des médicaments très liés augmente : on réduit ou on surveille les doses.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Surdosage", "Échec du traitement", "Allergie", "Dépendance")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-250-01", "250-04", "complications", "Dénutrition", "unique", 5,
    "Dénutrition : quelle fonction de défense est altérée en premier ?",
    ["Immunité cellulaire"],
    ["Infections nosocomiales", "Lymphopénie"],
    "Complication",
    "La dénutrition est la première cause de déficit immunitaire acquis dans le monde.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Immunité cellulaire", "Immunité innée des muqueuses", "Phagocytose hépatique", "Fièvre")))
C(Carte("v70-250-02", "250-04", "complications", "Dénutrition", "unique", 5,
    "Dénutrition sévère : que devient la force du diaphragme ?",
    ["Elle diminue"],
    ["Sevrage du respirateur", "Toux faible"],
    "Complication",
    "La fonte musculaire touche aussi les muscles respiratoires : encombrement, sevrage difficile.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Elle diminue", "Elle augmente par compensation", "Elle reste normale", "Elle fluctue")))
C(Carte("v70-250-03", "250-05", "scores", "Dénutrition de l’enfant", "unique", 5,
    "Enfant : quel rapport de périmètres dépiste une dénutrition avant 4 ans ?",
    ["Brachial sur crânien"],
    ["Mètre ruban", "Valeur inférieure à 0,30"],
    "Évaluation",
    "Un rapport périmètre brachial sur périmètre crânien < 0,30 évoque une dénutrition.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Brachial sur crânien", "Abdominal sur thoracique", "Crânien sur taille", "Cuisse sur mollet")))
C(Carte("v70-250-04", "250-05", "signes", "Dénutrition de l’enfant", "unique", 5,
    "Dénutrition chronique de l’enfant : quelle courbe fléchit après celle du poids ?",
    ["Celle de la taille"],
    ["Carnet de santé", "Plusieurs mois"],
    "Sémiologie",
    "Le poids casse d’abord, la taille ensuite, le périmètre crânien en dernier.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Celle de la taille", "Celle du périmètre crânien", "Celle de l’envergure", "Celle de l’âge osseux")))
C(Carte("v70-250-05", "250-06", "seuils", "Dénutrition", "unique", 4,
    "Adulte de moins de 70 ans : IMC à partir duquel on parle de dénutrition ?",
    ["< 18,5 kg/m²"],
    ["HAS", "Critère phénotypique"],
    "Seuil",
    "Avant 70 ans : IMC < 18,5 ; à partir de 70 ans : IMC < 22.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+< 18,5 kg/m²", "< 21 kg/m²", "< 23 kg/m²", "< 25 kg/m²")))
C(Carte("v70-250-06", "250-06", "seuils", "Dénutrition", "unique", 5,
    "Adulte de moins de 70 ans : IMC définissant une dénutrition sévère ?",
    ["≤ 17 kg/m²"],
    ["HAS", "Un seul critère suffit"],
    "Seuil",
    "Un seul critère de sévérité suffit : IMC ≤ 17, perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois, albumine ≤ 30 g/L.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+≤ 17 kg/m²", "≤ 20 kg/m²", "≤ 22 kg/m²", "≤ 18,5 kg/m²")))
C(Carte("v70-250-07", "250-08", "scores", "Dénutrition", "unique", 5,
    "Scanner coupé en L3 : que mesurer pour chercher une sarcopénie ?",
    ["Surface musculaire"],
    ["Sarcopénie", "Cancérologie"],
    "Évaluation",
    "L’index musculaire en L3, l’impédancemétrie ou la DEXA quantifient la masse musculaire.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Surface musculaire", "Épaisseur de l’aorte", "Densité du foie", "Diamètre du canal vertébral")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-250-08", "250-04", "mecanismes", "Dénutrition", "unique", 5,
    "Pourquoi donner de la vitamine B1 avant de renourrir un dénutri ?",
    ["Prévenir l’encéphalopathie"],
    ["Gayet-Wernicke", "Avant le glucose"],
    "Nutrition",
    "Le glucose consomme la thiamine restante.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Prévenir l’encéphalopathie", "Stimuler l’appétit", "Fixer le calcium", "Éviter l’anémie")))
C(Carte("v70-250-09", "250-08", "biologie", "Dénutrition", "unique", 5,
    "Suivi nutritionnel : quelle protéine a une demi-vie de 2 jours ?",
    ["Préalbumine"],
    ["Suivi à court terme", "Baisse si inflammation"],
    "Biologie",
    "Albumine : 20 jours ; elle cote la sévérité, pas le diagnostic.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Préalbumine", "Albumine", "Transferrine", "Immunoglobuline G")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-250-10", "250-05", "complications", "Dénutrition de l’enfant", "unique", 7,
    "Dénutrition avec œdèmes et gros foie : quel tableau tropical ?",
    ["Kwashiorkor"],
    ["Carence protéique", "Cheveux dépigmentés"],
    "Complication",
    "Le marasme donne un enfant décharné sans œdème.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Kwashiorkor", "Marasme", "Scorbut", "Béribéri sec")))
C(Carte("v70-250-11", "250-05", "prises-en-charge", "Dénutrition de l’enfant", "unique", 7,
    "Enfant dénutri : quel premier aliment enrichir ?",
    ["Ses repas habituels"],
    ["Beurre, crème, fromage", "Avant les compléments"],
    "Nutrition",
    "Compléments oraux ensuite, puis sonde.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Ses repas habituels", "Eau minérale", "Bouillon clair", "Jus dilué")))
C(Carte("v70-250-12", "250-06", "signes", "Dénutrition", "unique", 7,
    "Dénutrition de l’adulte : quelle force mesurer au lit du malade ?",
    ["Force de préhension"],
    ["Dynamomètre", "Sarcopénie"],
    "Sémiologie",
    "Homme : < 26 kg ; femme : < 16 kg.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Force de préhension", "Force de morsure", "Souffle maximal", "Force de l’orteil")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-250-13", "250-06", "signes", "Dénutrition", "unique", 6,
    "Dénutrition : quelle masse corporelle le test de préhension explore-t-il ?",
    ["Masse musculaire"],
    ["Dynamomètre", "Sarcopénie"],
    "Exploration",
    "Seuils : 26 kg chez l’homme, 16 kg chez la femme (HAS 2019).",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Masse musculaire", "Masse grasse", "Masse osseuse", "Eau extracellulaire")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-250-14", "250-04", "complications", "Dénutrition", "unique", 7,
    "Dénutrition sévère : quel trouble du rythme cardiaque ?",
    ["Bradycardie"],
    ["Hypotension, hypothermie", "Métabolisme ralenti"],
    "Complication",
    "Allongement du QT possible.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Bradycardie", "Fibrillation", "Extrasystoles constantes", "Tachycardie jonctionnelle")))
C(Carte("v70-250-15", "250-05", "signes", "Dénutrition", "unique", 7,
    "Marasme : quel signe clinique l’oppose au kwashiorkor ?",
    ["Absence d’œdèmes"],
    ["Fonte graisseuse et musculaire", "Visage de vieillard"],
    "Sémiologie",
    "Carence globale en énergie.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Absence d’œdèmes", "Dépigmentation", "Hépatomégalie", "Apathie avec bouffissure")))
C(Carte("v70-250-16", "250-06", "biologie", "Dénutrition", "unique", 7,
    "Albuminémie basse chez l’adulte : à quoi sert-elle désormais ?",
    ["Grader la sévérité"],
    ["Seuil 30 g/L", "Demi-vie 21 jours"],
    "Biologie",
    "HAS 2019 : ce n’est plus un critère diagnostique.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Grader la sévérité", "Affirmer le diagnostic", "Dépister en population", "Mesurer la masse grasse")))
C(Carte("v70-250-17", "250-06", "imagerie", "Dénutrition", "unique", 7,
    "Masse musculaire : sur quelle vertèbre la mesurer au scanner ?",
    ["L3"],
    ["Coupe unique", "Index en cm²/m²"],
    "Imagerie",
    "Aussi impédancemétrie, DXA.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+L3", "C7", "T4", "S2")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-250-18", "250-03", "signes", "Dénutrition", "unique", 7,
    "Enfant : quelle courbe se casse en premier dans la dénutrition ?",
    ["Poids"],
    ["IMC < IOTF 18,5", "Puis taille"],
    "Sémiologie",
    "Déficit endocrinien : taille d’abord.",
    ("HAS-FFN 2021 · Diagnostic de la dénutrition chez la personne de 70 ans et plus", "https://www.has-sante.fr"), saisie=unique("+Poids", "Envergure", "Périmètre crânien", "Âge osseux")))
C(Carte("v70-250-19", "250-09", "complications", "Nutrition", "unique", 7,
    "Nutrition entérale par sonde : quelle complication respiratoire prévenir ?",
    ["Inhalation"],
    ["Buste relevé à 30°", "Radiographie après pose"],
    "Repère",
    "Site jéjunal si gastroparésie.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Inhalation", "Hémoptysie", "Asthme", "Fibrose")))
C(Carte("v71-250-01", "250-10", "complications", "Phosphore et renutrition", "unique", 6,
    "Renutrition d’un dénutri sévère : quel ion chute en premier et menace la vie ?",
    ["Phosphore"],
    ["Insuline", "Premiers jours"],
    "Biologie",
    "L’insuline fait entrer phosphore, potassium et magnésium dans les cellules : arythmie, détresse respiratoire. Doser chaque jour la première semaine.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Phosphore", "Sodium", "Chlore", "Bicarbonate")))
C(Carte("v71-250-02", "250-05", "signes", "Courbe de poids", "unique", 3,
    "Poids passant du 50e au 3e percentile en six mois : quel signe ?",
    ["Cassure pondérale"],
    ["Changement de couloir", "Dénutrition"],
    "Signe",
    "Elle précède souvent le ralentissement de la taille. D’où l’intérêt de tracer chaque pesée.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Cassure pondérale", "Rattrapage de croissance", "Rebond d’adiposité", "Avance staturale")))
C(Carte("v71-250-03", "250-05", "prises-en-charge", "Repérer la dénutrition", "unique", 3,
    "Repérer une dénutrition en consultation de routine : quel document du carnet de santé ?",
    ["Courbes de croissance"],
    ["Poids, taille, IMC", "Tracé à chaque visite"],
    "Document",
    "L’IMC pour l’âge se trace aussi : sous le 3e percentile, il fait évoquer une dénutrition.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Courbes de croissance", "Page des vaccins", "Certificats", "Antécédents familiaux")))
C(Carte("v71-250-04", "250-05", "scores", "Indice de Kanawati", "unique", 7,
    "Ruban autour du bras et de la tête, rapport sous 0,30 : quel dépistage ?",
    ["Dénutrition"],
    ["Avant 4 ans", "Sans balance"],
    "Dépistage",
    "Le rapport périmètre brachial sur périmètre crânien est utile si l’enfant est difficile à peser.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Dénutrition", "Rachitisme", "Craniosténose", "Hypothyroïdie")))
C(Carte("v71-250-05", "250-05", "signes", "Retentissement tardif", "unique", 4,
    "Apports insuffisants depuis un an : quelle courbe s’infléchit après le poids ?",
    ["Celle de la taille"],
    ["Retard statural", "Chronicité"],
    "Courbe",
    "Le périmètre crânien est touché en dernier : le cerveau est protégé le plus longtemps.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Celle de la taille", "Celle du périmètre crânien", "Celle de la vision", "Celle de la tension")))
C(Carte("v71-250-06", "250-05", "maladies", "Œdèmes et dénutrition", "unique", 5,
    "Enfant de 2 ans, œdèmes, cheveux roux, ventre gonflé : quel type de dénutrition ?",
    ["Kwashiorkor"],
    ["Carence protéique", "Hypoalbuminémie"],
    "Type",
    "Il survient souvent après un sevrage brutal. Le marasme, lui, ne donne pas d’œdème.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Kwashiorkor", "Marasme", "Béribéri", "Scorbut")))
C(Carte("v71-250-07", "250-05", "signes", "Maigreur extrême", "unique", 6,
    "Marasme : que cherche-t-on sur les pieds pour l’opposer au kwashiorkor ?",
    ["Des œdèmes"],
    ["Pression du pouce", "Absents ici"],
    "Signe",
    "Le marasme fond muscles et graisse sans œdème : visage de vieillard, peau plissée.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Des œdèmes", "Des ulcères", "Des callosités", "Des verrues")))
C(Carte("v71-250-08", "250-05", "signes", "Bras et tête", "unique", 6,
    "Quel périmètre divise-t-on par celui du crâne pour dépister la dénutrition ?",
    ["Brachial"],
    ["Avant 4 ans", "Alerte sous 0,30"],
    "Périmètre",
    "Un simple ruban suffit, sans balance.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Brachial", "Abdominal", "Mollet", "Thoracique")))
C(Carte("v71-250-09", "250-05", "medicaments", "Enrichir l’assiette", "unique", 3,
    "Par quoi commence l’aide nutritionnelle d’un enfant dénutri ?",
    ["Repas enrichis"],
    ["Beurre, crème, œuf", "Collations"],
    "Mesure",
    "Puis compléments oraux, puis sonde si l’objectif n’est pas atteint.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Repas enrichis", "Nutrition parentérale", "Gastrostomie", "Vitamines seules")))
C(Carte("v71-250-10", "250-05", "prises-en-charge", "Avant les compléments", "unique", 4,
    "Dénutrition de l’enfant : quelle mesure précède les compléments oraux ?",
    ["Repas enrichis"],
    ["Beurre, crème, œuf", "Fractionner la journée"],
    "Mesure",
    "On augmente les calories sans augmenter le volume.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Repas enrichis", "Sonde gastrique", "Nutrition parentérale", "Régime sans sel")))
C(Carte("v71-250-11", "250-06", "signes", "Impédance et DEXA", "unique", 3,
    "Impédancemétrie et DEXA : quel compartiment mesurent-elles dans la dénutrition ?",
    ["Masse musculaire"],
    ["Critère phénotypique", "Sarcopénie"],
    "Compartiment",
    "Sa réduction est un critère phénotypique de dénutrition.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Masse musculaire", "Volume plasmatique", "Masse minérale osseuse", "Volume pulmonaire")))
C(Carte("v71-250-12", "250-06", "seuils", "Maigreur selon l’OMS", "unique", 1,
    "Maigreur de l’adulte selon l’OMS : quel seuil d’IMC ?",
    ["< 18,5 kg/m²"],
    ["Poids sur taille au carré", "Seuil relevé après 70 ans"],
    "Seuil",
    "Après 70 ans, le seuil de dénutrition passe à 22.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+< 18,5 kg/m²", "< 25 kg/m²", "< 30 kg/m²", "< 12 kg/m²")))
C(Carte("v71-250-13", "250-06", "signes", "Serrer la poignée", "unique", 2,
    "Sarcopénie : que mesure le dynamomètre à main ?",
    ["Force de préhension"],
    ["Facile au lit", "Seuil différent selon le sexe"],
    "Mesure",
    "Elle est abaissée dès le début de la dénutrition.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Force de préhension", "Vitesse de conduction", "Densité osseuse", "Amplitude du poignet")))
C(Carte("v71-250-14", "250-07", "scores", "Six questions pour repérer", "unique", 1,
    "MNA-SF rempli à l’entrée en EHPAD : à quoi sert-il ?",
    ["Outil de dépistage"],
    ["Score inférieur ou égal à 11 : suite du bilan", "Moins de cinq minutes"],
    "Rôle",
    "Il se remplit en moins de cinq minutes.",
    ("HAS-FFN 2021 · Diagnostic de la dénutrition chez la personne de 70 ans et plus", "https://www.has-sante.fr"), saisie=unique("+Outil de dépistage", "Calcul des besoins caloriques", "Preuve d’un cancer", "Mesure de la fonction rénale")))
C(Carte("v71-250-15", "250-07", "seuils", "Un mois, sept kilos", "unique", 2,
    "Homme de 78 ans pesé chaque mois : quelle perte signe une dénutrition sévère ?",
    ["≥ 10 %"],
    ["Seuil à 15 % sur six mois", "Albumine en appui"],
    "Seuil",
    "Le seuil est de 15 % sur six mois.",
    ("HAS-FFN 2021 · Diagnostic de la dénutrition chez la personne de 70 ans et plus", "https://www.has-sante.fr"), saisie=unique("+≥ 10 %", "≥ 1 %", "≥ 3 %", "≥ 40 %")))
C(Carte("v71-250-16", "250-04", "signes", "Le cœur au ralenti", "unique", 6,
    "Anorexie avec IMC à 13 : quelle anomalie de la fréquence cardiaque ?",
    ["Une bradycardie"],
    ["Hypotension", "Économie d’énergie"],
    "Anomalie",
    "En dessous de 40/min, une hospitalisation s’impose.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Une bradycardie", "Une tachycardie jonctionnelle", "Une fibrillation atriale", "Un flutter")))
C(Carte("v71-250-17", "250-06", "imagerie", "Une coupe suffit", "unique", 7,
    "Coupe de scanner pour évaluer le muscle : quel niveau vertébral ?",
    ["L3"],
    ["Psoas et paravertébraux", "Surface en cm²/m²"],
    "Niveau",
    "Le scanner du bilan tumoral suffit.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+L3", "C2", "T4", "S3")))
C(Carte("v71-250-18", "250-06", "biologie", "Un dosage dégradé", "unique", 7,
    "Albumine dans la dénutrition : quel rôle depuis 2019 ?",
    ["Grader la sévérité"],
    ["HAS", "Demi-vie de vingt jours"],
    "Rôle",
    "Un syndrome inflammatoire la fait baisser sans dénutrition.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Grader la sévérité", "Affirmer le diagnostic", "Mesurer la masse musculaire", "Choisir la voie d’alimentation")))
C(Carte("v71-250-19", "250-08", "scores", "La poigne du patient", "unique", 6,
    "Sarcopénie selon l’EWGSOP2 : quel test du membre supérieur ?",
    ["Force de préhension"],
    ["26 kg chez l’homme", "16 kg chez la femme"],
    "Paramètre",
    "Une force basse évoque une sarcopénie.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Force de préhension", "Vitesse de marche", "Masse grasse", "Souplesse articulaire")))
C(Carte("v71-250-20", "250-04", "medicaments", "Une fraction libre qui monte", "unique", 6,
    "Hypoalbuminémie et AVK : quel risque médicamenteux ?",
    ["Surdosage"],
    ["Fraction libre accrue", "Doses à réduire"],
    "Risque",
    "Phénytoïne et sulfamides hypoglycémiants sont dans le même cas.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Surdosage", "Résistance", "Allergie", "Sevrage")))
C(Carte("v71-250-21", "250-04", "maladies", "Le muscle qui fond", "unique", 6,
    "Force de préhension basse chez un dénutri âgé : quelle affection ?",
    ["Sarcopénie"],
    ["Vitesse de marche", "Protéines et résistance"],
    "Affection",
    "Elle double le risque de chute.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Sarcopénie", "Polymyosite", "Myasthénie", "Rhabdomyolyse")))
C(Carte("v71-250-22", "250-05", "prises-en-charge", "Nourrir sans ordonnance", "unique", 7,
    "Petit appétit et courbe de poids plate : quel premier support enrichir ?",
    ["Ses repas habituels"],
    ["Huile, beurre, fromage", "Fractionnement"],
    "Support",
    "Les compléments oraux viennent si cela ne suffit pas.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Ses repas habituels", "Des compléments en poudre seuls", "Une nutrition parentérale", "Un biberon épaissi la nuit")))
C(Carte("v71-250-23", "250-05", "scores", "Un mètre ruban suffit", "unique", 7,
    "Périmètre brachial sur périmètre crânien inférieur à 0,30 : que dépiste-t-on ?",
    ["Dénutrition"],
    ["Entre 3 mois et 4 ans", "Sans balance"],
    "Trouble",
    "L’IMC et la vitesse de prise de poids complètent.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Dénutrition", "Obésité", "Microcéphalie", "Rachitisme")))
C(Carte("v71-250-24", "250-09", "complications", "Tête haute", "unique", 7,
    "Relever le buste à 30° pendant une nutrition entérale : pour prévenir quoi ?",
    ["Inhalation"],
    ["Résidu gastrique", "Trouble de conscience"],
    "Complication",
    "Elle conduit à une pneumopathie des bases.",
    ("Collège des enseignants de nutrition (CEN) · Référentiel, item 250 ; SFNCM, syndrome de renutrition inappropriée", "https://www.sfncm.org"), saisie=unique("+Inhalation", "Occlusion", "Ulcère gastrique", "Escarre")))
C(Carte("v71-250-25", "250-03", "signes", "Trois courbes, un ordre", "unique", 7,
    "Enfant qui mange moins : quelle mesure fléchit avant la taille ?",
    ["Poids"],
    ["Infléchissement rapide", "Taille ensuite"],
    "Mesure",
    "La croissance staturale ne casse qu’après plusieurs mois.",
    ("HAS-FFN 2021 · Diagnostic de la dénutrition chez la personne de 70 ans et plus", "https://www.has-sante.fr"), saisie=unique("+Poids", "Pointure", "Envergure", "Âge osseux")))
C(Carte("v71-250-26", "250-10", "complications", "Des muscles sans énergie", "unique", 6,
    "Renutrition trop rapide, faiblesse des muscles respiratoires : quelle anomalie ?",
    ["Hypophosphatémie"],
    ["Pic d’insuline", "Manque d’ATP"],
    "Anomalie",
    "Elle survient dans les premiers jours.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Hypophosphatémie", "Hypercalcémie", "Hyperkaliémie", "Hypernatrémie")))
C(Carte("v71-250-27", "250-10", "biologie", "Un ion à suivre chaque jour", "unique", 6,
    "Reprise alimentaire après un long jeûne : quel ion doser chaque jour ?",
    ["Phosphore"],
    ["Supplémenter d’emblée", "Thiamine associée"],
    "Ion",
    "Potassium et magnésium se surveillent en même temps.",
    ("HAS-FFN 2019 · Diagnostic de la dénutrition de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Phosphore", "Fluor", "Zinc", "Iode")))
C(Carte("v71-250-28", "250-07", "biologie", "Un chiffre pour la gravité", "unique", 5,
    "Dénutrition de la personne âgée : à quoi sert encore l’albuminémie ?",
    ["Grader la sévérité"],
    ["Sévère sous 30 g/L", "Interprétée avec la CRP"],
    "Usage",
    "Le MNA est, lui, un outil de dépistage.",
    ("HAS-FFN 2021 · Diagnostic de la dénutrition chez la personne de 70 ans et plus", "https://www.has-sante.fr"), saisie=unique("+Grader la sévérité", "Poser le diagnostic", "Dépister en ville", "Calculer les apports")))
C(Carte("v71-250-29", "250-07", "signes", "Peser et comparer", "unique", 5,
    "Dénutrition après 70 ans : quel élément s’ajoute à la perte de poids ?",
    ["Un critère étiologique"],
    ["Prise alimentaire réduite, maladie", "HAS 2021"],
    "Élément",
    "L’albuminémie sert à dire si la dénutrition est sévère.",
    ("HAS-FFN 2021 · Diagnostic de la dénutrition chez la personne de 70 ans et plus", "https://www.has-sante.fr"), saisie=unique("+Un critère étiologique", "Une albumine basse", "Un avis psychiatrique", "Un scanner musculaire")))
