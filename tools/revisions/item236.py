"""Item 236 · Troubles de la conduction intracardiaque."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr")
ESC = ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364")

LOT = Lot(items=[236], theme={236: "cardio"}, icone={236: "heart"}, etiquette={236: "Troubles de conduction"})
C = LOT.cartes.append

C(Carte("bav-physio", "236-01", "mecanismes", "Physiopathologie des troubles conductifs", "match", 2,
    "Associe chaque trouble à son siège sur le tissu de conduction.",
    ["Dysfonction sinusale : nœud sinusal ; BAV : nœud AV ou His-Purkinje ; bloc de branche : branche du faisceau de His"],
    ["Nodal ou infranodal", "Échappement"],
    "Physiopathologie",
    "Dysfonction sinusale : défaut d’automatisme du nœud sinusal ou de conduction sino-atriale (bradycardie, pauses, bloc sino-atrial). Bloc auriculoventriculaire : ralentissement ou interruption de la conduction entre oreillettes et ventricules, au niveau du nœud AV (nodal, souvent bénin, échappement à QRS fins et fréquence correcte) ou du tronc du faisceau de His et des branches (infranodal, grave, échappement lent à QRS larges, instable). Bloc de branche : retard de conduction dans une branche, QRS élargis.",
    CNEC, saisie=appariement(("Dysfonction sinusale", "Nœud sinusal"), ("BAV nodal", "Nœud auriculoventriculaire"), ("BAV infranodal", "Faisceau de His et ses branches"), ("Bloc de branche gauche", "Branche gauche du faisceau de His"))))
C(Carte("bav-ecg", "236-02", "signes", "Diagnostic ECG des troubles conductifs", "match", 1,
    "Associe chaque ECG au trouble de conduction.",
    ["BAV1 : PR > 200 ms ; Mobitz I : allongement progressif ; Mobitz II : P bloquée brutale ; BAV3 : dissociation"],
    ["PR", "QRS ≥ 120 ms"],
    "ECG",
    "BAV du 1er degré : PR > 200 ms, toutes les P conduites. BAV du 2e degré Mobitz I (Luciani-Wenckebach) : allongement progressif du PR jusqu’à une P bloquée, souvent nodal. Mobitz II : P bloquée brutalement sans allongement préalable du PR, souvent infranodal. BAV du 3e degré (complet) : dissociation complète entre P et QRS, échappement ventriculaire. Bloc de branche complet : QRS ≥ 120 ms (aspect RSR’ en V1 pour le droit, R exclusif en V6 pour le gauche).",
    CNEC, saisie=appariement(("PR à 240 ms constant", "BAV du premier degré"), ("Allongement progressif du PR puis P bloquée", "BAV Mobitz I"), ("P bloquée sans allongement préalable du PR", "BAV Mobitz II"), ("Dissociation complète P et QRS", "BAV complet"))))
C(Carte("bav-clinique", "236-02", "signes", "Évoquer un trouble conductif", "multi", 1,
    "Symptômes évoquant une bradycardie par trouble conductif ?",
    ["Syncope brutale sans prodrome, lipothymies, dyspnée d’effort, asthénie, confusion du sujet âgé"],
    ["Adams-Stokes", "Emporte-pièce"],
    "Clinique",
    "Le trouble conductif est évoqué devant une syncope à l’emporte-pièce (brutale, sans prodrome, avec reprise rapide de conscience : syndrome d’Adams-Stokes), des lipothymies, une dyspnée ou une asthénie d’effort (incompétence chronotrope), une insuffisance cardiaque, un angor, des troubles cognitifs ou des chutes chez le sujet âgé, ou une bradycardie à l’examen ; parfois découverte fortuite sur un ECG.",
    CNEC, saisie=multiple("+Syncope brutale sans prodrome", "+Dyspnée d’effort avec bradycardie", "+Chutes répétées du sujet âgé", "+Lipothymies", "Douleur thoracique positionnelle", "Fièvre")))
C(Carte("bav-etiologies", "236-03", "etiologies", "Causes des troubles conductifs", "multi", 2,
    "Causes de trouble de conduction à rechercher ?",
    ["Dégénérative, ischémique, médicamenteuse, hyperkaliémie, Lyme, infiltrative, post-TAVI, congénitale"],
    ["Réversibles", "Médicaments bradycardisants"],
    "Étiologies",
    "Causes : dégénérative (maladie de Lenègre et Lev, sujet âgé, la plus fréquente) ; ischémique (BAV nodal transitoire de l’infarctus inférieur, infranodal grave de l’infarctus antérieur) ; médicaments bradycardisants (bêtabloquants y compris collyres, digitaliques, vérapamil, diltiazem, amiodarone, ivabradine) ; hyperkaliémie ; hypothyroïdie ; infections (maladie de Lyme, abcès septal d’endocardite) ; maladies infiltratives (sarcoïdose, amylose) ; iatrogénie post-chirurgicale ou post-TAVI ; BAV congénital (lupus maternel avec anticorps anti-SSA) ; myotonie de Steinert ; hypertonie vagale du sportif. Toujours chercher une cause réversible.",
    CNEC, saisie=multiple("+Hyperkaliémie", "+Collyre bêtabloquant", "+Maladie de Lyme", "+Sarcoïdose cardiaque", "Hyperthyroïdie", "Hypokaliémie isolée")))
C(Carte("bav-examens", "236-04", "biologie", "Examens de première intention", "multi", 2,
    "Examens de première intention devant un trouble conductif ?",
    ["ECG 12 dérivations, kaliémie, TSH, troponine si besoin, Holter, échocardiographie"],
    ["Exploration électrophysiologique", "Enregistrement prolongé"],
    "Examens",
    "Examens de première intention : ECG 12 dérivations, kaliémie et ionogramme, fonction rénale, TSH, troponine si contexte ischémique, sérologie de Lyme selon le contexte, dosage des digitaliques ; Holter ECG (pauses, BAV paroxystique, corrélation aux symptômes) ; échocardiographie (cardiopathie sous-jacente). En seconde intention : épreuve d’effort (incompétence chronotrope, BAV d’effort), exploration électrophysiologique (mesure de l’intervalle HV), moniteur ECG implantable pour des syncopes rares.",
    CNEC, saisie=multiple("+ECG 12 dérivations", "+Kaliémie", "+Holter ECG", "+Échocardiographie", "Électroencéphalogramme", "Scintigraphie thyroïdienne")))
C(Carte("bav-gravite", "236-05", "signes", "Bradycardie mal tolérée", "multi", 1,
    "Signes de mauvaise tolérance d’une bradycardie ?",
    ["Syncope, choc, insuffisance cardiaque, angor, troubles de conscience, torsades de pointes"],
    ["Urgence", "Scope"],
    "Mauvaise tolérance",
    "Signes de mauvaise tolérance : syncope ou malaise, hypotension et signes de choc ou de bas débit (marbrures, oligurie), troubles de conscience, insuffisance cardiaque aiguë, douleur thoracique, troubles du rythme ventriculaire favorisés par la bradycardie (torsades de pointes). Imposent une prise en charge urgente sous scope en unité de soins intensifs.",
    CNEC, saisie=multiple("+Syncope", "+Hypotension avec marbrures", "+Œdème pulmonaire", "+Torsades de pointes", "Fréquence cardiaque à 55/min bien tolérée chez un sportif", "PR long isolé")))
C(Carte("bav-situations", "236-05", "signes", "Bradycardies à risque", "sort", 2,
    "Range chaque situation : haut risque ou bénigne ?",
    ["Haut risque : BAV complet à QRS larges, Mobitz II, bloc alternant ; bénigne : BAV1 isolé, Mobitz I nocturne du sportif"],
    ["Infranodal", "Vagal"],
    "Situations",
    "Situations à haut risque de mort subite ou d’asystolie : BAV complet avec échappement lent à QRS larges, BAV du 2e degré Mobitz II ou 2:1 infranodal, bloc de branche alternant, BAV au cours d’un infarctus antérieur, pauses longues symptomatiques. Situations le plus souvent bénignes : BAV du 1er degré isolé, BAV Mobitz I nocturne chez le sujet jeune ou sportif (hypertonie vagale), bradycardie sinusale asymptomatique du sportif.",
    ESC, saisie=tri("Haut risque", "Le plus souvent bénin", a=["BAV complet à QRS larges", "BAV Mobitz II", "Bloc de branche alternant"], b=["BAV du premier degré isolé", "Mobitz I nocturne chez un sportif", "Bradycardie sinusale asymptomatique du sportif"])))
C(Carte("bav-urgence", "236-06", "prises-en-charge", "Traitement d’urgence d’une bradycardie", "order", 2,
    "Classe la prise en charge d’un BAV complet mal toléré.",
    ["Scope, voie veineuse, atropine, isoprénaline, stimulation temporaire, pacemaker définitif"],
    ["Isuprel", "Électroentraînement"],
    "Urgence",
    "Bradycardie mal tolérée : scope, voie veineuse, arrêt des médicaments bradycardisants, correction d’une hyperkaliémie ; atropine intraveineuse (0,5 à 1 mg, efficace surtout sur les blocs nodaux) ; isoprénaline en perfusion continue (médicament tachycardisant de référence, ou adrénaline) ; en cas d’échec ou d’attente, entraînement électrosystolique externe transcutané puis sonde de stimulation temporaire endocavitaire ; puis implantation d’un stimulateur définitif si la cause n’est pas réversible.",
    CNEC, saisie=ordre("Scope et voie veineuse", "Atropine intraveineuse", "Isoprénaline en perfusion", "Stimulation temporaire", "Stimulateur cardiaque définitif")))
C(Carte("bav-pacemaker", "236-07", "prises-en-charge", "Indications du stimulateur cardiaque définitif", "multi", 2,
    "Indications d’un stimulateur cardiaque définitif ?",
    ["BAV complet ou Mobitz II non réversible, bloc alternant, dysfonction sinusale symptomatique"],
    ["Même asymptomatique", "Cause réversible exclue"],
    "Stimulateur",
    "Indications principales (après exclusion d’une cause réversible) : BAV du 3e degré ou du 2e degré Mobitz II ou 2:1 infranodal, symptomatique ou non ; bloc de branche alternant ; bloc de branche avec syncope et allongement de l’intervalle HV à l’exploration électrophysiologique ; dysfonction sinusale avec symptômes corrélés à la bradycardie ; maladie de l’oreillette (syndrome bradycardie-tachycardie) nécessitant un ralentisseur ; syncope réflexe cardio-inhibitrice sévère récidivante après 40 ans. Le BAV du 1er degré isolé et le Mobitz I asymptomatique ne sont pas des indications.",
    ESC, saisie=multiple("+BAV complet permanent", "+Bloc de branche alternant", "+BAV Mobitz II", "+Dysfonction sinusale avec syncopes corrélées", "BAV du premier degré isolé", "Bradycardie sinusale asymptomatique du sportif")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "bav-physio": "edn-236-01-v58",
    "bav-etiologies": "edn-236-03-v58",
    "bav-ecg": "lot-236-02",
    "bav-examens": "lot-236-04",
    "bav-gravite": "lot-236-05",
    "bav-urgence": "lot-236-06",
    "bav-pacemaker": "lot-236-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("bav-v-grav", "236-05", "medicaments", "Bradycardie mal tolérée", "single", 6,
    "BAV complet, FC à 32/min, PA 75/40, confusion. Traitement médicamenteux immédiat ?",
    ["Isoprénaline IV"],
    ["Chronotrope", "Sonde", "Entraînement"],
    "Accélérer le cœur",
    "Bradycardie mal tolérée : syncope, choc, insuffisance cardiaque, angor, confusion, torsades de pointes. Traitement : atropine (bloc nodal), isoprénaline ou adrénaline, entraînement électrosystolique externe puis sonde temporaire, puis pacemaker. Rechercher une cause (hyperkaliémie, médicaments, infarctus inférieur).",
    ESC, saisie=unique("+Isoprénaline IV", "Bêtabloquant IV", "Amiodarone IV", "Surveillance")))
C(Carte("bav-v-bradytachy", "236-02", "maladies", "Dysfonction sinusale", "single", 6,
    "Sujet âgé : bradycardie sinusale alternant avec des accès de FA rapide ?",
    ["Maladie de l’oreillette"],
    ["Sinus", "Bradycardie-tachycardie", "Holter"],
    "Dysfonction sinusale",
    "Dysfonction sinusale (maladie de l’oreillette) : bradycardie sinusale, pauses, blocs sino-auriculaires, syndrome bradycardie-tachycardie (accès de FA). Troubles conductifs : BAV (1er, 2e, 3e degré), blocs de branche. Holter ECG, Holter implantable pour les symptômes rares.",
    CNEC, saisie=unique("+Maladie de l’oreillette", "BAV du 2e degré", "BBG complet", "Hypothyroïdie")))
C(Carte("bav-w-tol1", "236-05", "signes", "Tolérance d’une bradycardie", "single", 6,
    "Bradycardie : signe de mauvaise tolérance ?",
    ["Syncope"],
    ["Perte de connaissance", "Adams-Stokes", "Bas débit"],
    "Gravité",
    "Mauvaise tolérance d’une bradycardie : syncope (Adams-Stokes), lipothymies, hypotension ou choc, insuffisance cardiaque, douleur thoracique, confusion, torsades de pointes sur bradycardie.",
    ESC, saisie=unique("+Syncope", "Fréquence à 55/min chez un sportif", "Absence de symptôme", "Bradycardie nocturne au Holter")))
C(Carte("bav-w-tol2", "236-05", "signes", "Tolérance d’une bradycardie", "single", 6,
    "Bradycardie : situation bénigne habituelle ?",
    ["Sportif entraîné"],
    ["Tonus vagal", "Repos", "Physiologique"],
    "Bradycardie physiologique",
    "Bradycardies bénignes : sportif entraîné, sommeil, sujet jeune vagotonique, BAV 1 et BAV 2 Mobitz 1 nocturne. Haut risque : BAV 2 Mobitz 2, BAV 3, bloc alternant, pauses > 3 s symptomatiques.",
    CNEC, saisie=unique("+Sportif entraîné", "BAV complet", "Bloc alternant", "BAV 2 Mobitz 2")))
C(Carte("bav-w-tol3", "236-05", "signes", "Tolérance d’une bradycardie", "single", 6,
    "BAV complet : arythmie ventriculaire favorisée par la bradycardie ?",
    ["Torsades de pointes"],
    ["QT long", "Bradycardie-dépendante", "Syncope"],
    "Complication rythmique",
    "Une bradycardie extrême (BAV complet) allonge le QT et favorise les torsades de pointes, cause de syncope et de mort subite ; traitement : accélération de la fréquence (isoprénaline, entraînement électrosystolique), magnésium.",
    CNEC, saisie=unique("+Torsades de pointes", "Fibrillation atriale", "Flutter atrial", "Tachycardie jonctionnelle")))
C(Carte("bav-w-tdc1", "236-02", "signes", "Dysfonction sinusale et troubles de conduction", "single", 6,
    "ECG : PR qui s’allonge jusqu’à une onde P bloquée ?",
    ["BAV 2 Mobitz 1"],
    ["Luckermann", "Wenckebach", "Périodicité"],
    "Type de bloc",
    "BAV 1 : PR > 200 ms. BAV 2 Mobitz 1 (Wenckebach) : allongement progressif du PR jusqu’à une P bloquée. Mobitz 2 : P bloquée sans allongement préalable du PR (infranodal, haut risque). BAV 3 : dissociation complète.",
    CNEC, saisie=unique("+BAV 2 Mobitz 1", "BAV 2 Mobitz 2", "BAV 3", "BAV 1 isolé")))
C(Carte("bav-w-tdc2", "236-02", "signes", "Dysfonction sinusale et troubles de conduction", "single", 6,
    "BAV 3 : relation entre ondes P et QRS ?",
    ["Dissociation complète"],
    ["Indépendance", "Échappement", "Fréquences différentes"],
    "Définition ECG",
    "BAV complet (3e degré) : aucune onde P n’est conduite ; ondes P et QRS indépendants, P plus rapides que les QRS ; échappement jonctionnel (QRS fins) ou ventriculaire (QRS larges, plus lent et instable).",
    CNEC, saisie=unique("+Dissociation complète", "PR fixe et allongé", "PR qui s’allonge", "Une P sur deux")))
C(Carte("bav-w-tdc3", "236-02", "signes", "Dysfonction sinusale et troubles de conduction", "single", 6,
    "Alternance de bradycardie sinusale et d’accès de FA rapide : diagnostic ?",
    ["Maladie de l’oreillette"],
    ["Brady-tachy", "Sujet âgé", "Sinus"],
    "Dysfonction sinusale",
    "Dysfonction sinusale (maladie de l’oreillette) : bradycardie sinusale inappropriée, pauses sinusales, blocs sino-auriculaires, syndrome bradycardie-tachycardie (alternance avec FA ou flutter). Traitement : stimulateur si symptômes, puis anticoagulation et contrôle de la fréquence.",
    ESC, saisie=unique("+Maladie de l’oreillette", "BAV complet", "Bloc de branche gauche", "Syndrome de WPW")))
C(Carte("bav-w-urg", "236-06", "medicaments", "Traitement de l’urgence", "single", 6,
    "Bradycardie mal tolérée : premier médicament IV ?",
    ["Atropine"],
    ["Parasympatholytique", "0,5 mg", "Répétable"],
    "Premier choix",
    "Bradycardie mal tolérée : atropine 0,5 mg IV (répétable jusqu’à 3 mg), puis isoprénaline ou adrénaline en perfusion, entraînement électrosystolique externe puis endocavitaire ; arrêt des médicaments bradycardisants.",
    ESC, saisie=unique("+Atropine", "Bêtabloquant", "Amiodarone", "Digoxine en bolus")))
C(Carte("bav-w-pace", "236-07", "prises-en-charge", "Indications du stimulateur", "single", 6,
    "BAV 2 Mobitz 2 asymptomatique : stimulateur définitif ?",
    ["Oui"],
    ["Infranodal", "Risque de BAV complet", "Pronostic"],
    "Indication",
    "Stimulateur cardiaque définitif indiqué : BAV 3 et BAV 2 Mobitz 2 (même asymptomatiques, hors cause réversible), bloc alternant, dysfonction sinusale symptomatique. Pas d’indication : BAV 1 ou Mobitz 1 asymptomatiques, causes réversibles corrigées.",
    ESC, saisie=unique("+Oui", "Non, surveillance", "Non, bêtabloquant", "Oui, si la pause dépasse 10 secondes")))
C(Carte("bav-w-bilan", "236-04", "biologie", "Examens de première intention", "single", 6,
    "Bradycardie par trouble conductif : dosage biologique de première intention ?",
    ["Kaliémie"],
    ["Ionogramme", "Cause réversible", "ECG"],
    "Cause métabolique",
    "Examens initiaux : ECG 12 dérivations, ionogramme (hyperkaliémie), troponine (infarctus inférieur), TSH, dosage de digoxine si traitement ; Holter si symptômes intermittents, échocardiographie.",
    CNEC, saisie=unique("+Kaliémie", "Lipase", "D-dimères", "Vitesse de sédimentation")))
C(Carte("bav-w-etio", "236-03", "etiologies", "Étiologies", "single", 6,
    "Cause la plus fréquente de trouble conductif du sujet âgé ?",
    ["Dégénérescence du tissu de conduction"],
    ["Lenègre", "Fibrose", "Âge"],
    "Cause chronique",
    "Causes de troubles conductifs : dégénérative (maladie de Lenègre, la plus fréquente chez le sujet âgé), ischémique (infarctus inférieur : BAV nodal transitoire), médicamenteuse (bêtabloquants, digoxine, anticalciques bradycardisants), hyperkaliémie, maladie de Lyme, valvulopathie aortique calcifiée, sarcoïdose.",
    CNEC, saisie=unique("+Dégénérescence du tissu de conduction", "Myocardite virale", "Maladie de Lyme", "Cardiopathie congénitale")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("bav-x-ds1", "236-02", "maladies", "Dysfonction sinusale", "multi", 5,
    "Dysfonction sinusale : formes possibles ?",
    ["Bradycardie sinusale inappropriée", "Bloc sino-auriculaire", "Syndrome bradycardie-tachycardie", "Incompétence chronotrope"],
    ["Nœud sinusal", "Pauses", "Effort"],
    "Formes",
    "Dysfonction sinusale (maladie de l’oreillette) : bradycardie sinusale inappropriée, pauses sinusales, blocs sino-auriculaires, syndrome bradycardie-tachycardie (alternance avec FA ou flutter), incompétence chronotrope à l’effort.",
    CNEC, saisie=multiple("+Bradycardie sinusale inappropriée", "+Bloc sino-auriculaire", "+Syndrome bradycardie-tachycardie", "+Incompétence chronotrope", "Bloc de branche droit", "Syndrome de Brugada")))
C(Carte("bav-x-ds2", "236-02", "signes", "Bradycardie symptomatique", "single", 5,
    "Syncope brutale sans prodrome avec reprise rapide de conscience : nom du syndrome ?",
    ["Syndrome d’Adams-Stokes"],
    ["Bradycardie", "Asystolie", "Chute"],
    "Syncope rythmique",
    "Le syndrome d’Adams-Stokes est une syncope brutale, sans prodrome, à l’emporte-pièce, avec reprise rapide de conscience, traduisant une pause ou une bradycardie extrême (BAV paroxystique) ; parfois découverte fortuite sur un ECG.",
    CNEC, saisie=unique("+Syndrome d’Adams-Stokes", "Syncope vasovagale", "Hypotension orthostatique", "Crise comitiale tonico-clonique")))
C(Carte("bav-x-ds3", "236-02", "signes", "Bradycardie symptomatique", "multi", 5,
    "Bradycardie du sujet âgé : manifestations possibles ?",
    ["Lipothymies", "Insuffisance cardiaque", "Troubles cognitifs", "Asthénie"],
    ["Bas débit", "Cerveau", "Effort"],
    "Présentations",
    "Une bradycardie par dysfonction sinusale ou trouble de conduction peut se révéler par syncope, lipothymies, dyspnée d’effort, asthénie, insuffisance cardiaque, troubles cognitifs ou confusion chez le sujet âgé, ou être découverte fortuitement.",
    CNEC, saisie=multiple("+Lipothymies", "+Insuffisance cardiaque", "+Troubles cognitifs", "+Asthénie", "Fièvre", "Prurit")))
C(Carte("bav-x-bb1", "236-02", "signes", "Blocs de branche", "match", 5,
    "Associe chaque bloc de branche complet à son aspect ECG.",
    ["Droit : RSR’ en V1"],
    ["Précordiales", "QRS larges", "Morphologie"],
    "ECG",
    "Bloc de branche complet : QRS ≥ 120 ms. Bloc droit : aspect RSR’ en V1, S large en D1 et V6. Bloc gauche : R exclusif crocheté en V6 et D1, QS ou rS en V1.",
    CNEC, saisie=appariement(("Bloc de branche droit", "RSR’ en V1"), ("Bloc de branche gauche", "R exclusif en V6"), ("Bloc complet", "QRS ≥ 120 ms"))))
C(Carte("bav-x-bb2", "236-02", "seuils", "Blocs de branche", "single", 4,
    "Bloc de branche complet : durée minimale des QRS ?",
    ["120 ms"],
    ["Largeur", "Complexe", "Ventricules"],
    "Seuil ECG",
    "Un bloc de branche est complet quand les QRS durent 120 ms ou plus (incomplet entre 100 et 120 ms).",
    CNEC, saisie=unique("+120 ms", "80 ms", "200 ms", "60 ms")))
C(Carte("bav-x-av1", "236-02", "signes", "Blocs auriculo-ventriculaires", "match", 5,
    "Associe chaque bloc à sa description.",
    ["Mobitz I : Luciani-Wenckebach"],
    ["PR", "Ondes P", "Rythme de secours"],
    "Nomenclature",
    "BAV 2 Mobitz I (Luciani-Wenckebach) : allongement progressif du PR jusqu’à une P bloquée. Mobitz II : P bloquée brutale sans allongement du PR. BAV 2:1 : une P sur deux bloquée, souvent infranodal si QRS larges. BAV 3 : dissociation complète avec échappement ventriculaire.",
    CNEC, saisie=appariement(("Mobitz I", "Luciani-Wenckebach"), ("BAV 3", "Échappement ventriculaire"), ("BAV 2:1", "Une onde P sur deux bloquée"))))
C(Carte("bav-x-ex1", "236-02", "imagerie", "Exploration d’une bradycardie", "match", 5,
    "Associe chaque situation à l’examen de rythme adapté.",
    ["Syncopes rares : Holter implantable"],
    ["Enregistrement", "Durée", "Effort"],
    "Choix de l’examen",
    "Exploration d’une bradycardie : ECG 12 dérivations, Holter ECG de 24-48 h si symptômes fréquents, Holter implantable pour les symptômes rares, épreuve d’effort pour l’incompétence chronotrope.",
    CNEC, saisie=appariement(("Malaises quotidiens", "Holter ECG de 24 heures"), ("Syncopes rares récidivantes", "Holter implantable"), ("Dyspnée d’effort, FC plate", "Épreuve d’effort"))))
C(Carte("bav-x-to1", "236-05", "complications", "Mauvaise tolérance d’une bradycardie", "multi", 5,
    "Bradycardie : signes imposant une prise en charge urgente sous scope ?",
    ["Hypotension avec oligurie", "Douleur thoracique", "Pauses longues symptomatiques", "Extrasystoles ventriculaires"],
    ["Bas débit", "Ischémie", "Asystolie"],
    "Gravité",
    "Mauvaise tolérance d’une bradycardie : syncope ou Adams-Stokes, hypotension, choc, oligurie, insuffisance cardiaque, douleur thoracique, confusion, pauses longues (risque d’asystolie), troubles du rythme ventriculaire favorisés par la bradycardie (torsades). Elles imposent une prise en charge urgente sous scope en soins intensifs.",
    ESC, saisie=multiple("+Hypotension avec oligurie", "+Douleur thoracique", "+Pauses longues symptomatiques", "+Extrasystoles ventriculaires", "Fréquence à 55/min au repos", "PR à 210 ms")))
C(Carte("bav-x-to2", "236-05", "prises-en-charge", "Bradycardie mal tolérée", "order", 5,
    "BAV complet mal toléré : ordonne la prise en charge.",
    ["Atropine ou isoprénaline IV"],
    ["Médicament", "Électrodes", "Définitif"],
    "Escalade",
    "Bradycardie mal tolérée : scope en soins intensifs, atropine (efficace sur les blocs nodaux) ou isoprénaline IV pour accélérer la fréquence, entraînement électrosystolique externe si échec, puis sonde d’entraînement temporaire, puis pacemaker définitif ; rechercher une cause (médicaments, hyperkaliémie, infarctus).",
    ESC, saisie=ordre("Atropine ou isoprénaline IV", "Entraînement électrosystolique externe", "Sonde d’entraînement temporaire", "Pacemaker définitif")))
C(Carte("bav-x-to3", "236-05", "complications", "Bradycardie et infarctus", "sort", 6,
    "Range chaque BAV d’infarctus selon son pronostic habituel.",
    ["BAV au cours d’un infarctus antérieur"],
    ["Infranodal", "Nodal"],
    "Pronostic",
    "Au cours d’un infarctus inférieur, le BAV est souvent nodal, à QRS fins, régressif, sensible à l’atropine. Au cours d’un infarctus antérieur, il est infranodal, à QRS larges, de mauvais pronostic (nécrose étendue), et nécessite souvent un entraînement.",
    ESC, saisie=tri("Grave", "Souvent régressif", a=("BAV au cours d’un infarctus antérieur", "BAV à QRS larges"), b=("BAV au cours d’un infarctus inférieur", "BAV nodal sensible à l’atropine"))))
C(Carte("bav-x-to4", "236-05", "etiologies", "Bradycardie bénigne", "truefalse", 5,
    "Bradycardie chez un sujet jeune sportif : vrai ou faux ?",
    ["Vrai"],
    ["Vagal", "Nuit", "Asymptomatique"],
    "Situations bénignes",
    "Situations habituellement bénignes : sujet jeune vagotonique ou sportif entraîné, hypertonie vagale, BAV 1 isolé, BAV Mobitz I nocturne asymptomatique. À l’inverse, Mobitz II, BAV 2:1 infranodal, BAV complet à QRS larges et bloc alternant sont à haut risque.",
    ESC, saisie=vrai_faux("V Un BAV Mobitz I nocturne peut être physiologique | Un BAV Mobitz I nocturne impose un pacemaker",
                         "V Une bradycardie sinusale à 45/min peut être normale | Une bradycardie sinusale à 45/min est un signe de gravité",
                         "V Un BAV 2:1 infranodal est à haut risque | Un BAV 2:1 infranodal est une forme bénigne")))
C(Carte("bav-x-to5", "236-05", "etiologies", "Bradycardie mal tolérée", "multi", 5,
    "Bradycardie aiguë : causes réversibles à rechercher ?",
    ["Hyperkaliémie", "Bêtabloquant", "Infarctus inférieur", "Digoxine"],
    ["Ionogramme", "Ordonnance", "ECG"],
    "Étiologies",
    "Devant une bradycardie aiguë, rechercher une cause réversible : médicaments bradycardisants (bêtabloquants, digoxine, amiodarone, inhibiteurs calciques bradycardisants), hyperkaliémie, infarctus inférieur, hypothyroïdie, hypertonie vagale.",
    ESC, saisie=multiple("+Hyperkaliémie", "+Bêtabloquant", "+Infarctus inférieur", "+Digoxine", "Hypokaliémie isolée", "Anémie ferriprive")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("bav-q-urg1", "236-06", "medicaments", "Isoprénaline", "single", 5,
    "BAV complet mal toléré après échec de l’atropine : médicament ?",
    ["Isoprénaline"],
    ["Bêta-agoniste", "Perfusion", "Chronotrope"],
    "Urgence",
    "BAV mal toléré : scope, voie veineuse, arrêt des médicaments bradycardisants, atropine, puis isoprénaline (ou adrénaline), entraînement électrosystolique externe transcutané ou sonde temporaire, puis stimulateur définitif si la cause n’est pas réversible.",
    ESC, saisie=unique("+Isoprénaline", "Amiodarone", "Bisoprolol", "Diltiazem")))
C(Carte("bav-q-urg2", "236-06", "methodologie", "Stimulation externe", "single", 5,
    "Bradycardie mal tolérée réfractaire aux médicaments : geste immédiat ?",
    ["Stimulation transcutanée"],
    ["Électrodes", "Externe", "Entraînement"],
    "Geste",
    "En cas d’échec de l’atropine et de l’isoprénaline, on réalise un entraînement électrosystolique externe transcutané avant une sonde d’entraînement endocavitaire.",
    ESC, saisie=unique("+Stimulation transcutanée", "Choc électrique externe", "Massage carotidien", "Manœuvre de Valsalva")))
C(Carte("bav-q-pac1", "236-07", "methodologie", "Syncope réflexe", "single", 6,
    "Syncope réflexe cardio-inhibitrice sévère récidivante : stimulateur possible après quel âge ?",
    ["40 ans"],
    ["Vasovagale", "Asystolie", "Récidive"],
    "Indication",
    "Indications du stimulateur définitif : BAV complet ou Mobitz 2 non réversible (même asymptomatique), bloc alternant, dysfonction sinusale symptomatique, intervalle HV allongé à l’exploration électrophysiologique, syncope réflexe cardio-inhibitrice sévère récidivante après 40 ans ; après exclusion d’une cause réversible.",
    ESC, saisie=unique("+40 ans", "18 ans", "65 ans", "80 ans")))
C(Carte("bav-q-pac2", "236-07", "biologie", "Exploration HV", "single", 6,
    "Syncope inexpliquée avec bloc de branche : examen guidant la stimulation ?",
    ["Exploration électrophysiologique"],
    ["Intervalle HV", "Endocavitaire", "Infrahissien"],
    "Examen",
    "Devant une syncope avec bloc de branche, un allongement de l’intervalle HV à l’exploration électrophysiologique indique un stimulateur définitif.",
    ESC, saisie=unique("+Exploration électrophysiologique", "Échographie cardiaque", "Épreuve d’effort", "Holter tensionnel")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("bav-j-ex1", "236-04", "methodologie", "BAV : Holter", "single", 5,
    "Syncopes rares, ECG et Holter normaux : examen pour documenter ?",
    ["Moniteur ECG implantable"],
    ["Enregistrement prolongé", "Rythme"],
    "Démarche",
    "Première intention : ECG 12 dérivations, kaliémie, TSH, Holter ECG de 24-48 h et échocardiographie. Symptômes rares : moniteur ECG implantable (plusieurs années) ; exploration électrophysiologique selon le contexte.",
    ESC, saisie=unique("+Moniteur ECG implantable", "Épreuve d’effort maximale", "IRM cardiaque de stress", "Scintigraphie myocardique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("bav-g-eti1", "236-03", "etiologies", "BAV et infarctus", "truefalse", 5,
    "Troubles de conduction et infarctus : vrai ou faux ?",
    ["BAV de l’IDM inférieur souvent transitoire"],
    ["Nodal", "Infranodal"],
    "Étiologie",
    "Causes : dégénérative (la plus fréquente du sujet âgé), ischémique (BAV nodal transitoire de l’infarctus inférieur, infranodal grave de l’infarctus antérieur), médicamenteuse (bêtabloquants, digitaliques), hyperkaliémie, Lyme, endocardite, sarcoïdose, chirurgie valvulaire.",
    ESC, saisie=vrai_faux("V Le BAV de l’infarctus antérieur est infranodal et grave | Le BAV de l’infarctus antérieur est nodal et bénin",
                          "V Une hyperkaliémie peut donner un BAV | Une hyperkaliémie protège la conduction",
                          "F La maladie de Lyme n’atteint pas la conduction | La maladie de Lyme peut donner un BAV")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("bav-n-phy1", "236-01", "mecanismes", "Échappement selon le niveau du bloc", "match", 5,
    "BAV complet : associer niveau et échappement",
    ["Associer"],
    ["Hisien", "Fréquence"],
    "Échappement",
    "BAV nodal : échappement à QRS fins, fréquence correcte (40-60/min). BAV infrahisien : échappement lent à QRS larges, mauvais pronostic. Dysfonction sinusale : défaut d’automatisme du nœud sinusal ou de conduction sino-atriale. BAV : interruption de la conduction entre oreillettes et ventricules.",
    CNEC, saisie=appariement(("Nodal", "QRS fins"), ("Infrahisien", "QRS larges"), ("Sinusal", "Pause sans onde P"))))
C(Carte("bav-n-phy2", "236-01", "mecanismes", "Dysfonction sinusale", "single", 5,
    "Dysfonction sinusale : mécanismes ?",
    ["Automatisme ou conduction sino-atriale"],
    ["Nœud", "Pauses"],
    "Mécanisme",
    "Dysfonction sinusale : défaut d’automatisme du nœud sinusal ou bloc de conduction sino-atriale.",
    CNEC, saisie=unique("+Automatisme ou conduction sino-atriale", "Bloc dans le faisceau de His", "Réentrée intranodale", "Voie accessoire")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("bav-p-pm1", "236-07", "prises-en-charge", "Indications du stimulateur", "multiple", 3,
    "Stimulateur cardiaque définitif indiqué, hors cause réversible ?",
    ["BAV complet", "BAV 2:1 infranodal", "Syndrome bradycardie-tachycardie symptomatique"],
    ["Conduction", "Pacemaker"],
    "Indications",
    "Stimulateur définitif après exclusion d’une cause réversible (hyperkaliémie, médicaments, ischémie) : BAV complet ou de haut degré, BAV 2:1 infranodal, Mobitz II, dysfonction sinusale symptomatique dont syndrome bradycardie-tachycardie ; un allongement de l’intervalle HV à l’exploration électrophysiologique indique un stimulateur définitif.",
    ESC, saisie=multiple("+BAV complet", "+BAV 2:1 infranodal", "+Syndrome bradycardie-tachycardie symptomatique", "BAV du 1er degré asymptomatique", "Bradycardie sinusale du sportif")))
C(Carte("bav-p-pm2", "236-07", "prises-en-charge", "BAV sous bêtabloquant", "unique", 3,
    "BAV complet sous bêtabloquant et hyperkaliémie : première étape ?",
    ["Corriger la cause réversible"],
    ["Conduction", "Iatrogénie"],
    "Démarche",
    "Avant tout stimulateur définitif, exclure et corriger une cause réversible (hyperkaliémie, bêtabloquants, digitaliques, ischémie, maladie de Lyme) ; stimulation temporaire si mauvaise tolérance.",
    ESC, saisie=unique("+Corriger la cause réversible", "Pose d’un stimulateur définitif immédiate", "Défibrillateur implantable", "Ablation du nœud atrioventriculaire")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("bav-n2-bil1", "236-04", "biologie", "Bilan d’un trouble conductif", "multiple", 3,
    "BAV découvert : examens de première intention ?",
    ["Kaliémie", "Troponine si contexte ischémique", "Dosage de digoxine si traité", "Échocardiographie"],
    ["Conduction", "Bilan"],
    "Première intention",
    "Bilan d’un trouble conductif : ECG 12 dérivations, kaliémie, troponine si contexte ischémique, TSH, dosage de digoxine si traitement, sérologie de Lyme selon le contexte, échocardiographie ; Holter si symptômes intermittents ; exploration électrophysiologique selon le contexte.",
    CNEC, saisie=multiple("+Kaliémie", "+Troponine si contexte ischémique", "+Dosage de digoxine si traité", "+Échocardiographie", "Coronarographie d’emblée", "IRM cérébrale")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("bav-s2-urg1", "236-06", "medicaments", "Bradycardie : traitement d’urgence", "order", 3,
    "Bradycardie mal tolérée : ordonner la prise en charge.",
    ["Ordre"],
    ["Cœur lent", "Urgence"],
    "Escalade",
    "Bradycardie mal tolérée : arrêt des médicaments bradycardisants, atropine 0,5 à 1 mg IV (médicament tachycardisant de référence, efficace surtout sur les blocs nodaux), puis isoprénaline ou adrénaline en perfusion, puis entraînement électrosystolique externe transcutané avant une sonde d’entraînement endocavitaire, puis implantation d’un stimulateur définitif si la cause n’est pas réversible.",
    CNEC, saisie=ordre("Atropine IV", "Isoprénaline en perfusion", "Entraînement externe transcutané", "Sonde endocavitaire", "Stimulateur définitif")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("bav-z2-hv1", "236-07", "prises-en-charge", "Intervalle HV", "unique", 3,
    "Syncope et bloc de branche : résultat électrophysiologique indiquant un stimulateur ?",
    ["HV allongé"],
    ["Syncope", "Conduction"],
    "Exploration",
    "Syncope inexpliquée avec bloc de branche : un allongement de l’intervalle HV (≥ 70 ms) à l’exploration électrophysiologique indique un stimulateur définitif. Indications principales : BAV complet ou Mobitz II non réversible, bloc alternant, maladie de l’oreillette symptomatique ; stimulation temporaire si mauvaise tolérance.",
    ESC, saisie=unique("+HV allongé", "PR court", "QT court", "Onde delta")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("bav-b3-iso1", "236-06", "medicaments", "Isoprénaline", "unique", 2,
    "Bradycardie mal tolérée : médicament tachycardisant de référence en perfusion ?",
    ["Isoprénaline"],
    ["Bradycardie", "Perfusion"],
    "Perfusion",
    "Bradycardie mal tolérée : arrêt des médicaments bradycardisants, atropine 0,5 à 1 mg IV (efficace surtout sur les blocs nodaux), puis isoprénaline (médicament tachycardisant de référence), stimulation transcutanée ou entraînement électrosystolique, puis implantation d’un stimulateur définitif si la cause n’est pas réversible.",
    ESC, saisie=unique("+Isoprénaline", "Digoxine", "Amiodarone", "Vérapamil injectable")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("bav-d3-eti1", "236-03", "etiologies", "TDC : causes réversibles", "multiple", 2,
    "Trouble de conduction : causes réversibles ?",
    ["Hyperkaliémie", "Surdosage en bêtabloquants", "Maladie de Lyme"],
    ["Conduction", "Cœur"],
    "Causes",
    "Étiologies des troubles de conduction : dégénérative (maladie de Lenègre-Lev, cause la plus fréquente du sujet âgé), ischémique (BAV de l’infarctus inférieur souvent transitoire, grave dans l’infarctus antérieur), médicamenteuse (bêtabloquants, digitaliques, anticalciques bradycardisants, antiarythmiques), hyperkaliémie, infectieuse (Lyme, endocardite avec abcès), infiltrative (sarcoïdose, amylose), post-chirurgicale ou post-TAVI, congénitale.",
    CNEC, saisie=multiple("+Hyperkaliémie", "+Surdosage en bêtabloquants", "+Maladie de Lyme", "Maladie de Lenègre", "Hypercholestérolémie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("bav-f3-pm1", "236-07", "prises-en-charge", "Stimulateur : complications", "multiple", 2,
    "Stimulateur cardiaque : complications précoces ?",
    ["Pneumothorax", "Hématome de loge", "Déplacement de sonde"],
    ["Cœur", "Appareil"],
    "Complications",
    "Indications du stimulateur définitif : BAV complet ou Mobitz II non réversibles (même asymptomatiques), BAV symptomatique, dysfonction sinusale symptomatique, bloc de branche avec syncope et HV allongé ; éliminer une cause réversible (médicament, hyperkaliémie, ischémie) ; complications précoces : pneumothorax, hématome de loge, déplacement de sonde, tamponnade ; tardives : infection, usure de batterie.",
    CNEC, saisie=multiple("+Pneumothorax", "+Hématome de loge", "+Déplacement de sonde", "Hyperthyroïdie", "Hypothyroïdie")))
C(Carte("bav-f3-bil1", "236-04", "biologie", "BAV : causes réversibles", "multiple", 2,
    "Trouble conductif : causes réversibles à rechercher ?",
    ["Hyperkaliémie", "Bêtabloquant", "Maladie de Lyme"],
    ["Cœur", "Conduction"],
    "Causes",
    "Examens de première intention devant un trouble conductif : ECG 12 dérivations, kaliémie, troponine (ischémie : BAV de l’infarctus inférieur), TSH, dosages médicamenteux (digoxine), Holter ; causes réversibles : hyperkaliémie, médicaments bradycardisants (bêtabloquants, inhibiteurs calciques bradycardisants, digoxine, amiodarone), infarctus inférieur, maladie de Lyme, hypothyroïdie.",
    ESC, saisie=multiple("+Hyperkaliémie", "+Bêtabloquant", "+Maladie de Lyme", "Hypercholestérolémie", "Ostéoporose")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("bav-h3-atr1", "236-06", "medicaments", "Bradycardie mal tolérée : traitement", "order", 3,
    "BAV mal toléré : séquence thérapeutique à ordonner",
    ["Ordre"],
    ["Cœur", "Pouls"],
    "Urgence",
    "Bradycardie mal tolérée : arrêt des médicaments bradycardisants ; atropine 0,5 à 1 mg IV (efficace surtout sur les blocs nodaux) ; isoprénaline, médicament tachycardisant de référence ; en cas d’échec entraînement électrosystolique externe transcutané avant une sonde endocavitaire ; puis stimulateur définitif si la cause n’est pas réversible.",
    ESC, saisie=ordre("Atropine 0,5 à 1 mg IV", "Isoprénaline en perfusion", "Entraînement électrosystolique externe", "Sonde d’entraînement endocavitaire")))
C(Carte("bav-h3-atr2", "236-06", "medicaments", "Atropine : efficacité", "unique", 3,
    "Atropine dans un BAV : efficace surtout sur quel bloc ?",
    ["Blocs nodaux"],
    ["Cœur", "Pouls"],
    "Atropine",
    "L’atropine est efficace surtout sur les blocs nodaux (suprahisiens) ; peu efficace sur les blocs infrahisiens, où l’on recourt à l’isoprénaline et à l’entraînement électrosystolique.",
    ESC, saisie=unique("+Blocs nodaux", "Blocs infrahisiens de bas degré", "Blocs de branche alternants", "Blocs trifasciculaires complets")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("bav-i3-cau1", "236-03", "etiologies", "Troubles de conduction : causes", "match", 3,
    "Associer chaque trouble conductif à sa cause",
    ["Appariement"],
    ["Cœur", "Pouls"],
    "Étiologies",
    "Causes des troubles de conduction : dégénérative (Lenègre), valvulopathie aortique calcifiée, ischémique, médicaments bradycardisants (bêtabloquants y compris collyres), hyperkaliémie, abcès septal d’endocardite, maladie de Lyme, iatrogénie post-chirurgicale (TAVI), lupus maternel avec anticorps anti-SSA (BAV congénital), hypertonie vagale du sportif ; toujours chercher une cause réversible.",
    ESC, saisie=appariement(("BAV congénital", "Lupus maternel anti-SSA"), ("BAV au cours d’une endocardite aortique", "Abcès septal"), ("BAV après TAVI", "Iatrogénie post-procédure"), ("BAV nocturne du sportif", "Hypertonie vagale"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("bav-l3-pace1", "236-07", "prises-en-charge", "Stimulateur cardiaque : indications", "truefalse", 2,
    "Indications du stimulateur cardiaque définitif : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Conduction"],
    "Indications",
    "Stimulateur définitif indiqué : BAV du 3e degré ou du 2e degré Mobitz 2 (même asymptomatiques), BAV du 2e degré haut degré, maladie de l’oreillette symptomatique, bradycardie nécessitant un ralentisseur indispensable, syncope réflexe cardio-inhibitrice sévère récidivante après 40 ans, allongement de l’intervalle HV ; stimulation temporaire si mauvaise tolérance en attendant ; BAV du 1er degré isolé : pas d’indication.",
    ESC, saisie=vrai_faux("V BAV du 3e degré | BAV du 1er degré isolé asymptomatique", "V Maladie de l’oreillette symptomatique | Dysfonction sinusale asymptomatique", "F BAV du 2e degré Mobitz 1 asymptomatique | BAV du 2e degré Mobitz 2")))
C(Carte("bav-l3-ex1", "236-04", "biologie", "Trouble conductif : examens", "multiple", 2,
    "Dysfonction sinusale ou trouble conductif : examens de première intention ?",
    ["ECG 12 dérivations", "Holter si symptômes intermittents", "Kaliémie et fonction rénale"],
    ["Cœur", "Bradycardie"],
    "Bilan",
    "Bilan d’un trouble conductif : ECG 12 dérivations, Holter si symptômes intermittents (moniteur ECG implantable pour des syncopes rares), kaliémie, fonction rénale, TSH, recherche de médicaments bradycardisants (bêtabloquants, inhibiteurs calciques bradycardisants, digoxine, amiodarone), échocardiographie ; exploration électrophysiologique selon le contexte.",
    ESC, saisie=multiple("+ECG 12 dérivations", "+Holter si symptômes intermittents", "+Kaliémie et fonction rénale", "Coronarographie d’emblée", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("bav-o3-exa1", "236-04", "imagerie", "Trouble conductif : examens", "multiple", 2,
    "Trouble conductif ou dysfonction sinusale : examens de première intention ?",
    ["Holter ECG", "Kaliémie", "TSH", "Échocardiographie"],
    ["Conduction", "Bilan"],
    "Bilan",
    "Bilan d’un trouble conductif : ECG 12 dérivations, Holter ECG des 24 h, ionogramme (kaliémie), TSH, recherche de médicaments bradycardisants (bêtabloquants, inhibiteurs calciques bradycardisants, digitaliques, antiarythmiques), échocardiographie (cardiopathie sous-jacente), troponine si contexte ischémique ; moniteur ECG implantable pour des syncopes rares, exploration électrophysiologique selon le contexte.",
    ESC, saisie=multiple("+Holter ECG", "+Kaliémie", "+TSH", "+Échocardiographie", "Scintigraphie osseuse", "Coronarographie d’emblée")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("bav-q3-med1", "236-04", "etiologies", "Trouble conductif : médicaments", "multiple", 2,
    "Trouble conductif découvert : médicaments bradycardisants à rechercher ?",
    ["Bêtabloquants", "Vérapamil ou diltiazem", "Digoxine", "Amiodarone"],
    ["Cœur", "Conduction"],
    "Causes",
    "Bilan d’un trouble conductif ou d’une dysfonction sinusale : ECG 12 dérivations, Holter, kaliémie, TSH, troponine selon le contexte, échocardiographie (cardiopathie sous-jacente), recherche de médicaments bradycardisants (bêtabloquants, inhibiteurs calciques bradycardisants : vérapamil, diltiazem ; digoxine ; amiodarone) ; exploration électrophysiologique selon le contexte.",
    ESC, saisie=multiple("+Bêtabloquants", "+Vérapamil ou diltiazem", "+Digoxine", "+Amiodarone", "Amlodipine", "Furosémide")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("bav-r3-hol1", "236-04", "imagerie", "Trouble conductif paroxystique : examen", "unique", 2,
    "Malaises paroxystiques, ECG de repos normal : examen pour un trouble conductif ?",
    ["Holter ECG des 24 heures"],
    ["Conduction", "Malaise"],
    "Examen",
    "Examens de première intention devant une dysfonction sinusale ou un trouble conductif : ECG 12 dérivations, Holter ECG si symptômes paroxystiques, kaliémie, TSH, échocardiographie ; rechercher les médicaments bradycardisants (bêtabloquants, inhibiteurs calciques bradycardisants, digoxine, amiodarone) ; exploration électrophysiologique selon le contexte.",
    CNEC, saisie=unique("+Holter ECG des 24 heures", "Coronarographie", "Scintigraphie myocardique", "Test au Tensilon")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-236-01", "236-02", "signes", "Bradycardie", "unique", 5,
    "BAV 1 : durée du PR ?",
    ["> 200 ms"],
    ["Constant", "Chaque P conduite"],
    "Seuil",
    "PR > 200 ms fixe, toutes les ondes P conduites : bénin isolé.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+> 200 ms", "> 80 ms", "> 120 ms", "> 400 ms")))
C(Carte("v70-236-02", "236-05", "seuils", "Bradycardie", "unique", 5,
    "Bradycardie grave : quelle fréquence d’échappement est la plus instable ?",
    ["< 30/min, QRS larges"],
    ["Ventriculaire", "Asystolie"],
    "Seuil",
    "Plus l’échappement est bas et large, plus le risque d’asystolie est grand.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+< 30/min, QRS larges", "62/min", "55/min sportif", "50/min, QRS très fins")))
C(Carte("v70-236-03", "236-05", "medicaments", "Bradycardie", "unique", 5,
    "Intoxication aux bêtabloquants avec bradycardie : antidote ?",
    ["Glucagon"],
    ["IV", "Insuline euglycémique"],
    "Traitement",
    "Glucagon IV, insuline à forte dose, catécholamines, ECMO.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Glucagon", "Naloxone", "Vitamine K", "Flumazénil")))
C(Carte("v70-236-04", "236-05", "prises-en-charge", "Bradycardie", "unique", 5,
    "BAV complet instable malgré l’isoprénaline : quel geste temporaire ?",
    ["Entraînement électrosystolique"],
    ["Sonde ou patchs", "Avant pacemaker"],
    "Prise en charge",
    "Stimulation externe ou endocavitaire en attendant le stimulateur.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Entraînement électrosystolique", "Massage carotidien", "Défibrillation asynchrone", "Coronarographie seule")))
C(Carte("v70-236-05", "236-05", "etiologies", "Bradycardie", "unique", 5,
    "Bradycardie et hypothermie à 29 °C : traitement principal ?",
    ["Réchauffement"],
    ["Onde J d’Osborn", "Mouvements doux"],
    "Étiologie",
    "La bradycardie hypothermique répond mal à l’atropine : réchauffer.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Réchauffement", "Isoprénaline seule", "Pacemaker", "Bêtabloquant")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-236-06", "236-05", "signes", "Bradycardie", "unique", 4,
    "BAV complet : quel aspect du QRS est le plus inquiétant ?",
    ["QRS large"],
    ["Échappement bas situé", "Syncope"],
    "Sémiologie",
    "QRS larges : échappement infra-hissien instable.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+QRS large", "QRS fin", "QRS microvolté", "QRS avec onde delta")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-236-07", "236-02", "imagerie", "Trouble de conduction", "unique", 6,
    "ECG : bloc de branche droit et axe à −60° : quel bloc associé ?",
    ["Hémibloc antérieur gauche"],
    ["Bloc bifasciculaire", "Syncope suspecte"],
    "Exploration",
    "Une étude électrophysiologique se discute après une syncope.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Hémibloc antérieur gauche", "Hémibloc postérieur gauche", "BAV 1", "Bloc sino-atrial")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-236-08", "236-02", "signes", "Troubles de conduction", "unique", 7,
    "BAV 2 Mobitz 2 : que montre l’ECG ?",
    ["PR fixe, P bloquée soudaine"],
    ["Lésion sous le nœud", "Risque de BAV complet"],
    "Sémiologie",
    "Stimulateur indiqué.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+PR fixe, P bloquée soudaine", "PR croissant", "Absence d’onde P", "QRS de plus en plus larges")))
C(Carte("v70-236-09", "236-02", "signes", "Troubles de conduction", "unique", 7,
    "Bradycardie : quelle maladie infectieuse des tiques donne un BAV réversible ?",
    ["Maladie de Lyme"],
    ["Cardite au stade secondaire", "Ceftriaxone"],
    "Sémiologie",
    "Éviter un stimulateur définitif.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Maladie de Lyme", "Paludisme", "Typhus", "Tularémie")))
C(Carte("v70-236-10", "236-05", "mecanismes", "Bradycardie", "unique", 7,
    "Atropine après transplantation cardiaque : pourquoi est-elle inefficace ?",
    ["Cœur dénervé"],
    ["Plus d’innervation vagale", "Préférer l’isoprénaline"],
    "Mécanisme",
    "Fréquence de repos élevée.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Cœur dénervé", "Allergie croisée", "Foie absent", "Rein unique")))
C(Carte("v70-236-11", "236-05", "etiologies", "Bradycardie", "unique", 7,
    "Collyre pour glaucome responsable de bradycardie : lequel ?",
    ["Timolol"],
    ["Passage systémique", "Bêtabloquant"],
    "Étiologie",
    "Contre-indiqué dans l’asthme.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Timolol", "Latanoprost", "Dorzolamide", "Brinzolamide")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-236-12", "236-01", "mecanismes", "Conduction cardiaque", "unique", 7,
    "BAV complet, échappement à 30/min : quel tissu commande les ventricules ?",
    ["Réseau de Purkinje"],
    ["QRS larges", "Rythme instable"],
    "Mécanisme",
    "Échappement jonctionnel : 40 à 60/min.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Réseau de Purkinje", "Nœud sinusal", "Nœud atrioventriculaire", "Oreillette gauche")))
C(Carte("v70-236-13", "236-01", "mecanismes", "Conduction cardiaque", "unique", 7,
    "Quelle artère irrigue le nœud atrioventriculaire dans 90 % des cas ?",
    ["Coronaire droite"],
    ["Infarctus inférieur", "BAV transitoire"],
    "Anatomie",
    "Bon pronostic, échappement étagé haut.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Coronaire droite", "Interventriculaire antérieure", "Circonflexe", "Diagonale")))
C(Carte("v70-236-14", "236-01", "mecanismes", "Conduction cardiaque", "unique", 7,
    "Quel nerf ralentit la conduction atrioventriculaire ?",
    ["Vague"],
    ["Sommeil, sport d’endurance", "Atropine l’antagonise"],
    "Anatomie",
    "BAV nodal nocturne bénin.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Vague", "Phrénique", "Récurrent sympathique", "Intercostal")))
C(Carte("v70-236-15", "236-03", "etiologies", "Conduction cardiaque", "unique", 7,
    "Uvéite, adénopathies hilaires et BAV : quelle maladie infiltrative ?",
    ["Sarcoïdose"],
    ["TEP et IRM cardiaque", "Corticoïdes"],
    "Étiologie",
    "Défibrillateur souvent discuté.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Sarcoïdose", "Amylose", "Hémochromatose", "Maladie de Fabry")))
C(Carte("v70-236-16", "236-03", "etiologies", "Conduction cardiaque", "unique", 7,
    "Myopathie avec BAV fréquents : laquelle ?",
    ["Steinert"],
    ["Myotonie, cataracte", "ECG annuel"],
    "Étiologie",
    "Prévention de la mort subite.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Steinert", "Myasthénie", "Dermatomyosite", "Myopathie cortisonique")))
C(Carte("v71-236-01", "236-06", "medicaments", "Atropine : dose maximale", "unique", 7,
    "Bradycardie mal tolérée : dose cumulée maximale d’atropine ?",
    ["3 mg"],
    ["Bolus répétés", "Isoprénaline ensuite"],
    "Dose",
    "0,5 mg IV répété toutes les 3 à 5 minutes jusqu’à 3 mg. Si échec : isoprénaline ou adrénaline, puis entraînement électrosystolique.",
    ("ERC, 2021", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+3 mg", "0,5 mg", "10 mg", "30 mg")))
C(Carte("v71-236-02", "236-06", "medicaments", "Dose d’atropine", "unique", 5,
    "Quelle est la première dose d’atropine dans une bradycardie mal tolérée ?",
    ["0,5 mg IV"],
    ["À répéter", "Maximum 3 mg"],
    "Dose",
    "Une dose trop petite peut ralentir le cœur.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+0,5 mg IV", "5 mg IV", "0,01 mg IV", "10 mg IV")))
C(Carte("v71-236-03", "236-06", "medicaments", "Bloc sourd à l’atropine", "unique", 7,
    "Pourquoi l’atropine échoue-t-elle dans un bloc infrahissien ?",
    ["Pas d’action sous le nœud"],
    ["Effet sur les blocs nodaux", "QRS larges"],
    "Raison",
    "On passe à l’isoprénaline ou à l’entraînement électrique.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Pas d’action sous le nœud", "Demi-vie trop courte", "Dose limitée", "Résistance acquise")))
C(Carte("v71-236-04", "236-06", "medicaments", "Entraînement du cœur", "unique", 5,
    "Quel geste temporaire relaie l’atropine dans une bradycardie grave ?",
    ["Stimulation transcutanée"],
    ["Patchs", "Sédation"],
    "Geste",
    "Elle fait attendre la sonde endocavitaire.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Stimulation transcutanée", "Choc électrique", "Massage du sinus", "Manœuvre de Valsalva")))
C(Carte("v71-236-05", "236-02", "maladies", "Chute sans prévenir", "unique", 5,
    "Quel syndrome est une syncope brutale par bloc cardiaque ?",
    ["Syndrome d’Adams-Stokes"],
    ["À l’emporte-pièce", "Reprise immédiate"],
    "Syndrome",
    "Le stimulateur supprime les malaises.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Syndrome d’Adams-Stokes", "Syndrome de Wolff-Parkinson-White", "Syndrome de Brugada", "Syndrome de Dressler")))
C(Carte("v71-236-06", "236-02", "germes", "Tique et cœur", "unique", 5,
    "Quelle maladie transmise par une tique ralentit le cœur ?",
    ["Maladie de Lyme"],
    ["BAV réversible", "Ceftriaxone"],
    "Maladie",
    "Un stimulateur provisoire suffit en général.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Maladie de Lyme", "Fièvre boutonneuse", "Tularémie", "Babésiose")))
C(Carte("v71-236-07", "236-02", "imagerie", "P et QRS divorcés", "unique", 4,
    "Que voit-on à l’ECG d’un bloc du troisième degré ?",
    ["Dissociation complète"],
    ["P plus nombreuses que les QRS", "Régulières chacune"],
    "Aspect",
    "L’échappement est lent, d’autant plus qu’il est bas situé.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Dissociation complète", "PR fixe et long", "Allongement progressif du PR", "Onde delta")))
C(Carte("v71-236-08", "236-02", "imagerie", "P qui saute", "unique", 6,
    "Que vaut l’intervalle PR avant l’onde P bloquée d’un Mobitz II ?",
    ["PR fixe"],
    ["Blocage soudain", "Stimulateur"],
    "Intervalle",
    "C’est ce qui le distingue du Wenckebach.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+PR fixe", "PR qui s’allonge", "PR nul", "PR qui raccourcit")))
C(Carte("v71-236-09", "236-06", "medicaments", "Nerf vague bloqué", "unique", 3,
    "Quel médicament lève l’effet du nerf vague sur le cœur ?",
    ["Atropine"],
    ["0,5 mg répétés", "Mydriase et bouche sèche"],
    "Médicament",
    "Elle est inutile si le bloc siège sous le faisceau de His.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Atropine", "Adénosine", "Digoxine", "Amiodarone")))
C(Carte("v71-236-10", "236-02", "imagerie", "Axe très à gauche", "unique", 5,
    "Quelle anomalie dévie l’axe au-delà de -30° avec des QRS presque fins ?",
    ["Hémibloc antérieur gauche"],
    ["qR en DI et aVL", "Bloc bifasciculaire"],
    "Anomalie",
    "Une syncope sur ce tracé fait craindre un BAV complet.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Hémibloc antérieur gauche", "Hémibloc postérieur gauche", "Bloc du faisceau de His", "Bloc sino-auriculaire")))
C(Carte("v71-236-11", "236-05", "medicaments", "En attendant la sonde", "unique", 2,
    "Bloc complet mal toléré, atropine sans effet : que perfuser avant l’entraînement ?",
    ["Isoprénaline IV"],
    ["Bêta-agoniste", "Seringue électrique"],
    "Médicament",
    "Elle attend la pose de la sonde.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Isoprénaline IV", "Amiodarone", "Bisoprolol", "Vérapamil")))
C(Carte("v71-236-12", "236-05", "etiologies", "Un cœur de champion", "unique", 1,
    "Pouls à 42/min découvert par hasard, ECG sinusal : quel terrain rassure ?",
    ["Sportif entraîné"],
    ["Asymptomatique", "Tonus vagal"],
    "Situation",
    "Le pouls accélère normalement à l’effort.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Sportif entraîné", "Coronarien opéré", "Patient sous digoxine", "Hypothyroïdien")))
C(Carte("v71-236-13", "236-05", "medicaments", "Contourner le récepteur bloqué", "unique", 2,
    "Propranolol en excès, 35/min, atropine inefficace : quel antidote ?",
    ["Glucagon"],
    ["Hausse de l’AMP cyclique", "Vomissements"],
    "Antidote",
    "Il élève l’AMP cyclique sans passer par le récepteur.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Glucagon", "Naloxone", "Flumazénil", "Vitamine K")))
C(Carte("v71-236-14", "236-05", "medicaments", "Froid et lent", "unique", 1,
    "Noyé sorti de l’eau à 28 °C, 38/min : par quoi traiter la bradycardie ?",
    ["Réchauffement"],
    ["Mobiliser avec douceur", "Onde J"],
    "Traitement",
    "Mobilisé brutalement, le cœur peut fibriller.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Réchauffement", "Atropine répétée", "Pacemaker définitif", "Salbutamol")))
C(Carte("v71-236-15", "236-05", "medicaments", "Deux gouttes par jour", "unique", 2,
    "Glaucome traité, pouls à 40/min : quel principe actif du collyre chercher ?",
    ["Timolol"],
    ["Bêtabloquant", "Passage systémique"],
    "Médicament",
    "Il passe dans le sang par les voies lacrymales.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Timolol", "Latanoprost", "Brimonidine", "Dorzolamide")))
C(Carte("v71-236-16", "236-05", "mecanismes", "Un greffon sans fils", "unique", 3,
    "Greffé, pouls à 45/min : pourquoi l’atropine ne marche-t-elle pas ?",
    ["Cœur dénervé"],
    ["Pas de nerf vague", "Isoprénaline efficace"],
    "Mécanisme",
    "L’isoprénaline reste efficace.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Cœur dénervé", "Récepteurs saturés", "Foie insuffisant", "Allergie croisée")))
C(Carte("v71-236-17", "236-02", "seuils", "Un grand carreau dépassé", "unique", 1,
    "Espace PR : à partir de quelle mesure parle-t-on d’allongement ?",
    ["> 200 ms"],
    ["Conduction constante", "Aucune onde P bloquée"],
    "Mesure",
    "Chaque onde P reste suivie d’un QRS dans le premier degré.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+> 200 ms", "> 120 ms", "> 320 ms", "> 440 ms")))
C(Carte("v71-236-18", "236-03", "maladies", "Un poumon, un œil, un cœur", "unique", 7,
    "Bloc de haut degré à 38 ans, ganglions médiastinaux symétriques : quelle maladie ?",
    ["Une sarcoïdose"],
    ["Granulome sans nécrose", "TEP cardiaque"],
    "Maladie",
    "L’atteinte cardiaque justifie une corticothérapie.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Une sarcoïdose", "Une amylose", "Une maladie de Lyme", "Une tuberculose")))
C(Carte("v71-236-19", "236-03", "maladies", "La poigne qui colle", "unique", 7,
    "Myotonie, calvitie frontale et PR long : quelle maladie neuromusculaire ?",
    ["La maladie de Steinert"],
    ["Expansion CTG", "ECG annuel"],
    "Maladie",
    "La mort subite rythmique impose un suivi cardiologique.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+La maladie de Steinert", "La maladie de Duchenne", "La maladie de Charcot", "La maladie de Pompe")))
C(Carte("v71-236-20", "236-05", "signes", "L’atropine répond", "unique", 7,
    "BAV corrigé par l’atropine : où siège le bloc ?",
    ["Un BAV nodal"],
    ["QRS fins", "Infarctus inférieur"],
    "Siège",
    "Plus bas, l’atropine n’agit guère.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Un BAV nodal", "Un BAV infrahissien", "Un bloc de branche", "Un bloc sino-auriculaire")))
C(Carte("v71-236-21", "236-07", "imagerie", "L’intervalle HV", "unique", 6,
    "Quel examen mesure la conduction sous le nœud atrioventriculaire ?",
    ["Exploration électrophysiologique"],
    ["Sonde près du faisceau de His", "HV ≥ 70 ms"],
    "Examen",
    "Un HV très allongé fait poser un stimulateur.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Exploration électrophysiologique", "Épreuve d’effort", "Échographie transœsophagienne", "Test d’inclinaison")))
C(Carte("v71-236-22", "236-07", "medicaments", "Pas avant cet âge", "unique", 6,
    "Asystoles vasovagales répétées et traumatisantes : stimulateur envisageable après quel âge ?",
    ["40 ans"],
    ["Pauses prouvées", "Mesures simples en échec"],
    "Âge",
    "Boire, saler et s’allonger restent la base.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+40 ans", "18 ans", "25 ans", "30 ans")))
C(Carte("v71-236-23", "236-01", "mecanismes", "Une artère de la face inférieure", "unique", 7,
    "BAV au cours d’un infarctus inférieur : quelle artère est en cause ?",
    ["Coronaire droite"],
    ["Réversible en quelques jours", "Dominance"],
    "Artère",
    "Un bloc sur infarctus antérieur est de bien plus mauvais pronostic.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Coronaire droite", "Interventriculaire antérieure", "Première diagonale", "Artère du cône seule")))
C(Carte("v71-236-24", "236-01", "mecanismes", "Un frein venu du cou", "unique", 7,
    "Bloc du premier degré du sportif : quel nerf en est responsable ?",
    ["Vague"],
    ["Repos", "Disparaît à l’effort"],
    "Nerf",
    "L’atropine et la course normalisent la conduction.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Vague", "Phrénique", "Récurrent", "Splanchnique")))
C(Carte("v71-236-25", "236-06", "medicaments", "Un plafond à respecter", "unique", 7,
    "Atropine par bolus de 0,5 mg : à quel total s’arrêter ?",
    ["3 mg"],
    ["Toutes les trois à cinq minutes", "Isoprénaline ensuite"],
    "Total",
    "Au-delà, le blocage vagal est complet et rien de plus n’est gagné.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+3 mg", "1 mg", "10 mg", "30 mg")))
C(Carte("v71-236-26", "236-06", "mecanismes", "Un frein sans pédale", "unique", 7,
    "BAV à QRS larges : pourquoi passer directement à l’isoprénaline ?",
    ["Pas d’action sous le nœud"],
    ["Bloc infrahissien", "Atropine"],
    "Raison",
    "L’innervation vagale s’arrête au-dessus du faisceau de His.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Pas d’action sous le nœud", "Risque de convulsions", "Délai d’une heure", "Allergie croisée")))
C(Carte("v71-236-27", "236-01", "mecanismes", "Un relais de secours", "unique", 7,
    "BAV complet à QRS larges : d’où part l’échappement ?",
    ["Réseau de Purkinje"],
    ["Rythme lent et instable", "Stimulateur"],
    "Origine",
    "Un échappement jonctionnel est plus rapide et à QRS fins.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Réseau de Purkinje", "Nœud sinusal", "Oreillette gauche", "Sinus coronaire")))
C(Carte("v71-236-28", "236-05", "etiologies", "Du jaune dans la vue", "unique", 5,
    "Bradycardie, nausées, vision jaune : quel médicament suspecter ?",
    ["Digoxine"],
    ["Insuffisance rénale", "Kaliémie"],
    "Médicament",
    "Un antidote existe : les fragments Fab.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Digoxine", "Lévothyroxine", "Salbutamol", "Atropine")))
C(Carte("v71-236-29", "236-05", "signes", "Un tracé qui s’arrête", "unique", 5,
    "Bradycardie : quelle anomalie du scope impose d’agir sans délai ?",
    ["Pauses longues symptomatiques"],
    ["Risque d’asystolie", "Stimulation"],
    "Anomalie",
    "Atropine, isoprénaline ou électrodes externes selon le contexte.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Pauses longues symptomatiques", "Arythmie sinusale respiratoire", "Bloc de branche isolé", "Extrasystole auriculaire")))
C(Carte("v71-236-30", "236-05", "imagerie", "La nuit d’un triathlète", "unique", 5,
    "Holter d’un jeune sportif : quel bloc nocturne peut être physiologique ?",
    ["Un BAV Mobitz I"],
    ["Tonus vagal", "Disparaît à l’effort"],
    "Bloc",
    "PR qui s’allonge puis onde P bloquée.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Un BAV Mobitz I", "Un BAV Mobitz II", "Un BAV complet", "Un bloc alternant")))
C(Carte("v71-236-31", "236-05", "biologie", "Un potassium qui freine", "unique", 5,
    "Bradycardie à QRS larges chez un dialysé : quelle cause réversible ?",
    ["Hyperkaliémie"],
    ["Calcium intraveineux", "Séance manquée"],
    "Cause",
    "Le calcium protège le myocarde en quelques minutes.",
    ("ESC 2021 Guidelines on cardiac pacing and cardiac resynchronization therapy. Eur Heart J 2021;42:3427-520", "https://doi.org/10.1093/eurheartj/ehab364"), saisie=unique("+Hyperkaliémie", "Hypothermie", "Hyponatrémie", "Hypercalcémie")))
C(Carte("v71-236-32", "236-02", "signes", "Un cœur qui ne suit pas", "unique", 5,
    "Dysfonction sinusale : comment nomme-t-on l’absence d’accélération à l’effort ?",
    ["Incompétence chronotrope"],
    ["Dyspnée dans l’escalier", "Épreuve d’effort"],
    "Terme",
    "Une bradycardie sinusale isolée du sportif n’est pas une maladie.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Incompétence chronotrope", "Dissociation isorythmique", "Tachycardie sinusale", "Bloc fonctionnel")))
C(Carte("v71-236-33", "236-02", "imagerie", "Une fois par mois à peine", "unique", 5,
    "Syncopes rares et récidivantes : quel examen de rythme est adapté ?",
    ["Un Holter implantable"],
    ["Des mois d’enregistrement", "Sous la peau"],
    "Examen",
    "Des malaises quotidiens relèvent du Holter externe.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Un Holter implantable", "Un Holter de 24 heures", "Un ECG d’effort", "Une oxymétrie")))
C(Carte("v71-236-34", "236-02", "signes", "Le cerveau manque de débit", "unique", 5,
    "Bradycardie du sujet âgé : quelle manifestation trompeuse n’évoque pas le cœur ?",
    ["Des troubles cognitifs"],
    ["Asthénie", "Pouls à prendre"],
    "Manifestation",
    "Une insuffisance cardiaque peut aussi en être le signe.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Des troubles cognitifs", "Une fièvre", "Une diarrhée", "Un prurit")))
C(Carte("v71-236-35", "236-03", "etiologies", "L’usure du câblage", "unique", 6,
    "BAV complet à 82 ans sans infarctus ni médicament : quelle cause la plus probable ?",
    ["Une dégénérescence fibreuse"],
    ["Maladie de Lenègre", "Âge"],
    "Cause",
    "Une hyperkaliémie se vérifie toujours.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 236", "https://www.sfcardio.fr"), saisie=unique("+Une dégénérescence fibreuse", "Une maladie de Lyme", "Une sarcoïdose", "Une endocardite")))
