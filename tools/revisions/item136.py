"""Item 136 · Anesthésie locale, locorégionale et générale."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFAR = ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org")
DEC = ("Décret n° 94-1050 du 5 décembre 1994 relatif à la sécurité anesthésique (articles D. 6124-91 à 103 CSP)", "https://www.legifrance.gouv.fr")
HASR = ("HAS · Programmes de réhabilitation rapide en chirurgie (RAAC), 2016", "https://www.has-sante.fr")

LOT = Lot(items=[136], theme={136: "prevention"}, icone={136: "needle"}, etiquette={136: "Anesthésie"})
C = LOT.cartes.append

C(Carte("anst-actes", "136-01", "sante-publique", "Activité anesthésique en France", "single", 3,
    "Nombre annuel d’actes d’anesthésie en France ?",
    ["Environ 11 millions"],
    ["Ordre de grandeur", "Endoscopies"],
    "Épidémiologie",
    "Environ 11 à 13 millions d’actes d’anesthésie par an en France (enquête SFAR-Inserm 1996 : 8 millions, 11 millions en 2010). Les interventions les plus fréquentes : endoscopies digestives, chirurgie de la cataracte, chirurgie orthopédique et traumatologique, accouchement (analgésie péridurale), chirurgie digestive. Plus de la moitié en ambulatoire.",
    SFAR, saisie=unique("+Environ 11 millions", "Environ 1 million", "Environ 100 000", "Environ 50 millions")))
C(Carte("anst-mortalite", "136-02", "sante-publique", "Mortalité imputable à l’anesthésie", "single", 2,
    "Mortalité totalement imputable à l’anesthésie en France ?",
    ["Environ 1 pour 145 000"],
    ["Inserm 1999", "Baisse"],
    "Mortalité",
    "Enquête SFAR-Inserm (1999) : mortalité totalement imputable à l’anesthésie ≈ 1/145 000 anesthésies (≈ 1/100 000 en incluant les décès partiellement imputables), soit une division par 10 depuis les années 1980 (1/13 000). Principales causes : complications respiratoires (inhalation, hypoventilation postopératoire par morphiniques), cardiovasculaires (hypotension) ; défaut de surveillance postopératoire fréquent. D’où le décret de 1994 et la SSPI.",
    SFAR, saisie=unique("+Environ 1 pour 145 000", "Environ 1 pour 1 000", "Environ 1 pour 10 000", "1 pour 10 millions")))
C(Carte("anst-decret", "136-03", "prises-en-charge", "Décret anesthésie 1994", "multi", 1,
    "Obligations du décret anesthésie de 1994 ?",
    ["Consultation, visite, surveillance continue, SSPI"],
    ["Délai", "Réveil"],
    "Décret",
    "Décret du 5 décembre 1994 : consultation pré-anesthésique plusieurs jours avant une intervention programmée (par un médecin anesthésiste-réanimateur), visite pré-anesthésique dans les heures précédant l’acte, moyens de surveillance et matériel adaptés (monitorage), surveillance continue post-interventionnelle en SSPI (salle de soins post-interventionnelle) avec personnel dédié, et vérification du matériel. Le consentement et la traçabilité (dossier d’anesthésie) sont requis.",
    DEC, saisie=multiple("+Consultation plusieurs jours avant l’acte programmé", "+Visite pré-anesthésique avant l’acte", "+Surveillance en SSPI", "Consultation le matin même acceptable en programmé", "Réveil dans la chambre du patient")))
C(Carte("anst-cpa", "136-04", "prises-en-charge", "Consultation pré-anesthésique", "multi", 1,
    "Objectifs de la consultation pré-anesthésique ?",
    ["Évaluer le risque, informer, préparer"],
    ["ASA", "Intubation"],
    "Consultation",
    "La CPA évalue le risque (classe ASA 1 à 5, comorbidités, traitements, allergies, antécédents anesthésiques personnels et familiaux), prédit une intubation ou ventilation difficile (Mallampati, ouverture de bouche, distance thyro-mentonnière), choisit la technique d’anesthésie, gère les traitements (anticoagulants, antiagrégants, IEC…), prescrit les examens complémentaires seulement s’ils sont orientés (pas de bilan systématique), informe et recueille le consentement, et donne les consignes de jeûne (6 h solides, 2 h liquides clairs).",
    SFAR, saisie=multiple("+Classe ASA", "+Critères d’intubation difficile", "+Information et consentement", "Arrêt des antihypertenseurs", "Bilan sanguin standard d’office", "Jeûne de liquides clairs 12 h")))
C(Carte("anst-types", "136-05", "prises-en-charge", "Types d’anesthésie", "sort", 1,
    "Classez ces techniques : anesthésie générale ou locorégionale ?",
    ["Rachianesthésie : locorégionale"],
    ["Conscience", "Bloc"],
    "Types",
    "Trois grands types : anesthésie générale (perte de conscience pharmacologique : hypnose, analgésie, ± curarisation), anesthésie locorégionale (périmédullaire : rachianesthésie, péridurale ; blocs périphériques : bloc du plexus brachial, bloc fémoral, bloc intraveineux), anesthésie locale (infiltration, topique). La sédation est un continuum entre anesthésie locale et générale.",
    SFAR, saisie=tri("Générale", "Locorégionale", a=["Induction au propofol", "Anesthésie par halogénés inhalés"], b=["Rachianesthésie", "Péridurale", "Bloc du plexus brachial", "Bloc fémoral"])))
C(Carte("anst-ag", "136-06", "complications", "Anesthésie générale", "multi", 1,
    "Complications de l’anesthésie générale ?",
    ["Inhalation, hypotension, anaphylaxie, NVPO"],
    ["Voies aériennes", "Allergie"],
    "AG",
    "Anesthésie générale = hypnose (propofol, halogénés), analgésie (morphiniques), ± curarisation, avec contrôle des voies aériennes (masque laryngé, intubation). Complications : intubation difficile et hypoxémie, inhalation du contenu gastrique (syndrome de Mendelson ; estomac plein → induction en séquence rapide), hypotension, anaphylaxie (curares, latex, antibiotiques), hyperthermie maligne (halogénés, succinylcholine ; dantrolène), nausées-vomissements postopératoires, mémorisation, curarisation résiduelle, dysfonction cognitive postopératoire chez le sujet âgé.",
    SFAR, saisie=multiple("+Inhalation bronchique", "+Anaphylaxie aux curares", "Hypothermie maligne", "+Nausées et vomissements", "Céphalée post-ponction durale spécifique", "Hématome périmédullaire")))
C(Carte("anst-alr", "136-07", "complications", "Anesthésie locorégionale", "multi", 2,
    "Complications de la rachianesthésie ?",
    ["Hypotension, céphalée, rétention urinaire"],
    ["Sympathique", "Brèche"],
    "ALR",
    "Rachianesthésie (injection intrathécale) : bloc sympathique → hypotension et bradycardie (rachianesthésie haute), céphalée post-ponction durale (positionnelle, traitée par blood patch si persistante), rétention urinaire, hématome périmédullaire (rare, grave : contre-indication si troubles de l’hémostase ou anticoagulant non arrêté), infection. Blocs périphériques : toxicité systémique des anesthésiques locaux, lésion nerveuse. Indications : chirurgie des membres, sous-ombilicale, obstétrique, analgésie postopératoire.",
    SFAR, saisie=multiple("+Hypotension artérielle", "+Céphalée posturale", "Diarrhée aiguë", "+Hématome périmédullaire", "Hyperthermie maligne", "Inhalation pendant l’intubation")))
C(Carte("anst-al-mecanisme", "136-08", "mecanismes", "Mécanisme des anesthésiques locaux", "single", 2,
    "Mécanisme d’action des anesthésiques locaux ?",
    ["Blocage des canaux sodiques"],
    ["Potentiel d’action", "Fibres"],
    "Pharmacologie",
    "Les anesthésiques locaux bloquent de façon réversible les canaux sodiques voltage-dépendants depuis la face intracellulaire, empêchant la dépolarisation et la propagation du potentiel d’action. Les petites fibres (C, Aδ) et les fibres sympathiques sont bloquées avant les fibres motrices (bloc différentiel). Un pH acide (tissu infecté) diminue leur efficacité (forme ionisée).",
    SFAR, saisie=unique("+Blocage des canaux sodiques", "Agonisme des récepteurs opioïdes", "Blocage des canaux calciques", "Agonisme GABA-A", "Antagonisme NMDA")))
C(Carte("anst-al-molecules", "136-09", "medicaments", "Anesthésiques locaux", "multi", 3,
    "Toxicité systémique des anesthésiques locaux : vrais signes ?",
    ["Goût métallique, convulsions, arythmie"],
    ["Prodromes", "Intralipide"],
    "Toxicité",
    "Principaux anesthésiques locaux (amino-amides) : lidocaïne (courte durée, aussi antiarythmique), mépivacaïne, ropivacaïne et lévobupivacaïne (longue durée, moins cardiotoxiques), bupivacaïne (la plus cardiotoxique). Toxicité systémique (injection intravasculaire, surdosage) : prodromes neurologiques (goût métallique, paresthésies péribuccales, acouphènes, vertiges) puis convulsions, puis troubles du rythme et arrêt cardiaque. Traitement : arrêt de l’injection, oxygénation, émulsion lipidique IV (Intralipide 20 %).",
    SFAR, saisie=multiple("+Goût métallique", "+Paresthésies péribuccales", "Hypertension artérielle", "+Arythmie ventriculaire", "Hyperthermie", "Bradypnée par effet morphinique")))
C(Carte("anst-douleur-travail", "136-10", "mecanismes", "Douleur du travail", "match", 3,
    "Associez chaque phase du travail à ses voies douloureuses.",
    ["Dilatation → T10-L1"],
    ["Viscéral", "Somatique"],
    "Physiologie",
    "Première phase (dilatation cervicale, contractions utérines) : douleur viscérale par fibres C, afférences sympathiques rejoignant la moelle en T10 à L1. Deuxième phase (expulsion, distension du périnée et du vagin) : douleur somatique par le nerf pudendal (S2-S4). Une péridurale doit couvrir T10 à S4 pour l’expulsion.",
    SFAR, saisie=appariement(("Dilatation du col", "Racines T10 à L1"), ("Expulsion", "Nerf pudendal S2 à S4"), ("Contractions utérines", "Douleur viscérale par fibres C"))))
C(Carte("anst-obstetrique", "136-11", "prises-en-charge", "Analgésie obstétricale", "multi", 1,
    "Péridurale obstétricale : vrais énoncés ?",
    ["Technique de référence, hypotension possible"],
    ["Anticipation", "Hémostase"],
    "Obstétrique",
    "La péridurale est la technique de référence de l’analgésie du travail (≈ 80 % des accouchements en France) : consultation d’anesthésie obligatoire au 3e trimestre, plaquettes et hémostase selon contexte. Complications : hypotension (remplissage, éphédrine ou phényléphrine), céphalée post-ponction durale (brèche accidentelle), fièvre, prurit (morphiniques), rétention urinaire, toxicité des anesthésiques locaux, rarement hématome. Pour la césarienne, la rachianesthésie est préférée à l’anesthésie générale (risque d’intubation difficile et d’inhalation chez la femme enceinte).",
    SFAR, saisie=multiple("+Consultation d’anesthésie au troisième trimestre", "+Hypotension maternelle possible", "+Rachianesthésie préférée pour la césarienne", "Anesthésie générale de première intention pour la césarienne", "Contre-indiquée en cas d’utérus cicatriciel")))
C(Carte("anst-raac", "136-12", "prises-en-charge", "RAAC et ambulatoire", "multi", 2,
    "Mesures de réhabilitation améliorée après chirurgie (RAAC) ?",
    ["Jeûne court, analgésie multimodale, lever précoce"],
    ["Préopératoire", "Autonomie"],
    "RAAC",
    "RAAC : information et préhabilitation, jeûne préopératoire court et boisson sucrée jusqu’à 2 h, pas de prémédication sédative systématique, chirurgie mini-invasive, épargne morphinique (analgésie multimodale, ALR), prévention des NVPO, normothermie, réalimentation et lever précoces, ablation rapide des sondes et drains. Chirurgie ambulatoire : sortie le jour même (critères d’aptitude à la rue, accompagnant pour la nuit, appel du lendemain), ne pas conduire dans les 24 h.",
    HASR, saisie=multiple("+Boisson sucrée jusqu’à 2 h avant", "+Analgésie multimodale épargnant la morphine", "Alitement prolongé", "+Réalimentation précoce", "Sonde nasogastrique", "Jeûne strict depuis la veille minuit")))

# --- variantes 2026-12 ---
C(Carte("anst-w-decret", "136-03", "sante-publique", "Décret anesthésie", "single", 6,
    "Décret de 1994 : délai minimal entre consultation d’anesthésie et intervention programmée ?",
    ["Plusieurs jours"],
    ["Consultation", "Visite préanesthésique", "Programmé"],
    "Délai réglementaire",
    "Décret du 5 décembre 1994 : consultation d’anesthésie plusieurs jours avant une intervention programmée, visite préanesthésique la veille ou le jour même, surveillance continue, salle de surveillance post-interventionnelle.",
    DEC, saisie=unique("+Plusieurs jours", "Une heure", "Trois mois", "Délai libre")))
C(Carte("anst-w-cpa", "136-04", "prises-en-charge", "Consultation pré-anesthésique", "single", 6,
    "Consultation pré-anesthésique : score évaluant le risque lié au terrain ?",
    ["Score ASA"],
    ["Classe 1 à 5", "Comorbidités", "Risque"],
    "Classification",
    "Consultation pré-anesthésique : évaluation du risque (ASA, intubation difficile : Mallampati), traitements à poursuivre ou arrêter, examens orientés, information et consentement, choix de la technique.",
    SFAR, saisie=unique("+Score ASA", "Score de Glasgow", "Score CHA2DS2-VASc", "Score de Wells modifié")))
C(Carte("anst-w-ag", "136-06", "complications", "Anesthésie générale", "single", 6,
    "Anesthésie générale : complication respiratoire précoce à l’induction ?",
    ["Inhalation du contenu gastrique"],
    ["Mendelson", "Estomac plein", "Induction séquence rapide"],
    "Complication",
    "AG : hypnotique, morphinique ± curare ; complications : inhalation (syndrome de Mendelson), intubation difficile, hypotension, allergie (curares), hyperthermie maligne, NVPO, réveil retardé, dysfonction cognitive.",
    SFAR, saisie=unique("+Inhalation du contenu gastrique", "Pneumothorax spontané controlatéral", "Asthme d’effort", "Embolie gazeuse paradoxale cérébrale")))
C(Carte("anst-w-alr", "136-07", "complications", "Anesthésie locorégionale", "single", 6,
    "Rachianesthésie : complication tardive fréquente ?",
    ["Céphalées post-ponction"],
    ["Brèche dure-mérienne", "Orthostatiques", "Blood patch"],
    "Complication",
    "Rachianesthésie : hypotension, bradycardie, rétention urinaire, céphalées post-ponction durale (orthostatiques, blood patch si persistance) ; rares : hématome périmédullaire, méningite.",
    SFAR, saisie=unique("+Céphalées post-ponction", "Hyperthermie maligne", "Inhalation bronchique", "Bronchospasme")))
C(Carte("anst-w-obst", "136-11", "complications", "Analgésie obstétricale", "single", 6,
    "Analgésie péridurale obstétricale : effet indésirable fréquent ?",
    ["Hypotension artérielle"],
    ["Bloc sympathique", "Rythme fœtal", "Remplissage"],
    "Effet hémodynamique",
    "Péridurale obstétricale : hypotension (bloc sympathique), prurit (morphiniques), fièvre, rétention urinaire, céphalées post-brèche, anesthésie insuffisante ; rarement toxicité des anesthésiques locaux.",
    SFAR, saisie=unique("+Hypotension artérielle", "Bradypnée sévère", "Hyperglycémie", "Paralysie définitive")))
C(Carte("anst-w-types", "136-05", "prises-en-charge", "Types d’anesthésie", "single", 6,
    "Bloc du plexus brachial : type d’anesthésie ?",
    ["Locorégionale périphérique"],
    ["Nerf", "Membre supérieur", "Échoguidage"],
    "Classification",
    "Types : anesthésie générale, locorégionale centrale (rachianesthésie, péridurale), locorégionale périphérique (blocs nerveux, plexiques), locale (infiltration, topique), sédation.",
    SFAR, saisie=unique("+Locorégionale périphérique", "Locorégionale centrale", "Générale", "Infiltration locale")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("anst-q-cpa1", "136-04", "methodologie", "Examens orientés", "truefalse", 5,
    "Consultation d’anesthésie avant une opération : vrai ou faux ?",
    ["Examens selon l’évaluation"],
    ["Bilan", "Prescription"],
    "Principe",
    "La consultation pré-anesthésique évalue le risque (antécédents anesthésiques personnels et familiaux, classe ASA 1 à 5, intubation difficile), informe, prépare (gestion des traitements, jeûne) ; elle a lieu plusieurs jours avant une intervention programmée et ne prescrit les examens complémentaires que s’ils sont orientés.",
    SFAR, saisie=vrai_faux("V Les examens complémentaires sont orientés par la clinique | Un bilan biologique complet est requis pour chaque patient",
                           "V Elle précède de plusieurs jours une chirurgie programmée | Elle a lieu le matin de l’intervention programmée",
                           "F Les antécédents anesthésiques familiaux sont sans intérêt | Les antécédents anesthésiques familiaux sont à rechercher")))
C(Carte("anst-q-cpa2", "136-04", "scores", "Intubation difficile", "single", 5,
    "Consultation pré-anesthésique : score prédictif d’intubation difficile ?",
    ["Mallampati"],
    ["Oropharynx", "Bouche ouverte", "Luette"],
    "Voies aériennes",
    "Les critères d’intubation difficile (classe de Mallampati, ouverture de bouche, distance thyromentonnière, mobilité cervicale) sont recherchés à la consultation pré-anesthésique.",
    SFAR, saisie=unique("+Mallampati", "Score de Glasgow", "CHA2DS2-VASc", "Child-Pugh")))
C(Carte("anst-q-cpa3", "136-04", "seuils", "Délai CPA", "single", 4,
    "Chirurgie programmée : délai minimal entre consultation d’anesthésie et intervention ?",
    ["Plusieurs jours"],
    ["Réglementaire", "Anticipation", "Visite"],
    "Délai",
    "La consultation pré-anesthésique est réalisée plusieurs jours avant une intervention programmée ; une visite pré-anesthésique la complète dans les heures précédant l’acte.",
    DEC, saisie=unique("+Plusieurs jours", "Une heure avant", "Le lendemain de l’intervention", "Après la chirurgie")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("anst-j-ag1", "136-06", "complications", "AG : estomac plein", "single", 5,
    "Patient à estomac plein devant être endormi : technique d’induction ?",
    ["Séquence rapide avec Sellick discuté"],
    ["Inhalation", "Curare de courte latence"],
    "Prévention",
    "Estomac plein (urgence, occlusion, grossesse) : induction en séquence rapide (préoxygénation, hypnotique et curare d’action rapide, intubation sans ventilation au masque) pour limiter l’inhalation. Autres complications de l’AG : hypotension, anaphylaxie, NVPO, dysfonction cognitive du sujet âgé.",
    SFAR, saisie=unique("+Séquence rapide avec Sellick discuté", "Induction inhalée lente au masque", "Masque laryngé sans curare", "Sédation légère")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("anst-h-dec1", "136-03", "methodologie", "Décret anesthésie : visite", "truefalse", 5,
    "Décret anesthésie de 1994 : vrai ou faux ?",
    ["Visite préanesthésique dans les heures précédentes"],
    ["Consultation", "SSPI"],
    "Réglementation",
    "Décret du 5 décembre 1994 : consultation d’anesthésie plusieurs jours avant une intervention programmée, visite préanesthésique dans les heures précédentes, surveillance continue peropératoire, passage en salle de soins post-interventionnelle (SSPI).",
    DEC, saisie=vrai_faux("V La consultation précède de plusieurs jours un acte programmé | La consultation se fait le matin d’un acte programmé",
                          "V Le réveil se surveille en salle de soins post-interventionnelle | Le réveil se surveille en chambre d’hospitalisation",
                          "F La visite préanesthésique remplace la consultation | La visite préanesthésique s’ajoute à la consultation")))
C(Carte("anst-h-obs1", "136-11", "complications", "Péridurale : céphalée", "single", 5,
    "Céphalée posturale après péridurale obstétricale : cause ?",
    ["Brèche durale"],
    ["Blood patch", "Orthostatisme"],
    "Complication",
    "Péridurale obstétricale : technique de référence ; complications : hypotension, céphalée post-ponction durale (posturale, traitée par blood patch si persistante), prurit, rétention urinaire, rarement toxicité des anesthésiques locaux.",
    SFAR, saisie=unique("+Brèche durale", "Hématome sous-dural", "Pré-éclampsie", "Thrombophlébite cérébrale")))
C(Carte("anst-h-alr1", "136-07", "complications", "ALR : contre-indications", "multi", 5,
    "Contre-indications à une rachianesthésie ?",
    ["Troubles de l’hémostase", "Infection au point de ponction", "Refus du patient"],
    ["Anticoagulant", "Hématome"],
    "Sécurité",
    "Contre-indications : refus du patient, troubles de l’hémostase ou anticoagulation (hématome périmédullaire), infection au point de ponction, hypovolémie non corrigée. Complications : hypotension, céphalée post-ponction, rétention urinaire, toxicité systémique des anesthésiques locaux.",
    SFAR, saisie=multiple("+Troubles de l’hémostase", "+Infection au point de ponction", "+Refus du patient", "Âge supérieur à 75 ans", "Asthme stable")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("anst-r-al1", "136-09", "medicaments", "Anesthésiques locaux", "match", 5,
    "Associer anesthésique local et durée d’action",
    ["Associer"],
    ["Amino-amides", "Toxicité"],
    "Principaux",
    "Amino-amides : lidocaïne (courte durée), ropivacaïne et bupivacaïne (longue durée) ; toxicité systémique : signes neurologiques (goût métallique, convulsions) puis troubles du rythme ; traitement : émulsion lipidique IV.",
    SFAR, saisie=appariement(("Lidocaïne", "Courte durée"), ("Bupivacaïne", "Longue durée"), ("Surdosage", "Émulsion lipidique IV"))))
C(Carte("anst-r-al2", "136-09", "complications", "Toxicité des anesthésiques locaux", "order", 5,
    "Surdosage en anesthésique local : ordonner les signes",
    ["Ordonner"],
    ["Cœur", "Neurologique"],
    "Toxicité",
    "Signes neurologiques (paresthésies péribuccales, goût métallique, acouphènes), puis convulsions, puis troubles du rythme et arrêt cardiaque ; traitement : émulsion lipidique IV.",
    SFAR, saisie=ordre("Goût métallique", "Convulsions", "Troubles du rythme")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("anst-o-mor2", "136-02", "etiologies", "Causes de décès liés à l’anesthésie", "multiple", 4,
    "Décès imputables à l’anesthésie : causes principales ?",
    ["Défaut de surveillance postopératoire", "Hypoventilation par morphiniques", "Inhalation"],
    ["SSPI", "Respiratoire"],
    "Causes",
    "Principales causes (enquête SFAR-Inserm) : défaut de surveillance postopératoire fréquent, hypoventilation postopératoire par morphiniques, inhalation, difficultés d’intubation, anémie postopératoire ; d’où l’obligation de la salle de surveillance post-interventionnelle.",
    SFAR, saisie=multiple("+Défaut de surveillance postopératoire", "+Hypoventilation par morphiniques", "+Inhalation", "Hyperthermie maligne fréquente", "Allergie au paracétamol")))
C(Carte("anst-o-al1", "136-08", "mecanismes", "Anesthésiques locaux : mécanisme", "unique", 3,
    "Anesthésiques locaux : cible ?",
    ["Canaux sodiques voltage-dépendants"],
    ["Potentiel d’action", "Dépolarisation"],
    "Mécanisme",
    "Les anesthésiques locaux bloquent de façon réversible les canaux sodiques voltage-dépendants depuis la face intracellulaire, empêchant la dépolarisation et la propagation du potentiel d’action.",
    SFAR, saisie=unique("+Canaux sodiques voltage-dépendants", "Récepteurs opioïdes mu", "Récepteurs GABA-A", "Canaux calciques voltage-dépendants de type L")))
C(Carte("anst-o-al2", "136-08", "mecanismes", "Bloc différentiel", "order", 4,
    "Bloc différentiel : fibres bloquées de la première à la dernière ?",
    ["Sympathiques", "Sensitives", "Motrices"],
    ["Diamètre", "Myéline"],
    "Bloc différentiel",
    "Les petites fibres (sympathiques, nociceptives) sont bloquées avant les grosses fibres : les fibres sympathiques sont bloquées avant les fibres sensitives, elles-mêmes avant les fibres motrices (bloc différentiel).",
    SFAR, saisie=ordre("Sympathiques", "Sensitives", "Motrices")))
C(Carte("anst-o-rac1", "136-12", "prises-en-charge", "Réhabilitation améliorée après chirurgie", "multiple", 3,
    "RAAC : mesures ?",
    ["Chirurgie mini-invasive", "Prévention des NVPO", "Ablation rapide des sondes", "Alimentation précoce"],
    ["Ambulatoire", "Lever"],
    "RAAC",
    "RAAC : information du patient, pas de jeûne prolongé, pas de prémédication sédative systématique, chirurgie mini-invasive, analgésie multimodale épargnant la morphine, prévention des NVPO, ablation rapide des sondes et drains, alimentation et lever précoces. Chirurgie ambulatoire : sortie le jour même.",
    HASR, saisie=multiple("+Chirurgie mini-invasive", "+Prévention des NVPO", "+Ablation rapide des sondes", "+Alimentation précoce", "Jeûne de 48 heures", "Prémédication sédative d’emblée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("anst-l-typ1", "136-05", "prises-en-charge", "Types d’anesthésie", "match", 3,
    "Type d’anesthésie et exemple : appariez.",
    ["Appariement"],
    ["Bloc", "Bloc opératoire"],
    "Types",
    "Trois grands types : anesthésie générale (perte de conscience pharmacologique, analgésie ± curarisation), anesthésie locorégionale (périmédullaire : rachianesthésie, péridurale ; blocs nerveux périphériques), anesthésie locale. La sédation est un continuum entre anesthésie locale et générale.",
    SFAR, saisie=appariement(("Générale", "Perte de conscience pharmacologique"), ("Périmédullaire", "Rachianesthésie"), ("Tronculaire", "Blocs nerveux"), ("Locale", "Infiltration du site"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("anst-a-acc1", "136-10", "mecanismes", "Douleur obstétricale", "match", 3,
    "Phase du travail et origine de la douleur : appariez.",
    ["Appariement"],
    ["Péridurale", "Dermatomes"],
    "Mécanisme",
    "Première phase (dilatation) : douleur viscérale par distension du col et du segment inférieur, afférences sympathiques rejoignant la moelle en T10 à L1. Deuxième phase (expulsion) : distension du périnée, nerfs pudendaux S2-S4. Une péridurale doit couvrir T10 à S4 pour l’expulsion.",
    SFAR, saisie=appariement(("Dilatation", "T10 à L1"), ("Expulsion", "S2 à S4"), ("Péridurale complète", "T10 à S4"))))
C(Carte("anst-a-epi1", "136-01", "sante-publique", "Actes d’anesthésie", "multiple", 3,
    "Actes d’anesthésie les plus fréquents ?",
    ["Endoscopies digestives", "Chirurgie de la cataracte", "Analgésie péridurale obstétricale"],
    ["SFAR", "Volume"],
    "Épidémiologie",
    "Les interventions les plus fréquentes sous anesthésie : endoscopies digestives, chirurgie de la cataracte, chirurgie orthopédique, analgésie péridurale obstétricale. L’enquête SFAR-Inserm 1996 recensait environ 8 millions d’actes, plus de 11 millions en 2010.",
    SFAR, saisie=multiple("+Endoscopies digestives", "+Chirurgie de la cataracte", "+Analgésie péridurale obstétricale", "Transplantation cardiaque", "Neurochirurgie éveillée")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("anst-c-ag1", "136-06", "medicaments", "Composantes de l’anesthésie générale", "multiple", 3,
    "Anesthésie générale : composantes ?",
    ["Hypnose", "Analgésie", "Curarisation si besoin"],
    ["Sommeil", "Anesthésie"],
    "Principe",
    "Anesthésie générale = hypnose + analgésie ± curarisation, avec contrôle des voies aériennes (masque facial, masque laryngé ou intubation) et surveillance continue.",
    SFAR, saisie=multiple("+Hypnose", "+Analgésie", "+Curarisation si besoin", "Anesthésie locale", "Hypothermie volontaire")))
C(Carte("anst-c-ag3", "136-06", "prises-en-charge", "Contrôle des voies aériennes", "match", 3,
    "Situation et contrôle des voies aériennes : appariez.",
    ["Appariement"],
    ["Ventilation", "Anesthésie"],
    "Dispositifs",
    "Estomac plein : induction en séquence rapide avec intubation sans ventilation au masque. Chirurgie courte à jeun : masque laryngé possible. Intubation difficile prévue : plan préétabli (vidéolaryngoscope, fibroscopie).",
    SFAR, saisie=appariement(("Estomac plein", "Séquence rapide"), ("Chirurgie courte à jeun", "Masque laryngé"), ("Intubation difficile prévue", "Vidéolaryngoscope ou fibroscopie"))))
C(Carte("anst-c-ag4", "136-06", "prises-en-charge", "Induction en séquence rapide", "unique", 4,
    "Patient à estomac plein : particularité de l’induction ?",
    ["Pas de ventilation au masque"],
    ["Inhalation", "Urgence"],
    "Séquence rapide",
    "Induction en séquence rapide : hypnotique et curare d’action rapide, intubation sans ventilation au masque, pour limiter le risque d’inhalation.",
    SFAR, saisie=unique("+Pas de ventilation au masque", "Ventilation prolongée au masque", "Induction inhalatoire lente", "Masque laryngé préféré")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("anst-p-alr1", "136-07", "complications", "Complications de la rachianesthésie", "match", 3,
    "Complication et mécanisme ou traitement : appariez.",
    ["Appariement"],
    ["Anesthésie", "Complications"],
    "Complications",
    "Hypotension : bloc sympathique. Céphalée posturale : brèche dure-mérienne, traitée par blood patch si persistante. Convulsions et troubles du rythme : toxicité systémique des anesthésiques locaux (injection intravasculaire). Hématome périmédullaire : anticoagulant non arrêté.",
    SFAR, saisie=appariement(("Hypotension", "Bloc sympathique"), ("Céphalée posturale persistante", "Blood patch"), ("Convulsions après injection", "Toxicité des anesthésiques locaux"), ("Paraplégie sous anticoagulant", "Hématome périmédullaire"))))
C(Carte("anst-p-alr2", "136-07", "complications", "Toxicité des anesthésiques locaux", "multiple", 4,
    "Toxicité systémique des anesthésiques locaux : signes ?",
    ["Goût métallique", "Convulsions", "Troubles du rythme"],
    ["Bloc", "Toxicité"],
    "Sémiologie",
    "Signes neurologiques (paresthésies péribuccales, goût métallique, acouphènes, convulsions) puis cardiovasculaires (troubles du rythme, collapsus) ; traitement : émulsion lipidique.",
    SFAR, saisie=multiple("+Goût métallique", "+Convulsions", "+Troubles du rythme", "Hyperthermie maligne", "Urticaire géante")))
C(Carte("anst-p-obs1", "136-11", "prises-en-charge", "Anesthésie obstétricale", "truefalse", 3,
    "Analgésie et anesthésie obstétricales : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Accouchement", "Péridurale"],
    "Obstétrique",
    "La péridurale concerne environ 80 % des accouchements en France ; l’anesthésie générale de la femme enceinte expose à un risque d’intubation difficile et d’inhalation ; la céphalée post-brèche est traitée par blood patch si persistante.",
    SFAR, saisie=vrai_faux("V Péridurale dans ≈ 80 % des accouchements | Péridurale dans ≈ 20 % des accouchements", "V Intubation difficile plus fréquente | Intubation plus facile chez la parturiente", "V Inhalation plus à craindre | Inhalation moins à craindre")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("anst-x2-al1", "136-08", "mecanismes", "Anesthésiques locaux", "truefalse", 2,
    "Anesthésiques locaux : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Sodium"],
    "Mécanisme",
    "Les anesthésiques locaux bloquent les canaux sodiques voltage-dépendants, empêchant la dépolarisation et la propagation du potentiel d’action. Les petites fibres (douleur, température) sont bloquées avant les grosses fibres motrices : bloc différentiel. Efficacité réduite en tissu infecté (pH acide).",
    SFAR, saisie=vrai_faux("V Blocage des canaux sodiques | Blocage des canaux calciques", "V Petites fibres bloquées en premier | Grosses fibres bloquées en premier", "V Moins efficaces en tissu infecté | Plus efficaces en tissu infecté")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("anst-y2-amb1", "136-12", "prises-en-charge", "Chirurgie ambulatoire et RAAC", "truefalse", 2,
    "Chirurgie ambulatoire et réhabilitation améliorée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Chirurgie", "Sortie"],
    "Parcours",
    "RAAC : information, jeûne court (liquides clairs jusqu’à 2 h), pas de prémédication sédative systématique, analgésie multimodale épargnant les morphiniques, alimentation et mobilisation précoces. Ambulatoire : sortie le jour même sur critères d’aptitude à la rue, accompagnant pour la nuit, ne pas conduire dans les 24 h, appel du lendemain.",
    SFAR, saisie=vrai_faux("V Liquides clairs jusqu’à 2 h | Jeûne strict de 24 h", "V Pas de conduite dans les 24 h | Conduite autorisée à la sortie", "V Accompagnant pour la nuit | Retour à domicile non accompagné")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("anst-z2-cag1", "136-06", "complications", "Complications de l’anesthésie générale", "match", 2,
    "Associer chaque complication anesthésique à sa description.",
    ["Appariement"],
    ["Anesthésie", "Bloc"],
    "Complications",
    "Complications : inhalation du contenu gastrique (syndrome de Mendelson), hypotension, anaphylaxie (curares), hyperthermie maligne (halogénés, succinylcholine), réveil retardé, nausées-vomissements postopératoires, dysfonction cognitive postopératoire chez le sujet âgé.",
    SFAR, saisie=appariement(("Syndrome de Mendelson", "Inhalation de liquide gastrique"), ("Hyperthermie maligne", "Halogénés chez un sujet prédisposé"), ("Dysfonction cognitive postopératoire", "Sujet âgé"), ("Anaphylaxie peropératoire", "Curares"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("anst-a3-bpp1", "136-07", "prises-en-charge", "Blocs périphériques : indications", "multiple", 2,
    "Blocs nerveux périphériques : intérêts ?",
    ["Chirurgie des membres", "Analgésie postopératoire", "Épargne morphinique"],
    ["Locorégionale", "Nerf"],
    "Intérêts",
    "Rachianesthésie : hypotension, céphalée par brèche dure-mérienne, rétention urinaire, rachianesthésie haute ; contre-indications : troubles de l’hémostase, infection locale. Blocs périphériques : chirurgie des membres, analgésie postopératoire, épargne morphinique ; risques : toxicité systémique, lésion nerveuse.",
    SFAR, saisie=multiple("+Chirurgie des membres", "+Analgésie postopératoire", "+Épargne morphinique", "Chirurgie cardiaque à cœur ouvert", "Craniotomie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("anst-b3-obs1", "136-11", "prises-en-charge", "Anesthésie générale de la femme enceinte : risques", "multiple", 2,
    "Anesthésie générale de la femme enceinte : risques spécifiques ?",
    ["Intubation difficile", "Inhalation du contenu gastrique"],
    ["Grossesse", "Anesthésie"],
    "Risques",
    "Analgésie péridurale obstétricale : technique de référence ; hypotension, rétention urinaire, céphalée post-brèche (blood patch si persistante), rarement toxicité des anesthésiques locaux ; hémostase selon contexte. L’anesthésie générale de la femme enceinte expose à un risque d’intubation difficile et d’inhalation (estomac plein), d’où la préférence pour l’anesthésie locorégionale.",
    SFAR, saisie=multiple("+Intubation difficile", "+Inhalation du contenu gastrique", "Hyperthermie maligne fréquente", "Allergie au latex fréquente")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("anst-c3-sspi1", "136-03", "prises-en-charge", "Décret anesthésie : SSPI", "multiple", 2,
    "Décret anesthésie de 1994 : exigences pour le réveil ?",
    ["Personnel dédié en SSPI", "Matériel adapté", "Surveillance continue"],
    ["Anesthésie", "Réveil"],
    "Réveil",
    "Décret du 5 décembre 1994 : consultation pré-anesthésique plusieurs jours avant (48 h minimum pour un acte programmé), visite pré-anesthésique, surveillance continue per-opératoire par un médecin anesthésiste-réanimateur, matériel adaptés et vérification du matériel, surveillance post-interventionnelle en SSPI avec personnel dédié.",
    DEC, saisie=multiple("+Personnel dédié en SSPI", "+Matériel adapté", "+Surveillance continue", "Réveil dans la chambre du patient", "Sortie directe au domicile")))
C(Carte("anst-c3-jeu1", "136-04", "seuils", "Jeûne préopératoire", "unique", 2,
    "Chirurgie programmée : jeûne pour les liquides clairs ?",
    ["2 heures"],
    ["Anesthésie", "Jeûne"],
    "Liquides",
    "Consultation pré-anesthésique : évalue le risque (classe ASA 1 à 5, Mallampati, distance thyro-mentonnière), informe, choisit la technique d’anesthésie, prescrit les examens selon l’évaluation et donne les consignes de jeûne (6 h solides, 2 h liquides clairs) ; une visite pré-anesthésique la complète dans les heures précédant l’acte.",
    SFAR, saisie=unique("+2 heures", "6 heures", "12 heures", "30 minutes")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("anst-d3-mort1", "136-02", "sante-publique", "Mortalité anesthésique", "unique", 2,
    "Décès imputables à l’anesthésie : principal facteur ?",
    ["Défaut de surveillance postopératoire"],
    ["Anesthésie", "Épidémiologie"],
    "Facteur",
    "Enquête SFAR-Inserm : mortalité totalement imputable à l’anesthésie ≈ 1/145 000 (≈ 1/100 000 en incluant les décès partiellement imputables), soit une division par 10 depuis les années 1980 ; principales causes : complications respiratoires, défaut de surveillance postopératoire, hypovolémie, terrain ; d’où l’obligation de la salle de surveillance post-interventionnelle.",
    SFAR, saisie=unique("+Défaut de surveillance postopératoire", "Allergie au latex", "Erreur de groupe sanguin transfusionnel au bloc", "Hyperthermie maligne")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("anst-e3-al1", "136-09", "medicaments", "Anesthésiques locaux : toxicité", "order", 2,
    "Toxicité systémique des anesthésiques locaux : signes dans l’ordre ?",
    ["Ordre"],
    ["Anesthésie", "Toxicité"],
    "Ordre",
    "Toxicité systémique des anesthésiques locaux (lidocaïne, ropivacaïne, bupivacaïne) : signes neurologiques précoces (goût métallique, paresthésies péribuccales, acouphènes, vertiges), puis convulsions, puis troubles cardiaques (troubles du rythme et de conduction, collapsus, arrêt) ; traitement : arrêt de l’injection, oxygène, benzodiazépine, émulsion lipidique IV.",
    SFAR, saisie=ordre("Goût métallique", "Acouphènes et vertiges", "Convulsions", "Troubles du rythme")))
C(Carte("anst-e3-act1", "136-01", "sante-publique", "Anesthésie : activité", "truefalse", 2,
    "Activité d’anesthésie en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anesthésie", "Épidémiologie"],
    "Activité",
    "Environ 11 millions d’actes d’anesthésie par an en France ; interventions les plus fréquentes : endoscopies digestives, chirurgie de la cataracte, chirurgie orthopédique, accouchements (analgésie péridurale), chirurgie digestive ; près de la moitié en ambulatoire ; consultation préanesthésique obligatoire (hors urgence) au moins 48 h avant.",
    SFAR, saisie=vrai_faux("V Environ 11 millions d’actes par an | Environ 1 million d’actes par an", "V Endoscopies digestives parmi les plus fréquentes | Greffes cardiaques parmi les plus fréquentes", "F Consultation préanesthésique facultative | Consultation préanesthésique obligatoire hors urgence")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("anst-g3-al1", "136-07", "complications", "Anesthésiques locaux : toxicité", "multiple", 3,
    "Toxicité systémique des anesthésiques locaux : prise en charge ?",
    ["Émulsion lipidique IV", "Benzodiazépine si convulsions", "Arrêt de l’injection"],
    ["Anesthésie", "Toxicité"],
    "Traitement",
    "Toxicité systémique des anesthésiques locaux (injection intravasculaire, surdosage) : prodromes (goût métallique, paresthésies péribuccales, acouphènes), convulsions, troubles du rythme, arrêt cardiaque ; traitement : arrêt de l’injection, oxygène, benzodiazépines si convulsions, émulsion lipidique IV (Intralipide), RCP prolongée.",
    SFAR, saisie=multiple("+Émulsion lipidique IV", "+Benzodiazépine si convulsions", "+Arrêt de l’injection", "Adrénaline sous-cutanée", "Réinjection d’anesthésique local")))
C(Carte("anst-g3-ob1", "136-11", "complications", "Péridurale : céphalée post-brèche", "unique", 3,
    "Céphalée post-brèche durale résistante : traitement de référence ?",
    ["Blood patch épidural"],
    ["Péridurale", "Céphalée"],
    "Traitement",
    "Céphalée post-ponction durale : céphalée posturale (aggravée en position debout, soulagée en décubitus), dans les 5 jours ; traitement : antalgiques, hydratation, caféine ; si persistante et invalidante : blood patch épidural (injection de sang autologue).",
    DEC, saisie=unique("+Blood patch épidural", "Corticothérapie générale", "Repos strict au lit 15 jours", "Nouvelle péridurale analgésique")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("anst-h3-ag1", "136-06", "prises-en-charge", "Anesthésie générale : composantes", "multiple", 2,
    "Anesthésie générale : quels effets associe-t-elle ?",
    ["Hypnose", "Analgésie", "Curarisation éventuelle"],
    ["Anesthésie", "Bloc"],
    "Composantes",
    "Anesthésie générale = hypnose (propofol) + analgésie (morphinique) ± curarisation, avec contrôle des voies aériennes et surveillance continue ; jeûne préopératoire pour limiter le risque d’inhalation ; intubation difficile : plan préétabli ; complications : inhalation, réveil retardé, nausées-vomissements, dysfonction cognitive postopératoire chez le sujet âgé.",
    SFAR, saisie=multiple("+Hypnose", "+Analgésie", "+Curarisation éventuelle", "Anesthésie locale avant chaque geste", "Hyperventilation volontaire")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("anst-k3-mort1", "136-02", "seuils", "Mortalité anesthésique", "truefalse", 2,
    "Mortalité liée à l’anesthésie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anesthésie", "Risque"],
    "Mortalité",
    "Enquête SFAR-Inserm : mortalité totalement imputable à l’anesthésie ≈ 1/145 000 anesthésies, ≈ 1/13 000 en incluant les décès partiellement imputables, soit une division par 10 depuis les années 1980 ; principales causes : complications respiratoires (inhalation, hypoxie) et cardiovasculaires, souvent en postopératoire immédiat, d’où l’obligation de la salle de surveillance post-interventionnelle.",
    SFAR, saisie=vrai_faux("V Environ 1/145 000 totalement imputable | Environ 1/1 000 totalement imputable", "V Division par 10 depuis les années 1980 | Hausse depuis les années 1980", "F Causes surtout allergiques | Causes surtout respiratoires et cardiovasculaires")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("anst-l3-obs1", "136-11", "complications", "Analgésie obstétricale : complications", "truefalse", 2,
    "Anesthésie obstétricale et complications : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Péridurale", "Accouchement"],
    "Complications",
    "L’anesthésie générale de la femme enceinte expose à un risque d’intubation difficile et d’inhalation, d’où la préférence pour l’anesthésie locorégionale ; complications de la péridurale : hypotension, prurit (morphiniques), rétention urinaire, céphalée post-brèche (aggravée en position debout, traitée par blood patch : injection de sang autologue, si persistante), rarement toxicité des anesthésiques locaux, hématome périmédullaire (hémostase selon contexte).",
    SFAR, saisie=vrai_faux("V Céphalée post-brèche aggravée debout | Céphalée post-brèche aggravée couchée", "V Blood patch : sang autologue | Blood patch : sérum physiologique", "F Anesthésie générale préférée chez la femme enceinte | Anesthésie locorégionale préférée chez la femme enceinte")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("anst-m3-alr1", "136-07", "complications", "Anesthésie locorégionale : complications", "match", 2,
    "Associer chaque complication d’anesthésie locale ou locorégionale à son trait",
    ["Appariement"],
    ["Anesthésie", "Bloc"],
    "Complications",
    "Complications : toxicité systémique des anesthésiques locaux (paresthésies péribuccales, goût métallique, convulsions, troubles du rythme : émulsion lipidique) ; rachianesthésie : hypotension (contre-indiquée si hypovolémie non corrigée), rachianesthésie haute, céphalée par brèche dure-mérienne (céphalée post-ponction durale traitée par blood patch si persistante), rétention urinaire ; blocs périphériques : lésion nerveuse, ponction vasculaire.",
    SFAR, saisie=appariement(("Paresthésies péribuccales", "Toxicité systémique"), ("Céphalée posturale", "Brèche dure-mérienne"), ("Bloc périphérique", "Lésion nerveuse"), ("Hypovolémie non corrigée", "Contre-indication de rachianesthésie"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("anst-n3-ag1", "136-06", "complications", "Anesthésie générale : complications", "match", 2,
    "Associer chaque complication d’anesthésie générale à son terrain ou moment",
    ["Appariement"],
    ["Anesthésie", "Bloc"],
    "Complications",
    "Anesthésie générale : hypnotique (propofol), morphinique, curare selon besoin, avec contrôle des voies aériennes et surveillance continue ; jeûne préopératoire pour limiter le risque d’inhalation ; complications : intubation difficile (plan préétabli), inhalation, anaphylaxie (curares), nausées-vomissements postopératoires (femme, non-fumeur, morphiniques), réveil retardé, dysfonction cognitive postopératoire chez le sujet âgé, hyperthermie maligne.",
    SFAR, saisie=appariement(("Patient non à jeun", "Inhalation"), ("Curare à l’induction", "Anaphylaxie"), ("Sujet âgé, jours suivants", "Dysfonction cognitive"), ("Femme non fumeuse sous morphiniques", "Nausées-vomissements"))))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("anst-ov1-hm", "136-06", "complications", "Crise peropératoire après halogénés", "unique", 3,
    "Au bloc, après halogénés : hypercapnie, rigidité, tachycardie puis hyperthermie : diagnostic ?",
    ["Hyperthermie maligne"],
    ["Dantrolène", "Succinylcholine"],
    "Pharmacogénétique",
    "Hyperthermie maligne : complication pharmacogénétique rare (mutation RYR1) déclenchée par les halogénés et la succinylcholine : hypercapnie inexpliquée (premier signe), tachycardie, rigidité musculaire, rhabdomyolyse, hyperkaliémie, hyperthermie tardive ; arrêt des halogénés et dantrolène IV ; enquête familiale (tests de contracture).",
    SFAR, saisie=unique("+Hyperthermie maligne", "Choc anaphylactique", "Sepsis", "Syndrome malin des neuroleptiques")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-136-01", "136-03", "sante-publique", "Anesthésie", "unique", 5,
    "Visite préanesthésique : quand a-t-elle lieu ?",
    ["Dans les heures avant l’acte"],
    ["Obligatoire", "Distincte de la consultation"],
    "Santé publique",
    "Elle vérifie l’état du patient et le jeûne juste avant l’intervention.",
    ("Décret n° 94-1050 du 5 décembre 1994 relatif à la sécurité anesthésique (articles D. 6124-91 à 103 CSP)", "https://www.legifrance.gouv.fr"), saisie=unique("+Dans les heures avant l’acte", "Un mois avant", "Après le réveil", "À la prise de rendez-vous")))
C(Carte("v70-136-02", "136-05", "mecanismes", "Anesthésie périmédullaire", "unique", 4,
    "Rachianesthésie : dans quel espace injecte-t-on ?",
    ["Sous-arachnoïdien"],
    ["Liquide cérébrospinal", "Sous L2"],
    "Mécanisme",
    "La péridurale reste hors de la dure-mère, avec un cathéter possible.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Sous-arachnoïdien", "Péridural", "Sous-cutané", "Intramusculaire")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-136-03", "136-03", "methodologie", "Anesthésie", "unique", 7,
    "Patient intubé au bloc : quel gaz expiré faut-il surveiller ?",
    ["Dioxyde de carbone"],
    ["Capnographe", "Décret de 1994"],
    "Méthode",
    "Son absence brutale signe une extubation ou un arrêt.",
    ("Décret n° 94-1050 du 5 décembre 1994 relatif à la sécurité anesthésique (articles D. 6124-91 à 103 CSP)", "https://www.legifrance.gouv.fr"), saisie=unique("+Dioxyde de carbone", "Monoxyde de carbone", "Azote", "Hydrogène")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-136-04", "136-03", "sante-publique", "Anesthésie", "unique", 7,
    "Salle de réveil : combien de patients au plus par infirmier ?",
    ["3"],
    ["Patients extubés", "Un seul si deux postes occupés"],
    "Nombre",
    "Décret du 5 décembre 1994.",
    ("Décret n° 94-1050 du 5 décembre 1994 relatif à la sécurité anesthésique (articles D. 6124-91 à 103 CSP)", "https://www.legifrance.gouv.fr"), saisie=unique("+3", "1", "6", "10")))
C(Carte("v70-136-05", "136-04", "medicaments", "Anesthésie", "unique", 7,
    "Anesthésie générale : quel traitement ne pas prendre le matin de l’opération ?",
    ["Metformine"],
    ["Reprise au moins 48 h après", "Acidose lactique"],
    "Repère",
    "Arrêt au moment de l’intervention, reprise après 48 h si la fonction rénale est stable. Bêtabloquant : toujours poursuivi.",
    ("SFAR · Prise en charge du patient diabétique, fiches 2025 ; RCP de la metformine", "https://sfar.org/wp-content/uploads/2025/10/Fiches-simplifiees-PEC-diabetique-01102025.pdf"), saisie=unique("+Metformine", "Bêtabloquant", "Lévothyroxine", "Antiépileptique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-136-06", "136-05", "medicaments", "Anesthésie", "unique", 7,
    "Péridurale : quel espace reçoit l’anesthésique ?",
    ["Entre dure-mère et ligament jaune"],
    ["Cathéter possible", "Perte de résistance"],
    "Traitement",
    "Effet en 15 à 20 minutes.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Entre dure-mère et ligament jaune", "Sous-arachnoïdien", "Intramédullaire", "Interépineux")))
C(Carte("v70-136-07", "136-05", "complications", "Anesthésie", "unique", 7,
    "Céphalée posturale après une rachianesthésie : quelle cause ?",
    ["Fuite de LCS"],
    ["Soulagée allongé", "Blood-patch"],
    "Complication",
    "Brèche durale.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Fuite de LCS", "Méningite toujours", "Migraine", "Thrombose artérielle")))
C(Carte("v70-136-08", "136-09", "medicaments", "Anesthésiques locaux", "unique", 7,
    "Adrénaline ajoutée à la lidocaïne : quel intérêt ?",
    ["Prolonger l’effet"],
    ["Vasoconstriction", "Saignement moindre"],
    "Traitement",
    "Éviter en territoire terminal selon dose.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Prolonger l’effet", "Accélérer l’élimination", "Éviter l’allergie", "Réduire la fréquence cardiaque")))
C(Carte("v70-136-09", "136-09", "complications", "Anesthésiques locaux", "unique", 7,
    "Injection de bupivacaïne puis convulsions : quel antidote ?",
    ["Émulsion lipidique 20 %"],
    ["Toxicité systémique", "Arrêt prolongé"],
    "Complication",
    "Réanimation prolongée.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Émulsion lipidique 20 %", "Atropine", "Naloxone", "Calcium")))
C(Carte("v70-136-10", "136-12", "sante-publique", "Chirurgie ambulatoire", "unique", 7,
    "Avant une anesthésie : jeûne minimal pour les aliments solides ?",
    ["6 heures"],
    ["Liquides clairs : 2 heures", "Inhalation"],
    "Délai",
    "Repas gras : 8 heures.",
    ("HAS · Programmes de réhabilitation rapide en chirurgie (RAAC), 2016", "https://www.has-sante.fr"), saisie=unique("+6 heures", "1 heure", "24 heures", "48 heures")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-136-11", "136-10", "prises-en-charge", "Analgésie obstétricale", "unique", 7,
    "Péridurale de travail : à quel moment peut-on la poser ?",
    ["Dès la demande de la patiente"],
    ["Plaquettes vérifiées", "Pas de seuil de dilatation"],
    "Prise en charge",
    "Contre-indication : trouble de l’hémostase.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Dès la demande de la patiente", "À 8 cm seulement", "Avant tout travail", "Après la délivrance")))
C(Carte("v71-136-01", "136-06", "medicaments", "Succinylcholine et potassium", "unique", 7,
    "Induction en séquence rapide : quel curare éviter en cas d’hyperkaliémie ?",
    ["Succinylcholine"],
    ["Curare dépolarisant", "Brûlé après 24 h"],
    "Contre-indication",
    "Elle élève la kaliémie de 0,5 mmol/L, bien plus chez le brûlé, le paraplégique ou le myopathe. Utiliser le rocuronium.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Succinylcholine", "Rocuronium", "Cisatracurium", "Atracurium")))
C(Carte("v71-136-02", "136-06", "medicaments", "Sugammadex", "unique", 7,
    "Fin d’anesthésie : quel médicament capte le rocuronium et lève la curarisation ?",
    ["Sugammadex"],
    ["Curamètre", "Action en 2 à 3 minutes"],
    "Antagoniste",
    "Il encapsule rocuronium et vécuronium. La néostigmine, avec atropine, antagonise les autres curares non dépolarisants. Contraception orale moins sûre 7 jours.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Sugammadex", "Flumazénil", "Naloxone", "Atropine")))
C(Carte("v71-136-03", "136-05", "medicaments", "Patch de sang", "unique", 6,
    "Que colmate un blood-patch épidural ?",
    ["Fuite de LCS"],
    ["Céphalée debout", "Injection de sang du patient"],
    "Cible",
    "Le sang coagule sur la brèche de la dure-mère.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Fuite de LCS", "Abcès vertébral", "Hernie discale", "Varice épidurale")))
C(Carte("v71-136-04", "136-05", "mecanismes", "Autour de la moelle", "unique", 5,
    "Quel espace contient le liquide cérébrospinal ?",
    ["Sous-arachnoïdien"],
    ["Sous la dure-mère", "Lieu de la ponction lombaire"],
    "Espace",
    "La rachianesthésie s’y injecte, la péridurale reste en dehors.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Sous-arachnoïdien", "Sous-dural", "Épidural", "Intradiscal")))
C(Carte("v71-136-05", "136-07", "complications", "Assise elle a mal, couchée non", "unique", 2,
    "Péridurale avec brèche de la dure-mère : quelle suite redouter ?",
    ["Céphalées post-ponction"],
    ["Soulagées en décubitus", "Blood patch si durable"],
    "Suite",
    "Le blood patch ferme la brèche.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Céphalées post-ponction", "Hypertension maligne", "Lombalgie chronique invalidante", "Rétention fécale")))
C(Carte("v71-136-06", "136-04", "scores", "De I à VI", "unique", 1,
    "Évaluer l’état de santé d’un opéré avant une anesthésie : quel score ?",
    ["Score ASA"],
    ["Classes I à VI", "Mortalité périopératoire"],
    "Score",
    "La classe III désigne une maladie sévère non menaçante à court terme.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Score ASA", "Score de Glasgow", "Score APACHE", "Score de Norton")))
C(Carte("v71-136-07", "136-04", "scores", "Ouvrez la bouche", "unique", 1,
    "Luette et piliers cachés bouche ouverte : quelle classification l’anesthésiste note-t-il ?",
    ["Mallampati"],
    ["Stades I à IV", "Intubation difficile probable"],
    "Classification",
    "Un stade III ou IV annonce une intubation délicate.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Mallampati", "Friedman", "Killip", "Forrest")))
C(Carte("v71-136-08", "136-04", "seuils", "Pas la veille au soir", "unique", 1,
    "Quel délai légal sépare la consultation d’anesthésie d’une opération prévue ?",
    ["Plusieurs jours"],
    ["Hors urgence", "Visite préanesthésique en plus"],
    "Délai",
    "Une visite a lieu en plus dans les heures qui précèdent.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Plusieurs jours", "Une heure", "Une demi-journée", "Six mois au minimum")))
C(Carte("v71-136-09", "136-04", "medicaments", "À sauter ce matin-là", "unique", 2,
    "Comprimés d’un diabétique de type 2 le jour d’une anesthésie : lequel suspendre ?",
    ["Metformine"],
    ["Acidose lactique", "Reprise après 48 heures si le rein va bien"],
    "Traitement",
    "Elle est reprise après contrôle de la fonction rénale.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Metformine", "Bisoprolol", "Lévothyroxine", "Atorvastatine")))
C(Carte("v71-136-10", "136-04", "seuils", "Un café avant le bloc ?", "unique", 1,
    "Eau ou café noir avant une anesthésie programmée : jusqu’à quand ?",
    ["2 heures"],
    ["Six heures pour les solides", "Risque d’inhalation"],
    "Délai",
    "Les solides demandent six heures de jeûne.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+2 heures", "12 heures", "24 heures", "15 minutes")))
C(Carte("v71-136-11", "136-06", "complications", "Pourquoi on reste à jeun", "unique", 1,
    "Jeûne préopératoire : quelle complication de l’induction cherche-t-on à éviter ?",
    ["Inhalation du contenu gastrique"],
    ["Réflexes laryngés abolis", "Syndrome de Mendelson"],
    "Complication",
    "L’acidité gastrique brûle les bronches.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Inhalation du contenu gastrique", "Réveil peropératoire", "Hyperthermie maligne", "Embolie graisseuse")))
C(Carte("v71-136-12", "136-06", "prises-en-charge", "Vite endormi, vite intubé", "unique", 2,
    "Occlusion intestinale à opérer : quelle technique pour endormir le patient ?",
    ["Séquence rapide avec Sellick discuté"],
    ["Hypnotique et curare enchaînés", "Aspiration prête"],
    "Technique",
    "On ne ventile pas entre l’hypnotique et le tube.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Séquence rapide avec Sellick discuté", "Induction au masque facial", "Sédation consciente", "Bloc axillaire seul")))
C(Carte("v71-136-13", "136-06", "prises-en-charge", "Le ballon reste au repos", "unique", 2,
    "Séquence rapide : que supprime-t-on entre l’hypnotique et le tube ?",
    ["Ventilation au masque"],
    ["Insufflation de l’estomac redoutée", "Préoxygénation soignée"],
    "Étape supprimée",
    "L’air insufflé distendrait l’estomac.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Ventilation au masque", "Préoxygénation", "Monitorage", "Curarisation")))
C(Carte("v71-136-14", "136-06", "maladies", "Il cuit de l’intérieur", "unique", 3,
    "Mutation du récepteur de la ryanodine et gaz halogéné : quelle crise ?",
    ["Hyperthermie maligne"],
    ["Dantrolène", "CO2 expiré qui s’envole"],
    "Crise",
    "Le dantrolène se donne sans délai.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Hyperthermie maligne", "Syndrome malin", "Choc anaphylactique", "Crise thyréotoxique")))
C(Carte("v71-136-15", "136-06", "medicaments", "Un curare à oublier", "unique", 3,
    "Brûlé de quinze jours, potassium à 5,9 : quel curare d’intubation proscrire ?",
    ["Succinylcholine"],
    ["Seul dépolarisant", "Fasciculations"],
    "Curare",
    "Il libère du potassium par les récepteurs musculaires.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Succinylcholine", "Rocuronium", "Cisatracurium", "Atracurium")))
C(Carte("v71-136-16", "136-06", "medicaments", "Le muscle libéré en trois minutes", "unique", 2,
    "Quel produit encapsule le rocuronium au réveil ?",
    ["Sugammadex"],
    ["Molécule en anneau", "Train de quatre à contrôler"],
    "Produit",
    "On vérifie la récupération sur le train de quatre.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Sugammadex", "Néostigmine", "Flumazénil", "Naloxone")))
C(Carte("v71-136-17", "136-09", "mecanismes", "Plus longtemps endormi, moins de sang", "unique", 1,
    "Pourquoi associer un vasoconstricteur à un anesthésique local ?",
    ["Prolonger l’effet"],
    ["Résorption ralentie", "Champ moins sanglant"],
    "Intérêt",
    "La résorption plus lente limite aussi la toxicité.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Prolonger l’effet", "Accélérer l’élimination", "Éviter l’allergie", "Réduire l’acidité")))
C(Carte("v71-136-18", "136-03", "signes", "La courbe carrée", "unique", 6,
    "Anesthésie générale : quel gaz mesure le capnographe ?",
    ["Le dioxyde de carbone"],
    ["Tube trachéal bien placé", "Fin d’expiration"],
    "Gaz",
    "Une chute brutale évoque débranchement, embolie ou arrêt cardiaque.",
    ("Décret n° 94-1050 du 5 décembre 1994 relatif à la sécurité anesthésique (articles D. 6124-91 à 103 CSP)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le dioxyde de carbone", "Le protoxyde d’azote", "L’oxygène", "Le sévoflurane")))
C(Carte("v71-136-19", "136-03", "seuils", "Un regard pour trois", "unique", 6,
    "SSPI pleine : quel nombre de lits un infirmier peut-il surveiller ?",
    ["3"],
    ["Recommandation SFAR", "Réveil"],
    "Effectif",
    "Un médecin anesthésiste doit pouvoir intervenir sans délai.",
    ("Décret n° 94-1050 du 5 décembre 1994 relatif à la sécurité anesthésique (articles D. 6124-91 à 103 CSP)", "https://www.legifrance.gouv.fr"), saisie=unique("+3", "1", "6", "10")))
C(Carte("v71-136-20", "136-11", "complications", "Un bloc et des vaisseaux ouverts", "unique", 6,
    "Rachianesthésie pour césarienne : quel effet hémodynamique précoce ?",
    ["Hypotension artérielle"],
    ["Bloc sympathique", "Phényléphrine prête"],
    "Effet",
    "Le décubitus latéral gauche et le remplissage aident.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Hypotension artérielle", "Hypertension artérielle", "Embolie pulmonaire", "Fibrillation auriculaire")))
C(Carte("v71-136-21", "136-05", "mecanismes", "Une résistance qui cède", "unique", 7,
    "Aiguille de Tuohy, perte de résistance : où se trouve sa pointe ?",
    ["Entre dure-mère et ligament jaune"],
    ["Cathéter possible", "Avant l’effraction méningée"],
    "Position",
    "Plus loin, elle perforerait la dure-mère.",
    ("SFAR · Collège national des enseignants d’anesthésie-réanimation, item 136", "https://sfar.org"), saisie=unique("+Entre dure-mère et ligament jaune", "Entre pie-mère et moelle", "Entre peau et aponévrose", "Entre deux corps vertébraux")))
C(Carte("v71-136-22", "136-12", "prises-en-charge", "Un bloc à 14 h", "unique", 6,
    "Dernier repas léger avant l’induction : quel délai respecter ?",
    ["6 heures"],
    ["Tartine et café au lait", "Risque d’inhalation"],
    "Délai",
    "Les liquides clairs sont permis plus longtemps.",
    ("HAS · Programmes de réhabilitation rapide en chirurgie (RAAC), 2016", "https://www.has-sante.fr"), saisie=unique("+6 heures", "2 heures", "4 heures", "24 heures")))
