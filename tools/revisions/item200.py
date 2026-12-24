"""Item 200 · Douleur et épanchement articulaire. Arthrite d’évolution récente."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

COFER = ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr")
SFR = ("SFR-SPILF 2023 · Arthrite septique de l’adulte : diagnostic et traitement ; HAS 2007, polyarthrite rhumatoïde débutante", "https://www.infectiologie.com")

LOT = Lot(items=[200], theme={200: "rhumato"}, icone={200: "joint"}, etiquette={200: "Épanchement articulaire"})
C = LOT.cartes.append

C(Carte("epan-def", "200-01", "signes", "Définition de l’épanchement articulaire", "single", 1,
    "Qu’est-ce qu’un épanchement articulaire ?",
    ["Excès de liquide dans la cavité articulaire"],
    ["Liquide synovial", "Ponction"],
    "Définition",
    "Un épanchement articulaire est la présence de liquide en quantité anormale dans la cavité articulaire : liquide synovial (mécanique ou inflammatoire), pus (arthrite septique) ou sang (hémarthrose). Seule la ponction permet de le caractériser.",
    COFER, saisie=unique("+Excès de liquide dans la cavité articulaire", "Inflammation de la capsule articulaire", "Œdème des parties molles périarticulaires", "Épaississement de la membrane synoviale sans liquide")))
C(Carte("epan-arthrite-def", "200-02", "signes", "Définition de l’arthrite", "single", 1,
    "Qu’est-ce qu’une arthrite ?",
    ["Inflammation de la membrane synoviale"],
    ["Synovite", "Douleur inflammatoire"],
    "Définition",
    "L’arthrite est une atteinte inflammatoire de l’articulation, liée à une inflammation de la membrane synoviale (synovite) : douleur de type inflammatoire, gonflement (épanchement et/ou épaississement synovial), parfois chaleur et rougeur. Elle est récente lorsqu’elle évolue depuis moins de 6 semaines à 3 mois selon les définitions. On distingue la monoarthrite (une articulation), l’oligoarthrite (2 à 4) et la polyarthrite (au moins 5).",
    COFER, saisie=unique("+Inflammation de la membrane synoviale", "Usure du cartilage articulaire", "Douleur articulaire sans gonflement", "Inflammation d’un tendon")))
C(Carte("epan-horaire", "200-03", "signes", "Douleur mécanique ou inflammatoire", "sort", 1,
    "Caractère de douleur mécanique ou inflammatoire ?",
    ["Mécanique : effort, calmée au repos ; inflammatoire : nocturne, dérouillage long"],
    ["Dérouillage", "Réveil nocturne"],
    "Rythme de la douleur",
    "Douleur mécanique : apparaît ou augmente à l’effort et en fin de journée, calmée par le repos, sans réveil nocturne (sauf aux changements de position), dérouillage matinal bref (moins de 15 minutes). Douleur inflammatoire : réveils nocturnes, en particulier en seconde partie de nuit, raideur matinale prolongée (plus de 30 minutes), améliorée par l’activité.",
    COFER, saisie=tri("Mécanique", "Inflammatoire", a=["Aggravée par la marche", "Calmée par le repos", "Dérouillage de 5 minutes"], b=["Réveil en fin de nuit", "Raideur matinale d’une heure", "Améliorée par le mouvement"])))
C(Carte("epan-examen", "200-04", "signes", "Diagnostic d’un épanchement du genou", "multi", 1,
    "Quels signes cliniques mettent en évidence un épanchement du genou ?",
    ["Choc rotulien, signe du flot, comblement des culs-de-sac"],
    ["Rotule flottante", "Confirmation"],
    "Diagnostic clinique",
    "Au genou : comblement des culs-de-sac sous-quadricipital et parapatellaires, choc rotulien (épanchement abondant), signe du flot ou du glaçon (épanchement modéré), flessum antalgique. Aux autres articulations, l’examen est moins sensible et l’échographie aide. La ponction articulaire confirme l’épanchement et en précise la nature ; elle est indispensable devant tout épanchement inexpliqué.",
    COFER, saisie=multiple("+Choc rotulien", "+Signe du flot", "+Comblement des culs-de-sac", "+Ponction articulaire confirmant le liquide", "Signe de Lasègue", "Signe du tiroir antérieur isolé")))
C(Carte("epan-differentiel", "200-05", "maladies", "Diagnostics différentiels d’un épanchement", "multi", 1,
    "Quels diagnostics différentiels d’un épanchement articulaire ?",
    ["Bursite, ténosynovite, dermohypodermite"],
    ["Périarticulaire", "Mobilité conservée"],
    "Diagnostics différentiels",
    "Il faut distinguer l’épanchement articulaire des atteintes périarticulaires : bursite (prérotulienne, olécrânienne : tuméfaction localisée, mobilité articulaire conservée), ténosynovite (tuméfaction le long d’un tendon), dermohypodermite (rougeur cutanée étendue), mais aussi kyste poplité rompu ou thrombose veineuse au mollet. Dans ces cas, la mobilisation passive de l’articulation reste peu douloureuse et complète.",
    COFER, saisie=multiple("+Bursite prérotulienne", "+Ténosynovite", "+Dermohypodermite", "Arthrose fémorotibiale", "Arthrite septique")))
C(Carte("epan-septique", "200-06", "prises-en-charge", "Diagnostic de l’arthrite septique", "multi", 1,
    "Monoarthrite aiguë du genou : quels gestes avant toute antibiothérapie ?",
    ["Ponction articulaire avec culture, hémocultures"],
    ["Avant antibiotiques", "Rendement microbiologique"],
    "Arthrite septique",
    "Toute monoarthrite aiguë est une arthrite septique jusqu’à preuve du contraire, même sans fièvre. Avant tout antibiotique : ponction articulaire (cytologie, examen direct, culture, ensemencement en flacons d’hémoculture, recherche de cristaux, PCR si besoin) et hémocultures. Liquide trouble ou purulent, plus de 50 000 éléments/mm³ avec polynucléaires altérés. La présence de cristaux n’élimine pas une infection. Le staphylocoque doré est le premier germe. Antibiothérapie probabiliste immédiate après les prélèvements et avis orthopédique pour lavage articulaire.",
    SFR, saisie=multiple("+Ponction articulaire avant antibiotique", "+Culture du liquide en flacons d’hémoculture", "+Hémocultures", "+Recherche de cristaux", "Antibiotique d’emblée puis ponction le lendemain", "Infiltration de corticoïdes")))
C(Carte("epan-arthralgie", "200-07", "etiologies", "Arthralgies sans arthropathie", "single", 2,
    "Principale cause d’arthralgies diffuses sans atteinte articulaire objective ?",
    ["Fibromyalgie"],
    ["Examen normal", "Douleurs diffuses"],
    "Arthralgies sans arthropathie",
    "Des arthralgies sans arthrite ni anomalie articulaire à l’examen ni à l’imagerie relèvent le plus souvent d’un syndrome douloureux diffus de type fibromyalgie. Il faut néanmoins éliminer une hypothyroïdie, une ostéomalacie, une hyperparathyroïdie, une prise médicamenteuse (statines, inhibiteurs de l’aromatase), une infection virale et un rhumatisme inflammatoire débutant.",
    COFER, saisie=unique("+Fibromyalgie", "Polyarthrite rhumatoïde", "Arthrose", "Goutte")))
C(Carte("epan-recente", "200-08", "etiologies", "Causes d’arthrite récente", "multi", 1,
    "Quelles causes évoquer devant une arthrite récente ?",
    ["Septique, microcristalline, réactionnelle, virale, début de rhumatisme inflammatoire"],
    ["Monoarthrite", "Nombre d’articulations"],
    "Étiologies",
    "Monoarthrite récente : arthrite septique (à éliminer en premier), microcristalline (goutte, chondrocalcinose), réactionnelle, début de spondyloarthrite ou de rhumatisme inflammatoire. Oligo- ou polyarthrite récente : polyarthrite rhumatoïde débutante, spondyloarthrite, arthrite virale (parvovirus B19, hépatites B et C, VIH, chikungunya), réactionnelle, maladie de Lyme, connectivite (lupus, Sjögren), sarcoïdose (syndrome de Löfgren), rhumatisme paranéoplasique.",
    COFER, saisie=multiple("+Arthrite septique", "+Goutte", "+Arthrite à parvovirus B19", "+Polyarthrite rhumatoïde débutante", "+Arthrite réactionnelle", "Arthrose digitale")))
C(Carte("epan-mecanique", "200-09", "etiologies", "Causes d’épanchement mécanique", "multi", 1,
    "Quelles sont les principales causes d’épanchement articulaire mécanique ?",
    ["Arthrose, lésion méniscale, ostéonécrose, algodystrophie, fracture sous-chondrale"],
    ["Liquide pauvre en cellules", "Cause la plus fréquente"],
    "Épanchement mécanique",
    "Les principales causes d’épanchement mécanique sont l’arthrose (la plus fréquente), les lésions méniscales et ligamentaires, l’ostéonécrose, l’algodystrophie (syndrome douloureux régional complexe), les fissures et fractures sous-chondrales, l’ostéochondrite disséquante et la chondromatose.",
    COFER, saisie=multiple("+Arthrose", "+Lésion méniscale", "+Ostéonécrose", "+Algodystrophie", "+Fracture sous-chondrale", "Goutte")))
C(Carte("epan-inflammatoire", "200-10", "etiologies", "Causes d’épanchement inflammatoire", "multi", 1,
    "Quelles sont les trois grandes causes d’épanchement articulaire inflammatoire ?",
    ["Infection, microcristaux, rhumatisme inflammatoire"],
    ["Infection", "Cristaux"],
    "Épanchement inflammatoire",
    "Les trois grandes causes d’épanchement inflammatoire sont : l’arthrite septique, l’arthrite microcristalline (goutte : urate de sodium ; chondrocalcinose : pyrophosphate de calcium) et les rhumatismes inflammatoires (polyarthrite rhumatoïde, spondyloarthrites, connectivites). L’arthrose peut donner une poussée congestive, mais son liquide reste mécanique.",
    COFER, saisie=multiple("+Arthrite septique", "+Arthrite microcristalline", "+Rhumatisme inflammatoire", "Lésion méniscale", "Ostéonécrose")))
C(Carte("epan-hemarthrose", "200-11", "etiologies", "Causes d’hémarthrose", "match", 2,
    "Associe chaque situation d’hémarthrose à sa cause.",
    ["Traumatisme : rupture du LCA ; spontanée : trouble de l’hémostase"],
    ["Traumatique", "Hémophilie"],
    "Hémarthrose",
    "Les deux grandes causes d’hémarthrose sont traumatiques (rupture du ligament croisé antérieur, fracture articulaire, luxation de la rotule) et les troubles de l’hémostase (hémophilie, maladie de Willebrand, anticoagulants). Plus rarement : synovite villonodulaire, tumeur synoviale, chondrocalcinose. Un liquide hémorragique doit faire rechercher des gouttelettes graisseuses (fracture).",
    COFER, saisie=appariement(("Entorse grave du genou au ski", "Rupture du ligament croisé antérieur"), ("Hémarthrose spontanée d’un garçon de 8 ans", "Hémophilie"), ("Hémarthrose sous AVK surdosé", "Trouble de l’hémostase iatrogène"), ("Liquide hémorragique avec gouttelettes graisseuses", "Fracture articulaire"))))
C(Carte("epan-imagerie", "200-12", "imagerie", "Imagerie d’une articulation douloureuse", "truefalse", 2,
    "Imagerie devant un épanchement ou une arthrite récente : vrai ou faux ?",
    ["Radiographies comparatives, échographie pour l’épanchement, IRM selon le contexte"],
    ["Radiographies", "Échographie"],
    "Indications",
    "Radiographies standard de l’articulation (face et profil, comparatives) en première intention, souvent normales au début d’une arthrite mais utiles pour l’arthrose, la chondrocalcinose, une fracture ou une lésion osseuse. Échographie : détecte un épanchement et une synovite, guide la ponction. IRM : suspicion d’ostéonécrose, de fracture de fatigue, de lésion méniscale ou d’ostéite. Scanner : fractures complexes. Pas d’imagerie pour des arthralgies diffuses sans signe objectif.",
    COFER, saisie=vrai_faux("V Les radiographies standard sont l’examen de première intention | L’IRM est l’examen de première intention", "V L’échographie peut guider la ponction | L’échographie ne peut pas guider la ponction", "V L’IRM aide en cas de suspicion d’ostéonécrose | L’IRM est inutile en cas de suspicion d’ostéonécrose", "F Une radiographie normale élimine une arthrite septique | Une radiographie normale n’élimine pas une arthrite septique", "F Des arthralgies diffuses sans signe objectif justifient une IRM | Des arthralgies diffuses sans signe objectif ne justifient pas d’IRM")))
C(Carte("epan-liquide", "200-13", "biologie", "Liquide mécanique ou inflammatoire", "sort", 1,
    "Caractère d’un liquide articulaire mécanique ou inflammatoire ?",
    ["Mécanique : < 2 000 éléments, visqueux ; inflammatoire : > 2 000, polynucléaires"],
    ["2 000 éléments", "Viscosité"],
    "Analyse du liquide",
    "Liquide mécanique : clair, visqueux, citrin, moins de 2 000 éléments/mm³ (en général moins de 1 000), surtout lymphocytes, pauvre en protéines (< 30-40 g/L). Liquide inflammatoire : trouble, peu visqueux, plus de 2 000 éléments/mm³, avec plus de 50 % de polynucléaires neutrophiles ; plus de 50 000 éléments avec polynucléaires altérés évoque une arthrite septique. On recherche systématiquement les cristaux (microscope en lumière polarisée) et on met en culture.",
    COFER, saisie=tri("Mécanique", "Inflammatoire", a=["600 éléments par mm³", "Liquide clair et visqueux", "Prédominance de lymphocytes"], b=["15 000 éléments par mm³", "Liquide trouble peu visqueux", "80 % de polynucléaires neutrophiles"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "epan-def": "edn-200-01-v58",
    "epan-arthrite-def": "edn-200-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("epan-w-septique", "200-06", "biologie", "Arthrite septique", "single", 6,
    "Suspicion d’arthrite septique : examen indispensable avant l’antibiotique ?",
    ["Ponction articulaire"],
    ["Liquide synovial", "Culture", "Gram"],
    "Prélèvement",
    "Arthrite septique : ponction articulaire (cytologie, Gram, culture, cristaux) et hémocultures avant toute antibiothérapie ; liquide souvent > 50 000 éléments/mm³ à polynucléaires altérés.",
    SFR, saisie=unique("+Ponction articulaire", "IRM articulaire", "Scintigraphie", "Dosage des anticorps antinucléaires")))
C(Carte("epan-w-meca", "200-03", "signes", "Douleur mécanique ou inflammatoire", "single", 6,
    "Douleur articulaire inflammatoire : caractéristique ?",
    ["Réveils nocturnes"],
    ["Raideur matinale", "Seconde partie de nuit", "Repos"],
    "Horaire",
    "Douleur inflammatoire : réveils nocturnes (2e partie de nuit), raideur matinale > 30 min, non soulagée par le repos. Douleur mécanique : à l’effort, calmée par le repos, dérouillage < 15 min.",
    COFER, saisie=unique("+Réveils nocturnes", "Calmée par le repos", "Dérouillage bref", "Apparition exclusive à l’effort prolongé")))
C(Carte("epan-w-dg", "200-04", "signes", "Diagnostic d’un épanchement", "single", 6,
    "Épanchement abondant du genou : signe clinique ?",
    ["Choc rotulien"],
    ["Rotule", "Palpation", "Liquide"],
    "Manœuvre",
    "Épanchement du genou : choc rotulien (épanchement abondant), signe du flot ou du glaçon pour les épanchements modérés ; échographie si doute ; ponction pour l’analyse.",
    COFER, saisie=unique("+Choc rotulien", "Tiroir antérieur", "Signe de McMurray", "Signe de Lachman")))
C(Carte("epan-w-ddx", "200-05", "maladies", "Diagnostics différentiels d’un épanchement", "single", 6,
    "Tuméfaction en avant de la rotule, choc rotulien absent : diagnostic différentiel ?",
    ["Bursite prérotulienne"],
    ["Bourse séreuse", "Superficielle", "Agenouillement"],
    "Atteinte extra-articulaire",
    "Différentiels d’un épanchement : bursite (prérotulienne, olécrânienne), kyste poplité, œdème des parties molles, cellulite, tendinite ; l’échographie distingue intra- et extra-articulaire.",
    COFER, saisie=unique("+Bursite prérotulienne", "Gonarthrose", "Hémarthrose", "Arthrite septique du genou")))
C(Carte("epan-w-liq", "200-13", "biologie", "Liquide mécanique ou inflammatoire", "single", 6,
    "Liquide articulaire inflammatoire : seuil de cellularité ?",
    ["> 2 000 éléments/mm³"],
    ["Polynucléaires", "Cytologie", "Ponction"],
    "Seuil",
    "Liquide mécanique : < 1 000-2 000 éléments/mm³, visqueux, clair. Inflammatoire : > 2 000 éléments/mm³, souvent à polynucléaires, peu visqueux, trouble.",
    COFER, saisie=unique("+> 2 000 éléments/mm³", "< 200 éléments/mm³", "< 1 000 éléments/mm³", "> 500 000 éléments/mm³")))
C(Carte("epan-w-arth", "200-08", "etiologies", "Étiologies d’une arthrite récente", "single", 6,
    "Monoarthrite aiguë du gros orteil après un repas copieux : diagnostic ?",
    ["Goutte"],
    ["Podagre", "Urate", "Microcristallin"],
    "Cause microcristalline",
    "Arthrite récente : septique (à éliminer en premier), microcristalline (goutte, chondrocalcinose), réactionnelle, début de rhumatisme inflammatoire (PR, spondyloarthrite), virale.",
    COFER, saisie=unique("+Goutte", "Arthrose", "Polyarthrite rhumatoïde", "Spondyloarthrite axiale")))
C(Carte("epan-w-meca2", "200-09", "etiologies", "Causes d’épanchement mécanique", "single", 6,
    "Épanchement mécanique du genou chez le sportif après torsion : cause ?",
    ["Lésion méniscale"],
    ["Blocage", "Torsion", "Ménisque"],
    "Cause traumatique",
    "Épanchement mécanique : arthrose, lésion méniscale, ostéonécrose, chondromatose, ostéochondrite disséquante, algodystrophie, fracture sous-chondrale.",
    COFER, saisie=unique("+Lésion méniscale", "Goutte", "Arthrite septique", "Polyarthrite rhumatoïde débutante")))
C(Carte("epan-w-infl", "200-10", "etiologies", "Causes d’épanchement inflammatoire", "single", 6,
    "Liquide inflammatoire, cristaux en bâtonnets à biréfringence positive faible : cause ?",
    ["Chondrocalcinose"],
    ["Pyrophosphate de calcium", "Microscope polarisé", "Sujet âgé"],
    "Cristaux",
    "Épanchement inflammatoire : septique, microcristallin (urate : aiguilles fortement biréfringentes négatives ; pyrophosphate : bâtonnets faiblement biréfringents positifs), rhumatismal.",
    COFER, saisie=unique("+Chondrocalcinose", "Goutte", "Arthrose", "Arthrite septique à staphylocoque")))
C(Carte("epan-w-hem", "200-11", "etiologies", "Causes d’hémarthrose", "single", 6,
    "Hémarthrose spontanée chez un garçon : cause à évoquer ?",
    ["Hémophilie"],
    ["Facteur VIII", "TCA allongé", "Héréditaire"],
    "Trouble de l’hémostase",
    "Hémarthrose : traumatique (fracture articulaire, rupture du LCA) ou trouble de l’hémostase (hémophilie, anticoagulants) ; plus rarement synovite villonodulaire.",
    COFER, saisie=unique("+Hémophilie", "Goutte", "Arthrose", "Chondrocalcinose articulaire")))
C(Carte("epan-w-def", "200-01", "signes", "Définition d’un épanchement articulaire", "single", 6,
    "Épanchement articulaire : définition ?",
    ["Liquide en excès dans l’articulation"],
    ["Cavité synoviale", "Hydarthrose", "Volume"],
    "Anomalie",
    "Épanchement articulaire : présence d’une quantité anormale de liquide dans la cavité articulaire ; analyse par ponction : mécanique, inflammatoire ou hémorragique.",
    COFER, saisie=unique("+Liquide en excès dans l’articulation", "Inflammation de la synoviale articulaire", "Œdème sous-cutané", "Kyste osseux sous-chondral visible à la radiographie")))
C(Carte("epan-w-arthdef", "200-02", "signes", "Définition d’une arthrite", "single", 6,
    "Arthrite aiguë : définition ?",
    ["Inflammation articulaire récente"],
    ["Synovite", "Douleur", "Gonflement"],
    "Processus",
    "Arthrite : atteinte inflammatoire de l’articulation (synovite), avec douleur inflammatoire, gonflement, chaleur, épanchement inflammatoire ; aiguë si < 6 semaines.",
    COFER, saisie=unique("+Inflammation articulaire récente", "Usure du cartilage", "Douleur sans gonflement", "Rupture ligamentaire avec instabilité")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("epan-q-sep1", "200-06", "biologie", "Liquide septique", "single", 5,
    "Arthrite septique : cellularité habituelle du liquide articulaire ?",
    ["> 50 000 éléments/mm³"],
    ["Polynucléaires", "Altérés", "Ponction"],
    "Liquide",
    "Toute monoarthrite aiguë est une arthrite septique jusqu’à preuve du contraire ; ponction articulaire (cytologie, Gram, culture, cristaux) et hémocultures avant antibiotique ; liquide souvent > 50 000 éléments/mm³ à polynucléaires altérés ; antibiothérapie probabiliste immédiate après les prélèvements, lavage articulaire.",
    COFER, saisie=unique("+> 50 000 éléments/mm³", "< 200 éléments/mm³", "< 2 000 éléments/mm³", "Acellulaire avec cristaux")))
C(Carte("epan-q-sep2", "200-06", "germes", "Germe le plus fréquent", "single", 4,
    "Arthrite septique de l’adulte : germe le plus fréquent ?",
    ["Staphylococcus aureus"],
    ["Cocci", "Gram positif", "Peau"],
    "Germe",
    "Staphylococcus aureus est le germe le plus fréquent des arthrites septiques de l’adulte, devant les streptocoques ; gonocoque chez l’adulte jeune sexuellement actif.",
    COFER, saisie=unique("+Staphylococcus aureus", "Escherichia coli", "Pseudomonas aeruginosa", "Mycobacterium tuberculosis")))
C(Carte("epan-q-sep3", "200-06", "methodologie", "Cristaux et infection", "truefalse", 5,
    "Monoarthrite aiguë, éliminer une infection : vrai ou faux ?",
    ["Infection jusqu’à preuve du contraire"],
    ["Prudence", "Prélèvement"],
    "Règle",
    "Toute monoarthrite aiguë est septique jusqu’à preuve du contraire ; la présence de cristaux n’exclut pas une infection associée.",
    COFER, saisie=vrai_faux("V Des cristaux n’excluent pas une infection | Des cristaux excluent une infection",
                            "V La ponction précède l’antibiotique | L’antibiotique précède la ponction",
                            "F Une CRP normale élimine l’infection | Une CRP normale n’élimine pas l’infection")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("epan-h-dg1", "200-04", "methodologie", "Épanchement : ponction", "truefalse", 5,
    "Épanchement articulaire inexpliqué : vrai ou faux ?",
    ["Ponction indispensable"],
    ["Cristaux", "Germes"],
    "Diagnostic",
    "Diagnostic clinique (choc rotulien si abondant, signe du glaçon ou du flot si modéré, comblement des culs-de-sac), confirmé si besoin par échographie ; la ponction est indispensable devant tout épanchement inexpliqué : aspect, cellules, cristaux, germes.",
    COFER, saisie=vrai_faux("V L’échographie confirme un épanchement de faible abondance | L’échographie ne détecte pas les petits épanchements",
                          "V Le liquide est analysé pour les cristaux | Le liquide n’est pas analysé pour les cristaux",
                          "F Le choc rotulien se cherche pour les petits épanchements | Le choc rotulien se cherche pour les épanchements abondants")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("epan-g-ddx1", "200-05", "signes", "Épanchement vs périarticulaire", "truefalse", 5,
    "Épanchement articulaire et diagnostics différentiels : vrai ou faux ?",
    ["Bursite : mobilisation passive peu douloureuse"],
    ["Bourse", "Ténosynovite"],
    "Différentiel",
    "Il faut distinguer l’épanchement articulaire des atteintes périarticulaires (bursite, ténosynovite) et de la dermohypodermite : dans une bursite, la tuméfaction est localisée et la mobilisation passive de l’articulation reste peu douloureuse.",
    COFER, saisie=vrai_faux("V Une bursite prérotulienne ne donne pas de choc rotulien | Une bursite prérotulienne donne un choc rotulien",
                          "V Une dermohypodermite peut mimer une arthrite | Une dermohypodermite ne peut pas mimer une arthrite",
                          "F Une ténosynovite donne un épanchement intra-articulaire | Une ténosynovite touche la gaine du tendon")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("epan-f-mec1", "200-09", "maladies", "Épanchement mécanique : adolescent", "single", 6,
    "Adolescent, épanchement mécanique du genou, fragment détaché du condyle interne : diagnostic ?",
    ["Ostéochondrite disséquante"],
    ["Condyle", "Fragment"],
    "Étiologie",
    "Causes d’épanchement mécanique : arthrose (la plus fréquente), lésion méniscale, ostéonécrose, syndrome douloureux régional complexe (algodystrophie), fracture sous-chondrale ; chez l’adolescent, l’ostéochondrite disséquante.",
    COFER, saisie=unique("+Ostéochondrite disséquante", "Arthrite septique", "Goutte", "Chondrocalcinose")))
C(Carte("epan-f-hem1", "200-11", "etiologies", "Hémarthrose traumatique : luxation", "single", 6,
    "Hémarthrose du genou après torsion avec déboîtement latéral de la rotule : lésion ?",
    ["Luxation de la rotule"],
    ["Patella", "Externe"],
    "Cause",
    "Les deux grandes causes d’hémarthrose sont traumatiques (rupture du LCA, luxation de la rotule, fracture articulaire) et les troubles de l’hémostase (hémophilie, anticoagulants) ; plus rarement synovite villonodulaire.",
    COFER, saisie=unique("+Luxation de la rotule", "Fracture transversale de la rotule", "Rupture du LCP", "Entorse du LLI")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("epan-e-sept1", "200-13", "seuils", "Arthrite septique : cellularité", "single", 4,
    "Liquide articulaire évocateur d’arthrite septique : cellularité ?",
    ["> 50 000 éléments/mm³"],
    ["Polynucléaires altérés", "Germe", "Culture"],
    "Cellularité",
    "Liquide mécanique : < 2 000 éléments (en général < 1 000) ; inflammatoire > 2 000 ; plus de 50 000 avec polynucléaires altérés évoque une arthrite septique. On recherche les cristaux et un germe.",
    COFER, saisie=unique("+> 50 000 éléments/mm³", "< 1 000 éléments/mm³", "< 200 éléments/mm³", "Entre 2 et 5 éléments/mm³")))
C(Carte("epan-e-crist1", "200-13", "biologie", "Liquide : recherche de cristaux", "single", 4,
    "Ponction articulaire : recherche associée à l’analyse cytologique et bactériologique ?",
    ["Cristaux"],
    ["Microscope polarisé", "Goutte", "Chondrocalcinose"],
    "Recherche",
    "Analyse du liquide articulaire : cytologie, bactériologie (examen direct, culture) et recherche de cristaux.",
    COFER, saisie=unique("+Cristaux", "Anticorps anti-CCP", "Facteur rhumatoïde", "Glucose")))
C(Carte("epan-e-noct1", "200-03", "signes", "Douleur inflammatoire : horaire", "single", 4,
    "Douleur inflammatoire : moment typique des réveils nocturnes ?",
    ["Seconde partie de nuit"],
    ["Dérouillage", "Matin", "Repos"],
    "Moment",
    "Douleur inflammatoire : réveils nocturnes, en particulier en seconde partie de nuit, et dérouillage matinal prolongé ; douleur mécanique : apparaît à l’effort, calmée par le repos, sans réveil nocturne sauf aux changements de position.",
    COFER, saisie=unique("+Seconde partie de nuit", "Première partie de nuit", "Après le repas", "Fin d’après-midi")))
C(Carte("epan-e-goutte1", "200-10", "biologie", "Cristaux d’urate", "single", 4,
    "Cristaux en aiguilles fortement biréfringents négatifs : nature ?",
    ["Urate de sodium"],
    ["Goutte", "Lumière polarisée", "Aiguilles"],
    "Nature",
    "Urate de sodium : aiguilles fortement biréfringentes négatives (goutte) ; pyrophosphate de calcium : bâtonnets faiblement biréfringents positifs (chondrocalcinose). L’arthrose peut donner une poussée congestive.",
    COFER, saisie=unique("+Urate de sodium", "Pyrophosphate de calcium", "Hydroxyapatite", "Oxalate de calcium")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("epan-d-et1", "200-08", "etiologies", "Monoarthrite récente", "single", 4,
    "Monoarthrite aiguë fébrile : diagnostic à éliminer en premier ?",
    ["Arthrite septique"],
    ["Ponction", "Urgence"],
    "Priorité",
    "Monoarthrite récente : arthrite septique à éliminer en premier (ponction), puis microcristaux (goutte, chondrocalcinose), arthrite réactionnelle, maladie de Lyme (genou), début de rhumatisme inflammatoire. Polyarthrite récente : viroses (parvovirus B19, hépatites B et C, VIH), PR, lupus, spondyloarthrite, syndrome de Löfgren (chevilles).",
    COFER, saisie=unique("+Arthrite septique", "Gonarthrose", "Tendinite", "Algodystrophie")))
C(Carte("epan-d-et2", "200-08", "etiologies", "Arthrite de Lyme", "single", 5,
    "Monoarthrite du genou après une piqûre de tique : cause ?",
    ["Maladie de Lyme"],
    ["Borrelia", "Forêt"],
    "Vecteur",
    "La borréliose de Lyme disséminée tardive donne une mono- ou oligoarthrite du genou.",
    COFER, saisie=unique("+Maladie de Lyme", "Fièvre Q", "Brucellose", "Rickettsiose")))
C(Carte("epan-d-et3", "200-08", "etiologies", "Löfgren", "single", 5,
    "Arthrite des chevilles, érythème noueux, adénopathies hilaires : diagnostic ?",
    ["Syndrome de Löfgren"],
    ["Sarcoïdose", "Médiastin"],
    "Forme aiguë",
    "Le syndrome de Löfgren est une forme aiguë de sarcoïdose de bon pronostic.",
    COFER, saisie=unique("+Syndrome de Löfgren", "Polyarthrite rhumatoïde", "Goutte polyarticulaire", "Rhumatisme psoriasique")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("epan-n-def1", "200-01", "maladies", "Épanchement articulaire", "single", 4,
    "Épanchement articulaire : seul moyen de le caractériser ?",
    ["Ponction"],
    ["Liquide", "Cellules"],
    "Examen",
    "Un épanchement articulaire est une quantité anormale de liquide dans la cavité articulaire ; seule la ponction permet de le caractériser : mécanique, inflammatoire (dont arthrite septique ou microcristalline), hémarthrose.",
    COFER, saisie=unique("+Ponction", "Radiographie standard", "Échographie Doppler", "CRP")))
C(Carte("epan-n-def2", "200-01", "biologie", "Types de liquide articulaire", "match", 5,
    "Associer liquide articulaire et type",
    ["Associer"],
    ["Leucocytes", "Aspect"],
    "Analyse",
    "Mécanique : < 2 000 leucocytes/mm³, clair. Inflammatoire : > 2 000/mm³, trouble (dont septique avec germes, microcristallin avec cristaux). Hémarthrose : sang (traumatisme, hémophilie, AVK).",
    COFER, saisie=appariement(("Moins de 2 000 éléments", "Mécanique"), ("Plus de 2 000 éléments", "Inflammatoire"), ("Sang non coagulé", "Hémarthrose"))))
C(Carte("epan-n-def3", "200-01", "prises-en-charge", "Épanchement fébrile", "single", 5,
    "Genou chaud, épanchement, fièvre : urgence à éliminer ?",
    ["Arthrite septique"],
    ["Ponction", "Germe"],
    "Urgence",
    "Toute monoarthrite fébrile est une arthrite septique jusqu’à preuve du contraire : ponction avant antibiotique.",
    COFER, saisie=unique("+Arthrite septique", "Gonarthrose en poussée", "Kyste poplité", "Tendinite rotulienne")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("epan-m-art1", "200-02", "maladies", "Définition d’une arthrite", "match", 5,
    "Nombre d’articulations et durée : associer terme et définition",
    ["Associer"],
    ["Articulations", "Durée"],
    "Définitions",
    "Arthrite : inflammation articulaire (gonflement par épanchement et/ou épaississement synovial). Monoarthrite : une articulation ; oligoarthrite : 2 à 4 ; polyarthrite : ≥ 5. Aiguë si < 6 semaines ; récente lorsqu’elle évolue depuis moins de 6 semaines à 3 mois selon les définitions ; chronique au-delà.",
    COFER, saisie=appariement(("Monoarthrite", "1 articulation"), ("Oligoarthrite", "2 à 4"), ("Polyarthrite", "5 ou plus"), ("Aiguë", "Moins de 6 semaines"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("epan-i-art1", "200-07", "etiologies", "Arthralgies sans arthropathie", "unique", 4,
    "Arthralgies diffuses, examen et imagerie normaux : cause principale ?",
    ["Fibromyalgie"],
    ["Diffus", "Sans anomalie"],
    "Douleur",
    "Des arthralgies sans arthrite ni anomalie articulaire à l’examen ni à l’imagerie relèvent le plus souvent d’un syndrome douloureux diffus de type fibromyalgie. Il faut néanmoins éliminer une hypothyroïdie, une prise médicamenteuse, une infection virale, un rhumatisme inflammatoire débutant.",
    COFER, saisie=unique("+Fibromyalgie", "Polyarthrite rhumatoïde", "Goutte", "Arthrose érosive")))
C(Carte("epan-i-art2", "200-07", "etiologies", "Arthralgies : causes à éliminer", "multiple", 4,
    "Arthralgies sans arthrite : causes à éliminer ?",
    ["Hypothyroïdie", "Inhibiteurs de l’aromatase", "Infection virale", "Rhumatisme inflammatoire débutant"],
    ["Fibromyalgie", "Médicament"],
    "Diagnostic",
    "Avant de retenir un syndrome douloureux diffus, éliminer : hypothyroïdie, prise médicamenteuse (inhibiteurs de l’aromatase, statines, fluoroquinolones), infection virale (parvovirus B19, hépatites), rhumatisme inflammatoire débutant.",
    COFER, saisie=multiple("+Hypothyroïdie", "+Inhibiteurs de l’aromatase", "+Infection virale", "+Rhumatisme inflammatoire débutant", "Hypercholestérolémie isolée", "Myopie")))
C(Carte("epan-i-art3", "200-07", "medicaments", "Arthralgies médicamenteuses", "unique", 4,
    "Arthralgies chez une femme traitée pour cancer du sein : médicament ?",
    ["Inhibiteur de l’aromatase"],
    ["Hormonothérapie", "Ménopause"],
    "Iatrogène",
    "Les inhibiteurs de l’aromatase (anastrozole, létrozole) donnent fréquemment des arthralgies et raideurs ; autres causes iatrogènes : statines, fluoroquinolones, immunothérapies.",
    COFER, saisie=unique("+Inhibiteur de l’aromatase", "Trastuzumab", "Ondansétron", "Paracétamol")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("epan-n2-sep1", "200-06", "prises-en-charge", "Arthrite septique : conduite", "truefalse", 3,
    "Arthrite septique suspectée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Articulation", "Ponction"],
    "Urgence",
    "Ponction articulaire avant tout antibiotique (cytologie, examen direct, culture) + hémocultures, puis antibiothérapie probabiliste immédiate et avis orthopédique pour lavage. Possible même sans fièvre. La présence de cristaux n’exclut pas une infection associée. Gonocoque chez l’adulte jeune sexuellement actif.",
    COFER, saisie=vrai_faux("V Possible même sans fièvre | Exclue en l’absence de fièvre", "V Cristaux : infection non exclue | Cristaux : infection exclue", "V Antibiotique après la ponction | Antibiotique avant la ponction")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("epan-r2-cri1", "200-10", "biologie", "Cristaux du liquide articulaire", "match", 3,
    "Associer chaque cristal à son aspect en lumière polarisée.",
    ["Appariement"],
    ["Ponction", "Microscope"],
    "Biréfringence",
    "Trois causes principales d’épanchement inflammatoire : septique, microcristallin, rhumatisme inflammatoire (PR, spondyloarthrites). Urate de sodium : aiguilles fortement biréfringentes négatives. Pyrophosphate de calcium : bâtonnets faiblement biréfringents positifs. L’arthrose peut donner une poussée congestive mais son liquide reste mécanique.",
    COFER, saisie=appariement(("Urate de sodium", "Aiguilles très biréfringentes"), ("Pyrophosphate de calcium", "Bâtonnets peu biréfringents"), ("Liquide d’arthrose", "Pas de cristaux"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("epan-s2-hem1", "200-11", "etiologies", "Hémarthrose : causes", "multiple", 3,
    "Causes d’hémarthrose ?",
    ["Traumatisme", "Hémophilie", "Anticoagulants", "Synovite villonodulaire"],
    ["Genou", "Sang"],
    "Hémarthrose",
    "Les deux grandes causes d’hémarthrose sont traumatiques (lésion ligamentaire, fracture articulaire) et les troubles de l’hémostase (hémophilie, maladie de Willebrand, anticoagulants) ; plus rarement synovite villonodulaire, tumeur synoviale, chondrocalcinose.",
    COFER, saisie=multiple("+Traumatisme", "+Hémophilie", "+Anticoagulants", "+Synovite villonodulaire", "Arthrose fémoro-patellaire", "Goutte tophacée")))
C(Carte("epan-s2-mec1", "200-09", "etiologies", "Épanchement mécanique : causes", "multiple", 3,
    "Causes d’épanchement articulaire mécanique ?",
    ["Arthrose", "Lésion méniscale", "Ostéonécrose", "Lésion ligamentaire"],
    ["Genou", "Liquide"],
    "Mécanique",
    "Épanchement mécanique (< 2 000 éléments/mm³) : arthrose (la plus fréquente), lésions méniscales (fissures) et ligamentaires, ostéonécrose, ostéochondrite disséquante chez l’adolescent, syndrome douloureux régional complexe.",
    COFER, saisie=multiple("+Arthrose", "+Lésion méniscale", "+Ostéonécrose", "+Lésion ligamentaire", "Goutte", "Arthrite septique")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("epan-u2-dd1", "200-05", "maladies", "Diagnostics différentiels d’un épanchement articulaire", "match", 2,
    "Associer chaque diagnostic différentiel d’épanchement à son indice.",
    ["Appariement"],
    ["Genou", "Gonflement"],
    "Différentiels",
    "Il faut distinguer l’épanchement articulaire des atteintes périarticulaires : bursite (tuméfaction localisée sur une bourse), ténosynovite (tuméfaction le long d’un tendon), cellulite ou dermohypodermite (rougeur cutanée étendue), œdème des parties molles, mais aussi kyste poplité rompu et thrombose veineuse au mollet.",
    COFER, saisie=appariement(("Ténosynovite", "Tuméfaction le long d’un tendon"), ("Dermohypodermite", "Rougeur cutanée étendue"), ("Bursite prérotulienne", "Tuméfaction en avant de la rotule"))))
C(Carte("epan-u2-liq1", "200-13", "biologie", "Liquide mécanique ou inflammatoire", "match", 2,
    "Associer chaque caractéristique au liquide articulaire mécanique ou inflammatoire.",
    ["Appariement"],
    ["Ponction", "Synovial"],
    "Analyse",
    "Liquide mécanique : clair, visqueux, pauvre en protéines (< 30-40 g/L), cellules en général moins de 1 000/mm³. Liquide inflammatoire : trouble, > 2 000 éléments/mm³, riche en protéines. Analyse systématique : cytologie, examen direct et culture, recherche de cristaux au microscope en lumière polarisée.",
    COFER, saisie=appariement(("Moins de 1 000 éléments/mm³", "Mécanique"), ("Plus de 2 000 éléments/mm³", "Inflammatoire"), ("Lumière polarisée", "Cristaux"))))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 34) ---
C(Carte("epan-b3-meca1", "200-03", "signes", "Douleur mécanique", "multiple", 1,
    "Douleur articulaire mécanique : caractéristiques ?",
    ["Augmentée par l’effort", "Calmée par le repos", "Maximale en fin de journée"],
    ["Articulation", "Douleur"],
    "Horaire",
    "Douleur mécanique : déclenchée par l’effort, calmée par le repos, maximale en fin de journée, sans réveil nocturne sauf aux changements de position, dérouillage matinal bref (< 15 min). Douleur inflammatoire : réveils en seconde partie de nuit, dérouillage matinal prolongé (> 30 min).",
    COFER, saisie=multiple("+Augmentée par l’effort", "+Calmée par le repos", "+Maximale en fin de journée", "Dérouillage matinal d’une heure", "Réveils nocturnes")))
C(Carte("epan-b3-sept1", "200-06", "germes", "Arthrite septique : adulte jeune", "unique", 2,
    "Monoarthrite aiguë, adulte jeune sexuellement actif : autre germe à rechercher ?",
    ["Gonocoque"],
    ["Arthrite", "IST"],
    "Contexte",
    "Arthrite septique : ponction articulaire avant toute antibiothérapie (examen direct, culture, cristaux ; > 50 000 éléments/mm³ à polynucléaires), hémocultures ; Staphylococcus aureus le plus souvent, gonocoque chez l’adulte jeune sexuellement actif ; la présence de cristaux n’exclut pas une infection associée ; antibiothérapie probabiliste immédiate après les prélèvements, avis orthopédique pour lavage articulaire.",
    COFER, saisie=unique("+Gonocoque", "Pneumocoque", "Listeria", "Méningocoque du groupe B")))
C(Carte("epan-b3-sept2", "200-06", "prises-en-charge", "Arthrite septique : cristaux", "truefalse", 2,
    "Monoarthrite aiguë ponctionnée : cristaux et suite, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Arthrite", "Ponction"],
    "Ponction",
    "Ponction avant toute antibiothérapie ; la présence de cristaux n’exclut pas une infection associée ; examen direct et culture du liquide ; antibiothérapie probabiliste immédiate après les prélèvements ; lavage articulaire sur avis orthopédique.",
    SFR, saisie=vrai_faux("V Des cristaux n’excluent pas une infection | Des cristaux excluent une infection", "V Avant toute antibiothérapie | Après 48 heures d’antibiotique", "V Lavage articulaire à discuter | Lavage articulaire contre-indiqué")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("epan-c3-arth1", "200-10", "etiologies", "Arthrose : liquide", "unique", 2,
    "Poussée congestive d’arthrose : type de liquide ?",
    ["Mécanique"],
    ["Genou", "Ponction"],
    "Liquide",
    "Épanchement articulaire inflammatoire (> 2 000 éléments/mm³) : trois grandes causes : infection, microcristaux (urate, pyrophosphate), rhumatismes inflammatoires (polyarthrite rhumatoïde, spondyloarthrites, connectivites) ; l’arthrose peut donner une poussée congestive mais son liquide reste mécanique.",
    COFER, saisie=unique("+Mécanique", "Inflammatoire purulent", "Hémorragique", "Chyleux")))
C(Carte("epan-c3-hem1", "200-11", "etiologies", "Hémarthrose spontanée : causes", "multiple", 2,
    "Hémarthrose sans traumatisme : causes ?",
    ["Hémophilie", "Maladie de Willebrand", "Surdosage en anticoagulant"],
    ["Genou", "Sang"],
    "Causes",
    "Hémarthrose : deux causes principales : traumatisme (rupture du LCA, fracture articulaire, luxation de la rotule) et trouble de l’hémostase (hémophilie, maladie de Willebrand, anticoagulants) ; plus rarement chondrocalcinose, synovite villonodulaire, tumeur.",
    COFER, saisie=multiple("+Hémophilie", "+Maladie de Willebrand", "+Surdosage en anticoagulant", "Goutte tophacée", "Arthrose")))
C(Carte("epan-c3-diff1", "200-05", "signes", "Épanchement : différentiels", "multiple", 2,
    "Genou gonflé : diagnostics différentiels d’un épanchement ?",
    ["Kyste poplité rompu", "Bursite", "Dermohypodermite"],
    ["Genou", "Examen"],
    "Différentiels",
    "Il faut distinguer l’épanchement articulaire des atteintes périarticulaires : bursite (tuméfaction localisée sur une bourse, mobilisation possible), ténosynovite, dermohypodermite, mais aussi kyste poplité rompu (simulant une thrombose veineuse au mollet), œdème des parties molles ; l’échographie distingue intra- et périarticulaire.",
    COFER, saisie=multiple("+Kyste poplité rompu", "+Bursite", "+Dermohypodermite", "Hémarthrose", "Synovite")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("epan-d3-liq1", "200-01", "biologie", "Liquide articulaire : types", "match", 2,
    "Aspect du liquide articulaire et cause : appariez.",
    ["Appariement"],
    ["Articulation", "Ponction"],
    "Liquides",
    "Épanchement articulaire : excès de liquide dans la cavité articulaire, caractérisé par la ponction : liquide mécanique (< 2 000 éléments/mm³, arthrose), inflammatoire (> 2 000 éléments, polynucléaires : arthrite), puriforme (> 50 000, arthrite septique ou microcristalline), hémarthrose (traumatisme, hémophilie, AVK).",
    COFER, saisie=appariement(("Moins de 2 000 éléments/mm³", "Arthrose"), ("Hémarthrose", "Hémophilie"), ("Plus de 50 000 polynucléaires", "Arthrite septique"))))
C(Carte("epan-d3-rec1", "200-08", "etiologies", "Arthrite récente : causes", "match", 2,
    "Tableau d’arthrite récente et cause : appariez.",
    ["Appariement"],
    ["Articulation", "Inflammation"],
    "Causes",
    "Devant une arthrite récente : septique (urgence), microcristalline (goutte, chondrocalcinose), réactionnelle (après infection digestive ou urogénitale), virale, Lyme (monoarthrite du genou), syndrome de Löfgren (arthrite des chevilles, érythème noueux, adénopathies hilaires), début de rhumatisme inflammatoire chronique.",
    COFER, saisie=appariement(("Gros orteil après repas copieux", "Goutte"), ("Genou après piqûre de tique", "Maladie de Lyme"), ("Après diarrhée infectieuse", "Arthrite réactionnelle"), ("Chevilles et érythème noueux", "Syndrome de Löfgren"))))
C(Carte("epan-d3-def1", "200-02", "signes", "Arthrite : signes cliniques", "multiple", 1,
    "Arthrite aiguë : signes cliniques ?",
    ["Réveils nocturnes", "Dérouillage matinal prolongé", "Épanchement articulaire"],
    ["Articulation", "Inflammation"],
    "Signes",
    "Arthrite : inflammation de la membrane synoviale ; arthrite aiguë : récente (moins de 6 semaines) ; signes : douleur inflammatoire (réveils nocturnes, dérouillage matinal prolongé), gonflement (épanchement, synovite), chaleur, rougeur ; liquide articulaire inflammatoire à la ponction.",
    COFER, saisie=multiple("+Réveils nocturnes", "+Dérouillage matinal prolongé", "+Épanchement articulaire", "Douleur calmée au repos dès le soir", "Absence de raideur")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("epan-e3-fib1", "200-07", "maladies", "Fibromyalgie : critères", "multiple", 2,
    "Fibromyalgie : éléments du diagnostic ?",
    ["Douleurs diffuses depuis plus de 3 mois", "Fatigue", "Biologie normale"],
    ["Douleur", "Rhumatologie"],
    "Diagnostic",
    "Fibromyalgie : principale cause d’arthralgies sans arthropathie ; douleurs diffuses chroniques (> 3 mois), fatigue, troubles du sommeil, troubles cognitifs ; examen clinique et biologie normaux (VS, CRP, CPK, TSH) ; diagnostic positif mais après élimination d’une hypothyroïdie, d’une maladie inflammatoire ou d’une cause médicamenteuse (statines, inhibiteurs de l’aromatase).",
    COFER, saisie=multiple("+Douleurs diffuses depuis plus de 3 mois", "+Fatigue", "+Biologie normale", "Synovites objectives", "CRP élevée")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("epan-g3-ag1", "200-06", "biologie", "Liquide articulaire : interprétation", "match", 2,
    "Liquide articulaire et orientation : appariez.",
    ["Appariement"],
    ["Articulation", "Ponction"],
    "Liquide",
    "Liquide articulaire : mécanique (< 2 000 éléments/mm³, arthrose), inflammatoire (> 2 000, polynucléaires), septique (souvent > 50 000, germe à l’examen direct ou en culture), microcristallin (cristaux d’urate ou de pyrophosphate), hémarthrose (traumatisme, anticoagulants, hémophilie).",
    COFER, saisie=appariement(("Moins de 2 000 éléments", "Mécanique"), ("Germe à l’examen direct", "Septique"), ("Cristaux biréfringents en aiguilles", "Goutte"), ("Liquide sanglant", "Hémarthrose"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("epan-h3-mec1", "200-09", "maladies", "Épanchement mécanique : causes", "multiple", 2,
    "Épanchement articulaire mécanique : causes principales ?",
    ["Ostéochondrite disséquante de l’adolescent", "Fracture sous-chondrale", "Syndrome douloureux régional complexe"],
    ["Genou", "Liquide"],
    "Causes",
    "Liquide mécanique (< 2 000 éléments/mm³) : arthrose (la plus fréquente), lésions méniscales et fissures, ostéochondrite disséquante chez l’adolescent, fractures sous-chondrales, syndrome douloureux régional complexe.",
    COFER, saisie=multiple("+Ostéochondrite disséquante de l’adolescent", "+Fracture sous-chondrale", "+Syndrome douloureux régional complexe", "Goutte", "Arthrite septique")))
C(Carte("epan-h3-hem1", "200-11", "etiologies", "Hémarthrose : causes", "multiple", 2,
    "Hémarthrose : causes principales ?",
    ["Traumatisme avec lésion ligamentaire", "Trouble de l’hémostase", "Fracture articulaire"],
    ["Genou", "Sang"],
    "Hémarthrose",
    "Les deux grandes causes d’hémarthrose sont traumatiques (entorse grave, fracture articulaire) et les troubles de l’hémostase (hémophilie, anticoagulants) ; plus rarement chondrocalcinose, synovite villonodulaire ; un liquide hémorragique doit faire rechercher des gouttelettes graisseuses (fracture).",
    COFER, saisie=multiple("+Traumatisme avec lésion ligamentaire", "+Trouble de l’hémostase", "+Fracture articulaire", "Polyarthrite rhumatoïde débutante", "Arthrose stable")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("epan-i3-dd1", "200-05", "signes", "Épanchement articulaire : différentiels", "match", 2,
    "Associer chaque tuméfaction à son diagnostic",
    ["Appariement"],
    ["Genou", "Gonflement"],
    "Différentiel",
    "Distinguer l’épanchement articulaire des atteintes périarticulaires : bursite (tuméfaction localisée sur une bourse, olécrânienne, prépatellaire), ténosynovite (tuméfaction le long d’un tendon), kyste poplité rompu simulant une thrombose veineuse au mollet, cellulite ou œdème des parties molles (rougeur cutanée étendue) ; l’échographie distingue intra- et extra-articulaire.",
    COFER, saisie=appariement(("Bursite", "Tuméfaction sur une bourse"), ("Ténosynovite", "Tuméfaction le long d’un tendon"), ("Kyste poplité rompu", "Simule une phlébite du mollet"), ("Cellulite", "Rougeur cutanée étendue"))))
C(Carte("epan-i3-infl1", "200-10", "maladies", "Épanchement inflammatoire : causes", "multiple", 2,
    "Liquide articulaire inflammatoire : grandes causes ?",
    ["Arthrite septique", "Arthrite microcristalline", "Spondyloarthrite"],
    ["Genou", "Liquide"],
    "Causes",
    "Liquide inflammatoire (> 2 000 éléments/mm³) : arthrites septiques, microcristallines (goutte, chondrocalcinose) et rhumatismes inflammatoires (polyarthrite rhumatoïde, spondyloarthrites, connectivites) ; l’arthrose peut donner une poussée congestive mais son liquide reste mécanique.",
    COFER, saisie=multiple("+Arthrite septique", "+Arthrite microcristalline", "+Spondyloarthrite", "Arthrose en poussée", "Lésion méniscale")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("epan-j3-sdd1", "200-07", "maladies", "Arthralgies sans arthropathie", "truefalse", 2,
    "Arthralgies sans arthropathie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Douleur", "Articulations"],
    "Fibromyalgie",
    "Des arthralgies sans arthrite ni anomalie articulaire à l’examen ni à l’imagerie relèvent le plus souvent d’un syndrome douloureux diffus de type fibromyalgie, principale cause d’arthralgies sans arthropathie ; avant de le retenir, il faut néanmoins éliminer une hypothyroïdie, une prise médicamenteuse (statines, inhibiteurs de l’aromatase), un rhumatisme inflammatoire débutant.",
    COFER, saisie=vrai_faux("V Syndrome douloureux diffus : cause principale | Polyarthrite rhumatoïde : cause principale", "V Éliminer une hypothyroïdie | Hypothyroïdie sans rapport", "F Statines sans lien avec des arthralgies | Statines pouvant donner des arthralgies")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("epan-n3-mec1", "200-09", "etiologies", "Épanchement mécanique : causes", "multiple", 2,
    "Liquide articulaire mécanique : quelles causes ?",
    ["Arthrose", "Lésion méniscale", "Ostéonécrose", "Syndrome douloureux régional complexe"],
    ["Genou", "Liquide"],
    "Causes",
    "Liquide mécanique : < 2 000 éléments/mm³, visqueux ; cinq causes principales : arthrose (la plus fréquente), lésions méniscales (dont les fissures) et ligamentaires, ostéonécrose, algodystrophie (syndrome douloureux régional complexe), ostéochondromatose ou fracture sous-chondrale.",
    COFER, saisie=multiple("+Arthrose", "+Lésion méniscale", "+Ostéonécrose", "+Syndrome douloureux régional complexe", "Goutte", "Arthrite septique")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("epan-o3-liq1", "200-09", "biologie", "Liquide articulaire mécanique", "unique", 2,
    "Liquide articulaire mécanique : nombre d’éléments ?",
    ["Moins de 2 000 éléments/mm³"],
    ["Ponction", "Liquide"],
    "Définition",
    "Liquide mécanique : < 2 000 éléments/mm³, visqueux, clair, pauvre en polynucléaires, sans cristaux ni germe ; liquide inflammatoire : > 2 000 éléments/mm³ avec polynucléaires ; liquide septique souvent > 50 000 éléments/mm³.",
    SFR, saisie=unique("+Moins de 2 000 éléments/mm³", "Plus de 2 000 éléments/mm³", "Plus de 50 000 éléments/mm³", "Entre 10 000 et 20 000 éléments/mm³")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("epan-u3-rad1", "200-12", "imagerie", "Arthrite récente : premier examen", "unique", 2,
    "Arthrite récente : imagerie de première intention ?",
    ["Radiographies standard"],
    ["Articulation", "Imagerie"],
    "Examen",
    "Imagerie devant une arthrite récente : radiographies standard comparatives en première intention (référence, recherche de chondrocalcinose, d’érosions) ; échographie pour confirmer un épanchement et guider la ponction ; IRM en cas de doute (ostéonécrose, ostéite) ; la ponction articulaire reste l’examen clé.",
    COFER, saisie=unique("+Radiographies standard", "IRM d’emblée", "Scintigraphie osseuse", "TEP-scanner au fluorodésoxyglucose")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-200-01", "200-03", "signes", "Douleur articulaire", "unique", 5,
    "Douleur du genou en descendant l’escalier, calmée au repos : quel rythme ?",
    ["Mécanique"],
    ["Dérouillage bref", "Fin de journée"],
    "Sémiologie",
    "Rythme mécanique : à l’usage, dérouillage < 15-30 minutes : arthrose, ménisque.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Mécanique", "Inflammatoire", "Neuropathique", "Mixte nocturne")))
C(Carte("v70-200-02", "200-04", "prises-en-charge", "Épanchement articulaire", "unique", 5,
    "Ponction articulaire : quelle situation l’interdit au point de piqûre ?",
    ["Peau infectée"],
    ["Inoculation", "Changer de voie"],
    "Prise en charge",
    "Ne pas traverser une peau infectée ; les anticoagulants ne contre-indiquent pas l’urgence.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Peau infectée", "Aspirine", "Âge > 80 ans", "Obésité")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-200-03", "200-04", "imagerie", "Épanchement articulaire", "unique", 5,
    "Épanchement de hanche suspecté : quel examen le confirme ?",
    ["Échographie"],
    ["Articulation profonde", "Guide la ponction"],
    "Exploration",
    "La hanche est trop profonde pour un choc palpable.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Échographie", "Radiographie standard", "Palpation", "Scintigraphie")))
C(Carte("v70-200-04", "200-04", "mecanismes", "Hémarthrose", "unique", 6,
    "Sang et gouttes de graisse à la ponction du genou : que signifie ce mélange ?",
    ["Fracture articulaire"],
    ["Moelle osseuse", "Radiographies à refaire"],
    "Mécanisme",
    "La lipohémarthrose vient de la moelle qui fuit par le trait.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Fracture articulaire", "Lésion méniscale", "Hémophilie", "Chondrocalcinose")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-200-05", "200-03", "signes", "Douleur articulaire", "unique", 6,
    "Douleur mécanique : quelle durée de dérouillage matinal ?",
    ["Moins de 30 minutes"],
    ["Arthrose", "Raideur brève"],
    "Repère",
    "Une raideur plus longue oriente vers l’inflammation.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Moins de 30 minutes", "Plus de 1 heure", "Toute la matinée", "Plus de 2 heures")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-200-06", "200-03", "signes", "Épanchement articulaire", "unique", 7,
    "Douleur mécanique : à quel moment de la journée est-elle maximale ?",
    ["Le soir"],
    ["Cumul des efforts", "Repos bénéfique"],
    "Sémiologie",
    "Quelques minutes de dérouillage.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Le soir", "En seconde partie de nuit", "Vers 4 h du matin", "À jeun")))
C(Carte("v70-200-07", "200-04", "signes", "Épanchement articulaire", "unique", 7,
    "Choc rotulien : dans quelle position examiner le genou ?",
    ["Étendu, muscle relâché"],
    ["Chasser le cul-de-sac quadricipital", "Allongé"],
    "Geste",
    "Épanchement faible : signe du flot.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Étendu, muscle relâché", "Fléchi à 90°", "Assis jambes pendantes", "Debout sur un pied")))
C(Carte("v70-200-08", "200-05", "signes", "Épanchement articulaire", "unique", 7,
    "Mollet gonflé et douloureux chez un arthrosique : quel piège mime la phlébite ?",
    ["Rupture de kyste poplité"],
    ["Ecchymose de la cheville", "Échographie"],
    "Sémiologie",
    "Écho-Doppler pour trancher.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rupture de kyste poplité", "Bursite rotulienne", "Tendinite d’Achille", "Goutte du pied")))
C(Carte("v70-200-09", "200-13", "biologie", "Épanchement articulaire", "unique", 7,
    "Liquide articulaire mécanique : quel aspect ?",
    ["Clair et visqueux"],
    ["Peu de cellules", "Filant"],
    "Biologie",
    "Arthrose, méniscopathie.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Clair et visqueux", "Purulent", "Sanglant fluide", "Hématique et coagulé")))
C(Carte("v70-200-10", "200-13", "biologie", "Épanchement articulaire", "unique", 7,
    "Liquide articulaire : quel taux de protéines sépare mécanique et inflammatoire ?",
    ["40 g/L"],
    ["Avec le compte cellulaire", "Valeur d’appoint"],
    "Seuil",
    "Le nombre de leucocytes prime.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+40 g/L", "1 g/L", "10 g/L", "100 g/L")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-200-11", "200-02", "sante-publique", "Arthrite", "unique", 7,
    "Arthrite de moins de six semaines sans cause : quel test unguéal ou manuel simple ?",
    ["Squeeze test"],
    ["MCP et MTP serrées", "Avis rhumatologique rapide"],
    "Exploration",
    "Positif : adresser sous 6 semaines.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Squeeze test", "Test de Schober", "Test de Jobe", "Test de Lasègue")))
C(Carte("v70-200-12", "200-08", "etiologies", "Arthrite", "unique", 7,
    "Polyarthrite fébrile fugace chez un adulte, éruption vespérale, ferritine énorme : quelle maladie ?",
    ["Still"],
    ["Ferritine glycosylée basse", "Pics du soir"],
    "Étiologie",
    "Pharyngite initiale.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Still", "Goutte", "Lyme", "Behçet")))
C(Carte("v70-200-13", "200-10", "biologie", "Arthrite", "unique", 7,
    "Ponction articulaire : quels trois examens demander ?",
    ["Cytologie, bactériologie, cristaux"],
    ["Tube hépariné, pot stérile", "Avant antibiotique"],
    "Biologie",
    "PCR selon contexte.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Cytologie, bactériologie, cristaux", "Glycémie, urée, CRP", "Hémogramme, groupe, TP", "PSA, calcémie, TSH")))
C(Carte("v71-200-01", "200-11", "maladies", "Rotule déboîtée", "unique", 4,
    "Os du genou sorti en dehors puis rentré seul, hémarthrose : quelle lésion ?",
    ["Luxation de la rotule"],
    ["Appréhension", "Vaste médial"],
    "Lésion",
    "On cherche un fragment ostéochondral par radiographies et souvent une IRM.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Luxation de la rotule", "Rupture du tendon quadricipital", "Kyste poplité", "Entorse du péroné")))
C(Carte("v71-200-02", "200-02", "signes", "Poignée de main douloureuse", "unique", 5,
    "Quelle manœuvre serre l’avant-pied ou les têtes métacarpiennes ?",
    ["Squeeze test"],
    ["Douleur à la pression transversale", "PR débutante"],
    "Manœuvre",
    "Positif, il fait adresser au rhumatologue sans attendre.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Squeeze test", "Test de Phalen", "Test de Finkelstein", "Test de Schober")))
C(Carte("v71-200-03", "200-09", "seuils", "Une ponction rassurante", "unique", 1,
    "Arthrose du genou, liquide clair et visqueux : combien d’éléments par millimètre cube ?",
    ["Moins de 2 000"],
    ["Formule sans neutrophiles", "Protides bas"],
    "Cellularité",
    "Au-delà, le liquide est inflammatoire.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Moins de 2 000", "Entre 5 000 et 10 000", "Plus de 20 000", "Plus de 50 000")))
C(Carte("v71-200-04", "200-08", "maladies", "Un orteil qui brûle la nuit", "unique", 1,
    "Métatarso-phalangienne rouge vif, drap insupportable, bière et gibier la veille : quelle maladie ?",
    ["Goutte"],
    ["Urate de sodium", "Colchicine précoce"],
    "Diagnostic",
    "La colchicine agit mieux si elle est précoce.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Goutte", "Hallux valgus", "Fracture de fatigue", "Panaris")))
C(Carte("v71-200-05", "200-08", "maladies", "Le genou à ponctionner ce soir", "unique", 1,
    "Une seule articulation chaude et gonflée, 38,9 °C : quelle urgence écarter avant toute infiltration ?",
    ["Arthrite septique"],
    ["Ponction avant l’antibiotique", "Staphylocoque doré"],
    "Diagnostic",
    "On ponctionne avant l’antibiotique.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Arthrite septique", "Goutte", "Arthrose en poussée", "Hémarthrose")))
C(Carte("v71-200-06", "200-08", "maladies", "Un souvenir de forêt", "unique", 2,
    "Gros genou peu douloureux, promenade en forêt vosgienne trois mois plus tôt : quelle infection ?",
    ["Maladie de Lyme"],
    ["Sérologie ELISA puis western blot", "Doxycycline un mois"],
    "Cause",
    "La doxycycline se donne un mois.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Maladie de Lyme", "Maladie des griffes du chat", "Tuberculose", "Bartonellose")))
C(Carte("v71-200-07", "200-08", "maladies", "Trois signes, bon pronostic", "unique", 2,
    "Femme de 30 ans, chevilles gonflées, nouures des jambes, hiles élargis : quel syndrome ?",
    ["Syndrome de Löfgren"],
    ["Sarcoïdose aiguë", "Guérison spontanée habituelle"],
    "Diagnostic",
    "C’est une sarcoïdose aiguë qui guérit souvent seule.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Syndrome de Löfgren", "Syndrome de Sweet", "Syndrome de Felty", "Syndrome de Reiter")))
C(Carte("v71-200-08", "200-13", "biologie", "Au microscope polarisé", "unique", 1,
    "Liquide de genou trouble, Gram négatif : que chercher en lumière polarisée ?",
    ["Cristaux"],
    ["Urate ou pyrophosphate", "Aiguilles ou bâtonnets"],
    "Élément",
    "L’urate forme des aiguilles, le pyrophosphate des bâtonnets.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Cristaux", "Parasites", "Cellules tumorales", "Bulles de gaz")))
C(Carte("v71-200-09", "200-13", "seuils", "Une frontière au laboratoire", "unique", 3,
    "Liquide synovial : au-dessus de quelle protidorachie articulaire parle-t-on d’exsudat inflammatoire ?",
    ["40 g/L"],
    ["Cellularité supérieure à 2 000/mm³ aussi", "Transsudat au-dessous"],
    "Seuil",
    "La cellularité dépasse aussi 2 000/mm³.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+40 g/L", "4 g/L", "15 g/L", "90 g/L")))
C(Carte("v71-200-10", "200-08", "maladies", "Une fièvre du soir", "unique", 3,
    "Fièvre vespérale, macules saumon fugaces, ferritine à 9 000 : quelle maladie de l’adulte ?",
    ["Still"],
    ["Ferritine glycosylée basse", "Diagnostic d’exclusion"],
    "Maladie",
    "La ferritine glycosylée est basse.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Still", "Behçet", "Whipple", "Horton")))
C(Carte("v71-200-11", "200-10", "biologie", "Des bâtonnets dans le genou", "unique", 2,
    "Pyrophosphate de calcium au microscope polarisé : quelle maladie articulaire ?",
    ["Chondrocalcinose"],
    ["Liseré calcique du ménisque", "Sujet de plus de soixante ans"],
    "Maladie",
    "On l’appelle aussi pseudo-goutte.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Chondrocalcinose", "Goutte", "Ostéochondromatose", "Hémochromatose cutanée")))
C(Carte("v71-200-12", "200-10", "biologie", "Beaucoup de liquide, peu de cellules", "unique", 2,
    "Genou arthrosique gonflé, 400 leucocytes/mm³ : quel type d’épanchement ?",
    ["Mécanique"],
    ["Moins de 2 000 éléments", "Visqueux et clair"],
    "Type",
    "Il est pauvre en cellules et filant.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Mécanique", "Septique", "Hémorragique", "Inflammatoire")))
C(Carte("v71-200-13", "200-10", "biologie", "Trois tubes, jamais un seul", "unique", 1,
    "Liquide articulaire prélevé : que demander systématiquement au laboratoire ?",
    ["Cytologie, bactériologie, cristaux"],
    ["Tube hépariné et flacon stérile", "Moins de 2 000 : mécanique"],
    "Demandes",
    "On peut y ajouter une PCR si une culture est négative.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Cytologie, bactériologie, cristaux", "Glycémie, ferritine, lipides", "Cholestérol, amylase, pH", "Hormones, vitamines, anticorps")))
C(Carte("v71-200-14", "200-04", "prises-en-charge", "Ne pas piquer là", "unique", 1,
    "Genou gonflé sous un placard cutané rouge : quel obstacle à la ponction ?",
    ["Peau infectée"],
    ["Risque d’inoculer l’articulation", "Autre voie d’abord"],
    "Obstacle",
    "On choisit un autre point d’entrée en zone saine.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Peau infectée", "Obésité", "Traitement par AVK", "Prothèse ancienne")))
C(Carte("v71-200-15", "200-04", "imagerie", "Une articulation trop profonde", "unique", 1,
    "Hanche douloureuse fébrile : quel examen montre l’épanchement et guide l’aiguille ?",
    ["Échographie"],
    ["Récessus antérieur bombé", "Au lit du patient"],
    "Examen",
    "La hanche est trop profonde pour chercher un choc rotulien.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Échographie", "Radiographie", "Scintigraphie", "EMG")))
C(Carte("v71-200-16", "200-04", "signes", "Faire flotter la rotule", "unique", 1,
    "Rechercher un épanchement du genou : comment installer la jambe ?",
    ["Étendue, muscle relâché"],
    ["Une main chasse le cul-de-sac", "L’index appuie sur la rotule"],
    "Installation",
    "Un quadriceps contracté masque le signe.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Étendue, muscle relâché", "Fléchie à angle droit", "Croisée sur l’autre", "Pendante au bord du lit")))
C(Carte("v71-200-17", "200-04", "signes", "Des yeux de graisse dans la seringue", "unique", 3,
    "Lipohémarthrose à la ponction : quelle lésion la radiographie doit-elle montrer ?",
    ["Fracture articulaire"],
    ["Moelle osseuse dans la synovie", "Niveau liquide de profil"],
    "Lésion",
    "La graisse vient de la moelle osseuse.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Fracture articulaire", "Rupture méniscale", "Entorse bénigne", "Kyste poplité")))
C(Carte("v71-200-18", "200-11", "etiologies", "Du sang sans trauma", "unique", 2,
    "Hémarthrose spontanée chez un homme jeune : quelle cause rechercher ?",
    ["Un trouble de l’hémostase"],
    ["TCA", "Facteur VIII"],
    "Cause",
    "Hémophilie, surdosage en AVK ou AOD sont en tête.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Un trouble de l’hémostase", "Une goutte", "Une spondyloarthrite", "Une maladie de Lyme")))
C(Carte("v71-200-19", "200-11", "etiologies", "Le genou du skieur", "unique", 2,
    "Genou gonflé dans l’heure après une torsion : quelle cause est la plus fréquente ?",
    ["Une lésion ligamentaire"],
    ["Pivot central", "Craquement"],
    "Cause",
    "Une hémarthrose avec graisse en surface signe une fracture articulaire.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Une lésion ligamentaire", "Une lésion cutanée", "Une bursite prérotulienne", "Une arthrite réactionnelle")))
C(Carte("v71-200-20", "200-11", "imagerie", "Des gouttes de graisse", "unique", 2,
    "Hémarthrose avec globules graisseux à la ponction : que signifient-ils ?",
    ["Une fracture articulaire"],
    ["Moelle osseuse", "Niveau à la radio"],
    "Signification",
    "On parle de lipohémarthrose.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Une fracture articulaire", "Une goutte tophacée", "Une hyperlipidémie", "Une infection à pyogènes")))
C(Carte("v71-200-21", "200-11", "etiologies", "Le sang trop fluide", "unique", 2,
    "Hémarthrose sans chute sous AVK : quelle cause ?",
    ["Un surdosage en anticoagulant"],
    ["INR", "Vitamine K"],
    "Cause",
    "L’hémophilie est la grande cause constitutionnelle.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Un surdosage en anticoagulant", "Une ostéoporose", "Une goutte", "Une borréliose")))
C(Carte("v71-200-22", "200-02", "maladies", "Ni une, ni cinq", "unique", 1,
    "Nombre d’articulations entre 2 et 4 : quel terme ?",
    ["Oligoarthrite"],
    ["Genou et cheville", "Asymétrique"],
    "Terme",
    "Elle est aiguë en dessous de six semaines.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Oligoarthrite", "Monoarthrite", "Polyarthrite", "Périarthrite")))
C(Carte("v71-200-23", "200-02", "signes", "Long à se mettre en route", "unique", 1,
    "Arthrite aiguë : quel signe au lever ?",
    ["Un dérouillage matinal prolongé"],
    ["> 30 minutes", "Rythme inflammatoire"],
    "Signe",
    "L’arthrose dérouille en quelques minutes.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Un dérouillage matinal prolongé", "Un blocage bref et soudain", "Un craquement isolé", "Une hyperlaxité")))
C(Carte("v71-200-24", "200-03", "signes", "Après la journée", "unique", 6,
    "Arthrose du genou : à quel moment souffre-t-on le plus ?",
    ["Le soir"],
    ["Effort", "Soulagement au repos"],
    "Moment",
    "Le dérouillage matinal dure moins de 30 minutes.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Le soir", "Au réveil", "En fin de nuit", "À jeun")))
C(Carte("v71-200-25", "200-03", "signes", "L’heure où la douleur parle", "unique", 6,
    "Interrogatoire d’une articulation : quelle plainte plaide contre l’arthrose ?",
    ["Réveils nocturnes"],
    ["Dérouillage long", "Gonflement"],
    "Plainte",
    "L’exception est la poussée congestive d’arthrose.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Réveils nocturnes", "Craquements", "Gêne en fin de journée", "Douleur à l’escalier")))
C(Carte("v71-200-26", "200-03", "signes", "Le temps de se mettre en route", "unique", 6,
    "Gonarthrose : combien de temps dure la raideur du matin ?",
    ["Moins de 30 minutes"],
    ["Rythme mécanique", "Douleur à la descente"],
    "Durée",
    "Au-delà d’une heure, on cherche un rhumatisme inflammatoire.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Moins de 30 minutes", "Plus de 2 heures", "Toute la matinée", "Plus de 60 minutes")))
C(Carte("v71-200-27", "200-06", "prises-en-charge", "Un genou à ne pas traiter trop vite", "unique", 6,
    "Monoarthrite fébrile : quel geste avant toute prescription ?",
    ["Ponction articulaire"],
    ["Culture et cellules", "Asepsie stricte"],
    "Geste",
    "Les hémocultures la complètent.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ponction articulaire", "Arthrodèse", "Infiltration cortisonée", "Biopsie osseuse")))
C(Carte("v71-200-28", "200-12", "imagerie", "L’aiguille suivie à l’écran", "unique", 3,
    "Épanchement ou arthrite récente de hanche : quelle imagerie guide la ponction ?",
    ["L’échographie"],
    ["Sans irradiation", "Au lit du patient"],
    "Imagerie",
    "Une radiographie normale n’élimine pas une arthrite septique.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+L’échographie", "La scintigraphie", "La radiographie", "L’arthroscanner")))
C(Carte("v71-200-29", "200-12", "imagerie", "Des clichés simples d’abord", "unique", 3,
    "Genou gonflé depuis peu : quelle première imagerie demander ?",
    ["Des radiographies standard"],
    ["Face et profil", "Comparatives"],
    "Imagerie",
    "Les clichés servent aussi de référence pour la suite.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 200", "https://www.rhumatologie.asso.fr"), saisie=unique("+Des radiographies standard", "Une IRM", "Une scintigraphie", "Un arthroscanner")))
