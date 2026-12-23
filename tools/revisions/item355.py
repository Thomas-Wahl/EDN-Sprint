"""Item 355 · Hémorragie digestive."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge")
ESGE = ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274")
BAVENO = ("Baveno VII · Hypertension portale (2022)", "https://doi.org/10.1016/j.jhep.2021.12.022")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr")

LOT = Lot(items=[355], theme={355: "gastro"}, icone={355: "stomach"}, etiquette={355: "Hémorragie digestive"})
C = LOT.cartes.append

C(Carte("hdig-def", "355-01", "maladies", "Hémorragie digestive haute ou basse", "single", 1,
    "Repère anatomique séparant hémorragie digestive haute et basse ?",
    ["Angle de Treitz"],
    ["Haute : œsophage, estomac, duodénum", "Basse : grêle distal et côlon"],
    "Repère digestif",
    "L’hémorragie digestive haute a son origine en amont de l’angle duodéno-jéjunal (angle de Treitz) : œsophage, estomac, duodénum. L’hémorragie basse naît en aval : intestin grêle et surtout côlon, rectum et anus.",
    CDU, saisie=unique("+Angle de Treitz", "Pylore", "Valvule iléo-cæcale", "Cardia")))
C(Carte("hdig-epid", "355-02", "sante-publique", "Épidémiologie des hémorragies digestives", "truefalse", 2,
    "Épidémiologie des hémorragies digestives : vrai ou faux ?",
    ["Haute plus fréquente ; mortalité 5 à 10 % ; AINS, anticoagulants, cirrhose"],
    ["Sujet âgé", "Hémorragie basse : diverticules"],
    "Terrain",
    "L’hémorragie digestive haute est la plus fréquente (environ 100 cas pour 100 000 habitants par an), avec une mortalité de 5 à 10 %, plus élevée chez le sujet âgé, le cirrhotique et le patient polymédiqué. Facteurs de risque : AINS, aspirine, anticoagulants, antiagrégants, Helicobacter pylori, cirrhose. L’hémorragie basse touche surtout le sujet âgé (diverticules, angiodysplasies).",
    CDU, saisie=vrai_faux("V L’hémorragie haute est plus fréquente | L’hémorragie basse est plus fréquente", "V Les AINS sont un facteur de risque | Les AINS protègent de l’hémorragie", "F La mortalité est nulle | La mortalité est réelle", "V Le sujet âgé est plus exposé | Le sujet jeune est plus exposé")))
C(Carte("hdig-revelation", "355-03", "signes", "Modes de révélation", "match", 1,
    "Associe chaque mode de révélation à sa définition.",
    ["Hématémèse, méléna, rectorragie, hématochézie"],
    ["Sang digéré : noir", "Anémie ferriprive"],
    "Sémiologie",
    "Hématémèse : vomissement de sang rouge ou noir (marc de café), signe une origine haute. Méléna : selles noires, goudronneuses, fétides (sang digéré), origine le plus souvent haute (en amont du côlon droit). Rectorragie : sang rouge par l’anus, origine basse ou haute très abondante. Autres révélations : choc hémorragique, anémie ferriprive par saignement occulte.",
    CDU, saisie=appariement(("Hématémèse", "Vomissement de sang"), ("Méléna", "Selles noires goudronneuses"), ("Rectorragie", "Sang rouge par l’anus"), ("Saignement occulte", "Anémie ferriprive"))))
C(Carte("hdig-diagnostic", "355-04", "signes", "Diagnostic d’une hémorragie digestive", "truefalse", 2,
    "Diagnostic d’une hémorragie digestive : vrai ou faux ?",
    ["Toucher rectal, hémoglobine initiale faussement rassurante, endoscopie"],
    ["Fer et bismuth noircissent les selles", "Épistaxis déglutie"],
    "Toucher rectal",
    "Le diagnostic repose sur l’interrogatoire (médicaments, cirrhose, alcool), le toucher rectal (méléna, rectorragie), l’évaluation hémodynamique et l’endoscopie. Pièges : hémoglobine initialement normale (pas encore d’hémodilution), selles noires sous fer ou bismuth, sang dégluti d’origine ORL (épistaxis) ou hémoptysie. La sonde nasogastrique n’est pas systématique.",
    CDU, saisie=vrai_faux("V Le toucher rectal est systématique | Le toucher rectal est inutile", "V L’hémoglobine peut être normale au début | L’hémoglobine chute dès la première heure", "F Des selles noires sous fer signent un méléna | Des selles noires sous fer ne signent pas un méléna", "V Une épistaxis déglutie est un piège | Une épistaxis déglutie ne prête pas à confusion")))
C(Carte("hdig-enfant-haut", "355-05", "etiologies", "Hématémèse de l’enfant", "multi", 2,
    "Causes d’hématémèse chez l’enfant ?",
    ["Œsophagite, Mallory-Weiss, sang dégluti, varices, maladie hémorragique du nouveau-né"],
    ["Crevasses du mamelon", "Cavernome porte"],
    "Nouveau-né allaité",
    "Hématémèse de l’enfant : sang maternel dégluti (accouchement, crevasses du mamelon : test d’Apt), épistaxis déglutie, œsophagite peptique, syndrome de Mallory-Weiss après vomissements, gastrite ou ulcère de stress, ingestion de caustique ou de corps étranger, varices œsophagiennes (cavernome porte, cirrhose), maladie hémorragique du nouveau-né par carence en vitamine K.",
    PED, saisie=multiple("+Sang maternel dégluti", "+Œsophagite peptique", "+Syndrome de Mallory-Weiss", "+Carence en vitamine K du nouveau-né", "Diverticule de Meckel", "Fissure anale")))
C(Carte("hdig-enfant-bas", "355-06", "etiologies", "Hémorragie digestive basse de l’enfant", "match", 2,
    "Associe chaque tableau de rectorragie de l’enfant à sa cause.",
    ["Fissure, allergie aux protéines du lait, invagination, Meckel, polype"],
    ["Selon l’âge", "Abondance, douleur"],
    "Âge",
    "Nourrisson : fissure anale (la plus fréquente, sang rouge sur selles dures), rectocolite allergique aux protéines du lait de vache (filets de sang, nourrisson en bon état), entérocolite ulcéronécrosante (prématuré). Invagination intestinale aiguë (crises douloureuses, selles « gelée de groseille »). Diverticule de Meckel (rectorragie abondante indolore, souvent avant 2 ans). Polype juvénile (2 à 8 ans, indolore). Infections, purpura rhumatoïde, MICI.",
    PED, saisie=appariement(("Sang sur selles dures", "Fissure anale"), ("Filets de sang chez un nourrisson allaité au lait infantile", "Allergie aux protéines du lait"), ("Rectorragie massive indolore à 18 mois", "Diverticule de Meckel"), ("Crises de pleurs et selles gelée de groseille", "Invagination intestinale aiguë"))))
C(Carte("hdig-ulcere", "355-07", "etiologies", "Première cause d’hémorragie haute", "single", 1,
    "Cause la plus fréquente d’hémorragie digestive haute ?",
    ["Ulcère gastroduodénal"],
    ["AINS, aspirine", "Helicobacter pylori"],
    "Lésion peptique",
    "L’ulcère gastroduodénal est la première cause d’hémorragie digestive haute (environ un tiers à la moitié des cas), favorisé par les AINS, l’aspirine et Helicobacter pylori ; viennent ensuite les varices œso-gastriques chez le cirrhotique, l’œsophagite, les érosions gastroduodénales et le syndrome de Mallory-Weiss.",
    CDU, saisie=unique("+Ulcère gastroduodénal", "Varices œsophagiennes", "Cancer gastrique", "Syndrome de Mallory-Weiss")))
C(Carte("hdig-causes", "355-08", "etiologies", "Causes des hémorragies digestives", "sort", 2,
    "Range ces causes : hémorragie digestive haute ou basse ?",
    ["Haute : ulcère, varices, Mallory-Weiss ; basse : diverticules, angiodysplasies, colite ischémique"],
    ["Sujet âgé", "Post-polypectomie"],
    "Siège",
    "Hautes : ulcère gastroduodénal, varices œso-gastriques et gastropathie d’hypertension portale, œsophagite, érosions, Mallory-Weiss, tumeurs, lésion de Dieulafoy, angiodysplasies. Basses : diverticules coliques (première cause), angiodysplasies, colite ischémique, cancer colorectal, saignement post-polypectomie, MICI, colites infectieuses ou radiques, pathologie anale (hémorroïdes, fissure).",
    CDU, saisie=tri("Haute", "Basse", a=["Ulcère duodénal", "Varices œsophagiennes", "Syndrome de Mallory-Weiss"], b=["Diverticulose colique", "Colite ischémique", "Saignement post-polypectomie"])))
C(Carte("hdig-bio", "355-09", "biologie", "Biologie devant une hémorragie digestive", "multi", 1,
    "Examens biologiques en urgence devant une hémorragie digestive ?",
    ["NFS, groupe Rh, RAI, hémostase, ionogramme, urée, créatinine, bilan hépatique"],
    ["Digestion du sang", "Lactates"],
    "Transfusion",
    "En urgence : NFS-plaquettes, groupe sanguin ABO-Rh (deux déterminations) et recherche d’agglutinines irrégulières, TP-INR et TCA, ionogramme, urée et créatinine (urée élevée par digestion du sang dans l’hémorragie haute), bilan hépatique, lactates si choc, troponine si terrain coronarien.",
    CDU, saisie=multiple("+Groupe sanguin et RAI", "+NFS-plaquettes", "+TP et TCA", "+Urée et créatinine", "Lipasémie", "Hémocultures systématiques")))
C(Carte("hdig-imagerie", "355-10", "imagerie", "Imagerie dans les hémorragies digestives", "match", 3,
    "Associe chaque examen à son indication dans une hémorragie digestive.",
    ["Angioscanner, artériographie, vidéocapsule, scintigraphie"],
    ["Saignement actif", "Grêle"],
    "Localiser",
    "Angioscanner : hémorragie basse grave ou saignement actif non localisé par l’endoscopie (fuite de produit de contraste). Artériographie : embolisation d’un saignement actif localisé. Vidéocapsule : saignement d’origine grêlique après endoscopies haute et basse normales. Scintigraphie au pertechnétate : diverticule de Meckel chez l’enfant.",
    CDU, saisie=appariement(("Angioscanner", "Localiser un saignement actif"), ("Artériographie", "Embolisation"), ("Vidéocapsule", "Saignement du grêle"), ("Scintigraphie au pertechnétate", "Diverticule de Meckel"))))
C(Carte("hdig-gravite", "355-11", "scores", "Signes de gravité d’une hémorragie digestive", "multi", 2,
    "Signes de gravité d’une hémorragie digestive chez l’adulte ?",
    ["Choc, besoins transfusionnels, terrain, hémorragie active, cirrhose"],
    ["Score de Glasgow-Blatchford", "Hémoglobine non fiable au début"],
    "Hémodynamique",
    "Gravité : état de choc (PAS < 90 mmHg, FC > 100/min, marbrures, oligurie, lactates élevés), malaise ou syncope, hématémèse persistante ou rectorragie abondante, besoins transfusionnels, terrain (âge, cardiopathie, cirrhose, anticoagulants). Score de Glasgow-Blatchford (pré-endoscopique : un score ≤ 1 autorise une prise en charge ambulatoire) et score de Rockall. Chez l’enfant : tachycardie, allongement du temps de recoloration, pâleur, troubles de conscience.",
    ESGE, saisie=multiple("+Pression artérielle systolique inférieure à 90 mmHg", "+Fréquence cardiaque supérieure à 100/min", "+Syncope", "+Cirrhose", "Hémoglobine initiale normale rassurante", "Méléna unique isolé chez un jeune")))
C(Carte("hdig-urgences-enfant", "355-12", "maladies", "Urgences de l’hémorragie basse de l’enfant", "truefalse", 2,
    "Invagination intestinale aiguë et diverticule de Meckel : vrai ou faux ?",
    ["IIA : douleur, gelée de groseille, échographie ; Meckel : rectorragie indolore"],
    ["Lavement de réduction", "Résection chirurgicale"],
    "Urgences",
    "Invagination intestinale aiguë du nourrisson (pic 2 mois-2 ans) : crises de pleurs paroxystiques, refus du biberon, vomissements, rectorragie tardive en « gelée de groseille » ; échographie (image en cocarde), réduction par lavement sous contrôle radiologique, chirurgie si échec ou péritonite. Diverticule de Meckel (muqueuse gastrique ectopique) : rectorragie abondante indolore, parfois anémiante ; scintigraphie au pertechnétate de technétium, résection chirurgicale.",
    PED, saisie=vrai_faux("V L’échographie montre une cocarde dans l’IIA | L’échographie est normale dans l’IIA", "V Le Meckel saigne souvent sans douleur | Le Meckel saigne avec une douleur intense", "F La rectorragie est le premier signe de l’IIA | La rectorragie est un signe tardif de l’IIA", "V L’IIA se réduit souvent par lavement | L’IIA impose une chirurgie")))
C(Carte("hdig-prevention", "355-13", "prises-en-charge", "Prévenir le saignement digestif", "multi", 2,
    "Mesures de prévention du saignement digestif ?",
    ["IPP si AINS à risque, éradication de H. pylori, prophylaxie des varices"],
    ["Hypertension portale", "Iatrogénie"],
    "Prévention",
    "Prévention : limiter AINS et associations à risque (AINS + antiagrégant, anticoagulant ou corticoïde), IPP chez les patients à risque sous AINS ou antiagrégants (âge > 65 ans, antécédent d’ulcère, association), recherche et éradication de Helicobacter pylori, prophylaxie primaire des varices œsophagiennes (bêtabloquant non cardiosélectif comme le carvédilol ou le propranolol, ou ligature), contre-indication des AINS chez le cirrhotique.",
    CDU, saisie=multiple("+IPP sous AINS après 65 ans", "+Éradication de Helicobacter pylori", "+Bêtabloquant non cardiosélectif si grosses varices", "+Éviter les AINS chez le cirrhotique", "Aspirine", "Arrêt définitif des antiagrégants")))
C(Carte("hdig-urgence", "355-14", "prises-en-charge", "Prise en charge initiale d’une hémorragie digestive haute", "order", 2,
    "Ordonne la prise en charge d’une hémorragie digestive haute grave.",
    ["Voies veineuses, remplissage et transfusion, IPP, érythromycine, endoscopie"],
    ["Hémoglobine cible 7 g/dL", "Endoscopie dans les 24 h"],
    "Réanimation d’abord",
    "Conduite : deux voies veineuses de bon calibre, bilan et groupe, remplissage prudent et transfusion restrictive (cible d’hémoglobine 7 à 8 g/dL, 9 à 10 chez le coronarien), IPP IV à forte dose avant l’endoscopie, érythromycine IV 30 à 120 min avant pour vidanger l’estomac, gestion des antithrombotiques, puis endoscopie haute dans les 24 h après stabilisation (plus tôt si instabilité).",
    ESGE, saisie=ordre("Deux voies veineuses et bilan", "Remplissage et transfusion restrictive", "IPP intraveineux", "Érythromycine intraveineuse", "Endoscopie haute"),
    precisions=[P("Seuil transfusionnel habituel d’hémoglobine ?", saisie=curseur("Hémoglobine", 7, 4, 12, 1, "g/dL"))]))
C(Carte("hdig-cirrhose", "355-14", "prises-en-charge", "Hémorragie digestive du cirrhotique", "multi", 2,
    "Traitements urgents d’une hémorragie digestive chez un cirrhotique ?",
    ["Vasoactif, antibioprophylaxie, transfusion restrictive, ligature dans les 12 h"],
    ["Vasoactif splanchnique", "Prévenir l’infection"],
    "Hypertension portale",
    "Chez le cirrhotique, dès la suspicion d’hémorragie par hypertension portale : traitement vasoactif (terlipressine, somatostatine ou octréotide) pour 2 à 5 jours, antibioprophylaxie (ceftriaxone 1 g/j pendant 7 jours au plus), transfusion restrictive (cible 7 g/dL, surtransfusion délétère), prévention de l’encéphalopathie (lactulose), endoscopie dans les 12 h avec ligature élastique ; TIPS précoce chez les patients à haut risque (Child C).",
    BAVENO, saisie=multiple("+Terlipressine", "+Ceftriaxone", "+Ligature élastique endoscopique", "+Transfusion restrictive", "Transfusion jusqu’à 12 g/dL", "Bêtabloquant IV en phase aiguë")))
C(Carte("hdig-anticoag", "355-14", "medicaments", "Hémorragie digestive sous AVK", "single", 2,
    "Hémorragie digestive grave sous AVK : antagonisation ?",
    ["Concentrés de complexe prothrombinique et vitamine K"],
    ["INR cible inférieur à 1,5", "Idarucizumab pour le dabigatran"],
    "PPSB",
    "Hémorragie grave sous AVK : arrêt de l’AVK, concentrés de complexe prothrombinique (25 UI/kg) et vitamine K (10 mg), contrôle de l’INR. Sous AOD : idarucizumab pour le dabigatran, andexanet alfa ou concentrés de complexe prothrombinique pour les anti-Xa. La reprise de l’anticoagulation se discute rapidement selon l’indication.",
    CDU, saisie=unique("+CCP et vitamine K", "Plasma frais congelé", "Protamine", "Vitamine K orale")))
C(Carte("hdig-enfant-haut-ttt", "355-15", "prises-en-charge", "Traiter une hématémèse de l’enfant", "truefalse", 3,
    "Hématémèse de l’enfant : vrai ou faux ?",
    ["Évaluer l’hémodynamique ; IPP ; endoscopie si abondante ; vitamine K chez le nouveau-né"],
    ["Test d’Apt", "Varices : vasoactif"],
    "Selon la cause",
    "Prise en charge : évaluation hémodynamique, voie veineuse et remplissage si besoin, IPP, endoscopie digestive haute si hématémèse abondante ou récidivante (hémostase, ligature des varices avec traitement vasoactif), vitamine K chez le nouveau-né, simple surveillance si sang maternel dégluti (test d’Apt).",
    PED, saisie=vrai_faux("V La vitamine K traite la maladie hémorragique du nouveau-né | La vitamine K est sans effet sur la maladie hémorragique du nouveau-né", "V Une endoscopie se discute si l’hématémèse est abondante | Une endoscopie est inutile même si l’hématémèse est abondante", "F Le sang maternel dégluti impose une transfusion | Le sang maternel dégluti ne nécessite aucun traitement", "V Les IPP sont utilisés | Les IPP sont contre-indiqués")))
C(Carte("hdig-enfant-bas-ttt", "355-16", "prises-en-charge", "Traiter une rectorragie de l’enfant", "match", 2,
    "Associe chaque cause de rectorragie de l’enfant à son traitement.",
    ["Laxatifs, éviction des protéines du lait, lavement, chirurgie, polypectomie"],
    ["Selon la cause", "Urgence chirurgicale"],
    "Traitement",
    "Fissure anale : régularisation du transit (laxatifs osmotiques), soins locaux. Allergie aux protéines du lait de vache : éviction (hydrolysat poussé). Invagination intestinale aiguë : réduction par lavement, chirurgie si échec. Diverticule de Meckel hémorragique : résection chirurgicale. Polype juvénile : polypectomie endoscopique.",
    PED, saisie=appariement(("Fissure anale", "Laxatif osmotique"), ("Allergie aux protéines du lait", "Hydrolysat poussé de protéines"), ("Diverticule de Meckel", "Résection chirurgicale"), ("Polype juvénile", "Polypectomie endoscopique"))))
C(Carte("hdig-forrest", "355-17", "scores", "Classification de Forrest", "match", 3,
    "Associe chaque aspect endoscopique d’ulcère à sa classe de Forrest.",
    ["Ia en jet, Ib en nappe, IIa vaisseau visible, III fond propre"],
    ["Hémostase si Ia, Ib, IIa", "Risque de récidive"],
    "Forrest",
    "Classification de Forrest : Ia saignement en jet, Ib saignement en nappe, IIa vaisseau visible non hémorragique, IIb caillot adhérent, IIc taches pigmentées, III fond propre. Un traitement endoscopique (adrénaline associée à un clip ou à une méthode thermique) est indiqué pour Ia, Ib et IIa, suivi d’IPP à forte dose 72 h ; une artériographie avec embolisation ou une chirurgie en cas d’échec.",
    ESGE, saisie=appariement(("Forrest Ia", "Saignement en jet"), ("Forrest Ib", "Saignement en nappe"), ("Forrest IIa", "Vaisseau visible"), ("Forrest III", "Fond propre"))))
C(Carte("hdig-endoscopie", "355-17", "prises-en-charge", "Place de l’endoscopie", "truefalse", 2,
    "Endoscopie dans les hémorragies digestives : vrai ou faux ?",
    ["Haute dans les 24 h, diagnostique et thérapeutique ; coloscopie préparée si basse"],
    ["12 h si varices", "Hémostase"],
    "Diagnostic et traitement",
    "L’endoscopie haute, réalisée dans les 24 h (12 h si suspicion de varices) après stabilisation, est diagnostique, pronostique (Forrest) et thérapeutique (clips, injection, thermocoagulation, ligature de varices). Dans l’hémorragie basse, une coloscopie après préparation colique est faite dans les 24 h ; une endoscopie haute est réalisée d’abord si l’hémorragie basse est massive (origine haute possible).",
    ESGE, saisie=vrai_faux("V L’endoscopie haute est faite dans les 24 h | L’endoscopie haute est faite après une semaine", "V Elle permet l’hémostase | Elle ne permet pas de geste d’hémostase", "F La coloscopie se fait sans préparation par principe | La coloscopie se fait après préparation colique", "V Une rectorragie massive peut venir du haut | Une rectorragie massive vient du côlon par principe")))
C(Carte("hdig-ulcere-suite", "355-13", "prises-en-charge", "Après une hémorragie ulcéreuse", "multi", 2,
    "Mesures après une hémorragie sur ulcère duodénal ?",
    ["Recherche et éradication de H. pylori, contrôle d’éradication, arrêt des AINS"],
    ["IPP", "Bénéfice cardiovasculaire"],
    "Récidive",
    "Après une hémorragie ulcéreuse : IPP, recherche de Helicobacter pylori (biopsies, sérologie si traitement par IPP) et éradication avec contrôle par test respiratoire, arrêt définitif des AINS ; reprise précoce de l’aspirine en prévention secondaire cardiovasculaire, sous IPP.",
    CDU, saisie=multiple("+Éradication de Helicobacter pylori", "+Contrôle de l’éradication", "+Arrêt des AINS", "+Reprise de l’aspirine sous IPP si indiquée", "Gastrectomie", "Arrêt définitif de l’aspirine de prévention secondaire")))

# Reprise de l’historique des anciennes cartes de l’item (retirées avant la révision).
HISTORIQUE = {
    "hdig-def": "edn-355-01-v58",
    "hdig-epid": "lot-355-02",
    "hdig-revelation": "lot-355-03",
    "hdig-diagnostic": "lot-355-04",
    "hdig-enfant-haut": "lot-355-05",
    "hdig-enfant-bas": "lot-355-06",
    "hdig-ulcere": "lot-355-07",
    "hdig-causes": "lot-355-08",
    "hdig-bio": "lot-355-09",
    "hdig-imagerie": "lot-355-10",
    "hdig-gravite": "lot-355-11",
    "hdig-urgences-enfant": "lot-355-12",
    "hdig-prevention": "lot-355-13",
    "hdig-urgence": "lot-355-14",
    "hdig-enfant-haut-ttt": "lot-355-15",
    "hdig-enfant-bas-ttt": "lot-355-16",
    "hdig-forrest": "lot-355-17"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hdig-v-gravite", "355-11", "signes", "Gravité d’une hémorragie digestive", "truefalse", 5,
    "Gravité d’une hémorragie digestive : vrai ou faux ?",
    ["Choc, transfusion, terrain, récidive"],
    ["Glasgow-Blatchford", "Cirrhose", "Pouls"],
    "Évaluation",
    "Gravité : signes de choc (tachycardie, hypotension, marbrures), besoins transfusionnels, terrain (âge, cirrhose, cardiopathie, anticoagulants), hémorragie active ou récidivante. Le score de Glasgow-Blatchford identifie les patients à très bas risque (≤ 1) gérables en ambulatoire. L’hémoglobine initiale peut être faussement rassurante (pas d’hémodilution).",
    ESGE, saisie=vrai_faux("V Un Glasgow-Blatchford ≤ 1 permet un suivi ambulatoire | Un Glasgow-Blatchford ≤ 1 impose la réanimation",
                           "V Une cirrhose aggrave le pronostic | Une cirrhose améliore le pronostic",
                           "F L’hémoglobine initiale reflète bien les pertes | L’hémoglobine initiale peut sous-estimer les pertes")))
C(Carte("hdig-v-iia", "355-12", "maladies", "Hémorragie basse urgente de l’enfant", "single", 6,
    "Nourrisson, crises de pleurs, pâleur, selles « gelée de groseille » : diagnostic ?",
    ["Invagination intestinale aiguë"],
    ["Boudin", "Échographie", "Lavement"],
    "Urgence pédiatrique",
    "Invagination intestinale aiguë du nourrisson (3 mois-3 ans) : crises douloureuses paroxystiques avec pâleur, refus du biberon, vomissements, rectorragies (gelée de groseille), boudin palpable. Échographie (image en cocarde) ; réduction par lavement sous contrôle radiologique ou chirurgie. Le diverticule de Meckel donne une rectorragie indolore abondante.",
    PED, saisie=unique("+Invagination intestinale aiguë", "Fissure anale", "Allergie aux protéines du lait", "Diverticule de Meckel")))
C(Carte("hdig-v-revelation", "355-03", "signes", "Modes de révélation", "truefalse", 5,
    "Modes de révélation d’une hémorragie digestive : vrai ou faux ?",
    ["Méléna : sang noir digéré"],
    ["Selles", "Vomissement", "Couleur"],
    "Vocabulaire",
    "Hématémèse : vomissement de sang (origine haute). Méléna : selles noires, goudronneuses, fétides (sang digéré, origine haute le plus souvent). Rectorragie : sang rouge par l’anus (origine basse). Hématochézie : sang rouge mêlé aux selles ; une hémorragie haute très abondante peut donner une hématochézie. Une anémie ferriprive peut révéler un saignement occulte.",
    CDU, saisie=vrai_faux("V Une hémorragie haute massive peut donner du sang rouge | Une hémorragie haute donne un méléna, pas de sang rouge",
                          "V Le fer oral peut noircir les selles | Le fer oral rend les selles rouges",
                          "F Le méléna évoque une origine anale | Le méléna évoque une origine haute")))
C(Carte("hdig-v-diag", "355-04", "signes", "Confirmer une hémorragie digestive", "multi", 5,
    "Éléments du diagnostic d’une hémorragie digestive ?",
    ["Toucher rectal, examen, endoscopie"],
    ["Doigtier", "Aspiration", "Dans les 24 h"],
    "Doigt puis tube",
    "Diagnostic : interrogatoire (AINS, anticoagulants, alcool, cirrhose), toucher rectal (méléna, rectorragie), recherche d’une hypertension portale, fibroscopie œso-gastro-duodénale dans les 24 h (12 h si haut risque ou cirrhose), coloscopie après préparation pour une hémorragie basse, angioscanner si hémorragie massive non localisée.",
    CDU, saisie=multiple("+Toucher rectal", "+Fibroscopie œso-gastro-duodénale", "+Recherche de prise d’AINS", "Lavement baryté", "Échographie testiculaire")))
C(Carte("hdig-v-bio", "355-09", "biologie", "Biologie d’une hémorragie digestive", "truefalse", 5,
    "Biologie d’une hémorragie digestive : vrai ou faux ?",
    ["NFS, groupe, RAI, hémostase, urée"],
    ["Transfusion", "Urée", "Coagulation"],
    "Urgence",
    "En urgence : hémoglobine (NFS), groupe sanguin, Rhésus, RAI (transfusion), TP-TCA (anticoagulant, cirrhose), ionogramme, urée et créatinine (une urée élevée avec créatinine normale évoque une hémorragie haute par digestion du sang), bilan hépatique. Cible transfusionnelle habituelle : Hb 7-8 g/dL.",
    ESGE, saisie=vrai_faux("V Une urée élevée isolée évoque une hémorragie haute | Une urée élevée évoque une hémorragie basse",
                           "V La cible transfusionnelle usuelle est 7-8 g/dL | La cible transfusionnelle usuelle est 12 g/dL",
                           "F Les RAI sont facultatives avant transfusion | Les RAI sont nécessaires à la transfusion")))
C(Carte("hdig-v-ulcere", "355-07", "maladies", "Ulcère hémorragique", "match", 6,
    "Associe chaque élément de l’ulcère hémorragique à sa donnée.",
    ["Cause : AINS, H. pylori ; traitement : IPP, endoscopie"],
    ["Facteurs", "Forrest", "Éradication"],
    "Le plus fréquent en haut",
    "L’ulcère gastroduodénal est la première cause d’hémorragie digestive haute. Facteurs : AINS et aspirine, Helicobacter pylori. Traitement : IPP IV forte dose, endoscopie dans les 24 h avec hémostase endoscopique si stigmates à haut risque (Forrest Ia, Ib, IIa), recherche et éradication d’H. pylori, arrêt des AINS.",
    ESGE, saisie=appariement(("Facteur médicamenteux", "AINS"), ("Facteur infectieux", "Helicobacter pylori"), ("Traitement médical", "IPP intraveineux"), ("Saignement actif en jet", "Hémostase endoscopique"))))
C(Carte("hdig-v-causes", "355-08", "etiologies", "Causes d’hémorragie digestive", "single", 6,
    "Cirrhotique, hématémèse abondante. Cause la plus probable ?",
    ["Varices œsophagiennes"],
    ["Hypertension portale", "Terlipressine", "Ligature"],
    "Terrain",
    "Causes hautes : ulcère gastroduodénal (première cause), rupture de varices œsophagiennes ou gastriques (cirrhose, hypertension portale : vasoactif, antibioprophylaxie, ligature), œsophagite, Mallory-Weiss, cancer. Causes basses : diverticules, angiodysplasies, colite ischémique, cancer colorectal, hémorroïdes.",
    BAVENO, saisie=unique("+Varices œsophagiennes", "Diverticulose sigmoïdienne", "Hémorroïdes internes", "Angiodysplasie colique droite")))
C(Carte("hdig-w-grav-score", "355-11", "scores", "Gravité d’une hémorragie digestive haute", "single", 6,
    "Score identifiant les hémorragies digestives hautes à très faible risque, gérables en ambulatoire ?",
    ["Glasgow-Blatchford"],
    ["Urée", "Hémoglobine", "Pré-endoscopique"],
    "Sortie précoce",
    "Le score de Glasgow-Blatchford (urée, hémoglobine, PAS, pouls, méléna, syncope, hépatopathie, insuffisance cardiaque) ≤ 1 identifie un très faible risque, permettant une prise en charge ambulatoire.",
    ESGE, saisie=unique("+Glasgow-Blatchford", "Child-Pugh", "MELD", "Score de Forrest après endoscopie")))
C(Carte("hdig-w-meckel", "355-12", "maladies", "Diverticule de Meckel", "single", 6,
    "Jeune enfant, rectorragie abondante indolore, sans autre signe : diagnostic ?",
    ["Diverticule de Meckel"],
    ["Muqueuse gastrique ectopique", "Scintigraphie", "Iléon"],
    "Hémorragie indolore",
    "Le diverticule de Meckel, contenant de la muqueuse gastrique ectopique, donne une rectorragie abondante indolore chez le jeune enfant ; scintigraphie au technétium. L’invagination associe douleurs paroxystiques et « gelée de groseille ».",
    PED, saisie=unique("+Diverticule de Meckel", "Invagination intestinale aiguë", "Fissure anale", "Allergie aux protéines du lait de vache")))
C(Carte("hdig-w-rev-hemat", "355-03", "signes", "Modes de révélation", "single", 6,
    "Émission de sang rouge par l’anus d’origine haute, massive : nom ?",
    ["Hématochézie"],
    ["Transit accéléré", "Choc", "Haute"],
    "Saignement abondant",
    "Hématémèse : vomissement de sang ; méléna : sang noir digéré ; rectorragie : sang rouge d’origine basse ; hématochézie : sang rouge d’origine haute, si abondante et transit rapide.",
    CDU, saisie=unique("+Hématochézie", "Méléna", "Hématémèse", "Rectorragie d’origine hémorroïdaire")))
C(Carte("hdig-w-diag-tr", "355-04", "signes", "Diagnostic d’une hémorragie digestive", "single", 6,
    "Suspicion d’hémorragie digestive sans extériorisation : geste clinique clé ?",
    ["Toucher rectal"],
    ["Doigtier", "Méléna", "Examen"],
    "Preuve du saignement",
    "Le toucher rectal recherche un méléna ou du sang rouge. L’hémoglobine initiale peut être faussement rassurante (hémodilution différée) ; l’endoscopie localise la lésion.",
    CDU, saisie=unique("+Toucher rectal", "Signe de Murphy", "Palpation des aires ganglionnaires", "Auscultation abdominale prolongée")))
C(Carte("hdig-w-bio-uree", "355-09", "biologie", "Biologie d’une hémorragie digestive", "single", 6,
    "Anomalie biologique évoquant une hémorragie digestive haute ?",
    ["Urée augmentée"],
    ["Digestion des protéines", "Rapport", "Créatinine"],
    "Absorption intestinale",
    "Une élévation de l’urée, disproportionnée par rapport à la créatinine, évoque une hémorragie digestive haute (digestion et absorption des protéines du sang). Bilan : NFS, groupe, RAI, hémostase, ionogramme, bilan hépatique.",
    CDU, saisie=unique("+Urée augmentée", "Lipase augmentée", "Hyperkaliémie isolée", "Hypercalcémie avec phosphore bas")))
C(Carte("hdig-w-def", "355-01", "maladies", "Définition d’une hémorragie digestive", "single", 6,
    "Hémorragie d’un ulcère bulbaire duodénal : haute ou basse ?",
    ["Haute"],
    ["Angle", "Duodénum", "Repère"],
    "Treitz",
    "L’hémorragie digestive haute naît en amont de l’angle duodéno-jéjunal (de Treitz) : œsophage, estomac, duodénum. En aval : hémorragie digestive basse.",
    CDU, saisie=unique("+Haute", "Basse", "Moyenne", "Intermédiaire jéjunale")))
C(Carte("hdig-w-prev-ipp", "355-13", "medicaments", "Prévention du saignement digestif", "single", 6,
    "Sujet de {70-85} ans sous AINS au long cours : prévention du saignement ?",
    ["IPP associé"],
    ["Gastroprotection", "Âge", "Ulcère"],
    "Prophylaxie",
    "Un IPP est associé aux AINS chez les sujets à risque (> 65 ans, antécédent ulcéreux, association antiagrégant ou anticoagulant, corticoïdes). Recherche et éradication de H. pylori si antécédent d’ulcère.",
    CDU, saisie=unique("+IPP associé", "Antiacide à la demande", "Arrêt de l’alimentation", "Doublement de la dose de l’AINS")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("hdig-y-ur1", "355-14", "prises-en-charge", "Érythromycine avant endoscopie", "single", 5,
    "Hémorragie digestive haute : intérêt de l’érythromycine IV avant l’endoscopie ?",
    ["Vidanger l’estomac"],
    ["Motilité", "Caillots", "Visibilité"],
    "Préparation",
    "Érythromycine IV 30 à 120 min avant l’endoscopie pour vidanger l’estomac (meilleure visibilité), puis endoscopie haute dans les 24 h après stabilisation.",
    ESGE, saisie=unique("+Vidanger l’estomac", "Traiter Helicobacter pylori", "Prévenir l’infection d’ascite", "Réduire l’acidité gastrique")))
C(Carte("hdig-y-ur2", "355-14", "prises-en-charge", "Hémorragie et hypertension portale", "truefalse", 5,
    "Hémorragie digestive du cirrhotique : vrai ou faux ?",
    ["Vrai"],
    ["Durée", "Antibiotique", "TIPS"],
    "Baveno",
    "Dès la suspicion d’hémorragie par hypertension portale : vasoactif (terlipressine, somatostatine) pour 2 à 5 jours, antibioprophylaxie par ceftriaxone 1 g/j pendant 7 jours au plus, transfusion restrictive, ligature endoscopique ; TIPS précoce chez les patients à haut risque.",
    BAVENO, saisie=vrai_faux("V Le vasoactif débute dès la suspicion | Le vasoactif attend l’endoscopie",
                           "V L’antibioprophylaxie dure 7 jours au plus | L’antibioprophylaxie dure 6 semaines",
                           "V Un TIPS précoce se discute chez les patients à haut risque | Un TIPS est contre-indiqué chez les patients à haut risque")))
C(Carte("hdig-y-ur3", "355-14", "seuils", "Transfusion dans l’hémorragie digestive", "range", 5,
    "Hémorragie digestive : seuil transfusionnel habituel sans comorbidité (g/dL) ?",
    ["7"],
    ["Restrictif", "Portale", "Cœur"],
    "Cible",
    "Transfusion restrictive : seuil vers 7 g/dL et cible d’hémoglobine 7 à 8 g/dL ; seuil plus élevé chez le coronarien ; une transfusion libérale augmente la pression portale et le resaignement.",
    ESGE, saisie=curseur("Hémoglobine (g/dL)", 7, 4, 12, 0.5, "g/dL")))
C(Carte("hdig-y-ur4", "355-14", "medicaments", "Antithrombotiques et hémorragie", "truefalse", 5,
    "Antithrombotiques et hémorragie digestive : vrai ou faux ?",
    ["Vrai"],
    ["Reprise", "Indication", "Thrombose"],
    "Gestion",
    "Gestion des antithrombotiques : arrêt et antagonisation si hémorragie grave ; la reprise de l’anticoagulation se discute rapidement selon l’indication (risque thrombotique) ; l’aspirine de prévention secondaire est reprise précocement.",
    ESGE, saisie=vrai_faux("V La reprise de l’anticoagulation se discute rapidement | L’anticoagulation est arrêtée définitivement",
                         "V L’aspirine de prévention secondaire est reprise tôt | L’aspirine de prévention secondaire est arrêtée à vie",
                         "V La décision tient compte du risque thrombotique | La décision ignore le risque thrombotique")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("hdig-u-gb1", "355-11", "scores", "Score de Glasgow-Blatchford", "single", 5,
    "Hémorragie digestive haute : score de Glasgow-Blatchford autorisant l’ambulatoire ?",
    ["≤ 1"],
    ["Faible risque", "Urée", "Hémoglobine"],
    "Score",
    "Un score de Glasgow-Blatchford ≤ 1 identifie un très faible risque permettant une prise en charge ambulatoire ; l’hémoglobine initiale peut être faussement rassurante.",
    ESGE, saisie=unique("+≤ 1", "≤ 6", "≤ 10", "≥ 12")))
C(Carte("hdig-u-gb2", "355-11", "signes", "Gravité de l’hémorragie digestive", "truefalse", 5,
    "Hémorragie digestive : vrai ou faux ?",
    ["Hémoglobine initiale trompeuse"],
    ["Recoloration", "Choc", "Hémodilution"],
    "Gravité",
    "Signes de gravité : tachycardie, hypotension, allongement du temps de recoloration, marbrures, troubles de conscience ; l’hémoglobine initiale peut être faussement rassurante (pas encore d’hémodilution).",
    CDU, saisie=vrai_faux("V L’hémoglobine initiale peut être faussement rassurante | L’hémoglobine initiale reflète fidèlement la perte",
                          "V Un allongement du temps de recoloration est un signe de gravité | Le temps de recoloration est sans intérêt",
                          "V Un score de Glasgow-Blatchford ≤ 1 permet l’ambulatoire | Un score de Glasgow-Blatchford ≤ 1 impose la réanimation")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("hdig-q-ulc1", "355-07", "methodologie", "Endoscopie : délai", "single", 4,
    "Hémorragie digestive haute stabilisée : délai de l’endoscopie ?",
    ["Dans les 24 heures"],
    ["Hémostase", "Fibroscopie", "Stigmates"],
    "Délai",
    "L’ulcère gastroduodénal est la cause la plus fréquente d’hémorragie digestive haute ; viennent ensuite les varices œso-gastriques chez le cirrhotique, les œsophagites, le syndrome de Mallory-Weiss ; endoscopie dans les 24 h avec hémostase endoscopique si stigmates à haut risque.",
    ESGE, saisie=unique("+Dans les 24 heures", "Dans la semaine", "À un mois", "Après six mois de traitement")))
C(Carte("hdig-q-ulc2", "355-07", "etiologies", "Mallory-Weiss", "single", 4,
    "Hématémèse après vomissements répétés, alcoolisation : diagnostic ?",
    ["Syndrome de Mallory-Weiss"],
    ["Déchirure", "Cardia", "Efforts"],
    "Cause",
    "Le syndrome de Mallory-Weiss est une déchirure muqueuse du cardia après efforts de vomissements, souvent après alcoolisation.",
    CDU, saisie=unique("+Syndrome de Mallory-Weiss", "Ulcère duodénal", "Cancer gastrique", "Angiodysplasie du grêle proximal")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("hdig-j-def1", "355-01", "signes", "Hémorragie digestive basse", "single", 5,
    "Hémorragie d’un diverticule colique : classification ?",
    ["Basse"],
    ["Angle de Treitz", "Aval"],
    "Définition",
    "L’hémorragie digestive haute naît en amont de l’angle de Treitz (œsophage, estomac, duodénum) ; la basse en aval (grêle distal, côlon, rectum, anus). Une rectorragie abondante peut toutefois venir d’une lésion haute.",
    CDU, saisie=unique("+Basse", "Haute", "Moyenne", "Mixte")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("hdig-h-dg1", "355-04", "imagerie", "Hémorragie massive : angioscanner", "single", 5,
    "Hémorragie digestive massive non localisée par l’endoscopie : examen ?",
    ["Angioscanner"],
    ["Embolisation", "Saignement actif"],
    "Diagnostic",
    "Endoscopie haute en première intention (dans les 24 h) ; coloscopie après préparation pour une hémorragie basse ; angioscanner si hémorragie massive non localisée, permettant une embolisation.",
    ESGE, saisie=unique("+Angioscanner", "Transit baryté", "IRM abdominale", "Échographie abdominale")))
C(Carte("hdig-h-cau1", "355-08", "etiologies", "HDH : Dieulafoy", "single", 6,
    "Hématémèse massive, artère sous-muqueuse saignant à travers une petite ulcération gastrique : lésion ?",
    ["Lésion de Dieulafoy"],
    ["Endoscopie", "Haute"],
    "Étiologie",
    "Causes hautes : ulcère gastroduodénal, varices œsophagiennes et gastropathie d’hypertension portale, Mallory-Weiss, œsophagite, lésion de Dieulafoy, cancer. Causes basses : diverticules, angiodysplasies, cancer, colites, causes proctologiques.",
    CDU, saisie=unique("+Lésion de Dieulafoy", "Syndrome de Mallory-Weiss", "Varice gastrique", "Ulcère de stress")))
C(Carte("hdig-h-iia1", "355-12", "methodologie", "IIA : traitement", "single", 5,
    "Invagination intestinale aiguë du nourrisson sans péritonite : traitement ?",
    ["Lavement sous contrôle radiologique"],
    ["Pneumatique", "Échographie"],
    "Urgence",
    "IIA : crises douloureuses paroxystiques avec pâleur, refus du biberon, rectorragies « gelée de groseille » ; échographie (image en cocarde) ; réduction par lavement sous contrôle radiologique (pneumatique ou hydrostatique), chirurgie si échec ou péritonite. Diverticule de Meckel : rectorragie abondante indolore.",
    PED, saisie=unique("+Lavement sous contrôle radiologique", "Laparotomie d’emblée", "Surveillance et antalgiques", "Coloscopie de réduction sous anesthésie")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("hdig-e-asp1", "355-13", "medicaments", "Aspirine après hémorragie", "single", 5,
    "Hémorragie ulcéreuse sous aspirine en prévention secondaire : reprise ?",
    ["Précoce, avec IPP"],
    ["Cardiovasculaire", "Thrombose", "Bénéfice"],
    "Reprise",
    "Après une hémorragie ulcéreuse : reprise précoce de l’aspirine en prévention secondaire cardiovasculaire, associée à un IPP ; recherche et éradication de H. pylori (sérologie si traitement par IPP).",
    ESGE, saisie=unique("+Précoce, avec IPP", "Arrêt définitif", "Après 6 mois", "Remplacée par AINS")))
C(Carte("hdig-e-hp1", "355-13", "biologie", "H. pylori sous IPP", "single", 5,
    "Recherche d’H. pylori chez un patient sous IPP : test non faussé ?",
    ["Sérologie"],
    ["Faux négatif", "Biopsie", "Test respiratoire"],
    "Test",
    "Les IPP négativent faussement les tests directs (biopsie, test respiratoire) ; la sérologie n’est pas affectée.",
    CDU, saisie=unique("+Sérologie", "Test respiratoire", "Test rapide à l’uréase", "Culture de biopsie")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("hdig-n-enf1", "355-05", "etiologies", "Hématémèse de l’enfant", "match", 5,
    "Hématémèse : associer âge ou contexte et cause",
    ["Associer"],
    ["Pédiatrie", "Origine"],
    "Causes",
    "Hématémèse de l’enfant : nouveau-né allaité (sang maternel dégluti, crevasses du mamelon : test d’Apt), ulcère de stress en réanimation, œsophagite, ingestion de caustique ou de corps étranger, varices œsophagiennes (cavernome porte), syndrome de Mallory-Weiss.",
    PED, saisie=appariement(("Nouveau-né allaité", "Sang maternel dégluti"), ("Réanimation", "Ulcère de stress"), ("Hypertension portale", "Cavernome porte"), ("Vomissements répétés", "Mallory-Weiss"))))
C(Carte("hdig-n-enf2", "355-05", "biologie", "Sang maternel dégluti", "single", 5,
    "Nouveau-né, hématémèse : test distinguant le sang maternel ?",
    ["Test d’Apt"],
    ["Hémoglobine fœtale", "Allaitement"],
    "Test",
    "Le test d’Apt distingue l’hémoglobine fœtale (résistante aux alcalins) du sang maternel dégluti (crevasses du mamelon).",
    PED, saisie=unique("+Test d’Apt", "Test de Coombs", "Test de Kleihauer", "Test de Schilling")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("hdig-r-ped1", "355-15", "prises-en-charge", "Hématémèse de l’enfant", "multiple", 5,
    "Hématémèse de l’enfant : prise en charge ?",
    ["Voie veineuse", "Remplissage si besoin", "IPP", "Endoscopie si abondante ou récidivante"],
    ["Varices", "Hémostase"],
    "Prise en charge",
    "Voie veineuse, remplissage si besoin, groupe et transfusion selon tolérance, IPP ; endoscopie si hémorragie abondante ou récidivante (hémostase) ; varices œsophagiennes : traitement vasoactif et ligature des varices.",
    PED, saisie=multiple("+Voie veineuse", "+Remplissage si besoin", "+IPP", "+Endoscopie si abondante ou récidivante", "Sonde de Blakemore d’emblée", "Retour au domicile sans surveillance")))
C(Carte("hdig-r-rev1", "355-03", "signes", "Révélations d’une hémorragie digestive", "match", 4,
    "Associer présentation et définition",
    ["Associer"],
    ["Hémorragie", "Couleur"],
    "Révélation",
    "Hématémèse : vomissement de sang rouge ou en marc de café ; méléna : selles noires, saignement en amont du côlon droit ; hématochézie : sang rouge par l’anus, saignement bas ou haut abondant avec transit rapide ; autres révélations : anémie ferriprive, choc hémorragique.",
    CDU, saisie=appariement(("Hématémèse", "Vomissement de sang"), ("Méléna", "Selles noires"), ("Hématochézie", "Sang rouge par l’anus"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("hdig-t-img1", "355-10", "imagerie", "Imagerie de l’hémorragie digestive", "truefalse", 4,
    "Hémorragie digestive : vrai ou faux ?",
    ["Évaluer"],
    ["Angioscanner", "Grêle"],
    "Indications",
    "Endoscopie en premier ; angioscanner si hémorragie basse grave, instable ou endoscopie impossible : localise le saignement (fuite de produit de contraste) et guide l’embolisation ; vidéocapsule pour un saignement d’origine grêlique après endoscopies haute et basse normales.",
    ESGE, saisie=vrai_faux("V Angioscanner si hémorragie basse grave | Angioscanner contre-indiqué", "V Vidéocapsule si endoscopies normales | Vidéocapsule en première intention", "V Fuite de contraste localise le saignement | Fuite de contraste sans intérêt")))
C(Carte("hdig-t-enf1", "355-16", "prises-en-charge", "Rectorragie de l’enfant : traitement", "match", 4,
    "Hémorragie basse de l’enfant : traitement ?",
    ["Appariement"],
    ["Cause", "Âge"],
    "Traitement",
    "Fissure anale : régularisation du transit, soins locaux. Invagination intestinale aiguë : lavement de réduction (hydrostatique ou pneumatique) sous contrôle échographique, chirurgie si échec. Polype juvénile : polypectomie endoscopique. Diverticule de Meckel : résection chirurgicale.",
    PED, saisie=appariement(("Fissure anale", "Régularisation du transit"), ("Invagination intestinale aiguë", "Lavement de réduction"), ("Polype juvénile", "Polypectomie"), ("Diverticule de Meckel", "Résection chirurgicale"))))
C(Carte("hdig-t-enf2", "355-06", "etiologies", "Causes de rectorragies selon l’âge", "match", 4,
    "Rectorragie de l’enfant : cause typique ?",
    ["Appariement"],
    ["Âge", "Fréquence"],
    "Étiologies",
    "Nouveau-né prématuré : entérocolite ulcéronécrosante. Nourrisson : allergie aux protéines du lait de vache, invagination. Fissure anale : la plus fréquente. Enfant de 2 à 8 ans : polype juvénile. Purpura rhumatoïde, infections (colites bactériennes), diverticule de Meckel.",
    PED, saisie=appariement(("Prématuré", "Entérocolite ulcéronécrosante"), ("Enfant de 4 ans, indolore", "Polype juvénile"), ("Purpura des membres", "Purpura rhumatoïde"), ("Saignement abondant indolore", "Diverticule de Meckel"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("hdig-l-end1", "355-17", "scores", "Classification de Forrest", "match", 4,
    "Stade de Forrest et aspect : appariez.",
    ["Appariement"],
    ["Ulcère", "Endoscopie"],
    "Forrest",
    "Forrest : Ia saignement en jet, Ib suintement, IIa vaisseau visible, IIb caillot adhérent, IIc taches pigmentées, III fond propre. Hémostase endoscopique des stades à haut risque (Ia, Ib, IIa ; IIb discuté) : adrénaline associée à un clip ou à une méthode thermique, suivie d’IPP à forte dose 72 h.",
    ESGE, saisie=appariement(("Ia", "Saignement en jet"), ("IIa", "Vaisseau visible"), ("IIb", "Caillot adhérent"), ("IIc", "Taches pigmentées"))))
C(Carte("hdig-l-end2", "355-17", "prises-en-charge", "Délai de l’endoscopie", "truefalse", 3,
    "Hémorragie digestive haute : endoscopie, vrai ou faux ?",
    ["Évaluer"],
    ["Ulcère", "Varices"],
    "Délai",
    "Endoscopie dans les 24 h (12 h si suspicion de varices ou instabilité après réanimation) ; hémostase endoscopique : adrénaline associée à un clip (pas d’adrénaline seule), ligature des varices. Une rectorragie abondante avec instabilité peut être d’origine haute possible : gastroscopie d’abord. IPP à forte dose 72 h après hémostase d’un ulcère.",
    ESGE, saisie=vrai_faux("V 12 h si suspicion de varices | 72 h si suspicion de varices", "V Adrénaline associée à un clip | Adrénaline en monothérapie", "V Rectorragie massive : origine haute possible | Rectorragie massive : origine basse certaine")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("hdig-p-eti2", "355-07", "prises-en-charge", "Ulcère hémorragique", "multiple", 3,
    "Ulcère hémorragique : prise en charge ?",
    ["IPP IV à forte dose", "Endoscopie dans les 24 h", "Hémostase endoscopique si stigmates à haut risque"],
    ["Hémorragie", "Estomac"],
    "Traitement",
    "IPP IV à forte dose, endoscopie dans les 24 h avec hémostase endoscopique si stigmates à haut risque (saignement actif, vaisseau visible), arrêt des AINS, recherche et éradication d’Helicobacter pylori.",
    ESGE, saisie=multiple("+IPP IV à forte dose", "+Endoscopie dans les 24 h", "+Hémostase endoscopique si stigmates à haut risque", "Chirurgie en première intention", "Poursuite des AINS")))
C(Carte("hdig-p-def1", "355-01", "maladies", "Hémorragie haute ou basse", "truefalse", 3,
    "Hémorragies digestives : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hémorragie", "Définition"],
    "Définition",
    "Hémorragie haute : en amont de l’angle de Treitz ; basse : en aval (intestin grêle distal, côlon, rectum). Une rectorragie abondante peut toutefois venir d’une lésion haute (transit accéléré).",
    CDU, saisie=vrai_faux("V Limite : angle de Treitz | Limite : valvule iléo-cæcale", "V Rectorragie abondante possible d’origine haute | Rectorragie d’origine basse par définition", "V Grêle distal : hémorragie basse | Grêle distal : hémorragie haute")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("hdig-n2-cau1", "355-08", "etiologies", "Causes d’hémorragie digestive", "match", 2,
    "Cause d’hémorragie digestive et siège : appariez.",
    ["Appariement"],
    ["Tube digestif", "Saignement"],
    "Siège",
    "Hautes : ulcère gastroduodénal (première cause), varices œsophagiennes, gastropathie d’hypertension portale, œsophagite, Mallory-Weiss. Basses : diverticules, angiodysplasies, cancer colorectal, colites, pathologie anale (hémorroïdes).",
    CDU, saisie=appariement(("Ulcère bulbaire", "Haute"), ("Diverticulose", "Basse"), ("Mallory-Weiss", "Haute (œsophage)"), ("Hémorroïdes", "Basse (anus)"))))
C(Carte("hdig-n2-mec1", "355-12", "maladies", "Diverticule de Meckel", "truefalse", 3,
    "Diverticule de Meckel hémorragique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Rectorragie"],
    "Meckel",
    "Rectorragie indolore abondante de l’enfant : diverticule de Meckel contenant de la muqueuse gastrique ectopique ; scintigraphie au pertechnétate de technétium. L’invagination (2 mois-2 ans) donne au contraire des crises de pleurs paroxystiques avec pâleur, refus du biberon, puis rectorragies.",
    PED, saisie=vrai_faux("V Muqueuse gastrique ectopique | Muqueuse colique ectopique", "V Saignement plutôt indolore | Crises douloureuses avec pâleur", "V Scintigraphie au technétium | Lavement baryté diagnostique")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("hdig-q2-dia1", "355-04", "prises-en-charge", "Hémorragie digestive : diagnostic", "truefalse", 3,
    "Hémorragie digestive : sonde et délai d’endoscopie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Saignement", "Endoscopie"],
    "Diagnostic",
    "Le diagnostic repose sur l’interrogatoire et l’examen (hématémèse, méléna, rectorragie ; toucher rectal), en éliminant un sang dégluti d’origine ORL. La sonde nasogastrique n’est pas systématique. Endoscopie haute dans les 24 h (12 h si haut risque), recherche d’une hypertension portale ; coloscopie après préparation pour une hémorragie basse.",
    ESGE, saisie=vrai_faux("V Sonde nasogastrique selon le cas | Sonde nasogastrique posée d’emblée", "V Endoscopie en 12 h si haut risque | Endoscopie à 72 h si haut risque", "V Éliminer un saignement ORL dégluti | Saignement ORL sans intérêt")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("hdig-z2-ulc1", "355-07", "etiologies", "Causes d’hémorragie digestive haute", "match", 2,
    "Associer chaque cause d’hémorragie digestive haute à son contexte.",
    ["Appariement"],
    ["Estomac", "Saignement"],
    "Causes",
    "L’ulcère gastroduodénal est la cause la plus fréquente (environ un tiers à la moitié des cas : AINS, Helicobacter pylori) ; viennent ensuite les varices œso-gastriques chez le cirrhotique, le syndrome de Mallory-Weiss (souvent après alcoolisation et vomissements), l’œsophagite, les tumeurs. Stigmates endoscopiques : saignement actif, vaisseau visible, caillot adhérent.",
    CDU, saisie=appariement(("Ulcère gastroduodénal", "AINS"), ("Varices œsophagiennes", "Cirrhose"), ("Mallory-Weiss", "Vomissements répétés"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("hdig-b3-grav1", "355-11", "signes", "Hémorragie digestive : gravité", "multiple", 2,
    "Hémorragie digestive : signes de gravité ?",
    ["Lactates élevés", "Troubles de conscience", "Hématémèse persistante"],
    ["Saignement", "Urgence"],
    "Gravité",
    "Gravité d’une hémorragie digestive : choc (tachycardie, hypotension, lactates élevés), troubles de conscience, hématémèse persistante ou rectorragie abondante, besoins transfusionnels, terrain (cirrhose, cardiopathie, âge), hémoglobine initiale trompeuse ; score de Glasgow-Blatchford ≤ 1 identifie un très faible risque permettant une prise en charge ambulatoire.",
    ESGE, saisie=multiple("+Lactates élevés", "+Troubles de conscience", "+Hématémèse persistante", "Hémoglobine initiale à 13 g/dL", "Pouls à 70/min")))
C(Carte("hdig-b3-bas1", "355-08", "etiologies", "Hémorragie digestive basse : causes", "multiple", 2,
    "Hémorragie digestive basse : causes ?",
    ["Diverticules", "Angiodysplasies", "Pathologie anale"],
    ["Côlon", "Saignement"],
    "Basses",
    "Causes hautes : ulcère gastroduodénal (première cause), varices œsophagiennes et gastropathie d’hypertension portale, Mallory-Weiss, œsophagite, Dieulafoy, cancer. Causes basses : diverticules, angiodysplasies, cancer colorectal, colites (ischémique, infectieuse, MICI), pathologie anale (hémorroïdes, fissure).",
    CDU, saisie=multiple("+Diverticules", "+Angiodysplasies", "+Pathologie anale", "Syndrome de Mallory-Weiss", "Ulcère duodénal")))
C(Carte("hdig-b3-cir1", "355-14", "prises-en-charge", "Cirrhotique : transfusion", "truefalse", 3,
    "Hémorragie du cirrhotique : transfusion et traitements, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cirrhose", "Transfusion"],
    "Cirrhose",
    "Hémorragie digestive haute grave : voies veineuses, remplissage, transfusion (seuil 7 g/dL, 9 à 10 chez le coronarien), puis endoscopie haute dans les 24 h après stabilisation, érythromycine IV avant ; cirrhotique : vasoactif (terlipressine, somatostatine) pour 2 à 5 jours, antibioprophylaxie, transfusion restrictive car une transfusion libérale augmente la pression portale ; antithrombotiques : antagonisation si hémorragie grave.",
    BAVENO, saisie=vrai_faux("V Transfusion restrictive | Transfusion libérale", "V Vasoactif pour 2 à 5 jours | Vasoactif pour 24 heures", "V Antibioprophylaxie | Pas d’antibiotique")))
C(Carte("hdig-b3-diag1", "355-04", "imagerie", "Hémorragie basse : coloscopie", "unique", 2,
    "Hémorragie digestive basse stabilisée : examen diagnostique ?",
    ["Coloscopie après préparation"],
    ["Côlon", "Endoscopie"],
    "Basse",
    "Le diagnostic repose sur l’interrogatoire, l’examen (toucher rectal, recherche d’une hypertension portale) et l’évaluation hémodynamique ; l’endoscopie localise la lésion : endoscopie haute dans les 24 h, coloscopie après préparation pour une hémorragie basse ; angioscanner si hémorragie massive non localisée.",
    ESGE, saisie=unique("+Coloscopie après préparation", "Transit baryté", "Scintigraphie osseuse", "Échographie abdominale")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("hdig-c3-rect1", "355-01", "signes", "Rectorragie d’origine haute", "unique", 3,
    "Hémorragie haute pouvant se manifester par une rectorragie : condition ?",
    ["Saignement abondant avec transit accéléré"],
    ["Saignement", "Transit"],
    "Condition",
    "Hémorragie digestive haute : au-dessus de l’angle de Treitz (hématémèse, méléna) ; basse : en dessous (rectorragie, parfois méléna si côlon droit) ; une hémorragie haute très abondante peut donner une rectorragie en cas de transit accéléré, signe de gravité.",
    CDU, saisie=unique("+Saignement abondant avec transit accéléré", "Saignement minime et transit ralenti", "Ulcère gastrique cicatrisé", "Prise d’IPP au long cours à double dose pendant plusieurs mois")))
C(Carte("hdig-c3-hp1", "355-13", "biologie", "H. pylori sous IPP", "unique", 3,
    "H. pylori : délai d’arrêt des IPP avant test respiratoire ?",
    ["2 semaines"],
    ["Estomac", "Test"],
    "Délai",
    "Après une hémorragie ulcéreuse : recherche et éradication d’H. pylori (contrôle de l’éradication), IPP si AINS à risque, réévaluer anticoagulant et antiagrégant ; les IPP négativent faussement les tests directs (test respiratoire, biopsies) : arrêt 2 semaines avant ; la sérologie n’est pas faussée ; varices : le propranolol et la ligature préviennent la récidive.",
    ESGE, saisie=unique("+2 semaines", "24 heures", "3 mois", "Pas d’arrêt nécessaire")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("hdig-g3-hip1", "355-04", "signes", "Hémorragie digestive haute : signes", "multiple", 2,
    "Hémorragie digestive haute : manifestations possibles ?",
    ["Hématémèse", "Méléna", "Rectorragies si saignement massif"],
    ["Digestif", "Urgence"],
    "Manifestations",
    "Hémorragie digestive : haute (en amont de l’angle de Treitz) : hématémèse, méléna, rectorragies si massive, élévation de l’urée ; basse : rectorragies ; diagnostic : toucher rectal, examen des selles, hémoglobine (initialement normale), retentissement hémodynamique ; endoscopie haute dans les 24 h (12 h si grave ou cirrhose).",
    CDU, saisie=multiple("+Hématémèse", "+Méléna", "+Rectorragies si saignement massif", "Hyposidérémie isolée", "Hémoptysie")))
C(Carte("hdig-g3-vx1", "355-13", "prises-en-charge", "Cirrhose : prévention des varices", "multiple", 3,
    "Cirrhose avec grosses varices œsophagiennes : prévention primaire ?",
    ["Propranolol", "Carvédilol", "Ligature élastique"],
    ["Foie", "Varices"],
    "Prévention",
    "Prévention de l’hémorragie digestive : AINS : IPP si facteurs de risque ; H. pylori : éradication ; cirrhose avec varices œsophagiennes de grande taille : bêtabloquant non cardiosélectif (propranolol, carvédilol) ou ligature élastique ; prévention secondaire : bêtabloquant + ligatures.",
    BAVENO, saisie=multiple("+Propranolol", "+Carvédilol", "+Ligature élastique", "Aspirine à faible dose", "Dérivés nitrés seuls")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("hdig-h3-def1", "355-01", "signes", "Hémorragie digestive : haute ou basse", "match", 2,
    "Associer chaque saignement à son origine habituelle",
    ["Appariement"],
    ["Intestin", "Sang"],
    "Définition",
    "Hémorragie digestive haute : en amont de l’angle de Treitz (hématémèse, méléna) ; basse : en aval (rectorragie, parfois méléna si côlon droit) ; une hématochézie abondante peut venir d’une hémorragie haute massive.",
    CDU, saisie=appariement(("Hématémèse", "Hémorragie haute"), ("Rectorragie", "Hémorragie basse"), ("Méléna", "Haute le plus souvent"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("hdig-k3-iia1", "355-12", "maladies", "Invagination intestinale aiguë", "truefalse", 2,
    "Invagination intestinale aiguë du nourrisson : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Intestin"],
    "IIA",
    "Invagination intestinale aiguë du nourrisson (pic 2 mois-2 ans, souvent 3 mois-3 ans) : crises de pleurs paroxystiques avec pâleur, refus du biberon, vomissements, rectorragies tardives, boudin palpable ; échographie ; réduction par lavement sous contrôle radiologique, chirurgie si échec ou péritonite.",
    CDU, saisie=vrai_faux("V Crises de pleurs paroxystiques avec pâleur | Pleurs continus avec rougeur", "V Réduction par lavement radiologique | Réduction par sonde nasogastrique", "F Pic après 10 ans | Pic avant 2 ans")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("hdig-m3-dg1", "355-04", "prises-en-charge", "Hémorragie digestive : diagnostic", "truefalse", 2,
    "Hématémèse ou méléna : localisation et endoscopie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Estomac"],
    "Diagnostic",
    "Le diagnostic repose sur l’interrogatoire (hématémèse, méléna, rectorragies, médicaments gastrotoxiques, anticoagulants, cirrhose) et l’évaluation hémodynamique ; hémorragie haute : lésion en amont de l’angle de Treitz, fibroscopie œso-gastro-duodénale dans les 24 h (plus tôt si instable) ; recherche d’une hypertension portale ; hémorragie basse : coloscopie après préparation ; l’endoscopie localise la lésion et permet l’hémostase.",
    ESGE, saisie=vrai_faux("V Haute : en amont de l’angle de Treitz | Haute : en aval de l’angle de Treitz", "V Fibroscopie dans les 24 h | Fibroscopie à 1 mois", "F Coloscopie sans préparation pour une hémorragie basse | Coloscopie après préparation")))
C(Carte("hdig-m3-prev1", "355-13", "prises-en-charge", "Hémorragie digestive : prévention", "truefalse", 2,
    "Prévention des hémorragies digestives : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Prévention"],
    "Prévention",
    "Prévention : IPP chez les patients à risque sous AINS ou antiagrégants ; éradication d’Helicobacter pylori (les IPP négativent faussement les tests directs : arrêt 2 semaines avant) ; reprise précoce de l’aspirine en prévention secondaire cardiovasculaire après une hémorragie ulcéreuse ; réévaluer anticoagulant ; cirrhose avec varices œsophagiennes de grande taille : prophylaxie primaire des varices œsophagiennes par bêtabloquant non cardiosélectif ou ligature ; bêtabloquant et ligature préviennent la récidive.",
    ESGE, saisie=vrai_faux("V Reprise précoce de l’aspirine en prévention secondaire | Arrêt définitif de l’aspirine", "V IPP faussant les tests à H. pylori | IPP sans effet sur les tests", "F Grosses varices : simple surveillance | Grosses varices : bêtabloquant ou ligature")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("hdig-s3-bou1", "355-12", "maladies", "Invagination : palpation", "unique", 2,
    "Nourrisson, crises de pleurs, refus du biberon : masse palpable évocatrice d’invagination ?",
    ["Boudin d’invagination"],
    ["Enfant", "Intestin"],
    "Palpation",
    "Invagination intestinale aiguë du nourrisson (3 mois-3 ans) : crises de pleurs paroxystiques avec pâleur, refus du biberon, vomissements, rectorragies tardives (selles gelée de groseille), boudin palpable ; échographie ; désinvagination par lavement en l’absence de péritonite.",
    PED, saisie=unique("+Boudin d’invagination", "Olive pylorique", "Globe vésical", "Hépatomégalie")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("hdig-t3-cor1", "355-14", "seuils", "Hémorragie digestive : coronarien", "unique", 2,
    "Hémorragie digestive chez un coronarien : seuil d’hémoglobine pour transfuser ?",
    ["9 à 10 g/dL"],
    ["Sang", "Cœur"],
    "Seuil",
    "Hémorragie digestive haute en urgence : remplissage, transfusion pour une hémoglobine cible de 7-8 g/dL (seuil plus élevé chez le coronarien, 9 à 10 g/dL), IPP IV, érythromycine, puis endoscopie haute dans les 24 h après stabilisation ; antithrombotiques : antagonisation si hémorragie grave.",
    ESGE, saisie=unique("+9 à 10 g/dL", "7 g/dL comme tout patient", "5 g/dL", "12 g/dL minimum")))
C(Carte("hdig-t3-mel1", "355-03", "signes", "Méléna : origine", "unique", 2,
    "Méléna : origine habituelle du saignement ?",
    ["Haute le plus souvent"],
    ["Selles", "Sang"],
    "Origine",
    "Modes de révélation : hématémèse (sang rouge ou noir, marc de café), méléna (sang noir digéré, saignement en amont du côlon droit, le plus souvent haut), rectorragie, hématochézie (hémorragie haute abondante avec transit rapide) ; autres révélations : anémie ferriprive, choc.",
    ESGE, saisie=unique("+Haute le plus souvent", "Canal anal", "Rectum", "Côlon sigmoïde distal")))
C(Carte("hdig-t3-tro1", "355-09", "biologie", "Hémorragie digestive du coronarien", "unique", 2,
    "Hémorragie digestive chez un coronarien : dosage à ajouter au bilan ?",
    ["Troponine"],
    ["Sang", "Cœur"],
    "Dosage",
    "Examens biologiques devant une hémorragie digestive : NFS, plaquettes, groupe, Rhésus et recherche d’agglutinines irrégulières, hémostase, ionogramme, urée (élevée et disproportionnée par rapport à la créatinine dans l’hémorragie haute, par absorption des protéines du sang), bilan hépatique, troponine si terrain coronarien.",
    ESGE, saisie=unique("+Troponine", "Lipase", "TSH", "Ferritine")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("hdig-u3-epi1", "355-02", "sante-publique", "Hémorragie digestive haute : cause", "unique", 2,
    "Hémorragie digestive haute : cause la plus fréquente ?",
    ["Ulcère gastroduodénal"],
    ["Estomac", "Sang"],
    "Cause",
    "Épidémiologie : hémorragies hautes plus fréquentes que basses ; causes hautes : ulcère gastroduodénal (première cause), hypertension portale (varices), œsophagite, Mallory-Weiss ; facteurs de risque : AINS, aspirine, anticoagulants, cirrhose, âge ; mortalité ≈ 5 à 10 %.",
    CDU, saisie=unique("+Ulcère gastroduodénal", "Cancer gastrique", "Angiodysplasie", "Diverticule de Meckel")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-355-01", "355-03", "signes", "Hémorragie digestive", "unique", 4,
    "Combien de sang suffit à noircir les selles ?",
    ["50 à 100 mL"],
    ["Odeur fétide", "Hème digérée"],
    "Nombre",
    "50-100 mL suffisent à donner un méléna.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+50 à 100 mL", "1 mL", "Plus de 1 000 mL", "3 L")))
C(Carte("v70-355-02", "355-03", "signes", "Hémorragie digestive", "unique", 4,
    "Selles noires sans saignement : quel autre médicament que le fer ?",
    ["Bismuth"],
    ["Quadrithérapie", "Boudin, réglisse"],
    "Sémiologie",
    "Fer, bismuth, charbon : selles noires non fétides.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Bismuth", "Paracétamol", "Amoxicilline", "Metformine")))
C(Carte("v70-355-03", "355-06", "etiologies", "Hémorragie digestive", "unique", 4,
    "Nourrisson de 2 mois, filets de sang, bon état : quelle allergie ?",
    ["Protéines du lait de vache"],
    ["Proctocolite", "Éviction"],
    "Étiologie",
    "Colite allergique : éviction 2-4 semaines, y compris chez la mère allaitante.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Protéines du lait de vache", "Protéines du blé et du seigle", "Arachide", "Œuf cuit")))
C(Carte("v70-355-04", "355-08", "etiologies", "Hémorragie digestive", "unique", 4,
    "Première cause d’hémorragie digestive haute ?",
    ["Ulcère gastroduodénal"],
    ["Un tiers des cas", "AINS, Helicobacter"],
    "Étiologie",
    "Ulcère ≈ 35 %, puis hypertension portale, œsophagite.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Ulcère gastroduodénal", "Gastrite érosive des AINS", "Mallory-Weiss", "Cancer gastrique")))
C(Carte("v70-355-05", "355-09", "biologie", "Hémorragie digestive", "unique", 4,
    "Hémoglobine à l’arrivée d’un saignement aigu : que vaut-elle ?",
    ["Faussement rassurante"],
    ["Hémodilution retardée", "À répéter"],
    "Biologie",
    "La baisse apparaît après dilution : répéter.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Faussement rassurante", "Exacte au dixième près", "Toujours effondrée", "Inutile")))
C(Carte("v70-355-06", "355-09", "biologie", "Hémorragie digestive", "unique", 5,
    "Hémorragie ulcéreuse sans varices : quel objectif d’hémoglobine ?",
    ["7 à 9 g/dL"],
    ["Transfusion restrictive", "8 si coronarien"],
    "Seuil",
    "Seuil 7 g/dL, objectif 7-9 ; seuil 8 si maladie cardiovasculaire.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+7 à 9 g/dL", "5 à 6 g/dL", "11 à 12 g/dL", "13 à 14 g/dL")))
C(Carte("v70-355-07", "355-09", "biologie", "Hémorragie digestive", "unique", 5,
    "Hémorragie digestive sous AVK : quel antidote si choc ?",
    ["CCP et vitamine K"],
    ["INR < 1,5", "25 UI/kg"],
    "Biologie",
    "CCP 25 UI/kg et vitamine K 10 mg, contrôle de l’INR à 30 min.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+CCP et vitamine K", "Protamine", "Idarucizumab", "Acide folinique")))
C(Carte("v70-355-08", "355-10", "imagerie", "Hémorragie digestive", "unique", 5,
    "Rectorragie avec choc : quel premier examen ?",
    ["Angioscanner"],
    ["Fuite active", "Embolisation"],
    "Exploration",
    "Angioscanner, puis endoscopie haute ; embolisation si fuite.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Angioscanner", "Coloscopie sans préparation", "IRM pelvienne", "Scintigraphie osseuse")))
C(Carte("v70-355-09", "355-11", "signes", "Hémorragie digestive", "unique", 4,
    "Hémorragie digestive : quelle classe masque la tachycardie ?",
    ["Bêtabloquant"],
    ["Pouls faussement normal", "Cirrhose"],
    "Sémiologie",
    "Un pouls normal sous bêtabloquant ne rassure pas.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Bêtabloquant", "Hypolipémiant", "Laxatif", "Insuline")))
C(Carte("v70-355-10", "355-11", "scores", "Hémorragie digestive", "unique", 5,
    "Classification de Forrest : que décrit-elle ?",
    ["Aspect endoscopique de l’ulcère"],
    ["Ia jet, III propre", "Risque de resaignement"],
    "Évaluation",
    "Ia jet, Ib suintement, IIa vaisseau visible, IIb caillot, III base propre.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Aspect endoscopique de l’ulcère", "Taille des varices", "Volume de sang perdu en 24 h", "Degré de choc")))
C(Carte("v70-355-11", "355-12", "signes", "Hémorragie digestive", "unique", 5,
    "Diverticule de Meckel : quel examen montre la muqueuse gastrique ectopique ?",
    ["Scintigraphie au technétium"],
    ["Fixation en fosse iliaque droite", "Pertechnétate"],
    "Exploration",
    "Pertechnétate de technétium 99m : fixé par la muqueuse gastrique.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Scintigraphie au technétium", "Coloscopie sous anesthésie", "IRM rectale", "Échographie cardiaque")))
C(Carte("v70-355-12", "355-15", "medicaments", "Hémorragie digestive", "unique", 4,
    "Hématémèse du nourrisson allaité, examen normal : quelle cause bénigne ?",
    ["Crevasse du sein"],
    ["Sang maternel dégluti", "Test d’Apt"],
    "Exploration",
    "Sang maternel : crevasses ou accouchement.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Crevasse du sein", "Ulcère géant", "Ulcère de stress", "Hémophilie")))
C(Carte("v70-355-13", "355-16", "medicaments", "Hémorragie digestive", "unique", 4,
    "Fissure anale de l’enfant : quel traitement ?",
    ["Macrogol"],
    ["Selles dures", "Local cicatrisant"],
    "Repère",
    "Laxatif osmotique, topique local, règles diététiques.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Macrogol", "Chirurgie", "Corticoïde oral", "Fer")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-355-14", "355-03", "signes", "Hémorragie digestive", "unique", 5,
    "Selles rouges sans aucun saignement : quel aliment ?",
    ["Betterave"],
    ["Urines parfois roses", "Bénin"],
    "Nutrition",
    "Réglisse et myrtille foncent plutôt les selles.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Betterave", "Pain complet", "Épinards", "Myrtille")))
C(Carte("v70-355-15", "355-08", "etiologies", "Hémorragie digestive basse", "unique", 6,
    "Rectorragie huit jours après une polypectomie : quelle cause ?",
    ["Chute d’escarre"],
    ["Endoscopie récente", "Hémostase au clip"],
    "Étiologie",
    "Risque accru sous anticoagulant ou anti-agrégant.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Chute d’escarre", "Colite ischémique", "Fissure anale", "Angiodysplasie")))
C(Carte("v70-355-16", "355-11", "scores", "Hémorragie digestive basse", "unique", 8,
    "Hémorragie digestive basse : quel score aide au retour à domicile ?",
    ["Oakland"],
    ["Seuil ≤ 8", "Saignement par l’anus"],
    "Évaluation",
    "Le score de Blatchford sert pour les hémorragies hautes.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Oakland", "Forrest", "Glasgow-Blatchford", "Rockall")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-355-17", "355-09", "biologie", "Hémorragie digestive", "unique", 7,
    "Hémorragie digestive : après combien de temps l’hémoglobine chute-t-elle vraiment ?",
    ["Après plusieurs heures"],
    ["Hémodilution", "Répéter la mesure"],
    "Biologie",
    "Le premier chiffre peut rester normal malgré le choc.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Après plusieurs heures", "Immédiatement", "Après 1 mois", "Jamais")))
C(Carte("v70-355-18", "355-13", "medicaments", "Prévention des saignements", "unique", 7,
    "Quel anticoagulant oral direct majore le plus les saignements digestifs ?",
    ["Rivaroxaban"],
    ["Prise unique", "Comparé à la warfarine"],
    "Traitement",
    "L’apixaban garde le meilleur profil digestif.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Rivaroxaban", "Héparine non fractionnée", "Enoxaparine", "Fondaparinux")))
C(Carte("v70-355-19", "355-13", "medicaments", "Prévention des saignements", "unique", 7,
    "Coxib et patient à haut risque ulcéreux : que faut-il ajouter ?",
    ["Un IPP"],
    ["Antécédent d’ulcère compliqué", "Bas risque cardiaque"],
    "Traitement",
    "La meilleure option reste de se passer d’anti-inflammatoire.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Un IPP", "Un AINS classique", "Un corticoïde", "Rien")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-355-20", "355-03", "mecanismes", "Hémorragie digestive", "unique", 5,
    "Vomissement « marc de café » : d’où vient cette couleur ?",
    ["Acide gastrique"],
    ["Hémoglobine transformée", "Saignement haut"],
    "Mécanisme",
    "Le café, le vin ou les betteraves peuvent tromper.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Acide gastrique", "Bile", "Fer alimentaire", "Bactéries")))
C(Carte("v70-355-21", "355-04", "biologie", "Hémorragie digestive", "unique", 7,
    "Hémorragie digestive : quel rapport sanguin oriente vers le haut ?",
    ["Urée sur créatinine"],
    ["Protéines du sang digérées", "Rein normal"],
    "Biologie",
    "Une hypovolémie élève aussi ce rapport.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Urée sur créatinine", "Sodium sur potassium", "ASAT sur ALAT", "Calcium sur phosphore")))
C(Carte("v70-355-22", "355-07", "etiologies", "Hémorragie digestive", "unique", 6,
    "Hémorragie digestive haute : quelle deuxième cause ?",
    ["Hypertension portale"],
    ["Cirrhose", "Varices ou gastropathie"],
    "Étiologie",
    "Octréotide et antibiotique avant l’endoscopie.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Hypertension portale", "Mallory-Weiss", "Ulcère de Dieulafoy", "Angiodysplasie")))
C(Carte("v70-355-23", "355-11", "signes", "Hémorragie digestive", "unique", 6,
    "Hémorragie digestive : quel rapport pouls sur tension est alarmant ?",
    ["Supérieur à 1"],
    ["Index de choc", "Systolique au dénominateur"],
    "Sémiologie",
    "Il précède souvent la chute tensionnelle franche.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Supérieur à 1", "Supérieur à 0,3", "Inférieur à 0,5", "Supérieur à 4")))
C(Carte("v70-355-24", "355-12", "complications", "Hémorragie digestive basse", "unique", 8,
    "Invagination compliquant un purpura rhumatoïde : quel segment ?",
    ["Iléo-iléale"],
    ["Hématome pariétal", "Lavement inefficace"],
    "Anatomie",
    "Chirurgie si elle ne se réduit pas seule.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Iléo-iléale", "Iléo-colique", "Colo-colique", "Gastro-duodénale")))
C(Carte("v70-355-25", "355-12", "maladies", "Hémorragie digestive basse", "unique", 8,
    "Prématuré ballonné, selles sanglantes : quelle urgence ?",
    ["Entérocolite ulcéronécrosante"],
    ["Air dans la paroi digestive", "Alimentation entérale débutée"],
    "Diagnostic",
    "Arrêt de l’alimentation, antibiotiques, avis chirurgical.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Entérocolite ulcéronécrosante", "Invagination", "Fissure anale", "Maladie de Hirschsprung")))
C(Carte("v70-355-26", "355-15", "medicaments", "Hématémèse de l’enfant", "unique", 8,
    "Enfant, varices œsophagiennes rompues : quel médicament vasoactif ?",
    ["Octréotide"],
    ["Débit splanchnique réduit", "Avant l’endoscopie"],
    "Traitement",
    "Causes : cavernome porte, atrésie des voies biliaires.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Octréotide", "Adrénaline", "Dobutamine", "Furosémide")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-355-27", "355-01", "signes", "Hémorragie digestive", "unique", 6,
    "Faux méléna sans saignement : quel aliment peut en être responsable ?",
    ["Boudin noir"],
    ["Fer et charbon aussi", "Odeur normale"],
    "Nutrition",
    "Le vrai méléna est goudronneux et fétide.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Boudin noir", "Fromage blanc", "Riz", "Carotte")))
C(Carte("v70-355-28", "355-16", "maladies", "Hémorragie digestive de l’enfant", "unique", 7,
    "Enfant de 4 ans, sang rouge sur selle normale, sans douleur : quelle cause ?",
    ["Polype juvénile"],
    ["Pédiculé, recto-sigmoïdien", "Résection à l’anse"],
    "Diagnostic",
    "Isolé, il ne dégénère pas.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Polype juvénile", "Maladie de Crohn", "Cancer rectal", "Varice colique")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-355-29", "355-05", "etiologies", "Hématémèse", "unique", 7,
    "Hématémèse après une ingestion d’objet métallique plat : quel corps étranger ?",
    ["Pile bouton"],
    ["Brûlure en deux heures", "Extraction urgente"],
    "Étiologie",
    "Double contour à la radiographie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Pile bouton", "Pièce de monnaie", "Perle", "Noyau")))
C(Carte("v70-355-30", "355-05", "etiologies", "Hématémèse", "unique", 7,
    "Nouveau-né sans vitamine K : à quel moment saigne la forme classique ?",
    ["2e au 7e jour"],
    ["Hématémèse, ombilic", "TP effondré"],
    "Durée",
    "Forme tardive : cerveau.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+2e au 7e jour", "1re heure", "3e mois", "Le 45e jour")))
C(Carte("v70-355-31", "355-06", "etiologies", "Rectorragie", "unique", 7,
    "Constipation du jeune enfant et filet de sang rouge : quelle cause ?",
    ["Fissure anale"],
    ["Douleur à la selle", "Inspection de l’anus"],
    "Étiologie",
    "Traiter la constipation.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Fissure anale", "Hémorroïde thrombosée", "Invagination", "Meckel")))
C(Carte("v70-355-32", "355-07", "etiologies", "Hémorragie digestive", "unique", 7,
    "Ulcère hémorragique : quelle bactérie rechercher ?",
    ["Helicobacter pylori"],
    ["Biopsies gastriques", "À recontrôler si négatif"],
    "Microbiologie",
    "Éradication : moins de récidives.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Helicobacter pylori", "Escherichia coli", "Clostridioides", "Salmonella")))
C(Carte("v70-355-33", "355-08", "etiologies", "Hémorragie digestive", "unique", 7,
    "Rectorragie du sujet âgé avec rétrécissement aortique : quelle lésion ?",
    ["Angiodysplasie"],
    ["Côlon droit", "Willebrand acquis"],
    "Étiologie",
    "Syndrome de Heyde.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Angiodysplasie", "Fissure", "Polype juvénile", "Rectocolite")))
C(Carte("v70-355-34", "355-09", "biologie", "Hémorragie digestive", "unique", 7,
    "Hémorragie digestive : quel dosage sanguin traduit l’hypoperfusion ?",
    ["Lactate"],
    ["Marbrures", "Hémoglobine d’abord normale"],
    "Biologie",
    "Répéter selon la clinique.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Lactate", "Lipase", "Ferritine", "TSH")))
C(Carte("v70-355-35", "355-14", "medicaments", "Hémorragie digestive", "unique", 7,
    "Hématémèse : avant l’endoscopie, quel médicament par voie veineuse ?",
    ["IPP"],
    ["Forte dose", "Hémorragie supposée ulcéreuse"],
    "Traitement",
    "Poursuivi 72 h si haut risque.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+IPP", "AINS", "Aspirine", "Vitamine C")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-355-36", "355-05", "etiologies", "Hémorragie digestive de l’enfant", "unique", 7,
    "Hématémèse et grosse rate chez un ancien prématuré cathétérisé : quelle cause ?",
    ["Cavernome porte"],
    ["Cathéter ombilical", "Hypertension portale"],
    "Étiologie",
    "Foie de fonction normale.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Cavernome porte", "Budd-Chiari toxique", "Œsophagite", "Télangiectasie")))
C(Carte("v70-355-37", "355-06", "biologie", "Hémorragie digestive de l’enfant", "unique", 7,
    "Diarrhée sanglante puis pâleur et oligurie : quel examen urgent ?",
    ["NFS, schizocytes, créatinine"],
    ["E. coli O157", "Thrombopénie"],
    "Exploration",
    "Syndrome hémolytique et urémique.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+NFS, schizocytes, créatinine", "Coloscopie", "Scanner", "Test de Guthrie")))
C(Carte("v70-355-38", "355-17", "medicaments", "Endoscopie", "unique", 7,
    "Avant l’endoscopie d’une hématémèse : quel médicament vide l’estomac ?",
    ["Érythromycine IV"],
    ["250 mg", "ECG : QT"],
    "Traitement",
    "30 à 60 min avant.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Érythromycine IV", "Azithromycine orale", "Atropine", "Lopéramide")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-355-39", "355-02", "sante-publique", "Hémorragie digestive", "unique", 7,
    "Hémorragie digestive haute : quelle mortalité ?",
    ["≈ 5 à 10 %"],
    ["Varices : plus lourde", "Âge, comorbidités"],
    "Santé publique",
    "Endoscopie dans les 24 h.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+≈ 5 à 10 %", "≈ 25 %", "≈ 90 %", "≈ 70 %")))
C(Carte("v71-355-01", "355-06", "etiologies", "Sang chez un bébé allaité", "unique", 5,
    "Rectorragies minimes d’un bébé de six semaines en pleine forme : quel allergène ?",
    ["Protéines du lait de vache"],
    ["Rectocolite allergique", "Éviction d’épreuve"],
    "Allergène",
    "Le sang disparaît en quelques jours à deux semaines d’éviction, y compris chez la mère qui allaite.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Protéines du lait de vache", "Gluten", "Œuf", "Arachide")))
C(Carte("v71-355-02", "355-06", "maladies", "Douleur à la selle", "unique", 3,
    "Enfant de 3 ans qui se retient et pleure sur le pot : quelle lésion saigne ?",
    ["Fissure anale"],
    ["Selles dures", "Laxatif au long cours"],
    "Lésion",
    "Douleur, rétention, selles plus dures : un cercle que le macrogol interrompt.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Fissure anale", "Polype juvénile", "Diverticule de Meckel", "Hémorroïdes")))
C(Carte("v71-355-03", "355-06", "biologie", "Rein et diarrhée", "unique", 6,
    "Après une diarrhée à E. coli producteur de shigatoxine : quel bilan sanguin ?",
    ["NFS, schizocytes, créatinine"],
    ["Pâleur, moins d’urines", "Syndrome hémolytique et urémique"],
    "Bilan",
    "Anémie hémolytique, thrombopénie et insuffisance rénale forment la triade. On évite les antibiotiques.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+NFS, schizocytes, créatinine", "Ferritine, CRP, vitamine D", "TSH, cortisol, glycémie", "Lipase, bilirubine, ammoniémie")))
C(Carte("v71-355-04", "355-04", "imagerie", "Saignement massif", "unique", 6,
    "Rectorragies massives, choc, gastroscopie normale : quel examen localise la fuite ?",
    ["Angioscanner"],
    ["Temps artériel", "Embolisation"],
    "Examen",
    "Il guide l’embolisation. La coloscopie n’est utile qu’après stabilisation et préparation.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Angioscanner", "Coloscopie à froid", "Transit baryté", "Échographie")))
C(Carte("v71-355-05", "355-04", "imagerie", "Rectorragies calmées", "unique", 4,
    "Saignement diverticulaire arrêté depuis hier : quel examen programmer ?",
    ["Coloscopie après préparation"],
    ["PEG", "Dans les 24 à 48 heures"],
    "Examen",
    "Sans préparation, le côlon est ininterprétable.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Coloscopie après préparation", "Lavement baryté", "Scintigraphie", "Fibroscopie bronchique")))
C(Carte("v71-355-06", "355-04", "biologie", "Urée haute", "unique", 6,
    "Urée à 18 mmol/L, créatinine normale, selles sanglantes : que suggère ce rapport ?",
    ["Saignement haut"],
    ["Sang digéré dans le grêle", "Urée sur créatinine"],
    "Origine",
    "Les protéines du sang sont absorbées dans le grêle, d’où une urée élevée.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Saignement haut", "Saignement anal", "Insuffisance rénale", "Saignement du sigmoïde")))
C(Carte("v71-355-07", "355-04", "biologie", "Urée qui monte seule", "unique", 5,
    "Quel rapport sanguin monte quand le saignement digestif vient du haut ?",
    ["Urée sur créatinine"],
    ["Sang digéré", "Rein normal"],
    "Rapport",
    "Les protéines du sang avalé se transforment en urée.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Urée sur créatinine", "Sodium sur potassium", "ASAT sur ALAT", "Fer sur ferritine")))
C(Carte("v71-355-08", "355-13", "medicaments", "Test malgré l’IPP", "unique", 6,
    "Quel test d’H. pylori reste valable sous IPP ?",
    ["Sérologie"],
    ["Trace d’infection, pas activité", "Utile après saignement"],
    "Test",
    "Elle reste positive des mois après l’éradication.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Sérologie", "Test à l’uréase", "Test respiratoire", "Histologie")))
C(Carte("v71-355-09", "355-13", "medicaments", "Arrêt avant test", "unique", 4,
    "Combien de temps arrête-t-on l’IPP avant un test respiratoire ?",
    ["2 semaines"],
    ["Antibiotiques : quatre semaines", "Faux négatif"],
    "Durée",
    "Un anti-acide peut soulager en attendant.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+2 semaines", "1 jour", "3 jours", "6 mois")))
C(Carte("v71-355-10", "355-13", "medicaments", "Aspirine reprise", "unique", 6,
    "Ulcère qui a saigné sous aspirine après infarctus : quand la reprendre ?",
    ["Dans les 3 jours"],
    ["Hémostase obtenue", "IPP associé"],
    "Délai",
    "L’arrêt prolongé augmente la mortalité cardiovasculaire.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Dans les 3 jours", "Après 6 mois", "Après 1 an", "Plus aucune reprise")))
C(Carte("v71-355-11", "355-13", "medicaments", "AOD et intestin", "unique", 7,
    "Quel anti-Xa évite-t-on chez un patient qui a déjà saigné du côlon ?",
    ["Rivaroxaban"],
    ["Prise unique", "Préférer l’apixaban"],
    "Anticoagulant",
    "Le dabigatran 150 mg a le même défaut.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Rivaroxaban", "Apixaban", "Édoxaban faible dose", "Fondaparinux")))
C(Carte("v71-355-12", "355-12", "maladies", "Lavement thérapeutique", "unique", 4,
    "Quelle urgence du nourrisson se réduit par lavement à l’air ?",
    ["Invagination intestinale aiguë"],
    ["Image en cocarde", "Entre 2 mois et 2 ans"],
    "Urgence",
    "Un choc ou une péritonite conduit au bloc.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Invagination intestinale aiguë", "Sténose du pylore", "Volvulus du grêle", "Appendicite")))
C(Carte("v71-355-13", "355-12", "maladies", "Reste embryonnaire", "unique", 5,
    "Quel reste du canal omphalomésentérique peut saigner ?",
    ["Diverticule de Meckel"],
    ["Muqueuse gastrique ectopique", "Scintigraphie au technétium"],
    "Reste",
    "Il siège sur l’iléon, à moins d’un mètre du cæcum.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Diverticule de Meckel", "Kyste de l’ouraque", "Polype juvénile", "Duplication œsophagienne")))
C(Carte("v71-355-14", "355-12", "maladies", "Bulles dans la paroi", "unique", 6,
    "Quelle maladie du prématuré donne une pneumatose intestinale ?",
    ["Entérocolite ulcéronécrosante"],
    ["Ballonnement", "Lait maternel protecteur"],
    "Maladie",
    "On arrête l’alimentation et on perfuse des antibiotiques.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Entérocolite ulcéronécrosante", "Maladie de Hirschsprung", "Iléus méconial", "Atrésie duodénale")))
C(Carte("v71-355-15", "355-15", "medicaments", "Vasoactif de l’enfant", "unique", 6,
    "Enfant à l’hypertension portale qui saigne : quelle molécule perfuser ?",
    ["Octréotide"],
    ["Avant l’endoscopie", "Ligature ensuite"],
    "Molécule",
    "Il baisse le débit du sang splanchnique.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Octréotide", "Terlipressine orale", "Propranolol", "Dopamine")))
C(Carte("v71-355-16", "355-15", "etiologies", "Sang avalé", "unique", 4,
    "Nourrisson allaité en forme, un peu de sang régurgité : quelle origine ?",
    ["Crevasse du sein"],
    ["Sang maternel", "Test d’Apt"],
    "Origine",
    "Soigner le mamelon règle le problème.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Crevasse du sein", "Ulcère gastrique", "Varices œsophagiennes", "Hémophilie")))
C(Carte("v71-355-17", "355-13", "medicaments", "Cœur contre estomac", "unique", 5,
    "Ulcère hémorragique d’un coronarien traité : que faire de l’aspirine ?",
    ["Précoce, avec IPP"],
    ["Risque d’infarctus à l’arrêt", "Avis du cardiologue"],
    "Reprise",
    "En prévention primaire, on l’arrête.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Précoce, avec IPP", "Tardive, après trois mois", "Définitivement arrêtée", "Remplacée par un AINS")))
C(Carte("v71-355-18", "355-13", "medicaments", "Le compte des jours sans aspirine", "unique", 5,
    "Endoscopie faite, saignement contrôlé : sous combien de jours redonner l’aspirine secondaire ?",
    ["Dans les 3 jours"],
    ["IPP au long cours", "Mortalité augmentée si arrêt long"],
    "Délai",
    "Chercher et traiter Helicobacter pylori.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Dans les 3 jours", "Après 15 jours", "Après 6 semaines", "Après 6 mois")))
C(Carte("v71-355-19", "355-08", "etiologies", "Le foie fait saigner", "unique", 2,
    "Hypertension portale : quelle lésion saigne le plus souvent ?",
    ["Varices œsophagiennes"],
    ["Cirrhose", "Hématémèse abondante"],
    "Lésion",
    "La ligature élastique les traite et prévient la récidive.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Varices œsophagiennes", "Hémorroïdes internes", "Syndrome de Mallory-Weiss", "Ulcère gastroduodénal")))
C(Carte("v71-355-20", "355-08", "etiologies", "Un jet sur muqueuse saine", "unique", 5,
    "Quelle anomalie artérielle de l’estomac saigne sans vrai ulcère autour ?",
    ["Lésion de Dieulafoy"],
    ["Petite courbure haute", "Hémostase par clip"],
    "Anomalie",
    "Elle peut être invisible entre deux saignements.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Lésion de Dieulafoy", "Syndrome de Mallory-Weiss", "Ulcère de Cameron", "Angiodysplasie du fundus")))
C(Carte("v71-355-21", "355-08", "etiologies", "Forrest en tête", "unique", 2,
    "AINS et aspirine : quelle lésion hémorragique favorisent-ils le plus ?",
    ["Ulcère gastroduodénal"],
    ["Méléna", "Helicobacter pylori"],
    "Lésion",
    "Les IPP réduisent la récidive hémorragique.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Ulcère gastroduodénal", "Varices œsophagiennes", "Cancer du côlon", "Syndrome de Mallory-Weiss")))
C(Carte("v71-355-22", "355-08", "complications", "Neuf jours après l’anse", "unique", 4,
    "Saignement retardé après ablation d’un polype à l’anse : quel mécanisme ?",
    ["Chute d’escarre"],
    ["Délai de 5 à 15 jours", "Arrêt souvent spontané"],
    "Mécanisme",
    "Les gros polypes et les anticoagulants augmentent ce risque.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 355", "https://www.snfge.org/content/referentiel-cdu-hge"), saisie=unique("+Chute d’escarre", "Récidive du polype", "Perforation bouchée", "Coagulopathie de consommation")))
C(Carte("v71-355-23", "355-11", "medicaments", "Le pouls qui ment", "unique", 2,
    "Hématémèse, pouls à 68 et marbrures : quel médicament fausse l’évaluation ?",
    ["Bêtabloquant"],
    ["Bloque la réponse adrénergique", "Cirrhose ou cardiopathie"],
    "Médicament",
    "La tension et l’état de la peau guident mieux.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Bêtabloquant", "Statine", "Lévothyroxine", "Paracétamol")))
C(Carte("v71-355-24", "355-11", "scores", "Sortir ou rester ?", "unique", 4,
    "Rectorragie peu abondante aux urgences : quel score permet une sortie sans risque ?",
    ["Oakland"],
    ["Jusqu’à 8 points", "Hémoglobine et toucher rectal"],
    "Score",
    "Un total de 8 au plus autorise la sortie.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Oakland", "Rockall", "Child-Pugh", "Mayo")))
C(Carte("v71-355-25", "355-11", "scores", "De I à III au fond du cratère", "unique", 2,
    "Vaisseau visible, caillot, fond propre : que classe Forrest ?",
    ["Aspect endoscopique de l’ulcère"],
    ["Risque de récidive", "Clip si I ou IIa"],
    "Objet",
    "Un fond propre permet la sortie rapide.",
    ("ESGE 2021 · Hémorragie digestive haute non variqueuse", "https://doi.org/10.1055/a-1369-5274"), saisie=unique("+Aspect endoscopique de l’ulcère", "Taille des varices œsophagiennes", "Gravité de la cirrhose", "Étendue du cancer")))
C(Carte("v71-355-26", "355-05", "biologie", "Crevasse du sein", "unique", 3,
    "Vomissement rouge à J3, crevasses du sein : quel test trancher ?",
    ["Test d’Apt"],
    ["Hémoglobine fœtale", "Soude"],
    "Test",
    "L’hémoglobine fœtale résiste à la soude.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Test d’Apt", "Test de Guthrie", "Test de Coombs", "Test de la sueur")))
C(Carte("v71-355-27", "355-05", "maladies", "Double halo métallique", "unique", 1,
    "Disque à double contour dans l’œsophage : quel corps étranger ?",
    ["Pile bouton"],
    ["Extraction en urgence", "Brûlure en deux heures"],
    "Objet",
    "La perforation peut survenir en quelques heures.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Pile bouton", "Pièce de monnaie", "Arête de poisson", "Épingle ouverte")))
C(Carte("v71-355-28", "355-05", "complications", "Séquelle d’un cathéter ombilical", "unique", 3,
    "Cathéter ombilical néonatal : quelle séquelle veineuse à l’entrée du foie ?",
    ["Cavernome porte"],
    ["Varices de l’enfant", "Foie normal"],
    "Séquelle",
    "L’hypertension portale est alors préhépatique.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Cavernome porte", "Anévrisme splénique", "Shunt porto-cave chirurgical", "Atrésie biliaire")))
