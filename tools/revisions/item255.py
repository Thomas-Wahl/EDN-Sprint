"""Item 255 · Diabète gestationnel."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr")
COL = ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr")

LOT = Lot(items=[255], theme={255: "gyn"}, icone={255: "uterus"}, etiquette={255: "Diabète gestationnel"})
C = LOT.cartes.append

C(Carte("dgest-seuils", "255-01", "seuils", "Seuils diagnostiques du diabète gestationnel", "match", 2,
    "Associez chaque mesure de l’HGPO 75 g à son seuil.",
    ["À jeun → 0,92 g/L"],
    ["IADPSG", "Une valeur suffit"],
    "0,92 · 1,80 · 1,53",
    "Diabète gestationnel : trouble de la tolérance glucidique de sévérité variable, débutant ou découvert pendant la grossesse. Dépistage ciblé (CNGOF-SFD 2010) chez les femmes à risque : glycémie à jeun au premier trimestre (DG si ≥ 0,92 g/L, diabète de type 2 méconnu si ≥ 1,26 g/L), puis HGPO 75 g entre 24 et 28 SA si glycémie à jeun normale. Seuils IADPSG : à jeun ≥ 0,92 g/L, 1 h ≥ 1,80 g/L, 2 h ≥ 1,53 g/L ; une seule valeur suffit. Divergence : l’OMS et certaines sociétés défendent un dépistage universel ; la recommandation française reste ciblée.",
    CNGOF, saisie=appariement(("À jeun", "0,92 g/L"), ("À 1 heure", "1,80 g/L"), ("À 2 heures", "1,53 g/L"))))
C(Carte("dgest-complications", "255-02", "complications", "Complications du diabète gestationnel", "sort", 2,
    "Complication maternelle ou fœtale et néonatale ?",
    ["Macrosomie : fœtale"],
    ["Prééclampsie", "Hyperinsulinisme fœtal"],
    "Macrosomie",
    "Complications maternelles : prééclampsie et HTA gravidique, césarienne, déchirures périnéales. Complications fœtales et néonatales : macrosomie (complication principale), dystocie des épaules et lésion du plexus brachial, hypoglycémie néonatale, détresse respiratoire, hyperbilirubinémie, hypocalcémie. Les malformations ne sont pas augmentées dans le DG vrai (hyperglycémie survenant après l’organogenèse), contrairement au diabète prégestationnel ou au diabète de type 2 méconnu.",
    COL, saisie=tri("Maternelle", "Fœtale ou néonatale", a=["Prééclampsie", "Césarienne", "Déchirure périnéale"], b=["Macrosomie", "Dystocie des épaules", "Hypoglycémie néonatale"])))
C(Carte("dgest-fdr", "255-03", "etiologies", "Facteurs de risque justifiant le dépistage", "multi", 1,
    "Facteurs de risque justifiant un dépistage du diabète gestationnel ?",
    ["IMC ≥ 25 kg/m²"],
    ["35 ans", "Gros bébé"],
    "Cinq critères",
    "Dépistage recommandé (CNGOF-SFD 2010) en présence d’au moins un facteur : âge maternel ≥ 35 ans, IMC ≥ 25 kg/m², antécédent de diabète chez un apparenté au premier degré, antécédent personnel de diabète gestationnel, antécédent de macrosomie. Au cours de la grossesse : biométries fœtales supérieures au 97e percentile ou hydramnios, qui font rechercher un DG. La glycosurie n’est pas un test de dépistage.",
    CNGOF, saisie=multiple("+Âge maternel ≥ 35 ans", "+IMC ≥ 25 kg/m²", "+Diabète d’un apparenté au 1er degré", "+Antécédent de macrosomie", "Glycosurie à la bandelette", "Primiparité à 25 ans sans antécédent")))
C(Carte("dgest-insuline", "255-04", "mecanismes", "Insulinorésistance de la grossesse", "truefalse", 2,
    "Vrai ou faux sur le métabolisme glucidique pendant la grossesse ?",
    ["Insulinorésistance au 2e et 3e trimestre"],
    ["Hormones placentaires", "Insulinosécrétion"],
    "Insulinorésistance",
    "Pendant la grossesse, l’insulinosensibilité diminue physiologiquement à partir du deuxième trimestre, sous l’effet des hormones placentaires (hormone lactogène placentaire, progestérone, cortisol, hormone de croissance placentaire), pour favoriser l’apport de glucose au fœtus. La femme compense par une augmentation de l’insulinosécrétion ; le DG survient quand cette compensation est insuffisante, révélant un terrain à risque de diabète de type 2. Le glucose traverse le placenta, pas l’insuline.",
    COL, saisie=vrai_faux("V Les hormones placentaires réduisent l’insulinosensibilité", "V Le DG révèle une insulinosécrétion insuffisante | Le DG révèle une insulinosécrétion excessive", "F L’insuline maternelle traverse le placenta | L’insuline maternelle ne traverse pas le placenta", "F L’insulinosensibilité augmente au 3e trimestre")))
C(Carte("dgest-traitement", "255-05", "prises-en-charge", "Prise en charge du diabète gestationnel", "order", 2,
    "Ordonnez la prise en charge d’un diabète gestationnel.",
    ["Mesures hygiéno-diététiques d’abord"],
    ["Autosurveillance", "Insuline"],
    "Paliers",
    "Prise en charge : mesures diététiques (1 600 à 2 000 kcal/j, répartition en 3 repas et 2 à 3 collations, glucides à index glycémique bas) et activité physique régulière (30 min, 3 à 5 fois par semaine), avec autosurveillance glycémique capillaire 4 à 6 fois par jour. Objectifs : à jeun < 0,95 g/L et 2 h après le repas < 1,20 g/L. Insulinothérapie si objectifs non atteints après 7 à 10 jours. Antidiabétiques oraux non recommandés en France (metformine discutée ailleurs).",
    CNGOF, saisie=ordre("Mesures diététiques et activité physique", "Autosurveillance glycémique", "Évaluation à 7-10 jours", "Insuline si objectifs non atteints")))
C(Carte("dgest-surveillance", "255-06", "prises-en-charge", "Surveillance obstétricale", "truefalse", 3,
    "Vrai ou faux sur la surveillance obstétricale du diabète gestationnel ?",
    ["DG équilibré : surveillance d’une grossesse normale"],
    ["Biométrie", "Déclenchement"],
    "Équilibré",
    "DG bien équilibré sous régime seul : surveillance identique à une grossesse normale, accouchement à terme sans déclenchement systématique. DG sous insuline ou mal équilibré : surveillance renforcée (pression artérielle, protéinurie, échographie de croissance fœtale, liquide amniotique) et déclenchement discuté à partir de 38-39 SA. Macrosomie estimée supérieure à 4 250-4 500 g : césarienne discutée. Post-partum : arrêt de l’insuline, surveillance de la glycémie du nouveau-né.",
    COL, saisie=vrai_faux("V Un DG équilibré sous régime relève d’une surveillance standard | Un DG équilibré sous régime impose une surveillance renforcée", "V La glycémie du nouveau-né est surveillée | La glycémie du nouveau-né n’est pas surveillée", "F Une césarienne est systématique | La césarienne n’est pas systématique", "F L’insuline est poursuivie après l’accouchement | L’insuline est arrêtée après l’accouchement")))
C(Carte("dgest-long-terme", "255-07", "complications", "Risques métaboliques à long terme", "multi", 1,
    "Après un diabète gestationnel, quels risques à long terme pour la mère ?",
    ["Diabète de type 2"],
    ["Dépistage", "Post-partum"],
    "Type 2",
    "Après un DG, le risque de diabète de type 2 est multiplié par 7 environ, et le risque de récidive de DG lors d’une grossesse ultérieure est élevé (30 à 80 %). Risques cardiovasculaires et syndrome métabolique accrus. Dépistage : glycémie à jeun ou HGPO 75 g lors de la consultation postnatale (6 à 12 semaines), puis tous les 1 à 3 ans selon les facteurs de risque, à vie. Prévention : activité physique, alimentation, perte de poids, allaitement. L’enfant a un risque accru d’obésité et de diabète.",
    CNGOF, saisie=multiple("+Diabète de type 2", "+Récidive lors d’une grossesse ultérieure", "+Maladie cardiovasculaire", "Diabète de type 1 auto-immun", "Hypothyroïdie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dgest-traitement": "dg-insuline",
    "dgest-complications": "dg-macrosomie",
    "dgest-fdr": "edn-255-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dgest-w-lt", "255-07", "complications", "Risques métaboliques à long terme", "single", 6,
    "Après un diabète gestationnel : risque maternel principal à long terme ?",
    ["Diabète de type 2"],
    ["Risque × 7", "Dépistage régulier", "Post-partum"],
    "Évolution métabolique",
    "Après un diabète gestationnel : risque de diabète de type 2 multiplié par ≈ 7, récidive, syndrome métabolique, maladies cardiovasculaires. Dépistage à la visite post-natale puis tous les 1-3 ans. Risque d’obésité pour l’enfant.",
    CNGOF, saisie=unique("+Diabète de type 2", "Diabète de type 1", "Hypothyroïdie", "Cancer du sein")))
C(Carte("dgest-w-dep", "255-01", "seuils", "Diagnostic du diabète gestationnel", "single", 6,
    "HGPO 75 g entre 24 et 28 SA : seuil à 1 heure ?",
    ["≥ 1,80 g/L"],
    ["Une valeur suffit", "Charge glucidique", "IADPSG"],
    "Une heure",
    "HGPO 75 g à 24-28 SA chez les femmes à risque : diabète gestationnel si glycémie ≥ 0,92 g/L à jeun, ≥ 1,80 g/L à 1 h ou ≥ 1,53 g/L à 2 h (une seule valeur suffit). Au 1er trimestre : glycémie à jeun ≥ 0,92 g/L.",
    CNGOF, saisie=unique("+≥ 1,80 g/L", "≥ 1,40 g/L à 1 heure", "≥ 2,00 g/L", "≥ 1,26 g/L comme chez la femme non enceinte")))
C(Carte("dgest-w-fdr", "255-03", "etiologies", "Facteurs de risque du DG", "single", 6,
    "Critère justifiant le dépistage du diabète gestationnel ?",
    ["IMC ≥ 25 kg/m²"],
    ["Surpoids", "Poids", "Indice"],
    "Corpulence",
    "Facteurs de dépistage ciblé : âge ≥ 35 ans, IMC ≥ 25 kg/m², antécédent de diabète au 1er degré, antécédent de diabète gestationnel ou d’enfant macrosome.",
    CNGOF, saisie=unique("+IMC ≥ 25 kg/m²", "Âge de 25 ans", "Primiparité après 30 ans", "Antécédent de fausse couche spontanée précoce")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("dgest-h-lt1", "255-07", "seuils", "Diabète gestationnel : dépistage ultérieur", "single", 5,
    "Après un diabète gestationnel : examen de dépistage en post-partum ?",
    ["HGPO 75 g ou glycémie à jeun"],
    ["Consultation postnatale", "Type 2"],
    "Suivi",
    "Risque de diabète de type 2 multiplié par ≈ 7, et risque cardiovasculaire accru : dépistage à la consultation postnatale (glycémie à jeun ou HGPO 75 g), puis tous les 1 à 3 ans selon les facteurs de risque, et avant une nouvelle grossesse.",
    CNGOF, saisie=unique("+HGPO 75 g ou glycémie à jeun", "Insulinémie à jeun", "Peptide C stimulé", "Fructosamine")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dgest-d-dep1", "255-01", "biologie", "HGPO de grossesse", "single", 4,
    "Diabète gestationnel : HGPO de dépistage, terme ?",
    ["24-28 SA"],
    ["75 g", "Facteurs de risque"],
    "Terme",
    "Diabète gestationnel : trouble de la tolérance glucidique de sévérité variable, débutant ou découvert pendant la grossesse. Dépistage ciblé (CNGOF-SFD 2010) chez les femmes à risque : glycémie à jeun au premier trimestre (DG si ≥ 0,92 g/L, diabète de type 2 méconnu si ≥ 1,26 g/L), puis HGPO 75 g entre 24 et 28 SA (seuils 0,92 / 1,80 / 1,53 g/L). Certaines sociétés défendent un dépistage universel.",
    CNGOF, saisie=unique("+24-28 SA", "8-10 SA", "34-36 SA", "Au terme")))
C(Carte("dgest-d-dep2", "255-01", "biologie", "Glycémie du 1er trimestre", "single", 5,
    "Glycémie à jeun ≥ 1,26 g/L au premier trimestre : diagnostic ?",
    ["Diabète de type 2 méconnu"],
    ["Préexistant", "Seuil"],
    "Interprétation",
    "Au premier trimestre : GAJ ≥ 0,92 g/L = diabète gestationnel ; ≥ 1,26 g/L = diabète préexistant méconnu.",
    CNGOF, saisie=unique("+Diabète de type 2 méconnu", "Diabète gestationnel simple", "Glycémie normale", "Hypoglycémie réactionnelle")))
C(Carte("dgest-d-fdr1", "255-03", "etiologies", "Facteurs de risque du DG", "multi", 4,
    "Diabète gestationnel : facteurs justifiant le dépistage ciblé ?",
    ["Âge ≥ 35 ans, IMC ≥ 25, antécédent familial, macrosomie"],
    ["Ciblé", "CNGOF-SFD"],
    "Facteurs",
    "Dépistage recommandé en présence d’au moins un facteur : âge ≥ 35 ans, IMC ≥ 25, antécédent de diabète au 1er degré, antécédent personnel de DG ou d’enfant macrosome. Au 3e trimestre : biométries fœtales supérieures au 97e percentile ou hydramnios. La glycosurie n’est pas un test de dépistage.",
    CNGOF, saisie=multiple("+Âge ≥ 35 ans", "+IMC ≥ 25 kg/m²", "+Antécédent d’enfant macrosome", "Primiparité", "Groupe sanguin O")))
C(Carte("dgest-d-fdr2", "255-03", "biologie", "Glycosurie", "single", 5,
    "Grossesse : glycosurie à la bandelette, valeur pour dépister le DG ?",
    ["Aucun intérêt"],
    ["Seuil rénal", "Bandelette"],
    "Test",
    "La glycosurie n’est pas un test de dépistage : le seuil rénal du glucose baisse pendant la grossesse.",
    CNGOF, saisie=unique("+Aucun intérêt", "Valeur diagnostique de référence", "Remplace l’HGPO", "Remplace la glycémie à jeun")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dgest-m-pec1", "255-05", "prises-en-charge", "Diabète gestationnel : objectifs", "match", 5,
    "Diabète gestationnel : associer mesure et cible",
    ["Associer"],
    ["Autosurveillance", "Régime"],
    "Prise en charge",
    "Autosurveillance glycémique capillaire 4 à 6 fois par jour ; objectifs : à jeun < 0,95 g/L, 2 h après le repas < 1,20 g/L ; apports 1 600 à 2 000 kcal/j en 3 repas et 2-3 collations ; activité physique 30 min 3 à 5 fois par semaine ; insuline si objectifs non atteints après 7-10 jours ; antidiabétiques oraux non recommandés en France.",
    CNGOF, saisie=appariement(("Glycémie à jeun", "< 0,95 g/L"), ("Glycémie 2 h post-prandiale", "< 1,20 g/L"), ("Apport calorique", "1 600 à 2 000 kcal/j"), ("Activité physique", "3 à 5 fois par semaine"))))
C(Carte("dgest-m-pec2", "255-05", "medicaments", "Diabète gestationnel : traitement", "single", 4,
    "Diabète gestationnel non équilibré par le régime : traitement ?",
    ["Insuline"],
    ["Objectifs", "Grossesse"],
    "Traitement",
    "Insulinothérapie si objectifs non atteints après 7 à 10 jours de règles hygiéno-diététiques ; antidiabétiques oraux non recommandés en France.",
    CNGOF, saisie=unique("+Insuline", "Metformine en première ligne", "Sulfamide hypoglycémiant", "Inhibiteur de SGLT2")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("dgest-l-sur1", "255-06", "prises-en-charge", "Surveillance obstétricale du diabète gestationnel", "truefalse", 3,
    "Diabète gestationnel : macrosomie et terme, vrai ou faux ?",
    ["Évaluer"],
    ["Grossesse", "Fœtus"],
    "Surveillance",
    "Surveillance : pression artérielle, échographie de croissance fœtale et du liquide amniotique (macrosomie, hydramnios) ; si DG mal équilibré ou insuliné, déclenchement discuté à partir de 38-39 SA. Macrosomie estimée supérieure à 4 250-4 500 g : césarienne proposée. Post-partum : arrêt du traitement et dépistage du diabète de type 2.",
    CNGOF, saisie=vrai_faux("V Césarienne si poids estimé > 4 250-4 500 g | Césarienne si poids estimé > 3 000 g", "V Déclenchement discuté dès 38-39 SA | Déclenchement à 34 SA de règle", "V Dépistage du diabète après l’accouchement | Pas de suivi après l’accouchement")))
C(Carte("dgest-l-phy1", "255-04", "mecanismes", "Insulinorésistance de la grossesse", "truefalse", 3,
    "Grossesse et sensibilité à l’insuline : vrai ou faux ?",
    ["Évaluer"],
    ["Placenta", "Glucose"],
    "Physiologie",
    "Pendant la grossesse, l’insulinosensibilité diminue physiologiquement à partir du deuxième trimestre (hormones placentaires, progestérone, cortisol) pour favoriser l’apport de glucose au fœtus ; elle est compensée par un hyperinsulinisme. Le DG survient quand cette compensation est insuffisante, révélant un terrain à risque de diabète de type 2.",
    CNGOF, saisie=vrai_faux("V Baisse à partir du 2e trimestre | Baisse dès la conception", "V Compensée par un hyperinsulinisme | Compensée par une baisse d’insuline", "V Révèle un risque de diabète de type 2 | Sans risque ultérieur de diabète")))
C(Carte("dgest-l-cpl1", "255-02", "complications", "Complications du diabète gestationnel", "multiple", 3,
    "Diabète gestationnel : complications fœtales et néonatales ?",
    ["Macrosomie", "Lésion du plexus brachial", "Hypoglycémie néonatale"],
    ["Grossesse", "Nouveau-né"],
    "Complications",
    "Complications fœtales et néonatales : macrosomie, dystocie des épaules avec lésion du plexus brachial, hypoglycémie néonatale, détresse respiratoire, hyperbilirubinémie. Les malformations ne sont pas augmentées dans le DG vrai (hyperglycémie survenant après l’organogenèse), contrairement au diabète prégestationnel ou au diabète de type 2 méconnu.",
    CNGOF, saisie=multiple("+Macrosomie", "+Lésion du plexus brachial", "+Hypoglycémie néonatale", "Malformations cardiaques en excès", "Retard de croissance intra-utérin")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("dgest-q2-suiv1", "255-07", "prises-en-charge", "Après un diabète gestationnel", "truefalse", 2,
    "Suivi après un diabète gestationnel : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Suivi"],
    "Long terme",
    "Risque de diabète de type 2 et de syndrome métabolique accrus. Dépistage (glycémie à jeun ou HGPO) à la consultation postnatale (6 à 12 semaines), avant une nouvelle grossesse, puis tous les 1 à 3 ans selon les facteurs de risque. L’enfant a un risque accru d’obésité et de diabète.",
    CNGOF, saisie=vrai_faux("V Dépistage à la visite postnatale | Dépistage à 5 ans seulement", "V Risque de DT2 accru | Risque de DT2 identique", "V Enfant à risque d’obésité | Enfant protégé de l’obésité")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dgest-u2-dep1", "255-01", "seuils", "Dépistage du diabète gestationnel", "truefalse", 3,
    "Dépistage du diabète gestationnel en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "HGPO"],
    "Dépistage ciblé",
    "Diabète gestationnel : trouble de la tolérance glucidique de sévérité variable, découvert pendant la grossesse. Dépistage ciblé chez les femmes à facteurs de risque (âge ≥ 35 ans, IMC ≥ 25, antécédents) : glycémie à jeun au premier trimestre (≥ 0,92 g/L), puis HGPO 75 g entre 24 et 28 SA si glycémie à jeun normale. Certaines sociétés défendent un dépistage universel, mais la recommandation française reste ciblée.",
    CNGOF, saisie=vrai_faux("V Dépistage ciblé sur facteurs de risque | Dépistage universel recommandé en France", "V HGPO 75 g entre 24 et 28 SA | HGPO 100 g entre 32 et 36 SA", "V Glycémie à jeun ≥ 0,92 g/L au 1er trimestre | Glycémie à jeun ≥ 1,26 g/L au 1er trimestre")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dgest-x2-ttt1", "255-05", "prises-en-charge", "Diabète gestationnel : prise en charge", "truefalse", 2,
    "Diabète gestationnel : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Glucose"],
    "Traitement",
    "Diabète gestationnel : mesures hygiéno-diététiques (répartition en 3 repas et 2-3 collations, glucides à index glycémique bas, activité physique), autosurveillance glycémique capillaire 4 à 6 fois par jour ; insuline si objectifs non atteints après 7-10 jours. Antidiabétiques oraux non recommandés en France (metformine discutée ailleurs).",
    CNGOF, saisie=vrai_faux("V Autosurveillance 4 à 6 fois par jour | Autosurveillance hebdomadaire", "V Insuline si objectifs non atteints | Sulfamide hypoglycémiant si objectifs non atteints", "V Glucides à index glycémique bas | Suppression des glucides")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dgest-e3-fdr1", "255-03", "sante-publique", "Diabète gestationnel : dépistage", "unique", 2,
    "Facteur de risque de DG : dépistage au 1er trimestre ?",
    ["Glycémie à jeun"],
    ["Grossesse", "Glucose"],
    "Dépistage",
    "Diabète gestationnel : dépistage ciblé si au moins un facteur de risque (âge ≥ 35 ans, IMC ≥ 25 kg/m², diabète chez un apparenté au 1er degré, antécédent de DG ou de macrosomie) : glycémie à jeun au 1er trimestre (seuil 0,92 g/L), puis HGPO 75 g entre 24 et 28 SA ; la glycosurie n’a pas de valeur.",
    CNGOF, saisie=unique("+Glycémie à jeun", "HGPO 100 g", "HbA1c au premier trimestre", "Glycosurie à la bandelette")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-255-01", "255-07", "prises-en-charge", "Diabète gestationnel", "unique", 4,
    "Après un diabète gestationnel : jusqu’à quand surveiller la glycémie ?",
    ["Au moins 25 ans"],
    ["Risque multiplié par 7", "Rythme de 1 à 3 ans"],
    "Délai",
    "Le risque de DT2 persiste au moins 25 ans : dépistage régulier et avant toute grossesse.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Au moins 25 ans", "Jusqu’à la sortie de maternité", "Cinq ans", "Deux ans")))
C(Carte("v70-255-02", "255-07", "complications", "Diabète gestationnel", "unique", 4,
    "Diabète gestationnel : risque de récidive à la grossesse suivante ?",
    ["Environ un sur deux"],
    ["Surpoids aggravant", "Dépistage précoce"],
    "Proportion",
    "La récidive va de 30 à 80 % selon les études ; glycémie à jeun dès le début.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Environ un sur deux", "Environ un sur cent", "Environ un sur vingt", "Presque systématique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-255-03", "255-06", "seuils", "Diabète gestationnel", "unique", 6,
    "Diabète gestationnel : quel objectif de glycémie à jeun ?",
    ["< 0,95 g/L"],
    ["2 h après repas < 1,20 g/L", "Autosurveillance"],
    "Seuil",
    "4 à 6 mesures par jour.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+< 0,95 g/L", "< 0,60 g/L", "< 1,26 g/L", "< 1,40 g/L")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-255-04", "255-07", "sante-publique", "Diabète gestationnel", "unique", 6,
    "Quel mode d’alimentation du bébé réduit le risque de DT2 maternel ?",
    ["Allaitement"],
    ["Perte de poids facilitée", "Effet proportionnel à la durée"],
    "Nutrition",
    "Activité physique et poids stable sont les autres leviers.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Allaitement", "Lait infantile", "Diversification à 2 mois", "Lait végétal")))
C(Carte("v70-255-05", "255-07", "seuils", "Diabète gestationnel", "unique", 7,
    "Après un diabète gestationnel : à quel rythme redépister ?",
    ["Tous les 1 à 3 ans"],
    ["Pendant 25 ans", "Avant toute nouvelle grossesse"],
    "Délai",
    "Glycémie à jeun, HbA1c ou HGPO.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Tous les 1 à 3 ans", "Tous les mois", "Tous les 15 ans", "Jamais")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-255-06", "255-01", "complications", "Diabète gestationnel", "unique", 7,
    "Après un diabète gestationnel : quand contrôler la glycémie ?",
    ["6 à 12 semaines après"],
    ["Puis tous les 1 à 3 ans", "Avant toute grossesse"],
    "Délai",
    "Risque de diabète de type 2 multiplié par sept.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+6 à 12 semaines après", "À la ménopause", "Jamais", "Après 10 ans")))
C(Carte("v70-255-07", "255-02", "complications", "Diabète gestationnel", "unique", 7,
    "Diabète gestationnel : quelle complication maternelle hypertensive ?",
    ["Prééclampsie"],
    ["Risque accru", "Césarienne plus fréquente"],
    "Repère",
    "Surveiller la protéinurie.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+Prééclampsie", "Phéochromocytome", "HTA essentielle", "Sténose rénale")))
C(Carte("v70-255-08", "255-03", "etiologies", "Diabète gestationnel", "unique", 7,
    "Diabète gestationnel : quel syndrome gynécologique y prédispose ?",
    ["SOPK"],
    ["Insulinorésistance", "Avant la conception"],
    "Étiologie",
    "Hors liste officielle du dépistage ciblé.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+SOPK", "Endométriose", "Kallmann", "Asherman")))
C(Carte("v70-255-09", "255-06", "sante-publique", "Diabète gestationnel", "unique", 7,
    "Après un diabète gestationnel : quand refaire une HGPO ?",
    ["6 à 12 semaines"],
    ["Ou glycémie à jeun", "Puis tous les 1 à 3 ans"],
    "Délai",
    "Risque de DT2 multiplié par 7.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+6 à 12 semaines", "24 heures", "5 ans", "10 ans")))
C(Carte("v70-255-10", "255-06", "complications", "Diabète gestationnel", "unique", 7,
    "Diabète gestationnel : quelle complication mécanique de l’accouchement ?",
    ["Dystocie des épaules"],
    ["Macrosomie", "Plexus brachial"],
    "Repère",
    "Manœuvre de McRoberts.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+Dystocie des épaules", "Procidence du cordon", "Rupture de vasa praevia", "Inversion utérine")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-255-11", "255-04", "mecanismes", "Diabète gestationnel", "unique", 7,
    "Quelle hormone du placenta rend la mère insulinorésistante ?",
    ["HPL (lactogène)"],
    ["Pic au 3e trimestre", "Glucose pour le fœtus"],
    "Biologie",
    "Besoins en insuline doublés.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+HPL (lactogène)", "TSH", "Ocytocine", "Érythropoïétine")))
C(Carte("v71-255-01", "255-01", "prises-en-charge", "Dépistage après bypass", "unique", 8,
    "Femme enceinte opérée d’un bypass gastrique : par quoi remplacer l’HGPO ?",
    ["Autosurveillance glycémique"],
    ["Risque de dumping", "Entre 24 et 28 SA"],
    "Méthode",
    "Le sucre concentré provoque un dumping et des hypoglycémies. On suit les glycémies capillaires à jeun et après les repas pendant une semaine.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Autosurveillance glycémique", "Hémoglobine glyquée seule", "Glycosurie", "Insulinémie")))
C(Carte("v71-255-02", "255-02", "mecanismes", "Macrosomie", "unique", 5,
    "Diabète gestationnel : quelle hormone fœtale explique la macrosomie ?",
    ["Insuline"],
    ["Passage du glucose maternel", "Pancréas fœtal"],
    "Hormone",
    "Le glucose traverse le placenta, pas l’insuline. Le pancréas du fœtus répond par un hyperinsulinisme, qui stimule la croissance.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+Insuline", "Cortisol", "Glucagon", "Thyroxine")))
C(Carte("v71-255-03", "255-03", "biologie", "Dépistage précoce", "unique", 4,
    "Femme enceinte de 6 SA, IMC à 31 : quel dosage de dépistage ?",
    ["Glycémie à jeun"],
    ["Seuil de 0,92 g/L", "Première consultation"],
    "Dosage",
    "À partir de 0,92 g/L : diabète gestationnel ; à partir de 1,26 g/L : diabète patent.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Glycémie à jeun", "HbA1c seule", "Fructosamine", "Glycosurie")))
C(Carte("v71-255-04", "255-03", "etiologies", "Terrain hormonal", "unique", 5,
    "Spanioménorrhée, hyperandrogénie, puis grossesse : quel syndrome expose au diabète gestationnel ?",
    ["Syndrome des ovaires polykystiques"],
    ["Insulinorésistance", "Ovaires multifolliculaires"],
    "Syndrome",
    "Il justifie une vigilance glycémique dès le début de la grossesse.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Syndrome des ovaires polykystiques", "Syndrome de Turner", "Syndrome d’Asherman", "Syndrome de Sheehan")))
C(Carte("v71-255-05", "255-03", "biologie", "Sucre dans les urines", "unique", 4,
    "Que vaut la glycosurie pour dépister un diabète gestationnel ?",
    ["Aucune valeur"],
    ["Seuil rénal abaissé", "Glycémie à jeun"],
    "Valeur",
    "Le rein de la femme enceinte laisse passer du glucose à glycémie normale.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Aucune valeur", "Bonne sensibilité", "Bonne spécificité", "Valeur après 24 SA")))
C(Carte("v71-255-06", "255-01", "prises-en-charge", "Sirop mal toléré", "unique", 6,
    "HGPO mal tolérée après une chirurgie bariatrique : quelle méthode de dépistage ?",
    ["Autosurveillance glycémique"],
    ["Une semaine de mesures", "24 à 28 SA"],
    "Méthode",
    "Le sirop peut provoquer un dumping après un bypass.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Autosurveillance glycémique", "HbA1c seule", "Bandelette urinaire", "Fructosamine")))
C(Carte("v71-255-07", "255-05", "medicaments", "Régime insuffisant", "unique", 2,
    "Glycémies trop hautes après dix jours de régime : que prescrire à une femme enceinte ?",
    ["Insuline"],
    ["Ne traverse pas le placenta", "Jusqu’à l’accouchement"],
    "Traitement",
    "On l’arrête le plus souvent à la naissance.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Insuline", "Sulfamide", "Gliflozine", "Agoniste du GLP-1")))
C(Carte("v71-255-08", "255-07", "sante-publique", "Une surveillance pour la vie", "unique", 2,
    "Mère ayant eu une glycémie haute enceinte : pendant combien d’années la suivre ?",
    ["Au moins 25 ans"],
    ["Risque de diabète multiplié par sept", "Tous les trois ans"],
    "Durée",
    "Son risque de diabète de type 2 est multiplié par sept.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Au moins 25 ans", "Pendant 6 mois", "Pendant 2 ans", "Jusqu’au sevrage")))
C(Carte("v71-255-09", "255-07", "sante-publique", "Une chance sur deux", "unique", 1,
    "Récidive d’un diabète gestationnel à la grossesse suivante : quel risque ?",
    ["Environ un sur deux"],
    ["Perdre du poids entre-temps", "Dépistage au 1er trimestre"],
    "Risque",
    "Perdre du poids entre les grossesses réduit ce risque.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Environ un sur deux", "Environ un sur cent", "Environ un sur vingt", "Aucun risque")))
C(Carte("v71-255-10", "255-07", "prises-en-charge", "Un repas qui protège deux personnes", "unique", 1,
    "Prévenir un diabète après la grossesse : que conseiller pour nourrir le bébé ?",
    ["Allaitement"],
    ["Au moins trois mois", "Bénéfice pour l’enfant aussi"],
    "Mode",
    "Le bénéfice augmente avec la durée.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Allaitement", "Lait sans lactose", "Lait de chèvre", "Biberon épaissi")))
C(Carte("v71-255-11", "255-07", "sante-publique", "Un contrôle régulier", "unique", 2,
    "Glycémie postnatale normale après un diabète gestationnel : quand la refaire ensuite ?",
    ["Tous les 1 à 3 ans"],
    ["Selon le poids et les antécédents", "À jeun"],
    "Rythme",
    "On rapproche les contrôles si le risque est élevé.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+Tous les 1 à 3 ans", "Tous les 10 ans", "Tous les mois", "Une seule fois")))
C(Carte("v71-255-12", "255-07", "biologie", "Six à douze semaines après", "unique", 1,
    "Accouchée après un diabète gestationnel : quel test à la visite postnatale ?",
    ["HGPO ou glycémie à jeun"],
    ["Avant une nouvelle grossesse aussi", "Visite postnatale"],
    "Test",
    "Il est refait avant chaque nouvelle grossesse.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+HGPO ou glycémie à jeun", "HbA1c isolée à J3", "Glycosurie du soir", "Peptide C")))
C(Carte("v71-255-13", "255-02", "complications", "Une tension à surveiller", "unique", 1,
    "Diabète gestationnel mal équilibré : quelle maladie du troisième trimestre redouter chez la mère ?",
    ["Prééclampsie"],
    ["Bandelette et tension à chaque visite", "Surpoids"],
    "Complication",
    "On mesure tension et bandelette à chaque visite.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+Prééclampsie", "Pancréatite", "Lupus", "Hypotension")))
C(Carte("v71-255-14", "255-02", "mecanismes", "L’hormone qui fait grossir", "unique", 2,
    "Mère hyperglycémique, fœtus trop gros : quelle hormone fœtale est produite en excès ?",
    ["Insuline"],
    ["Le glucose traverse le placenta", "Hypoglycémie à la naissance"],
    "Hormone",
    "Elle provoque aussi l’hypoglycémie à la naissance.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+Insuline", "Glucagon", "Cortisol", "Hormone thyroïdienne")))
C(Carte("v71-255-15", "255-01", "seuils", "Le rendez-vous d’après", "unique", 7,
    "Post-partum : à quelle date vérifier que le trouble glycémique de la grossesse a disparu ?",
    ["6 à 12 semaines après"],
    ["75 g de glucose", "Puis tous les 1 à 3 ans"],
    "Moment",
    "Le risque de diabète de type 2 est multiplié par sept environ.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+6 à 12 semaines après", "6 à 12 heures après", "6 à 12 mois après", "6 à 12 ans après")))
C(Carte("v71-255-16", "255-06", "prises-en-charge", "Après la naissance", "unique", 7,
    "Diabète gestationnel : à combien de semaines du post-partum contrôler l’HGPO ?",
    ["6 à 12 semaines"],
    ["Puis tous les un à trois ans", "Risque de type 2"],
    "Délai",
    "Le dépistage se poursuit pendant au moins 25 ans.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+6 à 12 semaines", "1 à 2 semaines", "30 à 40 semaines", "50 à 60 semaines")))
C(Carte("v71-255-17", "255-06", "complications", "La tête, puis plus rien", "unique", 7,
    "Fœtus de 4,6 kg, mère diabétique : que craindre après la sortie de la tête ?",
    ["Dystocie des épaules"],
    ["Manœuvre de McRoberts", "Plexus brachial"],
    "Complication",
    "La macrosomie en est le principal facteur.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 255 Diabète gestationnel", "https://www.cngof.fr"), saisie=unique("+Dystocie des épaules", "Procidence du cordon", "Rupture du sinus de Benckiser", "Inversion utérine")))
C(Carte("v71-255-18", "255-03", "etiologies", "Des ovaires et du sucre", "unique", 7,
    "Diabète gestationnel : quel trouble hormonal connu avant la grossesse y expose ?",
    ["SOPK"],
    ["Insulinorésistance", "Dépistage dès le premier trimestre"],
    "Trouble",
    "L’IMC, l’âge et un antécédent personnel sont d’autres facteurs.",
    ("CNGOF-SFD · Le diabète gestationnel, recommandations pour la pratique clinique (2010)", "https://www.cngof.fr"), saisie=unique("+SOPK", "Endométriose", "Hypothyroïdie traitée", "Hyperplasie de l’endomètre")))
