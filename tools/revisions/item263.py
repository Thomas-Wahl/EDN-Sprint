"""Item 263 · Néphropathies vasculaires."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUEN = ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr")
PNDS = ("HAS · PNDS Syndrome hémolytique et urémique atypique / microangiopathies thrombotiques", "https://www.has-sante.fr")

LOT = Lot(items=[263], theme={263: "nephro"}, icone={263: "kidney"}, etiquette={263: "Néphropathies vasculaires"})
C = LOT.cartes.append

C(Carte("nvas-types", "263-01", "maladies", "Types de néphropathies vasculaires", "sort", 2,
    "Atteinte des gros vaisseaux ou des petits vaisseaux rénaux ?",
    ["Sténose de l’artère rénale : gros"],
    ["Artère rénale", "Artérioles"],
    "Calibre",
    "Néphropathies vasculaires : atteinte des gros vaisseaux (sténose de l’artère rénale athéromateuse ou fibrodysplasique, infarctus rénal par embolie ou dissection, thrombose de la veine rénale) ou des petits vaisseaux (néphroangiosclérose, microangiopathie thrombotique, maladie des emboles de cristaux de cholestérol, vascularites des petits vaisseaux, sclérodermie). Elles se traduisent par une HTA, une insuffisance rénale et un sédiment urinaire pauvre (protéinurie souvent faible).",
    CUEN, saisie=tri("Gros vaisseaux", "Petits vaisseaux", a=["Sténose de l’artère rénale", "Infarctus rénal", "Thrombose de la veine rénale"], b=["Néphroangiosclérose", "Microangiopathie thrombotique", "Emboles de cristaux de cholestérol"])))
C(Carte("nvas-mat-definition", "263-02", "biologie", "Définition de la microangiopathie thrombotique", "multi", 1,
    "Critères biologiques d’une microangiopathie thrombotique ?",
    ["Schizocytes"],
    ["Hémolyse mécanique", "Consommation plaquettaire"],
    "Triade",
    "Microangiopathie thrombotique (MAT) : occlusion des capillaires et artérioles par des thrombi plaquettaires avec lésion endothéliale. Définition biologique : anémie hémolytique mécanique (schizocytes au frottis, haptoglobine effondrée, LDH élevées, bilirubine libre augmentée, test de Coombs négatif), thrombopénie de consommation, et atteinte d’organe (rein, cerveau, cœur, digestif). Urgence diagnostique et thérapeutique.",
    PNDS, saisie=multiple("+Schizocytes", "+Haptoglobine effondrée", "+Thrombopénie", "+Test de Coombs négatif", "Test de Coombs positif", "Haptoglobine élevée")))
C(Carte("nvas-mat-causes", "263-03", "etiologies", "Causes de microangiopathie thrombotique", "match", 2,
    "Associez chaque forme de MAT à sa cause.",
    ["PTT → déficit en ADAMTS13"],
    ["ADAMTS13", "Complément"],
    "Mécanismes",
    "Purpura thrombotique thrombocytopénique (PTT) : déficit sévère en ADAMTS13 (activité inférieure à 10 %), le plus souvent auto-immun (anticorps anti-ADAMTS13), atteinte neurologique au premier plan. SHU typique : infection à E. coli producteur de shigatoxine (STEC). SHU atypique : anomalie de la voie alterne du complément. MAT secondaires : HTA maligne, grossesse (HELLP, prééclampsie), médicaments (gemcitabine, anticalcineurines, anti-VEGF), cancers, sclérodermie (crise rénale), VIH, lupus et syndrome des antiphospholipides.",
    PNDS, saisie=appariement(("PTT", "Déficit en ADAMTS13"), ("SHU typique", "E. coli producteur de shigatoxine"), ("SHU atypique", "Anomalie du complément"), ("MAT secondaire", "HTA maligne"))))
C(Carte("nvas-shu-definition", "263-04", "maladies", "Définition du SHU", "single", 2,
    "Définition du syndrome hémolytique et urémique ?",
    ["MAT avec insuffisance rénale aiguë prédominante"],
    ["Rein", "Enfant"],
    "Atteinte rénale",
    "Le SHU est une microangiopathie thrombotique à atteinte rénale prédominante (insuffisance rénale aiguë), associant anémie hémolytique mécanique, thrombopénie et insuffisance rénale aiguë. La forme typique, post-diarrhéique (STEC, O157:H7 surtout), est la première cause d’insuffisance rénale aiguë de l’enfant de moins de 3 ans. Le SHU atypique (complément) touche l’enfant et l’adulte, avec un risque de récidive et d’insuffisance rénale chronique ; traitement par anti-C5 (éculizumab).",
    PNDS, saisie=unique("+MAT avec insuffisance rénale aiguë prédominante", "Hémolyse auto-immune avec insuffisance rénale", "Glomérulonéphrite à dépôts d’IgA", "Nécrose tubulaire aiguë post-diarrhéique")))
C(Carte("nvas-shu-typique", "263-05", "signes", "Diagnostic du SHU typique", "truefalse", 2,
    "Vrai ou faux sur le SHU typique de l’enfant ?",
    ["Diarrhée souvent sanglante quelques jours avant"],
    ["STEC", "Shigatoxine"],
    "Post-diarrhéique",
    "SHU typique : enfant de moins de 3 ans, diarrhée souvent glairo-sanglante 3 à 7 jours avant (viande hachée de bœuf peu cuite, lait cru, fromages au lait cru, contact avec des animaux de ferme), puis pâleur, oligo-anurie, HTA, parfois atteinte neurologique. Diagnostic : hémogramme avec schizocytes, thrombopénie, créatinine, recherche de STEC ou de shigatoxine dans les selles (PCR) et sérologie. Les antibiotiques et ralentisseurs du transit sont déconseillés. Maladie à surveillance (signalement à Santé publique France).",
    CUEN, saisie=vrai_faux("V Une diarrhée sanglante précède souvent le SHU | Une diarrhée sanglante précède rarement le SHU", "V La viande hachée peu cuite est une source classique | La viande hachée bien cuite est une source classique", "F Le test de Coombs est positif | Le test de Coombs est négatif", "F Les antibiotiques sont recommandés en première intention | Les antibiotiques ne sont pas recommandés")))
C(Carte("nvas-sar-evoquer", "263-06", "signes", "Évoquer une sténose de l’artère rénale", "multi", 2,
    "Éléments faisant évoquer une sténose de l’artère rénale ?",
    ["HTA résistante"],
    ["Décompensation cardiaque brutale", "Bloqueurs du SRAA"],
    "HTA atypique",
    "Évoquer une sténose de l’artère rénale devant : HTA résistante, sévère ou d’aggravation récente, HTA avant 30 ans (fibrodysplasie, femme jeune) ou après 55 ans chez un athéromateux, insuffisance rénale aiguë ou augmentation de plus de 30 % de la créatinine sous IEC ou ARA2, œdème aigu pulmonaire flash récidivant à fonction systolique conservée, asymétrie de taille des reins (plus de 1,5 cm), hypokaliémie (hyperaldostéronisme secondaire), souffle abdominal, atteinte athéromateuse diffuse.",
    CUEN, saisie=multiple("+HTA résistante", "+Œdème pulmonaire flash", "+Insuffisance rénale aiguë sous IEC", "+Asymétrie de taille des reins", "Hyperkaliémie isolée", "HTA bien contrôlée par une monothérapie")))
C(Carte("nvas-sar-causes", "263-07", "etiologies", "Causes de sténose de l’artère rénale", "sort", 2,
    "Sténose athéromateuse ou fibrodysplasique ?",
    ["Femme jeune : fibrodysplasie"],
    ["Ostiale", "Chapelet"],
    "Deux causes",
    "Sténose athéromateuse (90 %) : sujet de plus de 50 ans avec facteurs de risque cardiovasculaire, sténose ostiale ou proximale, souvent bilatérale, évolution vers l’occlusion et l’atrophie rénale ; traitement médical (antihypertenseurs, statine, antiagrégant), revascularisation exceptionnelle. Fibrodysplasie musculaire (10 %) : femme jeune, atteinte du tiers moyen ou distal de l’artère en « chapelet », HTA guérissable par angioplastie sans stent.",
    CUEN, saisie=tri("Athéromateuse", "Fibrodysplasique", a=["Homme de plus de 50 ans fumeur", "Sténose ostiale", "Statine et antiagrégant"], b=["Femme jeune", "Aspect en chapelet", "Angioplastie simple"])))
C(Carte("nvas-sar-demarche", "263-08", "imagerie", "Démarche diagnostique de la sténose", "order", 3,
    "Ordonnez la démarche diagnostique d’une sténose de l’artère rénale.",
    ["Écho-Doppler des artères rénales d’abord"],
    ["Angioscanner", "Angio-IRM"],
    "Doppler",
    "Démarche : écho-Doppler des artères rénales en première intention (accélération des vitesses, index de résistance, taille des reins), puis angioscanner ou angio-IRM pour confirmer et préciser le siège et la cause (attention à la néphrotoxicité de l’iode et au gadolinium si insuffisance rénale sévère). Artériographie réservée au temps thérapeutique (angioplastie). Bilan biologique : kaliémie, rénine et aldostérone (hyperaldostéronisme secondaire), créatinine, protéinurie.",
    CUEN, saisie=ordre("Suspicion clinique", "Écho-Doppler des artères rénales", "Angioscanner ou angio-IRM", "Artériographie si geste thérapeutique")))
C(Carte("nvas-entites", "263-09", "maladies", "Néphropathies vasculaires chroniques et aiguës", "match", 2,
    "Associez chaque néphropathie vasculaire à son contexte typique.",
    ["Emboles de cholestérol → après artériographie"],
    ["Infarctus", "Néphroangiosclérose"],
    "Contexte",
    "Infarctus rénal : occlusion artérielle aiguë, embolique (fibrillation atriale, endocardite) ou par dissection ou thrombose. Sténose de l’artère rénale : athérome ou fibrodysplasie. Néphroangiosclérose bénigne : atteinte artériolaire liée à l’HTA ancienne et au vieillissement (néphropathie hypertensive), insuffisance rénale lentement progressive, protéinurie faible. Maladie des emboles de cristaux de cholestérol : migration de cristaux depuis des plaques aortiques, après un geste endovasculaire, une chirurgie aortique ou sous anticoagulants, chez un sujet athéromateux.",
    CUEN, saisie=appariement(("Infarctus rénal", "Fibrillation atriale"), ("Néphroangiosclérose", "HTA ancienne"), ("Emboles de cristaux de cholestérol", "Après une coronarographie"), ("Sténose fibrodysplasique", "Femme jeune hypertendue"))))
C(Carte("nvas-diagnostics", "263-10", "signes", "Diagnostic des néphropathies vasculaires", "truefalse", 3,
    "Vrai ou faux sur le diagnostic des néphropathies vasculaires ?",
    ["Emboles de cholestérol : orteils pourpres et éosinophilie"],
    ["Livedo", "LDH"],
    "Indices",
    "Infarctus rénal : douleur lombaire brutale, hématurie, LDH très élevées, diagnostic par angioscanner (zone triangulaire non rehaussée). Emboles de cristaux de cholestérol : insuffisance rénale subaiguë quelques jours à semaines après le geste, livedo, orteils pourpres, hyperéosinophilie, hypocomplémentémie, cristaux au fond d’œil (plaques de Hollenhorst) ou à la biopsie cutanée ou rénale. Néphroangiosclérose : diagnostic d’élimination chez un hypertendu ancien (protéinurie inférieure à 1 g/j, sédiment pauvre, reins de petite taille).",
    CUEN, saisie=vrai_faux("V L’infarctus rénal élève fortement les LDH | L’infarctus rénal laisse les LDH normales", "V Une hyperéosinophilie oriente vers des emboles de cholestérol | Une hyperéosinophilie oriente vers une néphroangiosclérose", "F La néphroangiosclérose donne une protéinurie néphrotique | La néphroangiosclérose donne une protéinurie faible", "F Les emboles de cholestérol surviennent dans l’heure du geste | Les emboles de cholestérol surviennent des jours à des semaines après le geste")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "nvas-types": "edn-263-arteres",
    "nvas-mat-definition": "edn-263-schizocytes",
    "nvas-mat-causes": "edn-263-adamts13",
    "nvas-shu-definition": "edn-263-shu",
    "nvas-shu-typique": "edn-263-shiga",
    "nvas-sar-evoquer": "edn-263-flash",
    "nvas-sar-causes": "edn-263-dysplasie",
    "nvas-sar-demarche": "edn-263-doppler",
    "nvas-entites": "edn-263-cholesterol",
    "nvas-diagnostics": "edn-263-infarctus"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("nvas-w-sar", "263-06", "maladies", "Sténose de l’artère rénale", "single", 6,
    "HTA résistante, OAP flash récidivants, souffle abdominal : diagnostic à évoquer ?",
    ["Sténose de l’artère rénale"],
    ["Athérome", "Angio-scanner", "IEC"],
    "Cause rénovasculaire",
    "Évoquer une sténose de l’artère rénale : HTA résistante ou sévère, OAP flash, insuffisance rénale aggravée sous IEC/ARA2, souffle abdominal, asymétrie rénale, sujet polyathéromateux, femme jeune (dysplasie fibromusculaire).",
    CUEN, saisie=unique("+Sténose de l’artère rénale", "Hyperaldostéronisme primaire", "Phéochromocytome", "Néphropathie à IgA de l’adulte jeune")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("nvas-d-sar1", "263-06", "signes", "Sténose de l’artère rénale", "multi", 4,
    "Arguments pour une sténose de l’artère rénale ?",
    ["OAP flash, IR aggravée sous IEC, HTA résistante"],
    ["Asymétrie rénale", "Souffle"],
    "Indices",
    "Évoquer une sténose de l’artère rénale : HTA sévère, résistante ou d’aggravation récente, avant 30 ans (dysplasie fibromusculaire) ou après 55 ans chez un athéromateux ; insuffisance rénale aggravée sous IEC/ARA2 (augmentation de plus de 30 % de la créatinine sous IEC) ; œdème aigu pulmonaire flash récidivant à fonction systolique conservée ; asymétrie de taille rénale ; atteinte athéromateuse diffuse ; hypokaliémie.",
    CUEN, saisie=multiple("+OAP flash récidivant", "+Créatinine augmentée de 35 % sous IEC", "+HTA résistante", "Protéinurie néphrotique", "Hématurie macroscopique")))
C(Carte("nvas-d-sar2", "263-06", "signes", "IEC et sténose", "single", 5,
    "Sous IEC, hausse de créatinine évocatrice d’une sténose de l’artère rénale ?",
    ["Plus de 30 %"],
    ["Bilatérale", "Filtration"],
    "Seuil",
    "Une hausse > 30 % de la créatinine sous IEC/ARA2 évoque une sténose bilatérale ou sur rein unique.",
    CUEN, saisie=unique("+Plus de 30 %", "Plus de 3 %", "Moins de 10 %", "Plus de 300 %")))
C(Carte("nvas-d-sar3", "263-06", "etiologies", "Dysplasie fibromusculaire", "single", 5,
    "HTA sévère chez une femme jeune : cause de sténose artérielle rénale ?",
    ["Dysplasie fibromusculaire"],
    ["Jeune femme", "Collier de perles"],
    "Cause",
    "Avant 30 ans, chez la femme : dysplasie fibromusculaire ; après 55 ans chez un athéromateux : athérome.",
    CUEN, saisie=unique("+Dysplasie fibromusculaire", "Athérome ostial", "Maladie de Takayasu", "Dissection traumatique")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("nvas-t-mat1", "263-02", "biologie", "Microangiopathie thrombotique", "multiple", 4,
    "MAT : définition biologique ?",
    ["Anémie hémolytique mécanique", "Schizocytes", "Thrombopénie", "Bilirubine libre augmentée"],
    ["Organe", "Endothéliale"],
    "Définition",
    "Microangiopathie thrombotique : occlusion des capillaires et des artérioles par des thrombi plaquettaires avec lésion endothéliale. Définition biologique : anémie hémolytique mécanique (schizocytes, haptoglobine effondrée, LDH et bilirubine libre augmentées), thrombopénie de consommation, et atteinte d’organe (rein, cerveau).",
    PNDS, saisie=multiple("+Anémie hémolytique mécanique", "+Schizocytes", "+Thrombopénie", "+Bilirubine libre augmentée", "Haptoglobine élevée", "Coombs positif")))
C(Carte("nvas-t-vas1", "263-09", "maladies", "Néphropathies vasculaires", "match", 4,
    "Néphropathie vasculaire : définition ?",
    ["Appariement"],
    ["Vaisseau", "Geste"],
    "Définitions",
    "Infarctus rénal : occlusion artérielle aiguë (embolie, dissection). Sténose de l’artère rénale : athérome ou dysplasie fibromusculaire. Néphroangiosclérose : insuffisance rénale lentement progressive, protéinurie faible, sujet hypertendu. Emboles de cristaux de cholestérol : migration de cristaux depuis des plaques aortiques, souvent après un geste endovasculaire ou un anticoagulant.",
    CUEN, saisie=appariement(("Après un cathétérisme", "Emboles de cholestérol"), ("Douleur lombaire, LDH élevés", "Infarctus rénal"), ("HTA ancienne, protéinurie faible", "Néphroangiosclérose"), ("Femme jeune, dysplasie", "Sténose de l’artère rénale"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("nvas-i-sar1", "263-07", "etiologies", "Sténose de l’artère rénale : causes", "match", 4,
    "Cause de sténose de l’artère rénale et caractéristique : appariez.",
    ["Appariement"],
    ["Angioplastie", "HTA"],
    "Étiologies",
    "Athéromateuse : sujet de plus de 50 ans avec facteurs de risque cardiovasculaire, atteinte ostiale ou proximale, évolution vers l’occlusion et l’atrophie rénale. Fibrodysplasique : femme jeune, atteinte du tiers moyen et distal de l’artère en « chapelet », HTA guérissable par angioplastie sans stent.",
    CUEN, saisie=appariement(("Athéromateuse", "Atteinte ostiale"), ("Fibrodysplasique", "Aspect en chapelet"), ("Femme jeune", "Dysplasie fibromusculaire"), ("Plus de 50 ans avec facteurs de risque", "Athérome"))))
C(Carte("nvas-i-sar2", "263-07", "prises-en-charge", "Fibrodysplasie : traitement", "unique", 4,
    "Dysplasie fibromusculaire de l’artère rénale : traitement ?",
    ["Angioplastie sans stent"],
    ["Chapelet", "Guérison"],
    "Fibrodysplasie",
    "Dans la fibrodysplasie, l’angioplastie sans stent peut guérir l’HTA ; dans la sténose athéromateuse, le traitement est avant tout médical.",
    CUEN, saisie=unique("+Angioplastie sans stent", "Néphrectomie", "Pontage aorto-rénal d’emblée", "Abstention thérapeutique")))
C(Carte("nvas-i-sar3", "263-07", "complications", "Sténose athéromateuse : évolution", "multiple", 4,
    "Sténose athéromateuse de l’artère rénale : évolution ?",
    ["Occlusion", "Atrophie rénale", "Insuffisance rénale", "Œdème pulmonaire flash"],
    ["Ostial", "Athérome"],
    "Évolution",
    "La sténose athéromateuse évolue vers l’occlusion et l’atrophie rénale, l’insuffisance rénale (néphropathie ischémique), l’HTA résistante, les œdèmes pulmonaires flash.",
    CUEN, saisie=multiple("+Occlusion", "+Atrophie rénale", "+Insuffisance rénale", "+Œdème pulmonaire flash", "Polyglobulie majeure", "Hypotension chronique")))
C(Carte("nvas-i-dia1", "263-08", "imagerie", "Sténose de l’artère rénale : démarche", "multiple", 4,
    "Sténose de l’artère rénale : imagerie ?",
    ["Écho-doppler des artères rénales", "Angioscanner", "Angio-IRM", "Index de résistance"],
    ["Iode", "Gadolinium"],
    "Imagerie",
    "Écho-doppler (accélération des vitesses, index de résistance, taille des reins) en première intention ; angioscanner (attention à la néphrotoxicité de l’iode) ou angio-IRM (prudence au gadolinium si insuffisance rénale sévère) pour préciser le siège ; artériographie au moment du geste.",
    CUEN, saisie=multiple("+Écho-doppler des artères rénales", "+Angioscanner", "+Angio-IRM", "+Index de résistance", "Scintigraphie osseuse", "Urographie intraveineuse")))
C(Carte("nvas-i-dia2", "263-08", "imagerie", "SAR : écho-doppler", "unique", 4,
    "Sténose de l’artère rénale à l’écho-doppler : signe direct ?",
    ["Accélération des vitesses"],
    ["Index de résistance", "Taille"],
    "Doppler",
    "Signe direct : accélération des vitesses circulatoires au site de la sténose ; signes indirects : amortissement d’aval, asymétrie de taille des reins ; index de résistance (pronostic).",
    CUEN, saisie=unique("+Accélération des vitesses", "Ralentissement au site de la sténose", "Dilatation des cavités", "Hyperéchogénicité corticale")))
C(Carte("nvas-i-typ1", "263-01", "maladies", "Néphropathies vasculaires", "match", 4,
    "Néphropathie vasculaire et exemple : appariez.",
    ["Appariement"],
    ["Sédiment pauvre", "HTA"],
    "Types",
    "Atteinte des gros troncs : sténose athéromateuse ou fibrodysplasique, dissection. Petits vaisseaux : néphroangiosclérose, microangiopathie thrombotique, crise rénale sclérodermique, emboles de cholestérol. Elles se traduisent par une HTA, un sédiment urinaire pauvre, une protéinurie souvent faible.",
    CUEN, saisie=appariement(("Gros troncs", "Sténose fibrodysplasique"), ("Petits vaisseaux", "Crise rénale sclérodermique"), ("Microangiopathie thrombotique", "SHU"), ("Artériolosclérose", "Néphroangiosclérose"))))
C(Carte("nvas-i-typ2", "263-01", "signes", "Néphropathie vasculaire : présentation", "vrai_faux", 4,
    "Néphropathies vasculaires : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sédiment", "Pression"],
    "Présentation",
    "Les néphropathies vasculaires se traduisent par une HTA, un sédiment urinaire pauvre et une protéinurie souvent faible, contrairement aux glomérulopathies.",
    CUEN, saisie=vrai_faux("V Sédiment urinaire pauvre | Sédiment urinaire riche", "V Protéinurie souvent faible | Protéinurie néphrotique habituelle", "V HTA fréquente | HTA rare")))
C(Carte("nvas-i-shu1", "263-05", "maladies", "SHU typique : diagnostic", "multiple", 4,
    "SHU typique de l’enfant : éléments du diagnostic ?",
    ["Diarrhée glairo-sanglante 3 à 7 jours avant", "Enfant de moins de 3 ans", "Anémie hémolytique avec schizocytes", "Thrombopénie"],
    ["STEC", "Ferme"],
    "SHU",
    "SHU typique : enfant de moins de 3 ans, diarrhée souvent glairo-sanglante 3 à 7 jours avant (E. coli producteur de shigatoxines), contamination par viande hachée peu cuite, fromages au lait cru, contact avec des animaux de ferme ; anémie hémolytique mécanique (schizocytes), thrombopénie, insuffisance rénale aiguë. Signalement à Santé publique France ; ralentisseurs du transit et antibiotiques déconseillés.",
    CUEN, saisie=multiple("+Diarrhée glairo-sanglante 3 à 7 jours avant", "+Enfant de moins de 3 ans", "+Anémie hémolytique avec schizocytes", "+Thrombopénie", "Test de Coombs positif", "Hyperplaquettose")))
C(Carte("nvas-i-shu2", "263-05", "germes", "SHU : contamination", "multiple", 4,
    "SHU typique : sources de contamination ?",
    ["Viande hachée peu cuite", "Fromages au lait cru", "Contact avec des animaux de ferme", "Transmission de personne à personne"],
    ["Shigatoxine", "Bovins"],
    "Sources",
    "E. coli producteurs de shigatoxines (STEC, O157:H7) : réservoir bovin ; contamination par viande hachée peu cuite, fromages au lait cru, eau, légumes, contact avec des animaux de ferme, de personne à personne.",
    CUEN, saisie=multiple("+Viande hachée peu cuite", "+Fromages au lait cru", "+Contact avec des animaux de ferme", "+Transmission de personne à personne", "Piqûre de tique", "Morsure de chien")))
C(Carte("nvas-i-shu3", "263-05", "prises-en-charge", "SHU : à éviter", "unique", 4,
    "Diarrhée sanglante de l’enfant, suspicion de STEC : médicament déconseillé ?",
    ["Ralentisseur du transit"],
    ["Shigatoxine", "Rein"],
    "Prévention",
    "Devant une diarrhée sanglante suspecte de STEC, les ralentisseurs du transit (lopéramide) et les antibiotiques sont déconseillés car ils majorent le risque de SHU ; surveillance de la NFS et de la créatinine ; signalement à Santé publique France.",
    CUEN, saisie=unique("+Ralentisseur du transit", "Soluté de réhydratation orale", "Paracétamol", "Racécadotril")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("nvas-l-shu1", "263-04", "maladies", "Syndrome hémolytique et urémique", "truefalse", 3,
    "Syndrome hémolytique et urémique : vrai ou faux ?",
    ["Évaluer"],
    ["Microangiopathie", "Enfant"],
    "Définition",
    "Le SHU est une microangiopathie thrombotique à atteinte rénale prédominante, associant anémie hémolytique mécanique (schizocytes), thrombopénie et insuffisance rénale aiguë. La forme post-diarrhéique (E. coli producteur de shigatoxine) touche l’enfant et est la première cause d’insuffisance rénale aiguë de l’enfant de moins de 3 ans. SHU atypique (complément) avec un risque de récidive.",
    PNDS, saisie=vrai_faux("V Hémolyse mécanique avec schizocytes | Hémolyse auto-immune avec Coombs positif", "V 1re cause d’IRA avant 3 ans | Cause rare d’IRA chez l’enfant", "V Forme atypique récidivante | Forme atypique sans récidive")))
C(Carte("nvas-l-shu2", "263-04", "germes", "Agent du SHU post-diarrhéique", "unique", 3,
    "SHU post-diarrhéique de l’enfant : agent ?",
    ["E. coli producteur de shigatoxine"],
    ["Diarrhée", "Enfant"],
    "Agent",
    "Le SHU typique de l’enfant suit une diarrhée souvent sanglante à E. coli producteur de shigatoxine (STEC, O157:H7) ; antibiotiques et ralentisseurs du transit sont déconseillés.",
    CUEN, saisie=unique("+E. coli producteur de shigatoxine", "Salmonella enteritidis", "Rotavirus", "Clostridioides difficile")))
C(Carte("nvas-l-vas1", "263-10", "maladies", "Néphropathies vasculaires", "match", 4,
    "Néphropathie vasculaire et indice diagnostique : appariez.",
    ["Appariement"],
    ["Rein", "Vaisseaux"],
    "Diagnostic",
    "Infarctus rénal : douleur lombaire brutale, LDH élevées, zone triangulaire non rehaussée au scanner. Néphroangiosclérose bénigne : diagnostic d’élimination chez un hypertendu ancien, protéinurie inférieure à 1 g/j, reins de petite taille. Emboles de cristaux de cholestérol : insuffisance rénale subaiguë quelques jours à semaines après un geste endovasculaire, orteils pourpres, éosinophilie.",
    CUEN, saisie=appariement(("Infarctus rénal", "Zone triangulaire non rehaussée"), ("Néphroangiosclérose", "Hypertendu ancien, reins petits"), ("Emboles de cholestérol", "Après un geste endovasculaire"))))
C(Carte("nvas-l-mat1", "263-03", "etiologies", "Purpura thrombotique thrombocytopénique", "truefalse", 4,
    "PTT : vrai ou faux ?",
    ["Évaluer"],
    ["Microangiopathie", "Plaquettes"],
    "Étiologie",
    "Purpura thrombotique thrombocytopénique : déficit sévère en ADAMTS13 (activité inférieure à 10 %), le plus souvent auto-immun (anticorps anti-ADAMTS13) ; atteinte neurologique au premier plan, atteinte rénale modérée. Autres causes de MAT : SHU, médicaments (anti-VEGF, gemcitabine, anticalcineurines), HTA maligne, grossesse, cancers.",
    PNDS, saisie=vrai_faux("V ADAMTS13 < 10 % | ADAMTS13 normale", "V Le plus souvent auto-immun | Le plus souvent infectieux", "V Atteinte neurologique au premier plan | Atteinte rénale au premier plan")))
C(Carte("nvas-l-mat2", "263-03", "etiologies", "MAT médicamenteuses", "multiple", 4,
    "Microangiopathie thrombotique : causes médicamenteuses ?",
    ["Anti-VEGF", "Gemcitabine", "Anticalcineurines"],
    ["Microangiopathie", "Iatrogénie"],
    "Médicaments",
    "MAT médicamenteuses : anti-VEGF (bévacizumab), gemcitabine, mitomycine, anticalcineurines (ciclosporine, tacrolimus), quinine.",
    CUEN, saisie=multiple("+Anti-VEGF", "+Gemcitabine", "+Anticalcineurines", "Paracétamol", "Amoxicilline")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("nvas-d3-dfm1", "263-06", "maladies", "Dysplasie fibromusculaire", "match", 2,
    "Cause de sténose artérielle rénale et terrain : appariez.",
    ["Appariement"],
    ["Rein", "Artère"],
    "Causes",
    "Sténose de l’artère rénale : évoquée devant HTA résistante, OAP flash récidivants, souffle abdominal, insuffisance rénale aggravée sous IEC (créatinine augmentée de plus de 30 %), hypokaliémie, asymétrie rénale ; causes : athérome (sujet âgé, facteurs de risque, ostium), dysplasie fibromusculaire (femme jeune, partie moyenne et distale de l’artère, aspect en collier de perles).",
    CUEN, saisie=appariement(("Athérome", "Homme âgé tabagique"), ("Dysplasie fibromusculaire", "Femme jeune"), ("Aspect en collier de perles", "Dysplasie fibromusculaire"), ("Sténose ostiale", "Athérome"))))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-263-01", "263-02", "etiologies", "Microangiopathie", "unique", 6,
    "MAT de l’adulte et insuffisance rénale sans diarrhée : quel mécanisme ?",
    ["Anomalie du complément"],
    ["SHU atypique", "Éculizumab"],
    "Étiologie",
    "Mutation du facteur H ou anticorps anti-facteur H.",
    ("HAS · PNDS Syndrome hémolytique et urémique atypique / microangiopathies thrombotiques", "https://www.has-sante.fr"), saisie=unique("+Anomalie du complément", "Déficit en facteur VIII", "Déficit en IgA", "Anticorps anti-CCP")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-263-02", "263-09", "imagerie", "Artères rénales", "unique", 7,
    "Artère rénale en collier de perles : quelle maladie ?",
    ["Dysplasie fibromusculaire"],
    ["Femme jeune", "Deux tiers distaux"],
    "Imagerie",
    "Angioplastie sans stent.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Dysplasie fibromusculaire", "Athérome", "Takayasu", "Dissection")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-263-03", "263-06", "imagerie", "HTA rénovasculaire", "unique", 7,
    "Sténose athéromateuse rénale : où siège-t-elle ?",
    ["Ostium et tiers proximal"],
    ["Homme polyvasculaire", "Prolonge la plaque aortique"],
    "Anatomie",
    "Dysplasie : segments distaux.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Ostium et tiers proximal", "Tiers distal", "Hile", "Parenchyme")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-263-04", "263-03", "etiologies", "Microangiopathie thrombotique", "unique", 7,
    "Microangiopathie thrombotique : quelle enzyme déficitaire dans le PTT ?",
    ["ADAMTS13"],
    ["Multimères de Willebrand", "Échanges plasmatiques"],
    "Biologie",
    "Caplacizumab.",
    ("HAS · PNDS Syndrome hémolytique et urémique atypique / microangiopathies thrombotiques", "https://www.has-sante.fr"), saisie=unique("+ADAMTS13", "Pepsine", "Tryptase", "Lipase")))
C(Carte("v70-263-05", "263-05", "germes", "SHU", "unique", 7,
    "SHU typique : quel sérotype d’E. coli est le plus connu ?",
    ["O157:H7"],
    ["Shigatoxine", "Steak haché mal cuit"],
    "Microbiologie",
    "Aussi O26, O80.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+O157:H7", "O1", "K1", "O139")))
C(Carte("v71-263-01", "263-05", "prises-en-charge", "SHU : traitement", "unique", 6,
    "SHU typique de l’enfant : quel traitement ?",
    ["Symptomatique"],
    ["Dialyse si besoin", "Remplissage prudent"],
    "Traitement",
    "Prise en charge de l’insuffisance rénale : remplissage, dialyse si besoin, transfusion de globules rouges. Ni antibiotique, ni ralentisseur du transit.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Symptomatique", "Antibiotique systématique", "Corticoïdes à forte dose", "Échanges plasmatiques")))
C(Carte("v71-263-02", "263-09", "medicaments", "Médicament de la crise sclérodermique", "unique", 7,
    "Crise rénale sclérodermique : quelle classe d’antihypertenseurs débuter ?",
    ["IEC"],
    ["Captopril", "Quelle que soit la créatinine"],
    "Traitement",
    "Le captopril, d’action courte, se titre rapidement. L’IEC a transformé le pronostic de cette complication.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+IEC", "Bêtabloquant", "Inhibiteur calcique seul", "Diurétique thiazidique")))
C(Carte("v71-263-03", "263-08", "prises-en-charge", "Revascularisation rénale", "unique", 8,
    "Sténose athéromateuse de l’artère rénale : quelle situation fait revasculariser ?",
    ["OAP flash récidivants"],
    ["Traitement médical d’abord", "Angioplastie avec stent"],
    "Indication",
    "Le traitement médical est la règle. Revasculariser si OAP flash, HTA réfractaire ou dégradation rénale rapide.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+OAP flash récidivants", "HTA bien contrôlée", "Sténose à 40 %", "Découverte fortuite")))
C(Carte("v71-263-04", "263-02", "mecanismes", "Microangiopathie sans E. coli", "unique", 5,
    "SHU atypique, C3 bas : quel mécanisme ?",
    ["Anomalie du complément"],
    ["Voie alterne", "Éculizumab"],
    "Mécanisme",
    "L’éculizumab bloque la fraction C5.",
    ("HAS · PNDS Syndrome hémolytique et urémique atypique / microangiopathies thrombotiques", "https://www.has-sante.fr"), saisie=unique("+Anomalie du complément", "Shigatoxine d’une bactérie digestive", "Déficit en ADAMTS13", "Carence en vitamine B12")))
C(Carte("v71-263-05", "263-05", "germes", "Le steak haché en cause", "unique", 1,
    "Steak haché mal cuit et SHU : quel sérotype d’E. coli est le plus célèbre ?",
    ["O157:H7"],
    ["Shigatoxine", "Bovins porteurs"],
    "Sérotype",
    "Les bovins le portent sans être malades.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+O157:H7", "O1:K1", "O25:H4", "O139")))
C(Carte("v71-263-06", "263-05", "medicaments", "Le faux ami de l’intestin", "unique", 2,
    "E. coli producteur de shigatoxines : quel remède contre la diarrhée aggrave le risque ?",
    ["Ralentisseur du transit"],
    ["Toxine retenue", "Lopéramide"],
    "Médicament",
    "Il retient la toxine dans le côlon.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Ralentisseur du transit", "Soluté de réhydratation orale", "Paracétamol", "Régime sans résidu")))
C(Carte("v71-263-07", "263-05", "medicaments", "Attendre et soutenir", "unique", 2,
    "SHU après une diarrhée à STEC : de quelle nature est la prise en charge ?",
    ["Symptomatique"],
    ["Dialyse et transfusion au besoin", "Guérison habituelle"],
    "Nature",
    "Dialyse et transfusion couvrent la phase aiguë.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Symptomatique", "Antibiotique", "Immunosuppressive", "Anticoagulante")))
C(Carte("v71-263-08", "263-09", "maladies", "Une femme jeune, un souffle", "unique", 2,
    "HTA d’une femme de 35 ans avec souffle lombaire : quelle maladie artérielle ?",
    ["Dysplasie fibromusculaire"],
    ["Angioplastie sans stent", "Tiers moyen de l’artère"],
    "Maladie",
    "Une dilatation au ballon la guérit souvent.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Dysplasie fibromusculaire", "Athérome bilatéral", "Maladie de Horton", "Dissection aortique chronique")))
C(Carte("v71-263-09", "263-08", "imagerie", "Le sang qui file", "unique", 2,
    "Doppler d’une artère rénale rétrécie : que voit-on à l’endroit du rétrécissement ?",
    ["Accélération des vitesses"],
    ["Pic systolique élevé", "Signe direct"],
    "Anomalie",
    "C’est un signe direct.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Accélération des vitesses", "Absence de flux veineux", "Inversion du flux", "Calcul enclavé")))
C(Carte("v71-263-10", "263-08", "prises-en-charge", "Des poumons inondés en minutes", "unique", 3,
    "Rétrécissement athéromateux d’une artère rénale : quels accidents pulmonaires font poser un stent ?",
    ["OAP flash récidivants"],
    ["HTA sévère", "Fonction cardiaque conservée"],
    "Accidents",
    "La fonction cardiaque est souvent conservée.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+OAP flash récidivants", "Embolies pulmonaires", "Pneumothorax", "Pneumonies répétées")))
C(Carte("v71-263-11", "263-06", "imagerie", "Au ras de l’aorte", "unique", 7,
    "Plaque d’athérome d’une artère rénale : quel segment est touché ?",
    ["Ostium et tiers proximal"],
    ["Fumeur âgé", "Fibrodysplasie : siège opposé"],
    "Segment",
    "La fibrodysplasie atteint plutôt les deux tiers distaux.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Ostium et tiers proximal", "Tiers moyen et branches", "Tiers distal et hile", "Artères arquées du cortex")))
C(Carte("v71-263-12", "263-01", "biologie", "Des reins et des artères", "unique", 4,
    "Néphropathies vasculaires : comment est le sédiment urinaire ?",
    ["Pauvre"],
    ["Reins de taille réduite", "HTA ancienne"],
    "Sédiment",
    "La protéinurie dépasse rarement 1 g/j.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel, item 263 Néphropathies vasculaires", "https://www.cuen.fr"), saisie=unique("+Pauvre", "Riche en leucocytes", "Chargé de cylindres hématiques", "Plein de cristaux")))
