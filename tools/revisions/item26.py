"""Item 26 · Douleur abdominale aiguë chez une femme enceinte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr")
SFR = ("SFR-CIRTACI · Imagerie et grossesse : irradiation et produits de contraste (guide du bon usage des examens d’imagerie)", "https://gbu.radiologie.fr")

LOT = Lot(items=[26], theme={26: "gyn"}, icone={26: "uterus"}, etiquette={26: "Douleur et grossesse"})
C = LOT.cartes.append

C(Carte("dage-obstetricales", "26-01", "etiologies", "Causes obstétricales graves", "match", 2,
    "Associez chaque tableau douloureux de fin de grossesse à son diagnostic.",
    ["Utérus de bois, métrorragies noirâtres → HRP"],
    ["Utérus de bois", "Barre épigastrique"],
    "Causes obstétricales",
    "Hématome rétroplacentaire : douleur brutale, permanente, en coup de poignard, utérus dur « de bois », métrorragies noirâtres peu abondantes, contexte de prééclampsie, traumatisme ou cocaïne, anomalies du rythme cardiaque fœtal, risque de CIVD et de mort fœtale. HELLP syndrome : barre épigastrique ou douleur de l’hypocondre droit, hémolyse, cytolyse, thrombopénie, souvent avec HTA ; complication : hématome sous-capsulaire du foie. Rupture utérine : utérus cicatriciel, pendant le travail, douleur brutale, anomalies du RCF, palpation du fœtus sous la peau. Stéatose hépatique aiguë gravidique : troisième trimestre, nausées, douleurs, insuffisance hépatique.",
    CNGOF, saisie=appariement(("Utérus de bois et métrorragies noirâtres", "Hématome rétroplacentaire"), ("Barre épigastrique, thrombopénie et cytolyse", "HELLP syndrome"), ("Douleur brutale sur utérus cicatriciel en travail", "Rupture utérine"), ("Nausées, ictère et insuffisance hépatique au 3e trimestre", "Stéatose hépatique aiguë gravidique"))))
C(Carte("dage-tri", "26-02", "etiologies", "Causes de douleur abdominale pendant la grossesse", "sort", 1,
    "Classez chaque cause de douleur : obstétricale ou non obstétricale ?",
    ["Menace d’accouchement prématuré → obstétricale"],
    ["Utérus", "Extragénital"],
    "Étiologies fréquentes",
    "Causes obstétricales : menace d’accouchement prématuré (contractions utérines douloureuses avec modification cervicale avant 37 SA), fausse couche, GEU (premier trimestre), HRP, chorioamniotite. Causes gynécologiques : torsion d’annexe (surtout premier trimestre, kyste), nécrobiose aseptique de fibrome (fièvre modérée, douleur localisée sur le fibrome). Causes non gynécologiques : pyélonéphrite aiguë (cause infectieuse la plus fréquente, souvent à droite), appendicite (première urgence chirurgicale non obstétricale), cholécystite, colique néphrétique, pancréatite, occlusion.",
    CNGOF, saisie=tri("Obstétricale ou gynécologique", "Non gynécologique",
        a=["Menace d’accouchement prématuré", "Nécrobiose aseptique de fibrome", "Torsion d’annexe"],
        b=["Pyélonéphrite aiguë", "Appendicite aiguë", "Cholécystite aiguë"])))
C(Carte("dage-map", "26-02", "signes", "Menace d’accouchement prématuré", "multi", 1,
    "Quels éléments définissent une menace d’accouchement prématuré ?",
    ["Contractions et modifications cervicales avant 37 SA"],
    ["Col", "Activité utérine"],
    "Étiologies fréquentes",
    "La MAP associe des contractions utérines régulières et douloureuses et des modifications cervicales (raccourcissement, ouverture au toucher vaginal, longueur du col < 25 mm à l’échographie endovaginale) entre 22 et 36 SA + 6 jours. Rechercher une cause : infection urinaire ou pyélonéphrite, chorioamniotite, rupture prématurée des membranes, hydramnios, grossesse multiple, placenta prævia, HRP. Prise en charge : tocolyse, corticothérapie anténatale avant 34 SA, sulfate de magnésium avant 32 SA si accouchement imminent, transfert en maternité adaptée.",
    CNGOF, saisie=multiple("+Contractions utérines régulières et douloureuses", "+Col raccourci à l’échographie", "+Terme entre 22 et 37 SA", "+Recherche d’une infection urinaire", "Col sans modification", "Contractions indolores irrégulières sans modification du col")))
C(Carte("dage-hrp-pec", "26-03", "prises-en-charge", "Urgence de l’hématome rétroplacentaire", "multi", 1,
    "Quelle prise en charge en urgence d’un hématome rétroplacentaire avec fœtus vivant ?",
    ["Extraction fœtale urgente, réanimation, bilan CIVD"],
    ["Césarienne", "Coagulopathie"],
    "Situations d’urgence",
    "HRP avec fœtus vivant : extraction fœtale en urgence, le plus souvent par césarienne, en parallèle de la réanimation maternelle (deux voies veineuses, remplissage, bilan de coagulation pour une CIVD, groupe-rhésus-RAI, commande de produits sanguins, transfusion de plasma frais congelé, fibrinogène, plaquettes si besoin). Si mort fœtale : réanimation maternelle et accouchement par voie basse le plus souvent. Prévention de l’allo-immunisation anti-D si rhésus négatif. Surveillance de l’hémorragie du post-partum.",
    CNGOF, saisie=multiple("+Extraction fœtale en urgence", "+Bilan de coagulation pour une CIVD", "+Commande de produits sanguins", "+Prévention anti-D si rhésus négatif", "Tocolyse pour prolonger la grossesse", "Expectative jusqu’à 37 SA")))
C(Carte("dage-pna-pec", "26-03", "prises-en-charge", "Pyélonéphrite pendant la grossesse", "truefalse", 2,
    "Pyélonéphrite aiguë chez une femme enceinte : vrai ou faux ?",
    ["Hospitalisation, C3G, échographie rénale"],
    ["Hospitalisation", "MAP"],
    "Situations d’urgence",
    "La pyélonéphrite gravidique impose une hospitalisation initiale (risque de MAP, de sepsis, de retentissement fœtal) : ECBU et hémocultures avant antibiotique, échographie rénale (dilatation des cavités, physiologique à droite, obstacle), bilan de MAP (monitoring, col), antibiothérapie probabiliste par céphalosporine de 3e génération IV puis relais adapté à l’antibiogramme pour 10 à 14 jours au total, ECBU de contrôle et ECBU mensuels jusqu’à l’accouchement. Les fluoroquinolones sont évitées pendant la grossesse.",
    CNGOF, saisie=vrai_faux("V Une hospitalisation initiale est recommandée | Un traitement ambulatoire d’emblée est recommandé", "V Une céphalosporine de 3e génération est le traitement probabiliste | L’amoxicilline est le traitement probabiliste", "V Une MAP doit être recherchée | Une MAP n’a pas à être recherchée", "F Les fluoroquinolones sont le premier choix | Les fluoroquinolones sont à éviter", "F Un ECBU de contrôle est inutile | Un ECBU de contrôle est nécessaire")))
C(Carte("dage-pec-generale", "26-04", "prises-en-charge", "Examen d’une femme enceinte douloureuse", "multi", 2,
    "Quels éléments évaluer d’emblée chez une femme enceinte de 30 SA douloureuse ?",
    ["Constantes, utérus, col, RCF, bandelette urinaire"],
    ["Monitoring", "Rhésus"],
    "Prise en charge",
    "Évaluation initiale : constantes maternelles (PA : prééclampsie, choc ; température), palpation utérine (contractions, hypertonie, douleur localisée), hauteur utérine, toucher vaginal (col, saignement) en l’absence de placenta prævia, bandelette urinaire (protéinurie, infection), enregistrement du rythme cardiaque fœtal (monitoring) à partir de 25 SA, échographie obstétricale. Selon le contexte : NFS, plaquettes, bilan hépatique, hémostase, CRP, ECBU, groupe-rhésus (prévention anti-D si saignement), corticothérapie anténatale si risque d’accouchement avant 34 SA.",
    CNGOF, saisie=multiple("+Pression artérielle", "+Rythme cardiaque fœtal", "+Bandelette urinaire", "+Palpation de l’utérus", "Scanner abdominal", "IRM pelvienne d’emblée")))
C(Carte("dage-imagerie", "26-05", "imagerie", "Imagerie pendant la grossesse", "truefalse", 2,
    "Imagerie chez la femme enceinte : vrai ou faux ?",
    ["Échographie puis IRM sans gadolinium"],
    ["Irradiation", "Gadolinium"],
    "Particularités de l’imagerie",
    "L’échographie est l’examen de première intention (sans danger). L’IRM sans injection de gadolinium est l’examen de deuxième intention (appendicite non vue à l’échographie). Le scanner reste possible si nécessaire, car un examen abdomino-pelvien délivre au fœtus une dose bien inférieure au seuil de risque malformatif (environ 100 mGy) ; l’iode est utilisable (contrôle de la TSH du nouveau-né). Le gadolinium est évité. Il ne faut jamais retarder un diagnostic grave par crainte de l’irradiation. Informer la patiente et tracer la dose.",
    SFR, saisie=vrai_faux("V L’échographie est l’examen de première intention | Le scanner est l’examen de première intention", "V L’IRM sans gadolinium est possible | L’IRM est contre-indiquée pendant la grossesse", "V Un scanner abdominal ne dépasse pas le seuil malformatif | Un scanner abdominal dépasse le seuil malformatif", "F Le scanner est contre-indiqué pendant la grossesse", "F Le gadolinium est le contraste de choix | Le gadolinium est à éviter")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dage-obstetricales": "edn-026-01-v54",
    "dage-tri": "edn-026-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dage-v-hrp", "026-03", "prises-en-charge", "Urgences abdominales de la grossesse", "single", 6,
    "Enceinte, douleur en coup de poignard, utérus de bois, métrorragies noires : conduite ?",
    ["Césarienne en urgence"],
    ["Hématome", "Placenta", "Extraction"],
    "Fœtus vivant",
    "Hématome rétroplacentaire : douleur brutale, contracture utérine permanente (utérus de bois), métrorragies noirâtres peu abondantes, HTA possible. Fœtus vivant : extraction par césarienne en urgence ; mort fœtale : accouchement par voie basse si possible, prévention et prise en charge de la CIVD.",
    CNGOF, saisie=unique("+Césarienne en urgence", "Tocolyse puis surveillance", "Échographie de contrôle à 24 h", "Corticoïdes et transfert différé")))
C(Carte("dage-v-appen", "026-02", "etiologies", "Causes non obstétricales de douleur", "single", 6,
    "Enceinte de 28 SA, fièvre, douleur du flanc droit, défense : diagnostic à évoquer ?",
    ["Appendicite aiguë"],
    ["Chirurgie", "Ascension", "Digestif"],
    "Cause non obstétricale",
    "L’appendicite est la première urgence chirurgicale non obstétricale de la grossesse ; l’appendice est refoulé vers le haut par l’utérus, donc douleur plus haute (flanc droit). Échographie puis IRM sans injection si doute. Autres causes : pyélonéphrite, cholécystite, torsion d’annexe.",
    CNGOF, saisie=unique("+Appendicite aiguë", "Menace d’accouchement prématuré", "Hématome rétroplacentaire", "Colique néphrétique droite")))
C(Carte("dage-w-urg1", "026-03", "prises-en-charge", "Situations d’urgence", "single", 6,
    "Femme enceinte douloureuse : premier examen pour le fœtus ?",
    ["Rythme cardiaque fœtal"],
    ["Monitoring", "Vitalité", "Souffrance"],
    "Vitalité fœtale",
    "Douleur abdominale aiguë de la femme enceinte : évaluer la mère (constantes, signes de choc) et le fœtus (rythme cardiaque fœtal, mouvements actifs), examen obstétrical (contractions, col, métrorragies), bandelette urinaire, biologie, échographie.",
    CNGOF, saisie=unique("+Rythme cardiaque fœtal", "Amniocentèse", "Scanner abdominal", "Radiographie de l’abdomen")))
C(Carte("dage-w-urg2", "026-03", "prises-en-charge", "Situations d’urgence", "single", 6,
    "Hématome rétroplacentaire, fœtus vivant : conduite ?",
    ["Césarienne en urgence"],
    ["Extraction", "Souffrance fœtale", "CIVD"],
    "Geste immédiat",
    "Hématome rétroplacentaire : urgence ; fœtus vivant viable : césarienne en urgence ; fœtus mort : accouchement voie basse le plus souvent ; réanimation maternelle (remplissage, transfusion, correction de la CIVD).",
    CNGOF, saisie=unique("+Césarienne en urgence", "Tocolyse", "Surveillance à domicile", "Déclenchement différé à 48 h")))
C(Carte("dage-w-etio", "026-02", "etiologies", "Étiologies", "single", 6,
    "Contractions utérines régulières douloureuses à 30 SA avec modification du col : diagnostic ?",
    ["Menace d’accouchement prématuré"],
    ["Col", "Tocolyse", "Corticoïdes"],
    "Cause obstétricale",
    "Causes obstétricales : menace d’accouchement prématuré (contractions et modification cervicale avant 37 SA), hématome rétroplacentaire, rupture utérine, HELLP. Non obstétricales : pyélonéphrite, appendicite, cholécystite, torsion d’annexe, colique néphrétique.",
    CNGOF, saisie=unique("+Menace d’accouchement prématuré", "Contractions de Braxton-Hicks", "Pyélonéphrite", "Appendicite aiguë de la grossesse")))
C(Carte("dage-w-hellp", "026-01", "etiologies", "Étiologies", "single", 6,
    "Enceinte, barre épigastrique, HTA, thrombopénie, cytolyse : diagnostic ?",
    ["HELLP syndrome"],
    ["Hémolyse", "Foie", "Pré-éclampsie"],
    "Cause obstétricale",
    "HELLP syndrome : hémolyse, cytolyse hépatique, thrombopénie, souvent associé à une pré-éclampsie ; douleur épigastrique en barre ; risques : hématome sous-capsulaire du foie, CIVD, éclampsie ; extraction fœtale souvent indiquée.",
    CNGOF, saisie=unique("+HELLP syndrome", "Cholécystite", "Ulcère gastrique", "Stéatose hépatique aiguë gravidique")))
C(Carte("dage-w-img", "026-05", "imagerie", "Imagerie chez la femme enceinte", "single", 6,
    "Femme enceinte, suspicion d’appendicite, échographie non concluante : examen suivant ?",
    ["IRM sans gadolinium"],
    ["Non irradiant", "Grossesse", "Abdomen"],
    "Imagerie adaptée",
    "Imagerie chez la femme enceinte : échographie en première intention, IRM sans gadolinium en seconde intention ; le scanner reste possible si nécessaire (dose fœtale faible pour un scanner abdominal, information de la patiente). Le gadolinium est évité.",
    SFR, saisie=unique("+IRM sans gadolinium", "Scintigraphie", "Radiographie de l’abdomen", "Abstention d’imagerie jusqu’au terme")))
C(Carte("dage-w-pec", "026-04", "prises-en-charge", "Prise en charge", "single", 6,
    "Menace d’accouchement prématuré à 30 SA : traitement pour la maturation pulmonaire ?",
    ["Corticothérapie anténatale"],
    ["Bétaméthasone", "Poumons", "48 heures"],
    "Prévention néonatale",
    "MAP : hospitalisation, tocolyse (inhibiteurs calciques, atosiban) pendant 48 h, corticothérapie anténatale (bétaméthasone) avant 34 SA, sulfate de magnésium avant 32 SA (neuroprotection), recherche d’une cause (infection urinaire, chorioamniotite).",
    CNGOF, saisie=unique("+Corticothérapie anténatale", "Antibiotique au long cours", "Progestérone vaginale", "Repos strict sans traitement")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("dage-x-hrp1", "026-03", "signes", "Hématome rétroplacentaire", "multi", 5,
    "Hématome rétroplacentaire : signes cliniques typiques ?",
    ["Douleur brutale en coup de poignard", "Contracture utérine permanente", "Métrorragies noirâtres peu abondantes", "Hypertension artérielle"],
    ["Utérus de bois", "Sang", "Prééclampsie"],
    "Tableau",
    "Hématome rétroplacentaire : douleur abdominale brutale en coup de poignard, contracture utérine permanente (utérus de bois), métrorragies noirâtres peu abondantes, souvent HTA ou prééclampsie, anomalies du rythme cardiaque fœtal, risque de CIVD.",
    CNGOF, saisie=multiple("+Douleur brutale en coup de poignard", "+Contracture utérine permanente", "+Métrorragies noirâtres peu abondantes", "+Hypertension artérielle", "Utérus souple indolore", "Saignement rouge abondant indolore")))
C(Carte("dage-x-hrp2", "026-03", "prises-en-charge", "Hématome rétroplacentaire", "sort", 5,
    "HRP : range chaque mesure selon l’état fœtal.",
    ["Césarienne en urgence"],
    ["Vie", "Décès"],
    "Mode d’accouchement",
    "HRP avec fœtus vivant : césarienne en urgence. Fœtus mort : accouchement par voie basse si possible, en parallèle de la réanimation maternelle (deux voies veineuses, transfusion de plasma frais congelé, plaquettes si besoin, correction de la CIVD), puis surveillance de l’hémorragie du post-partum.",
    CNGOF, saisie=tri("Fœtus vivant", "Fœtus mort", a=("Césarienne en urgence", "Extraction sans attendre le travail"), b=("Voie basse si possible", "Déclenchement après réanimation"))))
C(Carte("dage-x-hrp3", "026-03", "prises-en-charge", "Hématome rétroplacentaire", "truefalse", 5,
    "Réanimation maternelle d’un HRP : vrai ou faux ?",
    ["Vrai"],
    ["Coagulation", "Abords", "Délivrance"],
    "Mesures",
    "Réanimation de l’HRP : deux voies veineuses, bilan de coagulation, transfusion de CGR, de plasma frais congelé et de plaquettes si besoin, surveillance rapprochée de l’hémorragie du post-partum (risque majoré par la CIVD).",
    CNGOF, saisie=vrai_faux("V Deux voies veineuses sont posées | Une voie veineuse unique suffit",
                         "V Le risque d’hémorragie du post-partum est majoré | Le risque d’hémorragie du post-partum est réduit",
                         "V Du plasma frais congelé corrige la CIVD | Les anticoagulants corrigent la CIVD")))
C(Carte("dage-x-pna1", "026-03", "prises-en-charge", "Pyélonéphrite de la grossesse", "order", 5,
    "Pyélonéphrite aiguë gravidique : ordonne la prise en charge.",
    ["ECBU et hémocultures"],
    ["Prélèvements", "C3G", "Relais"],
    "Séquence",
    "PNA gravidique : hospitalisation, ECBU et hémocultures avant antibiotique, C3G IV, échographie rénale, relais adapté à l’antibiogramme pour 10 à 14 jours au total, puis ECBU mensuels jusqu’à l’accouchement. Les fluoroquinolones sont évitées pendant la grossesse.",
    CNGOF, saisie=ordre("ECBU et hémocultures", "Céphalosporine de 3e génération IV", "Relais oral selon l’antibiogramme", "ECBU mensuels")))
C(Carte("dage-x-pna2", "026-03", "imagerie", "Pyélonéphrite de la grossesse", "single", 5,
    "Échographie rénale de grossesse : dilatation pyélocalicielle modérée à droite. Interprétation ?",
    ["Peut être physiologique"],
    ["Utérus", "Compression", "Côté"],
    "Piège",
    "Pendant la grossesse, une dilatation modérée des cavités pyélocalicielles, surtout à droite, est fréquente et physiologique (compression urétérale par l’utérus, effet de la progestérone) ; à interpréter avec la clinique.",
    SFR, saisie=unique("+Peut être physiologique", "Impose une néphrostomie", "Signe un calcul obstructif", "Contre-indique la poursuite de la grossesse")))
C(Carte("dage-x-pna3", "026-03", "medicaments", "Pyélonéphrite de la grossesse", "single", 5,
    "Grossesse : famille d’antibiotiques évitée dans la pyélonéphrite ?",
    ["Fluoroquinolones"],
    ["Cartilage", "Fœtus", "Tendons"],
    "Contre-indication",
    "Pendant la grossesse, les fluoroquinolones sont évitées (toxicité cartilagineuse) : PNA traitée par C3G IV puis relais adapté (amoxicilline, céfixime selon antibiogramme) pour 10 à 14 jours au total.",
    CNGOF, saisie=unique("+Fluoroquinolones", "Céphalosporines", "Pénicillines", "Aminosides en dose unique")))
C(Carte("dage-x-map1", "026-02", "seuils", "Menace d’accouchement prématuré", "single", 5,
    "MAP : longueur cervicale échographique évocatrice ?",
    ["< 25 mm"],
    ["Endovaginale", "Col", "Seuil"],
    "Seuil",
    "MAP : contractions utérines régulières avec modifications cervicales avant 37 SA (36 SA + 6 jours) ; à l’échographie endovaginale, une longueur du col < 25 mm est évocatrice. Grossesse multiple, infection et rupture des membranes sont des facteurs favorisants.",
    CNGOF, saisie=unique("+< 25 mm", "< 45 mm", "< 5 mm", "> 35 mm")))
C(Carte("dage-x-map2", "026-02", "prises-en-charge", "Menace d’accouchement prématuré", "match", 5,
    "MAP : associe chaque mesure à sa limite de terme.",
    ["Corticothérapie : avant 34 SA"],
    ["Poumons", "Neuroprotection", "Prématurité"],
    "Seuils de terme",
    "MAP : corticothérapie anténatale avant 34 SA (maturation pulmonaire), sulfate de magnésium avant 32 SA si accouchement imminent (neuroprotection), tocolyse, transfert en maternité adaptée au terme. La prématurité se définit par une naissance avant 37 SA.",
    CNGOF, saisie=appariement(("Corticothérapie anténatale", "Avant 34 SA"), ("Sulfate de magnésium", "Avant 32 SA"), ("Définition de la prématurité", "Avant 37 SA"))))
C(Carte("dage-x-app1", "026-02", "etiologies", "Appendicite de la grossesse", "truefalse", 5,
    "Suspicion d’appendicite chez une femme enceinte : vrai ou faux ?",
    ["Vrai"],
    ["Utérus", "Imagerie", "Fréquence"],
    "Particularités",
    "L’appendicite est la première urgence chirurgicale non obstétricale de la grossesse ; l’appendice est refoulé vers le haut par l’utérus (douleur plus haute, au flanc droit), fièvre modérée ; échographie puis IRM sans injection si doute.",
    CNGOF, saisie=vrai_faux("V C’est la première urgence chirurgicale non obstétricale | C’est une urgence rarissime pendant la grossesse",
                         "V La douleur peut siéger au flanc droit | La douleur siège à gauche au troisième trimestre",
                         "V Une IRM sans injection se discute si doute | Un scanner injecté est réalisé en première intention")))
C(Carte("dage-x-et1", "026-02", "etiologies", "Douleur abdominale de la femme enceinte", "match", 5,
    "Associe chaque terme de grossesse à une cause de douleur typique.",
    ["Premier trimestre : fausse couche"],
    ["Terme", "Obstétrical", "Infection"],
    "Causes selon le terme",
    "Douleur abdominale de la femme enceinte : premier trimestre = GEU, fausse couche ; deuxième et troisième trimestres = MAP, HRP, rupture prématurée des membranes ; à tout terme : PNA (cause infectieuse la plus fréquente), appendicite, colique néphrétique.",
    CNGOF, saisie=appariement(("6 SA, métrorragies", "Fausse couche"), ("30 SA, contractions et col modifié", "Menace d’accouchement prématuré"), ("Tout terme, fièvre et lombalgie", "Pyélonéphrite aiguë"))))

# --- couverture 2026-12 (vague 9) ---
C(Carte("dage-g-pec1", "026-04", "imagerie", "Grossesse : douleur droite", "single", 6,
    "Enceinte de 24 SA, douleur fébrile de la fosse iliaque droite, échographie non concluante : examen ?",
    ["IRM abdominale sans injection"],
    ["Irradiation", "Appendice"],
    "Imagerie",
    "Douleur abdominale aiguë pendant la grossesse : échographie en première intention ; si elle n’est pas concluante (appendicite suspectée), IRM sans gadolinium ; le scanner reste possible si indispensable.",
    SFR, saisie=unique("+IRM abdominale sans injection", "Scanner injecté en première intention", "Radiographie de l’abdomen sans préparation", "Cœlioscopie diagnostique d’emblée")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("dage-f-hel1", "026-01", "complications", "HELLP : hématome hépatique", "single", 6,
    "HELLP syndrome, douleur de l’hypocondre droit intense puis choc : complication ?",
    ["Hématome sous-capsulaire du foie"],
    ["Rupture", "Capsule de Glisson"],
    "Complication",
    "Douleur abdominale aiguë de la femme enceinte : HRP (utérus de bois, métrorragies noirâtres, anomalies du RCF), HELLP syndrome (barre épigastrique, douleur de l’hypocondre droit, hémolyse, cytolyse, thrombopénie) compliqué d’hématome sous-capsulaire du foie, rupture utérine, appendicite, pyélonéphrite.",
    CNGOF, saisie=unique("+Hématome sous-capsulaire du foie", "Cholécystite", "Pancréatite", "Rupture splénique")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dage-r-im1", "026-05", "imagerie", "Imagerie chez la femme enceinte", "truefalse", 5,
    "Imagerie pendant la grossesse : vrai ou faux ?",
    ["Évaluer"],
    ["Irradiation", "Fœtus"],
    "Particularités",
    "Ne pas retarder un diagnostic grave par crainte de l’irradiation ; dose fœtale faible pour un scanner abdominal, bien inférieure au seuil de risque malformatif ; l’iode est utilisable (contrôle de la TSH du nouveau-né) ; gadolinium à éviter sauf nécessité ; échographie et IRM sans injection privilégiées.",
    SFR, saisie=vrai_faux("V Produit de contraste iodé utilisable | Produit de contraste iodé contre-indiqué", "V Contrôle de la TSH du nouveau-né après iode | Contrôle de la glycémie du nouveau-né après iode", "V Gadolinium à éviter sauf nécessité | Gadolinium recommandé en routine", "V Scanner abdominal : dose fœtale sous le seuil malformatif | Scanner abdominal : dose fœtale au-dessus du seuil malformatif")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("dage-n2-dou1", "026-04", "imagerie", "Imagerie de la femme enceinte", "truefalse", 3,
    "Douleur abdominale aiguë pendant la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Abdomen"],
    "Imagerie",
    "Échographie en première intention, IRM sans gadolinium ensuite ; le scanner reste possible si indispensable ; prévention anti-D si saignement chez une femme Rh négatif ; sulfate de magnésium avant 32 SA si accouchement imminent.",
    SFR, saisie=vrai_faux("V Échographie en première intention | Scanner en première intention", "V Scanner possible si indispensable | Scanner contre-indiqué pendant la grossesse", "V Anti-D si saignement et Rh négatif | Anti-D inutile si saignement")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("dage-s2-ddo1", "026-01", "etiologies", "Douleur abdominale aiguë de la femme enceinte", "match", 3,
    "Associer le tableau obstétrical à la cause de douleur.",
    ["Appariement"],
    ["Grossesse", "Urgence"],
    "Étiologies",
    "Douleur abdominale aiguë de la femme enceinte : hématome rétroplacentaire (douleur en coup de poignard, utérus de bois, métrorragies noirâtres, contexte de prééclampsie, anomalies du rythme cardiaque fœtal, extraction fœtale souvent indiquée), HELLP syndrome (douleur de l’hypocondre droit, hémolyse, cytolyse, thrombopénie), rupture utérine (utérus cicatriciel, pendant le travail).",
    CNGOF, saisie=appariement(("Utérus de bois et métrorragies noires", "Hématome rétroplacentaire"), ("Hypocondre droit et plaquettes basses", "HELLP syndrome"), ("Cicatrice de césarienne en travail", "Rupture utérine"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dage-b3-app1", "026-02", "signes", "Appendicite de la femme enceinte", "unique", 2,
    "Appendicite au 3e trimestre : siège habituel de la douleur ?",
    ["Flanc droit, plus haut"],
    ["Grossesse", "Défense"],
    "Siège",
    "Douleur abdominale de la femme enceinte : causes obstétricales (MAP, HRP, prééclampsie) ou non (pyélonéphrite, cause infectieuse la plus fréquente ; appendicite : l’appendice est refoulé vers le haut par l’utérus, douleur du flanc droit ; cholécystite). MAP : contractions avec modification du col (ouverture au toucher vaginal, col < 25 mm) ; transfert en maternité adaptée au terme.",
    CNGOF, saisie=unique("+Flanc droit, plus haut", "Fosse iliaque gauche", "Région sus-pubienne", "Région lombaire gauche")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dage-c3-mag1", "026-04", "medicaments", "Sulfate de magnésium", "unique", 2,
    "Accouchement imminent à 29 SA : intérêt du sulfate de magnésium ?",
    ["Neuroprotection fœtale"],
    ["Prématurité", "Grossesse"],
    "Fœtus",
    "Douleur abdominale aiguë de la femme enceinte : évaluation initiale (constantes, hauteur utérine, monitoring, toucher vaginal, douleur localisée) ; MAP : corticothérapie anténatale et sulfate de magnésium avant 32 SA si accouchement imminent (neuroprotection fœtale) ; imagerie : échographie puis IRM sans gadolinium ensuite si doute (appendicite).",
    CNGOF, saisie=unique("+Neuroprotection fœtale", "Maturation pulmonaire", "Tocolyse principale", "Prévention de l’hémorragie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dage-d3-hrp1", "026-01", "maladies", "Hématome rétroplacentaire", "multiple", 2,
    "Hématome rétroplacentaire : signes ?",
    ["Douleur en coup de poignard", "Utérus de bois", "Anomalies du rythme cardiaque fœtal"],
    ["Placenta", "Grossesse"],
    "Signes",
    "Douleur abdominale aiguë de la femme enceinte : hématome rétroplacentaire (douleur en coup de poignard, utérus de bois, métrorragies noirâtres peu abondantes, contexte de prééclampsie, anomalies du rythme cardiaque fœtal, risque de CIVD : extraction fœtale souvent indiquée), rupture utérine, HELLP, causes non obstétricales (appendicite, pyélonéphrite).",
    CNGOF, saisie=multiple("+Douleur en coup de poignard", "+Utérus de bois", "+Anomalies du rythme cardiaque fœtal", "Contractions indolores espacées", "Utérus souple indolore")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dage-g3-dif1", "026-02", "etiologies", "Douleur abdominale de la grossesse : HRP", "unique", 3,
    "Grossesse au 3e trimestre : douleur brutale, utérus de bois, métrorragies noirâtres ?",
    ["Hématome rétroplacentaire"],
    ["Grossesse", "Urgence"],
    "Diagnostic",
    "Hématome rétroplacentaire : douleur abdominale brutale en coup de poignard, utérus dur « de bois » contracturé, métrorragies noirâtres peu abondantes, anomalies du RCF ; terrain : prééclampsie, traumatisme, cocaïne ; urgence obstétricale (extraction fœtale, CIVD).",
    CNGOF, saisie=unique("+Hématome rétroplacentaire", "Placenta prævia hémorragique", "Contractions de Braxton-Hicks", "Pyélonéphrite gravidique")))
C(Carte("dage-g3-pec1", "026-04", "imagerie", "Grossesse : imagerie de la douleur abdominale", "truefalse", 2,
    "Imagerie d’une douleur abdominale pendant la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Imagerie"],
    "Imagerie",
    "Douleur abdominale aiguë pendant la grossesse : échographie en première intention ; IRM sans gadolinium si doute (appendicite) ; scanner possible si nécessaire au diagnostic urgent (irradiation fœtale modérée, ne doit pas retarder une prise en charge vitale) ; gadolinium évité.",
    SFR, saisie=vrai_faux("V Échographie en première intention | Scanner en première intention", "V IRM sans gadolinium possible | IRM contre-indiquée pendant la grossesse", "F Scanner interdit même en urgence vitale | Scanner possible si urgence vitale")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("dage-l3-dou1", "026-02", "etiologies", "Douleur abdominale et grossesse", "match", 2,
    "Associer chaque situation de la femme enceinte à son diagnostic ou traitement",
    ["Appariement"],
    ["Grossesse", "Ventre"],
    "Étiologies",
    "Douleur abdominale de la femme enceinte : douleur brutale en coup de poignard avec contracture utérine : hématome rétroplacentaire ; contractions utérines douloureuses avec modification cervicale avant 37 SA : menace d’accouchement prématuré (infection et rupture des membranes favorisantes) : transfert en maternité adaptée au terme, sulfate de magnésium avant 32 SA si accouchement imminent ; pyélonéphrite : cause infectieuse la plus fréquente.",
    CNGOF, saisie=appariement(("Douleur en coup de poignard", "Hématome rétroplacentaire"), ("Contractions et col modifié avant 37 SA", "Menace d’accouchement prématuré"), ("Accouchement imminent avant 32 SA", "Sulfate de magnésium"), ("Pyélonéphrite", "Cause infectieuse fréquente"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("dage-m3-pec1", "026-04", "prises-en-charge", "Douleur abdominale de la femme enceinte : prise en charge", "truefalse", 2,
    "Douleur abdominale aiguë de la femme enceinte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Imagerie"],
    "Prise en charge",
    "Évaluation initiale maternelle et fœtale ; échographie en première intention, IRM possible ; le scanner est possible si nécessaire au diagnostic urgent (irradiation fœtale modérée) et ne doit pas retarder une prise en charge vitale ; MAP : corticothérapie anténatale si risque d’accouchement avant 34 SA, sulfate de magnésium avant 32 SA si accouchement imminent ; transfert en maternité adaptée.",
    CNGOF, saisie=vrai_faux("V Corticothérapie anténatale avant 34 SA | Corticothérapie anténatale après 37 SA", "V Scanner possible si urgent | Scanner proscrit pendant la grossesse", "F Sulfate de magnésium avant 37 SA | Sulfate de magnésium avant 32 SA")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("dage-p3-vit1", "026-04", "prises-en-charge", "Douleur abdominale de la femme enceinte : priorité", "unique", 2,
    "Femme enceinte, douleur abdominale aiguë et choc : quelle priorité ?",
    ["Réanimation maternelle d’abord"],
    ["Gestation", "Urgence"],
    "Priorité",
    "Douleur abdominale aiguë de la femme enceinte : évaluation initiale maternelle (constantes, hémodynamique) puis fœtale (hauteur utérine, enregistrement du rythme cardiaque fœtal) ; la grossesse ne doit pas retarder une prise en charge vitale ni une imagerie nécessaire (irradiation fœtale modérée) ; transfert en maternité adaptée.",
    CNGOF, saisie=unique("+Réanimation maternelle d’abord", "Échographie obstétricale avant tout geste", "IRM abdominale avant toute décision", "Enregistrement du rythme cardiaque fœtal d’abord")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("dage-q3-sca1", "026-04", "imagerie", "Grossesse : scanner indispensable", "unique", 2,
    "Femme enceinte, scanner abdominal indispensable au diagnostic : attitude ?",
    ["Le réaliser"],
    ["Gestation", "Imagerie"],
    "Imagerie",
    "Douleur abdominale aiguë de la femme enceinte : la grossesse ne doit pas retarder une prise en charge vitale ni une imagerie nécessaire ; échographie puis IRM sans injection en première intention, mais un scanner indispensable doit être réalisé (irradiation fœtale modérée, en dessous des seuils à risque) ; évaluation initiale maternelle puis fœtale, transfert en maternité adaptée.",
    SFR, saisie=unique("+Le réaliser", "Le récuser par principe", "Attendre 37 SA", "Demander l’accord du juge")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("dage-r3-pna1", "026-03", "medicaments", "Pyélonéphrite gravidique : durée", "unique", 2,
    "Pyélonéphrite aiguë gravidique : durée totale d’antibiothérapie ?",
    ["10 à 14 jours"],
    ["Grossesse", "Rein"],
    "Durée",
    "Pyélonéphrite aiguë gravidique : hospitalisation, ECBU, échographie rénale (une dilatation modérée des cavités pyélocalicielles est physiologique), céphalosporine de 3e génération IV puis relais adapté à l’antibiogramme pour 10 à 14 jours au total, ECBU de contrôle mensuel ; douleur abdominale aiguë de la femme enceinte : penser aussi à l’HRP, avec extraction fœtale en parallèle de la réanimation maternelle.",
    CNGOF, saisie=unique("+10 à 14 jours", "3 jours", "21 jours", "6 semaines au minimum")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-026-01", "026-03", "signes", "Douleur abdominale et grossesse", "unique", 5,
    "Appendicite au 3e trimestre : comment se déplace la douleur ?",
    ["Vers le haut"],
    ["Appendice refoulé", "Utérus gravide"],
    "Sémiologie",
    "L’utérus refoule le cæcum : la douleur appendiculaire est plus haute, plus latérale et la défense est moins nette.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Vers le haut", "Vers le pubis", "Vers la gauche", "Vers la fosse lombaire gauche")))
C(Carte("v70-026-02", "026-05", "imagerie", "Imagerie et grossesse", "unique", 4,
    "Femme enceinte, suspicion d’embolie pulmonaire : l’angioscanner est-il possible ?",
    ["Oui, si nécessaire"],
    ["Dose fœtale très faible", "Urgence vitale"],
    "Principe",
    "L’angioscanner thoracique délivre moins de 1 mGy au fœtus ; il ne doit pas être refusé quand il est indiqué.",
    ("SFR-CIRTACI · Imagerie et grossesse : irradiation et produits de contraste (guide du bon usage des examens d’imagerie)", "https://gbu.radiologie.fr"), saisie=unique("+Oui, si nécessaire", "Non, jamais", "Oui, après 30 SA seulement", "Non, sauf sans injection")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-026-03", "026-02", "maladies", "Douleur de grossesse", "unique", 6,
    "Fibrome connu, 20 SA, douleur focalisée et fébricule : quel diagnostic ?",
    ["Nécrobiose aseptique"],
    ["Masse douloureuse à la palpation", "Aucun saignement"],
    "Repère",
    "Le myome grossit, s’ischémie et devient douloureux ; antalgiques et repos.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Nécrobiose aseptique", "Hématome rétroplacentaire", "Torsion d’annexe", "Placenta accreta")))
C(Carte("v70-026-04", "026-03", "prises-en-charge", "Urgence obstétricale", "unique", 4,
    "Femme enceinte de 32 SA en malaise couchée sur le dos : quelle position ?",
    ["Décubitus latéral gauche"],
    ["Utérus volumineux", "Veine cave"],
    "Geste",
    "L’utérus comprime la veine cave sur le dos : la mettre à gauche rétablit le retour veineux.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Décubitus latéral gauche", "Décubitus ventral", "Assise penchée en avant", "Trendelenburg sur le dos")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-026-05", "026-02", "maladies", "Douleur et grossesse", "unique", 6,
    "Enceinte de 35 SA, barre épigastrique et céphalées : que craindre ?",
    ["Pré-éclampsie sévère"],
    ["Tension à mesurer", "Transaminases et plaquettes"],
    "Diagnostic",
    "Le HELLP peut se révéler par cette seule douleur.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Pré-éclampsie sévère", "Lithiase urinaire", "Colique hépatique", "Pancréatite")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-026-06", "026-05", "sante-publique", "Imagerie de la grossesse", "unique", 7,
    "Radiographie faite avant de savoir la grossesse : que dire à la femme ?",
    ["Risque négligeable à cette dose"],
    ["Moins de 100 mGy", "Information à tracer"],
    "Santé publique",
    "Au-dessous de ce seuil, aucune malformation attribuable n’est démontrée.",
    ("SFR-CIRTACI · Imagerie et grossesse : irradiation et produits de contraste (guide du bon usage des examens d’imagerie)", "https://gbu.radiologie.fr"), saisie=unique("+Risque négligeable à cette dose", "Interruption conseillée", "Amniocentèse systématique", "Malformation probable")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-026-07", "026-02", "maladies", "Grossesse et douleur", "unique", 7,
    "Fin de grossesse, douleur sous-costale droite irradiant à l’épaule, HTA : quel diagnostic hépatique ?",
    ["Hématome sous-capsulaire"],
    ["HELLP", "Rupture possible"],
    "Diagnostic",
    "Échographie hépatique et surveillance en réanimation.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Hématome sous-capsulaire", "Hépatite A", "Kyste biliaire", "Cirrhose")))
C(Carte("v70-026-08", "026-03", "prises-en-charge", "Grossesse et douleur", "unique", 7,
    "Traumatisme abdominal bénin au 3e trimestre : combien d’heures surveiller le rythme fœtal ?",
    ["Au moins 4 heures"],
    ["Décollement placentaire retardé", "Kleihauer si Rhésus négatif"],
    "Durée",
    "24 heures si contractions, métrorragies ou choc violent.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Au moins 4 heures", "10 minutes", "72 heures", "7 jours")))
C(Carte("v70-026-09", "026-03", "medicaments", "Grossesse et douleur", "unique", 6,
    "Colique néphrétique de la femme enceinte : quel antalgique est interdit après 24 SA ?",
    ["AINS"],
    ["Canal artériel", "Rein fœtal"],
    "Traitement",
    "Dérivation par sonde JJ si échec ou infection.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+AINS", "Paracétamol", "Phloroglucinol", "Morphine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-026-10", "026-01", "etiologies", "Douleur de grossesse", "unique", 7,
    "Fibrome utérin douloureux et fébrile au deuxième trimestre : quel mécanisme ?",
    ["Nécrobiose aseptique"],
    ["Croissance rapide", "Repos, antalgiques"],
    "Étiologie",
    "Échographie en cocarde.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Nécrobiose aseptique", "Surinfection à streptocoque", "Cancérisation", "Torsion d’annexe")))
C(Carte("v70-026-11", "026-01", "maladies", "Douleur de grossesse", "unique", 7,
    "Femme enceinte : quelle dilatation d’organe est physiologique ?",
    ["Voies urinaires droites"],
    ["Compression utérine", "Progestérone"],
    "Mécanisme",
    "Colique et pyélonéphrite plus fréquentes.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Voies urinaires droites", "Cholédoque", "Anses grêles", "Veine porte")))
C(Carte("v70-026-12", "026-02", "etiologies", "Douleur et grossesse", "unique", 7,
    "Grossesse : de quel côté siège surtout la colique néphrétique ?",
    ["Droit"],
    ["Dextrorotation utérine", "Dilatation physiologique"],
    "Anatomie",
    "Échographie en premier.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Droit", "Gauche", "Alterné", "Médian")))
C(Carte("v70-026-13", "026-02", "etiologies", "Douleur et grossesse", "unique", 7,
    "Rupture utérine : quel antécédent est presque toujours présent ?",
    ["Utérus cicatriciel"],
    ["Césarienne, myomectomie", "Travail"],
    "Étiologie",
    "Douleur brutale, bradycardie fœtale.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Utérus cicatriciel", "Fausse couche", "Dysménorrhée", "Infection urinaire")))
C(Carte("v71-026-01", "026-03", "prises-en-charge", "Malaise couchée", "unique", 3,
    "Femme enceinte pâle quand elle est sur le dos : comment la tourner ?",
    ["Sur le côté gauche"],
    ["Veine cave comprimée", "Troisième trimestre"],
    "Position",
    "Même règle pour le transport et le massage cardiaque : utérus récliné.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Sur le côté gauche", "Sur le ventre", "Tête en bas", "Assise penchée en avant")))
C(Carte("v71-026-02", "026-03", "signes", "Appendice déplacé", "unique", 5,
    "Pourquoi l’appendicite du troisième trimestre trompe-t-elle ?",
    ["Vers le flanc droit"],
    ["Utérus qui repousse", "Défense atténuée"],
    "Direction",
    "Le retard au diagnostic multiplie les pertes fœtales.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Vers le flanc droit", "Vers le pubis", "Vers la gauche", "Vers l’épaule")))
C(Carte("v71-026-03", "026-03", "medicaments", "Antibiotique du rein enceinte", "unique", 4,
    "Quels antibiotiques n’a-t-on pas en première ligne chez la femme enceinte fébrile ?",
    ["Fluoroquinolones"],
    ["Ceftriaxone d’abord", "Cartilage"],
    "Famille",
    "Les aminosides restent possibles en cure très courte si la situation est grave.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Fluoroquinolones", "Céphalosporines", "Pénicillines", "Carbapénèmes")))
C(Carte("v71-026-04", "026-03", "medicaments", "Durée du traitement", "unique", 5,
    "Combien de jours traite-t-on une pyélonéphrite de la grossesse ?",
    ["10 à 14"],
    ["Relais oral", "ECBU mensuel ensuite"],
    "Jours",
    "Contrôle de l’ECBU après traitement, puis chaque mois.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+10 à 14", "1 à 3", "5 à 6", "28 à 30")))
C(Carte("v71-026-05", "026-03", "imagerie", "Cavités dilatées", "unique", 5,
    "Rein droit un peu dilaté chez une femme enceinte sans douleur : que conclure ?",
    ["Dilatation physiologique"],
    ["Progestérone, utérus", "Droite surtout"],
    "Conclusion",
    "Avec fièvre ou douleur, il faut écarter un obstacle.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Dilatation physiologique", "Calcul enclavé", "Tumeur", "Reflux grave")))
C(Carte("v71-026-06", "026-03", "imagerie", "Monitoring", "unique", 3,
    "Que surveille le cardiotocographe en plus des contractions ?",
    ["Rythme cardiaque fœtal"],
    ["Capteur Doppler", "Ligne de base 110 à 160"],
    "Donnée",
    "Toute douleur aiguë après 24 SA le justifie.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Rythme cardiaque fœtal", "Pression de la mère", "Saturation du cordon", "Température")))
C(Carte("v71-026-07", "026-03", "prises-en-charge", "Veine cave écrasée", "unique", 3,
    "Quelle position libère la veine cave en fin de grossesse ?",
    ["Décubitus latéral gauche"],
    ["Malaise couchée", "Utérus lourd"],
    "Position",
    "Le retour veineux reprend en quelques instants.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Décubitus latéral gauche", "Décubitus dorsal", "Position assise penchée", "Trendelenburg")))
C(Carte("v71-026-08", "026-03", "medicaments", "Canal artériel fermé", "unique", 4,
    "Quelle classe d’antalgiques ferme le canal artériel du fœtus ?",
    ["AINS"],
    ["Interdits dès le début du 6e mois", "Même une seule prise"],
    "Classe",
    "Ils exposent aussi à l’insuffisance rénale fœtale.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+AINS", "Paracétamol", "Opioïdes faibles", "Antispasmodiques")))
C(Carte("v71-026-09", "026-02", "complications", "Ventre de bois et sang noir", "unique", 3,
    "Troisième trimestre, contracture utérine permanente et sang noir : quel accident ?",
    ["Hématome rétroplacentaire"],
    ["HTA, tabac, cocaïne", "Césarienne si enfant vivant"],
    "Accident",
    "La CIVD peut s’installer en une heure.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Hématome rétroplacentaire", "Placenta prævia", "Rupture des membranes", "Fausse alerte")))
C(Carte("v71-026-10", "026-02", "complications", "Foie qui saigne", "unique", 7,
    "HELLP et douleur de l’épaule droite : quelle complication du foie ?",
    ["Hématome sous-capsulaire"],
    ["Scanner ou échographie", "Rupture mortelle"],
    "Complication",
    "On évite de palper fort le foie.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Hématome sous-capsulaire", "Abcès hépatique", "Cholécystite", "Stéatose aiguë")))
C(Carte("v71-026-11", "026-02", "etiologies", "Cicatrice qui cède", "unique", 3,
    "Quel terrain fait redouter un déclenchement par prostaglandines ?",
    ["Utérus cicatriciel"],
    ["Césarienne ou myomectomie", "Bradycardie fœtale"],
    "Antécédent",
    "Le misoprostol à terme est alors interdit.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Utérus cicatriciel", "Diabète gestationnel", "Placenta bas inséré", "Grossesse gémellaire")))
C(Carte("v71-026-12", "026-02", "etiologies", "Mal à droite, enceinte", "unique", 3,
    "Enceinte de 26 SA, fièvre et défense à droite : quelle urgence chirurgicale ?",
    ["Appendicite aiguë"],
    ["Point douloureux déplacé vers le haut", "IRM si doute"],
    "Urgence",
    "La retarder augmente la perte fœtale.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Appendicite aiguë", "Colique néphrétique", "Reflux acide", "Constipation")))
C(Carte("v71-026-13", "026-02", "seuils", "Un col trop court", "unique", 2,
    "Col court au deuxième trimestre : sous quelle longueur discuter la progestérone ?",
    ["< 25 mm"],
    ["Voie vaginale", "Prévention de la prématurité"],
    "Longueur",
    "La voie vaginale est la plus utilisée.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+< 25 mm", "< 45 mm", "< 35 mm", "< 10 mm")))
C(Carte("v71-026-14", "026-02", "signes", "Une appendicite déplacée", "unique", 2,
    "Appendicite près du terme : où l’utérus a-t-il repoussé la douleur ?",
    ["Flanc droit, plus haut"],
    ["Défense discrète", "Échographie puis IRM"],
    "Siège",
    "L’IRM aide quand l’échographie n’est pas concluante.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Flanc droit, plus haut", "Fosse iliaque droite, inchangée", "Région ombilicale, médiane", "Fosse iliaque gauche")))
C(Carte("v71-026-15", "026-02", "complications", "La barre sous les seins", "unique", 1,
    "Barre épigastrique et mouches volantes : quelle maladie de la grossesse ?",
    ["Pré-éclampsie sévère"],
    ["Pression artérielle", "HELLP possible"],
    "Maladie",
    "HELLP, éclampsie et hématome rétroplacentaire menacent.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Pré-éclampsie sévère", "Cholestase gravidique", "Reflux gastro-œsophagien", "Hépatite virale bénigne")))
C(Carte("v71-026-16", "026-02", "signes", "Un uretère plus comprimé", "unique", 2,
    "Dilatation des cavités rénales pendant la grossesse : quel côté domine ?",
    ["Droit"],
    ["Utérus dextroposé", "Physiologique"],
    "Côté",
    "L’utérus tourne de ce côté et comprime l’uretère.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Droit", "Gauche", "Les deux à égalité", "Côté du placenta")))
C(Carte("v71-026-17", "026-01", "maladies", "Cinq lettres à craindre", "unique", 2,
    "Quelle forme de pré-éclampsie associe hémolyse, cytolyse et thrombopénie ?",
    ["HELLP syndrome"],
    ["Schizocytes", "Barre épigastrique"],
    "Forme",
    "La seule issue est l’arrêt de la grossesse.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+HELLP syndrome", "Stéatose hépatique aiguë gravidique", "Cholestase gravidique", "Purpura thrombopénique immunologique")))
C(Carte("v71-026-18", "026-01", "complications", "Le myome étouffe", "unique", 2,
    "Myome privé de sang pendant la grossesse : quel phénomène douloureux ?",
    ["Nécrobiose aseptique"],
    ["Fièvre à 38 °C", "Image en cocarde à l’échographie"],
    "Phénomène",
    "Repos et antalgiques suffisent le plus souvent.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Nécrobiose aseptique", "Torsion d’annexe", "Dégénérescence sarcomateuse", "Infection ascendante")))
C(Carte("v71-026-19", "026-01", "complications", "Avant le choc hémorragique", "unique", 3,
    "Quelle complication hépatique du HELLP peut se rompre ?",
    ["Hématome sous-capsulaire du foie"],
    ["Douleur irradiant à l’épaule", "Échographie en urgence"],
    "Complication",
    "La rupture met en jeu la vie de la mère et du fœtus.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Hématome sous-capsulaire du foie", "Abcès à pyogènes", "Adénome hépatocellulaire", "Thrombose de la veine porte")))
C(Carte("v71-026-20", "026-01", "signes", "Une dilatation sans maladie", "unique", 2,
    "Utérus gravide et progestérone : quelles cavités se dilatent sans maladie ?",
    ["Voies urinaires droites"],
    ["Dextrorotation utérine", "Sans fièvre ni douleur"],
    "Dilatation",
    "L’utérus comprime l’uretère au détroit supérieur.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Voies urinaires droites", "Voies biliaires intrahépatiques", "Cavités cardiaques gauches", "Ventricules cérébraux")))
C(Carte("v71-026-21", "026-04", "imagerie", "Ni rayons ni gadolinium", "unique", 2,
    "Appendicite possible à 24 SA, échographie douteuse : quel examen ensuite ?",
    ["IRM abdominale sans injection"],
    ["Sans irradiation", "Appendice remonté"],
    "Examen",
    "Si elle n’est pas disponible vite, un scanner est licite.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+IRM abdominale sans injection", "Transit baryté", "Coloscopie", "Scintigraphie aux leucocytes")))
C(Carte("v71-026-22", "026-04", "medicaments", "Protéger un cerveau de 1 200 g", "unique", 2,
    "Naissance prévue dans l’heure à 29 SA : pourquoi perfuser la mère de magnésium ?",
    ["Neuroprotection fœtale"],
    ["Avant 32 SA", "Moins de paralysies cérébrales"],
    "Intérêt",
    "Les corticoïdes, eux, accélèrent la maturation des poumons.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Neuroprotection fœtale", "Maturation pulmonaire", "Arrêt des contractions", "Prévention des hémorragies")))
C(Carte("v71-026-23", "026-04", "prises-en-charge", "Sauver l’une sauve l’autre", "unique", 1,
    "Collapsus d’une femme enceinte de 30 SA : de qui s’occuper en premier ?",
    ["Réanimation maternelle d’abord"],
    ["Décubitus latéral gauche", "Remplissage"],
    "Priorité",
    "Le pronostic du fœtus dépend de celui de sa mère.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Réanimation maternelle d’abord", "Extraction fœtale immédiate", "Échographie morphologique", "Monitoring prolongé")))
C(Carte("v71-026-24", "026-04", "imagerie", "Des rayons, si nécessaire", "unique", 2,
    "Suspicion de perforation à 20 SA, pas d’IRM : que faire du scanner ?",
    ["Le réaliser"],
    ["Dose fœtale sous 100 mGy", "Bénéfice pour la mère"],
    "Attitude",
    "On informe la patiente et on limite le nombre de passages.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Le réaliser", "L’interdire", "Le reporter après l’accouchement", "Le remplacer par une sérologie")))
C(Carte("v71-026-25", "026-03", "medicaments", "Le bracelet de la mère", "unique", 2,
    "Prise en charge d’un hématome rétroplacentaire si rhésus négatif : que prévoir ?",
    ["La prévention anti-D"],
    ["Kleihauer", "72 heures"],
    "Geste",
    "La dose est adaptée au test de Kleihauer.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+La prévention anti-D", "La vaccination antirubéoleuse", "La transfusion de plaquettes", "La corticothérapie prolongée")))
C(Carte("v71-026-26", "026-03", "medicaments", "Enceinte, frissons, lombes", "unique", 1,
    "Pyélonéphrite aiguë chez une femme enceinte : quel traitement probabiliste ?",
    ["Une céphalosporine de 3e génération"],
    ["IV", "Hospitalisation initiale"],
    "Traitement",
    "Un ECBU mensuel est fait ensuite jusqu’à l’accouchement.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Une céphalosporine de 3e génération", "Une fluoroquinolone", "Une cycline", "Un sulfamide")))
C(Carte("v71-026-27", "026-03", "signes", "Peu, mais foncé", "unique", 1,
    "Hématome rétroplacentaire : quel aspect a le saignement ?",
    ["Noirâtre et peu abondant"],
    ["Utérus de bois", "Douleur"],
    "Aspect",
    "La quantité visible sous-estime la perte réelle.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Noirâtre et peu abondant", "Rouge vif et abondant", "Rosé et aqueux", "Absent dans tous les cas")))
C(Carte("v71-026-28", "026-03", "prises-en-charge", "Trop tard pour lui, pas pour elle", "unique", 3,
    "HRP, fœtus mort : quelle conduite obstétricale ?",
    ["Un déclenchement après réanimation"],
    ["Voie basse", "CIVD corrigée"],
    "Conduite",
    "La césarienne est réservée au sauvetage maternel.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Un déclenchement après réanimation", "Une césarienne systématique", "Une attente du travail spontané", "Un cerclage")))
C(Carte("v71-026-29", "026-03", "medicaments", "Le sang ne caille plus", "unique", 2,
    "Réanimation maternelle d’un HRP : que transfuser contre la CIVD ?",
    ["Du plasma frais congelé"],
    ["Fibrinogène bas", "TP effondré"],
    "Produit",
    "Le fibrinogène concentré y est souvent associé.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Du plasma frais congelé", "Du sérum glucosé", "De l’albumine", "Des leucocytes")))
C(Carte("v71-026-30", "026-03", "prises-en-charge", "La fièvre est tombée", "unique", 1,
    "Pyélonéphrite aiguë gravidique : quelle étape après 48 h d’apyrexie ?",
    ["Relais oral selon l’antibiogramme"],
    ["10 à 14 jours au total", "Sortie possible"],
    "Étape",
    "Un ECBU est refait chaque mois.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Relais oral selon l’antibiogramme", "Arrêt de tout antibiotique", "Césarienne programmée", "Cystoscopie de contrôle")))
C(Carte("v71-026-31", "026-05", "prises-en-charge", "Un cliché, pas un drame", "unique", 6,
    "Cliché thoracique à trois semaines de grossesse ignorée : quel message ?",
    ["Un risque négligeable"],
    ["Dose < 100 mGy", "Réassurance"],
    "Message",
    "En dessous de 100 mGy au fœtus, aucun effet malformatif n’est attendu.",
    ("SFR-CIRTACI · Imagerie et grossesse : irradiation et produits de contraste (guide du bon usage des examens d’imagerie)", "https://gbu.radiologie.fr"), saisie=unique("+Un risque négligeable", "Une malformation probable", "Une fausse couche certaine", "Un retard mental attendu")))
C(Carte("v71-026-32", "026-05", "imagerie", "Sans rayons ni contraste", "unique", 6,
    "Fosse iliaque droite d’une femme enceinte, échographie douteuse : quelle imagerie ?",
    ["IRM sans gadolinium"],
    ["Appendicite", "Sans irradiation"],
    "Imagerie",
    "Le scanner reste possible si elle n’est pas disponible.",
    ("SFR-CIRTACI · Imagerie et grossesse : irradiation et produits de contraste (guide du bon usage des examens d’imagerie)", "https://gbu.radiologie.fr"), saisie=unique("+IRM sans gadolinium", "IRM avec gadolinium", "Scanner pelvien en premier", "Radiographie d’abdomen")))
C(Carte("v71-026-33", "026-03", "seuils", "Avant de la laisser sortir", "unique", 7,
    "Choc sur le ventre en fin de grossesse : quelle durée minimale de monitorage ?",
    ["Au moins 4 heures"],
    ["Risque d’hématome rétroplacentaire", "Contractions surveillées"],
    "Durée",
    "Un tracé anormal ou des contractions font prolonger.",
    ("CNGOF · Référentiel d’obstétrique, item 26 Douleur abdominale aiguë chez la femme enceinte", "https://cngof.fr"), saisie=unique("+Au moins 4 heures", "Au moins 20 minutes", "Au moins 48 heures", "Au moins 7 jours")))
