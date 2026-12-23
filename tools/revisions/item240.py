"""Item 240 · Hypoglycémie chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEEDMM = ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org")
SFE = ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org")
IHSG = ("International Hypo Study Group · Glucose concentrations of less than 3.0 mmol/L should be reported, Diabetes Care 2017", "https://doi.org/10.2337/dc16-2215")
SFD = ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org")
SFP = ("Société française de pédiatrie · Référentiel de pédiatrie, item 240", "https://www.sfpediatrie.com")

LOT = Lot(items=[240], theme={240: "endo"}, icone={240: "metabolism"}, etiquette={240: "Hypoglycémie"})
C = LOT.cartes.append

C(Carte("hypog-whipple", "240-01", "signes", "Triade de Whipple", "multi", 1,
    "Éléments de la triade de Whipple ?",
    ["Symptômes, glycémie basse, correction par resucrage"],
    ["Non-diabétique", "Trois critères"],
    "Triade",
    "Chez le non-diabétique, l’hypoglycémie se définit par la triade de Whipple : symptômes compatibles, glycémie veineuse basse mesurée au moment des symptômes, disparition des symptômes après correction de la glycémie. Une glycémie capillaire seule ne suffit pas à affirmer une hypoglycémie organique : elle doit être confirmée au laboratoire.",
    SFE, saisie=multiple("+Symptômes compatibles", "+Glycémie veineuse basse au moment des symptômes", "+Disparition des symptômes après resucrage", "Glycémie capillaire basse isolée", "Insulinémie élevée", "Perte de connaissance")))
C(Carte("hypog-seuils", "240-01", "seuils", "Seuils d’hypoglycémie", "match", 2,
    "Associe chaque situation à son seuil d’hypoglycémie.",
    ["Non-diabétique : < 0,50 g/L ; diabétique : < 0,70 g/L, sévère < 0,54 g/L"],
    ["mmol/L", "Niveaux 1 et 2"],
    "Seuils",
    "Non-diabétique : glycémie veineuse inférieure à 0,50 g/L (2,8 mmol/L) avec triade de Whipple ; l’Endocrine Society retient 0,55 g/L (3,0 mmol/L), divergence sans conséquence pratique. Diabétique traité : alerte (niveau 1) en dessous de 0,70 g/L (3,9 mmol/L), hypoglycémie cliniquement significative (niveau 2) en dessous de 0,54 g/L (3,0 mmol/L). Niveau 3 (sévère) : nécessité de l’aide d’un tiers, quelle que soit la valeur.",
    IHSG, saisie=appariement(("Non-diabétique, triade de Whipple", "Moins de 0,50 g/L"), ("Diabétique, niveau 1 (alerte)", "Moins de 0,70 g/L"), ("Diabétique, niveau 2", "Moins de 0,54 g/L"), ("Diabétique, niveau 3", "Aide d’un tiers nécessaire"))))
C(Carte("hypog-diab-seuil", "240-01", "seuils", "Seuil d’alerte chez le diabétique", "slider", 1,
    "Seuil d’hypoglycémie chez un diabétique traité (g/L) ?",
    ["0,70 g/L"],
    ["3,9 mmol/L", "Niveau 1"],
    "Alerte",
    "Chez le diabétique traité par insuline ou insulinosécréteurs, toute glycémie inférieure à 0,70 g/L (3,9 mmol/L) impose un resucrage, même sans symptôme. En dessous de 0,54 g/L (3,0 mmol/L), l’hypoglycémie est cliniquement significative.",
    IHSG, saisie=curseur("Glycémie (g/L)", 0.70, 0.30, 1.20, 0.05, "g/L")))
C(Carte("hypog-enfant-def", "240-01", "signes", "Hypoglycémie du nourrisson", "multi", 2,
    "Signes d’hypoglycémie chez un nourrisson ?",
    ["Signes non spécifiques : malaise, hypotonie, convulsions, refus alimentaire"],
    ["Peu évocateurs", "Glycémie capillaire"],
    "Nourrisson",
    "Chez le nourrisson, les signes sont trompeurs : pâleur, sueurs, malaise, hypotonie, cri anormal, refus de boire, trémulations, apnées, convulsions, troubles de conscience. Toute anomalie neurologique ou malaise impose une glycémie capillaire, confirmée par une glycémie veineuse avec prélèvement du bilan étiologique au moment de l’hypoglycémie (échantillon critique).",
    SFP, saisie=multiple("+Hypotonie", "+Convulsions", "+Refus de boire", "+Malaise avec pâleur et sueurs", "Fièvre isolée", "Polyurie")))
C(Carte("hypog-regulation", "240-02", "mecanismes", "Hormones de la glycémie", "sort", 2,
    "Hormone hypoglycémiante ou hyperglycémiante ?",
    ["Seule l’insuline est hypoglycémiante"],
    ["Contre-régulation", "Rapides et lentes"],
    "Effet",
    "L’insuline est la seule hormone hypoglycémiante. Les hormones de contre-régulation sont hyperglycémiantes : glucagon et adrénaline (action rapide, glycogénolyse et néoglucogenèse), cortisol et hormone de croissance (action lente, en quelques heures). Leur déficit (insuffisance surrénale, insuffisance antéhypophysaire) expose à l’hypoglycémie, surtout chez l’enfant.",
    CEEDMM, saisie=tri("Hypoglycémiante", "Hyperglycémiante", a=["Insuline"], b=["Glucagon", "Adrénaline", "Cortisol", "Hormone de croissance"])))
C(Carte("hypog-cascade", "240-02", "mecanismes", "Réponse à la baisse de glycémie", "order", 3,
    "Classe les réponses à une glycémie qui baisse.",
    ["Baisse insuline, glucagon et adrénaline, symptômes, troubles cognitifs"],
    ["Seuils successifs", "Défense physiologique"],
    "Seuils",
    "Quand la glycémie baisse : la sécrétion d’insuline diminue d’abord (vers 0,80 g/L), puis glucagon et adrénaline sont sécrétés (vers 0,65-0,70 g/L), puis apparaissent les symptômes neurogènes (vers 0,55 g/L), et enfin les troubles neuroglucopéniques (en dessous de 0,50 g/L). Des hypoglycémies répétées abaissent ces seuils et causent la non-perception des hypoglycémies.",
    CEEDMM, saisie=ordre("Baisse de la sécrétion d’insuline", "Sécrétion de glucagon et d’adrénaline", "Symptômes neurogènes", "Troubles neuroglucopéniques")))
C(Carte("hypog-signes", "240-03", "signes", "Signes neurogènes et neuroglucopéniques", "sort", 2,
    "Signe neurogène ou neuroglucopénique ?",
    ["Neurogènes : tremblements, sueurs, palpitations, faim ; neuroglucopéniques : confusion, déficit"],
    ["Adrénergique", "Cerveau"],
    "Mécanisme",
    "Signes neurogènes (adrénergiques et cholinergiques), d’alarme : tremblements, palpitations, anxiété, sueurs, faim, paresthésies. Signes neuroglucopéniques, par manque de glucose cérébral : troubles de concentration, confusion, troubles du comportement, diplopie, déficit focal, convulsions, coma. Les bêtabloquants masquent les signes adrénergiques (pas les sueurs).",
    CEEDMM, saisie=tri("Neurogène", "Neuroglucopénique", a=["Tremblements", "Palpitations", "Sueurs", "Faim"], b=["Confusion", "Diplopie", "Déficit moteur focal", "Convulsions"])))
C(Carte("hypog-masque", "240-03", "signes", "Hypoglycémie non ressentie", "multi", 3,
    "Qu’est-ce qui fait perdre la perception des hypoglycémies ?",
    ["Hypoglycémies répétées, diabète ancien, neuropathie autonome, bêtabloquants"],
    ["Signes d’alarme", "Seuil abaissé"],
    "Perception",
    "La non-perception des hypoglycémies est favorisée par les hypoglycémies répétées (abaissement du seuil de contre-régulation), un diabète ancien, la neuropathie autonome, les bêtabloquants, l’alcool et le grand âge. Éviter toute hypoglycémie pendant quelques semaines peut restaurer la perception. Ces patients relèvent d’un capteur de glucose avec alarmes.",
    SFD, saisie=multiple("+Hypoglycémies répétées", "+Diabète ancien", "+Neuropathie autonome", "+Bêtabloquants", "Metformine", "Hyperthyroïdie")))
C(Carte("hypog-coma", "240-04", "signes", "Coma hypoglycémique", "multi", 1,
    "Caractéristiques du coma hypoglycémique ?",
    ["Coma agité, sueurs, Babinski bilatéral, convulsions"],
    ["Diabétique sous insuline", "Glycémie capillaire"],
    "Coma",
    "Le coma hypoglycémique est souvent agité, avec sueurs profuses, hypothermie, signe de Babinski bilatéral, hyperréflexie, parfois convulsions ou déficit focal trompeur. Il est d’installation brutale, sans signe de déshydratation ni de ventilation de Kussmaul. Tout coma ou trouble neurologique impose une glycémie capillaire immédiate.",
    CEEDMM, saisie=multiple("+Agitation", "+Sueurs profuses", "+Signe de Babinski bilatéral", "+Convulsions", "Déshydratation majeure", "Ventilation de Kussmaul")))
C(Carte("hypog-avc", "240-04", "signes", "Glycémie devant un déficit", "single", 1,
    "Hémiplégie brutale chez un diabétique sous insuline : premier geste ?",
    ["Glycémie capillaire"],
    ["Diagnostic différentiel", "Avant l’imagerie"],
    "Geste",
    "Une hypoglycémie peut mimer un AVC (déficit focal, aphasie) : la glycémie capillaire fait partie du bilan immédiat de tout déficit neurologique, avant l’imagerie. Le déficit régresse après resucrage s’il est hypoglycémique.",
    CEEDMM, saisie=unique("+Glycémie capillaire", "IRM cérébrale", "EEG", "Ponction lombaire")))
C(Carte("hypog-coma-diff", "240-04", "signes", "Comas du diabétique", "match", 2,
    "Associe chaque coma du diabétique à son signe distinctif.",
    ["Hypoglycémique : sueurs, agitation ; acidocétose : Kussmaul ; hyperosmolaire : déshydratation"],
    ["Installation", "Terrain"],
    "Signe",
    "Coma hypoglycémique : brutal, agité, sueurs, Babinski bilatéral. Acidocétose : polypnée de Kussmaul, odeur acétonique, douleurs abdominales, cétonémie. Hyperosmolaire : sujet âgé, installation progressive, déshydratation majeure, glycémie très élevée. Acidose lactique : sous metformine avec insuffisance rénale, choc, lactates élevés.",
    CEEDMM, saisie=appariement(("Coma hypoglycémique", "Sueurs profuses et agitation"), ("Acidocétose", "Polypnée de Kussmaul"), ("Coma hyperosmolaire", "Déshydratation majeure progressive"), ("Acidose lactique", "Lactates élevés sous metformine"))))
C(Carte("hypog-medic", "240-05", "medicaments", "Antidiabétiques hypoglycémiants", "multi", 1,
    "Antidiabétiques pouvant provoquer une hypoglycémie ?",
    ["Insuline, sulfamides hypoglycémiants, glinides"],
    ["Insulinosécréteurs", "En monothérapie"],
    "Classe",
    "Seuls l’insuline et les insulinosécréteurs (sulfamides hypoglycémiants : gliclazide, glimépiride, glibenclamide ; glinides : répaglinide) exposent à l’hypoglycémie. La metformine, les inhibiteurs de DPP-4, les agonistes du GLP-1 et les inhibiteurs de SGLT2 n’en donnent pas en monothérapie, mais majorent le risque associés à l’insuline ou à un sulfamide.",
    SFD, saisie=multiple("+Insuline", "+Gliclazide", "+Répaglinide", "Metformine", "Sitagliptine", "Dapagliflozine", "Sémaglutide")))
C(Carte("hypog-su", "240-05", "medicaments", "Hypoglycémie sous sulfamide", "multi", 2,
    "Facteurs favorisant une hypoglycémie sous sulfamide ?",
    ["Insuffisance rénale, âge, repas sauté, alcool, interactions"],
    ["Sujet âgé", "Demi-vie longue"],
    "Risque",
    "Hypoglycémie sous sulfamide favorisée par l’insuffisance rénale (accumulation), le grand âge, la dénutrition, le repas sauté, l’effort, l’alcool et les interactions : le miconazole (y compris en gel buccal) est contre-indiqué avec les sulfamides ; fluconazole, cotrimoxazole et clarithromycine majorent aussi le risque. Elle est souvent prolongée et récidivante.",
    SFD, saisie=multiple("+Insuffisance rénale", "+Repas sauté", "+Miconazole associé", "+Consommation d’alcool", "Hypothyroïdie traitée", "Prise de metformine")))
C(Carte("hypog-miconazole", "240-05", "medicaments", "Sulfamides et miconazole", "single", 2,
    "Association contre-indiquée avec les sulfamides hypoglycémiants ?",
    ["Miconazole"],
    ["Antifongique", "Inhibiteur enzymatique"],
    "Interaction",
    "Le miconazole, même en gel buccal, potentialise l’effet des sulfamides hypoglycémiants (inhibition de leur métabolisme) et peut provoquer des hypoglycémies sévères, voire un coma : association contre-indiquée.",
    SFD, saisie=unique("+Miconazole", "Amoxicilline", "Paracétamol", "Oméprazole")))
C(Carte("hypog-glycemie-insuline", "240-05", "medicaments", "Circonstances sous insuline", "multi", 1,
    "Circonstances d’hypoglycémie chez un diabétique sous insuline ?",
    ["Repas sauté, effort, erreur de dose, alcool, insuffisance rénale"],
    ["Balance", "Éducation"],
    "Cause",
    "Sous insuline, l’hypoglycémie résulte d’un déséquilibre entre dose et besoins : repas sauté ou pauvre en glucides, effort physique non anticipé, erreur ou excès de dose, injection intramusculaire ou dans un nouveau site, alcool, insuffisance rénale, gastroparésie, perte de poids, insuffisance surrénale associée.",
    SFD, saisie=multiple("+Repas sauté", "+Effort physique non anticipé", "+Erreur de dose", "+Consommation d’alcool", "Infection fébrile", "Corticothérapie")))
C(Carte("hypog-orga", "240-06", "etiologies", "Hypoglycémie chez le patient malade", "multi", 2,
    "Causes d’hypoglycémie chez un non-diabétique malade ?",
    ["Médicaments, alcool, insuffisance hépatique, rénale, surrénale, sepsis, dénutrition"],
    ["Patient hospitalisé", "Contexte évident"],
    "Terrain",
    "Chez un patient malade ou hospitalisé, l’hypoglycémie est d’abord médicamenteuse (quinine, cotrimoxazole, pentamidine, fluoroquinolones, disopyramide, tramadol) ou toxique (alcool), ou liée à une défaillance d’organe : insuffisance hépatique ou rénale sévère, sepsis, dénutrition (anorexie mentale), insuffisance surrénale ou antéhypophysaire.",
    SFE, saisie=multiple("+Intoxication alcoolique", "+Insuffisance hépatocellulaire", "+Insuffisance surrénale", "+Sepsis sévère", "+Anorexie mentale", "Hyperthyroïdie", "Syndrome de Cushing")))
C(Carte("hypog-insulinome", "240-06", "etiologies", "Exploration de l’insulinome", "single", 2,
    "Examen de référence pour diagnostiquer un insulinome ?",
    ["Épreuve de jeûne de 72 heures"],
    ["Patient en bonne santé apparente", "Triade de Whipple"],
    "Hospitalisation",
    "Chez un patient en bonne santé apparente avec hypoglycémies à jeun, l’épreuve de jeûne de 72 heures, en hospitalisation, cherche une hypoglycémie avec insuline et peptide C inappropriés (non freinés). Recherche de sulfamides dans le sang. Localisation ensuite : scanner, IRM, écho-endoscopie pancréatique, TEP au GLP-1 analogue.",
    SFE, saisie=unique("+Épreuve de jeûne de 72 heures", "Hyperglycémie provoquée orale", "Dosage isolé de l’insuline", "Scanner abdominal d’emblée")))
C(Carte("hypog-peptide", "240-06", "biologie", "Insuline et peptide C", "match", 3,
    "Associe chaque profil biologique pendant l’hypoglycémie à sa cause.",
    ["Insulinome : insuline et peptide C élevés ; insuline exogène : peptide C bas"],
    ["Peptide C endogène", "Sulfamide"],
    "Peptide C",
    "Pendant l’hypoglycémie : insulinome, insuline et peptide C inappropriés, sulfamides négatifs. Prise cachée de sulfamides : même profil, mais sulfamides positifs dans le sang. Injection d’insuline exogène : insuline élevée, peptide C effondré (l’insuline injectée n’a pas de peptide C). Tumeur non insulaire sécrétant de l’IGF-2 : insuline et peptide C bas.",
    SFE, saisie=appariement(("Insuline et peptide C élevés, sulfamides négatifs", "Insulinome"), ("Insuline élevée, peptide C effondré", "Injection d’insuline cachée"), ("Insuline et peptide C élevés, sulfamides positifs", "Prise de sulfamides cachée"), ("Insuline et peptide C bas", "Tumeur sécrétant de l’IGF-2"))))
C(Carte("hypog-postprandial", "240-06", "etiologies", "Hypoglycémie après chirurgie bariatrique", "single", 3,
    "Malaises une à trois heures après les repas, ancien bypass : diagnostic ?",
    ["Hypoglycémie post-prandiale après bypass"],
    ["Hyperinsulinisme réactionnel", "Fractionnement des repas"],
    "Chronologie des malaises",
    "Après bypass gastrique, l’arrivée rapide des glucides dans le grêle provoque un pic glycémique puis un hyperinsulinisme réactionnel, avec hypoglycémie une à trois heures après le repas. Traitement : repas fractionnés pauvres en sucres rapides, acarbose ; à distinguer du dumping précoce (dans les 30 minutes).",
    SFE, saisie=unique("+Hypoglycémie post-bypass", "Insulinome", "Insuffisance surrénale", "Dumping syndrome précoce")))
C(Carte("hypog-resucrage", "240-07", "prises-en-charge", "Resucrage oral", "multi", 1,
    "Diabétique conscient à 0,55 g/L : conduite à tenir ?",
    ["15 g de sucre, contrôle à 15 minutes"],
    ["Règle des 15", "Prévenir la récidive"],
    "Resucrage",
    "Patient conscient capable d’avaler : 15 g de glucides rapides (3 morceaux de sucre, 150 mL de jus de fruit ou de soda non light, une cuillère à soupe de miel), contrôle de la glycémie à 15 minutes, nouveau resucrage si elle reste inférieure à 0,70 g/L, puis collation glucidique lente si le repas est éloigné. Chez l’enfant : environ 0,3 g/kg de glucides rapides.",
    SFD, saisie=multiple("+15 g de glucides rapides", "+Glycémie de contrôle à 15 minutes", "+Collation si repas éloigné", "Injection de glucagon", "Chocolat ou biscuit gras", "Doubler l’insuline suivante")))
C(Carte("hypog-inconscient", "240-07", "prises-en-charge", "Hypoglycémie avec troubles de conscience", "multi", 1,
    "Hypoglycémie avec trouble de conscience : traitements possibles ?",
    ["Glucagon IM ou nasal, ou sérum glucosé IV"],
    ["Pas de voie orale", "Entourage formé"],
    "Urgence",
    "Ne jamais donner à boire à un patient inconscient (fausse route). À domicile, l’entourage injecte du glucagon 1 mg IM ou SC (0,5 mg chez l’enfant de moins de 25 kg) ou administre 3 mg de glucagon par voie nasale. En médicalisé : glucosé à 30 % IV direct (une à deux ampoules) puis perfusion de glucosé à 10 % ; resucrage oral dès le réveil.",
    CEEDMM, saisie=multiple("+Glucagon 1 mg en IM ou SC", "+Glucagon nasal 3 mg", "+Glucosé 30 % IV puis glucosé 10 %", "Resucrage oral immédiat", "Insuline rapide IV", "Corticoïdes IV")))
C(Carte("hypog-glucagon-ci", "240-07", "prises-en-charge", "Limites du glucagon", "multi", 3,
    "Situations où le glucagon est inefficace ou à éviter ?",
    ["Hypoglycémie aux sulfamides, alcoolique, insuffisance hépatique, jeûne prolongé"],
    ["Glycogène hépatique", "Insulinosécrétion"],
    "Glycogène",
    "Le glucagon agit en libérant le glycogène hépatique : il est inefficace quand les réserves sont épuisées (intoxication alcoolique, insuffisance hépatique, jeûne prolongé, dénutrition) et à éviter dans l’hypoglycémie aux sulfamides, car il stimule aussi l’insulinosécrétion. Préférer alors le glucosé IV.",
    CEEDMM, saisie=multiple("+Hypoglycémie sous sulfamide", "+Intoxication alcoolique", "+Insuffisance hépatocellulaire", "+Jeûne prolongé", "Diabète de type 1 sous pompe", "Enfant de 8 ans sous insuline")))
C(Carte("hypog-su-surv", "240-07", "prises-en-charge", "Surveillance après sulfamide", "single", 2,
    "Hypoglycémie sévère sous gliclazide, corrigée : conduite ?",
    ["Hospitalisation avec surveillance prolongée"],
    ["Récidive", "Demi-vie longue"],
    "Sulfamide",
    "Une hypoglycémie sous sulfamide est prolongée et récidivante (demi-vie longue, accumulation en insuffisance rénale) : hospitalisation, perfusion de glucosé et surveillance de la glycémie pendant au moins 24 à 48 heures, même après une correction initiale. Réévaluer ensuite le traitement (arrêt du sulfamide chez le sujet âgé ou insuffisant rénal).",
    SFD, saisie=unique("+Hospitalisation prolongée", "Retour à domicile", "Doubler la dose du soir", "Glucagon en relais oral")))
C(Carte("hypog-dosage", "240-07", "biologie", "Échantillon critique", "single", 3,
    "Hypoglycémie inexpliquée chez un non-diabétique : que faire avant de resucrer ?",
    ["Prélever glycémie, insuline, peptide C"],
    ["Avant correction", "Si état stable"],
    "Prélèvement",
    "Chez un non-diabétique sans cause évidente, prélever au moment de l’hypoglycémie et avant resucrage (si cela ne le retarde pas dangereusement) : glycémie veineuse, insulinémie, peptide C, recherche de sulfamides, cortisol, et chez l’enfant cétonémie, lactates, acides gras libres, carnitine. Cet échantillon critique oriente toute l’enquête.",
    SFE, saisie=unique("+Prélever glycémie, insuline, peptide C", "Attendre une deuxième hypoglycémie", "Faire une HbA1c", "Scanner pancréatique")))
C(Carte("hypog-sources", "240-07", "prises-en-charge", "Quantité de glucides", "slider", 1,
    "Quantité de glucides rapides pour resucrer un adulte conscient (g) ?",
    ["15 g"],
    ["Un verre de jus", "Resucrage puis contrôle"],
    "Grammes",
    "Resucrage d’un adulte conscient : 15 g de glucides rapides (3 morceaux de sucre n° 4, 150 mL de jus de fruit ou de soda sucré), puis contrôle à 15 minutes. Chez l’enfant : environ 0,3 g/kg.",
    SFD, saisie=curseur("Glucides (g)", 15, 5, 50, 5, "g")))
C(Carte("hypog-prevention", "240-07", "prises-en-charge", "Prévention des hypoglycémies", "truefalse", 2,
    "Prévention des hypoglycémies chez le diabétique : vrai ou faux ?",
    ["Éducation, sucre sur soi, glucagon pour l’entourage, glycémie avant conduite"],
    ["Éducation thérapeutique", "Permis de conduire"],
    "Prévention",
    "Le patient traité par insuline ou insulinosécréteur porte toujours du sucre, son entourage est formé au glucagon, il mesure sa glycémie avant de conduire (pas de conduite si elle est inférieure à 0,70 g/L, ou si les hypoglycémies sévères se répètent). Les capteurs avec alarmes aident en cas de non-perception. Une hypoglycémie impose de chercher sa cause et d’adapter les doses.",
    SFD, saisie=vrai_faux("V Le patient porte toujours du sucre sur lui | Le patient n’a pas besoin de sucre sur lui", "V L’entourage est formé au glucagon | L’entourage n’a pas à connaître le glucagon", "F Une hypoglycémie impose d’arrêter l’insuline | Une hypoglycémie impose d’adapter l’insuline sans l’arrêter", "V La glycémie est mesurée avant de conduire | La glycémie est inutile avant de conduire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hypog-signes": "edn-240-03-v58",
    "hypog-orga": "edn-240-06-v58",
    "hypog-whipple": "lot-240-01",
    "hypog-coma": "lot-240-04",
    "hypog-medic": "lot-240-05",
    "hypog-resucrage": "lot-240-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hypog-w-coma1", "240-04", "signes", "Coma hypoglycémique", "single", 6,
    "Diabétique sous insuline, coma agité, sueurs, signe de Babinski bilatéral : premier geste ?",
    ["Glycémie capillaire"],
    ["Bout du doigt", "Avant tout examen", "Sueurs"],
    "Mesure immédiate",
    "Coma hypoglycémique : agité, sueurs profuses, Babinski bilatéral, parfois signes focaux ou convulsions. Tout coma impose une glycémie capillaire immédiate puis resucrage IV (G30 %) ou glucagon.",
    CEEDMM, saisie=unique("+Glycémie capillaire", "Scanner cérébral", "Ponction lombaire", "EEG en urgence")))
C(Carte("hypog-w-coma2", "240-04", "prises-en-charge", "Traitement du coma hypoglycémique", "single", 6,
    "Coma hypoglycémique, voie veineuse disponible : traitement ?",
    ["Glucosé 30 % IV"],
    ["Ampoules", "Relais par perfusion", "Resucrage"],
    "Voie veineuse",
    "Coma hypoglycémique : glucosé 30 % IV (2 à 4 ampoules) puis relais par G10 % ; sans voie veineuse : glucagon IM ou SC (inefficace sous sulfamides, alcool ou jeûne prolongé) ; pas de resucrage oral.",
    SFD, saisie=unique("+Glucosé 30 % IV", "Insuline rapide", "Sérum salé isotonique", "Resucrage oral par trois morceaux de sucre")))
C(Carte("hypog-w-coma3", "240-04", "signes", "Coma hypoglycémique", "single", 6,
    "Coma hypoglycémique sous sulfamide corrigé par G30 % : risque après réveil ?",
    ["Récidive prolongée"],
    ["Demi-vie longue", "Hospitalisation", "Perfusion continue"],
    "Durée d’action",
    "Sous sulfamide hypoglycémiant, l’hypoglycémie peut récidiver pendant 24-48 h : hospitalisation, perfusion de glucosé et surveillance glycémique rapprochée ; glucagon inefficace.",
    CEEDMM, saisie=unique("+Récidive prolongée", "Hyperglycémie rebond", "Acidocétose", "Sortie possible dès le premier resucrage réussi")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("hypog-x-res1", "240-07", "prises-en-charge", "Resucrage", "single", 4,
    "Resucrage oral : glycémie de contrôle 15 minutes après à 0,62 g/L. Conduite ?",
    ["Nouveau resucrage de 15 g"],
    ["Seuil 0,70", "Répéter", "Contrôle"],
    "Après le premier resucrage",
    "Patient conscient capable d’avaler : 15 g de glucides rapides (3 morceaux de sucre n° 4, 150 mL de jus ou de soda, une cuillère à soupe de miel), contrôle à 15 minutes, nouveau resucrage si la glycémie reste inférieure à 0,70 g/L, puis collation si le prochain repas est loin.",
    SFD, saisie=unique("+Nouveau resucrage de 15 g", "Glucagon intramusculaire", "Glucosé 30 % IV", "Attendre le repas")))
C(Carte("hypog-x-res2", "240-07", "prises-en-charge", "Resucrage", "multi", 4,
    "Équivalents de 15 g de glucides rapides ?",
    ["3 morceaux de sucre n° 4", "150 mL de jus de fruit", "1 cuillère à soupe de miel"],
    ["Cuisine", "Boisson", "Ruche"],
    "Quantités",
    "15 g de glucides rapides : 3 morceaux de sucre n° 4, 150 mL de jus de fruit ou de soda non light, une cuillère à soupe de miel ou de confiture. Le chocolat (riche en graisses) est trop lent.",
    SFD, saisie=multiple("+3 morceaux de sucre n° 4", "+150 mL de jus de fruit", "+1 cuillère à soupe de miel", "Une barre de chocolat noir", "Un verre de soda light")))
C(Carte("hypog-x-glu1", "240-07", "medicaments", "Glucagon", "match", 5,
    "Associe chaque situation à la dose de glucagon.",
    ["Adulte, voie IM : 1 mg"],
    ["Poids", "Nez", "Âge"],
    "Posologie",
    "Glucagon : 1 mg en IM ou SC chez l’adulte et l’enfant de plus de 25 kg, 0,5 mg chez l’enfant de moins de 25 kg ; ou 3 mg par voie nasale (dès 4 ans). Resucrage oral dès le réveil.",
    SFD, saisie=appariement(("Adulte, voie intramusculaire", "1 mg"), ("Enfant de moins de 25 kg", "0,5 mg"), ("Voie nasale", "3 mg"))))
C(Carte("hypog-x-glu2", "240-07", "medicaments", "Glucagon", "truefalse", 5,
    "Glucagon dans l’hypoglycémie sévère : vrai ou faux ?",
    ["Vrai"],
    ["Glycogène", "Réserves", "Foie"],
    "Mécanisme",
    "Le glucagon agit en libérant le glycogène hépatique : il est inefficace quand les réserves sont épuisées (jeûne prolongé, alcool, insuffisance hépatique) et peu adapté sous sulfamides (stimulation insulinique). Ne jamais faire boire un patient inconscient.",
    SFD, saisie=vrai_faux("V Il agit en libérant le glycogène hépatique | Il agit en stimulant l’absorption intestinale",
                         "V Il est inefficace après un jeûne prolongé | Il reste efficace après un jeûne prolongé",
                         "F On peut faire boire un patient inconscient | On ne fait pas boire un patient inconscient")))
C(Carte("hypog-x-su1", "240-07", "prises-en-charge", "Hypoglycémie sous sulfamide", "single", 5,
    "Hypoglycémie sévère sous sulfamide corrigée : durée de surveillance glycémique ?",
    ["24 à 48 heures"],
    ["Demi-vie", "Récidive", "Hospitalisation"],
    "Surveillance",
    "Sous sulfamide, l’hypoglycémie peut récidiver même après correction initiale : hospitalisation, perfusion de glucosé et surveillance glycémique pendant au moins 24 à 48 heures, puis réévaluation du traitement (arrêt du sulfamide chez le sujet âgé).",
    SFD, saisie=unique("+24 à 48 heures", "2 heures", "6 heures", "Une semaine")))
C(Carte("hypog-x-pr1", "240-07", "prises-en-charge", "Prévention des hypoglycémies", "multi", 5,
    "Diabétique sous insuline : mesures de prévention des hypoglycémies ?",
    ["Sucre sur soi", "Glucagon pour l’entourage", "Glycémie avant de conduire", "Capteur avec alarme"],
    ["Éducation", "Proches", "Volant"],
    "Prévention",
    "Prévention : éducation (signes, resucrage), sucre sur soi, glucagon prescrit et entourage formé, glycémie avant de conduire, adaptation des doses à l’activité. Les capteurs avec alarmes aident en cas de non-perception des hypoglycémies.",
    SFD, saisie=multiple("+Sucre sur soi", "+Glucagon pour l’entourage", "+Glycémie avant de conduire", "+Capteur avec alarme", "Sauter le repas suivant", "Doubler l’insuline lente")))
C(Carte("hypog-x-dos1", "240-07", "biologie", "Hypoglycémie du non-diabétique", "truefalse", 5,
    "Hypoglycémie inexpliquée chez un non-diabétique : vrai ou faux ?",
    ["Vrai"],
    ["Échantillon critique", "Avant resucrage", "Enquête"],
    "Prélèvement",
    "Chez un non-diabétique sans cause évidente, prélever avant le resucrage (si cela ne le retarde pas dangereusement) : glycémie veineuse, insuline, peptide C, proinsuline, bêta-hydroxybutyrate, recherche de sulfamides. Cet échantillon critique oriente toute l’enquête.",
    SFE, saisie=vrai_faux("V On prélève avant de resucrer si possible | On resucre puis on prélève une heure après",
                         "V Le peptide C distingue insuline endogène et exogène | Le peptide C ne distingue pas insuline endogène et exogène",
                         "F Le prélèvement peut retarder un resucrage urgent | Le prélèvement ne doit pas retarder un resucrage urgent")))
C(Carte("hypog-x-org1", "240-06", "etiologies", "Hypoglycémie organique", "multi", 5,
    "Non-diabétique : médicaments pouvant donner une hypoglycémie ?",
    ["Cotrimoxazole", "Pentamidine", "Fluoroquinolones", "Tramadol"],
    ["Iatrogénie", "Anti-infectieux", "Antalgique"],
    "Causes médicamenteuses",
    "Médicaments hypoglycémiants hors antidiabétiques : cotrimoxazole, pentamidine, fluoroquinolones, quinine, disopyramide, tramadol, bêtabloquants (masquent les signes). Chez le patient hospitalisé, penser aussi aux défaillances d’organe et au sepsis.",
    SFE, saisie=multiple("+Cotrimoxazole", "+Pentamidine", "+Fluoroquinolones", "+Tramadol", "Paracétamol", "Oméprazole")))
C(Carte("hypog-x-org2", "240-06", "etiologies", "Hypoglycémie organique", "single", 5,
    "Patient en bonne santé, hypoglycémies à jeun, peptide C élevé, sulfamides négatifs : diagnostic ?",
    ["Insulinome"],
    ["Pancréas", "Insuline endogène", "Tumeur"],
    "Hyperinsulinisme",
    "Chez un patient en bonne santé apparente avec hypoglycémies à jeun : insuline et peptide C inappropriés et recherche de sulfamides négative évoquent un insulinome (épreuve de jeûne de 72 heures). Sulfamides : même profil biologique, d’où leur recherche systématique dans le sang.",
    SFE, saisie=unique("+Insulinome", "Injection d’insuline", "Insuffisance surrénale", "Insuffisance hépatique chronique décompensée")))
C(Carte("hypog-x-org3", "240-06", "imagerie", "Insulinome", "multi", 6,
    "Insulinome biologiquement prouvé : examens de localisation ?",
    ["Écho-endoscopie pancréatique", "Scanner ou IRM pancréatique", "TEP aux analogues du GLP-1"],
    ["Pancréas", "Petite tumeur", "Isotopique"],
    "Localisation",
    "Le diagnostic d’insulinome est d’abord biologique (épreuve de jeûne), la localisation ensuite : scanner ou IRM pancréatique, écho-endoscopie pancréatique, TEP aux analogues du GLP-1 (exendine) si non localisé.",
    SFE, saisie=multiple("+Écho-endoscopie pancréatique", "+Scanner ou IRM pancréatique", "+TEP aux analogues du GLP-1", "Scintigraphie osseuse", "Coloscopie")))
C(Carte("hypog-x-org4", "240-06", "etiologies", "Hypoglycémie organique", "match", 5,
    "Associe chaque profil biologique à sa cause.",
    ["Sulfamide : insuline et peptide C hauts"],
    ["Origine endogène", "Toxicologie", "Défaillance"],
    "Profils",
    "Insuline et peptide C élevés : insulinome ou prise de sulfamide (recherche sanguine de sulfamides). Insuline élevée avec peptide C bas : insuline exogène. Insuline et peptide C bas : cause non insulinique (insuffisance hépatique, surrénale, antéhypophysaire, sepsis, dénutrition).",
    SFE, saisie=appariement(("Peptide C élevé et sulfamide détecté", "Prise de sulfamide"), ("Insuline élevée, peptide C bas", "Insuline exogène"), ("Insuline et peptide C bas", "Insuffisance surrénale"))))
C(Carte("hypog-x-org5", "240-06", "etiologies", "Hypoglycémie post-prandiale", "single", 5,
    "Après bypass, malaise dans les 30 minutes suivant le repas : diagnostic ?",
    ["Dumping précoce"],
    ["Délai court", "Osmotique", "Bypass"],
    "Distinction temporelle",
    "Après bypass gastrique : dumping précoce dans les 30 minutes (arrivée rapide d’un bol hyperosmolaire) ; hypoglycémie post-prandiale tardive une à trois heures après le repas (pic glycémique puis réponse insulinique excessive). Traitement : repas fractionnés pauvres en sucres rapides, acarbose.",
    SFE, saisie=unique("+Dumping précoce", "Hypoglycémie tardive", "Insulinome", "Gastroparésie diabétique sévère")))
C(Carte("hypog-x-org6", "240-06", "prises-en-charge", "Hypoglycémie post-prandiale", "multi", 5,
    "Hypoglycémie post-prandiale après bypass : traitement ?",
    ["Repas fractionnés", "Éviter les sucres rapides", "Acarbose"],
    ["Diététique", "Alpha-glucosidase", "Pic glycémique"],
    "Prise en charge",
    "Hypoglycémie post-prandiale après chirurgie bariatrique : l’arrivée rapide des glucides dans le grêle provoque un pic glycémique puis une réponse insulinique excessive. Traitement : repas fractionnés pauvres en sucres rapides et riches en fibres et protéines, acarbose en deuxième ligne.",
    SFE, saisie=multiple("+Repas fractionnés", "+Éviter les sucres rapides", "+Acarbose", "Sulfamide au coucher", "Jeûne de 24 heures")))
C(Carte("hypog-x-com1", "240-04", "signes", "Coma hypoglycémique", "truefalse", 5,
    "Coma hypoglycémique : vrai ou faux ?",
    ["Vrai"],
    ["Installation", "Réflexes", "Température"],
    "Sémiologie",
    "Coma hypoglycémique : installation brutale, agitation, sueurs, hypothermie, hyperréflexie, signe de Babinski bilatéral, convulsions ; un déficit focal trompeur est possible et régresse après resucrage.",
    SFD, saisie=vrai_faux("V Il est d’installation brutale | Il est d’installation progressive sur plusieurs jours",
                         "V Une hypothermie est possible | Une hyperthermie élevée est un signe typique",
                         "V Il peut donner un déficit focal trompeur | Il ne donne pas de déficit focal")))
C(Carte("hypog-x-com2", "240-04", "prises-en-charge", "Coma hypoglycémique", "order", 5,
    "Coma hypoglycémique avec voie veineuse : ordonne la prise en charge.",
    ["Glycémie capillaire"],
    ["Ampoules", "Perfusion", "Surveillance"],
    "Séquence",
    "Coma hypoglycémique : glycémie capillaire, glucosé 30 % IV (2 à 4 ampoules), puis relais par glucosé 10 %, resucrage oral au réveil, surveillance glycémique rapprochée et recherche de la cause. Sans voie veineuse : glucagon (inefficace sous sulfamides). Pas de resucrage oral chez le patient inconscient.",
    SFD, saisie=ordre("Glycémie capillaire", "Glucosé 30 % IV", "Relais par glucosé 10 %", "Resucrage oral au réveil")))
C(Carte("hypog-x-com3", "240-04", "signes", "Coma hypoglycémique", "single", 5,
    "Déficit neurologique aigu : examen à faire avant l’imagerie ?",
    ["Glycémie capillaire"],
    ["Bilan immédiat", "Doigt", "Régressif"],
    "Piège",
    "La glycémie capillaire fait partie du bilan immédiat de tout déficit neurologique ou trouble de conscience, avant l’imagerie : une hypoglycémie peut mimer un AVC, et le déficit régresse après resucrage.",
    SFD, saisie=unique("+Glycémie capillaire", "Ponction lombaire", "Électroencéphalogramme", "Doppler des troncs supra-aortiques")))
C(Carte("hypog-x-com4", "240-04", "signes", "Comas du diabétique", "sort", 5,
    "Range chaque signe selon le coma qu’il évoque.",
    ["Sueurs profuses"],
    ["Hypoglycémie", "Cétose"],
    "Diagnostic différentiel",
    "Coma hypoglycémique : brutal, agitation, sueurs, hypothermie, hyperréflexie. Acidocétose : installation progressive, glycémie très élevée, cétonémie, polypnée de Kussmaul, odeur acétonique, douleurs abdominales. Acidose lactique : sous metformine avec insuffisance rénale.",
    SFD, saisie=tri("Coma hypoglycémique", "Acidocétose", a=("Sueurs profuses", "Installation brutale", "Hyperréflexie"), b=("Odeur acétonique", "Douleurs abdominales", "Cétonémie élevée"))))
C(Carte("hypog-x-med1", "240-05", "medicaments", "Antidiabétiques et hypoglycémie", "sort", 5,
    "Range chaque antidiabétique selon son risque d’hypoglycémie en monothérapie.",
    ["Glimépiride"],
    ["Insulinosécréteurs", "Sensibilisateurs"],
    "Risque",
    "Hypoglycémies : insuline, sulfamides (glibenclamide, gliclazide, glimépiride), glinides. Pas d’hypoglycémie en monothérapie : metformine, inhibiteurs de DPP-4, agonistes du GLP-1, inhibiteurs de SGLT2 ; mais ils majorent le risque associés à l’insuline ou aux sulfamides.",
    SFD, saisie=tri("Risque d’hypoglycémie", "Pas d’hypoglycémie seul", a=("Glimépiride", "Répaglinide", "Glibenclamide"), b=("Metformine", "Sitagliptine", "Dapagliflozine"))))
C(Carte("hypog-x-med2", "240-05", "medicaments", "Antidiabétiques et hypoglycémie", "truefalse", 5,
    "Agoniste du GLP-1 associé à un sulfamide : vrai ou faux ?",
    ["Vrai"],
    ["Association", "Réduction de dose", "Monothérapie"],
    "Associations",
    "Les agonistes du GLP-1, les inhibiteurs de DPP-4 et de SGLT2 ne donnent pas d’hypoglycémie en monothérapie mais majorent le risque associés à l’insuline ou à un sulfamide : réduire la dose de ceux-ci.",
    SFD, saisie=vrai_faux("V L’association majore le risque d’hypoglycémie | L’association supprime le risque d’hypoglycémie",
                         "V On réduit souvent la dose du sulfamide | On double souvent la dose du sulfamide",
                         "V En monothérapie, il donne peu d’hypoglycémies | En monothérapie, il donne beaucoup d’hypoglycémies")))
C(Carte("hypog-x-med3", "240-05", "medicaments", "Sulfamides hypoglycémiants", "multi", 5,
    "Sulfamide hypoglycémiant : médicaments majorant le risque d’hypoglycémie ?",
    ["Miconazole", "Fluconazole", "Clarithromycine", "Cotrimoxazole"],
    ["Interactions", "Métabolisme", "Anti-infectieux"],
    "Interactions",
    "Le miconazole est contre-indiqué avec les sulfamides, même en gel buccal (inhibition de leur métabolisme, hypoglycémie sévère voire coma). Fluconazole, clarithromycine et cotrimoxazole majorent aussi le risque.",
    SFD, saisie=multiple("+Miconazole", "+Fluconazole", "+Clarithromycine", "+Cotrimoxazole", "Rifampicine", "Amoxicilline")))
C(Carte("hypog-x-med4", "240-05", "etiologies", "Hypoglycémie sous insuline", "multi", 5,
    "Diabétique sous insuline : causes d’hypoglycémie à rechercher ?",
    ["Injection intramusculaire involontaire", "Repas pauvre en glucides", "Perte de poids", "Injection dans un nouveau site"],
    ["Absorption", "Lipodystrophie", "Besoins"],
    "Circonstances",
    "Sous insuline : repas sauté ou pauvre en glucides, effort, alcool, erreur de dose, injection intramusculaire involontaire, injection dans un nouveau site après une zone de lipodystrophie (absorption accrue), perte de poids, dénutrition, insuffisance rénale.",
    SFD, saisie=multiple("+Injection intramusculaire involontaire", "+Repas pauvre en glucides", "+Perte de poids", "+Injection dans un nouveau site", "Infection fébrile", "Corticothérapie orale")))
C(Carte("hypog-x-med5", "240-05", "medicaments", "Sulfamides hypoglycémiants", "single", 5,
    "Sulfamide : facteur expliquant des hypoglycémies prolongées chez l’insuffisant rénal ?",
    ["Accumulation du médicament"],
    ["Élimination", "Demi-vie", "Rein"],
    "Pharmacocinétique",
    "En insuffisance rénale, les sulfamides (et leurs métabolites) s’accumulent : hypoglycémies sévères et prolongées, surtout chez le sujet âgé. Elles imposent hospitalisation et surveillance prolongée.",
    SFD, saisie=unique("+Accumulation du médicament", "Hausse de la sécrétion de glucagon", "Résistance à l’insuline", "Baisse de l’absorption intestinale")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("hypog-z-df1", "240-01", "biologie", "Confirmation", "truefalse", 5,
    "Hypoglycémie organique du non-diabétique : vrai ou faux ?",
    ["Vrai"],
    ["Capillaire", "Laboratoire", "Bilan"],
    "Définition",
    "Une glycémie capillaire seule ne suffit pas à affirmer une hypoglycémie organique : elle doit être confirmée au laboratoire par une glycémie veineuse, avec prélèvement du bilan étiologique (insuline, peptide C) au moment de l’hypoglycémie. Seuil : < 0,50 g/L (2,8 mmol/L) ; l’Endocrine Society retient 0,55 g/L, divergence sans conséquence pratique.",
    CEEDMM, saisie=vrai_faux("V Une glycémie capillaire seule ne suffit pas | Une glycémie capillaire basse affirme le diagnostic",
                             "V Le bilan étiologique est prélevé pendant l’hypoglycémie | Le bilan étiologique est prélevé à jeun le lendemain",
                             "V 0,50 g/L correspond à 2,8 mmol/L | 0,50 g/L correspond à 5,5 mmol/L")))
C(Carte("hypog-z-df2", "240-01", "seuils", "Conversion", "single", 5,
    "Hypoglycémie du non-diabétique : seuil en mmol/L ?",
    ["2,8 mmol/L"],
    ["Unité", "Conversion", "0,50 g/L"],
    "Seuil",
    "Le seuil d’hypoglycémie du non-diabétique est 0,50 g/L, soit 2,8 mmol/L (facteur de conversion ≈ 5,5).",
    SFE, saisie=unique("+2,8 mmol/L", "5,5 mmol/L", "7,0 mmol/L", "1,1 mmol")))
C(Carte("hypog-z-df3", "240-01", "seuils", "Seuils internationaux", "single", 6,
    "Seuil d’hypoglycémie du non-diabétique retenu par l’Endocrine Society ?",
    ["0,55 g/L"],
    ["Américain", "Société savante", "Divergence"],
    "Litige",
    "Le référentiel français retient < 0,50 g/L, l’Endocrine Society 0,55 g/L : divergence sans conséquence pratique.",
    SFE, saisie=unique("+0,55 g/L", "0,70 g/L", "0,90 g/L", "0,30 g/L")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("hypog-d-sig1", "240-03", "signes", "Hypoglycémies non ressenties", "single", 4,
    "Hypoglycémies non ressenties : mécanisme ?",
    ["Abaissement du seuil de contre-régulation"],
    ["Répétition", "Adrénergique"],
    "Mécanisme",
    "Signes d’hypoglycémie : adrénergiques (sueurs, tremblements, palpitations, faim) puis neuroglucopéniques par manque de glucose cérébral (troubles de concentration, confusion, coma, convulsions). Hypoglycémies répétées : abaissement du seuil de contre-régulation, hypoglycémies non ressenties ; éviter toute hypoglycémie pendant quelques semaines peut restaurer la perception ; ces patients relèvent d’un capteur de glucose avec alarmes. Les bêtabloquants masquent les signes adrénergiques.",
    SFD, saisie=unique("+Abaissement du seuil de contre-régulation", "Excès de glucagon", "Hyperthyroïdie associée", "Insulinorésistance")))
C(Carte("hypog-d-sig2", "240-03", "signes", "Bêtabloquants et hypoglycémie", "single", 5,
    "Diabétique sous bêtabloquant : effet sur l’hypoglycémie ?",
    ["Masque les signes adrénergiques"],
    ["Tremblement", "Palpitations"],
    "Interaction",
    "Les bêtabloquants masquent tremblements et palpitations ; les sueurs persistent.",
    SFD, saisie=unique("+Masque les signes adrénergiques", "Prévient l’hypoglycémie", "Accentue les palpitations", "Provoque une hyperglycémie majeure")))
C(Carte("hypog-d-sig3", "240-03", "prises-en-charge", "Restaurer la perception", "single", 5,
    "Hypoglycémies non ressenties : mesure qui restaure la perception ?",
    ["Éviter les hypoglycémies quelques semaines"],
    ["Seuil", "Capteur"],
    "Récupération",
    "Éviter toute hypoglycémie pendant quelques semaines remonte le seuil de contre-régulation ; capteur de glucose avec alarmes.",
    SFD, saisie=unique("+Éviter les hypoglycémies quelques semaines", "Augmenter les doses d’insuline", "Ajouter un bêtabloquant", "Supprimer les collations")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("hypog-x2-sig1", "240-03", "signes", "Signes de l’hypoglycémie", "match", 2,
    "Associer chaque signe d’hypoglycémie à son mécanisme.",
    ["Appariement"],
    ["Glucose", "Diabète"],
    "Mécanisme",
    "Signes adrénergiques (tremblements, palpitations, pâleur), cholinergiques (sueurs, faim), puis neuroglucopéniques par manque de glucose cérébral (troubles de concentration, du comportement, confusion, convulsions, coma). Les patients non ressentants relèvent d’un capteur de glucose avec alarmes.",
    SFD, saisie=appariement(("Palpitations", "Adrénergique"), ("Sueurs", "Cholinergique"), ("Troubles du comportement", "Neuroglucopénique"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("hypog-r3-vol1", "240-07", "prises-en-charge", "Hypoglycémie et conduite automobile", "unique", 2,
    "Diabétique, glycémie capillaire à 0,65 g/L avant de conduire : attitude ?",
    ["Se resucrer, ne pas conduire"],
    ["Glycémie", "Conduite"],
    "Conduite",
    "Hypoglycémie : patient conscient capable d’avaler : 15 g de sucre per os puis contrôle à 15 minutes et collation ; sinon glucagon ou glucosé IV ; pas de conduite si la glycémie est inférieure à 0,70 g/L (se resucrer et attendre la normalisation) ; sous sulfamide, l’hypoglycémie peut récidiver même après correction initiale, d’où une surveillance prolongée.",
    SFD, saisie=unique("+Se resucrer, ne pas conduire", "Conduire en surveillant", "Conduire après un repas léger", "Injecter son insuline rapide")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-240-01", "240-01", "signes", "Hypoglycémie", "unique", 5,
    "Triade affirmant une hypoglycémie vraie : quel nom ?",
    ["Whipple"],
    ["Signes, glycémie basse, correction", "Insulinome"],
    "Sémiologie",
    "Signes neuroglucopéniques, glycémie basse au même moment, disparition au resucrage.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+Whipple", "Virchow", "Charcot", "Cushing")))
C(Carte("v70-240-02", "240-01", "signes", "Hypoglycémie", "unique", 5,
    "Signes adrénergiques de l’hypoglycémie : lesquels ?",
    ["Sueurs, tremblement, palpitations"],
    ["Avant les signes neurologiques", "Faim"],
    "Sémiologie",
    "Adrénergiques vers 0,60 g/L, neuroglucopéniques vers 0,50 g/L.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+Sueurs, tremblement, palpitations", "Mutisme, stupeur", "Aphasie, hémiplégie", "Diplopie, somnolence, convulsions")))
C(Carte("v70-240-03", "240-01", "signes", "Hypoglycémie", "unique", 5,
    "Diabétique sans signes d’alarme : quelle cause médicamenteuse ?",
    ["Bêtabloquant"],
    ["Masque les palpitations", "Sueurs conservées"],
    "Sémiologie",
    "Les bêtabloquants non sélectifs masquent tachycardie et tremblements.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+Bêtabloquant", "IPP", "Paracétamol", "Nitré")))
C(Carte("v70-240-04", "240-02", "mecanismes", "Hypoglycémie", "unique", 5,
    "Première réponse hormonale à la baisse de glycémie ?",
    ["Arrêt de l’insuline"],
    ["Avant le glucagon", "0,80 g/L"],
    "Mécanisme",
    "L’insuline chute d’abord, puis glucagon et adrénaline montent, enfin cortisol et GH.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org"), saisie=unique("+Arrêt de l’insuline", "Hausse de l’insuline", "Chute du glucagon", "Sécrétion d’ocytocine")))
C(Carte("v70-240-05", "240-04", "signes", "Coma hypoglycémique", "unique", 5,
    "Coma hypoglycémique : que montre l’examen neurologique ?",
    ["Hypertonie, réflexes vifs"],
    ["Babinski bilatéral", "Sueurs"],
    "Exploration",
    "Coma agité avec sueurs, hypertonie, Babinski ; acidocétose : coma calme hypotonique.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org"), saisie=unique("+Hypertonie, réflexes vifs", "Hypotonie, aréflexie", "Rigidité en roue dentée", "Spasticité unilatérale fixe")))
C(Carte("v70-240-06", "240-04", "complications", "Coma hypoglycémique", "unique", 5,
    "Coma hypoglycémique prolongé : séquelle possible ?",
    ["Encéphalopathie"],
    ["Souffrance corticale", "Rare"],
    "Complication",
    "Exceptionnel mais possible : troubles cognitifs, état végétatif.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org"), saisie=unique("+Encéphalopathie", "Diabète insipide", "Néphrite", "Cataracte")))
C(Carte("v70-240-07", "240-04", "biologie", "Coma hypoglycémique", "unique", 5,
    "Coma de cause inconnue : dosage capillaire à faire en premier ?",
    ["Glucose"],
    ["En quelques secondes", "Traitement immédiat"],
    "Biologie",
    "Toute confusion ou tout coma impose une glycémie capillaire immédiate.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org"), saisie=unique("+Glucose", "Lactates", "Cétones", "Hémoglobine")))
C(Carte("v70-240-08", "240-05", "etiologies", "Hypoglycémie", "unique", 5,
    "Insuline et sport : effet retardé possible ?",
    ["Hypoglycémie nocturne"],
    ["Reconstitution du glycogène", "Réduire la dose"],
    "Étiologie",
    "L’effort augmente la sensibilité à l’insuline pendant 24 h.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+Hypoglycémie nocturne", "Cétose immédiate", "Hyperglycémie durable", "Aucun")))
C(Carte("v70-240-09", "240-05", "medicaments", "Hypoglycémie", "unique", 5,
    "Antidiabétique oral qui n’expose pas aux hypoglycémies ?",
    ["Metformine"],
    ["Pas de sécrétion d’insuline", "Biguanide"],
    "Traitement",
    "Metformine, gliptine, GLP-1, SGLT2 seuls : risque très faible.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+Metformine", "Glibenclamide", "Gliclazide", "Répaglinide")))
C(Carte("v70-240-10", "240-06", "biologie", "Hypoglycémie", "unique", 5,
    "Peptide C bas et insuline haute pendant un malaise : cause ?",
    ["Injection d’insuline"],
    ["Factice", "Soignant"],
    "Biologie",
    "Insuline exogène : peptide C effondré ; insulinome et sulfamides : peptide C élevé.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+Injection d’insuline", "Insulinome", "Sulfamide", "Prise de glibenclamide")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-240-11", "240-04", "maladies", "Hypoglycémie", "unique", 4,
    "Hypoglycémie sévère : quelle définition ?",
    ["Aide d’un tiers nécessaire"],
    ["Indépendante du chiffre", "Conscience"],
    "Diagnostic",
    "Grade 3 : altération cognitive exigeant une aide extérieure.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org"), saisie=unique("+Aide d’un tiers nécessaire", "Glycémie sous 0,9 g/L", "Sueurs abondantes", "Faim intense")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-240-12", "240-04", "medicaments", "Hypoglycémie", "unique", 4,
    "Glucagon de secours : quelle dose selon la voie ?",
    ["1 mg IM ou 3 mg nasal"],
    ["Entourage formé", "Diabète insuliné"],
    "Quantité",
    "Inefficace si foie vide de glycogène (alcool, dénutrition).",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org"), saisie=unique("+1 mg IM ou 3 mg nasal", "10 mg IM", "0,01 mg nasal", "100 mg IM")))
C(Carte("v70-240-13", "240-04", "medicaments", "Hypoglycémie", "unique", 6,
    "Glucagon inutile dans quelle intoxication ?",
    ["Alcoolique"],
    ["Réserves de glycogène épuisées", "Glucosé IV"],
    "Traitement",
    "Il l’est aussi sous sulfamide car il relance l’insulinosécrétion.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org"), saisie=unique("+Alcoolique", "Insulinique", "Aux bêtabloquants", "Aux inhibiteurs calciques")))
C(Carte("v70-240-14", "240-06", "etiologies", "Hypoglycémie", "unique", 6,
    "Malaises à jeun, insuline et peptide C hauts, imagerie normale : que doser ?",
    ["Sulfamides hypoglycémiants"],
    ["Prise cachée", "Plasma ou urines"],
    "Étiologie",
    "Peptide C bas : injection d’insuline cachée.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+Sulfamides hypoglycémiants", "Cortisol urinaire", "Catécholamines", "Glucagon")))
C(Carte("v70-240-15", "240-07", "prises-en-charge", "Hypoglycémie", "unique", 4,
    "Resucrage : combien de morceaux de sucre pour 15 g ?",
    ["3"],
    ["Sucre n° 4", "Contrôle à 15 minutes"],
    "Nombre",
    "Ou 150 mL de jus de fruit ou une cuillère à soupe de miel.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+3", "1", "8", "12")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-240-16", "240-01", "signes", "Hypoglycémie", "unique", 6,
    "Hypoglycémie : quel signe relève du manque de glucose au cerveau ?",
    ["Trouble de concentration"],
    ["Neuroglucopénie", "Diplopie, confusion"],
    "Sémiologie",
    "Les autres signes sont adrénergiques.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+Trouble de concentration", "Tremblement", "Palpitations", "Sueurs")))
C(Carte("v70-240-17", "240-05", "medicaments", "Hypoglycémie", "unique", 7,
    "Sulfamides ou glinides : quel danger commun chez l’insuffisant rénal ?",
    ["Hypoglycémie"],
    ["Demi-vie allongée", "Resucrage prolongé"],
    "Traitement",
    "Le répaglinide est moins risqué car éliminé par la bile.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+Hypoglycémie", "Acidose lactique", "Cétose", "Hypercalcémie")))
C(Carte("v70-240-18", "240-06", "etiologies", "Hypoglycémie organique", "unique", 7,
    "Hypoglycémie, volumineuse tumeur du foie, insuline basse : quel facteur ?",
    ["IGF-2"],
    ["Tumeur mésenchymateuse", "Peptide C bas"],
    "Mécanisme",
    "Syndrome paranéoplasique rare.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+IGF-2", "Gastrine", "Calcitonine", "Rénine")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-240-19", "240-01", "mecanismes", "Hypoglycémie", "unique", 7,
    "Quelle hormone s’élève en premier contre une hypoglycémie ?",
    ["Glucagon"],
    ["Pancréas alpha", "Glycogénolyse"],
    "Biologie",
    "Réponse perdue dans le diabète de type 1 ancien.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+Glucagon", "Cortisol", "Hormone de croissance", "Prolactine")))
C(Carte("v70-240-20", "240-05", "mecanismes", "Hypoglycémie", "unique", 7,
    "Alcool à jeun chez un diabétique : pourquoi risque-t-il une hypoglycémie ?",
    ["Blocage de la néoglucogenèse"],
    ["Foie occupé à l’oxyder", "Plusieurs heures après"],
    "Mécanisme",
    "Manger des glucides en buvant.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+Blocage de la néoglucogenèse", "Sécrétion de glucagon", "Résistance à l’insuline", "Réabsorption du glucose urinaire")))
C(Carte("v70-240-21", "240-06", "etiologies", "Hypoglycémie", "unique", 7,
    "Insulinome : quelle maladie génétique rechercher ?",
    ["NEM 1"],
    ["Hyperparathyroïdie associée", "Tumeurs hypophysaires"],
    "Étiologie",
    "Gène de la ménine.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+NEM 1", "NEM 2", "Neurofibromatose de type 2", "Syndrome de Lynch")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-240-22", "240-04", "etiologies", "Hypoglycémie", "unique", 7,
    "Coma hypoglycémique chez un non-diabétique dénutri : quelle cause toxique ?",
    ["Alcool"],
    ["Jeûne prolongé", "Néoglucogenèse bloquée"],
    "Étiologie",
    "Thiamine avant le glucose.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 240", "https://www.sfendocrino.org"), saisie=unique("+Alcool", "Cannabis", "Tabac", "Cocaïne")))
C(Carte("v70-240-23", "240-07", "sante-publique", "Hypoglycémie", "unique", 7,
    "Glucagon de secours : à qui apprendre à l’utiliser ?",
    ["L’entourage"],
    ["Patient inconscient", "Kit au réfrigérateur"],
    "Acteur",
    "École et conjoint formés.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+L’entourage", "Le patient seul", "Le pharmacien seul", "L’employeur seul")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-240-24", "240-01", "complications", "Hypoglycémie", "unique", 7,
    "Convulsion chez un nouveau-né de mère diabétique : quelle cause métabolique ?",
    ["Hyperinsulinisme"],
    ["Macrosomie", "Premières heures"],
    "Complication",
    "Glycémie capillaire et alimentation précoce.",
    ("SFE · Consensus sur l’exploration des hypoglycémies chez l’adulte non diabétique, Ann Endocrinol 2014", "https://www.sfendocrino.org"), saisie=unique("+Hyperinsulinisme", "Hyperaldostéronisme", "Hyperkaliémie", "Hypercalcémie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-240-25", "240-03", "etiologies", "Hypoglycémie", "unique", 7,
    "Insuline exogène cachée : quel dosage la révèle ?",
    ["Peptide C bas"],
    ["Insulinémie haute", "Hypoglycémie factice"],
    "Biologie",
    "Insulinome : peptide C élevé.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+Peptide C bas", "Peptide C élevé", "Glucagon bas", "HbA1c haute")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-240-26", "240-05", "medicaments", "Hypoglycémie", "unique", 7,
    "Antibiotique le plus pourvoyeur d’hypoglycémie avec un sulfamide : lequel ?",
    ["Cotrimoxazole"],
    ["Parenté chimique", "Insuffisant rénal"],
    "Antibiothérapie",
    "La clarithromycine expose aussi.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+Cotrimoxazole", "Amoxicilline", "Azithromycine", "Pristinamycine")))
C(Carte("v71-240-01", "240-07", "medicaments", "Resucrage intraveineux", "unique", 6,
    "Coma hypoglycémique de l’adulte : combien d’ampoules de G30 de 20 mL en IV ?",
    ["2 à 3 ampoules"],
    ["Puis relais par G10", "Contrôle à 15 minutes"],
    "Dose",
    "40 à 60 mL de G30 en IV lente, puis perfusion de G10 et sucres lents au réveil. Sans voie veineuse : glucagon 1 mg.",
    ("Société francophone du diabète · Référentiels et prises de position", "https://www.sfdiabete.org"), saisie=unique("+2 à 3 ampoules", "Une demi-ampoule", "10 ampoules", "20 ampoules")))
