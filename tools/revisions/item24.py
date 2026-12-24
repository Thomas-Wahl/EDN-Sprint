"""Item 24 · Principales complications de la grossesse."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr")
CNGOF_HPP = ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003")
CNGOF_HTA = ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr")
CNGOF_MAP = ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013")
CNGOF_FC = ("CNGOF 2014 · Pertes de grossesse", "https://doi.org/10.1016/j.jgyn.2014.10.004")
SPILF = ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com")

LOT = Lot(items=[24], theme={24: "gyn"}, icone={24: "child"}, etiquette={24: "Complications de la grossesse"})
C = LOT.cartes.append

# Premier trimestre
C(Carte("cg-t1-bilan", "24-01", "prises-en-charge", "Métrorragies du premier trimestre", "multi", 1,
    "Examens devant des métrorragies du premier trimestre ?",
    ["Spéculum, échographie endovaginale, β-hCG, groupe Rhésus"],
    ["Éliminer une GEU", "Prévention de l’allo-immunisation"],
    "Localiser la grossesse",
    "Devant des métrorragies du 1er trimestre : examen clinique (hémodynamique, spéculum, toucher vaginal), échographie pelvienne endovaginale, β-hCG plasmatique, groupe sanguin, Rhésus et RAI. Causes : fausse couche (la plus fréquente), grossesse extra-utérine (à éliminer), grossesse molaire, hématome décidual, cause cervicale. Si Rhésus négatif : immunoglobulines anti-D dans les 72 heures.",
    CNGOF, saisie=multiple("+Échographie endovaginale", "+β-hCG plasmatique", "+Groupe et Rhésus", "+Examen au spéculum", "IRM pelvienne", "Hystéroscopie"),
    precisions=[P("Délai d’injection des immunoglobulines anti-D après un saignement ?", ["72 heures", "72 h", "3 jours"])]))
C(Carte("cg-fc-def", "24-02", "maladies", "Grossesse arrêtée", "multi", 2,
    "Critères échographiques de grossesse arrêtée ?",
    ["Embryon ≥ 7 mm sans activité cardiaque, sac ≥ 25 mm vide"],
    ["Fausse couche précoce : avant 14 SA", "Fréquente"],
    "Activité cardiaque absente",
    "Fausse couche précoce : perte d’une grossesse intra-utérine avant 14 SA, environ 15 % des grossesses. Grossesse arrêtée : embryon de longueur cranio-caudale ≥ 7 mm sans activité cardiaque, ou sac gestationnel ≥ 25 mm sans embryon. En deçà, un contrôle à 7 à 14 jours est nécessaire. Fausses couches précoces répétées : au moins 3 consécutives, à explorer.",
    CNGOF_FC, saisie=multiple("+Embryon de 8 mm sans activité cardiaque", "+Sac de 28 mm sans embryon", "Sac de 10 mm sans embryon à 5 SA", "Embryon de 4 mm avec activité cardiaque")))
C(Carte("cg-fc-ttt", "24-02", "prises-en-charge", "Prise en charge de la fausse couche", "match", 2,
    "Associe chaque option de prise en charge à son principe.",
    ["Expectative, misoprostol, aspiration"],
    ["Choix de la patiente", "Aspiration si hémorragie"],
    "Option",
    "Fausse couche précoce : trois options, choisies avec la patiente. Expectative (expulsion spontanée en quelques semaines). Traitement médical : misoprostol (après mifépristone pour une grossesse arrêtée). Aspiration chirurgicale, d’emblée en cas d’hémorragie abondante ou d’infection. Rhésus négatif : immunoglobulines anti-D. Soutien psychologique.",
    CNGOF_FC, saisie=appariement(("Expectative", "Attendre l’expulsion spontanée"), ("Misoprostol", "Traitement médical"),
                                 ("Aspiration", "Hémorragie abondante"))))
C(Carte("cg-geu", "24-03", "prises-en-charge", "Traitement de la GEU", "match", 2,
    "Associe chaque situation de GEU au traitement adapté.",
    ["Rupture : cœlioscopie ; stable : méthotrexate"],
    ["β-hCG", "Hémodynamique"],
    "Stabilité",
    "GEU rompue ou instable : chirurgie en urgence (cœlioscopie, salpingectomie). GEU non rompue, peu symptomatique, β-hCG < 5 000 UI/L, patiente compliante : méthotrexate IM avec suivi des β-hCG. β-hCG basses et décroissantes : abstention surveillée possible. Rhésus négatif : anti-D.",
    CNGOF, saisie=appariement(("Hémopéritoine et choc", "Cœlioscopie en urgence"), ("β-hCG à 1 800, stable", "Méthotrexate"),
                              ("β-hCG à 300 et en baisse", "Abstention surveillée"))))

# Deuxième et troisième trimestres
C(Carte("cg-t3-causes", "24-04", "etiologies", "Hémorragies du 3e trimestre", "match", 1,
    "Associe chaque cause d’hémorragie tardive à son tableau.",
    ["Praevia, hématome rétroplacentaire, rupture utérine, Benckiser"],
    ["Douleur et contracture", "Utérus cicatriciel"],
    "Tableau",
    "Placenta praevia : saignement rouge, indolore, utérus souple. Hématome rétroplacentaire : douleur brutale, contracture utérine (utérus de bois), sang noirâtre peu abondant, souvent HTA, anomalies du rythme cardiaque fœtal ou mort fœtale. Rupture utérine : utérus cicatriciel en travail, douleur, anomalies du RCF. Hémorragie de Benckiser : saignement à la rupture des membranes avec souffrance fœtale aiguë.",
    CNGOF, saisie=appariement(("Placenta praevia", "Saignement rouge indolore"), ("Hématome rétroplacentaire", "Utérus de bois"),
                              ("Rupture utérine", "Utérus cicatriciel en travail"), ("Hémorragie de Benckiser", "Saignement à la rupture des membranes"))))
C(Carte("cg-t3-cat", "24-04", "prises-en-charge", "Conduite devant un saignement tardif", "truefalse", 1,
    "Métrorragies au 3e trimestre : vrai ou faux ?",
    ["Pas de toucher vaginal avant l’échographie"],
    ["Monitoring fœtal", "Corticoïdes si < 34 SA"],
    "Toucher vaginal",
    "Métrorragies du 3e trimestre : évaluer l’hémodynamique maternelle, enregistrer le rythme cardiaque fœtal, échographie (localisation placentaire) avant tout toucher vaginal (risque d’hémorragie massive sur placenta praevia), bilan (NFS, coagulation, groupe, RAI, Kleihauer), anti-D si Rhésus négatif, corticothérapie anténatale avant 34 SA. Césarienne en urgence si menace maternelle ou fœtale.",
    CNGOF, saisie=vrai_faux("F Le toucher vaginal est fait en premier | Le toucher vaginal attend l’échographie", "V Le rythme cardiaque fœtal est enregistré | Le rythme cardiaque fœtal n’est pas enregistré", "V Une corticothérapie est faite avant 34 SA | Une corticothérapie est faite après 37 SA",
                            "V Le test de Kleihauer est utile si Rhésus négatif | Le test de Kleihauer est inutile si Rhésus négatif")))

# HPP
C(Carte("cg-hpp-def", "24-05", "seuils", "Hémorragie du post-partum", "range", 1,
    "Seuil de pertes sanguines définissant l’hémorragie du post-partum ?",
    ["500 mL"],
    ["Dans les 24 heures", "Sévère : 1 000 mL"],
    "Quelle que soit la voie d’accouchement",
    "HPP : pertes sanguines ≥ 500 mL dans les 24 heures suivant l’accouchement, quelle que soit la voie. HPP sévère : ≥ 1 000 mL. Première cause de mortalité maternelle en France, souvent évitable. Cause principale : atonie utérine.",
    CNGOF_HPP, saisie=curseur("Pertes", 500, 100, 2000, 100, "mL"),
    precisions=[P("Seuil d’HPP sévère ?", ["1 000 mL", "1000 mL", "1 litre"])]))
C(Carte("cg-hpp-ttt", "24-06", "prises-en-charge", "Prise en charge de l’HPP", "order", 2,
    "Ordonne la prise en charge d’une HPP par atonie.",
    ["Délivrance, ocytocine, sulprostone, embolisation ou chirurgie"],
    ["Révision utérine", "Délai de 30 minutes"],
    "Gradation",
    "HPP : appel de l’équipe, voies veineuses, bilan, délivrance artificielle ou révision utérine, massage utérin, ocytocine, sondage vésical, examen de la filière génitale sous valves, antibioprophylaxie. Si échec en 15 à 30 minutes : sulprostone, acide tranexamique, remplissage et transfusion. Si échec : embolisation artérielle ou chirurgie (ligatures, capitonnage, hystérectomie d’hémostase).",
    CNGOF_HPP, saisie=ordre("Révision utérine et massage", "Ocytocine", "Sulprostone", "Embolisation ou chirurgie")))
C(Carte("cg-hpp-prev", "24-07", "prises-en-charge", "Prévention de l’HPP", "multi", 2,
    "Mesures de prévention de l’hémorragie du post-partum ?",
    ["Ocytocine préventive, sac de recueil, surveillance 2 heures"],
    ["Tous les accouchements", "Vérifier la délivrance complète"],
    "Délivrance dirigée",
    "Prévention : injection préventive d’ocytocine (5 à 10 UI) au dégagement de l’épaule antérieure ou juste après la naissance, pour tous les accouchements. Mesure des pertes par sac de recueil, examen du placenta, vérification du globe utérin, surveillance de 2 heures en salle de naissance, identification des facteurs de risque (grossesse multiple, macrosomie, travail long, anomalie placentaire).",
    CNGOF_HPP, saisie=multiple("+Ocytocine après la naissance", "+Sac de recueil gradué", "+Examen du placenta", "+Surveillance 2 heures en salle de naissance",
                               "Sulprostone préventive", "Révision utérine")))

# HTA gravidique
C(Carte("cg-htag-def", "24-08", "maladies", "Hypertensions de la grossesse", "match", 1,
    "Associe chaque situation tensionnelle à son diagnostic.",
    ["HTA gravidique, prééclampsie, HTA chronique"],
    ["Seuil 140/90", "Terme de 20 SA"],
    "Terme et protéinurie",
    "HTA de la grossesse : PAS ≥ 140 et/ou PAD ≥ 90 mmHg. HTA gravidique : après 20 SA, sans protéinurie, régressant après l’accouchement. Prééclampsie : HTA après 20 SA avec protéinurie ≥ 0,3 g/24 h (ou rapport protéinurie/créatininurie ≥ 30 mg/mmol) ou autre atteinte d’organe. HTA chronique : avant 20 SA ou préexistante.",
    CNGOF_HTA, saisie=appariement(("150/95 à 30 SA, protéinurie négative", "HTA gravidique"), ("150/95 à 30 SA, protéinurie 0,6 g/24 h", "Prééclampsie"),
                                  ("150/95 à 12 SA", "HTA chronique"))))
C(Carte("cg-htag-seuil", "24-08", "seuils", "Seuil tensionnel", "multi", 1,
    "Seuils définissant l’HTA au cours de la grossesse ?",
    ["PAS ≥ 140 ou PAD ≥ 90 mmHg"],
    ["Mesures répétées", "Après 20 SA pour l’HTA gravidique"],
    "140/90",
    "L’HTA de la grossesse est définie par une PAS ≥ 140 mmHg et/ou une PAD ≥ 90 mmHg, à au moins 2 reprises. Elle est sévère si PAS ≥ 160 ou PAD ≥ 110 mmHg.",
    CNGOF_HTA, saisie=multiple("+PAS ≥ 140 mmHg", "+PAD ≥ 90 mmHg", "PAS ≥ 130 mmHg", "PAD ≥ 80 mmHg"),
    precisions=[P("Seuil de PAS d’HTA sévère ?", ["160 mmHg", "160"])]))
C(Carte("cg-htag-freq", "24-09", "sante-publique", "Fréquence de l’HTA gravidique", "range", 3,
    "Fréquence de l’HTA au cours de la grossesse ?",
    ["Environ 10 %"],
    ["Prééclampsie : environ 2 %", "Plus fréquente chez la primipare"],
    "Pathologie fréquente",
    "L’HTA concerne 5 à 10 % des grossesses ; la prééclampsie environ 1 à 2 %, plus souvent chez la primipare, en cas d’antécédent de prééclampsie, d’obésité, d’HTA chronique, de diabète, de maladie rénale ou auto-immune, de grossesse multiple ou de FIV avec don d’ovocytes.",
    CNGOF_HTA, saisie=curseur("Fréquence", 10, 1, 30, 1, "%"),
    precisions=[P("Fréquence de la prééclampsie ?", ["2 %", "1 à 2 %", "2"])]))
C(Carte("cg-htag-bilan", "24-10", "biologie", "Bilan d’une HTA gravidique", "multi", 2,
    "Bilan maternel d’une HTA gravidique ?",
    ["NFS plaquettes, transaminases, créatinine, protéinurie, hémolyse"],
    ["Rechercher un HELLP", "Rapport sFlt-1/PlGF"],
    "Hémogramme",
    "Bilan maternel : NFS et plaquettes, ASAT et ALAT, LDH, haptoglobine (hémolyse), créatinine, uricémie, protéinurie des 24 heures ou rapport protéinurie/créatininurie, hémostase si sévère. Bilan fœtal : échographie (biométrie, liquide amniotique), Doppler ombilical et utérin, rythme cardiaque fœtal. Un rapport sFlt-1/PlGF bas permet d’écarter une prééclampsie à court terme.",
    CNGOF_HTA, saisie=multiple("+Plaquettes", "+Transaminases", "+Protéinurie des 24 heures", "+Créatinine", "Hémoglobine glyquée", "TSH")))
C(Carte("cg-htag-bilan-f", "24-10", "imagerie", "Bilan fœtal", "multi", 2,
    "Bilan fœtal d’une HTA gravidique ?",
    ["Biométrie, Doppler ombilical, liquide amniotique, RCF"],
    ["RCIU", "Circulation placentaire"],
    "Vélocimétrie",
    "Bilan fœtal : échographie avec biométries (RCIU), quantité de liquide amniotique, Doppler ombilical (résistances), Doppler cérébral et utérin (notch), enregistrement du rythme cardiaque fœtal. La fréquence de surveillance dépend de la sévérité.",
    CNGOF_HTA, saisie=multiple("+Biométries fœtales", "+Doppler ombilical", "+Rythme cardiaque fœtal", "Amniocentèse", "IRM fœtale")))
C(Carte("cg-htag-cx", "24-11", "complications", "Complications de la prééclampsie", "multi", 1,
    "Complications maternelles et fœtales de la prééclampsie ?",
    ["Éclampsie, HELLP, HRP, OAP, RCIU, mort fœtale"],
    ["Maternelles et fœtales", "Prématurité induite"],
    "Crise convulsive",
    "Complications maternelles : éclampsie, HELLP syndrome, hématome rétroplacentaire, CIVD, œdème aigu pulmonaire, insuffisance rénale aiguë, hématome sous-capsulaire du foie, AVC. Fœtales : RCIU, mort fœtale in utero, prématurité induite.",
    CNGOF_HTA, saisie=multiple("+Éclampsie", "+HELLP syndrome", "+Hématome rétroplacentaire", "+Retard de croissance intra-utérin", "Macrosomie", "Hydramnios")))
C(Carte("cg-hellp", "24-11", "biologie", "HELLP syndrome", "match", 2,
    "Associe chaque composante du HELLP à son marqueur biologique.",
    ["Hémolyse, cytolyse, thrombopénie"],
    ["Barre épigastrique", "LDH"],
    "Composante",
    "HELLP : Hemolysis (LDH élevées, haptoglobine effondrée, schizocytes), Elevated Liver enzymes (ASAT élevées), Low Platelets (< 100 000/mm³). Signe d’appel : douleur épigastrique en barre. C’est un critère de sévérité imposant l’extraction fœtale.",
    CNGOF_HTA, saisie=appariement(("Hémolyse", "Haptoglobine effondrée"), ("Cytolyse", "ASAT élevées"), ("Thrombopénie", "Plaquettes < 100 000/mm³"))))
C(Carte("cg-severite", "24-12", "signes", "Prééclampsie sévère", "multi", 1,
    "Critères de sévérité d’une prééclampsie ?",
    ["PA ≥ 160/110, signes neurologiques, barre, HELLP, OAP, oligurie"],
    ["Signes neurosensoriels", "Thrombopénie"],
    "Signes neurologiques",
    "Prééclampsie sévère : PAS ≥ 160 ou PAD ≥ 110 mmHg, atteinte rénale (oligurie, créatinine élevée), OAP, douleur épigastrique en barre persistante, HELLP, éclampsie, signes neurologiques persistants (céphalées, troubles visuels, réflexes vifs), thrombopénie < 100 000/mm³, hématome rétroplacentaire ou retentissement fœtal. La protéinurie massive (> 3 g/24 h) n’est plus un critère de sévérité dans les recommandations de 2020, contrairement aux anciennes définitions.",
    CNGOF_HTA, saisie=multiple("+PAS à 165 mmHg", "+Barre épigastrique", "+Phosphènes persistants", "+Plaquettes à 80 000/mm³", "Œdèmes des chevilles isolés", "Prise de poids de 1 kg")))
C(Carte("cg-htag-ttt", "24-13", "medicaments", "Antihypertenseurs pendant la grossesse", "sort", 1,
    "Range chaque antihypertenseur : autorisé ou contre-indiqué pendant la grossesse ?",
    ["Autorisés : labétalol, nicardipine ; interdits : IEC, ARA2"],
    ["Toxicité pour le fœtus", "Pas de diurétique"],
    "Fœtotoxicité",
    "Antihypertenseurs utilisables : labétalol, nifédipine ou nicardipine, alpha-méthyldopa. Contre-indiqués : IEC et ARA2 (fœtotoxicité rénale), diurétiques (aggravent l’hypovolémie). Traitement obligatoire si PAS ≥ 160 ou PAD ≥ 110 mmHg ; pas de régime sans sel ; le repos strict n’est pas recommandé.",
    CNGOF_HTA, saisie=tri("Autorisé", "Contre-indiqué", a=["Labétalol", "Nicardipine", "Alpha-méthyldopa"], b=["Ramipril", "Losartan", "Furosémide"])))
C(Carte("cg-mgso4", "24-13", "medicaments", "Sulfate de magnésium", "single", 2,
    "Indication du sulfate de magnésium dans la prééclampsie ?",
    ["Prévenir et traiter l’éclampsie"],
    ["Signes neurologiques", "Surveiller réflexes et diurèse"],
    "Éclampsie",
    "Le sulfate de magnésium IV prévient l’éclampsie dans la prééclampsie sévère avec signes neurologiques et traite la crise d’éclampsie. Surveillance : réflexes ostéotendineux, fréquence respiratoire, diurèse (surdosage : abolition des réflexes, dépression respiratoire ; antidote : gluconate de calcium).",
    CNGOF_HTA, saisie=unique("+Prévenir et traiter l’éclampsie", "Baisser la pression artérielle", "Tocolyse au long cours", "Corriger une hypokaliémie"),
    precisions=[P("Antidote du sulfate de magnésium ?", ["gluconate de calcium", "calcium"])]))
C(Carte("cg-htag-surv", "24-14", "prises-en-charge", "Surveillance d’une HTA gravidique", "multi", 2,
    "Éléments de surveillance d’une HTA gravidique ?",
    ["PA, protéinurie, signes fonctionnels, biologie, croissance fœtale"],
    ["Ambulatoire si non sévère", "Mouvements actifs fœtaux"],
    "Rein",
    "Surveillance : PA (auto-mesure possible), protéinurie à la bandelette, signes fonctionnels (céphalées, troubles visuels, barre épigastrique), biologie régulière, mouvements actifs fœtaux, échographie de croissance et Doppler, rythme cardiaque fœtal. Elle peut être ambulatoire (sage-femme à domicile) si l’HTA n’est pas sévère.",
    CNGOF_HTA, saisie=multiple("+Protéinurie à la bandelette", "+Céphalées et troubles visuels", "+Croissance fœtale", "Glycémie capillaire quotidienne", "Échographie cardiaque maternelle mensuelle")))
C(Carte("cg-htag-pp", "24-15", "prises-en-charge", "Après l’accouchement", "truefalse", 2,
    "HTA gravidique après l’accouchement : vrai ou faux ?",
    ["Surveillance, adaptation du traitement, contrôle à 6-12 semaines"],
    ["Éclampsie du post-partum possible", "Bilan si persistance"],
    "Contrôle",
    "Après l’accouchement : surveillance de la PA (éclampsie et HELLP possibles en post-partum), poursuite puis décroissance du traitement (les IEC redeviennent utilisables, y compris pendant l’allaitement pour certains), contrôle de la PA et de la protéinurie à la consultation postnatale. Persistance au-delà de 6 à 12 semaines : HTA chronique ou néphropathie à explorer.",
    CNGOF_HTA, saisie=vrai_faux("V Une éclampsie peut survenir après l’accouchement | Une éclampsie est impossible après l’accouchement", "V La PA est contrôlée à la consultation postnatale | La PA n’est plus contrôlée après la sortie", "F Le traitement est arrêté le jour de l’accouchement | Le traitement est diminué progressivement",
                                "V Une protéinurie persistante est explorée | Une protéinurie persistante est négligée")))
C(Carte("cg-aspirine", "24-16", "medicaments", "Prévention de la récidive", "multi", 1,
    "Prévention de la prééclampsie lors d’une grossesse ultérieure ?",
    ["Aspirine 100-160 mg le soir avant 16 SA"],
    ["Jusqu’à 35-36 SA", "Consultation préconceptionnelle"],
    "Antiagrégant précoce",
    "Après une prééclampsie (surtout précoce ou sévère) : consultation préconceptionnelle, aspirine à faible dose (100 à 160 mg/j, le soir) débutée avant 16 SA (idéalement dès 12 SA) et poursuivie jusqu’à 35-36 SA, surveillance renforcée. Le risque de récidive est d’environ 15 à 25 %.",
    CNGOF_HTA, saisie=multiple("+Aspirine faible dose", "+Début avant 16 SA", "+Prise le soir", "Début à 28 SA", "Héparine", "Régime sans sel"),
    precisions=[P("Terme limite pour débuter l’aspirine ?", ["16 SA", "16 semaines"])]))
C(Carte("cg-htag-lt", "24-17", "complications", "Risque à long terme", "truefalse", 2,
    "Après une prééclampsie : vrai ou faux ?",
    ["Risque cardiovasculaire et rénal augmenté à vie"],
    ["Suivi annuel", "Facteurs de risque"],
    "Cardiovasculaire",
    "Une prééclampsie augmente le risque à long terme d’HTA chronique, de cardiopathie ischémique, d’AVC, de maladie rénale chronique et de diabète. Il faut le dire à la patiente, contrôler PA, glycémie et lipides régulièrement (au moins annuellement) et corriger les facteurs de risque.",
    CNGOF_HTA, saisie=vrai_faux("V Le risque d’HTA chronique augmente | Le risque d’HTA chronique diminue", "V Le risque d’AVC augmente | Le risque d’AVC diminue", "F Le risque disparaît après l’accouchement | Le risque persiste après l’accouchement",
                                "V Un suivi tensionnel annuel est conseillé | Un suivi tensionnel est inutile")))

# MAP
C(Carte("cg-map-def", "24-18", "maladies", "Menace d’accouchement prématuré", "multi", 1,
    "Définition de la menace d’accouchement prématuré ?",
    ["Contractions et modifications cervicales avant 37 SA"],
    ["Col court à l’échographie", "Après 22 SA"],
    "Modification cervicale",
    "MAP : contractions utérines régulières et douloureuses associées à des modifications cervicales (toucher vaginal ou longueur cervicale échographique raccourcie) entre 22 et 36 SA + 6 jours. Accouchement prématuré : avant 37 SA (grande prématurité avant 32 SA). Des contractions sans modification cervicale ne sont pas une MAP.",
    CNGOF_MAP, saisie=multiple("+Contractions utérines régulières", "+Modification du col", "+Terme avant 37 SA", "Contractions sans modification du col", "Terme de 38 SA"),
    precisions=[P("Longueur cervicale échographique considérée comme courte ?", ["moins de 25 mm", "25 mm", "< 25 mm"])]))
C(Carte("cg-map-fdr", "24-19", "etiologies", "Facteurs de risque d’accouchement prématuré", "multi", 1,
    "Facteurs de risque d’accouchement prématuré ?",
    ["Antécédent, grossesse multiple, infection, col court, tabac"],
    ["Facteur le plus fort", "Malformation utérine"],
    "Histoire obstétricale",
    "Facteurs de risque : antécédent d’accouchement prématuré (le plus fort), grossesse multiple, infection (urinaire, vaginose, chorioamniotite), col court, conisation, malformation utérine, hydramnios, métrorragies, âges extrêmes, tabac, précarité, travail pénible, faible IMC.",
    CNGOF_MAP, saisie=multiple("+Antécédent d’accouchement prématuré", "+Grossesse gémellaire", "+Infection urinaire", "+Conisation", "Diabète gestationnel équilibré", "Primiparité à 28 ans")))
C(Carte("cg-map-bilan", "24-20", "prises-en-charge", "Bilan d’une MAP", "multi", 1,
    "Bilan d’une menace d’accouchement prématuré ?",
    ["Échographie du col, RCF, ECBU, prélèvement vaginal, NFS-CRP"],
    ["Cause infectieuse", "Bien-être fœtal"],
    "Recherche d’infection",
    "Bilan : température, enregistrement du rythme cardiaque fœtal et des contractions, échographie du col (longueur), échographie fœtale (présentation, biométrie, placenta, liquide), ECBU, prélèvement vaginal (dont streptocoque B), NFS et CRP, hémocultures si fièvre. L’infection est la première cause à chercher.",
    CNGOF_MAP, saisie=multiple("+Échographie du col", "+ECBU", "+Prélèvement vaginal", "+Rythme cardiaque fœtal", "Hystérosalpingographie", "Amnioscopie")))
C(Carte("cg-map-ttt", "24-21", "medicaments", "Prise en charge d’une MAP", "multi", 2,
    "Traitements d’une MAP à 30 SA ?",
    ["Tocolyse 48 h, corticothérapie, sulfate de magnésium si imminent"],
    ["In utero", "Pas de tocolyse d’entretien"],
    "Corticothérapie anténatale",
    "MAP avant 34 SA : hospitalisation (transfert in utero vers une maternité de niveau adapté), tocolyse de 48 heures (nifédipine ou atosiban), corticothérapie anténatale (bétaméthasone 12 mg IM, 2 injections à 24 heures d’intervalle), sulfate de magnésium avant 32 SA si l’accouchement est imminent (neuroprotection), traitement d’une infection. Pas de tocolyse d’entretien, pas de repos strict prolongé.",
    CNGOF_MAP, saisie=multiple("+Tocolyse de 48 heures", "+Bétaméthasone", "+Transfert vers une maternité adaptée", "Tocolyse jusqu’à 37 SA", "Repos strict au lit 1 mois"),
    precisions=[P("Terme limite de la corticothérapie anténatale ?", ["34 SA", "34 semaines"])]))
C(Carte("cg-map-prev", "24-22", "prises-en-charge", "Prévention de la prématurité", "truefalse", 2,
    "Prévention de l’accouchement prématuré : vrai ou faux ?",
    ["Progestérone si col court, cerclage selon antécédents, infections traitées"],
    ["Arrêt du tabac", "Repos non recommandé"],
    "Col court",
    "Prévention : arrêt du tabac, dépistage et traitement de la bactériurie asymptomatique, progestérone vaginale si col court (≤ 20 mm) asymptomatique au 2e trimestre, cerclage en cas d’antécédents d’accouchements prématurés ou de fausses couches tardives ou de col court avec antécédent, aménagement du travail. Le repos au lit prolongé n’est pas recommandé.",
    CNGOF_MAP, saisie=vrai_faux("V La progestérone vaginale est utile si col court | La progestérone vaginale est inutile si col court", "V La bactériurie asymptomatique est traitée | La bactériurie asymptomatique n’est pas traitée", "F Le repos strict au lit est recommandé | Le repos strict au lit n’est pas recommandé",
                                "V Un cerclage se discute selon les antécédents | Un cerclage est recommandé chez les femmes sans antécédent")))

# Fièvre
C(Carte("cg-fievre-orient", "24-23", "signes", "Fièvre pendant la grossesse", "match", 1,
    "Associe chaque tableau fébrile à son diagnostic.",
    ["Pyélonéphrite, chorioamniotite, listériose, grippe"],
    ["Listériose jusqu’à preuve du contraire", "Contractions"],
    "Orientation",
    "Fièvre pendant la grossesse : pyélonéphrite (douleur lombaire, signes urinaires), chorioamniotite (contractions, liquide teinté ou fétide, tachycardie fœtale, rupture des membranes), listériose (syndrome pseudo-grippal sans foyer, souvent peu bruyante), grippe (épidémie, signes respiratoires), appendicite. Signes de gravité : sepsis, MAP, anomalies du RCF.",
    CNGOF, saisie=appariement(("Douleur lombaire et brûlures", "Pyélonéphrite"), ("Liquide fétide et tachycardie fœtale", "Chorioamniotite"),
                              ("Syndrome pseudo-grippal sans foyer", "Listériose"), ("Toux et myalgies en épidémie", "Grippe"))))
C(Carte("cg-fievre-bilan", "24-24", "biologie", "Bilan d’une fièvre", "multi", 1,
    "Bilan d’une fièvre isolée à 28 SA ?",
    ["Hémocultures avec Listeria, ECBU, NFS-CRP, prélèvement vaginal, RCF"],
    ["Bacille à Gram positif", "Avant antibiotique"],
    "Bactériémie",
    "Bilan : hémocultures en précisant la recherche de Listeria, ECBU, NFS et CRP, prélèvement vaginal, enregistrement du rythme cardiaque fœtal, échographie, et selon le contexte : PCR grippe ou SARS-CoV-2, bilan hépatique, sérologies. Prélèvements avant toute antibiothérapie.",
    CNGOF, saisie=multiple("+Hémocultures avec recherche de Listeria", "+ECBU", "+Rythme cardiaque fœtal", "+CRP", "Ponction lombaire", "Radiographie de l’abdomen")))
C(Carte("cg-fievre-ttt", "24-25", "medicaments", "Traitement d’une fièvre pendant la grossesse", "truefalse", 1,
    "Fièvre sans foyer pendant la grossesse : vrai ou faux ?",
    ["Amoxicilline après hémocultures, paracétamol, pas d’AINS"],
    ["Listériose", "AINS contre-indiqués dès 24 SA"],
    "Amoxicilline",
    "Fièvre sans cause évidente : amoxicilline (couvrant Listeria) après les hémocultures, paracétamol comme antipyrétique, AINS contre-indiqués à partir de 24 SA. Hospitalisation si signes de gravité, MAP ou anomalie du RCF. Pyélonéphrite : hospitalisation, céphalosporine de 3e génération. Chorioamniotite : antibiotiques IV et extraction fœtale.",
    SPILF, saisie=vrai_faux("V L’amoxicilline couvre Listeria | L’amoxicilline ne couvre pas Listeria", "F L’ibuprofène est l’antipyrétique de choix | Le paracétamol est l’antipyrétique de choix", "V Les hémocultures précèdent l’antibiotique | Les hémocultures suivent l’antibiotique",
                            "F Les céphalosporines traitent la listériose | Les céphalosporines ne traitent pas la listériose")))

LOT.combos += [("Saignements de la grossesse", ["cg-t1-bilan", "cg-fc-ttt", "cg-t3-causes", "cg-hpp-def", "cg-hpp-ttt"]),
               ("HTA et grossesse", ["cg-htag-def", "cg-severite", "cg-htag-ttt", "cg-aspirine", "cg-htag-lt"]),
               ("MAP et fièvre", ["cg-map-def", "cg-map-bilan", "cg-map-ttt", "cg-fievre-bilan", "cg-fievre-ttt"])]

# --- variantes 2026-12 ---
C(Carte("cg-v-geu", "024-03", "prises-en-charge", "Prise en charge de la GEU", "single", 6,
    "GEU non rompue, hCG à 1 200 UI/L, patiente stable et observante : traitement ?",
    ["Méthotrexate intramusculaire"],
    ["Médical", "hCG", "Suivi"],
    "Pas de chirurgie",
    "GEU non compliquée (hémodynamique stable, hCG < 5 000 UI/L, hématosalpinx < 4 cm, pas d’hémopéritoine important, suivi possible) : méthotrexate IM avec suivi des hCG jusqu’à négativation. Rupture ou instabilité : cœlioscopie en urgence (salpingotomie ou salpingectomie). Prévention de l’allo-immunisation Rh.",
    CNGOF, saisie=unique("+Méthotrexate intramusculaire", "Salpingectomie par laparotomie", "Mifépristone puis misoprostol", "Aspiration endo-utérine")))
C(Carte("cg-w-geu", "024-03", "medicaments", "Prise en charge de la GEU", "single", 6,
    "GEU traitée par méthotrexate : surveillance biologique ?",
    ["hCG jusqu’à négativation"],
    ["Décroissance", "J4 et J7", "Suivi"],
    "Marqueur de suivi",
    "Après méthotrexate pour GEU : dosage des hCG à J4 et J7 puis hebdomadaire jusqu’à négativation ; échec si décroissance < 15 % entre J4 et J7 (2e injection ou chirurgie). Contraception pendant 3 mois.",
    CNGOF, saisie=unique("+hCG jusqu’à négativation", "Progestéronémie", "Échographie quotidienne", "Numération formule sanguine hebdomadaire")))
C(Carte("cg-w-prev", "024-16", "medicaments", "Prévention lors des grossesses ultérieures", "single", 6,
    "Antécédent de prééclampsie sévère : prévention lors de la grossesse suivante ?",
    ["Aspirine faible dose"],
    ["Avant 16 SA", "100 à 160 mg", "Le soir"],
    "Antiagrégant",
    "Antécédent de prééclampsie : aspirine 100-160 mg/j le soir, débutée avant 16 SA et poursuivie jusqu’à 35-36 SA ; consultation préconceptionnelle, recherche d’HTA chronique.",
    CNGOF_HTA, saisie=unique("+Aspirine faible dose", "Héparine curative", "Régime sans sel", "Inhibiteur calcique dès le premier trimestre")))
C(Carte("cg-w-map", "024-22", "medicaments", "Prévention de la MAP", "single", 6,
    "Col court < 25 mm à l’échographie du 2e trimestre, grossesse unique : prévention ?",
    ["Progestérone vaginale"],
    ["Col utérin", "Échographie endovaginale", "Asymptomatique"],
    "Traitement préventif",
    "Grossesse unique asymptomatique avec col ≤ 25 mm entre 16 et 24 SA : progestérone vaginale. Cerclage si antécédent d’accouchement prématuré et col court. Pas de repos strict.",
    CNGOF_MAP, saisie=unique("+Progestérone vaginale", "Repos strict au lit", "Nifédipine au long cours", "Antibiothérapie prolongée par amoxicilline")))
C(Carte("cg-w-fievre", "024-25", "medicaments", "Fièvre au cours de la grossesse", "single", 6,
    "Fièvre isolée sans foyer pendant la grossesse : antibiotique probabiliste à visée listérienne ?",
    ["Amoxicilline"],
    ["Listeria", "Hémocultures", "Pénicilline"],
    "Germe à couvrir",
    "Fièvre inexpliquée chez la femme enceinte : hémocultures puis amoxicilline (couvrir Listeria) ; paracétamol si besoin ; les AINS sont à éviter.",
    CNGOF, saisie=unique("+Amoxicilline", "Ceftriaxone", "Fluoroquinolone", "Céphalosporine de troisième génération orale")))
C(Carte("cg-w-hem1", "024-01", "prises-en-charge", "Hémorragie du premier trimestre", "single", 6,
    "Métrorragies du premier trimestre, Rhésus négatif : mesure préventive ?",
    ["Immunoglobulines anti-D"],
    ["Allo-immunisation", "Groupe", "72 heures"],
    "Prévention immunologique",
    "Femme Rh négatif avec métrorragies du premier trimestre (fausse couche, GEU, môle, IVG) : immunoglobulines anti-D dans les 72 h, après RAI, pour prévenir l’allo-immunisation fœto-maternelle.",
    CNGOF_FC, saisie=unique("+Immunoglobulines anti-D", "Vitamine K", "Aspirine faible dose", "Héparine de bas poids moléculaire préventive")))
C(Carte("cg-w-hpp", "024-05", "seuils", "Définition de l’hémorragie du post-partum", "single", 6,
    "Hémorragie du post-partum sévère : seuil de pertes sanguines ?",
    ["≥ 1 000 mL"],
    ["24 heures", "Accouchement", "Volume"],
    "Seuil de gravité",
    "HPP : pertes ≥ 500 mL dans les 24 h suivant l’accouchement ; sévère si ≥ 1 000 mL. Première cause de mortalité maternelle en France.",
    CNGOF_HPP, saisie=unique("+≥ 1 000 mL", "≥ 250 mL", "≥ 500 mL", "≥ 3 000 mL")))
C(Carte("cg-w-mapbil", "024-20", "imagerie", "Bilan d’une MAP", "single", 6,
    "MAP : examen mesurant la longueur du col ?",
    ["Échographie endovaginale"],
    ["Col", "Prédiction", "Longueur"],
    "Examen clé",
    "Bilan de MAP : échographie endovaginale du col (≤ 25 mm = risque), ECBU, prélèvement vaginal, CRP-NFS, monitoring fœtal, échographie obstétricale (biométrie, présentation).",
    CNGOF_MAP, saisie=unique("+Échographie endovaginale", "Toucher vaginal répété", "IRM pelvienne", "Échographie abdominale sus-pubienne")))
C(Carte("cg-w-fgrav", "024-23", "signes", "Gravité de la fièvre pendant la grossesse", "single", 6,
    "Fièvre pendant la grossesse : signe orientant vers une chorioamniotite ?",
    ["Liquide amniotique teinté et fétide"],
    ["Rupture des membranes", "Tachycardie fœtale", "Contractions"],
    "Infection ovulaire",
    "Chorioamniotite : fièvre, tachycardie fœtale, contractions, liquide amniotique teinté ou fétide, souvent après rupture des membranes ; urgence (antibiothérapie et extraction).",
    CNGOF, saisie=unique("+Liquide amniotique teinté et fétide", "Brûlures mictionnelles", "Toux", "Douleur du mollet avec œdème unilatéral")))
C(Carte("cg-w-fbil", "024-24", "biologie", "Bilan de la fièvre pendant la grossesse", "single", 6,
    "Fièvre pendant la grossesse : examen bactériologique systématique avec les hémocultures ?",
    ["ECBU"],
    ["Urines", "Pyélonéphrite", "Bactériurie"],
    "Prélèvement urinaire",
    "Bilan de fièvre pendant la grossesse : hémocultures (avec recherche de Listeria), ECBU, prélèvement vaginal, NFS, CRP, enregistrement du rythme cardiaque fœtal, sérologies orientées.",
    SPILF, saisie=unique("+ECBU", "Coproculture", "Ponction lombaire", "Prélèvement de gorge pour streptocoque A")))
C(Carte("cg-w-sev", "024-12", "signes", "Sévérité de la prééclampsie", "single", 6,
    "Prééclampsie : signe neurologique de sévérité ?",
    ["Céphalées persistantes"],
    ["Troubles visuels", "Hyperréflexie", "Éclampsie imminente"],
    "Signe fonctionnel",
    "Prééclampsie sévère : PA ≥ 160/110, céphalées, troubles visuels, ROT vifs, barre épigastrique, éclampsie, HELLP, oligurie, créatinine > 90 µmol/L, OAP, HRP, retentissement fœtal.",
    CNGOF_HTA, saisie=unique("+Céphalées persistantes", "Paresthésies des mains", "Crampes nocturnes", "Somnolence après les repas copieux")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("cg-u-geu1", "024-03", "medicaments", "Méthotrexate dans la GEU", "single", 5,
    "GEU non rompue, β-hCG à 2 000 UI/L, patiente compliante : traitement ?",
    ["Méthotrexate IM"],
    ["Médical", "Surveillance", "Seuil"],
    "Traitement médical",
    "Méthotrexate IM si GEU non rompue, β-hCG < 5 000 UI/L, hémodynamique stable, patiente compliante ; échec si décroissance < 15 % entre J4 et J7 ; prévention de l’allo-immunisation Rh ; contraception pendant 3 mois.",
    CNGOF, saisie=unique("+Méthotrexate IM", "Salpingectomie en urgence", "Abstention sans suivi", "Mifépristone orale")))
C(Carte("cg-u-geu2", "024-03", "prises-en-charge", "Suivi après méthotrexate", "truefalse", 5,
    "GEU traitée par méthotrexate : vrai ou faux ?",
    ["Suivi hCG, contraception 3 mois"],
    ["Décroissance", "Rhésus", "Tératogène"],
    "Surveillance",
    "Après méthotrexate : dosages de β-hCG (échec si décroissance < 15 % entre J4 et J7), prévention de l’allo-immunisation Rh, contraception pendant 3 mois (tératogénicité).",
    CNGOF, saisie=vrai_faux("V Une contraception est conseillée pendant 3 mois | Une grossesse peut être débutée dès le mois suivant",
                            "V Une décroissance < 15 % entre J4 et J7 signe l’échec | Une décroissance < 15 % entre J4 et J7 signe le succès",
                            "V La prévention Rh est faite chez la femme Rh négatif | La prévention Rh est inutile dans la GEU")))
C(Carte("cg-u-t1", "024-01", "prises-en-charge", "Métrorragies du premier trimestre", "single", 5,
    "Rh négatif, métrorragies à 8 SA : délai maximal d’injection des anti-D ?",
    ["72 heures"],
    ["Allo-immunisation", "Kleihauer", "Prévention"],
    "Délai",
    "Chez une femme Rh négatif avec métrorragies du premier trimestre, injection d’immunoglobulines anti-D dans les 72 heures pour prévenir l’allo-immunisation fœto-maternelle ; démarche : hCG, échographie endovaginale, recherche de GEU ou de fausse couche.",
    CNGOF, saisie=unique("+72 heures", "24 heures", "7 jours", "1 mois")))
C(Carte("cg-u-t2", "024-01", "maladies", "Hémorragie du premier trimestre", "multi", 5,
    "Métrorragies du premier trimestre : causes à rechercher ?",
    ["Grossesse extra-utérine", "Fausse couche", "Môle hydatiforme", "Hématome décidual"],
    ["Échographie", "hCG", "Localisation"],
    "Diagnostic",
    "Métrorragies du premier trimestre : grossesse extra-utérine (à éliminer en priorité), fausse couche, môle hydatiforme, hématome décidual, cause cervicale ; examen au spéculum, toucher vaginal, échographie endovaginale, hCG.",
    CNGOF_FC, saisie=multiple("+Grossesse extra-utérine", "+Fausse couche", "+Môle hydatiforme", "+Hématome décidual", "Placenta prævia", "Hématome rétroplacentaire")))
C(Carte("cg-u-fiev1", "024-23", "maladies", "Fièvre pendant la grossesse", "single", 5,
    "Femme enceinte fébrile, rupture des membranes, utérus douloureux : diagnostic ?",
    ["Chorioamniotite"],
    ["Liquide amniotique", "Tachycardie fœtale", "Contractions"],
    "Infection intra-utérine",
    "La chorioamniotite survient souvent après rupture des membranes : fièvre, utérus douloureux, contractions, liquide trouble, tachycardie fœtale ; urgence obstétricale.",
    CNGOF, saisie=unique("+Chorioamniotite", "Pyélonéphrite gauche", "Listériose maternelle isolée", "Appendicite aiguë")))
C(Carte("cg-u-fiev2", "024-23", "germes", "Listériose", "single", 5,
    "Fièvre isolée pendant la grossesse, sans point d’appel : examen à faire ?",
    ["Hémocultures"],
    ["Listeria", "Amoxicilline", "Sang"],
    "Listériose",
    "Toute fièvre pendant la grossesse sans point d’appel fait évoquer une listériose, souvent peu bruyante : hémocultures et amoxicilline probabiliste ; rechercher aussi des signes urinaires, des contractions.",
    CNGOF, saisie=unique("+Hémocultures", "Sérologie toxoplasmose", "Échographie rénale", "Radiographie thoracique")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("cg-s-fiev1", "024-24", "germes", "Listériose", "single", 5,
    "Fièvre pendant la grossesse : germe recherché par les hémocultures ?",
    ["Listeria monocytogenes"],
    ["Fromages", "Fœtus", "Amoxicilline"],
    "Bilan",
    "Bilan d’une fièvre pendant la grossesse : hémocultures (avec recherche de Listeria), ECBU, NFS-CRP, prélèvement vaginal, bilan hépatique, sérologies orientées, recherche virale (grippe, SARS-CoV-2) selon le contexte ; amoxicilline probabiliste si aucun point d’appel.",
    CNGOF, saisie=unique("+Listeria monocytogenes", "Treponema pallidum", "Mycoplasma genitalium", "Chlamydia trachomatis sérovar L")))
C(Carte("cg-s-fiev2", "024-24", "prises-en-charge", "Fièvre isolée", "single", 5,
    "Fièvre isolée sans point d’appel à 30 SA : antibiothérapie probabiliste ?",
    ["Amoxicilline"],
    ["Listériose", "Bêtalactamine", "Probabiliste"],
    "Traitement",
    "Toute fièvre inexpliquée pendant la grossesse doit faire évoquer une listériose : après hémocultures, amoxicilline probabiliste.",
    CNGOF, saisie=unique("+Amoxicilline", "Ciprofloxacine", "Doxycycline", "Cotrimoxazole")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("cg-q-fc1", "024-02", "medicaments", "Misoprostol", "single", 5,
    "Fausse couche précoce : médicament du traitement médical ?",
    ["Misoprostol"],
    ["Prostaglandine", "Expulsion", "Médical"],
    "Traitement",
    "Fausse couche précoce (perte d’une grossesse intra-utérine avant 14 SA) : expectative, traitement médical (misoprostol, précédé de mifépristone) ou aspiration ; après traitement médical, un contrôle à 7 à 14 jours est nécessaire ; prévention de l’allo-immunisation si rhésus négatif selon le terme et la méthode.",
    CNGOF_FC, saisie=unique("+Misoprostol", "Ocytocine", "Progestérone", "Méthylergométrine")))
C(Carte("cg-q-fc2", "024-02", "seuils", "Fausses couches répétées", "single", 5,
    "Fausses couches précoces répétées : nombre définissant la situation ?",
    ["3 consécutives"],
    ["Bilan", "Récidive", "Exploration"],
    "Définition",
    "On parle de fausses couches précoces répétées à partir de 3 fausses couches consécutives avant 14 SA, ce qui justifie un bilan (SAPL, anomalies utérines, caryotype du couple).",
    CNGOF_FC, saisie=unique("+3 consécutives", "1 au premier trimestre", "2 non consécutives", "10")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("cg-j-hpp1", "024-05", "seuils", "HPP : délai", "single", 4,
    "Hémorragie du post-partum : période de définition après l’accouchement ?",
    ["24 heures"],
    ["Délivrance", "Précoce", "Fenêtre"],
    "Définition",
    "HPP : pertes sanguines ≥ 500 mL dans les 24 heures suivant l’accouchement ; sévère si ≥ 1 000 mL ; première cause de mortalité maternelle évitable en France ; cause principale : atonie utérine.",
    CNGOF_HPP, saisie=unique("+24 heures", "1 heure", "7 jours", "6 semaines")))
C(Carte("cg-j-hpp2", "024-05", "etiologies", "HPP : atonie", "single", 4,
    "Hémorragie du post-partum : cause la plus fréquente ?",
    ["Atonie utérine"],
    ["Contraction", "Utérus mou", "Globe"],
    "Cause",
    "L’atonie utérine est la première cause d’HPP, devant la rétention placentaire, les plaies de la filière génitale et les troubles de la coagulation.",
    CNGOF_HPP, saisie=unique("+Atonie utérine", "Rupture utérine", "Inversion utérine", "Placenta accreta")))
C(Carte("cg-j-pre1", "024-16", "seuils", "Prééclampsie : récidive", "single", 5,
    "Antécédent de prééclampsie : risque approximatif de récidive ?",
    ["15 à 25 %"],
    ["Grossesse suivante", "Probabilité", "Antécédent"],
    "Risque",
    "Le risque de récidive de prééclampsie est d’environ 15 à 25 % ; prévention par aspirine 100-160 mg le soir, débutée avant 16 SA et poursuivie jusqu’à 35-36 SA.",
    CNGOF_HTA, saisie=unique("+15 à 25 %", "1 %", "50 à 60 %", "90 %")))
C(Carte("cg-j-pre2", "024-16", "medicaments", "Aspirine : arrêt", "single", 5,
    "Aspirine préventive de la prééclampsie : terme d’arrêt ?",
    ["35-36 SA"],
    ["Fin", "Saignement", "Accouchement"],
    "Durée",
    "L’aspirine préventive est débutée avant 16 SA et poursuivie jusqu’à 35-36 SA.",
    CNGOF_HTA, saisie=unique("+35-36 SA", "12 SA", "20 SA", "41 SA révolues")))
C(Carte("cg-j-map1", "024-20", "biologie", "MAP : infection", "single", 4,
    "Menace d’accouchement prématuré : première cause à rechercher ?",
    ["Infection"],
    ["ECBU", "Prélèvement vaginal", "Chorioamniotite"],
    "Cause",
    "Bilan d’une MAP : échographie endovaginale du col, RCF, ECBU, prélèvement vaginal, NFS-CRP, hémocultures si fièvre ; l’infection est la première cause à chercher.",
    CNGOF_MAP, saisie=unique("+Infection", "Diabète gestationnel", "Hypothyroïdie", "Anémie")))
C(Carte("cg-j-map2", "024-20", "seuils", "Col court", "single", 6,
    "MAP : longueur cervicale échographique faisant craindre un accouchement imminent ?",
    ["< 15 mm"],
    ["Col", "Endovaginale", "Risque"],
    "Seuil",
    "À l’échographie endovaginale, un col < 25 mm traduit un risque accru et < 15 mm un risque élevé d’accouchement dans les 7 jours.",
    CNGOF_MAP, saisie=unique("+< 15 mm", "< 40 mm", "> 35 mm", "< 50 mm")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("cg-e-pe1", "024-08", "seuils", "Prééclampsie : protéinurie", "single", 4,
    "Prééclampsie : seuil du rapport protéinurie/créatininurie ?",
    ["≥ 30 mg/mmol"],
    ["HTA gravidique", "Échantillon", "Rein"],
    "Seuil",
    "Prééclampsie = HTA après 20 SA + protéinurie ≥ 0,3 g/24 h ou rapport protéinurie/créatininurie ≥ 30 mg/mmol, ou autre atteinte d’organe ; l’HTA gravidique isolée régresse après l’accouchement.",
    CNGOF_HTA, saisie=unique("+≥ 30 mg/mmol", "≥ 3 mg/mmol", "≥ 300 mg/mmol", "≥ 0,3 mg/mmol")))
C(Carte("cg-e-map1", "024-22", "prises-en-charge", "Prévention MAP : tabac", "single", 3,
    "Mesure de prévention de l’accouchement prématuré pour toute fumeuse ?",
    ["Sevrage tabagique"],
    ["Facteur modifiable", "Conseil", "Grossesse"],
    "Mesure",
    "Prévention de la prématurité : arrêt du tabac, dépistage et traitement de la bactériurie, progestérone vaginale si col ≤ 25 mm entre 16 et 24 SA, cerclage selon antécédents de fausses couches tardives.",
    CNGOF_MAP, saisie=unique("+Sevrage tabagique", "Repos strict au lit", "Cerclage préventif", "Tocolyse orale")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("cg-b-pe2", "024-12", "scores", "Protéinurie massive", "single", 5,
    "Prééclampsie : protéinurie massive en 2020 ?",
    ["Plus critère de sévérité"],
    ["Recommandations", "Ancienne définition"],
    "Statut",
    "Depuis 2020, la protéinurie massive (> 5 g/24 h) n’est plus un critère de sévérité.",
    CNGOF_HTA, saisie=unique("+Plus critère de sévérité", "Critère majeur de sévérité", "Indication d’extraction immédiate", "Signe d’éclampsie imminente")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("cg-n-hta1", "024-11", "complications", "HELLP syndrome", "single", 4,
    "HELLP : signification du « EL » ?",
    ["Elevated Liver enzymes"],
    ["Cytolyse", "Hémolyse"],
    "Acronyme",
    "Complications maternelles de l’HTA gravidique : prééclampsie, éclampsie, HELLP (Hemolysis, Elevated Liver enzymes, Low Platelets), hématome sous-capsulaire du foie (douleur épigastrique en barre), HRP, OAP, insuffisance rénale aiguë, AVC ; fœtales : RCIU, mort fœtale. Le HELLP est un critère de sévérité imposant souvent l’extraction fœtale.",
    CNGOF_HTA, saisie=unique("+Elevated Liver enzymes", "Elevated Lactate", "Early Labour", "Eclampsia Low")))
C(Carte("cg-n-hta2", "024-11", "complications", "Barre épigastrique", "single", 4,
    "Prééclampsie avec douleur épigastrique en barre : complication à craindre ?",
    ["Hématome sous-capsulaire du foie"],
    ["HELLP", "Rupture"],
    "Complication",
    "La barre épigastrique (signe de Chaussier) annonce l’éclampsie ou un hématome sous-capsulaire du foie, menaçant de rupture.",
    CNGOF, saisie=unique("+Hématome sous-capsulaire du foie", "Pancréatite", "Ulcère gastrique", "Cholécystite aiguë lithiasique")))
C(Carte("cg-n-fiev2", "024-25", "prises-en-charge", "AINS et grossesse", "single", 5,
    "AINS pendant la grossesse : contre-indiqués à partir de ?",
    ["24 SA"],
    ["Canal artériel", "Rein fœtal"],
    "Terme",
    "Les AINS sont contre-indiqués à partir de 24 SA (fermeture du canal artériel, insuffisance rénale fœtale) ; le paracétamol est l’antipyrétique de choix.",
    CNGOF, saisie=unique("+24 SA", "12 SA", "36 SA", "40 SA")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("hgro-m-hta1", "024-13", "medicaments", "HTA de la grossesse : traitement", "multiple", 5,
    "HTA gravidique : antihypertenseurs utilisables ?",
    ["Labétalol", "Nicardipine", "Méthyldopa"],
    ["Grossesse", "Fœtotoxicité"],
    "Molécules",
    "Antihypertenseurs utilisables : labétalol, nicardipine, méthyldopa ; IEC et ARA2 contre-indiqués (fœtotoxicité rénale) ; diurétiques évités (aggravent l’hypovolémie). Traitement obligatoire si PAS ≥ 160 ou PAD ≥ 110 mmHg ; le repos strict n’est pas recommandé. Sulfate de magnésium IV pour prévenir l’éclampsie dans la prééclampsie sévère avec signes neurologiques.",
    CNGOF_HTA, saisie=multiple("+Labétalol", "+Nicardipine", "+Méthyldopa", "Ramipril", "Furosémide")))
C(Carte("hgro-m-hta2", "024-13", "prises-en-charge", "Repos et HTA gravidique", "single", 5,
    "HTA gravidique : repos strict au lit ?",
    ["Non recommandé"],
    ["Thrombose", "Hospitalisation"],
    "Repos",
    "Le repos strict n’est pas recommandé (risque thromboembolique sans bénéfice démontré).",
    CNGOF_HTA, saisie=unique("+Non recommandé", "Indispensable", "Recommandé dès 140/90", "Recommandé 1 mois")))
C(Carte("hgro-m-hta3", "024-13", "medicaments", "Diurétiques et grossesse", "single", 5,
    "HTA gravidique : pourquoi éviter les diurétiques ?",
    ["Aggravent l’hypovolémie"],
    ["Placenta", "Volume"],
    "Raison",
    "La prééclampsie s’accompagne d’une hypovolémie : les diurétiques l’aggravent et diminuent la perfusion placentaire.",
    CNGOF_HTA, saisie=unique("+Aggravent l’hypovolémie", "Sont tératogènes", "Provoquent une hyperkaliémie", "Allongent le QT")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("cg-t-hta1", "024-17", "complications", "Après une prééclampsie", "multiple", 4,
    "Après une prééclampsie : risques à long terme ?",
    ["Hypertension chronique", "Maladie rénale chronique", "Événements cardiovasculaires"],
    ["Suivi", "Facteurs"],
    "HTA gravidique",
    "Antécédent de prééclampsie ou d’HTA gravidique : risque accru d’hypertension chronique, d’événements cardiovasculaires, de maladie rénale chronique et de diabète ; il faut le dire à la patiente, contrôler PA, glycémie et lipides régulièrement et corriger les facteurs de risque.",
    CNGOF_HTA, saisie=multiple("+Hypertension chronique", "+Maladie rénale chronique", "+Événements cardiovasculaires", "Ostéoporose précoce", "Cancer de l’ovaire")))
C(Carte("cg-t-hta2", "024-17", "prises-en-charge", "Suivi après HTA gravidique", "truefalse", 4,
    "Suivi après HTA gravidique : vrai ou faux ?",
    ["Évaluer"],
    ["Prévention", "Long terme"],
    "Suivi",
    "Informer la patiente du risque cardiovasculaire, contrôler PA, glycémie et lipides régulièrement, corriger les facteurs de risque ; risque de récidive lors d’une grossesse ultérieure.",
    CNGOF_HTA, saisie=vrai_faux("V Informer la patiente du risque | Ne pas inquiéter la patiente", "V Contrôle régulier de la glycémie | Glycémie inutile après l’accouchement", "V Risque de récidive à la grossesse suivante | Risque de récidive nul")))
C(Carte("cg-t-hpp1", "024-06", "prises-en-charge", "HPP : gestes initiaux", "multiple", 4,
    "Hémorragie du post-partum : premiers gestes ?",
    ["Délivrance artificielle", "Révision utérine", "Massage utérin", "Sondage vésical"],
    ["Ocytocine", "Équipe"],
    "HPP",
    "HPP : appel de l’équipe, deux voies veineuses, sondage vésical, délivrance artificielle ou révision utérine, massage utérin, ocytocine, examen de la filière génitale sous valves ; acide tranexamique ; si échec en 15 à 30 minutes : sulprostone.",
    CNGOF_HPP, saisie=multiple("+Délivrance artificielle", "+Révision utérine", "+Massage utérin", "+Sondage vésical", "Attendre 1 heure", "Méthylergométrine IV directe")))
C(Carte("cg-t-hpp2", "024-07", "prises-en-charge", "Prévention de l’HPP", "single", 4,
    "Prévention de l’HPP : quand injecter l’ocytocine ?",
    ["Dégagement de l’épaule antérieure"],
    ["5 à 10 UI", "Délivrance dirigée"],
    "Prévention",
    "Délivrance dirigée : 5 à 10 UI d’ocytocine IV lente ou IM au dégagement de l’épaule antérieure ou dans les suites immédiates ; vérification du globe utérin ; identification des facteurs de risque (grossesse multiple, travail long, macrosomie).",
    CNGOF_HPP, saisie=unique("+Dégagement de l’épaule antérieure", "Rupture des membranes", "Dilatation complète", "Une heure après la naissance de l’enfant")))
C(Carte("cg-t-map1", "024-21", "prises-en-charge", "Menace d’accouchement prématuré", "truefalse", 4,
    "MAP : vrai ou faux ?",
    ["Évaluer"],
    ["Tocolyse", "34 SA"],
    "Prise en charge",
    "MAP avant 34 SA : hospitalisation, tocolyse (nifédipine ou atosiban) 48 h, corticothérapie anténatale (2 injections à 24 heures d’intervalle), traitement d’une infection ; pas de repos strict prolongé ; sulfate de magnésium avant 32 SA si naissance imminente.",
    CNGOF_MAP, saisie=vrai_faux("V Corticoïdes : 2 injections à 24 h | Corticoïdes : 4 injections à 6 h", "V Pas de repos strict prolongé | Repos strict prolongé recommandé", "V Nifédipine possible en tocolyse | Bêta-bloquant en tocolyse")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("cg-o-map1", "024-18", "seuils", "Prématurité", "match", 3,
    "Prématurité : terme ?",
    ["Appariement"],
    ["SA", "Taille"],
    "Définitions",
    "Accouchement prématuré : entre 22 SA et 36 SA + 6 jours ; prématurité moyenne 32-36 SA, grande prématurité avant 32 SA, très grande prématurité avant 28 SA. MAP : contractions avec modifications cervicales au toucher vaginal ou longueur cervicale échographique raccourcie (< 25 mm).",
    CNGOF_MAP, saisie=appariement(("Avant 28 SA", "Très grande prématurité"), ("Avant 32 SA", "Grande prématurité"), ("32 à 36 SA + 6 j", "Prématurité moyenne"))))
C(Carte("cg-o-map2", "024-19", "etiologies", "Facteurs de risque de MAP", "multiple", 3,
    "MAP : facteurs de risque ?",
    ["Antécédent d’accouchement prématuré", "Grossesse multiple", "Malformation utérine", "Vaginose bactérienne"],
    ["Âges extrêmes", "Travail pénible"],
    "Facteurs de risque",
    "Facteurs de risque : antécédent d’accouchement prématuré, grossesse multiple, malformation utérine, conisation, âges extrêmes, tabac, précarité, travail pénible, infections (vaginose, infection urinaire, chorioamniotite), hydramnios.",
    CNGOF_MAP, saisie=multiple("+Antécédent d’accouchement prématuré", "+Grossesse multiple", "+Malformation utérine", "+Vaginose bactérienne", "Oligoamnios isolé", "Parité moyenne")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("cg-i-hrp1", "024-04", "maladies", "Hématome rétroplacentaire", "multiple", 4,
    "Hématome rétroplacentaire : éléments du tableau ?",
    ["Douleur brutale", "Sang noirâtre peu abondant", "Contracture utérine", "Mort fœtale possible"],
    ["Troisième trimestre", "Urgence"],
    "HRP",
    "Métrorragies du 3e trimestre : évaluer l’hémodynamique maternelle et la vitalité fœtale. HRP : douleur brutale, sang noirâtre peu abondant, utérus contracturé (« de bois »), souffrance ou mort fœtale, HTA gravidique fréquente, CIVD ; césarienne en urgence si menace maternelle ou fœtale (voie basse si fœtus décédé et mère stable).",
    CNGOF, saisie=multiple("+Douleur brutale", "+Sang noirâtre peu abondant", "+Contracture utérine", "+Mort fœtale possible", "Sang rouge indolore", "Utérus souple")))
C(Carte("cg-i-hta1", "024-10", "biologie", "Bilan d’une HTA gravidique", "multiple", 4,
    "HTA gravidique : bilan maternel ?",
    ["Protéinurie", "Plaquettes et hémostase", "Transaminases", "Haptoglobine"],
    ["Prééclampsie", "HELLP"],
    "Bilan",
    "Bilan maternel : protéinurie (rapport protéinurie/créatininurie), NFS-plaquettes, hémostase si sévère, ASAT/ALAT, LDH et haptoglobine (hémolyse, HELLP), créatinine, uricémie ; bilan fœtal (échographie, Doppler). Un rapport sFlt-1/PlGF bas permet d’écarter une prééclampsie à court terme. La fréquence de surveillance dépend de la sévérité.",
    CNGOF_HTA, saisie=multiple("+Protéinurie", "+Plaquettes et hémostase", "+Transaminases", "+Haptoglobine", "Lipasémie", "Troponine de principe")))
C(Carte("cg-i-hta2", "024-10", "biologie", "Rapport sFlt-1/PlGF", "unique", 4,
    "Suspicion de prééclampsie : intérêt d’un rapport sFlt-1/PlGF bas ?",
    ["Écarter une prééclampsie à court terme"],
    ["Angiogenèse", "Placenta"],
    "Biomarqueur",
    "Un rapport sFlt-1/PlGF bas (≤ 38) a une forte valeur prédictive négative : il permet d’écarter une prééclampsie dans la semaine suivante.",
    CNGOF_HTA, saisie=unique("+Écarter une prééclampsie à court terme", "Confirmer un HELLP syndrome", "Dater la grossesse", "Dépister la trisomie 21")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("cg-l-hta1", "024-14", "prises-en-charge", "Surveillance d’une HTA gravidique", "multiple", 3,
    "HTA gravidique ambulatoire : signes d’alerte à surveiller ?",
    ["Mouvements actifs fœtaux", "Barre épigastrique", "Rythme cardiaque fœtal"],
    ["Grossesse", "Ambulatoire"],
    "Surveillance",
    "HTA gravidique non sévère : prise en charge souvent ambulatoire (auto-mesure possible, sage-femme à domicile). Surveillance maternelle : PA, protéinurie, signes de prééclampsie (céphalées, barre épigastrique, phosphènes), bilan biologique. Fœtale : mouvements actifs fœtaux, rythme cardiaque fœtal, croissance et Doppler.",
    CNGOF_HTA, saisie=multiple("+Mouvements actifs fœtaux", "+Barre épigastrique", "+Rythme cardiaque fœtal", "Dosage de la TSH mensuel", "Échographie cardiaque maternelle")))
C(Carte("cg-l-hta2", "024-09", "seuils", "Fréquence de la prééclampsie", "unique", 3,
    "Prééclampsie : fréquence ?",
    ["≈ 1 à 2 % des grossesses"],
    ["Grossesse", "Hypertension"],
    "Fréquence",
    "L’HTA concerne ≈ 5-10 % des grossesses, la prééclampsie environ 1 à 2 %, plus souvent chez la primipare, en cas d’antécédent de prééclampsie, de grossesse multiple, de maladie rénale ou auto-immune, d’obésité ou de diabète.",
    CNGOF_HTA, saisie=unique("+≈ 1 à 2 % des grossesses", "≈ 15 % des grossesses", "≈ 0,01 % des grossesses", "≈ 30 % des grossesses")))
C(Carte("cg-l-hta3", "024-09", "etiologies", "Facteurs de risque de prééclampsie", "multiple", 3,
    "Prééclampsie : facteurs de risque ?",
    ["Primiparité", "Grossesse multiple", "Maladie auto-immune"],
    ["Obstétrique", "Hypertension"],
    "Facteurs",
    "Facteurs de risque : antécédent de prééclampsie, primiparité, grossesse multiple, maladie rénale chronique, maladie auto-immune (lupus, SAPL), HTA chronique, diabète, obésité, âge ≥ 40 ans, FIV avec don d’ovocytes.",
    CNGOF_HTA, saisie=multiple("+Primiparité", "+Grossesse multiple", "+Maladie auto-immune", "Tabagisme actif", "Multiparité à 25 ans")))
C(Carte("cg-l-hta4", "024-15", "prises-en-charge", "HTA gravidique après l’accouchement", "truefalse", 3,
    "Post-partum d’une HTA gravidique : vrai ou faux ?",
    ["Évaluer"],
    ["Accouchement", "Allaitement"],
    "Post-partum",
    "Après l’accouchement : poursuite de la surveillance (prééclampsie et HELLP possibles en post-partum), traitement adapté y compris pendant l’allaitement ; certains IEC (énalapril, captopril) redeviennent utilisables. Contrôle à distance pour dépister une HTA chronique et risque cardiovasculaire ultérieur accru.",
    CNGOF_HTA, saisie=vrai_faux("V HELLP possible en post-partum | Risque nul après la délivrance", "V Certains IEC utilisables | IEC contre-indiqués pendant l’allaitement", "V Contrôle à distance de la PA | Pas de suivi après la sortie")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("cg-c-fc1", "024-02", "prises-en-charge", "Options de la fausse couche précoce", "match", 3,
    "Fausse couche précoce et prise en charge : appariez.",
    ["Appariement"],
    ["Premier trimestre", "Évacuation"],
    "Options",
    "Fausse couche précoce (perte d’une grossesse intra-utérine avant 14 SA) : expectative, traitement médical (misoprostol, après mifépristone pour une grossesse arrêtée) ou aspiration. Contrôle à 7 à 14 jours. Prévention de l’allo-immunisation si rhésus négatif selon le terme.",
    CNGOF_FC, saisie=appariement(("Grossesse arrêtée, traitement médical", "Mifépristone puis misoprostol"), ("Échec ou hémorragie", "Aspiration"), ("Rhésus négatif", "Immunoglobulines anti-D selon le terme"))))
C(Carte("cg-c-fc2", "024-02", "seuils", "Définition de la fausse couche précoce", "unique", 2,
    "Fausse couche précoce : terme limite ?",
    ["Avant 14 SA"],
    ["Premier trimestre", "Perte"],
    "Définition",
    "Fausse couche précoce : perte d’une grossesse intra-utérine avant 14 SA ; fausses couches précoces répétées : au moins 3 consécutives.",
    CNGOF_FC, saisie=unique("+Avant 14 SA", "Avant 8 SA", "Avant 22 SA", "Avant 28 SA")))
C(Carte("cg-c-fc3", "024-02", "prises-en-charge", "Contrôle après fausse couche", "unique", 3,
    "Fausse couche traitée médicalement : délai du contrôle ?",
    ["7 à 14 jours"],
    ["Vacuité", "Suivi"],
    "Suivi",
    "Après traitement médical ou expectative, un contrôle à 7 à 14 jours (clinique, échographie ou hCG) vérifie la vacuité utérine.",
    CNGOF_FC, saisie=unique("+7 à 14 jours", "24 heures", "3 mois", "6 mois")))
C(Carte("cg-c-fc4", "024-02", "seuils", "Fausses couches répétées", "unique", 3,
    "Fausses couches précoces répétées : définition ?",
    ["Au moins 3 consécutives"],
    ["Bilan", "Récidive"],
    "Définition",
    "Les fausses couches précoces répétées sont définies par au moins 3 fausses couches consécutives avant 14 SA et justifient un bilan étiologique.",
    CNGOF_FC, saisie=unique("+Au moins 3 consécutives", "Au moins 2 non consécutives", "Au moins 5 en 10 ans", "Une après 35 ans")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("cg-p-pre1", "024-16", "prises-en-charge", "Après une prééclampsie", "multiple", 3,
    "Nouvelle grossesse après une prééclampsie : mesures à prévoir ?",
    ["Consultation préconceptionnelle", "Aspirine à faible dose dès 12 SA", "Surveillance renforcée"],
    ["Grossesse", "Tension"],
    "Prévention",
    "Après une prééclampsie : consultation préconceptionnelle, recherche d’HTA chronique ou de néphropathie, aspirine à faible dose idéalement dès 12 SA (avant 16 SA) jusqu’à 36 SA, surveillance renforcée.",
    CNGOF_HTA, saisie=multiple("+Consultation préconceptionnelle", "+Aspirine à faible dose dès 12 SA", "+Surveillance renforcée", "Régime sans sel strict", "Héparine curative dès le 1er trimestre")))
C(Carte("cg-p-pre2", "024-16", "seuils", "Aspirine et prééclampsie", "unique", 4,
    "Aspirine préventive de la prééclampsie : début idéal ?",
    ["Dès 12 SA"],
    ["Grossesse", "Antiagrégant"],
    "Délai",
    "L’aspirine à faible dose doit être débutée idéalement dès 12 SA et avant 16 SA, poursuivie jusqu’à 36 SA.",
    CNGOF_HTA, saisie=unique("+Dès 12 SA", "À 28 SA", "Au diagnostic d’HTA", "À 36 SA")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("cg-n2-hpp2", "024-05", "etiologies", "Causes d’HPP", "match", 3,
    "Situation et cause d’hémorragie du post-partum : appariez.",
    ["Appariement"],
    ["Accouchement", "Saignement"],
    "Étiologies",
    "Utérus mou au-dessus de l’ombilic : atonie utérine (cause principale). Placenta incomplet : rétention placentaire (révision utérine). Utérus bien contracté qui saigne : plaies de la filière génitale. Saignement incoagulable : troubles de la coagulation.",
    CNGOF_HPP, saisie=appariement(("Utérus mou", "Atonie utérine"), ("Placenta incomplet", "Rétention placentaire"), ("Utérus contracté qui saigne", "Plaie de la filière génitale"), ("Sang incoagulable", "Coagulopathie"))))
C(Carte("cg-n2-fie1", "024-23", "germes", "Fièvre et grossesse", "unique", 3,
    "Fièvre sans point d’appel pendant la grossesse : diagnostic à évoquer ?",
    ["Listériose"],
    ["Grossesse", "Fièvre"],
    "Orientation",
    "Toute fièvre pendant la grossesse sans point d’appel fait évoquer une listériose : hémocultures et amoxicilline probabiliste ; rechercher aussi des signes urinaires (pyélonéphrite) et une chorioamniotite (utérus douloureux, urgence obstétricale).",
    SPILF, saisie=unique("+Listériose", "Toxoplasmose", "Grippe saisonnière", "Rubéole")))
C(Carte("cg-n2-fie2", "024-24", "biologie", "Bilan de fièvre de la femme enceinte", "multiple", 3,
    "Fièvre pendant la grossesse : bilan initial ?",
    ["Hémocultures", "ECBU", "Bilan hépatique", "Échographie obstétricale"],
    ["Grossesse", "Bilan"],
    "Bilan",
    "Hémocultures (Listeria), ECBU, NFS, CRP, bilan hépatique, prélèvement vaginal, SARS-CoV-2 et sérologies orientées selon le contexte, enregistrement du rythme cardiaque fœtal et échographie.",
    SPILF, saisie=multiple("+Hémocultures", "+ECBU", "+Bilan hépatique", "+Échographie obstétricale", "Scanner abdominal de principe", "Ponction lombaire d’emblée")))
C(Carte("cg-n2-map1", "024-20", "imagerie", "Longueur du col", "match", 4,
    "Longueur du col en échographie et risque : appariez.",
    ["Appariement"],
    ["Grossesse", "Col"],
    "Seuils",
    "Col < 15 mm : risque élevé d’accouchement dans les 7 jours. Col < 25 mm : risque accru d’accouchement prématuré. Col > 25 mm : risque faible, valeur prédictive négative élevée. Bilan : température, CRP, ECBU, hémocultures si fièvre, enregistrement des contractions.",
    CNGOF_MAP, saisie=appariement(("Moins de 15 mm", "Accouchement probable sous 7 jours"), ("Moins de 25 mm", "Risque accru"), ("Plus de 25 mm", "Risque faible"))))

# --- couverture 2026-12 (vague 25) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("cg-s2-hta1", "024-08", "seuils", "HTA gravidique : définition", "truefalse", 2,
    "HTA gravidique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Tension"],
    "Définition",
    "HTA gravidique : PAS ≥ 140 et/ou PAD ≥ 90 mmHg à au moins 2 reprises, apparue après 20 SA, sans protéinurie ni autre atteinte d’organe, chez une femme non hypertendue préexistante ; régresse après l’accouchement. Sévère si PAS ≥ 160 ou PAD ≥ 110 mmHg.",
    CNGOF_HTA, saisie=vrai_faux("V Après 20 SA | Avant 12 SA", "V Sévère si PAS ≥ 160 | Sévère si PAS ≥ 200", "V Régresse après l’accouchement | Persiste à vie en règle")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("cg-w2-cpl1", "024-11", "complications", "Complications de l’HTA gravidique", "multiple", 3,
    "Complications maternelles de la pré-éclampsie ?",
    ["HELLP syndrome", "Éclampsie", "Hématome rétroplacentaire", "Œdème aigu pulmonaire"],
    ["Grossesse", "Hypertension"],
    "Sévérité",
    "Complications maternelles de l’HTA gravidique : éclampsie, HELLP syndrome (hémolyse, cytolyse, thrombopénie ; douleur épigastrique en barre, hématome sous-capsulaire du foie menaçant de rupture), hématome rétroplacentaire, œdème aigu pulmonaire, insuffisance rénale, CIVD, AVC. Fœtales : RCIU, mort fœtale, prématurité induite. Le HELLP est un critère de sévérité imposant souvent l’extraction fœtale.",
    CNGOF_HTA, saisie=multiple("+HELLP syndrome", "+Éclampsie", "+Hématome rétroplacentaire", "+Œdème aigu pulmonaire", "Diabète gestationnel", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("cg-x2-hpp2", "024-07", "seuils", "Dose d’ocytocine prophylactique", "unique", 2,
    "Délivrance dirigée : dose d’ocytocine ?",
    ["5 à 10 UI"],
    ["Accouchement", "Utérus"],
    "Dose",
    "Délivrance dirigée : 5 à 10 UI d’ocytocine en IV lente (ou IM) au dégagement de l’épaule antérieure ou juste après l’expulsion.",
    CNGOF_HPP, saisie=unique("+5 à 10 UI", "40 UI en bolus rapide", "0,5 UI", "100 UI")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("cg-z2-pe1", "024-16", "prises-en-charge", "Bilan après prééclampsie", "multiple", 2,
    "Après une prééclampsie : bilan à distance ?",
    ["Recherche d’HTA chronique", "Protéinurie", "Anticorps antiphospholipides"],
    ["Grossesse", "Tension"],
    "Bilan",
    "Après une prééclampsie : bilan à distance (vers 3 mois) recherchant une HTA chronique, une néphropathie (protéinurie, créatinine), un SAPL ou une thrombophilie selon la gravité ; consultation préconceptionnelle ; aspirine à faible dose avant 16 SA lors de la grossesse suivante ; risque cardiovasculaire augmenté à long terme.",
    CNGOF_HTA, saisie=multiple("+Recherche d’HTA chronique", "+Protéinurie", "+Anticorps antiphospholipides", "Caryotype du couple", "IRM cérébrale")))
C(Carte("cg-z2-fev1", "024-23", "signes", "Gravité d’une fièvre pendant la grossesse", "multiple", 2,
    "Femme enceinte fébrile : signes de gravité ?",
    ["Contractions utérines", "Anomalies du rythme cardiaque fœtal", "Marbrures"],
    ["Grossesse", "Fièvre"],
    "Gravité",
    "Gravité : sepsis (hypotension, marbrures, tachycardie), contractions utérines (menace d’accouchement prématuré), anomalies du rythme cardiaque fœtal, utérus douloureux (chorioamniotite : urgence obstétricale). Rechercher aussi des signes urinaires. Fièvre isolée : hémocultures et amoxicilline probabiliste (listériose).",
    CNGOF, saisie=multiple("+Contractions utérines", "+Anomalies du rythme cardiaque fœtal", "+Marbrures", "Nausées matinales", "Fièvre isolée bien tolérée")))
C(Carte("cg-z2-hpp1", "024-05", "sante-publique", "Poids de l’hémorragie du post-partum", "unique", 2,
    "Hémorragie du post-partum : place dans la mortalité maternelle ?",
    ["Première cause évitable"],
    ["Accouchement", "Saignement"],
    "Mortalité",
    "L’hémorragie du post-partum (pertes ≥ 500 mL dans les 24 heures suivant l’accouchement, quelle que soit la voie) est la première cause de mortalité maternelle évitable en France ; cause principale : atonie utérine (utérus mou au-dessus de l’ombilic).",
    CNGOF_HPP, saisie=unique("+Première cause évitable", "Cause rarissime", "Cause marginale aujourd’hui", "Cause sans décès")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("cg-a3-rh1", "024-01", "prises-en-charge", "Métrorragies et rhésus négatif", "unique", 1,
    "Rh négatif, métrorragies du 1er trimestre : délai des anti-D ?",
    ["72 heures"],
    ["Rhésus", "Prévention"],
    "Délai",
    "Femme Rh négatif avec métrorragies du premier trimestre : injection d’immunoglobulines anti-D dans les 72 heures pour prévenir l’allo-immunisation fœto-maternelle ; examen au spéculum, toucher vaginal, échographie, βhCG ; GEU à éliminer en priorité.",
    CNGOF, saisie=unique("+72 heures", "7 jours", "15 jours après le saignement", "À la consultation du 4e mois")))
C(Carte("cg-a3-map1", "024-20", "prises-en-charge", "Bilan de MAP : infection", "multiple", 2,
    "Menace d’accouchement prématuré : examens du bilan ?",
    ["Échographie du col", "ECBU", "Prélèvement vaginal"],
    ["Contractions", "Prématurité"],
    "Bilan",
    "Bilan de MAP : échographie endovaginale du col (valeur prédictive négative élevée), enregistrement des contractions et du RCF, ECBU, prélèvement vaginal, NFS-CRP, hémocultures si fièvre.",
    CNGOF_MAP, saisie=multiple("+Échographie du col", "+ECBU", "+Prélèvement vaginal", "Coloscopie diagnostique", "Amniocentèse diagnostique")))
C(Carte("cg-a3-fc1", "024-02", "prises-en-charge", "Fausse couche : contrôle de vacuité", "unique", 2,
    "Fausse couche traitée par misoprostol : but du contrôle à 7-14 jours ?",
    ["Vérifier la vacuité utérine"],
    ["Expectative", "Médical"],
    "Contrôle",
    "Fausse couche précoce (perte d’une grossesse intra-utérine avant 14 SA) : trois options (expectative, misoprostol, aspiration) ; contrôle à 7-14 jours qui vérifie la vacuité utérine. Fausses couches précoces répétées (≥ 3 consécutives) : bilan étiologique.",
    CNGOF_FC, saisie=unique("+Vérifier la vacuité utérine", "Doser la progestérone plasmatique", "Rechercher une thrombophilie héréditaire", "Programmer une hystéroscopie")))
C(Carte("cg-a3-fiev1", "024-24", "biologie", "Fièvre en grossesse : sérologies", "truefalse", 2,
    "Fièvre pendant la grossesse : bilan, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Grossesse"],
    "Bilan",
    "Bilan d’une fièvre en grossesse : hémocultures avec recherche de Listeria, ECBU, NFS-CRP, prélèvement vaginal ; sérologies orientées selon le contexte ; amoxicilline probabiliste si fièvre isolée sans point d’appel.",
    SPILF, saisie=vrai_faux("V Hémocultures avec Listeria | Hémocultures si fièvre > 7 jours", "V ECBU | ECBU si brûlures mictionnelles", "V Sérologies selon le contexte | Ponction lombaire d’emblée")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("cg-b3-pes1", "024-12", "signes", "Prééclampsie sévère : critères biologiques", "multiple", 2,
    "Prééclampsie : critères biologiques de sévérité ?",
    ["Thrombopénie < 100 000/mm³", "Créatinine élevée", "Cytolyse hépatique"],
    ["Grossesse", "Hypertension"],
    "Sévérité",
    "Prééclampsie sévère : PA ≥ 160/110, atteinte rénale (oligurie, créatinine élevée), OAP, douleur épigastrique en barre, céphalées persistantes, troubles visuels, éclampsie, HELLP, thrombopénie < 100 000/mm³, cytolyse ; la protéinurie massive n’est plus un critère de sévérité, contrairement aux anciennes définitions.",
    CNGOF_HTA, saisie=multiple("+Thrombopénie < 100 000/mm³", "+Créatinine élevée", "+Cytolyse hépatique", "Protéinurie massive isolée", "Hyperuricémie modérée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("cg-c3-col1", "024-22", "prises-en-charge", "Col court : progestérone", "unique", 2,
    "Grossesse unique, col ≤ 25 mm entre 16 et 24 SA, asymptomatique : prévention ?",
    ["Progestérone vaginale"],
    ["Prématurité", "Col"],
    "Col",
    "Prévention de la prématurité : arrêt du tabac, aménagement du travail ; grossesse unique asymptomatique avec col ≤ 25 mm entre 16 et 24 SA : progestérone vaginale ; cerclage selon antécédents de fausses couches tardives ou d’accouchements prématurés.",
    CNGOF_MAP, saisie=unique("+Progestérone vaginale", "Repos strict au lit", "Tocolyse au long cours", "Cerclage d’emblée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("cg-d3-htag1", "024-08", "maladies", "HTA gravidique : définition", "truefalse", 2,
    "Définition de l’HTA gravidique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Pression"],
    "Définition",
    "HTA gravidique : PAS ≥ 140 et/ou PAD ≥ 90 mmHg après 20 SA, chez une femme non hypertendue préexistante, sans protéinurie ni autre atteinte d’organe, disparaissant avant 6 semaines du post-partum ; prééclampsie : HTA + protéinurie ≥ 0,3 g/24 h (ou rapport ≥ 30 mg/mmol) ou atteinte d’organe.",
    CNGOF_HTA, saisie=vrai_faux("V Après 20 SA | Avant 20 SA", "V Sans protéinurie | Avec protéinurie", "F HTA connue avant la grossesse | Femme non hypertendue avant")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("cg-e3-comp1", "024-11", "complications", "Prééclampsie : complications fœtales", "multiple", 2,
    "Prééclampsie : complications fœtales ?",
    ["Retard de croissance intra-utérin", "Mort fœtale in utero", "Prématurité induite"],
    ["Grossesse", "Placenta"],
    "Complications",
    "Complications de la prééclampsie : maternelles (éclampsie, HELLP syndrome, hématome sous-capsulaire du foie, HRP, OAP, insuffisance rénale aiguë, CIVD, AVC) et fœtales (retard de croissance intra-utérin, oligoamnios, hypoxie, mort fœtale in utero, prématurité induite).",
    CNGOF_HTA, saisie=multiple("+Retard de croissance intra-utérin", "+Mort fœtale in utero", "+Prématurité induite", "Macrosomie", "Hydramnios")))
C(Carte("cg-e3-anti1", "024-13", "medicaments", "HTA gravidique : antihypertenseurs", "multiple", 2,
    "Grossesse : antihypertenseurs contre-indiqués ?",
    ["IEC", "Antagonistes des récepteurs de l’angiotensine II", "Aliskiren"],
    ["Grossesse", "Pression artérielle"],
    "Contre-indiqués",
    "Antihypertenseurs pendant la grossesse : autorisés : labétalol, nicardipine, nifédipine, alpha-méthyldopa ; contre-indiqués : IEC, ARA2 et inhibiteurs de la rénine (fœtopathie rénale aux 2e et 3e trimestres), diurétiques déconseillés (aggravent l’hypovolémie) ; repos strict au lit non recommandé ; sulfate de magnésium pour prévenir l’éclampsie.",
    CNGOF_HTA, saisie=multiple("+IEC", "+Antagonistes des récepteurs de l’angiotensine II", "+Aliskiren", "Labétalol", "Nicardipine")))
C(Carte("cg-e3-map1", "024-18", "signes", "MAP : cervicométrie", "unique", 2,
    "Menace d’accouchement prématuré : examen évaluant le risque ?",
    ["Mesure échographique de la longueur cervicale"],
    ["Grossesse", "Col"],
    "Examen",
    "Menace d’accouchement prématuré : contractions utérines régulières et douloureuses associées à des modifications cervicales, entre 22 et 36 SA + 6 jours ; échographie du col par voie endovaginale (longueur cervicale < 25 mm : risque élevé), test à la fibronectine selon le contexte ; bilan infectieux (ECBU, prélèvement vaginal).",
    CNGOF_MAP, saisie=unique("+Mesure échographique de la longueur cervicale", "Doppler ombilical", "Cardiotocographie isolée sans examen du col", "Amniocentèse pour test de maturité pulmonaire")))
C(Carte("cg-e3-bil1", "024-10", "biologie", "Prééclampsie : rapport sFlt-1/PlGF", "truefalse", 3,
    "Rapport sFlt-1/PlGF dans la prééclampsie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Biomarqueur"],
    "Rapport",
    "HTA gravidique : bilan maternel (NFS plaquettes, transaminases, créatinine, uricémie, protéinurie, haptoglobine, LDH si HELLP) et fœtal (biométrie, Doppler ombilical et cérébral, liquide amniotique, RCF) ; le rapport sFlt-1/PlGF bas (≤ 38) a une excellente valeur prédictive négative à court terme (1 semaine) ; élevé, il oriente vers une prééclampsie.",
    CNGOF_HTA, saisie=vrai_faux("V Bas : prééclampsie peu probable | Bas : prééclampsie certaine", "V Bonne valeur prédictive négative | Bonne valeur prédictive positive à 6 mois", "F Remplace la protéinurie | Complète la protéinurie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("cg-f3-pyel1", "024-23", "signes", "Pyélonéphrite gravidique", "unique", 2,
    "Femme enceinte fébrile, douleur lombaire droite : diagnostic ?",
    ["Pyélonéphrite aiguë"],
    ["Grossesse", "Fièvre"],
    "Diagnostic",
    "Fièvre pendant la grossesse : pyélonéphrite aiguë (douleur lombaire, signes urinaires, souvent droite), chorioamniotite (rupture des membranes, utérus douloureux, tachycardie fœtale), listériose (fièvre isolée : hémocultures et amoxicilline), grippe, appendicite ; gravité : sepsis, contractions, anomalies du rythme cardiaque fœtal.",
    CNGOF, saisie=unique("+Pyélonéphrite aiguë", "Chorioamniotite", "Listériose", "Hématome rétroplacentaire")))
C(Carte("cg-f3-prev1", "024-16", "prises-en-charge", "Antécédent d’HRP : prévention", "truefalse", 2,
    "Grossesse après prééclampsie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Récidive"],
    "Prévention",
    "Après une prééclampsie : bilan à distance (HTA chronique, néphropathie, SAPL selon contexte), consultation préconceptionnelle, aspirine 100-160 mg le soir débutée avant 16 SA (idéalement dès 12 SA) jusqu’à 35-36 SA, surveillance tensionnelle et biologique rapprochée, risque cardiovasculaire maternel accru à long terme.",
    CNGOF_HTA, saisie=vrai_faux("V Aspirine débutée avant 16 SA | Aspirine débutée après 28 SA", "V Risque cardiovasculaire maternel accru à long terme | Risque maternel inchangé à long terme", "F Aspirine poursuivie jusqu’à l’accouchement | Aspirine arrêtée vers 35-36 SA")))
C(Carte("cg-f3-t1a", "024-01", "etiologies", "Métrorragies du 1er trimestre : causes", "match", 2,
    "Métrorragies du premier trimestre et diagnostic : appariez.",
    ["Appariement"],
    ["Obstétrique", "Saignement"],
    "Causes",
    "Hémorragie du premier trimestre : fausse couche spontanée (sac intra-utérin, activité cardiaque absente ou expulsion), grossesse extra-utérine (utérus vide, hCG > seuil de discrimination, douleur latéralisée), môle hydatiforme (hCG très élevées, aspect en flocons de neige), décollement trophoblastique (hématome, embryon vivant) ; Rhésus négatif : anti-D dans les 72 h.",
    CNGOF, saisie=appariement(("Utérus vide et douleur latéralisée", "Grossesse extra-utérine"), ("hCG très élevées et images en flocons de neige", "Môle hydatiforme"), ("Hématome avec embryon vivant", "Décollement trophoblastique"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("cg-g3-hpp1", "024-05", "prises-en-charge", "HPP : premiers gestes", "order", 2,
    "Hémorragie du post-partum par atonie : ordre des premiers gestes.",
    ["Ordre"],
    ["Accouchement", "Hémorragie"],
    "Gestes",
    "Hémorragie du post-partum : appel à l’aide, quantification (sac de recueil), deux voies veineuses, révision utérine ou délivrance artificielle si placenta non délivré, massage utérin, sondage vésical, ocytocine, examen sous valves de la filière ; si échec à 15-30 min : sulprostone ; puis embolisation ou chirurgie.",
    CNGOF_HPP, saisie=ordre("Délivrance artificielle ou révision utérine", "Massage utérin et ocytocine", "Sulprostone si échec", "Embolisation ou chirurgie")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("cg-h3-geu1", "024-03", "prises-en-charge", "GEU : critères du méthotrexate", "multiple", 2,
    "GEU : critères permettant le méthotrexate ?",
    ["β-hCG < 5 000 UI/L", "Hématosalpinx < 4 cm", "Patiente compliante"],
    ["Grossesse", "Trompe"],
    "Méthotrexate",
    "GEU : méthotrexate si patiente stable et compliante, β-hCG < 5 000 UI/L, hématosalpinx < 4 cm ; chirurgie en urgence (salpingectomie) si instable ; prévention de l’allo-immunisation Rh.",
    CNGOF, saisie=multiple("+β-hCG < 5 000 UI/L", "+Hématosalpinx < 4 cm", "+Patiente compliante", "Hémopéritoine de grande abondance", "Hémopéritoine abondant")))
C(Carte("cg-h3-geu2", "024-03", "prises-en-charge", "GEU instable : conduite", "unique", 2,
    "GEU avec patiente instable : traitement ?",
    ["Chirurgie en urgence (salpingectomie)"],
    ["Grossesse", "Choc"],
    "Instabilité",
    "GEU chez une patiente instable : chirurgie en urgence, le plus souvent salpingectomie ; prévention de l’allo-immunisation Rh si rhésus négatif.",
    CNGOF, saisie=unique("+Chirurgie en urgence (salpingectomie)", "Méthotrexate intramusculaire en dose unique", "Abstention surveillée avec dosages répétés", "Méthotrexate in situ sous échoguidage")))
C(Carte("cg-h3-map1b", "024-22", "prises-en-charge", "Prévention de la prématurité", "multiple", 2,
    "Prévention de la prématurité : mesures ?",
    ["Arrêt du tabac", "Progestérone vaginale si col ≤ 25 mm", "Cerclage selon les antécédents"],
    ["Grossesse", "Col"],
    "Prévention",
    "Prévention de la prématurité : arrêt du tabac, aménagement du travail ; dépistage et traitement de la vaginose chez les femmes à risque ; progestérone vaginale si grossesse unique asymptomatique avec col ≤ 25 mm entre 16 et 24 SA ; cerclage selon antécédents de fausses couches tardives.",
    CNGOF, saisie=multiple("+Arrêt du tabac", "+Progestérone vaginale si col ≤ 25 mm", "+Cerclage selon les antécédents", "Repos strict au lit prolongé", "Alitement de plusieurs mois")))
C(Carte("cg-h3-fc1", "024-02", "prises-en-charge", "Fausse couche précoce : conduite", "multiple", 2,
    "Fausse couche précoce : principes de prise en charge ?",
    ["Options choisies avec la patiente", "Soutien psychologique", "Bilan si fausses couches répétées"],
    ["Grossesse", "Échographie"],
    "Fausse couche",
    "Fausse couche précoce : diagnostic échographique (embryon de longueur cranio-caudale ≥ 7 mm sans activité cardiaque) ; trois options choisies avec la patiente : expectative, misoprostol, aspiration ; prévention de l’allo-immunisation si rhésus négatif selon le terme ; soutien psychologique ; fausses couches précoces répétées (≥ 3) : bilan étiologique.",
    CNGOF, saisie=multiple("+Options choisies avec la patiente", "+Soutien psychologique", "+Bilan si fausses couches répétées", "Cerclage en urgence", "Repos strict au lit")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("cg-i3-fiev1", "024-24", "prises-en-charge", "Fièvre pendant la grossesse : bilan", "multiple", 2,
    "Fièvre pendant la grossesse : bilan et conduite ?",
    ["Hémocultures à la recherche de Listeria", "Rythme cardiaque fœtal", "Amoxicilline si fièvre sans point d’appel"],
    ["Grossesse", "Fièvre"],
    "Bilan",
    "Fièvre pendant la grossesse : hémocultures (listériose), ECBU, prélèvement vaginal, NFS-CRP, sérologies orientées, test SARS-CoV-2 selon contexte ; enregistrement du rythme cardiaque fœtal ; amoxicilline probabiliste si fièvre isolée sans point d’appel.",
    CNGOF, saisie=multiple("+Hémocultures à la recherche de Listeria", "+Rythme cardiaque fœtal", "+Amoxicilline si fièvre sans point d’appel", "Aspirine à forte dose", "Ibuprofène systématique")))
C(Carte("cg-i3-hta1", "024-13", "medicaments", "HTA gravidique : traitement", "truefalse", 3,
    "HTA pendant la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Tension"],
    "Traitement",
    "Antihypertenseurs pendant la grossesse : traitement obligatoire si PAS ≥ 160 ou PAD ≥ 110 ; utilisables : labétalol, nicardipine, nifédipine, alpha-méthyldopa ; IEC/ARA2 contre-indiqués ; éviter une baisse trop forte qui diminue la perfusion placentaire ; le repos strict n’est pas recommandé (risque thromboembolique sans bénéfice démontré) ; sulfate de magnésium IV pour prévenir l’éclampsie dans la prééclampsie sévère avec signes neurologiques.",
    CNGOF_HTA, saisie=vrai_faux("V Repos strict non recommandé | Repos strict au lit recommandé", "V Traitement si PAS ≥ 160 | Traitement seulement si PAS ≥ 200", "F IEC utilisables pendant la grossesse | IEC contre-indiqués pendant la grossesse")))
C(Carte("cg-i3-pes1", "024-12", "signes", "Prééclampsie sévère : critères", "multiple", 3,
    "Prééclampsie sévère : critères de sévérité ?",
    ["Douleur épigastrique en barre", "Troubles visuels", "Oligurie"],
    ["Grossesse", "Tension"],
    "Sévérité",
    "Prééclampsie sévère : HTA sévère (≥ 160/110), atteinte rénale (oligurie, créatinine élevée), douleur épigastrique en barre persistante, troubles visuels, céphalées, réflexes vifs, OAP, HELLP, éclampsie, hématome rétroplacentaire, retentissement fœtal ; la protéinurie massive n’est plus un critère de sévérité dans les recommandations de 2020, contrairement aux anciennes définitions.",
    CNGOF_HTA, saisie=multiple("+Douleur épigastrique en barre", "+Troubles visuels", "+Oligurie", "Protéinurie > 5 g/24 h isolée", "Œdèmes des membres inférieurs isolés")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("cg-j3-hpp1", "024-07", "prises-en-charge", "Prévention de l’HPP", "truefalse", 2,
    "Prévention de l’hémorragie du post-partum : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Accouchement", "Sang"],
    "Prévention",
    "Prévention : identification des facteurs de risque (grossesse multiple, travail long, macrosomie, antécédent d’HPP), délivrance dirigée (5 à 10 UI d’ocytocine IV lente au dégagement de l’épaule antérieure), vérification de la complétude placentaire et du globe utérin, surveillance de 2 heures en salle de naissance dans les suites immédiates.",
    CNGOF_HPP, saisie=vrai_faux("V Délivrance dirigée par ocytocine | Délivrance dirigée par méthylergométrine", "V Surveillance 2 heures en salle de naissance | Surveillance 30 minutes en salle de naissance", "F Travail long sans lien avec l’HPP | Travail long : facteur de risque d’HPP")))
C(Carte("cg-j3-map1", "024-18", "maladies", "Menace d’accouchement prématuré", "truefalse", 2,
    "Menace d’accouchement prématuré : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Col"],
    "MAP",
    "MAP : contractions utérines régulières et douloureuses associées à des modifications cervicales au toucher vaginal, entre 22 et 37 SA ; échographie du col par voie endovaginale (col court = risque élevé), test à la fibronectine selon le contexte ; bilan infectieux : ECBU, prélèvement vaginal, NFS, CRP.",
    CNGOF_MAP, saisie=vrai_faux("V Contractions avec modifications cervicales | Contractions isolées sans modification du col", "V Échographie endovaginale du col | Échographie abdominale du col en référence", "F Bilan infectieux inutile | Bilan infectieux systématique")))
C(Carte("cg-j3-mapfr1", "024-19", "etiologies", "MAP : facteurs de risque", "multiple", 2,
    "Menace d’accouchement prématuré : facteurs de risque ?",
    ["Hydramnios", "Malformation utérine", "Infection urinaire"],
    ["Grossesse", "Col"],
    "Facteurs",
    "Facteurs de risque : antécédent d’accouchement prématuré, âges extrêmes, travail pénible, tabac, grossesse multiple, hydramnios, malformation utérine, métrorragies, infection urinaire, chorioamniotite, vaginose.",
    CNGOF_MAP, saisie=multiple("+Hydramnios", "+Malformation utérine", "+Infection urinaire", "Oligoamnios du terme", "Grossesse unique sans antécédent")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("cg-k3-htag1", "024-14", "prises-en-charge", "HTA gravidique : surveillance", "truefalse", 2,
    "Surveillance d’une HTA gravidique non sévère : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Tension"],
    "Surveillance",
    "HTA gravidique non sévère : prise en charge souvent ambulatoire (auto-mesure possible, sage-femme à domicile) ; surveillance maternelle : PA, protéinurie à la bandelette, signes fonctionnels (céphalées, troubles visuels, barre épigastrique), bilan biologique ; surveillance fœtale : mouvements actifs fœtaux, biométries et doppler, RCF.",
    CNGOF_HTA, saisie=vrai_faux("V Ambulatoire possible | Hospitalisation requise en règle", "V Protéinurie à la bandelette | Protéinurie inutile", "F Mouvements actifs fœtaux sans intérêt | Mouvements actifs fœtaux surveillés")))
C(Carte("cg-k3-htafr1", "024-09", "seuils", "HTA gravidique : fréquence et facteurs", "truefalse", 2,
    "HTA de la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Tension"],
    "Fréquence",
    "L’HTA concerne 5 à 10 % des grossesses, la prééclampsie environ 1 à 2 % ; facteurs de risque : antécédent de prééclampsie, primiparité, âge ≥ 40 ans, obésité, HTA chronique, maladie rénale chronique, diabète, grossesse multiple, FIV avec don d’ovocytes.",
    CNGOF_HTA, saisie=vrai_faux("V HTA dans 5 à 10 % des grossesses | HTA dans 30 % des grossesses", "V Prééclampsie environ 1 à 2 % | Prééclampsie environ 20 %", "F Don d’ovocytes protecteur | Don d’ovocytes : facteur de risque")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("cg-m3-fie1", "024-23", "etiologies", "Fièvre pendant la grossesse", "truefalse", 2,
    "Fièvre pendant la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Fièvre"],
    "Orientation",
    "Toute fièvre pendant la grossesse sans point d’appel fait évoquer une listériose : hémocultures et amoxicilline probabiliste ; rechercher aussi des signes urinaires (pyélonéphrite, cause la plus fréquente) ; la chorioamniotite survient souvent après rupture des membranes : utérus douloureux, liquide teinté ou fétide, tachycardie fœtale : urgence obstétricale ; la fièvre peut déclencher une menace d’accouchement prématuré.",
    CNGOF, saisie=vrai_faux("V Fièvre isolée : listériose à évoquer | Fièvre isolée : surveillance sans antibiotique", "V Amoxicilline probabiliste | Fluoroquinolone probabiliste", "F Chorioamniotite : utérus souple indolore | Chorioamniotite : utérus douloureux")))
C(Carte("cg-m3-map1", "024-20", "biologie", "Menace d’accouchement prématuré : bilan", "truefalse", 2,
    "Bilan d’une menace d’accouchement prématuré : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Col"],
    "Bilan",
    "Bilan d’une MAP : température, enregistrement des contractions et du rythme cardiaque fœtal, échographie du col (longueur ; < 15 mm : risque élevé d’accouchement dans les 7 jours ; > 25 mm : valeur prédictive négative élevée), présentation, biométries ; l’infection est la première cause à chercher : ECBU, prélèvement vaginal, NFS, CRP, hémocultures si fièvre.",
    CNGOF_MAP, saisie=vrai_faux("V Col < 15 mm : risque élevé à 7 jours | Col < 15 mm : risque nul à 7 jours", "V Infection : première cause à chercher | Infection : cause rare", "F Col > 25 mm : faible valeur prédictive négative | Col > 25 mm : valeur prédictive négative élevée")))
C(Carte("cg-m3-t1", "024-01", "prises-en-charge", "Hémorragie du premier trimestre", "truefalse", 2,
    "Métrorragies du premier trimestre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Saignement"],
    "Premier trimestre",
    "Hémorragie du premier trimestre : hCG, examen au spéculum et toucher vaginal, échographie pelvienne endovaginale (grossesse intra-utérine évolutive, fausse couche spontanée si activité cardiaque absente avec embryon ≥ 7 mm, grossesse extra-utérine, môle) ; groupe sanguin : femme Rh négatif avec métrorragies du premier trimestre : injection d’immunoglobulines anti-D dans les 72 heures pour prévenir l’allo-immunisation fœto-maternelle.",
    CNGOF, saisie=vrai_faux("V Anti-D dans les 72 heures | Anti-D dans les 3 semaines", "V Échographie endovaginale | Scanner pelvien", "F Anti-D chez la femme Rh positif | Anti-D chez la femme Rh négatif")))
C(Carte("cg-m3-hpp1", "024-05", "seuils", "Hémorragie du post-partum : définition", "truefalse", 2,
    "Définition de l’hémorragie du post-partum : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Accouchement", "Saignement"],
    "HPP",
    "L’hémorragie du post-partum : pertes sanguines ≥ 500 mL dans les 24 heures suivant l’accouchement quelle que soit la voie (sévère ≥ 1 000 mL) ; première cause de mortalité maternelle évitable en France ; atonie utérine (utérus mou au-dessus de l’ombilic) la plus fréquente ; utérus bien contracté qui saigne : examen sous valves de la filière (déchirure) ; deux voies veineuses, délivrance artificielle, révision utérine, ocytocine.",
    CNGOF_HPP, saisie=vrai_faux("V ≥ 500 mL dans les 24 heures | ≥ 200 mL dans les 24 heures", "V Quelle que soit la voie d’accouchement | Voie basse seulement", "F Utérus contracté qui saigne : atonie | Utérus contracté qui saigne : déchirure de la filière")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("cg-n3-fc1", "024-02", "prises-en-charge", "Fausse couche du 1er trimestre", "truefalse", 2,
    "Fausse couche du premier trimestre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Échographie"],
    "Fausse couche",
    "Diagnostic échographique : embryon de longueur cranio-caudale ≥ 7 mm sans activité cardiaque ou sac ≥ 25 mm sans embryon ; prise en charge : expectative, misoprostol ou aspiration ; prévention de l’allo-immunisation si rhésus négatif selon le terme ; un bilan étiologique (caryotype du couple, thrombophilie, utérus) n’est justifié qu’après des fausses couches à répétition (≥ 3).",
    CNGOF_FC, saisie=vrai_faux("V LCC ≥ 7 mm sans activité cardiaque | LCC ≥ 2 mm sans activité cardiaque", "V Rhésus négatif : prévention de l’allo-immunisation | Rhésus négatif : abstention", "F Bilan étiologique dès la première fausse couche | Bilan étiologique après fausses couches à répétition")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("cg-o3-map1", "024-20", "biologie", "Menace d’accouchement prématuré : bilan", "multiple", 2,
    "Menace d’accouchement prématuré : bilan initial ?",
    ["Enregistrement cardiotocographique", "Mesure échographique du col", "ECBU", "Prélèvement vaginal"],
    ["Grossesse", "Contractions"],
    "Bilan",
    "Bilan d’une MAP : enregistrement des contractions et du rythme cardiaque fœtal, échographie du col (longueur cervicale), échographie fœtale ; recherche d’une cause infectieuse : ECBU, prélèvement vaginal, CRP, NFS, hémocultures si fièvre ; recherche de rupture des membranes ; fibronectine fœtale selon les centres.",
    CNGOF_MAP, saisie=multiple("+Enregistrement cardiotocographique", "+Mesure échographique du col", "+ECBU", "+Prélèvement vaginal", "Amniocentèse d’emblée", "Hystérosalpingographie")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("cg-ov1-mult", "024-07", "etiologies", "Atonie utérine : terrain", "unique", 3,
    "Atonie utérine du post-partum : facteur de risque classique ?",
    ["Multiparité"],
    ["Surdistension", "Délivrance"],
    "Atonie",
    "Hémorragie du post-partum (au moins 500 mL dans les 24 heures) : l’atonie utérine en est la première cause ; facteurs de risque : surdistension utérine (grossesse multiple, macrosomie, hydramnios), multiparité, travail prolongé ou déclenché, chorioamniotite, antécédent d’HPP ; prévention par ocytocine au dégagement (délivrance dirigée).",
    CNGOF_HPP, saisie=unique("+Multiparité", "Oligoamnios", "Hypotrophie fœtale", "Âge maternel de 25 ans")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("cg-ov4-mtx1", "024-03", "prises-en-charge", "GEU non rompue : méthotrexate", "unique", 7,
    "GEU non rompue, hCG à {1 500|2 200|3 000} UI/L, stable : traitement de 1re intention ?",
    ["Méthotrexate IM"],
    ["hCG < 5 000 UI/L", "Pas d’hémopéritoine"],
    "Hémodynamique stable",
    "GEU non rompue, hémodynamique stable, sans hémopéritoine, hCG < 5 000 UI/L et suivi possible : méthotrexate en injection intramusculaire unique (1 mg/kg), surveillance de l’hCG jusqu’à négativation. Chirurgie (cœlioscopie) si rupture, instabilité, hCG élevée ou contre-indication ; abstention possible seulement si hCG < 1 000 UI/L et en baisse.",
    CNGOF, saisie=unique("+Méthotrexate IM", "Salpingectomie cœlioscopique", "Abstention et surveillance", "Misoprostol")))
C(Carte("cg-ov4-pp1", "024-04", "maladies", "Placenta prævia : saignement indolore", "unique", 4,
    "{28-36} SA, saignement rouge indolore, utérus souple, RCF normal : diagnostic ?",
    ["Placenta prævia"],
    ["Indolore", "Toucher vaginal proscrit"],
    "Utérus souple",
    "Placenta prævia : métrorragies de sang rouge, indolores, souvent récidivantes, utérus souple, bruits du cœur fœtal présents ; diagnostic par échographie, toucher vaginal proscrit. L’hématome rétroplacentaire donne une douleur brutale, une contracture utérine (utérus de bois) et une souffrance fœtale ; la rupture utérine survient surtout sur utérus cicatriciel pendant le travail.",
    CNGOF, saisie=unique("+Placenta prævia", "Hématome rétroplacentaire", "Rupture utérine", "Hémorragie de Benckiser")))
C(Carte("cg-ov4-da1", "024-06", "prises-en-charge", "HPP, placenta en place : délivrance artificielle", "unique", 5,
    "Accouchement voie basse, saignement de {600-900} mL, placenta non délivré : geste ?",
    ["Délivrance artificielle"],
    ["HPP", "Placenta en place"],
    "Placenta non délivré",
    "HPP (≥ 500 mL dans les 24 h) avec placenta non délivré : délivrance artificielle sous anesthésie, suivie d’une révision utérine, en même temps que l’ocytocine, le massage utérin, la pose de 2 voies veineuses et l’appel de l’équipe. Si le saignement persiste 15 à 30 min malgré l’ocytocine : sulprostone ; puis embolisation ou chirurgie (ligatures, hystérectomie) en cas d’échec.",
    CNGOF_HPP, saisie=unique("+Délivrance artificielle", "Embolisation artérielle", "Hystérectomie d’hémostase", "Sulprostone IV")))
C(Carte("cg-ov4-sulp1", "024-06", "medicaments", "HPP résistante à l’ocytocine : sulprostone", "unique", 5,
    "HPP par atonie, persistante {15-30} min malgré l’ocytocine : utérotonique ?",
    ["Sulprostone"],
    ["Prostaglandine", "2e ligne"],
    "Échec de l’ocytocine",
    "HPP par atonie persistant 15 à 30 min malgré l’ocytocine : sulprostone en perfusion IV (prostaglandine E2), sous surveillance cardiovasculaire, avec acide tranexamique et réanimation. Le misoprostol n’est pas recommandé en traitement de l’HPP en France ; nicardipine et atosiban sont des tocolytiques (relâchent l’utérus). Échec : embolisation ou chirurgie.",
    CNGOF_HPP, saisie=unique("+Sulprostone", "Misoprostol", "Nicardipine", "Atosiban")))
C(Carte("cg-ov4-pe1", "024-08", "maladies", "Prééclampsie : HTA et protéinurie", "unique", 4,
    "{24-34} SA, PA {142-155}/{91-99} mmHg, protéinurie {0,4-1,5} g/j : diagnostic ?",
    ["Prééclampsie"],
    ["Après 20 SA", "Protéinurie ≥ 0,3 g/24 h"],
    "Protéinurie",
    "Prééclampsie : HTA gravidique (PAS ≥ 140 et/ou PAD ≥ 90 mmHg après 20 SA) associée à une protéinurie ≥ 0,3 g/24 h (ou rapport protéinurie/créatininurie ≥ 30 mg/mmol). HTA gravidique isolée : sans protéinurie ; HTA chronique : avant 20 SA ou préexistante ; éclampsie : crise convulsive. Rechercher les signes de sévérité (PAS ≥ 160, PAD ≥ 110, signes neurologiques, barre épigastrique, biologie).",
    CNGOF_HTA, saisie=unique("+Prééclampsie", "HTA gravidique", "HTA chronique", "Éclampsie")))
C(Carte("cg-ov4-iec1", "024-13", "medicaments", "Grossesse sous IEC : relais", "unique", 5,
    "HTA sous {ramipril|périndopril}, grossesse de {5-8} SA : conduite ?",
    ["Relais par labétalol"],
    ["Fœtotoxicité", "Antihypertenseur autorisé"],
    "Alpha et bêtabloquant",
    "IEC et ARA2 sont contre-indiqués pendant la grossesse (fœtotoxicité rénale aux 2e et 3e trimestres, oligoamnios) : relais dès la découverte de la grossesse par labétalol, nicardipine ou méthyldopa. Diurétiques évités car ils aggravent l’hypovolémie.",
    CNGOF_HTA, saisie=unique("+Relais par labétalol", "Poursuite de l’IEC", "Relais par un ARA2", "Relais par thiazidique")))
C(Carte("cg-ov4-cort1", "024-21", "prises-en-charge", "MAP avant 34 SA : corticothérapie", "unique", 5,
    "{32-33} SA, contractions régulières, col à {12-18} mm : traitement à visée fœtale ?",
    ["Bétaméthasone"],
    ["Maturation pulmonaire", "Avant 34 SA"],
    "Maturation pulmonaire",
    "MAP avant 34 SA : corticothérapie anténatale par bétaméthasone (2 injections IM à 24 h d’intervalle) pour réduire détresse respiratoire, hémorragie intraventriculaire et mortalité néonatales ; tocolyse de 48 h (atosiban ou nifédipine) pour la permettre. Sulfate de magnésium pour la neuroprotection seulement si naissance imminente avant 32 SA. Pas de progestérone ni d’antibiotique en traitement de la MAP à membranes intactes.",
    CNGOF_MAP, saisie=unique("+Bétaméthasone", "Sulfate de magnésium", "Progestérone vaginale", "Amoxicilline")))
C(Carte("cg-ov4-pna1", "024-25", "medicaments", "Pyélonéphrite gravidique : C3G injectable", "unique", 7,
    "Grossesse de {20-32} SA, {38,5-39,5} °C, douleur lombaire {droite|gauche} : antibiothérapie probabiliste ?",
    ["C3G injectable"],
    ["Pyélonéphrite", "Voie parentérale"],
    "Douleur lombaire fébrile",
    "Pyélonéphrite aiguë gravidique : hospitalisation, ECBU et hémocultures, puis C3G injectable (céfotaxime ou ceftriaxone) en probabiliste, relais oral adapté à l’antibiogramme pour 10 à 14 jours au total, ECBU de contrôle puis mensuel jusqu’à l’accouchement. Fluoroquinolones évitées pendant la grossesse ; fosfomycine-trométamol réservée à la cystite ; amoxicilline-acide clavulanique seulement après l’antibiogramme.",
    SPILF, saisie=unique("+C3G injectable", "Amoxicilline-acide clavulanique", "Fosfomycine-trométamol", "Ciprofloxacine")))
C(Carte("cg-ov4-arr1", "024-02", "maladies", "Grossesse arrêtée : embryon ≥ 7 mm sans activité", "unique", 4,
    "{8-10} SA, embryon de {8-12} mm sans activité cardiaque : diagnostic ?",
    ["Grossesse arrêtée"],
    ["LCC ≥ 7 mm", "Pas d’activité cardiaque"],
    "LCC ≥ 7 mm",
    "Grossesse arrêtée (fausse couche précoce) : embryon de longueur craniocaudale ≥ 7 mm sans activité cardiaque, ou sac gestationnel ≥ 25 mm sans embryon, à l’échographie endovaginale. En dessous de ces seuils : grossesse de viabilité incertaine, échographie de contrôle à 7-14 jours. Prise en charge : expectative, misoprostol ou aspiration ; anti-D si Rhésus négatif.",
    CNGOF_FC, saisie=unique("+Grossesse arrêtée", "Grossesse extra-utérine", "Môle hydatiforme", "Grossesse de viabilité incertaine")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-024-01", "024-04", "prises-en-charge", "Hémorragie de grossesse", "unique", 5,
    "Placenta prævia recouvrant à 37 SA : mode d’accouchement ?",
    ["Césarienne programmée"],
    ["Orifice interne couvert", "Pas de saignement actuel"],
    "Prise en charge",
    "Un placenta recouvrant l’orifice interne interdit la voie basse : césarienne programmée, avec produits sanguins disponibles.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Césarienne programmée", "Voie basse déclenchée", "Voie basse spontanée", "Forceps")))
C(Carte("v70-024-02", "024-04", "signes", "Hémorragie de grossesse", "unique", 5,
    "Saignement fœtal à la rupture des membranes, RCF effondré : diagnostic ?",
    ["Hémorragie de Benckiser"],
    ["Saignement contemporain de la rupture", "Mère stable"],
    "Sémiologie",
    "La rupture d’un vaisseau prævia vide le fœtus de son sang : césarienne immédiate.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Hémorragie de Benckiser", "Placenta prævia", "Hématome rétroplacentaire", "Rupture utérine")))
C(Carte("v70-024-03", "024-22", "medicaments", "Prématurité", "unique", 5,
    "MAP à 28 SA : quel médicament accélère la maturation pulmonaire fœtale ?",
    ["Bétaméthasone"],
    ["Deux injections à 24 h", "Avant 34 SA"],
    "Traitement",
    "Deux injections IM de bétaméthasone à 24 h d’intervalle réduisent la maladie des membranes hyalines, les hémorragies intraventriculaires et la mortalité.",
    ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013"), saisie=unique("+Bétaméthasone", "Nifédipine", "Sulfate de magnésium", "Progestérone")))
C(Carte("v70-024-04", "024-25", "germes", "Fièvre et grossesse", "unique", 5,
    "Fièvre, syndrome grippal, consommation de fromage au lait cru chez une femme enceinte : germe ?",
    ["Listeria monocytogenes"],
    ["Hémocultures à prélever", "Risque de mort fœtale"],
    "Microbiologie",
    "La listériose donne une fièvre peu spécifique ; risque de fausse couche, de prématurité et d’infection néonatale. Traitement par amoxicilline.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Listeria monocytogenes", "Toxoplasma gondii", "Salmonella Typhi", "Streptocoque B")))
C(Carte("v70-024-05", "024-25", "prises-en-charge", "Fièvre et grossesse", "unique", 4,
    "Grossesse, bactériurie sans symptôme confirmée : conduite ?",
    ["Antibiotique adapté"],
    ["ECBU ≥ 10⁵/mL", "Aucun signe urinaire"],
    "Prise en charge",
    "Chez la femme enceinte, la bactériurie asymptomatique se traite : risque de pyélonéphrite et de prématurité.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Antibiotique adapté", "Abstention", "Échographie rénale seule", "Contrôle à un mois")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-024-06", "024-15", "medicaments", "HTA du post-partum", "unique", 7,
    "Hypertendue qui allaite : quel IEC est possible ?",
    ["Énalapril"],
    ["Faible passage dans le lait", "Enfant à terme"],
    "Traitement",
    "Bénazépril, captopril et quinapril sont aussi compatibles.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Énalapril", "Lisinopril", "Ramipril", "Périndopril")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-024-07", "024-04", "imagerie", "Métrorragies de la grossesse", "unique", 6,
    "Métrorragie du 3e trimestre : quel examen précède le toucher vaginal ?",
    ["Échographie"],
    ["Localiser le placenta", "Voie endovaginale prudente"],
    "Exploration",
    "Le toucher peut déclencher une hémorragie massive.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Échographie", "IRM du crâne", "Colposcopie", "Hystéroscopie")))
C(Carte("v70-024-08", "024-25", "medicaments", "Fièvre et grossesse", "unique", 7,
    "Listériose de la femme enceinte : quelle durée d’amoxicilline ?",
    ["3 à 4 semaines au total"],
    ["Amoxicilline", "Passage du placenta"],
    "Délai",
    "Prévention : fromages au lait cru, charcuterie, poisson fumé.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+3 à 4 semaines au total", "3 jours", "7 jours", "3 mois")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-024-09", "024-22", "prises-en-charge", "Prématurité", "unique", 7,
    "Cerclage programmé après plusieurs fausses couches tardives : à quel terme ?",
    ["12 à 14 SA"],
    ["Après l’échographie du premier trimestre", "Retrait vers 37 SA"],
    "Délai",
    "Chercher une infection avant de poser le fil.",
    ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013"), saisie=unique("+12 à 14 SA", "4 à 6 SA", "28 à 30 SA", "34 à 36 SA")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-024-10", "024-08", "maladies", "HTA gravidique", "unique", 7,
    "HTA découverte à 14 SA : comment la classer ?",
    ["HTA chronique"],
    ["Avant 20 SA", "Préexistante méconnue"],
    "Diagnostic",
    "Persiste après 12 semaines de post-partum.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+HTA chronique", "HTA gravidique", "Prééclampsie", "HELLP syndrome")))
C(Carte("v70-024-11", "024-08", "seuils", "HTA gravidique", "unique", 7,
    "HTA de la grossesse : à partir de quelle pression est-elle sévère ?",
    ["160/110 mmHg"],
    ["Traitement en urgence", "Risque d’AVC"],
    "Seuil",
    "Objectif : < 160/110 sans chute brutale.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+160/110 mmHg", "140/90 mmHg", "130/80 mmHg", "200/140 mmHg")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-024-12", "024-06", "medicaments", "Hémorragie du post-partum", "unique", 7,
    "Hémorragie du post-partum : quand l’acide tranexamique n’est-il plus utile ?",
    ["Après 3 heures"],
    ["1 g IV", "Étude WOMAN"],
    "Échéance",
    "Inefficace au-delà.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Après 3 heures", "Après 10 minutes", "Après 30 minutes", "Après 72 heures")))
C(Carte("v70-024-13", "024-10", "biologie", "Prééclampsie", "unique", 7,
    "Protéinurie de la grossesse : quel seuil sur 24 heures ?",
    ["≥ 0,3 g"],
    ["Ou rapport ≥ 30 mg/mmol", "ECBU négatif"],
    "Repère",
    "Bandelette : 1+ à confirmer.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+≥ 0,3 g", "≥ 0,03 g", "≥ 3 g", "≥ 10 g")))
C(Carte("v70-024-14", "024-11", "complications", "Prééclampsie", "unique", 7,
    "Prééclampsie : quel œdème viscéral grave ?",
    ["Œdème aigu du poumon"],
    ["Hypoalbuminémie", "Remplissage prudent"],
    "Complication",
    "Surtout en post-partum immédiat.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Œdème aigu du poumon", "Œdème de Quincke", "Œdème papillaire isolé", "Œdème osseux")))
C(Carte("v70-024-15", "024-12", "signes", "Prééclampsie", "unique", 7,
    "Prééclampsie : quels réflexes annoncent l’éclampsie ?",
    ["Vifs et diffusés"],
    ["Céphalées, acouphènes", "Sulfate de magnésium"],
    "Sémiologie",
    "Leur abolition : surdosage en magnésium.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Vifs et diffusés", "Lents à la décontraction", "Asymétriques", "Normaux")))
C(Carte("v70-024-16", "024-12", "biologie", "Prééclampsie", "unique", 7,
    "Prééclampsie : à partir de quel taux la thrombopénie est-elle sévère ?",
    ["< 100 G/L"],
    ["Contre-indique souvent la péridurale plus bas", "HELLP"],
    "Seuil",
    "Contrôler toutes les 6 à 12 heures.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+< 100 G/L", "< 150 G/L", "< 10 G/L", "< 400 G/L")))
C(Carte("v70-024-17", "024-14", "signes", "HTA gravidique", "unique", 7,
    "HTA gravidique isolée : quel objectif tensionnel sous traitement ?",
    ["Systolique 130 à 155"],
    ["Ne pas trop baisser", "Perfusion du placenta"],
    "Seuil",
    "Diastolique 80 à 105. Labétalol, nifédipine, nicardipine.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Systolique 130 à 155", "Systolique 165 à 175", "Systolique < 120", "Systolique < 180")))
C(Carte("v70-024-18", "024-15", "medicaments", "HTA du post-partum", "unique", 7,
    "Allaitement : quel antihypertenseur central éviter ?",
    ["Clonidine"],
    ["Passage dans le lait", "Baisse de lactation"],
    "Traitement",
    "Labétalol, nicardipine : possibles.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Clonidine", "Labétalol", "Nifédipine", "Nicardipine")))
C(Carte("v71-024-01", "024-25", "medicaments", "Grippe et grossesse", "unique", 5,
    "Grippe pendant la grossesse : quel antiviral donner ?",
    ["Oseltamivir"],
    ["Dès les premiers symptômes", "Terrain à risque"],
    "Antiviral",
    "La femme enceinte risque une forme grave. On traite sans attendre le résultat, au mieux dans les 48 heures.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Oseltamivir", "Aciclovir", "Ribavirine", "Ténofovir")))
C(Carte("v71-024-02", "024-25", "imagerie", "Fièvre et grossesse", "unique", 5,
    "Fièvre maternelle au troisième trimestre : quel enregistrement fœtal demander ?",
    ["Rythme cardiaque fœtal"],
    ["Tachycardie", "Bien-être fœtal"],
    "Examen",
    "Une tachycardie fœtale accompagne la fièvre maternelle et peut révéler une infection intra-utérine.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Rythme cardiaque fœtal", "Électroencéphalogramme fœtal", "IRM fœtale", "Amniocentèse")))
C(Carte("v71-024-03", "024-25", "germes", "Fièvre et grossesse", "unique", 7,
    "Enceinte, retour du Sénégal, fièvre : quelle infection éliminer le jour même ?",
    ["Paludisme"],
    ["Frottis et goutte épaisse", "Forme grave fréquente"],
    "Infection",
    "Le parasite s’accumule dans le placenta : anémie, mort fœtale, forme grave. L’artésunate s’utilise à tous les termes.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Paludisme", "Rubéole", "Toxoplasmose", "Coqueluche")))
C(Carte("v71-024-04", "024-07", "medicaments", "Césarienne", "unique", 7,
    "Césarienne : quel utérotonique à longue action prévient l’hémorragie ?",
    ["Carbétocine"],
    ["Injection unique", "Analogue de l’ocytocine"],
    "Médicament",
    "Une seule injection remplace la perfusion prolongée d’ocytocine. L’atosiban, lui, arrête les contractions.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Carbétocine", "Atosiban", "Nifédipine", "Mifépristone")))
C(Carte("v71-024-05", "024-07", "prises-en-charge", "Troisième phase du travail", "unique", 5,
    "Prévention de l’hémorragie du post-partum : que vérifier sur le placenta ?",
    ["Qu’il est complet"],
    ["Rétention", "Révision utérine"],
    "Contrôle",
    "Un cotylédon ou une membrane manquante impose une révision utérine.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Qu’il est complet", "Son poids exact", "Sa couleur", "Son groupe sanguin")))
C(Carte("v71-024-06", "024-25", "medicaments", "Listéria par prudence", "unique", 5,
    "Enceinte fébrile à 28 SA sans point d’appel : quel antibiotique d’attente ?",
    ["Amoxicilline"],
    ["Listériose", "Hémocultures avant"],
    "Antibiotique",
    "Les céphalosporines n’agissent pas sur Listeria. En cas d’allergie, on discute le cotrimoxazole.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Amoxicilline", "Azithromycine", "Ceftriaxone", "Doxycycline")))
C(Carte("v71-024-07", "024-25", "medicaments", "Antidouleurs et grossesse", "unique", 4,
    "Anti-inflammatoires : à partir de quel terme sont-ils interdits ?",
    ["24 SA"],
    ["Canal artériel", "Rein du fœtus"],
    "Terme",
    "Même une seule prise, ou un gel, peut fermer le canal artériel ou atteindre le rein du fœtus.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+24 SA", "12 SA", "32 SA", "37 SA")))
C(Carte("v71-024-08", "024-25", "medicaments", "Pyélonéphrite gravidique", "unique", 5,
    "Grossesse, 39 °C et douleur du flanc : quel antibiotique avant l’antibiogramme ?",
    ["C3G injectable"],
    ["Hospitalisation", "Échographie rénale"],
    "Antibiotique",
    "Un relais oral est guidé par l’antibiogramme, pour 10 à 14 jours au total.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+C3G injectable", "Fosfomycine orale", "Nitrofurantoïne", "Ciprofloxacine")))
C(Carte("v71-024-09", "024-25", "germes", "Aliments à risque", "unique", 3,
    "Rillettes, brie et saumon fumé : quelle bactérie redoute la femme enceinte ?",
    ["Listeria monocytogenes"],
    ["Pousse au réfrigérateur", "Hémocultures"],
    "Bactérie",
    "Elle se multiplie à 4 °C. La mère va plutôt bien, le fœtus est gravement menacé.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Listeria monocytogenes", "Salmonella Typhi", "Brucella", "Shigella")))
C(Carte("v71-024-10", "024-25", "medicaments", "Durée d’une listériose", "unique", 8,
    "Listériose confirmée à 26 SA : combien de temps donner l’amoxicilline ?",
    ["3 à 4 semaines"],
    ["Voie veineuse puis orale", "Avis spécialisé"],
    "Durée",
    "Le placenta est un réservoir. La gentamicine est souvent associée les premiers jours.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+3 à 4 semaines", "3 jours", "7 jours", "6 mois")))
C(Carte("v71-024-11", "024-25", "medicaments", "Grippe et grossesse", "unique", 4,
    "Grippe confirmée à 30 SA : quel traitement dans les 48 heures ?",
    ["Oseltamivir"],
    ["Formes graves", "Quel que soit le terme"],
    "Traitement",
    "La grossesse est un facteur de gravité. On ne retarde pas le traitement en attendant le test.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Oseltamivir", "Aciclovir", "Ribavirine", "Aspirine")))
C(Carte("v71-024-12", "024-25", "imagerie", "Surveiller le fœtus", "unique", 4,
    "Fièvre à 34 SA : quel enregistrement renseigne sur le bien-être du fœtus ?",
    ["Rythme cardiaque fœtal"],
    ["Tachycardie au-dessus de 160", "Contractions"],
    "Enregistrement",
    "Une tachycardie fœtale peut accompagner la fièvre ou révéler une chorioamniotite.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Rythme cardiaque fœtal", "ECG maternel", "Holter", "EEG")))
C(Carte("v71-024-13", "024-25", "maladies", "Retour d’Afrique", "unique", 4,
    "Enceinte de 20 SA, frissons huit jours après un séjour au Cameroun : quelle maladie ?",
    ["Paludisme"],
    ["Frottis en urgence", "Hypoglycémie"],
    "Maladie",
    "La grossesse aggrave l’accès : anémie, hypoglycémie, mort fœtale. On hospitalise.",
    ("SPILF · Infections urinaires de la femme enceinte", "https://www.infectiologie.com"), saisie=unique("+Paludisme", "Fièvre jaune", "Bilharziose", "Trypanosomiase")))
C(Carte("v71-024-14", "024-07", "medicaments", "Dose d’ocytocine", "unique", 5,
    "Combien d’unités d’ocytocine préviennent l’hémorragie de la délivrance ?",
    ["5 à 10 UI"],
    ["IV lente ou IM", "Dose unique"],
    "Dose",
    "Trop vite en intraveineux, elle fait chuter la pression.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+5 à 10 UI", "0,1 à 0,5 UI", "40 à 60 UI", "100 à 200 UI")))
C(Carte("v71-024-15", "024-07", "etiologies", "Utérus fatigué", "unique", 4,
    "Quel passé obstétrical fait craindre un utérus mou après la naissance ?",
    ["Multiparité"],
    ["Utérus distendu", "Travail long, jumeaux"],
    "Antécédent",
    "Le muscle utérin se contracte moins bien. L’hydramnios agit de même.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Multiparité", "Primiparité", "Césarienne programmée", "Fausse couche unique")))
C(Carte("v71-024-16", "024-07", "medicaments", "Utérotonique long", "unique", 7,
    "Quel dérivé longue durée de l’ocytocine injecte-t-on lors d’une césarienne ?",
    ["Carbétocine"],
    ["Une injection unique", "Action de plusieurs heures"],
    "Médicament",
    "Elle évite la perfusion d’ocytocine. La sulprostone traite, elle, l’hémorragie installée.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Carbétocine", "Sulprostone", "Misoprostol", "Atosiban")))
C(Carte("v71-024-17", "024-07", "signes", "Regarder le placenta", "unique", 3,
    "Que doit-on constater sur un placenta juste après sa sortie ?",
    ["Il est complet"],
    ["Cotylédons, membranes", "Sinon révision utérine"],
    "Constat",
    "Un morceau retenu empêche l’utérus de se rétracter.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Il est complet", "Il pèse 2 kg", "Il flotte", "Il est blanc")))
C(Carte("v71-024-18", "024-23", "maladies", "Eau trouble et fièvre", "unique", 4,
    "Fièvre et liquide amniotique fétide : quel diagnostic ?",
    ["Chorioamniotite"],
    ["Tachycardie fœtale", "Naissance à déclencher"],
    "Diagnostic",
    "Ampicilline et aminoside sans attendre, puis accouchement. Pas de tocolyse.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Chorioamniotite", "Pré-éclampsie", "Hématome rétroplacentaire", "Cholestase")))
C(Carte("v71-024-19", "024-23", "biologie", "Fièvre nue de la grossesse", "unique", 4,
    "Fièvre isolée chez une femme enceinte : quel prélèvement avant l’amoxicilline ?",
    ["Hémocultures"],
    ["Listeria", "ECBU aussi"],
    "Prélèvement",
    "L’amoxicilline couvre la listériose en attendant le résultat.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Hémocultures", "Sérologie VIH", "Coproculture", "Ponction lombaire")))
C(Carte("v71-024-20", "024-23", "maladies", "Rein et grossesse", "unique", 3,
    "Fièvre et douleur du flanc droit pendant la grossesse : quel diagnostic ?",
    ["Pyélonéphrite"],
    ["À droite le plus souvent", "Hospitalisation"],
    "Diagnostic",
    "L’utérus dévié comprime l’uretère droit.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Pyélonéphrite", "Appendicite", "Cholécystite", "Torsion d’annexe")))
C(Carte("v71-024-21", "024-03", "biologie", "Môle évacuée", "unique", 6,
    "Comment surveiller une patiente après l’évacuation d’une môle ?",
    ["hCG jusqu’à négativation"],
    ["Dosage chaque semaine", "Contraception"],
    "Surveillance",
    "Une remontée fait craindre une tumeur trophoblastique.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+hCG jusqu’à négativation", "Scanner mensuel", "Progestérone à J7", "Frottis à trois mois")))
C(Carte("v71-024-22", "024-20", "imagerie", "Mesurer par voie interne", "unique", 2,
    "Contractions à 28 SA, toucher peu fiable : quel examen prédit le mieux l’accouchement ?",
    ["Échographie endovaginale"],
    ["Vessie vide", "Longueur du canal cervical"],
    "Examen",
    "Elle se fait vessie vide.",
    ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013"), saisie=unique("+Échographie endovaginale", "Radiopelvimétrie", "Échographie abdominale du foie", "Hystéroscopie")))
C(Carte("v71-024-23", "024-20", "etiologies", "Le col s’ouvre, pourquoi ?", "unique", 2,
    "Contractions à 29 SA : quelle cause traiter en premier, urines et vagin à l’appui ?",
    ["Infection"],
    ["ECBU, prélèvement vaginal, CRP", "Un tiers des cas"],
    "Cause",
    "Une chorioamniotite contre-indique la tocolyse.",
    ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013"), saisie=unique("+Infection", "Diabète", "Anémie", "Allo-immunisation")))
C(Carte("v71-024-24", "024-20", "seuils", "Le col presque effacé", "unique", 3,
    "Sonde vaginale à 30 SA : quel résultat fait hospitaliser et maturer les poumons ?",
    ["< 15 mm"],
    ["Accouchement probable dans la semaine", "Corticoïdes"],
    "Longueur",
    "Au-delà de 25 mm, on rassure.",
    ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013"), saisie=unique("+< 15 mm", "< 45 mm", "< 35 mm", "> 50 mm")))
C(Carte("v71-024-25", "024-15", "medicaments", "L’arrêt qui rebondit", "unique", 2,
    "Quel antihypertenseur central provoque un rebond à l’arrêt brutal ?",
    ["Clonidine"],
    ["Alpha-2 agoniste", "Bouche sèche"],
    "Médicament",
    "L’arrêt doit être progressif.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Clonidine", "Méthyldopa", "Labétalol", "Nicardipine")))
C(Carte("v71-024-26", "024-15", "medicaments", "Un IEC pour la mère qui allaite", "unique", 3,
    "Post-partum hypertendu, enfant à terme : quel IEC peu excrété choisir ?",
    ["Énalapril"],
    ["Passage lacté faible", "Fonction rénale maternelle"],
    "Médicament",
    "Captopril et bénazépril sont d’autres options.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Énalapril", "Trandolapril", "Périndopril", "Lisinopril")))
C(Carte("v71-024-27", "024-24", "germes", "Le fromage et le fœtus", "unique", 1,
    "Femme enceinte fébrile : quel bacille à Gram positif redouter ?",
    ["Listeria monocytogenes"],
    ["Lait cru et charcuterie", "Accouchement prématuré"],
    "Bactérie",
    "L’infection peut tuer le fœtus.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Listeria monocytogenes", "Clostridium botulinum", "Bacillus cereus", "Corynebacterium")))
C(Carte("v71-024-28", "024-24", "medicaments", "Couvrir sans attendre", "unique", 1,
    "Grossesse, 38,5 °C, aucun foyer : quel antibiotique débuter après les prélèvements ?",
    ["Amoxicilline"],
    ["C3G naturellement inactives", "Hémocultures d’abord"],
    "Antibiotique",
    "Les C3G n’agissent pas sur ce germe.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Amoxicilline", "Ciprofloxacine", "Ceftriaxone", "Doxycycline")))
C(Carte("v71-024-29", "024-11", "biologie", "Trois lettres pour le foie", "unique", 1,
    "Cytolyse du HELLP syndrome : quels mots anglais la résument ?",
    ["Elevated Liver enzymes"],
    ["ASAT et ALAT", "Lettres E et L"],
    "Expression",
    "Elles mesurent la cytolyse.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Elevated Liver enzymes", "Low Platelets", "Hemolysis", "Low Hemoglobin")))
C(Carte("v71-024-30", "024-11", "complications", "Sous la capsule", "unique", 2,
    "Barre épigastrique d’une prééclampsie, choc soudain : quelle lésion s’est rompue ?",
    ["Hématome sous-capsulaire du foie"],
    ["Échographie au lit", "Césarienne et hémostase"],
    "Lésion",
    "L’échographie la recherche au lit.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Hématome sous-capsulaire du foie", "Ulcère du duodénum", "Anévrisme splénique", "Kyste ovarien")))
C(Carte("v71-024-31", "024-11", "complications", "Se noyer sans eau", "unique", 1,
    "Prééclampsie sévère, saturation à 88 % et crépitants : quelle complication ?",
    ["Œdème aigu du poumon"],
    ["Remplissage prudent", "Césarienne à discuter"],
    "Complication",
    "Un remplissage excessif la provoque.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Œdème aigu du poumon", "Pneumothorax", "Crise d’asthme", "Pleurésie")))
C(Carte("v71-024-32", "024-09", "sante-publique", "Une future mère sur dix", "unique", 1,
    "Cent femmes enceintes en France : combien auront une tension trop élevée ?",
    ["Environ 10 %"],
    ["HTA chronique comprise", "Prééclampsie : 2 à 3"],
    "Fréquence",
    "La prééclampsie n’en représente qu’une partie.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Environ 10 %", "Environ 1 %", "Environ 25 %", "Environ 40 %")))
C(Carte("v71-024-33", "024-10", "biologie", "Rassurer pour une semaine", "unique", 3,
    "Dosage sFlt-1/PlGF inférieur à 38 : qu’en déduire pour les jours suivants ?",
    ["Écarter une prééclampsie à court terme"],
    ["Valeur prédictive négative forte", "Une semaine"],
    "Intérêt",
    "Sa valeur prédictive négative vaut pour une semaine.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Écarter une prééclampsie à court terme", "Affirmer une prééclampsie sévère imminente", "Décider un accouchement", "Diagnostiquer un HELLP")))
C(Carte("v71-024-34", "024-10", "seuils", "Une journée d’urines", "unique", 1,
    "Femme enceinte hypertendue : à partir de quelle excrétion protéique parler de prééclampsie ?",
    ["≥ 0,3 g"],
    ["Par 24 heures", "Rapport équivalent : 30 mg/mmol"],
    "Seuil",
    "Le rapport équivalent est de 30 mg/mmol.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+≥ 0,3 g", "≥ 1,5 g", "≥ 3 g", "≥ 0,05 g")))
C(Carte("v71-024-35", "024-16", "medicaments", "Le dernier comprimé", "unique", 2,
    "Aspirine 100 mg contre une récidive de prééclampsie : vers quel terme cesse-t-on ?",
    ["35-36 SA"],
    ["Débutée avant 16 SA", "Prise le soir"],
    "Terme",
    "Elle se prend le soir.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+35-36 SA", "20-22 SA", "28-30 SA", "41-42 SA")))
C(Carte("v71-024-36", "024-16", "medicaments", "Commencer tôt", "unique", 1,
    "Deuxième grossesse après une prééclampsie : dès quel terme prescrire l’aspirine ?",
    ["Dès 12 SA"],
    ["Avant 16 SA au plus tard", "Placentation"],
    "Terme",
    "Passé 16 SA, le bénéfice s’efface.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Dès 12 SA", "Dès 24 SA", "Dès 28 SA", "Dès 34 SA")))
C(Carte("v71-024-37", "024-16", "sante-publique", "Et la prochaine fois ?", "unique", 2,
    "Prééclampsie sévère l’an dernier : quel risque de revivre cela, en ordre de grandeur ?",
    ["15 à 25 %"],
    ["Aspirine au premier trimestre", "Surveillance rapprochée"],
    "Risque",
    "L’aspirine le réduit si elle est débutée tôt.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+15 à 25 %", "1 à 2 %", "50 à 60 %", "80 à 90 %")))
C(Carte("v71-024-38", "024-05", "seuils", "Un volume à ne pas dépasser", "unique", 1,
    "Accouchement par voie basse : à partir de quel volume saigné parle-t-on d’hémorragie ?",
    ["500 mL"],
    ["Sac de recueil gradué", "Toutes voies d’accouchement"],
    "Seuil",
    "Un sac gradué permet de mesurer.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+500 mL", "100 mL", "250 mL", "2 000 mL")))
C(Carte("v71-024-39", "024-05", "seuils", "Quand le saignement devient grave", "unique", 2,
    "Saignement après une naissance : quel volume le range parmi les formes sévères ?",
    ["≥ 1 000 mL"],
    ["Sulprostone, transfusion", "Équipe au complet"],
    "Seuil",
    "La sulprostone est alors discutée.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+≥ 1 000 mL", "≥ 300 mL", "≥ 500 mL", "≥ 3 000 mL")))
C(Carte("v71-024-40", "024-05", "etiologies", "Un utérus mou", "unique", 1,
    "Placenta complet, vagin intact, utérus mou au-dessus de l’ombilic : pourquoi saigne-t-elle ?",
    ["Atonie utérine"],
    ["Globe de sécurité absent", "Ocytocine, massage"],
    "Cause",
    "Le globe de sécurité est absent.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Atonie utérine", "Déchirure du périnée", "Trouble de coagulation", "Rupture utérine")))
C(Carte("v71-024-41", "024-05", "sante-publique", "Ce que l’on pourrait éviter", "unique", 2,
    "Morts maternelles en France : quelle place occupe l’hémorragie parmi celles que l’on peut prévenir ?",
    ["Première cause évitable"],
    ["Protocoles en salle de naissance", "Délais de prise en charge"],
    "Rang",
    "Les retards de prise en charge pèsent lourd.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Première cause évitable", "Dixième cause", "Cause disparue", "Dernière cause évitable")))
C(Carte("v71-024-42", "024-05", "seuils", "Précoce ou tardive", "unique", 2,
    "Saignement abondant d’une accouchée : jusqu’à quand parle-t-on d’hémorragie précoce ?",
    ["24 heures"],
    ["Secondaire ensuite", "Surveillance en salle de naissance"],
    "Délai",
    "Après, l’hémorragie est dite secondaire.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+24 heures", "1 heure", "3 jours", "6 semaines")))
C(Carte("v71-024-43", "024-08", "biologie", "Une goutte d’urine suffit", "unique", 2,
    "Bandelette positive et 15/9 à 32 SA : quel rapport protéines/créatinine confirme la prééclampsie ?",
    ["≥ 30 mg/mmol"],
    ["Équivaut à 0,3 g par jour", "Échantillon isolé"],
    "Seuil",
    "Il équivaut à 0,3 g par jour.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+≥ 30 mg/mmol", "≥ 3 mg/mmol", "≥ 10 mg/mmol", "≥ 300 mg/mmol")))
C(Carte("v71-024-44", "024-08", "maladies", "Tension et protéines", "unique", 1,
    "27 SA, tension à 15/10 apparue ce mois-ci, protéinurie à 1 g : quel diagnostic ?",
    ["Prééclampsie"],
    ["Placenta en cause", "Naissance : seul remède"],
    "Diagnostic",
    "Le placenta en est l’origine.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Prééclampsie", "HTA gravidique isolée", "Syndrome néphrotique primitif", "HTA chronique")))
C(Carte("v71-024-45", "024-08", "maladies", "Trop tôt pour la grossesse", "unique", 2,
    "Tension à 15/9 dès 10 SA : à quel type d’hypertension la rattacher ?",
    ["HTA chronique"],
    ["Avant 20 SA", "Persiste après la naissance"],
    "Catégorie",
    "Elle persiste au-delà de trois mois après la naissance.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+HTA chronique", "HTA gravidique", "Prééclampsie", "Effet blouse blanche confirmé")))
C(Carte("v71-024-46", "024-08", "seuils", "Le palier dangereux", "unique", 2,
    "Nicardipine ou labétalol IV à débuter : à partir de quelle pression ?",
    ["160/110 mmHg"],
    ["Risque d’hémorragie cérébrale", "Nicardipine ou labétalol"],
    "Seuil",
    "L’hémorragie cérébrale menace.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+160/110 mmHg", "120/80 mmHg", "130/85 mmHg", "220/140 mmHg")))
C(Carte("v71-024-47", "024-06", "medicaments", "Le chronomètre du saignement", "unique", 2,
    "Hémorragie de la délivrance : au-delà de quel délai le TXA perd-il son bénéfice ?",
    ["Après 3 heures"],
    ["Essai WOMAN", "1 g intraveineux lent"],
    "Délai",
    "Chaque quart d’heure perdu réduit l’efficacité.",
    ("CNGOF 2014 · Hémorragie du post-partum", "https://doi.org/10.1016/j.jgyn.2014.10.003"), saisie=unique("+Après 3 heures", "Après 10 minutes", "Après 30 minutes", "Après 24 heures")))
C(Carte("v71-024-48", "024-22", "prises-en-charge", "Arrêter même au septième mois", "unique", 1,
    "Patch de nicotine au deuxième trimestre : quelle mesure de prévention accompagne-t-il ?",
    ["Sevrage tabagique"],
    ["Dès la première consultation", "Bénéfice à tout terme"],
    "Mesure",
    "Les substituts nicotiniques sont permis pendant la grossesse.",
    ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013"), saisie=unique("+Sevrage tabagique", "Supplémentation en fer", "Repos strict au lit", "Cerclage systématique")))
C(Carte("v71-024-49", "024-22", "medicaments", "Deux piqûres pour les alvéoles", "unique", 2,
    "Quel corticoïde traverse le placenta et prépare les poumons du prématuré ?",
    ["Bétaméthasone"],
    ["Deux injections à 24 heures", "Avant 34 SA"],
    "Corticoïde",
    "Il réduit aussi les hémorragies intraventriculaires.",
    ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013"), saisie=unique("+Bétaméthasone", "Prednisone", "Hydrocortisone", "Méthylprednisolone")))
C(Carte("v71-024-50", "024-22", "prises-en-charge", "Un fil au bon moment", "unique", 2,
    "Cerclage prophylactique : à quelle période de la grossesse ?",
    ["12 à 14 SA"],
    ["Après l’échographie du premier trimestre", "Avant la béance"],
    "Terme",
    "On vérifie d’abord la vitalité et la morphologie du fœtus.",
    ("CNGOF 2016 · Prévention de la prématurité spontanée", "https://doi.org/10.1016/j.jgyo.2016.09.013"), saisie=unique("+12 à 14 SA", "6 à 8 SA", "20 à 22 SA", "32 à 34 SA")))
C(Carte("v71-024-51", "024-04", "maladies", "Trop bas, il saigne", "unique", 1,
    "Quelle anomalie d’insertion saigne sans douleur au troisième trimestre ?",
    ["Placenta prævia"],
    ["Utérus souple", "Antécédent de césarienne"],
    "Anomalie",
    "Le toucher vaginal peut déclencher une hémorragie massive.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Placenta prævia", "Hématome rétroplacentaire", "Rupture utérine", "Chorioamniotite")))
C(Carte("v71-024-52", "024-04", "prises-en-charge", "Le passage est barré", "unique", 1,
    "Orifice interne recouvert à 36 SA : quelle voie d’accouchement prévoir ?",
    ["Césarienne programmée"],
    ["Avant le début du travail", "Sang en réserve"],
    "Naissance",
    "Le travail ouvrirait les vaisseaux de la zone d’insertion.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Césarienne programmée", "Voie basse spontanée", "Déclenchement par ocytocine", "Extraction par ventouse")))
C(Carte("v71-024-53", "024-04", "imagerie", "Regarder avant de toucher", "unique", 1,
    "Quel examen localise le placenta devant un saignement tardif de grossesse ?",
    ["Échographie"],
    ["Vessie peu remplie", "Voie endovaginale possible"],
    "Examen",
    "La voie endovaginale prudente ne fait pas saigner.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Échographie", "Amnioscopie", "Radiopelvimétrie", "Hystéroscopie")))
C(Carte("v71-024-54", "024-13", "medicaments", "Protéger le cerveau", "unique", 2,
    "Pourquoi perfuser du magnésium à une femme hypertendue à 33 SA ?",
    ["Prévenir et traiter l’éclampsie"],
    ["Céphalées, ROT vifs", "Diurèse surveillée"],
    "But",
    "Le gluconate de calcium est l’antidote en cas de surdosage.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Prévenir et traiter l’éclampsie", "Abaisser la pression artérielle", "Stopper les contractions", "Mûrir les poumons du fœtus")))
C(Carte("v71-024-55", "024-13", "medicaments", "Œdèmes trompeurs", "unique", 3,
    "Volume plasmatique déjà contracté : que font les diurétiques dans la pré-éclampsie ?",
    ["Aggravent l’hypovolémie"],
    ["Débit placentaire réduit", "Régime sans sel aussi évité"],
    "Effet",
    "Seul un œdème pulmonaire peut justifier du furosémide.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Aggravent l’hypovolémie", "Allongent le travail", "Colorent le liquide amniotique", "Provoquent une macrosomie")))
C(Carte("v71-024-56", "024-13", "medicaments", "Changer tout de suite", "unique", 2,
    "IEC découvert au premier trimestre : quelle adaptation du traitement ?",
    ["Relais par labétalol"],
    ["Arrêt immédiat", "Nicardipine possible aussi"],
    "Adaptation",
    "Une échographie de référence vérifie la morphologie fœtale.",
    ("SFAR-CNGOF 2020 · Hypertension artérielle et grossesse", "https://www.cngof.fr"), saisie=unique("+Relais par labétalol", "Poursuite jusqu’à 20 SA", "Relais par ARA2", "Dose divisée par deux")))
C(Carte("v71-024-57", "024-02", "prises-en-charge", "S’assurer que tout est parti", "unique", 1,
    "Échographie deux semaines après une fausse couche médicamenteuse : dans quel but ?",
    ["Vérifier la vacuité utérine"],
    ["Rétention possible", "Aspiration si échec"],
    "But",
    "Une rétention expose au saignement et à l’infection.",
    ("CNGOF 2014 · Pertes de grossesse", "https://doi.org/10.1016/j.jgyn.2014.10.004"), saisie=unique("+Vérifier la vacuité utérine", "Mesurer les ovaires", "Dater le cycle suivant", "Chercher un fibrome")))
C(Carte("v71-024-58", "024-02", "maladies", "Le silence à l’écran", "unique", 1,
    "Embryon de 9 mm immobile, sans battement : quel diagnostic ?",
    ["Grossesse arrêtée"],
    ["Plus de 7 mm", "Deuil à accompagner"],
    "Diagnostic",
    "Sous 7 mm, on recontrôle avant de conclure.",
    ("CNGOF 2014 · Pertes de grossesse", "https://doi.org/10.1016/j.jgyn.2014.10.004"), saisie=unique("+Grossesse arrêtée", "Grossesse évolutive", "Grossesse molaire", "Grossesse ectopique")))
