"""Item 276 · Hépatomégalie et masse abdominale."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel, item 276 Hépatomégalie et masse abdominale", "https://www.snfge.org")
AFEF = ("AFEF · Recommandations sur la biopsie hépatique ; EASL · Lésions hépatiques focales (2016) et CHC (2018)", "https://afef.asso.fr")

LOT = Lot(items=[276], theme={276: "gastro"}, icone={276: "stomach"}, etiquette={276: "Hépatomégalie et masse abdominale"})
C = LOT.cartes.append

C(Carte("hepm-definition", "276-01", "signes", "Définition d’une masse abdominale", "single", 2,
    "Définition d’une masse abdominale ?",
    ["Tuméfaction palpable intra-abdominale anormale"],
    ["Palpation", "Organe ou tumeur"],
    "Examen clinique",
    "Masse abdominale : tuméfaction perçue à la palpation (ou visible) de l’abdomen, persistante, correspondant à une augmentation de volume d’un organe (foie, rate, rein, vessie, utérus) ou à une formation tumorale, kystique ou inflammatoire. Hépatomégalie : flèche hépatique > 12 cm sur la ligne médioclaviculaire, ou bord inférieur palpable sous le rebord costal en l’absence de ptose (distension thoracique).",
    CDU, saisie=unique("+Masse intra-abdominale palpable", "Météorisme abdominal", "Ascite de moyenne abondance", "Douleur abdominale localisée")))
C(Carte("hepm-fleche", "276-01", "seuils", "Flèche hépatique", "slider", 2,
    "Flèche hépatique au-delà de laquelle on parle d’hépatomégalie ?",
    ["12 cm"],
    ["Ligne médioclaviculaire", "Percussion"],
    "Flèche",
    "La flèche hépatique se mesure sur la ligne médioclaviculaire droite, de la limite supérieure de matité (percussion) au bord inférieur (palpation) ; normale ≈ 10-12 cm. Au-delà de 12 cm : hépatomégalie. Un foie palpable peut être simplement abaissé (emphysème, épanchement pleural droit) sans être augmenté de volume.",
    CDU, saisie=curseur("Flèche hépatique", 12, 6, 20, 1, "cm")))
C(Carte("hepm-causes", "276-02", "etiologies", "Causes d’hépatomégalie", "sort", 3,
    "Classez chaque cause : hépatomégalie diffuse ou focale (tumorale) ?",
    ["Diffuse : foie cardiaque"],
    ["Stéatose", "Métastases"],
    "Homogène ou nodulaire",
    "Hépatomégalie homogène : stéatose (alcool, syndrome métabolique), hépatites, foie cardiaque (insuffisance cardiaque droite, péricardite constrictive : foie lisse, douloureux, reflux hépatojugulaire), syndrome de Budd-Chiari, cholestase, surcharges (hémochromatose, amylose), hémopathies. Hépatomégalie nodulaire ou focale : métastases (foie dur, irrégulier), carcinome hépatocellulaire sur cirrhose, abcès, kyste hydatique, kystes et polykystose. La cirrhose donne un foie dur à bord inférieur tranchant.",
    CDU, saisie=tri("Diffuse", "Focale", a=["Foie cardiaque", "Stéatose", "Hémochromatose"], b=["Métastases hépatiques", "Abcès hépatique", "Kyste hydatique"])))
C(Carte("hepm-masse-siege", "276-02", "etiologies", "Causes de masse selon le siège", "match", 3,
    "Associez chaque siège de masse à sa cause typique.",
    ["Fosse iliaque droite → cancer du cæcum"],
    ["Hypogastre", "Flanc"],
    "Topographie",
    "Orientation selon le siège : hypocondre droit (foie, vésicule distendue : signe de Courvoisier-Terrier dans le cancer de la tête du pancréas), épigastre (estomac, pancréas, anévrysme aortique battant et expansif), hypocondre gauche (splénomégalie), flanc (rein : contact lombaire), fosse iliaque droite (cancer du cæcum, plastron appendiculaire, maladie de Crohn), hypogastre (globe vésical, utérus, ovaire), fosse iliaque gauche (sigmoïde, sigmoïdite).",
    CDU, saisie=appariement(("Hypogastre, mate, sus-pubienne", "Globe vésical"), ("Flanc, contact lombaire", "Masse rénale"), ("Épigastre, battante, expansive", "Anévrysme aortique"), ("Hypocondre droit, ictère", "Vésicule de Courvoisier"))))
C(Carte("hepm-demarche", "276-03", "methodologie", "Démarche devant une masse", "order", 3,
    "Ordonnez la démarche devant une masse abdominale.",
    ["Interrogatoire et examen clinique"],
    ["Échographie", "Preuve histologique"],
    "Du simple au spécifique",
    "Démarche : 1) interrogatoire et examen (siège, organe d’origine, consistance, mobilité, signes associés : ictère, fièvre, amaigrissement) ; 2) écarter un globe vésical (sondage) ou une grossesse ; 3) biologie et échographie abdominale de première intention ; 4) scanner injecté (caractérisation, extension) ou IRM ; 5) preuve histologique (biopsie guidée) si une tumeur est suspectée et que le résultat change la prise en charge, sauf diagnostic non invasif possible (CHC sur cirrhose).",
    CDU, saisie=ordre("Interrogatoire et examen clinique", "Biologie et échographie", "Scanner injecté", "Biopsie guidée si nécessaire")))
C(Carte("hepm-examen", "276-04", "signes", "Examen d’une hépatomégalie", "multi", 2,
    "Éléments de l’examen orientant une hépatomégalie ?",
    ["Consistance et bord inférieur"],
    ["Foie cardiaque", "Cirrhose"],
    "Caractériser le foie",
    "Examen : flèche hépatique, consistance (ferme, dure, pierreuse), surface (lisse, nodulaire), bord inférieur (mousse ou tranchant), sensibilité, souffle (CHC), reflux hépatojugulaire et turgescence jugulaire (foie cardiaque), signes d’insuffisance hépatocellulaire (angiomes stellaires, érythrose palmaire) et d’hypertension portale (ascite, circulation collatérale, splénomégalie), ictère, adénopathie de Troisier, état général.",
    CDU, saisie=multiple("+Consistance et bord inférieur", "+Reflux hépatojugulaire", "+Circulation veineuse collatérale", "Signe de Babinski", "Signe de Lasègue")))
C(Carte("hepm-interrogatoire", "276-04", "signes", "Interrogatoire d’une masse abdominale", "multi", 2,
    "Éléments d’interrogatoire utiles devant une hépatomégalie ?",
    ["Consommation d’alcool"],
    ["Métastases", "Kyste hydatique"],
    "Contexte",
    "Interrogatoire : consommation d’alcool, facteurs de risque d’hépatite virale (transfusion, toxicomanie, origine géographique), syndrome métabolique, antécédents de cancer (métastases), insuffisance cardiaque, médicaments, voyage ou contact avec des chiens en zone d’élevage (kyste hydatique), fièvre (abcès), signes généraux (amaigrissement), douleur, prurit, ictère.",
    CDU, saisie=multiple("+Consommation d’alcool", "+Antécédent de cancer", "+Contact avec des chiens en zone rurale", "Groupe sanguin", "Latéralité manuelle")))
C(Carte("hepm-examens", "276-05", "imagerie", "Examens de première intention", "multi", 2,
    "Examens de première intention devant une hépatomégalie ?",
    ["Échographie abdominale"],
    ["Bilan hépatique", "NFS, TP"],
    "Bilan initial",
    "Première intention : échographie abdominale (taille, homogénéité, lésions focales, dysmorphie, vaisseaux, voies biliaires, ascite, rate) et biologie (bilan hépatique : transaminases, GGT, PAL, bilirubine ; TP et albumine ; NFS-plaquettes ; CRP ; sérologies virales B et C ; ferritine et coefficient de saturation de la transferrine ; alphafœtoprotéine si nodule sur hépatopathie). Puis scanner ou IRM hépatique pour caractériser une lésion focale.",
    CDU, saisie=multiple("+Échographie abdominale", "+Bilan hépatique complet", "+TP et NFS-plaquettes", "Biopsie hépatique d’emblée", "TEP-scanner d’emblée")))
C(Carte("hepm-pbh-ind", "276-06", "prises-en-charge", "Indications de la biopsie hépatique", "multi", 3,
    "Indications de la biopsie hépatique ?",
    ["Hépatopathie de cause indéterminée"],
    ["Lésion focale", "Diagnostic histologique"],
    "Histologie utile",
    "Indications : hépatopathie chronique de cause indéterminée après bilan non invasif, suspicion d’hépatite auto-immune ou de maladie infiltrative, évaluation de la fibrose quand les tests non invasifs sont discordants, nodule hépatique non caractérisé par l’imagerie, métastase de primitif inconnu. La biopsie n’est pas nécessaire pour un CHC typique sur cirrhose (diagnostic radiologique), ni pour un kyste simple ou un angiome typique.",
    AFEF, saisie=multiple("+Hépatopathie de cause indéterminée", "+Suspicion d’hépatite auto-immune", "+Nodule non caractérisé", "Angiome hépatique typique", "Kyste biliaire simple")))
C(Carte("hepm-pbh-ci", "276-06", "seuils", "Contre-indications de la ponction-biopsie hépatique", "multi", 3,
    "Contre-indications de la biopsie hépatique transpariétale ?",
    ["Troubles de l’hémostase"],
    ["Épanchement péritonéal", "Dilatation des voies biliaires"],
    "Voie transjugulaire",
    "Contre-indications de la voie transpariétale : troubles de l’hémostase (TP < 50 %, plaquettes < 60 000/mm³, antiagrégants ou anticoagulants non arrêtés), ascite abondante, dilatation des voies biliaires, suspicion de kyste hydatique (risque de choc anaphylactique et d’essaimage), lésion vasculaire (angiome, péliose), patient non coopérant. Alternative en cas de troubles de l’hémostase ou d’ascite : voie transjugulaire.",
    AFEF, saisie=multiple("+TP < 50 % ou plaquettes < 60 000", "+Ascite abondante", "+Suspicion de kyste hydatique", "Âge > 70 ans", "Transaminases > 5N")))
C(Carte("hepm-chc", "276-07", "imagerie", "Scanner d’un CHC typique", "single", 3,
    "Nodule sur cirrhose : hyperartériel puis lavage portal. Diagnostic ?",
    ["Carcinome hépatocellulaire"],
    ["Wash-in", "Wash-out"],
    "Critères non invasifs",
    "Sur foie cirrhotique, un nodule de plus de 1 cm présentant au scanner ou à l’IRM multiphasique un rehaussement à la phase artérielle (wash-in) suivi d’un lavage à la phase portale ou tardive (wash-out) est un carcinome hépatocellulaire : diagnostic non invasif, sans biopsie (critères EASL, LI-RADS 5). Hors cirrhose ou aspect atypique, une biopsie est nécessaire.",
    AFEF, saisie=unique("+Carcinome hépatocellulaire", "Angiome hépatique", "Hyperplasie nodulaire", "Kyste biliaire")))
C(Carte("hepm-metastases", "276-08", "imagerie", "Scanner de métastases hépatiques", "single", 2,
    "Nodules hépatiques multiples hypodenses en cible, cancer colique connu ?",
    ["Métastases hépatiques"],
    ["Multiples", "Rehaussement périphérique"],
    "Primitif connu",
    "Métastases hépatiques au scanner : lésions multiples, de tailles variées, hypodenses au temps portal avec rehaussement périphérique annulaire (aspect en cible) pour les métastases de cancer colorectal ; hypervasculaires pour les tumeurs neuroendocrines, le rein, le mélanome, le sein. Ce sont les tumeurs malignes du foie les plus fréquentes, devant le CHC. Primitifs fréquents : côlon-rectum, pancréas, sein, poumon.",
    CDU, saisie=unique("+Métastases hépatiques", "Kystes biliaires", "Angiomes typiques", "Stéatose focale")))
C(Carte("hepm-kyste", "276-09", "imagerie", "Kyste hépatique typique", "multi", 2,
    "Aspect scanner d’un kyste biliaire simple ?",
    ["Hypodense liquidien homogène"],
    ["Bénignité", "Contenu"],
    "Bénin",
    "Kyste biliaire simple : lésion arrondie, homogène, de densité liquidienne (≈ 0-20 UH), à paroi fine invisible, sans cloison ni rehaussement après injection ; à l’échographie, anéchogène avec renforcement postérieur. Fréquent, bénin, sans surveillance ni traitement s’il est asymptomatique. Cloisons, calcifications pariétales, membrane décollée ou vésicules filles évoquent un kyste hydatique ; paroi épaisse et rehaussée, un abcès ou une tumeur kystique.",
    CDU, saisie=multiple("+Densité liquidienne homogène", "+Paroi fine", "+Absence de rehaussement", "Vésicules filles", "Rehaussement en cible")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hepm-definition": "edn-276-01-v58",
    "hepm-causes": "edn-276-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 17) ---
C(Carte("hepm-t-exa1", "276-04", "signes", "Examen d’une hépatomégalie", "match", 4,
    "Hépatomégalie : signe associé évocateur ?",
    ["Appariement"],
    ["Flèche", "Palpation"],
    "Examen",
    "Interrogatoire : alcool, facteurs de risque d’hépatite virale, voyage, médicaments. Examen : flèche hépatique, bord inférieur (tranchant dans la cirrhose), turgescence jugulaire et reflux hépatojugulaire (foie cardiaque), angiomes stellaires et érythrose palmaire (insuffisance hépatocellulaire).",
    CDU, saisie=appariement(("Reflux hépatojugulaire", "Foie cardiaque"), ("Angiomes stellaires", "Insuffisance hépatocellulaire"), ("Bord inférieur tranchant", "Cirrhose"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("hepm-i-def1", "276-01", "signes", "Hépatomégalie : définition", "multiple", 3,
    "Hépatomégalie : définition clinique ?",
    ["Flèche hépatique > 12 cm", "Mesure sur la ligne médioclaviculaire droite", "Bord inférieur palpable sans ptose", "Limite supérieure de matité repérée"],
    ["Percussion", "Hypochondre"],
    "Foie",
    "Masse abdominale : tuméfaction perçue à la palpation, correspondant à une augmentation de volume d’un organe ou à une formation anormale. Hépatomégalie : flèche hépatique > 12 cm, mesurée sur la ligne médioclaviculaire droite de la limite supérieure de matité au bord inférieur, ou bord inférieur palpable sous le rebord costal en l’absence de ptose. Un foie palpable peut être simplement abaissé (emphysème).",
    CDU, saisie=multiple("+Flèche hépatique > 12 cm", "+Mesure sur la ligne médioclaviculaire droite", "+Bord inférieur palpable sans ptose", "+Limite supérieure de matité repérée", "Flèche hépatique > 6 cm", "Mesure sur la ligne axillaire")))
C(Carte("hepm-i-def2", "276-01", "signes", "Foie palpable", "unique", 4,
    "Foie palpable chez un emphysémateux, flèche à 10 cm : conclusion ?",
    ["Foie abaissé"],
    ["Distension", "Matité"],
    "Ptose",
    "Un foie palpable peut être simplement abaissé (emphysème, ptose) : la flèche hépatique, mesurée de la limite supérieure de matité au bord inférieur, reste normale.",
    CDU, saisie=unique("+Foie abaissé", "Hépatomégalie vraie", "Splénomégalie", "Masse rénale")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("hepm-a-exa1", "276-05", "biologie", "Masse abdominale : première intention", "match", 3,
    "Orientation et examen : appariez.",
    ["Appariement"],
    ["Foie", "Bilan"],
    "Examens",
    "Première intention : échographie abdominale (foie, voies biliaires, rate), bilan hépatique, NFS. Hépatopathie : sérologies virales B et C, coefficient de saturation de la transferrine (hémochromatose). Alphafœtoprotéine si nodule sur hépatopathie. IRM hépatique pour caractériser une lésion focale.",
    AFEF, saisie=appariement(("Nodule sur cirrhose", "Alphafœtoprotéine"), ("Suspicion d’hémochromatose", "Saturation de la transferrine"), ("Lésion focale à caractériser", "IRM hépatique"))))
C(Carte("hepm-a-exa2", "276-05", "imagerie", "Imagerie de première intention", "unique", 2,
    "Hépatomégalie : imagerie de première intention ?",
    ["Échographie abdominale"],
    ["Foie", "Voies biliaires"],
    "Imagerie",
    "L’échographie abdominale est l’examen de première intention : taille et structure du foie, voies biliaires, lésions focales, signes d’hypertension portale.",
    AFEF, saisie=unique("+Échographie abdominale", "TEP-scanner", "Scintigraphie hépatique", "Artériographie")))
C(Carte("hepm-a-mts1", "276-08", "imagerie", "Métastases hépatiques au scanner", "truefalse", 3,
    "Métastases hépatiques : vrai ou faux ?",
    ["Évaluer"],
    ["Portal", "Cible"],
    "Imagerie",
    "Les métastases sont les tumeurs malignes du foie les plus fréquentes : lésions multiples, de tailles variées, hypodenses au temps portal avec rehaussement périphérique annulaire (aspect en cible) ; hypervasculaires pour les tumeurs neuroendocrines, le rein, le mélanome.",
    AFEF, saisie=vrai_faux("V Tumeurs malignes hépatiques les plus fréquentes | Tumeurs malignes hépatiques rares", "V Hypodenses au temps portal | Hyperdenses au temps portal", "V Neuroendocrines hypervasculaires | Neuroendocrines hypovasculaires")))
C(Carte("hepm-a-mts2", "276-08", "imagerie", "Aspect en cible", "unique", 3,
    "Lésions hépatiques multiples hypodenses à rehaussement annulaire : diagnostic ?",
    ["Métastases hépatiques"],
    ["Portal", "Multiples"],
    "Imagerie",
    "Des lésions multiples, de tailles variées, hypodenses au temps portal avec rehaussement périphérique annulaire (cible) évoquent des métastases.",
    AFEF, saisie=unique("+Métastases hépatiques", "Kystes biliaires simples", "Hémangiomes typiques", "Stéatose focale")))
C(Carte("hepm-a-dem1", "276-03", "methodologie", "Démarche devant une masse abdominale", "order", 3,
    "Masse de l’abdomen palpée : ordre de la démarche ?",
    ["Confirmer la masse", "Écarter un globe vésical", "Organe d’origine", "Preuve histologique"],
    ["Imagerie", "Biopsie"],
    "Démarche",
    "1) Confirmer la masse, 2) écarter un globe vésical, 3) déterminer l’organe d’origine par l’imagerie, 4) caractériser, 5) preuve histologique si une tumeur est suspectée et que le résultat change la prise en charge, sauf diagnostic non invasif possible (CHC sur cirrhose).",
    CDU, saisie=ordre("Confirmer la masse", "Écarter un globe vésical", "Organe d’origine", "Preuve histologique")))
C(Carte("hepm-a-dem2", "276-03", "methodologie", "Biopsie d’une masse", "unique", 3,
    "Masse hépatique suspecte : quand se passer de biopsie ?",
    ["Diagnostic non invasif possible"],
    ["CHC", "Cirrhose"],
    "Histologie",
    "La preuve histologique est requise si le résultat change la prise en charge, sauf diagnostic non invasif possible (CHC typique sur cirrhose selon les critères EASL).",
    AFEF, saisie=unique("+Diagnostic non invasif possible", "Patient âgé de plus de 50 ans au diagnostic", "Masse de moins de 10 cm", "Bilan hépatique normal")))
C(Carte("hepm-a-chc1", "276-07", "imagerie", "CHC typique", "truefalse", 3,
    "CHC sur cirrhose : vrai ou faux ?",
    ["Évaluer"],
    ["EASL", "Lavage"],
    "Imagerie",
    "Sur foie cirrhotique, un nodule de plus de 1 cm présentant au scanner ou à l’IRM multiphasique un rehaussement à la phase artérielle suivi d’un lavage à la phase portale ou tardive permet un diagnostic non invasif (critères EASL).",
    AFEF, saisie=vrai_faux("V Nodule de plus de 1 cm | Nodule de plus de 5 cm exigé", "V Rehaussement artériel puis lavage | Hypodense au temps artériel", "V Diagnostic sans biopsie possible | Biopsie exigée même si typique")))
C(Carte("hepm-a-chc2", "276-07", "imagerie", "Wash-out", "unique", 3,
    "CHC : comportement au temps portal après rehaussement artériel ?",
    ["Lavage"],
    ["Cirrhose", "Imagerie"],
    "Imagerie",
    "Le CHC typique se rehausse au temps artériel puis présente un lavage (wash-out) au temps portal ou tardif.",
    AFEF, saisie=unique("+Lavage", "Rehaussement persistant", "Absence de prise de contraste", "Calcifications")))
C(Carte("hepm-a-kys1", "276-09", "imagerie", "Kyste hépatique simple", "truefalse", 3,
    "Kyste biliaire simple : vrai ou faux ?",
    ["Évaluer"],
    ["Échographie", "Surveillance"],
    "Imagerie",
    "Le kyste biliaire simple est une lésion arrondie, anéchogène avec renforcement postérieur, sans cloison ni rehaussement après injection ; sans surveillance ni traitement s’il est asymptomatique. Des vésicules filles ou une paroi calcifiée évoquent un kyste hydatique.",
    AFEF, saisie=vrai_faux("V Sans surveillance si asymptomatique | Surveillance semestrielle obligée", "V Anéchogène avec renforcement postérieur | Hyperéchogène avec cône d’ombre", "V Vésicules filles : hydatique | Vésicules filles : kyste simple")))
C(Carte("hepm-a-kys2", "276-09", "imagerie", "Kyste hydatique", "unique", 3,
    "Kyste hépatique avec vésicules filles : diagnostic ?",
    ["Kyste hydatique"],
    ["Échinocoque", "Chien"],
    "Imagerie",
    "Des vésicules filles, une membrane décollée ou une paroi calcifiée évoquent un kyste hydatique (Echinococcus granulosus) ; sérologie et pas de ponction à l’aveugle.",
    AFEF, saisie=unique("+Kyste hydatique", "Kyste biliaire simple", "Abcès amibien", "Hémangiome")))
C(Carte("hepm-a-cau1", "276-02", "etiologies", "Causes d’hépatomégalie", "match", 3,
    "Hépatomégalie et cause : appariez.",
    ["Appariement"],
    ["Foie", "Palpation"],
    "Étiologies",
    "Foie dur à bord inférieur tranchant : cirrhose. Hépatomégalie homogène lisse : stéatose (syndrome métabolique), foie cardiaque. Douloureuse avec ascite : syndrome de Budd-Chiari. Nodulaire : métastases, carcinome hépatocellulaire sur cirrhose. Grosse vésicule palpable avec ictère : signe de Courvoisier-Terrier dans le cancer de la tête du pancréas.",
    CDU, saisie=appariement(("Bord inférieur tranchant", "Cirrhose"), ("Grosse vésicule et ictère", "Cancer de la tête du pancréas"), ("Hépatomégalie douloureuse et ascite", "Budd-Chiari"), ("Hépatomégalie lisse et syndrome métabolique", "Stéatose"))))
C(Carte("hepm-a-cau2", "276-02", "etiologies", "Signe de Courvoisier-Terrier", "unique", 3,
    "Ictère avec grosse vésicule palpable non douloureuse : évoque ?",
    ["Cancer de la tête du pancréas"],
    ["Obstruction", "Biliaire"],
    "Étiologie",
    "Le signe de Courvoisier-Terrier (grosse vésicule palpable et ictère) évoque une obstruction tumorale de la voie biliaire principale, typiquement un cancer de la tête du pancréas.",
    CDU, saisie=unique("+Cancer de la tête du pancréas", "Lithiase cholédocienne", "Hépatite virale aiguë", "Cholécystite aiguë")))
C(Carte("hepm-a-cau3", "276-02", "etiologies", "Hépatomégalie homogène", "multiple", 3,
    "Hépatomégalie homogène : causes ?",
    ["Stéatose", "Foie cardiaque", "Hémopathie infiltrante"],
    ["Lisse", "Diffuse"],
    "Étiologies",
    "Hépatomégalie homogène : stéatose (syndrome métabolique, alcool), foie cardiaque (insuffisance cardiaque droite), hémopathie infiltrante, surcharge (hémochromatose), hépatite.",
    CDU, saisie=multiple("+Stéatose", "+Foie cardiaque", "+Hémopathie infiltrante", "Kyste hydatique unique", "Métastase unique")))

# --- couverture 2026-12 (vague 22) ---

# --- couverture 2026-12 (vague 37) ---
C(Carte("hepm-e3-ex1", "276-04", "signes", "Hépatomégalie : cardiaque", "unique", 2,
    "Hépatomégalie douloureuse avec reflux hépato-jugulaire : origine ?",
    ["Insuffisance cardiaque droite"],
    ["Foie", "Cœur"],
    "Origine",
    "Hépatomégalie : interrogatoire (alcool, médicaments, voyages, antécédents de cancer, insuffisance cardiaque) ; examen : consistance, bord inférieur (tranchant, mousse), surface (nodulaire), sensibilité ; hépatomégalie cardiaque : douloureuse, lisse, ferme, reflux hépato-jugulaire, turgescence jugulaire ; cirrhose : bord tranchant, dure.",
    CDU, saisie=unique("+Insuffisance cardiaque droite", "Cirrhose alcoolique compensée", "Stéatose hépatique isolée", "Kyste biliaire simple")))
C(Carte("hepm-e3-dem1", "276-03", "imagerie", "Masse abdominale : imagerie", "unique", 2,
    "Masse abdominale palpée : premier examen d’imagerie ?",
    ["Échographie abdominale"],
    ["Abdomen", "Masse"],
    "Imagerie",
    "Démarche devant une hépatomégalie ou une masse abdominale : interrogatoire, examen clinique (confirmer la masse, organe d’origine), biologie orientée, échographie abdominale en première intention puis scanner ou IRM ; biopsie si le diagnostic non invasif est impossible (CHC sur cirrhose : diagnostic non invasif possible).",
    AFEF, saisie=unique("+Échographie abdominale", "Coloscopie", "Scintigraphie osseuse corps entier", "TEP-scanner")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-276-01", "276-06", "sante-publique", "Biopsie hépatique", "unique", 7,
    "Coagulation trop altérée : quelle voie pour la biopsie du foie ?",
    ["Transjugulaire"],
    ["TP < 50 %", "Mesure du gradient de pression"],
    "Santé publique",
    "Pas de brèche capsulaire.",
    ("AFEF · Recommandations sur la biopsie hépatique ; EASL · Lésions hépatiques focales (2016) et CHC (2018)", "https://afef.asso.fr"), saisie=unique("+Transjugulaire", "Percutanée intercostale", "Coloscopique", "Transgastrique")))
C(Carte("v71-276-01", "276-05", "imagerie", "Angiome hépatique", "unique", 6,
    "Nodule hépatique très hyperintense en T2, prise de contraste en mottes périphériques : quel diagnostic ?",
    ["Hémangiome"],
    ["Remplissage centripète", "Bénin"],
    "Imagerie",
    "Tumeur bénigne du foie la plus fréquente : ni biopsie, ni surveillance si l’aspect est typique.",
    ("AFEF · Recommandations sur la biopsie hépatique ; EASL · Lésions hépatiques focales (2016) et CHC (2018)", "https://afef.asso.fr"), saisie=unique("+Hémangiome", "Adénome", "Métastase", "Carcinome hépatocellulaire")))
C(Carte("v71-276-02", "276-05", "germes", "Abcès hépatique", "unique", 6,
    "Fièvre, douleur hépatique, collection au scanner, retour des tropiques : quel parasite évoquer ?",
    ["Entamoeba histolytica"],
    ["Sérologie", "Pus chocolat"],
    "Germe",
    "Abcès amibien : sérologie presque toujours positive, métronidazole, puis tilbroquinol ou paromomycine contre les kystes.",
    ("AFEF · Recommandations sur la biopsie hépatique ; EASL · Lésions hépatiques focales (2016) et CHC (2018)", "https://afef.asso.fr"), saisie=unique("+Entamoeba histolytica", "Giardia intestinalis", "Taenia saginata", "Ascaris lumbricoides")))
C(Carte("v71-276-03", "276-04", "signes", "Reflux hépatojugulaire", "unique", 4,
    "Foie cardiaque : que devient l’hépatomégalie sous diurétiques ?",
    ["Elle régresse"],
    ["Foie « accordéon »", "Congestion"],
    "Évolution",
    "Hépatomégalie lisse, sensible, avec reflux hépatojugulaire, qui diminue avec la congestion : « foie accordéon ».",
    ("CDU-HGE · Référentiel, item 276 Hépatomégalie et masse abdominale", "https://www.snfge.org"), saisie=unique("+Elle régresse", "Elle durcit", "Elle se calcifie", "Elle devient nodulaire")))
C(Carte("v71-276-04", "276-05", "maladies", "Hyperplasie nodulaire focale", "unique", 7,
    "Nodule hépatique avec cicatrice centrale vasculaire : quel diagnostic ?",
    ["Hyperplasie nodulaire focale"],
    ["Femme jeune", "Aucun traitement"],
    "Diagnostic",
    "Lésion bénigne, sans risque de saignement ni de cancer. L’IRM typique dispense de biopsie et de suivi.",
    ("AFEF · Recommandations sur la biopsie hépatique ; EASL · Lésions hépatiques focales (2016) et CHC (2018)", "https://afef.asso.fr"), saisie=unique("+Hyperplasie nodulaire focale", "Métastase", "Kyste hydatique", "Abcès")))
