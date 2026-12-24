"""Item 107 · Mouvements anormaux."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr")

LOT = Lot(items=[107], theme={107: "neuro"}, icone={107: "motor"}, etiquette={107: "Mouvements anormaux"})
C = LOT.cartes.append

C(Carte("mvta-semio", "107-01", "signes", "Sémiologie des mouvements anormaux", "match", 2,
    "Associez chaque mouvement anormal à sa description.",
    ["Chorée → brusque, irrégulier, imprévisible"],
    ["Myoclonie", "Dystonie"],
    "Rythme et prévisibilité",
    "Tremblement : oscillation rythmique d’un segment autour de sa position d’équilibre. Chorée : mouvements brusques, irréguliers, imprévisibles, de grande amplitude, passant d’un segment à l’autre. Myoclonie : secousse musculaire brève, involontaire, en éclair (positive, ou négative comme l’astérixis). Dystonie : contraction musculaire soutenue entraînant torsion et posture anormale (crampe de l’écrivain, torticolis). Tic : mouvement bref, stéréotypé, précédé d’une envie irrépressible, contrôlable transitoirement.",
    CEN, saisie=appariement(("Tremblement", "Oscillation rythmique"), ("Chorée", "Brusque, irrégulier, imprévisible"), ("Myoclonie", "Secousse brève en éclair"), ("Dystonie", "Contraction soutenue, posture tordue"), ("Tic", "Stéréotypé, contrôlable transitoirement"))))
C(Carte("mvta-dystonie", "107-01", "signes", "Dystonies focales", "multi", 2,
    "Quelles sont des dystonies focales ?",
    ["Torticolis spasmodique"],
    ["Tâche spécifique", "Paupières"],
    "Posture soutenue",
    "Dystonies focales de l’adulte : torticolis spasmodique (cervicale, la plus fréquente), blépharospasme (fermeture involontaire des paupières), crampe de l’écrivain (dystonie de fonction, déclenchée par une tâche), dystonie oromandibulaire, dysphonie spasmodique. Traitement de référence : injections de toxine botulique. Le geste antagoniste (toucher le menton) atténue souvent le torticolis. L’hémiballisme est un mouvement balistique proximal, pas une dystonie.",
    CEN, saisie=multiple("+Torticolis spasmodique", "+Blépharospasme", "+Crampe de l’écrivain", "Hémiballisme", "Astérixis")))
C(Carte("mvta-asterixis", "107-01", "signes", "Astérixis", "single", 2,
    "Astérixis : quel type de mouvement anormal ?",
    ["Myoclonie négative"],
    ["Bras tendus", "Encéphalopathie"],
    "Perte brève du tonus",
    "L’astérixis (flapping tremor) est une myoclonie négative : interruption brève du tonus postural, visible bras tendus poignets en extension. Causes : encéphalopathie hépatique, insuffisance rénale (urémie), hypercapnie, certains médicaments (anticonvulsivants). Ce n’est pas un tremblement, malgré son nom anglais.",
    CEN, saisie=unique("+Myoclonie négative", "Tremblement de repos", "Chorée généralisée du membre", "Dystonie")))
C(Carte("mvta-tremblement", "107-02", "etiologies", "Causes de tremblement selon le type", "sort", 2,
    "Classez chaque cause selon le tremblement qu’elle donne.",
    ["Repos : maladie de Parkinson"],
    ["Tremblement essentiel", "Hyperthyroïdie"],
    "Repos ou action",
    "Tremblement de repos (disparaît au mouvement, lent 4-6 Hz, asymétrique) : maladie de Parkinson, syndromes parkinsoniens médicamenteux (neuroleptiques). Tremblement d’action (postural ou intentionnel) : tremblement essentiel (postural, bilatéral, antécédents familiaux, amélioré par l’alcool), tremblement physiologique exagéré (hyperthyroïdie, anxiété, caféine, sevrage alcoolique, hypoglycémie, β-mimétiques, valproate, lithium), tremblement cérébelleux intentionnel (sclérose en plaques, lésion cérébelleuse).",
    CEN, saisie=tri("Repos", "Action", a=["Maladie de Parkinson", "Parkinsonisme aux neuroleptiques"], b=["Tremblement essentiel", "Hyperthyroïdie", "Lésion cérébelleuse", "Lithium"])))
C(Carte("mvta-essentiel", "107-02", "maladies", "Tremblement essentiel", "multi", 2,
    "Caractéristiques du tremblement essentiel ?",
    ["Postural et d’action"],
    ["Symétrie", "Transmission"],
    "Amélioré par l’alcool",
    "Tremblement essentiel : cause la plus fréquente de tremblement, postural et d’action, bilatéral et assez symétrique des membres supérieurs, pouvant toucher la tête (oui-oui ou non-non) et la voix ; histoire familiale fréquente (transmission autosomique dominante) ; amélioré transitoirement par l’alcool ; examen neurologique sans autre anomalie. Traitement si gênant : propranolol ou primidone. Il ne donne ni akinésie ni rigidité.",
    CEN, saisie=multiple("+Postural et d’action", "+Bilatéral", "+Histoire familiale fréquente", "Disparaît au maintien d’attitude", "Rigidité associée")))
C(Carte("mvta-medicaments", "107-03", "medicaments", "Mouvements anormaux médicamenteux", "match", 3,
    "Associez chaque médicament au mouvement anormal qu’il induit.",
    ["Lithium → tremblement d’action"],
    ["Neuroleptique", "L-dopa"],
    "Iatrogénie",
    "Neuroleptiques et antiémétiques antidopaminergiques (métoclopramide, métopimazine) : syndrome parkinsonien, dystonie aiguë (crise oculogyre, trismus, torticolis) dans les premiers jours, dyskinésies tardives après des mois. L-dopa : dyskinésies de milieu de dose (choréiques). Lithium, valproate, β2-mimétiques, ciclosporine, amiodarone, hormones thyroïdiennes : tremblement d’action. Morphiniques, prégabaline, gabapentine, céphalosporines (insuffisant rénal) : myoclonies.",
    CEN, saisie=appariement(("Métoclopramide", "Dystonie aiguë"), ("L-dopa au long cours", "Dyskinésies choréiques"), ("Lithium", "Tremblement d’action"), ("Morphiniques en surdosage", "Myoclonies"))))
C(Carte("mvta-dystonie-aigue", "107-03", "complications", "Dystonie aiguë aux neuroleptiques", "single", 3,
    "Crise oculogyre après métoclopramide : traitement ?",
    ["Anticholinergique injectable"],
    ["Dystonie aiguë", "Antidopaminergique"],
    "Tropatépine",
    "La dystonie aiguë (crise oculogyre, trismus, protrusion de langue, torticolis) survient dans les heures ou jours suivant un antidopaminergique (neuroleptique, métoclopramide), surtout chez le sujet jeune. Traitement : arrêt du médicament et anticholinergique injectable (tropatépine), efficace en quelques minutes. Les benzodiazépines sont une alternative. La L-dopa n’est pas le traitement.",
    CEN, saisie=unique("+Anticholinergique IM", "L-dopa orale", "Halopéridol", "Propranolol")))
C(Carte("mvta-video", "107-04", "signes", "Reconnaître un mouvement anormal sur vidéo", "single", 3,
    "Main posée qui « émiette du pain », calme dès le geste : quel mouvement ?",
    ["Tremblement de repos"],
    ["Repos", "Disparaît à l’action"],
    "Émiettement",
    "Sur vidéo : tremblement de repos parkinsonien, lent, du pouce et des doigts (émiettement du pain, comptage de monnaie), qui disparaît au mouvement volontaire et augmente au calcul mental ; souvent unilatéral au début. Tremblement postural : bras tendus. Tremblement intentionnel : épreuve doigt-nez, majoré à l’approche de la cible. Chorée : mouvements désordonnés, imprévisibles, de la face et des membres, démarche dansante.",
    CEN, saisie=unique("+Tremblement de repos", "Tremblement d’attitude", "Myoclonie", "Chorée")))
C(Carte("mvta-intentionnel", "107-04", "signes", "Tremblement cérébelleux", "single", 2,
    "Tremblement majoré à l’approche de la cible au doigt-nez ?",
    ["Tremblement intentionnel cérébelleux"],
    ["Doigt-nez", "Cible"],
    "Cervelet",
    "Le tremblement intentionnel (cinétique terminal) augmente à l’approche de la cible lors de l’épreuve doigt-nez ; il traduit une atteinte cérébelleuse ou de ses voies (sclérose en plaques, AVC cérébelleux, alcool, tumeur). Il s’associe souvent à une dysmétrie, une adiadococinésie et une ataxie cérébelleuse.",
    CEN, saisie=unique("+Tremblement intentionnel cérébelleux", "Tremblement de repos parkinsonien", "Tremblement essentiel postural", "Astérixis")))
C(Carte("mvta-huntington", "107-05", "maladies", "Maladie de Huntington", "multi", 3,
    "Signes de la maladie de Huntington ?",
    ["Chorée"],
    ["Troubles cognitifs", "Troubles psychiatriques"],
    "Triade",
    "Maladie de Huntington : maladie neurodégénérative autosomique dominante (expansion de triplets CAG du gène HTT, chromosome 4, phénomène d’anticipation), début vers 35-45 ans. Triade : mouvements choréiques, troubles cognitifs (syndrome dysexécutif évoluant vers une démence sous-corticale), troubles psychiatriques (dépression, irritabilité, risque suicidaire). IRM : atrophie des noyaux caudés. Le test génétique présymptomatique se fait dans un cadre pluridisciplinaire encadré.",
    CEN, saisie=multiple("+Mouvements choréiques", "+Syndrome dysexécutif", "+Dépression, irritabilité", "Transmission récessive liée à l’X", "Tremblement de repos isolé")))
C(Carte("mvta-hunt-genetique", "107-05", "mecanismes", "Génétique de la maladie de Huntington", "single", 3,
    "Mode de transmission de la maladie de Huntington ?",
    ["Autosomique dominant"],
    ["Triplets CAG", "Anticipation"],
    "Gène HTT",
    "Transmission autosomique dominante, pénétrance complète au-delà de 40 répétitions CAG ; anticipation surtout en cas de transmission paternelle (formes juvéniles rigides, variant de Westphal). Le diagnostic présymptomatique chez un apparenté majeur se fait dans un centre agréé, avec consultations multidisciplinaires et délai de réflexion.",
    CEN, saisie=unique("+Autosomique dominant", "Autosomique récessif", "Lié à l’X", "Mitochondrial")))
C(Carte("mvta-tics", "107-06", "signes", "Expression des tics", "multi", 2,
    "Caractéristiques des tics ?",
    ["Envie irrépressible préalable"],
    ["Suppression volontaire", "Enfance"],
    "Gilles de la Tourette",
    "Tics : mouvements (tics moteurs) ou sons (tics vocaux : raclement de gorge, reniflement, cris, coprolalie) brefs, stéréotypés, répétitifs, précédés d’une sensation prémonitoire et d’une envie irrépressible, contrôlables transitoirement au prix d’une tension, majorés par le stress et la fatigue, diminués par la concentration, persistant parfois pendant le sommeil. Début dans l’enfance (6-7 ans), garçons plus touchés. Syndrome de Gilles de la Tourette : tics moteurs multiples et au moins un tic vocal depuis plus d’un an, début avant 18 ans ; comorbidités TDAH et TOC.",
    CEN, saisie=multiple("+Sensation prémonitoire", "+Contrôlables transitoirement", "+Début dans l’enfance", "Absents en journée", "Imprévisibles et non stéréotypés")))
C(Carte("mvta-tourette", "107-06", "maladies", "Syndrome de Gilles de la Tourette", "single", 3,
    "Tourette : association nécessaire au diagnostic ?",
    ["Tics moteurs et au moins un vocal"],
    ["Plus d’un an", "Avant 18 ans"],
    "DSM-5",
    "Syndrome de Gilles de la Tourette (DSM-5) : tics moteurs multiples et au moins un tic vocal, pas forcément simultanés, évoluant depuis plus d’un an, débutant avant 18 ans, non liés à une substance. La coprolalie est rare (10-15 %) et non nécessaire. Comorbidités : TDAH, TOC, anxiété. Prise en charge : information, thérapie comportementale (inversion d’habitude), voire antipsychotique (aripiprazole) si gêne majeure.",
    CEN, saisie=unique("+Tics moteurs et au moins un vocal", "Coprolalie", "Tics moteurs isolés depuis 3 mois", "Début après 30 ans")))
C(Carte("mvta-dyskinesies", "107-07", "complications", "Formes de dyskinésies", "sort", 3,
    "Classez chaque dyskinésie selon sa cause.",
    ["L-dopa : dyskinésies de milieu de dose"],
    ["Neuroleptique", "Bucco-linguo-faciales"],
    "L-dopa ou neuroleptique",
    "Dyskinésies induites par la L-dopa (maladie de Parkinson évoluée) : de milieu de dose (choréiques, au pic plasmatique) et biphasiques (début et fin de dose), avec dystonies de fin de dose (« off » du petit matin, pied en varus). Dyskinésies tardives aux neuroleptiques (et métoclopramide) : mouvements bucco-linguo-faciaux de mâchonnement, apparaissant après des mois, parfois irréversibles, aggravés par l’arrêt brutal ; prévention par la plus faible dose et durée.",
    CEN, saisie=tri("L-dopa", "Neuroleptique", a=["Dyskinésies de milieu de dose", "Dyskinésies biphasiques", "Dystonie du petit matin"], b=["Mâchonnement bucco-linguo-facial", "Apparition après des mois", "Possiblement irréversibles"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "mvta-huntington": "edn-107-05-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("mvta-o-tic1", "107-06", "signes", "Caractéristiques des tics", "truefalse", 3,
    "Tics : vrai ou faux ?",
    ["Évaluer"],
    ["Enfant", "Contrôle"],
    "Clinique",
    "Tics : mouvements ou sons brefs, répétitifs, précédés d’une sensation prémonitoire, contrôlables transitoirement ; majorés par le stress et la fatigue, diminués par la concentration ; persistent parfois pendant le sommeil ; début vers 6-7 ans.",
    CEN, saisie=vrai_faux("V Majorés par le stress | Diminués par le stress", "V Diminués par la concentration | Majorés par la concentration", "V Début vers 6-7 ans | Début vers 40 ans", "V Contrôle volontaire transitoire | Contrôle volontaire inefficace")))
C(Carte("mvta-o-tic2", "107-06", "maladies", "Syndrome de Gilles de la Tourette", "unique", 3,
    "Tics moteurs multiples et tic vocal depuis plus d’un an : diagnostic ?",
    ["Syndrome de Gilles de la Tourette"],
    ["Raclement", "Chronique"],
    "Vocal",
    "Syndrome de Gilles de la Tourette : tics moteurs multiples et au moins un tic vocal (raclement de gorge, reniflement, rarement coprolalie), évoluant depuis plus d’un an, début avant 18 ans ; comorbidités fréquentes : TDAH, TOC.",
    CEN, saisie=unique("+Syndrome de Gilles de la Tourette", "Chorée de Sydenham post-streptococcique", "Épilepsie myoclonique", "Dystonie primaire")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("mvta-i-med1", "107-03", "medicaments", "Mouvements anormaux iatrogènes", "match", 5,
    "Médicament et mouvement anormal : appariez.",
    ["Appariement"],
    ["Iatrogène", "Dopamine"],
    "Médicaments",
    "Antipsychotiques au long cours : dyskinésies tardives après des mois. Lévodopa : dyskinésies de milieu de dose. Métoclopramide (antiémétique antidopaminergique) : dystonie aiguë, crise oculogyre. Valproate : tremblement d’attitude. Neuroleptiques : syndrome parkinsonien.",
    CEN, saisie=appariement(("Lévodopa", "Dyskinésies de milieu de dose"), ("Métoclopramide", "Crise oculogyre"), ("Valproate", "Tremblement d’attitude"), ("Antipsychotique au long cours", "Dyskinésies tardives"))))
C(Carte("mvta-i-med2", "107-03", "prises-en-charge", "Dystonie aiguë iatrogène", "unique", 5,
    "Dystonie aiguë au métoclopramide : traitement ?",
    ["Anticholinergique injectable"],
    ["Quelques minutes", "Antiémétique"],
    "Dystonie",
    "Dystonie aiguë (torticolis, crise oculogyre, trismus) dans les heures suivant un neuroleptique ou un antiémétique antidopaminergique : arrêt du médicament et anticholinergique injectable (tropatépine, bipéridène), efficace en quelques minutes.",
    CEN, saisie=unique("+Anticholinergique injectable", "Lévodopa per os", "Benzodiazépine au long cours", "Halopéridol intramusculaire")))
C(Carte("mvta-i-med3", "107-03", "medicaments", "Parkinsonisme iatrogène", "multiple", 4,
    "Syndrome parkinsonien iatrogène : médicaments en cause ?",
    ["Halopéridol", "Métoclopramide", "Métopimazine", "Flunarizine"],
    ["Antidopaminergique", "Symétrique"],
    "Iatrogène",
    "Syndrome parkinsonien iatrogène (souvent symétrique, akinéto-hypertonique) : neuroleptiques, antiémétiques antidopaminergiques (métoclopramide, métopimazine), inhibiteurs calciques (flunarizine, cinnarizine). Régresse en semaines à mois après l’arrêt.",
    CEN, saisie=multiple("+Halopéridol", "+Métoclopramide", "+Métopimazine", "+Flunarizine", "Dompéridone à dose usuelle", "Paracétamol")))
C(Carte("mvta-i-dsc1", "107-01", "signes", "Mouvements anormaux : définitions", "match", 4,
    "Mouvement anormal et définition : appariez.",
    ["Appariement"],
    ["Hyperkinétique", "Description"],
    "Sémiologie",
    "Tremblement : oscillation rythmique d’un segment autour de sa position d’équilibre. Dystonie : contraction soutenue entraînant torsion et posture anormale. Tic : précédé d’une envie irrépressible, contrôlable transitoirement. Hémiballisme : mouvement balistique proximal, ample. Myoclonie : secousse brève, involontaire.",
    CEN, saisie=appariement(("Tremblement", "Oscillation rythmique"), ("Dystonie", "Contraction soutenue avec torsion"), ("Tic", "Envie irrépressible préalable"), ("Hémiballisme", "Mouvement ample proximal"), ("Myoclonie", "Secousse brève"))))
C(Carte("mvta-i-dsc2", "107-01", "maladies", "Dystonies focales de l’adulte", "multiple", 4,
    "Dystonies focales de l’adulte ?",
    ["Crampe de l’écrivain", "Torticolis spasmodique", "Blépharospasme", "Dysphonie spasmodique"],
    ["Toxine botulique", "Focal"],
    "Focales",
    "Dystonies focales de l’adulte : crampe de l’écrivain, torticolis spasmodique, blépharospasme, dysphonie spasmodique ; traitement par toxine botulique. L’hémispasme facial n’est pas une dystonie (atteinte périphérique du nerf facial).",
    CEN, saisie=multiple("+Crampe de l’écrivain", "+Torticolis spasmodique", "+Blépharospasme", "+Dysphonie spasmodique", "Hémispasme facial", "Tremblement essentiel")))
C(Carte("mvta-i-dsc3", "107-01", "signes", "Tremblement d’attitude", "unique", 4,
    "Tremblement visible bras tendus, poignets en extension ?",
    ["Tremblement postural"],
    ["Essentiel", "Maintien"],
    "Posture",
    "Le tremblement d’attitude (postural) apparaît au maintien d’une posture, visible bras tendus poignets en extension : tremblement essentiel, physiologique exagéré, iatrogène, thyrotoxicose. Le tremblement de repos disparaît au mouvement (Parkinson).",
    CEN, saisie=unique("+Tremblement postural", "Tremblement de repos", "Tremblement intentionnel", "Astérixis")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("mvta-l-tr1", "107-04", "signes", "Tremblements : reconnaître", "match", 3,
    "Tremblement et circonstance : appariez.",
    ["Appariement"],
    ["Vidéo", "Mouvement"],
    "Tremblements",
    "Tremblement de repos parkinsonien : lent, pouce et doigts (émiettement du pain), disparaît au mouvement volontaire, augmente au calcul mental. Tremblement postural : bras tendus (essentiel). Tremblement intentionnel : majoré à l’approche de la cible lors de l’épreuve doigt-nez ; il traduit une atteinte cérébelleuse.",
    CEN, saisie=appariement(("De repos", "Émiettement du pain"), ("Postural", "Bras tendus"), ("Intentionnel", "Approche de la cible"))))
C(Carte("mvta-l-tr2", "107-04", "signes", "Tremblement parkinsonien", "truefalse", 3,
    "Tremblement de repos : vrai ou faux ?",
    ["Évaluer"],
    ["Vidéo", "Doigts"],
    "Sémiologie",
    "Le tremblement de repos parkinsonien disparaît au mouvement volontaire, augmente au calcul mental et à l’émotion, et est souvent unilatéral au début. Le tremblement intentionnel, majoré à l’approche de la cible, traduit une atteinte cérébelleuse.",
    CEN, saisie=vrai_faux("V Disparaît au mouvement volontaire | Augmente au mouvement volontaire", "V Augmente au calcul mental | Disparaît au calcul mental", "V Intentionnel = cervelet | Intentionnel = noyaux gris")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("mvta-a-tre1", "107-02", "etiologies", "Tremblement : causes", "match", 3,
    "Type de tremblement et cause : appariez.",
    ["Appariement"],
    ["Repos", "Action"],
    "Étiologies",
    "Repos (lent 4-6 Hz, asymétrique) : maladie de Parkinson, syndromes parkinsoniens médicamenteux (plus symétriques). Postural et d’action, assez symétrique des membres supérieurs, pouvant toucher la tête, transmission autosomique dominante : tremblement essentiel. Postural rapide : tremblement physiologique exagéré (hyperthyroïdie, caféine, bêta-2 mimétiques).",
    CEN, saisie=appariement(("Repos lent asymétrique", "Maladie de Parkinson"), ("Postural familial touchant la tête", "Tremblement essentiel"), ("Postural rapide sous bêta-2 mimétique", "Physiologique exagéré"))))
C(Carte("mvta-a-tre2", "107-02", "etiologies", "Tremblement essentiel", "truefalse", 2,
    "Tremblement essentiel : vrai ou faux ?",
    ["Évaluer"],
    ["Familial", "Posture"],
    "Tremblement",
    "Le tremblement essentiel est postural et d’action, assez symétrique des membres supérieurs, pouvant toucher la tête et la voix, souvent familial (transmission autosomique dominante), amélioré par l’alcool.",
    CEN, saisie=vrai_faux("V Postural et d’action | De repos prédominant", "V Peut toucher la tête | Épargne la tête", "V Transmission autosomique dominante | Transmission liée à l’X")))
C(Carte("mvta-a-hun1", "107-05", "maladies", "Maladie de Huntington", "truefalse", 3,
    "Maladie de Huntington : vrai ou faux ?",
    ["Évaluer"],
    ["Chorée", "Triplets"],
    "Huntington",
    "Maladie autosomique dominante par expansion de triplets CAG du gène HTT (pénétrance complète au-delà de 40 répétitions), début vers 35-45 ans : chorée, troubles psychiatriques, syndrome dysexécutif évoluant vers une démence sous-corticale. Le diagnostic présymptomatique chez un apparenté majeur se fait dans un centre agréé, dans un cadre pluridisciplinaire.",
    CEN, saisie=vrai_faux("V Expansion de triplets CAG | Expansion de triplets CGG", "V Début vers 35-45 ans | Début vers 75 ans", "V Présymptomatique en centre agréé | Présymptomatique chez le mineur")))
C(Carte("mvta-a-hun3", "107-05", "seuils", "Pénétrance de Huntington", "unique", 3,
    "Huntington : seuil de répétitions CAG à pénétrance complète ?",
    ["Plus de 40"],
    ["HTT", "Expansion"],
    "Génétique",
    "Au-delà de 40 répétitions CAG du gène HTT, la pénétrance est complète ; entre 36 et 39, elle est incomplète.",
    CEN, saisie=unique("+Plus de 40", "Plus de 10", "Plus de 200", "Plus de 1 000")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("mvta-c-dys1", "107-07", "signes", "Types de dyskinésies", "match", 3,
    "Dyskinésie et contexte : appariez.",
    ["Appariement"],
    ["Neurologie", "Dopamine"],
    "Formes",
    "Dyskinésies de milieu de dose (au pic plasmatique de lévodopa), choréiques, dans la maladie de Parkinson évoluée. Dystonie de fin de dose : pied en varus, douloureuse, le matin. Dyskinésies tardives aux neuroleptiques : bucco-linguo-faciales, aggravées par l’arrêt brutal ; prévention par la plus faible dose.",
    CEN, saisie=appariement(("Pic de dose", "Mouvements choréiques"), ("Fin de dose", "Pied en varus douloureux"), ("Neuroleptiques au long cours", "Dyskinésies bucco-faciales tardives"))))
C(Carte("mvta-c-dys2", "107-07", "medicaments", "Dyskinésies tardives", "truefalse", 3,
    "Dyskinésies tardives aux neuroleptiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Antipsychotiques", "Bouche"],
    "Iatrogénie",
    "Dyskinésies tardives : surtout bucco-linguo-faciales, après une exposition prolongée, aggravées par l’arrêt brutal, souvent persistantes ; prévention par la plus faible dose efficace.",
    CEN, saisie=vrai_faux("V Aggravées par l’arrêt brutal | Guéries par l’arrêt brutal", "V Prévention par la plus faible dose | Prévention par une dose élevée", "V Surtout bucco-linguo-faciales | Surtout des orteils")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-107-01", "107-02", "medicaments", "Tremblement", "unique", 7,
    "Tremblement essentiel : quel traitement en première ligne ?",
    ["Propranolol"],
    ["Ou primidone", "Asthme : contre-indication"],
    "Repère",
    "Alcool : amélioration transitoire.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Propranolol", "Lévodopa", "Halopéridol", "Trihexyphénidyle")))
C(Carte("v70-107-02", "107-06", "signes", "Tics", "unique", 7,
    "Tourette : quelle comorbidité est la plus fréquente ?",
    ["TDAH"],
    ["TOC également", "Début vers 6-7 ans"],
    "Sémiologie",
    "Coprolalie : rare.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+TDAH", "Schizophrénie", "Épilepsie", "Anorexie")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-107-03", "107-05", "signes", "Maladie de Huntington", "unique", 7,
    "Huntington : quelles structures s’atrophient ?",
    ["Noyaux caudés"],
    ["Cornes frontales élargies", "IRM"],
    "Sémiologie",
    "Test génétique encadré.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Noyaux caudés", "Hippocampes", "Thalamus", "Substance noire")))
C(Carte("v71-107-01", "107-02", "medicaments", "Tremblement essentiel et asthme", "unique", 6,
    "Tremblement essentiel gênant chez un asthmatique : quel médicament ?",
    ["Primidone"],
    ["Débuter à très faible dose", "Somnolence"],
    "Traitement",
    "Le propranolol est contre-indiqué dans l’asthme : primidone, en augmentant lentement. Formes sévères : stimulation cérébrale profonde.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Primidone", "Propranolol", "Halopéridol", "Lévodopa")))
C(Carte("v71-107-02", "107-02", "signes", "Alcool et tremblement", "unique", 5,
    "Quel tremblement diminue après un verre d’alcool ?",
    ["Tremblement essentiel"],
    ["Histoire familiale", "Écriture tremblée"],
    "Sémiologie",
    "L’amélioration transitoire par l’alcool est classique, de même que l’atteinte de la tête et de la voix.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Tremblement essentiel", "Tremblement parkinsonien", "Tremblement cérébelleux", "Tremblement de Wilson")))
C(Carte("v71-107-03", "107-02", "etiologies", "Tremblement d’attitude", "unique", 4,
    "Tremblement fin et rapide des mains, amaigrissement, palpitations : quel dosage ?",
    ["TSH"],
    ["Thermophobie", "Attitude"],
    "Biologie",
    "Un tremblement postural récent fait chercher une hyperthyroïdie et un médicament : lithium, valproate, bêta-2-mimétique, antidépresseur.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+TSH", "Cortisol", "Prolactine", "Calcitonine")))
C(Carte("v71-107-04", "107-03", "maladies", "Akathisie", "unique", 5,
    "Impossibilité de rester assis après un neuroleptique : quel effet indésirable ?",
    ["Akathisie"],
    ["Impatience motrice", "Piétinement"],
    "Sémiologie",
    "Besoin irrépressible de bouger avec tension intérieure : réduire la dose, changer de molécule, ou propranolol.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Akathisie", "Catatonie", "Dystonie aiguë", "Myoclonie")))
C(Carte("v71-107-05", "107-01", "signes", "Myoclonies", "unique", 5,
    "Secousses musculaires brusques, brèves, involontaires, type « sursaut » : quel mouvement anormal ?",
    ["Myoclonies"],
    ["Encéphalopathie", "Endormissement"],
    "Sémiologie",
    "Physiologiques à l’endormissement ; pathologiques dans les encéphalopathies métaboliques, l’épilepsie, la maladie de Creutzfeldt-Jakob.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Myoclonies", "Athétose", "Dystonie", "Tremblement")))
C(Carte("v71-107-06", "107-01", "signes", "Hémiballisme", "unique", 7,
    "Mouvements violents de lancer d’un hémicorps : quelle structure est atteinte ?",
    ["Noyau sous-thalamique"],
    ["AVC", "Côté opposé"],
    "Localisation",
    "Hémiballisme : lésion du noyau sous-thalamique controlatéral, le plus souvent vasculaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Noyau sous-thalamique", "Cervelet homolatéral", "Substance noire", "Hippocampe")))
C(Carte("v71-107-07", "107-07", "medicaments", "Dystonie focale", "unique", 6,
    "Torticolis spasmodique ou blépharospasme : quel traitement de référence ?",
    ["Toxine botulique"],
    ["Tous les 3 mois", "Injection locale"],
    "Traitement",
    "Injections dans les muscles atteints, à renouveler environ tous les 3 mois.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Toxine botulique", "Lévodopa", "Baclofène oral", "Carbamazépine")))
C(Carte("v71-107-08", "107-07", "medicaments", "Jambes sans repos", "unique", 6,
    "Syndrome des jambes sans repos : quel dosage demander d’abord ?",
    ["Ferritine"],
    ["Besoin de bouger le soir", "Repos aggravant"],
    "Biologie",
    "Supplémenter en fer si la ferritine est inférieure à 75 µg/L, avant de discuter un agoniste dopaminergique ou un gabapentinoïde.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Ferritine", "Créatine kinase", "Vitamine C", "Magnésium")))
C(Carte("v71-107-09", "107-01", "signes", "Tremblement essentiel", "unique", 5,
    "Tremblement essentiel : quel effet a une petite quantité d’alcool ?",
    ["Il diminue"],
    ["Attitude et action", "Antécédents familiaux"],
    "Effet",
    "L’amélioration par l’alcool est évocatrice, sans être un traitement. Le tremblement est postural, bilatéral, souvent familial.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Il diminue", "Il s’aggrave", "Il devient de repos", "Il gagne les jambes")))
C(Carte("v71-107-10", "107-01", "maladies", "Chorée", "unique", 6,
    "Chorée, troubles psychiques et père mort jeune : quelle maladie ?",
    ["Maladie de Huntington"],
    ["Autosomique dominante", "Triplets CAG"],
    "Maladie",
    "Maladie autosomique dominante à pénétrance complète. Le test prédictif suit une consultation pluridisciplinaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Maladie de Huntington", "Maladie de Wilson", "Maladie de Parkinson", "Chorée de Sydenham")))
C(Carte("v71-107-11", "107-01", "maladies", "Myoclonies", "unique", 6,
    "Astérixis : quel mécanisme musculaire le produit ?",
    ["Chute brève du tonus"],
    ["Mains en extension", "Encéphalopathie"],
    "Mécanisme",
    "C’est une myoclonie négative : le tonus s’interrompt brièvement. Foie, CO2, urée et médicaments en sont les causes.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Chute brève du tonus", "Contraction soutenue", "Oscillation rythmique", "Spasme douloureux")))
C(Carte("v71-107-12", "107-03", "medicaments", "Bouger sans cesse", "unique", 6,
    "Quel effet des neuroleptiques donne une impossibilité de rester en place ?",
    ["Akathisie"],
    ["Impatience motrice", "Risque suicidaire"],
    "Effet",
    "On la prend parfois pour de l’agitation et l’on augmente à tort la dose. Le propranolol aide.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Akathisie", "Dystonie aiguë", "Dyskinésie tardive", "Catatonie")))
C(Carte("v71-107-13", "107-01", "signes", "Bras tendus devant soi", "unique", 1,
    "Maladie essentielle familiale des mains : quel type de tremblement à l’examen ?",
    ["Tremblement postural"],
    ["Maintien d’une attitude", "Verre renversé"],
    "Type",
    "Il est bilatéral et souvent aussi présent à l’action.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Tremblement postural", "Tremblement de repos", "Tremblement intentionnel", "Tremblement palatin")))
C(Carte("v71-107-14", "107-01", "medicaments", "La cible du neurochirurgien", "unique", 3,
    "Stimulation cérébrale profonde d’un parkinsonien : quelle cible habituelle ?",
    ["Noyau sous-thalamique"],
    ["Ballisme si lésion", "Petite lentille profonde"],
    "Cible",
    "Sa lésion vasculaire donne un hémiballisme controlatéral.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Noyau sous-thalamique", "Noyau dentelé", "Noyau rouge", "Noyau caudé")))
C(Carte("v71-107-15", "107-01", "signes", "Un verre pour signer", "unique", 2,
    "Tremblement essentiel et verre de vin : qu’arrive-t-il aux oscillations ?",
    ["Il diminue"],
    ["Effet transitoire", "Risque de dépendance"],
    "Effet",
    "Ce soulagement passager expose à un mésusage.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Il diminue", "Il double", "Il change de côté", "Il devient permanent")))
C(Carte("v71-107-16", "107-01", "mecanismes", "Trop de CAG", "unique", 2,
    "Répétitions CAG sur le chromosome 4 : quelle maladie neurologique ?",
    ["Maladie de Huntington"],
    ["Autosomique dominante", "Anticipation"],
    "Maladie",
    "Le test présymptomatique suit un protocole pluridisciplinaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Maladie de Huntington", "Maladie de Wilson", "Maladie de Charcot", "Maladie de Friedreich")))
C(Carte("v71-107-17", "107-01", "mecanismes", "Les mains lâchent", "unique", 2,
    "Mains en extension qui lâchent par à-coups chez un cirrhotique : que se passe-t-il ?",
    ["Chute brève du tonus"],
    ["Myoclonie négative", "Encéphalopathie"],
    "Mécanisme",
    "On le cherche aussi dans l’hypercapnie et l’urémie.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Chute brève du tonus", "Contraction tétanique", "Décharge corticale", "Spasme en flexion")))
C(Carte("v71-107-18", "107-03", "signes", "Les yeux au plafond", "unique", 2,
    "Métoclopramide : quel mouvement anormal bloque le regard vers le haut ?",
    ["Une crise oculogyre"],
    ["Dystonie aiguë", "Anticholinergique"],
    "Accident",
    "Elle cède en quelques minutes après l’injection.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Une crise oculogyre", "Un nystagmus vertical", "Un ptosis bilatéral", "Une ophtalmoplégie internucléaire")))
C(Carte("v71-107-19", "107-03", "medicaments", "L’autre antivomitif", "unique", 3,
    "Quel antiémétique, donné longtemps à un sujet âgé, crée un syndrome parkinsonien ?",
    ["Métopimazine"],
    ["Blocage dopaminergique", "Arrêt réversible"],
    "Médicament",
    "La flunarizine et le métoclopramide sont aussi en cause.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Métopimazine", "Ondansétron", "Aprépitant", "Scopolamine")))
C(Carte("v71-107-20", "107-03", "signes", "Il danse après son comprimé", "unique", 3,
    "Parkinsonien qui danse deux heures après sa prise : quel mouvement anormal ?",
    ["Des dyskinésies de milieu de dose"],
    ["Pic plasmatique", "Lévodopa"],
    "Mouvement",
    "On fractionne les prises ou on ajoute de l’amantadine.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Des dyskinésies de milieu de dose", "Des dystonies de début de nuit", "Un tremblement de repos", "Des myoclonies d’endormissement")))
C(Carte("v71-107-21", "107-03", "medicaments", "Le cou qui se tord", "unique", 2,
    "Quel mouvement anormal induit le métoclopramide chez un jeune ?",
    ["Une dystonie aiguë"],
    ["Torticolis, crise oculogyre", "Anticholinergique"],
    "Mouvement",
    "Elle cède en quelques minutes au traitement.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Une dystonie aiguë", "Un tremblement d’action", "Une chorée de Sydenham", "Un hémiballisme")))
C(Carte("v71-107-22", "107-03", "medicaments", "Il danse malgré lui", "unique", 2,
    "Quel mouvement anormal induit la L-dopa au long cours ?",
    ["Des dyskinésies choréiques"],
    ["Milieu de dose", "Parkinson évolué"],
    "Mouvement",
    "On fractionne les prises.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Des dyskinésies choréiques", "Une dystonie aiguë", "Des myoclonies d’action", "Un tremblement orthostatique")))
C(Carte("v71-107-23", "107-03", "medicaments", "Des secousses sous morphine", "unique", 2,
    "Morphiniques en surdosage : quel mouvement anormal ?",
    ["Des myoclonies"],
    ["Somnolence", "Insuffisance rénale"],
    "Mouvement",
    "On réduit la dose ou on change d’opioïde.",
    ("Collège des enseignants de neurologie · Référentiel, item 107 Mouvements anormaux", "https://www.cen-neurologie.fr"), saisie=unique("+Des myoclonies", "Un tremblement de repos", "Une chorée", "Un blépharospasme")))
