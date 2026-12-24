"""Item 252 · Troubles nutritionnels chez le sujet âgé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr")
CNEG = ("Collège national des enseignants de gériatrie · Référentiel, item 252 Troubles nutritionnels du sujet âgé", "https://www.cneg-geriatrie.fr")

LOT = Lot(items=[252], theme={252: "geriatrie"}, icone={252: "cane"}, etiquette={252: "Nutrition du sujet âgé"})
C = LOT.cartes.append

C(Carte("dnsa-consequences", "252-01", "complications", "Conséquences de la dénutrition", "multi", 3,
    "Conséquences physiopathologiques de la dénutrition chez le sujet âgé ?",
    ["Sarcopénie"],
    ["Immunité", "Aggravation mutuelle"],
    "Cercle vicieux",
    "La dénutrition entraîne une perte de masse musculaire (sarcopénie, chutes, perte d’autonomie), un déficit immunitaire (infections), un retard de cicatrisation (escarres), une ostéoporose, des troubles digestifs, une modification de la pharmacocinétique (hypoalbuminémie et fraction libre des médicaments), une anorexie entretenant la dénutrition (cercle vicieux de la dénutrition : maladie, hypercatabolisme, anorexie, dénutrition, nouvelle maladie). Elle augmente la morbidité et la mortalité.",
    CNEG, saisie=multiple("+Sarcopénie", "+Déficit immunitaire", "+Retard de cicatrisation", "+Toxicité accrue des médicaments liés à l’albumine", "Augmentation de la masse musculaire", "Accélération de la cicatrisation")))
C(Carte("dnsa-besoins", "252-02", "seuils", "Besoins nutritionnels du sujet âgé", "match", 2,
    "Associez chaque besoin du sujet âgé à sa valeur.",
    ["Protéines → 1 à 1,2 g/kg/j"],
    ["Énergie", "Eau"],
    "Besoins",
    "Les besoins nutritionnels du sujet âgé ne diminuent pas : énergie 30 à 35 kcal/kg/j, protéines 1 à 1,2 g/kg/j (davantage en situation d’agression, 1,2 à 1,5), eau environ 1,5 L/j de boissons (soif diminuée), calcium 1 200 mg/j, vitamine D supplémentée. Une restriction alimentaire (régime sans sel strict, régime diabétique ou hypocholestérolémiant) est rarement justifiée et favorise la dénutrition.",
    CNEG, saisie=appariement(("Énergie", "30 à 35 kcal/kg/j"), ("Protéines", "1 à 1,2 g/kg/j"), ("Calcium", "1 200 mg/j"), ("Boissons", "Environ 1,5 L/j"))))
C(Carte("dnsa-fdr", "252-03", "etiologies", "Facteurs de risque de dénutrition", "multi", 1,
    "Facteurs de risque de dénutrition chez le sujet âgé ?",
    ["Mauvais état bucco-dentaire"],
    ["Social", "Restrictions alimentaires"],
    "Repérer",
    "Facteurs de risque : psycho-socio-environnementaux (isolement, veuvage, difficultés financières, maltraitance, entrée en institution), troubles bucco-dentaires, troubles de la déglutition, dépendance pour l’alimentation, troubles cognitifs et dépression, régimes restrictifs, polymédication, maladies aiguës ou chroniques (cancer, infections, insuffisance d’organe), douleurs. Prévention : repérage systématique (poids à chaque consultation, au moins une fois par mois en institution), soins dentaires, aide aux repas et portage, levée des régimes inutiles, activité physique.",
    HAS, saisie=multiple("+Mauvais état bucco-dentaire", "+Isolement social", "+Régime sans sel strict", "+Dépression", "Activité physique régulière", "Repas pris en famille")))
C(Carte("dnsa-criteres", "252-04", "scores", "Diagnostic de la dénutrition du sujet âgé", "multi", 1,
    "Critères phénotypiques de dénutrition chez la personne de 70 ans et plus (HAS 2021) ?",
    ["IMC inférieur à 22 kg/m²"],
    ["Pesée", "Force musculaire"],
    "1 phénotypique + 1 étiologique",
    "Diagnostic (HAS 2021, 70 ans et plus) : au moins 1 critère phénotypique (perte de poids ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou ≥ 10 % par rapport au poids habituel ; IMC inférieur à 22 kg/m² ; sarcopénie confirmée) et au moins 1 critère étiologique (réduction des apports ≥ 50 % pendant plus d’une semaine ou toute réduction pendant plus de 2 semaines ; absorption réduite ; situation d’agression). Dénutrition sévère : IMC inférieur à 20, perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois, ou albuminémie ≤ 30 g/L. Divergence : les critères HAS 2007 (albumine inférieure à 35 g/L, MNA inférieur à 17, IMC inférieur à 21) sont remplacés.",
    HAS, saisie=multiple("+IMC inférieur à 22 kg/m²", "+Perte de 5 % du poids en 1 mois", "+Sarcopénie confirmée", "Albuminémie inférieure à 35 g/L", "Préalbumine basse isolée")))
C(Carte("dnsa-complications", "252-05", "complications", "Complications de la dénutrition", "multi", 1,
    "Complications de la dénutrition chez le sujet âgé ?",
    ["Escarres"],
    ["Immunodépression", "Sarcopénie"],
    "Complications",
    "Complications : infections (pneumopathies, infections urinaires), escarres et retard de cicatrisation, chutes et fractures, perte d’autonomie et entrée en institution, décompensation des maladies chroniques, toxicité médicamenteuse, allongement des hospitalisations, mortalité accrue. Le syndrome de renutrition inappropriée est une complication de la renutrition trop rapide d’un patient sévèrement dénutri (hypophosphatémie).",
    CNEG, saisie=multiple("+Escarres", "+Infections", "+Chutes", "+Perte d’autonomie", "Hypertension artérielle", "Polyglobulie")))
C(Carte("dnsa-obesite-def", "252-06", "seuils", "Définition de l’obésité du sujet âgé", "single", 3,
    "Définition de l’obésité chez le sujet âgé ?",
    ["IMC ≥ 30 kg/m²"],
    ["Tour de taille", "Obésité sarcopénique"],
    "IMC 30",
    "L’obésité du sujet âgé se définit comme chez l’adulte par un IMC ≥ 30 kg/m², mais l’IMC reflète moins bien l’adiposité (perte de taille, sarcopénie). Le tour de taille et l’évaluation de la masse musculaire sont utiles. L’obésité sarcopénique associe excès de masse grasse et perte de masse et de force musculaires, avec un risque majeur de perte d’autonomie.",
    CNEG, saisie=unique("+IMC ≥ 30 kg/m²", "IMC ≥ 25 kg/m²", "IMC ≥ 35 kg/m²", "IMC ≥ 22 kg/m²")))
C(Carte("dnsa-obesite-consequences", "252-07", "complications", "Conséquences de l’obésité du sujet âgé", "sort", 3,
    "Conséquence négative ou effet protecteur de l’obésité chez le sujet âgé ?",
    ["Moins de fractures du col fémoral : protecteur"],
    ["Paradoxe", "Autonomie"],
    "Paradoxe de l’obésité",
    "Conséquences négatives : perte d’autonomie et limitations fonctionnelles, arthrose des membres inférieurs, chutes, incontinence urinaire, apnées du sommeil, insuffisance cardiaque, diabète, difficultés de soins. Effets protecteurs (« paradoxe de l’obésité ») : moindre risque de fracture du col fémoral (masse osseuse et amortissement), réserves en cas de maladie aiguë, mortalité plus faible pour un IMC modérément élevé chez le sujet très âgé. Un amaigrissement n’est proposé qu’avec prudence, en préservant la masse musculaire (activité physique, apports protéiques).",
    CNEG, saisie=tri("Négative", "Protectrice", a=["Perte d’autonomie", "Arthrose des genoux", "Apnées du sommeil"], b=["Moins de fractures du col fémoral", "Réserves en cas de maladie aiguë"])))
C(Carte("dnsa-biologie", "252-08", "biologie", "Biologie de la dénutrition", "truefalse", 2,
    "Vrai ou faux sur l’albuminémie dans la dénutrition du sujet âgé ?",
    ["Albumine utilisée pour la sévérité"],
    ["Inflammation", "Sévérité"],
    "Sévérité seulement",
    "Selon la HAS 2021, l’albuminémie n’est plus un critère diagnostique de la dénutrition mais un critère de sévérité (dénutrition sévère si ≤ 30 g/L), car elle baisse lors de l’inflammation (protéine négative de la phase aiguë) indépendamment de l’état nutritionnel ; elle s’interprète avec la CRP. La préalbumine (transthyrétine), de demi-vie courte, est utile pour suivre l’efficacité de la renutrition. Autres marqueurs : lymphopénie, hypocholestérolémie, carences (vitamine D, B12, folates, fer).",
    HAS, saisie=vrai_faux("V L’albuminémie ≤ 30 g/L définit une dénutrition sévère | L’albuminémie ≤ 35 g/L définit une dénutrition sévère", "V L’inflammation abaisse l’albuminémie | L’inflammation élève l’albuminémie", "F Une albuminémie normale exclut la dénutrition | Une albuminémie normale n’exclut pas la dénutrition", "F L’albuminémie est le critère diagnostique principal | L’albuminémie est un critère de sévérité")))
C(Carte("dnsa-pec", "252-09", "prises-en-charge", "Prise en charge de la dénutrition", "order", 2,
    "Ordonnez la stratégie de renutrition du sujet âgé dénutri.",
    ["Conseils diététiques et enrichissement"],
    ["Compléments", "Entérale"],
    "Paliers",
    "Prise en charge : traiter la cause et les facteurs favorisants (soins dentaires, dépression, levée des régimes restrictifs, aides humaines), conseils diététiques et alimentation enrichie (fractionnement, collations, aliments enrichis en protéines et en énergie), compléments nutritionnels oraux (2 par jour, entre les repas), nutrition entérale par sonde si échec ou impossibilité de la voie orale, nutrition parentérale en dernier recours (tube digestif non fonctionnel). Surveillance du poids et des apports ; prévention du syndrome de renutrition inappropriée (phosphore, thiamine) en cas de dénutrition sévère. Activité physique associée.",
    HAS, saisie=ordre("Conseils diététiques et alimentation enrichie", "Compléments nutritionnels oraux", "Nutrition entérale", "Nutrition parentérale")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dnsa-besoins": "edn-252-besoins",
    "dnsa-fdr": "edn-252-risque",
    "dnsa-criteres": "edn-252-criteres",
    "dnsa-obesite-def": "edn-252-obesite",
    "dnsa-biologie": "edn-252-albumine",
    "dnsa-pec": "edn-252-orale"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 15) ---
C(Carte("dnsa-m-crit1", "252-04", "seuils", "Dénutrition du sujet âgé", "multiple", 5,
    "Sujet ≥ 70 ans : critères phénotypiques de dénutrition ?",
    ["IMC < 22", "Perte ≥ 5 % en 1 mois", "Perte ≥ 10 % en 6 mois", "Sarcopénie confirmée"],
    ["Phénotype", "Âgé"],
    "HAS 2021",
    "Sujet âgé : IMC < 22, perte ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois ou par rapport au poids habituel, sarcopénie confirmée ; plus un critère étiologique (apports réduits ≥ 50 % > 1 semaine, absorption réduite, situation d’agression). Sévère : IMC < 20, perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois, albumine < 30 g/L.",
    HAS, saisie=multiple("+IMC < 22", "+Perte ≥ 5 % en 1 mois", "+Perte ≥ 10 % en 6 mois", "+Sarcopénie confirmée", "IMC < 25", "Préalbumine > 0,3 g/L")))
C(Carte("dnsa-m-sev1", "252-04", "seuils", "Dénutrition sévère du sujet âgé", "single", 5,
    "Sujet âgé : albuminémie de dénutrition sévère ?",
    ["< 30 g/L"],
    ["Sévérité", "Protéine"],
    "Sévérité",
    "Sujet âgé : dénutrition sévère si IMC < 20, perte ≥ 10 % en 1 mois ou ≥ 15 % en 6 mois, albuminémie < 30 g/L ; albumine < 35 g/L seulement pour la dénutrition modérée.",
    HAS, saisie=unique("+< 30 g/L", "< 35 g/L", "< 40 g/L", "< 25 g/L")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dnsa-o-sri1", "252-05", "complications", "Syndrome de renutrition inappropriée", "unique", 4,
    "Renutrition trop rapide d’un dénutri sévère : complication ?",
    ["Syndrome de renutrition inappropriée"],
    ["Phosphore", "Insuline"],
    "Renutrition",
    "Le syndrome de renutrition inappropriée complique la renutrition trop rapide d’un patient sévèrement dénutri : hypophosphatémie, hypokaliémie, hypomagnésémie, rétention hydrosodée, insuffisance cardiaque, troubles neurologiques. Prévention : apports progressifs, phosphore, thiamine, surveillance ionique.",
    CNEG, saisie=unique("+Syndrome de renutrition inappropriée", "Syndrome de Cushing", "Acidocétose diabétique par carence en insuline", "Hypercalcémie maligne")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("dnsa-i-bes1", "252-02", "sante-publique", "Besoins nutritionnels du sujet âgé", "multiple", 3,
    "Besoins nutritionnels du sujet âgé : principes ?",
    ["Besoins non diminués", "Protéines augmentées en cas d’agression", "Hydratation malgré une soif diminuée", "Vitamine D supplémentée"],
    ["Restriction", "Régime"],
    "Nutrition",
    "Les besoins nutritionnels du sujet âgé ne diminuent pas (≈ 30-40 kcal/kg/j, protéines ≈ 1-1,2 g/kg/j), davantage en situation d’agression ; soif diminuée : hydratation à surveiller ; vitamine D supplémentée, calcium. Une restriction alimentaire ou un régime sans sel strict favorisent la dénutrition.",
    HAS, saisie=multiple("+Besoins non diminués", "+Protéines augmentées en cas d’agression", "+Hydratation malgré une soif diminuée", "+Vitamine D supplémentée", "Régime sans sel strict", "Réduction des apports après 80 ans")))
C(Carte("dnsa-i-bes2", "252-02", "prises-en-charge", "Régimes et sujet âgé", "unique", 4,
    "Sujet âgé : risque d’un régime sans sel strict ?",
    ["Dénutrition"],
    ["Appétit", "Restriction"],
    "Régime",
    "Une restriction alimentaire ou un régime sans sel strict diminuent l’appétit et favorisent la dénutrition chez le sujet âgé : à éviter, sauf indication formelle et transitoire.",
    HAS, saisie=unique("+Dénutrition", "Hypertension rebond", "Hyperkaliémie", "Obésité")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("dnsa-l-pec1", "252-09", "prises-en-charge", "Dénutrition du sujet âgé : stratégie", "match", 3,
    "Situation et voie de renutrition : appariez.",
    ["Appariement"],
    ["Gériatrie", "Apports"],
    "Stratégie",
    "Voie orale d’abord : alimentation enrichie, levée des régimes restrictifs, aide au repas, compléments nutritionnels oraux, activité physique associée. Nutrition entérale en cas d’impossibilité de la voie orale ou d’apports insuffisants ; parentérale si tube digestif non fonctionnel. Prévention du syndrome de renutrition inappropriée (phosphore, thiamine, progressivité).",
    HAS, saisie=appariement(("Apports oraux possibles", "Alimentation enrichie et compléments"), ("Voie orale non réalisable", "Nutrition entérale"), ("Tube digestif non fonctionnel", "Nutrition parentérale"))))
C(Carte("dnsa-l-pec2", "252-09", "prises-en-charge", "Mesures associées à la renutrition", "multiple", 3,
    "Dénutrition du sujet âgé : mesures associées ?",
    ["Levée des régimes restrictifs", "Activité physique", "Prévention du syndrome de renutrition"],
    ["Gériatrie", "Apports"],
    "Mesures",
    "Levée des régimes restrictifs (sans sel, diabétique strict), aide au repas, activité physique associée pour la masse musculaire, prévention du syndrome de renutrition inappropriée (phosphore, potassium, thiamine).",
    CNEG, saisie=multiple("+Levée des régimes restrictifs", "+Activité physique", "+Prévention du syndrome de renutrition", "Régime sans sel strict", "Repos au lit prolongé")))
C(Carte("dnsa-l-obe1", "252-07", "maladies", "Obésité du sujet âgé", "truefalse", 3,
    "Obésité après 70 ans : vrai ou faux ?",
    ["Évaluer"],
    ["Gériatrie", "Poids"],
    "Conséquences",
    "Conséquences négatives : limitations fonctionnelles, arthrose des membres inférieurs, incontinence urinaire, apnées du sommeil, diabète. Effets protecteurs : mortalité plus faible pour un IMC modérément élevé chez le sujet très âgé. Un amaigrissement n’est proposé qu’avec prudence, en préservant la masse musculaire (activité physique, apports protéiques).",
    CNEG, saisie=vrai_faux("V Amaigrissement avec prudence | Amaigrissement rapide recommandé", "V Préserver la masse musculaire | Masse musculaire sans importance", "V IMC modérément élevé : mortalité plus faible | IMC modérément élevé : mortalité plus forte")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("dnsa-a-obe1", "252-06", "maladies", "Obésité du sujet âgé", "truefalse", 3,
    "Obésité du sujet âgé : vrai ou faux ?",
    ["Évaluer"],
    ["Sarcopénie", "IMC"],
    "Définition",
    "Chez le sujet âgé, l’IMC (≥ 30) reste utilisé mais reflète moins bien l’adiposité (perte de taille, sarcopénie) ; le tour de taille et l’évaluation de la masse musculaire sont utiles. L’obésité sarcopénique associe excès de masse grasse et diminution de la masse et de la force musculaires, avec un risque majeur de perte d’autonomie.",
    CNEG, saisie=vrai_faux("V IMC moins fiable chez l’âgé | IMC plus fiable chez l’âgé", "V Obésité sarcopénique à risque d’incapacité | Obésité sarcopénique protectrice", "V Tour de taille utile | Tour de taille inutile")))
C(Carte("dnsa-a-obe2", "252-06", "maladies", "Obésité sarcopénique", "unique", 3,
    "Obésité sarcopénique : définition ?",
    ["Excès de graisse et perte musculaire"],
    ["Autonomie", "Âgé"],
    "Définition",
    "L’obésité sarcopénique associe excès de masse grasse et diminution de la masse et de la force musculaires ; elle expose fortement à la perte d’autonomie.",
    CNEG, saisie=unique("+Excès de graisse et perte musculaire", "Obésité avec masse musculaire hypertrophiée", "Maigreur avec œdèmes", "IMC normal sans muscle")))
C(Carte("dnsa-a-obe3", "252-06", "maladies", "IMC chez l’âgé", "unique", 3,
    "Sujet âgé : pourquoi l’IMC reflète-t-il mal l’adiposité ?",
    ["Perte de taille et sarcopénie"],
    ["Tassement", "Composition"],
    "Mesure",
    "La perte de taille (tassements vertébraux) et la sarcopénie faussent l’IMC ; le tour de taille et l’évaluation musculaire complètent.",
    CNEG, saisie=unique("+Perte de taille et sarcopénie", "Hausse de la masse osseuse", "Rétention hydrique fréquente", "Hausse de la taille")))
C(Carte("dnsa-a-bio1", "252-08", "biologie", "Albumine et dénutrition du sujet âgé", "truefalse", 3,
    "Albuminémie chez le sujet âgé (HAS 2021) : vrai ou faux ?",
    ["Évaluer"],
    ["Inflammation", "Gravité"],
    "Biologie",
    "Selon la HAS 2021, l’albuminémie (≤ 35 g/L) est un critère de sévérité, non de diagnostic, chez le sujet âgé ; protéine négative de la phase aiguë, elle s’interprète avec la CRP, car elle baisse lors de l’inflammation indépendamment de l’état nutritionnel. La transthyrétine, de demi-vie courte, est utile pour suivre l’efficacité de la renutrition.",
    HAS, saisie=vrai_faux("V Albumine : critère de sévérité | Albumine : critère diagnostique", "V Interprétée avec la CRP | Interprétée sans la CRP", "V Transthyrétine pour le suivi | Transthyrétine pour le dépistage")))
C(Carte("dnsa-a-bio2", "252-08", "biologie", "Transthyrétine", "unique", 3,
    "Renutrition : marqueur biologique de suivi à demi-vie courte ?",
    ["Transthyrétine"],
    ["Préalbumine", "Efficacité"],
    "Suivi",
    "La transthyrétine (préalbumine), de demi-vie courte (2 jours), est utile pour suivre l’efficacité de la renutrition.",
    HAS, saisie=unique("+Transthyrétine", "Albumine", "Ferritine", "HbA1c")))
C(Carte("dnsa-a-bio3", "252-08", "seuils", "Seuil d’albumine", "unique", 3,
    "Dénutrition sévère du sujet âgé : seuil d’albuminémie (HAS 2021) ?",
    ["≤ 30 g/L"],
    ["Sévérité", "Immunoturbidimétrie"],
    "Seuil",
    "Chez le sujet de 70 ans et plus, une albuminémie ≤ 30 g/L définit la dénutrition sévère (≤ 35 g/L chez l’adulte de moins de 70 ans).",
    HAS, saisie=unique("≤ 40 g/L", "+≤ 30 g/L", "≤ 45 g/L", "≤ 20 g/L")))
C(Carte("dnsa-a-fdr1", "252-03", "etiologies", "Dénutrition du sujet âgé : risques", "match", 3,
    "Dénutrition du sujet âgé, facteur de risque et catégorie : appariez.",
    ["Appariement"],
    ["Âgé", "Nutrition"],
    "Facteurs",
    "Psycho-socio-environnementaux : isolement, difficultés financières, deuil, entrée en institution. Médicaux : troubles bucco-dentaires, dépression, démence, polymédication, régimes restrictifs. Prévention : pesée au moins une fois par mois en institution, levée des régimes inutiles, enrichissement de l’alimentation.",
    CNEG, saisie=appariement(("Difficultés financières", "Psycho-socio-environnemental"), ("Polymédication", "Médical"), ("Levée des régimes inutiles", "Prévention"))))
C(Carte("dnsa-a-fdr2", "252-03", "prises-en-charge", "Prévention en institution", "unique", 3,
    "Résident d’EHPAD : fréquence de pesée recommandée ?",
    ["Au moins une fois par mois"],
    ["Dépistage", "Institution"],
    "Prévention",
    "En institution, le poids est mesuré au moins une fois par mois (et à l’entrée), pour dépister précocement la dénutrition.",
    CNEG, saisie=unique("+Au moins une fois par mois", "Une fois par an", "À l’entrée seulement", "Chaque semestre")))
C(Carte("dnsa-a-fdr3", "252-03", "etiologies", "Régimes du sujet âgé", "truefalse", 3,
    "Prévention de la dénutrition du sujet âgé : vrai ou faux ?",
    ["Évaluer"],
    ["Régimes", "Isolement"],
    "Prévention",
    "Les régimes restrictifs (sans sel, diabétique strict) sont à lever s’ils sont inutiles ; l’entrée en institution, l’isolement et les difficultés financières sont des facteurs de risque.",
    CNEG, saisie=vrai_faux("V Lever les régimes inutiles | Renforcer les régimes restrictifs", "V Entrée en institution à risque | Entrée en institution protectrice", "V Difficultés financières favorisantes | Revenus sans influence")))
C(Carte("dnsa-a-csq1", "252-01", "complications", "Conséquences de la dénutrition", "multiple", 3,
    "Sujet âgé dénutri : retentissement ?",
    ["Perte de masse musculaire", "Hausse de la fraction libre des médicaments", "Perte d’autonomie"],
    ["Cercle vicieux", "Immunité"],
    "Conséquences",
    "La dénutrition entraîne une perte de masse musculaire (chutes, perte d’autonomie), un déficit immunitaire (infections), des escarres, des troubles digestifs, une hypoalbuminémie augmentant la fraction libre des médicaments, et une anorexie entretenant la dénutrition : cercle vicieux.",
    CNEG, saisie=multiple("+Perte de masse musculaire", "+Hausse de la fraction libre des médicaments", "+Perte d’autonomie", "Renforcement immunitaire", "Hausse de la densité osseuse")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dnsa-x2-cpl1", "252-05", "complications", "Complications de la dénutrition du sujet âgé", "multiple", 2,
    "Complications de la dénutrition du sujet âgé ?",
    ["Retard de cicatrisation", "Toxicité médicamenteuse", "Entrée en institution"],
    ["Gériatrie", "Poids"],
    "Conséquences",
    "Complications : infections, escarres et retard de cicatrisation, sarcopénie et chutes, décompensation des maladies chroniques, toxicité médicamenteuse (hypoalbuminémie), allongement des hospitalisations, entrée en institution, mortalité accrue.",
    HAS, saisie=multiple("+Retard de cicatrisation", "+Toxicité médicamenteuse", "+Entrée en institution", "Hypertension artérielle", "Hypercholestérolémie")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("dnsa-y2-reg1", "252-02", "prises-en-charge", "Régimes chez le sujet âgé", "truefalse", 2,
    "Nutrition du sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vieillissement", "Apport"],
    "Restrictions",
    "Besoins : 30-35 kcal/kg/j et 1-1,2 g/kg/j de protéines, davantage en situation d’agression. Une restriction alimentaire est rarement justifiée : régime diabétique ou sans sel strict diminuent l’appétit et favorisent la dénutrition, à éviter sauf indication formelle.",
    HAS, saisie=vrai_faux("V Régime sans sel strict à éviter | Régime sans sel strict recommandé", "V Besoins accrus si agression | Besoins réduits si agression", "V 1-1,2 g/kg/j de protéines | 0,5 g/kg/j de protéines")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dnsa-e3-csq1", "252-01", "mecanismes", "Sujet âgé : spirale", "truefalse", 2,
    "Dénutrition du sujet âgé, mécanismes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sujet âgé", "Nutrition"],
    "Mécanismes",
    "Conséquences de la dénutrition chez le sujet âgé : sarcopénie et perte de force, immunodépression, retard de cicatrisation ; « spirale de la dénutrition » (Ferry) : maladie aiguë → hypercatabolisme → dénutrition → nouvelles complications ; le vieillissement s’accompagne d’une anorexie physiologique et d’une moindre capacité d’adaptation.",
    CNEG, saisie=vrai_faux("V Immunodépression | Immunité renforcée", "V Spirale auto-entretenue | Récupération spontanée rapide", "F Masse musculaire préservée | Sarcopénie")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dnsa-j3-comp1", "252-05", "complications", "Dénutrition du sujet âgé : complications", "multiple", 2,
    "Dénutrition du sujet âgé : complications ?",
    ["Infections urinaires", "Allongement des hospitalisations", "Escarres"],
    ["Âgé", "Poids"],
    "Complications",
    "Complications : infections (pneumopathies, infections urinaires), escarres, chutes et fractures, sarcopénie, décompensation des maladies chroniques, allongement des hospitalisations, mortalité accrue ; syndrome de renutrition inappropriée (renutrition trop rapide d’un patient sévèrement dénutri : hypophosphorémie, rétention hydrosodée, insuffisance cardiaque, troubles neurologiques).",
    HAS, saisie=multiple("+Infections urinaires", "+Allongement des hospitalisations", "+Escarres", "Hypertension artérielle", "Prise de masse musculaire")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("dnsa-n3-cpl1", "252-05", "complications", "Dénutrition du sujet âgé : complications", "multiple", 2,
    "Sujet âgé dénutri : conséquences à redouter ?",
    ["Infections", "Escarres", "Chutes", "Mortalité accrue"],
    ["Sujet âgé", "Nutrition"],
    "Complications",
    "Complications de la dénutrition : sarcopénie, chutes et fractures, infections, escarres, retard de cicatrisation, décompensation des maladies chroniques, perte d’indépendance, mortalité accrue ; le syndrome de renutrition inappropriée est une complication de la renutrition trop rapide d’un patient sévèrement dénutri (hypophosphorémie, rétention hydrosodée, insuffisance cardiaque, troubles neurologiques) : apports progressifs et phosphore, vitamine B1.",
    CNEG, saisie=multiple("+Infections", "+Escarres", "+Chutes", "+Mortalité accrue", "Hypercholestérolémie", "Hypertension artérielle sévère")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-252-01", "252-02", "sante-publique", "Nutrition du sujet âgé", "unique", 7,
    "Sujet âgé : combien de kcal par kg et par jour ?",
    ["30"],
    ["Repas du soir pas trop tôt", "Jeûne nocturne < 12 h"],
    "Nombre",
    "Dénutri : 30 à 40.",
    ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr"), saisie=unique("+30", "5", "10", "80")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-252-02", "252-08", "biologie", "Dénutrition du sujet âgé", "unique", 7,
    "Albumine : quelle demi-vie ?",
    ["≈ 20 jours"],
    ["Transthyrétine : 2 jours", "Mauvais marqueur précoce"],
    "Biologie",
    "Baisse si inflammation.",
    ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr"), saisie=unique("+≈ 20 jours", "≈ 3 heures", "≈ 6 heures", "≈ 6 mois")))
C(Carte("v70-252-03", "252-09", "sante-publique", "Dénutrition du sujet âgé", "unique", 7,
    "Personne âgée dénutrie : quel apport en protéines ?",
    ["1,2 à 1,5 g/kg/j"],
    ["30 à 40 kcal/kg/j", "Fractionner"],
    "Dose",
    "Compléments : 400 kcal/j.",
    ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr"), saisie=unique("+1,2 à 1,5 g/kg/j", "0,3 à 0,5 g/kg/j", "5 g/kg/j", "0,8 g/kg/j")))
C(Carte("v71-252-01", "252-09", "prises-en-charge", "Compléments oraux", "unique", 5,
    "Compléments nutritionnels oraux du sujet âgé : à quel moment les donner ?",
    ["À distance des repas"],
    ["Collation", "Servis frais"],
    "Conseil",
    "En collation, au moins 2 h avant ou après un repas, pour ajouter des calories sans couper l’appétit. Objectif : 400 kcal ou 30 g de protéines par jour en plus.",
    ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr"), saisie=unique("+À distance des repas", "Juste avant le repas", "À la place du dîner", "Au milieu du repas")))
C(Carte("v71-252-02", "252-09", "prises-en-charge", "Indication de la nutrition entérale", "unique", 6,
    "Sujet âgé dénutri malgré enrichissement et compléments : quelle étape suivante ?",
    ["Nutrition entérale"],
    ["Tube digestif fonctionnel", "Réflexion éthique"],
    "Stratégie",
    "Entérale en cas d’échec ou d’impossibilité de la voie orale ; déconseillée dans la démence avancée. Parentérale si tube digestif inutilisable.",
    ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr"), saisie=unique("+Nutrition entérale", "Nutrition parentérale", "Régime hyperprotidique seul", "Anabolisants")))
C(Carte("v71-252-03", "252-04", "biologie", "Une protéine en baisse", "unique", 2,
    "80 ans, perte de poids de 12 % : quelle albuminémie classe la dénutrition comme sévère ?",
    ["< 30 g/L"],
    ["Marqueur de gravité, non de diagnostic", "CRP à regarder"],
    "Seuil",
    "La CRP aide à l’interpréter.",
    ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr"), saisie=unique("+< 30 g/L", "< 45 g/L", "< 40 g/L", "< 10 g/L")))
C(Carte("v71-252-04", "252-09", "seuils", "Refaire du muscle à 85 ans", "unique", 2,
    "Renutrition d’un aîné : quelle ration protéique quotidienne viser ?",
    ["1,2 à 1,5 g/kg/j"],
    ["30 à 40 kcal/kg chaque jour", "Exercice contre résistance"],
    "Ration",
    "L’apport énergétique visé est de 30 à 40 kcal/kg/j.",
    ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr"), saisie=unique("+1,2 à 1,5 g/kg/j", "0,3 à 0,5 g/kg/j", "0,6 à 0,8 g/kg/j", "3 à 4 g/kg/j")))
C(Carte("v71-252-05", "252-09", "prises-en-charge", "Un goûter, pas un dessert", "unique", 1,
    "CNO : comment les placer dans la journée sans couper l’appétit ?",
    ["À distance des repas"],
    ["Deux heures d’écart", "Frais et en petites gorgées"],
    "Moment",
    "On vise au moins 400 kcal par jour en plus.",
    ("HAS-FFAMCO · Diagnostic de la dénutrition chez la personne de 70 ans et plus (2021)", "https://www.has-sante.fr"), saisie=unique("+À distance des repas", "En remplacement du dîner", "Juste avant le déjeuner", "Au réveil seulement")))
