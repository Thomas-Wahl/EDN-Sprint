"""Item 54 · Boiterie chez l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SOFOP = ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org")
PED = ("Collège national des pédiatres universitaires · Pédiatrie, item 54 Boiterie", "https://www.sfpediatrie.com")
GPIP = ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com")

LOT = Lot(items=[54], theme={54: "ped"}, icone={54: "joint"}, etiquette={54: "Boiterie de l’enfant"})
C = LOT.cartes.append

C(Carte("boit-definition", "54-01", "signes", "Définition de la boiterie", "sort", 2,
    "Boiterie d’esquive ou d’équilibration ?",
    ["Appui raccourci douloureux : esquive"],
    ["Douleur", "Tronc"],
    "Types",
    "La boiterie est une asymétrie de la marche ; chez l’enfant, elle est toujours pathologique. Boiterie d’esquive : douloureuse, temps d’appui raccourci sur le membre atteint. Boiterie d’équilibration (de Trendelenburg) : non douloureuse, inclinaison du tronc du côté atteint à l’appui par insuffisance des moyens fessiers (luxation de hanche, inégalité de longueur, atteinte neurologique). Un refus de marcher chez le petit enfant a la même valeur qu’une boiterie.",
    SOFOP, saisie=tri("Esquive", "Équilibration", a=["Temps d’appui raccourci", "Douleur à l’appui", "Fracture sous-périostée"], b=["Inclinaison du tronc vers le côté atteint", "Insuffisance des moyens fessiers", "Luxation de hanche négligée"])))
C(Carte("boit-fievre", "54-02", "prises-en-charge", "Boiterie fébrile", "single", 1,
    "Boiterie fébrile chez l’enfant : diagnostic à évoquer en premier ?",
    ["Infection ostéoarticulaire"],
    ["Ne pas méconnaître", "Fièvre"],
    "Urgence",
    "Toute boiterie fébrile est une infection ostéoarticulaire (arthrite septique, ostéomyélite, spondylodiscite) jusqu’à preuve du contraire : urgence diagnostique et thérapeutique. Ne pas poser le diagnostic de synovite aiguë transitoire chez un enfant fébrile. Bilan en urgence (NFS, CRP, hémocultures, échographie, radiographies, ponction articulaire si épanchement) avant antibiothérapie.",
    GPIP, saisie=unique("+Infection ostéoarticulaire", "Synovite aiguë transitoire", "Ostéochondrite primitive de hanche", "Épiphysiolyse fémorale supérieure", "Douleurs de croissance")))
C(Carte("boit-examen", "54-03", "signes", "Interrogatoire et examen clinique", "multi", 1,
    "Boiterie de l’enfant : éléments essentiels de l’examen ?",
    ["Examen de la hanche, du rachis, de tout le membre"],
    ["Douleur projetée", "Examen complet"],
    "Examen",
    "Interrogatoire : âge, ancienneté, mode d’installation, traumatisme (souvent anodin ou absent), fièvre, douleur (siège, horaire mécanique ou inflammatoire, nocturne), contexte (infection récente, obésité, puberté), altération de l’état général. Examen : observer la marche, examiner tout le membre, la hanche systématiquement (limitation de la rotation interne et de l’abduction) car une douleur de hanche est souvent projetée au genou, le rachis (raideur), l’abdomen, la peau (porte d’entrée, ecchymoses : maltraitance), les ganglions et la rate (hémopathie), l’examen neurologique.",
    SOFOP, saisie=multiple("+Examiner la hanche même si l’enfant montre le genou", "+Rechercher des ecchymoses inexpliquées", "+Examiner le rachis", "+Rechercher une hépatosplénomégalie", "Limiter l’examen à l’articulation désignée", "Ne pas observer la marche")))
C(Carte("boit-examens", "54-04", "imagerie", "Examens complémentaires", "multi", 2,
    "Examens de première intention devant une boiterie de l’enfant ?",
    ["Radiographies du bassin et du segment douloureux"],
    ["Bassin", "Biologie"],
    "Examens",
    "Première intention : radiographies du bassin de face et des hanches de profil (Lauenstein, indispensable pour l’épiphysiolyse) et du segment douloureux ; échographie de hanche (épanchement, guide la ponction) ; NFS, CRP (± VS) en cas de fièvre ou de signes généraux, hémocultures. Ponction articulaire si épanchement fébrile. Deuxième intention : IRM (ostéomyélite précoce, radiographie normale les 10 à 15 premiers jours ; ostéochondrite débutante ; tumeur), scintigraphie osseuse. Frottis sanguin, voire myélogramme, si cytopénie ou douleurs osseuses diffuses (leucémie).",
    SOFOP, saisie=multiple("+Radiographie du bassin de face", "+Radiographie des hanches de profil", "+Échographie de hanche", "+NFS et CRP si fièvre", "Scanner corps entier d’emblée", "Scintigraphie de première intention")))
C(Carte("boit-arbre", "54-05", "etiologies", "Orientation diagnostique", "order", 2,
    "Ordonnez la démarche devant une boiterie de l’enfant.",
    ["Fièvre, traumatisme, examen, radiographies"],
    ["Fièvre", "Imagerie"],
    "Arbre décisionnel",
    "Arbre décisionnel : 1) Fièvre ? → infection ostéoarticulaire jusqu’à preuve du contraire (bilan en urgence). 2) Traumatisme ? → fracture (dont fracture sous-périostée du tibia chez le petit), penser à la maltraitance. 3) Examen localisant (hanche, genou, rachis, pied). 4) Radiographies : si anormales → étiologie selon l’âge (ostéochondrite, épiphysiolyse, tumeur) ; si normales et hanche douloureuse → échographie. 5) Synovite aiguë transitoire = diagnostic d’élimination, réévaluation à J7-J10 ; si persistance → IRM, biologie, avis spécialisé.",
    PED, saisie=ordre("Rechercher une fièvre", "Rechercher un traumatisme", "Examen clinique localisant", "Radiographies orientées", "Réévaluation à une semaine")))
C(Carte("boit-ioa", "54-06", "maladies", "Arguments pour une infection ostéoarticulaire", "multi", 1,
    "Arguments pour une arthrite septique de hanche chez l’enfant ?",
    ["Fièvre, refus d’appui, CRP élevée, épanchement"],
    ["Kocher", "Kingella"],
    "Infection",
    "Arguments : fièvre (> 38,5 °C), refus d’appui, douleur vive à la mobilisation passive, attitude antalgique, CRP élevée (> 20 mg/L), hyperleucocytose, épanchement échographique (critères de Kocher : fièvre, refus d’appui, VS > 40 mm, leucocytes > 12 G/L). La CRP peut être peu élevée avec Kingella kingae (enfant de 6 mois à 4 ans, germe le plus fréquent à cet âge ; PCR spécifique sur liquide articulaire). Staphylococcus aureus prédomine après 4 ans. Ponction articulaire avant antibiothérapie ; lavage chirurgical si pus.",
    GPIP, saisie=multiple("+Refus d’appui", "+Douleur à la mobilisation passive", "+CRP élevée", "+Épanchement à l’échographie", "Apyrexie et bon état général", "Kingella kingae fréquent chez l’adolescent")))
C(Carte("boit-age", "54-07", "etiologies", "Boiterie non fébrile selon l’âge", "match", 2,
    "Associez chaque cause de boiterie non fébrile à l’âge typique.",
    ["Épiphysiolyse → adolescent pubère obèse"],
    ["Âge", "Hanche"],
    "Selon l’âge",
    "Avant 3 ans : fracture sous-périostée du tibia (toddler’s fracture), maltraitance, luxation congénitale de hanche découverte à la marche (boiterie d’équilibration). 3 à 8 ans : synovite aiguë transitoire (« rhume de hanche », après une infection ORL, diagnostic d’élimination), ostéochondrite primitive de hanche (Legg-Perthes-Calvé, garçon de 4 à 8 ans). 10 à 16 ans : épiphysiolyse fémorale supérieure (adolescent pubère, en surpoids ; urgence chirurgicale, ne pas laisser appuyer), apophysites (Osgood-Schlatter). À tout âge : tumeurs osseuses, leucémie, arthrite juvénile idiopathique.",
    SOFOP, saisie=appariement(("Épiphysiolyse fémorale supérieure", "Adolescent pubère en surpoids"), ("Ostéochondrite primitive de hanche", "Garçon de 4 à 8 ans"), ("Fracture sous-périostée du tibia", "Enfant de 1 à 3 ans"), ("Synovite aiguë transitoire", "Enfant de 3 à 8 ans après infection ORL"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "boit-definition": "edn-054-01-v58",
    "boit-examens": "edn-054-04-v58",
    "boit-fievre": "lot-054-02",
    "boit-examen": "lot-054-03",
    "boit-arbre": "lot-054-05",
    "boit-ioa": "lot-054-06",
    "boit-age": "lot-054-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("boit-v-hanche", "054-03", "signes", "Examen d’une boiterie de l’enfant", "single", 6,
    "Enfant, boiterie avec douleur du genou, genou normal à l’examen : examiner ?",
    ["La hanche"],
    ["Douleur projetée", "Épiphysiolyse", "Nerf obturateur"],
    "Douleur rapportée",
    "Boiterie de l’enfant : interrogatoire (âge, fièvre, traumatisme, horaire de la douleur), examen de la marche, de la hanche (mobilité, rotation interne), du rachis, de tout le membre et de l’abdomen. Une gonalgie peut traduire une atteinte de hanche (épiphysiolyse, ostéochondrite).",
    SOFOP, saisie=unique("+La hanche", "Le pied", "Le rachis cervical", "L’abdomen")))
C(Carte("boit-v-perthes", "054-05", "maladies", "Arbre diagnostique de la boiterie", "single", 6,
    "Garçon de {4-8} ans, boiterie sans fièvre ni traumatisme, rotation interne limitée : diagnostic ?",
    ["Maladie de Legg-Perthes-Calvé"],
    ["Ostéochondrite", "Tête fémorale", "Nécrose"],
    "Selon l’âge",
    "Orientation selon l’âge et la fièvre : avant 3 ans (fracture, IOA, maltraitance), 3-8 ans (synovite aiguë transitoire, ostéochondrite primitive de hanche : Legg-Perthes-Calvé), après 10 ans (épiphysiolyse fémorale supérieure). Toute fièvre fait évoquer une IOA.",
    PED, saisie=unique("+Maladie de Legg-Perthes-Calvé", "Synovite aiguë transitoire", "Arthrite septique", "Maladie de Scheuermann")))
C(Carte("boit-v-septic", "054-06", "signes", "Arguments pour une IOA de l’enfant", "truefalse", 6,
    "Arthrite septique de hanche de l’enfant : vrai ou faux ?",
    ["Fièvre, refus d’appui, CRP, épanchement"],
    ["Température", "Germe", "Inflammation"],
    "Urgence",
    "Arguments pour une arthrite septique : fièvre, refus d’appui, douleur intense, CRP élevée, épanchement à l’échographie. Germes : Kingella kingae (avant 4 ans), Staphylococcus aureus. Une CRP normale précoce ne l’élimine pas : ponction au moindre doute.",
    GPIP, saisie=vrai_faux("V Fièvre et refus d’appui évoquent une arthrite septique | Fièvre et refus d’appui évoquent une synovite transitoire",
                           "V Kingella kingae est fréquent avant 4 ans | Kingella kingae est fréquent après 15 ans",
                           "F Une CRP normale élimine l’arthrite septique | Une CRP normale n’élimine pas l’arthrite septique")))
C(Carte("boit-w-exam", "054-03", "signes", "Interrogatoire et examen", "single", 6,
    "Boiterie de l’enfant : articulation à examiner devant une douleur du genou ?",
    ["Hanche"],
    ["Douleur projetée", "Obturateur", "Rotation"],
    "Piège classique",
    "Une douleur du genou chez l’enfant peut être projetée d’une pathologie de hanche (épiphysiolyse, ostéochondrite, arthrite) : examiner systématiquement la hanche (rotation interne, abduction). Interrogatoire : traumatisme, fièvre, durée, horaire.",
    SOFOP, saisie=unique("+Hanche", "Cheville", "Rachis cervical", "Articulation sacro-iliaque controlatérale")))
C(Carte("boit-w-arbre", "054-05", "methodologie", "Arbre décisionnel", "single", 6,
    "Adolescent obèse, boiterie, rotation externe à la flexion de hanche : diagnostic ?",
    ["Épiphysiolyse fémorale supérieure"],
    ["Drehmann", "Profil", "Urgence"],
    "Orientation selon l’âge",
    "Orientation selon l’âge : 1-3 ans (traumatisme, infection, fracture du bambin), 4-8 ans (rhume de hanche, ostéochondrite de Legg-Perthes-Calvé), adolescent (épiphysiolyse : signe de Drehmann, urgence chirurgicale). Toujours penser tumeur et infection.",
    SOFOP, saisie=unique("+Épiphysiolyse fémorale supérieure", "Rhume de hanche", "Ostéochondrite primitive", "Fracture du bambin de la diaphyse tibiale")))
C(Carte("boit-w-ioa", "054-06", "germes", "Infection ostéoarticulaire", "single", 6,
    "Enfant de {2-3} ans, arthrite septique : germe le plus fréquent ?",
    ["Kingella kingae"],
    ["Petit enfant", "PCR", "Oropharynx"],
    "Germe de l’âge",
    "Infections ostéoarticulaires de l’enfant : Kingella kingae (6 mois-4 ans, PCR spécifique), Staphylococcus aureus (tout âge), streptocoque A. Arguments : fièvre, douleur, impotence, CRP élevée, épanchement à l’échographie.",
    GPIP, saisie=unique("+Kingella kingae", "Escherichia coli", "Pseudomonas", "Mycobacterium tuberculosis")))
C(Carte("boit-w-def", "054-01", "signes", "Définition", "single", 6,
    "Boiterie d’esquive : mécanisme ?",
    ["Raccourcir l’appui douloureux"],
    ["Douleur", "Pas court", "Évitement"],
    "Type de boiterie",
    "Boiterie : asymétrie de la marche. Esquive : appui raccourci sur le membre douloureux (douleur). Équilibration (Trendelenburg) : bascule du tronc par insuffisance des abducteurs ou anomalie mécanique de la hanche, non douloureuse.",
    PED, saisie=unique("+Raccourcir l’appui douloureux", "Compenser une faiblesse", "Inégalité de longueur", "Bascule du tronc par insuffisance des abducteurs")))
C(Carte("boit-w-feb", "054-02", "prises-en-charge", "Boiterie fébrile", "single", 6,
    "Boiterie fébrile chez l’enfant : diagnostic à éliminer en urgence ?",
    ["Infection ostéoarticulaire"],
    ["Fièvre", "Urgence", "Ponction"],
    "Priorité",
    "Toute boiterie fébrile chez l’enfant est une infection ostéoarticulaire jusqu’à preuve du contraire : CRP, NFS, hémocultures, échographie (épanchement), radiographies, ± ponction articulaire avant antibiothérapie.",
    GPIP, saisie=unique("+Infection ostéoarticulaire", "Rhume de hanche", "Ostéochondrite", "Trouble de la marche psychogène")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("boit-y-ar1", "054-05", "prises-en-charge", "Boiterie fébrile", "truefalse", 4,
    "Enfant qui boite avec de la fièvre : vrai ou faux ?",
    ["Vrai"],
    ["Urgence", "Infection", "Bilan"],
    "Fièvre",
    "Arbre décisionnel : 1) Fièvre ? → infection ostéoarticulaire jusqu’à preuve du contraire, bilan en urgence (NFS, CRP, hémocultures, imagerie, ponction).",
    GPIP, saisie=vrai_faux("V La fièvre impose de rechercher une infection ostéoarticulaire | La fièvre oriente vers une synovite transitoire",
                         "V Le bilan est fait en urgence | Le bilan est différé d’une semaine",
                         "V La CRP fait partie du bilan | Le bilan se limite à la radiographie")))
C(Carte("boit-y-ar2", "054-05", "signes", "Boiterie traumatique du petit", "single", 5,
    "Enfant de {2-3} ans, boiterie après une chute minime, radiographie peu parlante : fracture typique ?",
    ["Fracture sous-périostée du tibia"],
    ["Toddler", "Jambe", "Spirale"],
    "Traumatisme",
    "2) Traumatisme ? → fracture, dont fracture sous-périostée du tibia chez le petit (toddler fracture) ; penser à la maltraitance si le mécanisme est incohérent.",
    SOFOP, saisie=unique("+Fracture sous-périostée du tibia", "Épiphysiolyse fémorale", "Ostéochondrite de hanche", "Ostéome ostéoïde du col du fémur droit")))
C(Carte("boit-y-ar3", "054-05", "maladies", "Synovite aiguë transitoire", "truefalse", 5,
    "Synovite aiguë transitoire de hanche : vrai ou faux ?",
    ["Vrai"],
    ["Élimination", "Âge", "Fièvre"],
    "Rhume de hanche",
    "Synovite aiguë transitoire (rhume de hanche) = diagnostic d’élimination : enfant de 3 à 8 ans, apyrétique, après une virose, échographie avec épanchement, évolution favorable en quelques jours ; revoir l’enfant.",
    SOFOP, saisie=vrai_faux("V C’est un diagnostic d’élimination | C’est un diagnostic posé d’emblée sans examen",
                          "V L’enfant est apyrétique | L’enfant a une fièvre à 39,5 °C",
                          "V L’évolution est favorable en quelques jours | L’évolution dure plusieurs mois")))
C(Carte("boit-y-ar4", "054-05", "imagerie", "Hanche douloureuse", "match", 5,
    "Associez la situation à l’examen de première intention.",
    ["Hanche douloureuse : échographie", "Radiographies anormales : étiologie selon l’âge", "Fièvre : bilan infectieux urgent"],
    ["Épanchement", "Âge", "Infection"],
    "Imagerie",
    "Hanche douloureuse → échographie (épanchement) ; radiographies systématiques, si anormales → étiologie selon l’âge (ostéochondrite primitive de hanche, épiphysiolyse) ; fièvre → bilan infectieux urgent.",
    SOFOP, saisie=appariement(("Hanche douloureuse", "Échographie"), ("Radiographies anormales", "Étiologie selon l’âge"), ("Boiterie fébrile", "Bilan infectieux urgent"))))
C(Carte("boit-y-ar5", "054-05", "etiologies", "Étiologies selon l’âge", "sort", 5,
    "Range chaque cause de boiterie selon l’âge typique.",
    ["4-8 ans : ostéochondrite", "Adolescent : épiphysiolyse"],
    ["Âge", "Puberté", "Garçon"],
    "Âge",
    "Ostéochondrite primitive de hanche (Legg-Perthes-Calvé) : garçon de 4 à 8 ans. Épiphysiolyse fémorale supérieure : adolescent en surpoids, en période pubertaire.",
    SOFOP, saisie=tri("Enfant de 4 à 8 ans", "Adolescent", a=("Ostéochondrite primitive de hanche", "Synovite aiguë transitoire"), b=("Épiphysiolyse fémorale supérieure", "Maladie d’Osgood-Schlatter"))))

# --- couverture 2026-12 (vague 3) ---
C(Carte("boit-z-interro", "054-03", "signes", "Interrogatoire de la boiterie", "multi", 5,
    "Boiterie de l’enfant : éléments de l’interrogatoire ?",
    ["Mode d’installation", "Horaire de la douleur", "Infection récente", "Traumatisme"],
    ["Anamnèse", "Fièvre", "Chronologie"],
    "Interrogatoire",
    "Interrogatoire : âge, mode d’installation (brutal ou progressif), traumatisme, horaire mécanique ou inflammatoire, fièvre, infection récente (rhinopharyngite avant une synovite), altération de l’état général.",
    SOFOP, saisie=multiple("+Mode d’installation", "+Horaire de la douleur", "+Infection récente", "+Traumatisme", "Groupe sanguin des parents", "Rang dans la fratrie")))
C(Carte("boit-z-ri", "054-03", "signes", "Examen de la hanche", "single", 5,
    "Boiterie de l’enfant : signe d’examen de hanche le plus précoce ?",
    ["Limitation de la rotation interne"],
    ["Décubitus", "Comparatif", "Mobilité"],
    "Hanche",
    "L’examen compare les deux hanches en décubitus : la limitation de la rotation interne est le signe le plus précoce d’une atteinte de hanche ; une gonalgie peut traduire une atteinte de hanche.",
    SOFOP, saisie=unique("+Limitation de la rotation interne", "Abolition du réflexe rotulien", "Amyotrophie isolée du quadriceps", "Raccourcissement du membre de 5 cm")))
C(Carte("boit-z-aeg", "054-03", "signes", "Boiterie fébrile", "single", 5,
    "Boiterie, fièvre et altération de l’état général chez l’enfant : hypothèse prioritaire ?",
    ["Infection ostéoarticulaire"],
    ["Urgence", "CRP", "Ponction"],
    "Drapeau rouge",
    "Une boiterie fébrile avec altération de l’état général fait évoquer en priorité une infection ostéoarticulaire (arthrite, ostéomyélite), sans oublier une hémopathie ou une tumeur.",
    GPIP, saisie=unique("+Infection ostéoarticulaire", "Synovite aiguë transitoire de hanche", "Ostéochondrite primitive de hanche", "Épiphysiolyse fémorale supérieure")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("boit-e-sat1", "054-02", "maladies", "Synovite et fièvre", "single", 4,
    "Enfant fébrile qui boite : retenir une synovite aiguë transitoire ?",
    ["Non, infection d’abord"],
    ["Rhume de hanche", "Ponction", "CRP"],
    "Règle",
    "Ne pas poser le diagnostic de synovite aiguë transitoire chez un enfant fébrile : rechercher d’abord une infection ostéoarticulaire (arthrite septique, ostéomyélite), avec ponction articulaire si épanchement.",
    SOFOP, saisie=unique("+Non, infection d’abord", "Oui, très probable", "Oui, si moins de 3 ans", "Non, fracture d’abord")))
C(Carte("boit-e-ponc1", "054-02", "prises-en-charge", "Épanchement de hanche fébrile", "single", 5,
    "Boiterie fébrile, épanchement de hanche à l’échographie : geste ?",
    ["Ponction articulaire"],
    ["Arthrite", "Germe", "Kingella"],
    "Geste",
    "Boiterie fébrile avec épanchement : ponction articulaire en urgence (avant antibiotiques, avec hémocultures) pour rechercher une arthrite septique.",
    SOFOP, saisie=unique("+Ponction articulaire", "Traction", "Plâtre", "IRM")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("boit-d-def1", "054-01", "signes", "Refus de marcher", "single", 4,
    "Jeune enfant qui refuse soudain de marcher : valeur ?",
    ["Équivalent de boiterie"],
    ["Petit enfant", "Asymétrie"],
    "Même sens",
    "La boiterie est une asymétrie de la marche ; elle est pathologique chez l’enfant. Chez le petit enfant, un refus de marcher a la même valeur. Boiterie d’esquive : appui raccourci douloureux. Boiterie d’équilibration (Trendelenburg) : anomalie mécanique de la hanche ou inégalité de longueur.",
    SOFOP, saisie=unique("+Équivalent de boiterie", "Caprice à ignorer", "Retard de développement", "Trouble anxieux")))
C(Carte("boit-d-def2", "054-01", "signes", "Boiterie d’équilibration", "single", 5,
    "Bascule du tronc du côté de l’appui à la marche : type de boiterie ?",
    ["Équilibration"],
    ["Trendelenburg", "Hanche"],
    "Mécanique",
    "Boiterie d’équilibration (Trendelenburg) : bascule du tronc vers le côté de l’appui, indolore, par anomalie mécanique de la hanche ou inégalité de longueur. Esquive : appui raccourci par douleur.",
    SOFOP, saisie=unique("+Équilibration", "Esquive", "Fauchage", "Steppage")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("boit-b-ioa2", "054-06", "biologie", "Ponction articulaire", "single", 5,
    "Arthrite septique de l’enfant suspectée : moment de la ponction ?",
    ["Avant antibiothérapie"],
    ["Liquide articulaire", "Germe"],
    "Ordre",
    "Ponction articulaire avant antibiothérapie, avec culture et PCR Kingella.",
    GPIP, saisie=unique("+Avant antibiothérapie", "Après 48 heures d’antibiotiques", "Seulement si échec du traitement", "Au contrôle à 10 jours")))
C(Carte("boit-b-ioa3", "054-06", "etiologies", "Staphylocoque", "single", 5,
    "Ostéomyélite de l’enfant de {6-12} ans : germe prédominant ?",
    ["Staphylococcus aureus"],
    ["Hématogène", "Âge"],
    "Germe",
    "Après 4 ans, Staphylococcus aureus prédomine.",
    GPIP, saisie=unique("+Staphylococcus aureus", "Kingella kingae", "Salmonella", "Pseudomonas aeruginosa")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("boit-r-ex1", "054-04", "imagerie", "Boiterie de l’enfant : imagerie", "match", 5,
    "Associer situation et apport de l’imagerie",
    ["Associer"],
    ["Bassin", "Enfant"],
    "Examens",
    "Radiographies de bassin face et profil en première intention ; profil (Lauenstein) indispensable pour l’épiphysiolyse ; échographie : épanchement, guide la ponction ; ostéomyélite : radiographie normale les 10 à 15 premiers jours (IRM) ; ponction articulaire si épanchement fébrile ; NFS si douleurs osseuses diffuses (leucémie).",
    SOFOP, saisie=appariement(("Épiphysiolyse", "Profil de hanche"), ("Épanchement", "Échographie"), ("Ostéomyélite débutante", "IRM"), ("Arthrite septique suspectée", "Ponction articulaire"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("boit-i-age1", "054-07", "etiologies", "Boiterie non fébrile selon l’âge", "match", 4,
    "Âge et cause de boiterie non fébrile : appariez.",
    ["Appariement"],
    ["Enfant", "Âge"],
    "Étiologies",
    "Début de la marche : luxation congénitale de hanche découverte à la marche, boiterie d’équilibration. 3-8 ans : synovite aiguë transitoire (diagnostic d’élimination), ostéochondrite (Legg-Perthes-Calvé). 10 à 16 ans : épiphysiolyse fémorale supérieure. À tout âge : arthrite juvénile idiopathique, tumeur, maltraitance.",
    SOFOP, saisie=appariement(("Début de la marche", "Luxation congénitale de hanche"), ("4 à 8 ans", "Legg-Perthes-Calvé"), ("10 à 16 ans", "Épiphysiolyse fémorale"), ("3 à 6 ans, rhume récent", "Synovite aiguë transitoire"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("boit-c-exa1", "054-03", "signes", "Examen d’un enfant qui boite", "multiple", 3,
    "Enfant qui boite : temps de l’examen clinique ?",
    ["Observer la marche", "Comparer les deux hanches", "Chercher une porte d’entrée"],
    ["Boiterie", "Hanche"],
    "Examen",
    "Observer la marche, examiner l’ensemble du membre (une gonalgie peut traduire une atteinte de hanche), comparer les deux hanches en décubitus (rotation interne), chercher une porte d’entrée cutanée, une fièvre, une altération de l’état général ; rhinopharyngite récente avant une synovite.",
    SOFOP, saisie=multiple("+Observer la marche", "+Comparer les deux hanches", "+Chercher une porte d’entrée", "Toucher rectal", "Fond d’œil")))
C(Carte("boit-c-exa2", "054-03", "signes", "Gonalgie de l’enfant", "unique", 3,
    "Enfant, douleur du genou isolée : articulation à examiner aussi ?",
    ["Hanche"],
    ["Douleur projetée", "Boiterie"],
    "Piège",
    "Une gonalgie peut traduire une atteinte de hanche (douleur projetée) : épiphysiolyse, ostéochondrite, arthrite.",
    SOFOP, saisie=unique("+Hanche", "Cheville", "Épaule", "Rachis cervical")))
C(Carte("boit-c-exa3", "054-03", "signes", "Interrogatoire d’une boiterie", "truefalse", 2,
    "Boiterie de l’enfant, interrogatoire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anamnèse", "Enfant"],
    "Interrogatoire",
    "Rechercher traumatisme, fièvre, altération de l’état général, rhinopharyngite avant une synovite, porte d’entrée, horaire de la douleur ; une altération de l’état général fait évoquer une hémopathie ou une tumeur.",
    SOFOP, saisie=vrai_faux("V Rhinopharyngite récente : synovite | Rhinopharyngite récente : épiphysiolyse", "V Altération de l’état général : alerte | Altération de l’état général : banale", "V Porte d’entrée cutanée recherchée | Porte d’entrée cutanée sans intérêt")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("boit-s2-feb1", "054-02", "prises-en-charge", "Boiterie fébrile de l’enfant", "truefalse", 2,
    "Boiterie fébrile de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Fièvre"],
    "Urgence",
    "Boiterie fébrile : infection ostéoarticulaire (arthrite septique, ostéomyélite) jusqu’à preuve du contraire, urgence diagnostique. Bilan en urgence : NFS, CRP, hémocultures, radiographies, échographie (épanchement) ; ponction articulaire si épanchement pour rechercher une arthrite septique. Ne pas poser le diagnostic de synovite aiguë transitoire chez un enfant fébrile.",
    SOFOP, saisie=vrai_faux("V Infection à éliminer en urgence | Rhume de hanche à retenir", "V Épanchement : ponction | Épanchement : surveillance", "V Hémocultures au bilan | Hémocultures inutiles")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("boit-d3-tren1", "054-01", "signes", "Boiterie de Trendelenburg", "unique", 2,
    "Boiterie d’équilibration : mécanisme ?",
    ["Insuffisance des moyens fessiers"],
    ["Hanche", "Marche"],
    "Mécanisme",
    "Boiterie : asymétrie de la marche, elle est pathologique chez l’enfant ; boiterie d’esquive : raccourcissement de l’appui douloureux ; boiterie d’équilibration (de Trendelenburg) : bascule du tronc du côté de l’appui, par insuffisance des moyens fessiers ou anomalie mécanique de la hanche ; inégalité de longueur.",
    SOFOP, saisie=unique("+Insuffisance des moyens fessiers", "Appui douloureux raccourci", "Raideur du genou", "Pied plat valgus avec raccourcissement du tendon d’Achille")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-054-01", "054-06", "imagerie", "Boiterie de l’enfant", "unique", 4,
    "Boiterie fébrile, radiographie normale : quel examen montre l’épanchement de hanche ?",
    ["Échographie"],
    ["Ponction guidée", "Sans irradiation"],
    "Exploration",
    "L’échographie détecte l’épanchement et guide la ponction si arthrite septique suspectée.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Échographie", "Scintigraphie", "Scanner", "Électromyogramme")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-054-02", "054-04", "imagerie", "Boiterie de l’enfant", "unique", 5,
    "Adolescent en surpoids qui boite : quelle incidence demander avec le bassin de face ?",
    ["Profil de hanche"],
    ["Rotation interne limitée", "Douleur du genou possible"],
    "Imagerie",
    "Le profil montre le glissement de l’épiphyse, parfois invisible de face.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Profil de hanche", "Profil du genou", "Trois quarts du rachis", "Face du pied")))
C(Carte("v70-054-03", "054-06", "scores", "Boiterie fébrile", "unique", 6,
    "Fièvre, refus d’appui, leucocytes et VS élevés : que prédit le score de Kocher ?",
    ["Arthrite septique de hanche"],
    ["Quatre critères", "Enfant"],
    "Évaluation",
    "Quatre critères présents : probabilité supérieure à 90 %.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Arthrite septique de hanche", "Maladie de Legg-Calvé-Perthes", "Épiphysiolyse", "Leucémie aiguë")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-054-04", "054-01", "signes", "Boiterie de l’enfant", "unique", 7,
    "Boiterie : quelle marche révèle une faiblesse du moyen fessier ?",
    ["Dandinante"],
    ["Signe de Trendelenburg", "Hanche luxée"],
    "Sémiologie",
    "Bilatérale, elle évoque une luxation ou une myopathie.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Dandinante", "Fauchante", "Digitigrade", "Talonnante")))
C(Carte("v70-054-05", "054-02", "imagerie", "Boiterie fébrile", "unique", 7,
    "Boiterie fébrile, échographie de hanche normale : que penser ensuite ?",
    ["Ostéomyélite"],
    ["IRM", "Hémocultures"],
    "Imagerie",
    "Les radiographies sont normales au début.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Ostéomyélite", "Rhume de hanche", "Ostéochondrite", "Entorse")))
C(Carte("v70-054-06", "054-06", "medicaments", "Infection ostéoarticulaire", "unique", 7,
    "Arthrite septique de l’enfant : quel antibiotique probabiliste ?",
    ["Céfazoline"],
    ["S. aureus et Kingella couverts", "Voie veineuse"],
    "Antibiothérapie",
    "Relais oral dès l’amélioration, durée totale 2 à 3 semaines.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Céfazoline", "Amoxicilline", "Azithromycine", "Cotrimoxazole")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-054-07", "054-01", "signes", "Boiterie de l’enfant", "unique", 7,
    "Boiterie d’esquive : que devient le temps d’appui ?",
    ["Raccourci"],
    ["Douleur", "Côté malade"],
    "Sémiologie",
    "Équilibration : tronc qui bascule.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Raccourci", "Allongé", "Supprimé des deux côtés", "Dédoublé")))
C(Carte("v70-054-08", "054-07", "signes", "Boiterie de l’enfant", "unique", 7,
    "Garçon de 6 ans, boiterie sans fièvre, limitation de l’abduction : quelle maladie ?",
    ["Ostéochondrite de la hanche"],
    ["Legg-Perthes-Calvé", "Tête fémorale condensée"],
    "Sémiologie",
    "IRM si radiographie normale.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Ostéochondrite de la hanche", "Épiphysiolyse", "Arthrite septique", "Rachitisme")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-054-09", "054-04", "signes", "Boiterie de l’enfant", "unique", 7,
    "Boiterie fébrile de l’enfant : au-delà de quelle CRP craindre une arthrite septique ?",
    ["20 mg/L"],
    ["Critères de Kocher-Caird", "Appui impossible"],
    "Seuil",
    "Ponction articulaire.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+20 mg/L", "0,2 mg/L", "200 mg/L", "400 mg/L")))
C(Carte("v71-054-01", "054-04", "imagerie", "Ostéochondrite de hanche", "unique", 8,
    "Ostéochondrite primitive de hanche : quel signe radiographique précoce montre l’incidence de profil ?",
    ["Fracture sous-chondrale en coup d’ongle"],
    ["Garçon de 4 à 8 ans", "Boiterie indolore"],
    "Signe",
    "Cette ligne claire sous-chondrale précède la condensation puis la fragmentation de l’épiphyse. L’IRM est positive plus tôt.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Fracture sous-chondrale en coup d’ongle", "Tête fémorale fragmentée", "Cotyle dysplasique", "Fermeture du cartilage de croissance")))
C(Carte("v71-054-02", "054-06", "germes", "Os de l’écolier", "unique", 3,
    "Quelle bactérie infecte le plus souvent l’os après 4 ans ?",
    ["Staphylococcus aureus"],
    ["Métaphyse", "Céfazoline"],
    "Bactérie",
    "Avant 4 ans, c’est Kingella kingae. Salmonelle chez le drépanocytaire.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Staphylococcus aureus", "Kingella kingae", "Pneumocoque", "Salmonelle")))
C(Carte("v71-054-03", "054-06", "imagerie", "Eau dans la hanche", "unique", 3,
    "Quel examen trouve un épanchement de hanche chez l’enfant boiteux ?",
    ["Échographie"],
    ["Rapide, sans irradiation", "Ne dit pas s’il est infecté"],
    "Examen",
    "Un épanchement fébrile se ponctionne.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Échographie", "Radiographie", "Scintigraphie", "Arthroscopie")))
C(Carte("v71-054-04", "054-06", "medicaments", "Antibiotique de la hanche", "unique", 7,
    "Quelle céphalosporine vise staphylocoque et Kingella ?",
    ["Céfazoline"],
    ["Staphylocoque et Kingella", "Relais oral précoce"],
    "Antibiotique",
    "Relais oral vers trois jours si l’évolution est bonne, dix jours en tout.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Céfazoline", "Gentamicine seule", "Fosfomycine", "Doxycycline")))
C(Carte("v71-054-05", "054-06", "prises-en-charge", "Hémocultures de l’enfant", "unique", 4,
    "Arthrite de l’enfant : quand prélever les hémocultures ?",
    ["Avant antibiothérapie"],
    ["Même si le liquide articulaire est prélevé", "Kingella kingae par PCR"],
    "Moment",
    "Une dose d’antibiotique suffit à stériliser les cultures.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Avant antibiothérapie", "Après 48 heures de traitement", "Au retour du bloc", "À la sortie")))
C(Carte("v71-054-06", "054-06", "maladies", "Tête fémorale menacée", "unique", 5,
    "Quelle infection peut nécroser la tête fémorale d’un enfant ?",
    ["Arthrite septique de hanche"],
    ["Refus d’appui", "Ponction en urgence"],
    "Infection",
    "La pression du pus écrase les vaisseaux de la tête.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Arthrite septique de hanche", "Spondylodiscite", "Ostéomyélite du tibia", "Ténosynovite")))
C(Carte("v71-054-07", "054-01", "signes", "Refus de poser le pied", "unique", 3,
    "Tout-petit qui ne veut plus poser le pied : comment l’interpréter ?",
    ["Équivalent de boiterie"],
    ["Examen de la hanche", "Fièvre à chercher"],
    "Interprétation",
    "On explore comme si l’enfant boitait.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Équivalent de boiterie", "Caprice", "Retard moteur", "Peur du noir")))
C(Carte("v71-054-08", "054-01", "signes", "Bassin qui penche", "unique", 4,
    "Fessier trop faible : quel nom donne-t-on à la marche ?",
    ["Dandinante"],
    ["Trendelenburg", "Luxation de hanche ou myopathie"],
    "Marche",
    "Elle est dite « de canard » quand les deux côtés sont atteints.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Dandinante", "Talonnante", "Fauchante", "Ébrieuse")))
C(Carte("v71-054-09", "054-05", "maladies", "Un petit garçon qui boite", "unique", 3,
    "Écolier boiteux depuis un mois, noyau fémoral aplati et dense : quelle maladie ?",
    ["Maladie de Legg-Perthes-Calvé"],
    ["Abduction limitée", "Coquille d’œuf"],
    "Maladie",
    "C’est une nécrose du noyau fémoral.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Maladie de Legg-Perthes-Calvé", "Épiphysiolyse fémorale supérieure", "Synovite aiguë transitoire", "Luxation congénitale")))
C(Carte("v71-054-10", "054-05", "maladies", "Premiers pas, premier plâtre", "unique", 4,
    "Fracture spiroïde fine « des premiers pas », souvent invisible : laquelle ?",
    ["Fracture sous-périostée du tibia"],
    ["Marche refusée", "Cliché à dix jours"],
    "Fracture",
    "Un cliché à dix jours montre l’apposition osseuse.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Fracture sous-périostée du tibia", "Fracture de la diaphyse fémorale", "Fracture du calcanéus", "Arrachement du trochanter")))
C(Carte("v71-054-11", "054-01", "signes", "Un moyen fessier faible", "unique", 2,
    "Quel type de boiterie traduit un moyen fessier insuffisant ?",
    ["Équilibration"],
    ["Épaules déjetées", "Signe de Trendelenburg"],
    "Type",
    "Le tronc penche du côté porteur à chaque pas.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Équilibration", "Esquive", "Salutation", "Fauchage")))
C(Carte("v71-054-12", "054-01", "signes", "Mesurer le temps au sol", "unique", 2,
    "Appui du côté douloureux : comment est-il dans une marche antalgique ?",
    ["Raccourci"],
    ["Pas inégaux", "Douleur"],
    "Durée",
    "Le pas controlatéral devient plus rapide.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Raccourci", "Allongé", "Normal", "Doublé")))
C(Carte("v71-054-13", "054-01", "mecanismes", "Le pied qui fuit le sol", "unique", 1,
    "Enfant qui boite : que cherche une marche en esquive ?",
    ["Raccourcir l’appui douloureux"],
    ["Pas inégaux", "Pied évité"],
    "But",
    "Le pied reste le moins possible au sol.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Raccourcir l’appui douloureux", "Allonger le membre court", "Compenser un muscle faible", "Stabiliser le bassin")))
C(Carte("v71-054-14", "054-04", "imagerie", "Un coup d’ongle sur la tête", "unique", 2,
    "Garçon de 6 ans, boiterie depuis un mois : quelle image en incidence de Lauenstein ?",
    ["Fracture sous-chondrale en coup d’ongle"],
    ["Condensation, aplatissement ensuite", "Legg-Perthes-Calvé"],
    "Signe",
    "L’aplatissement de la tête ne vient qu’après.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Fracture sous-chondrale en coup d’ongle", "Glissement de l’épiphyse vers l’arrière", "Géode de la métaphyse", "Cotyle court")))
C(Carte("v71-054-15", "054-04", "biologie", "Un critère de Kocher", "unique", 2,
    "Refus d’appui, 38,6 °C, hyperleucocytose : quel résultat de CRP complète le score inquiétant ?",
    ["20 mg/L"],
    ["Hanche", "Ponction ou échographie sans attendre"],
    "Seuil",
    "On ponctionne sans attendre si plusieurs critères sont réunis.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+20 mg/L", "2 mg/L", "5 mg/L", "200 mg/L")))
C(Carte("v71-054-16", "054-03", "signes", "Le premier mouvement perdu", "unique", 1,
    "Boiterie de 5 ans, hanche examinée jambe pliée : quel mouvement est limité en premier ?",
    ["Limitation de la rotation interne"],
    ["Épanchement", "Comparer au côté sain"],
    "Signe",
    "On compare toujours au côté sain.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Limitation de la rotation interne", "Extension du genou", "Flexion dorsale du pied", "Adduction active contre résistance")))
C(Carte("v71-054-17", "054-03", "etiologies", "Fébrile et refuse de marcher", "unique", 1,
    "Trois ans, fébrile, ne pose plus le pied, CRP à 90 : que chercher d’abord ?",
    ["Infection ostéoarticulaire"],
    ["Kingella kingae avant 4 ans", "Ponction et IRM"],
    "Hypothèse",
    "Avant 4 ans, Kingella kingae est fréquente.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Infection ostéoarticulaire", "Synovite aiguë transitoire", "Ostéochondrite", "Fracture en cheveu")))
C(Carte("v71-054-18", "054-06", "signes", "La main sur le genou", "unique", 1,
    "Arthrite septique de hanche chez l’enfant : que déclenche l’examinateur ?",
    ["Une douleur à la mobilisation passive"],
    ["Rotation interne", "Refus d’appui"],
    "Signe",
    "CRP élevée et épanchement renforcent la suspicion.",
    ("GPIP-SFP · Infections ostéoarticulaires de l’enfant, propositions 2023", "https://gpip.sfpediatrie.com"), saisie=unique("+Une douleur à la mobilisation passive", "Un craquement indolore", "Une hyperlaxité", "Un ressaut de Barlow")))
C(Carte("v71-054-19", "054-02", "maladies", "L’os d’à côté", "unique", 7,
    "Enfant qui boite, 39 °C, aucun épanchement articulaire : quel foyer chercher ?",
    ["Une ostéomyélite"],
    ["CRP élevée", "IRM"],
    "Foyer",
    "L’IRM précoce montre l’œdème métaphysaire.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Une ostéomyélite", "Une synovite aiguë transitoire", "Une ostéochondrite", "Une épiphysiolyse")))
C(Carte("v71-054-20", "054-07", "maladies", "Le noyau qui s’écrase", "unique", 6,
    "Tête fémorale condensée puis fragmentée à 7 ans : quelle maladie ?",
    ["Une ostéochondrite de la hanche"],
    ["Legg-Perthes-Calvé", "Garçon"],
    "Maladie",
    "C’est une nécrose de l’épiphyse fémorale supérieure.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Une ostéochondrite de la hanche", "Une épiphysiolyse", "Une luxation congénitale", "Une arthrite septique")))
C(Carte("v71-054-21", "054-02", "prises-en-charge", "Du liquide dans la hanche", "unique", 5,
    "Hanche douloureuse et fébrile de l’enfant : quel geste tranche entre arthrite et synovite ?",
    ["Ponction articulaire"],
    ["Avant l’antibiotique", "Cytologie, culture"],
    "Geste",
    "Une arthrite septique est une urgence chirurgicale.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Ponction articulaire", "Traction cutanée", "Biopsie osseuse", "Infiltration")))
C(Carte("v71-054-22", "054-02", "maladies", "Un diagnostic par défaut", "unique", 4,
    "Synovite transitoire avec 39 °C : diagnostic acceptable ?",
    ["Non, infection d’abord"],
    ["CRP et ponction", "Urgence"],
    "Réponse",
    "La synovite aiguë transitoire se conçoit sans fièvre élevée.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Non, infection d’abord", "Oui, si l’enfant est petit", "Oui, si la radio est normale", "Oui, en période de rhume")))
C(Carte("v71-054-23", "054-05", "imagerie", "Il ne pose plus le pied", "unique", 5,
    "Enfant qui boite avec de la fièvre : quelle cause rechercher en urgence ?",
    ["Une infection ostéoarticulaire"],
    ["Hémocultures, CRP", "Échographie de hanche"],
    "Cause",
    "Staphylocoque doré, streptocoques et Kingella dominent.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Une infection ostéoarticulaire", "Une ostéochondrite", "Une luxation ancienne", "Une inégalité de longueur")))
C(Carte("v71-054-24", "054-05", "maladies", "Un rhume puis une boiterie", "unique", 5,
    "Synovite aiguë transitoire de hanche : quelle évolution annoncer aux parents ?",
    ["Favorable en quelques jours"],
    ["Repos, antalgiques", "Radiographie si elle persiste"],
    "Évolution",
    "Une boiterie qui dure fait chercher une ostéochondrite primitive de hanche.",
    ("SOFOP · Collège de chirurgie orthopédique pédiatrique, item 54 Boiterie chez l’enfant", "https://www.sofop.org"), saisie=unique("+Favorable en quelques jours", "Lente, sur deux ans", "Vers une arthrose précoce", "Vers une chirurgie")))
