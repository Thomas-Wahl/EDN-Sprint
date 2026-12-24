"""Item 229 · Surveillance et complications des abords veineux."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SF2H = ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net")
SF2HC = ("SF2H · Bonnes pratiques et gestion des risques associés au PICC et aux cathéters centraux (2013)", "https://www.sf2h.net")

LOT = Lot(items=[229], theme={229: "cardio"}, icone={229: "iv"}, etiquette={229: "Abords veineux"})
C = LOT.cartes.append

C(Carte("abve-types", "229-01", "prises-en-charge", "Types d’abords veineux", "sort", 1,
    "Abord veineux périphérique ou central ?",
    ["PICC line : central"],
    ["Veine cave", "Chambre implantable"],
    "Extrémité",
    "Abords veineux périphériques : cathéter veineux périphérique court (le plus fréquent), cathéter médian (midline, extrémité dans la veine axillaire, quelques semaines), aiguille épicrânienne. Abords veineux centraux (extrémité à la jonction veine cave supérieure-oreillette droite) : cathéter veineux central (jugulaire interne, sous-clavière, fémorale), PICC line (inséré par une veine du bras), chambre à cathéter implantable (site sous-cutané, chimiothérapies au long cours), cathéters tunnelisés (dialyse, nutrition parentérale).",
    SF2HC, saisie=tri("Périphérique", "Central", a=["Cathéter veineux court", "Midline"], b=["PICC line", "Chambre implantable", "Cathéter jugulaire interne"])))
C(Carte("abve-complications", "229-02", "complications", "Complications des abords veineux", "multi", 1,
    "Complications des abords veineux ?",
    ["Infection liée au cathéter"],
    ["Thrombose", "Voie centrale"],
    "Infection et thrombose",
    "Complications : infectieuses (infection du point d’insertion, bactériémie liée au cathéter, endocardite, thrombophlébite suppurée ; staphylocoques surtout), thrombotiques (thrombophlébite superficielle sur cathéter périphérique, thrombose veineuse profonde sur cathéter central), mécaniques (extravasation et diffusion, occlusion, rupture, migration, embolie gazeuse) ; complications de la pose d’un cathéter central (pneumothorax, ponction artérielle et hématome, malposition, troubles du rythme).",
    SF2H, saisie=multiple("+Bactériémie liée au cathéter", "+Thrombophlébite", "+Extravasation", "+Pneumothorax à la pose d’une voie sous-clavière", "Hypoglycémie", "Hyperkaliémie")))
C(Carte("abve-pose", "229-03", "prises-en-charge", "Pose d’une voie veineuse périphérique", "order", 1,
    "Ordonnez les étapes de la pose d’une voie veineuse périphérique.",
    ["Hygiène des mains"],
    ["Antisepsie", "Garrot"],
    "Asepsie",
    "Pose d’un cathéter veineux périphérique : indication, information du patient, choix du site (membre supérieur, avant-bras, éviter les plis, le membre d’une fistule ou d’un curage axillaire, les membres inférieurs chez l’adulte), friction hydroalcoolique, garrot, antisepsie cutanée avec un antiseptique alcoolique (chlorhexidine alcoolique 2 % de préférence), gants, ponction sans repalper le site, retrait du garrot, fixation par pansement stérile transparent semi-perméable, traçabilité (date, site, opérateur). Élimination immédiate du mandrin dans un collecteur (prévention des AES).",
    SF2H, saisie=ordre("Hygiène des mains", "Pose du garrot et choix de la veine", "Antisepsie alcoolique", "Ponction et retrait du garrot", "Pansement transparent et traçabilité")))
C(Carte("abve-surveillance", "229-04", "prises-en-charge", "Surveillance des voies veineuses", "truefalse", 2,
    "Vrai ou faux sur la surveillance d’un cathéter veineux ?",
    ["Évaluer chaque jour l’utilité du cathéter"],
    ["Point d’insertion", "Traçabilité"],
    "Utilité quotidienne",
    "Surveillance pluriquotidienne du point d’insertion (rougeur, induration, douleur, écoulement, cordon veineux) et du pansement (propre, sec, occlusif), de la perméabilité et du débit, de la température ; réévaluation quotidienne de la nécessité du cathéter (tout cathéter inutile doit être retiré) ; manipulations aseptiques des lignes (friction hydroalcoolique, compresses imprégnées d’antiseptique alcoolique), changement des tubulures selon le protocole ; traçabilité. Le cathéter périphérique peut rester en place tant qu’il est nécessaire et sans complication (pas de changement systématique à 96 heures, SF2H 2019).",
    SF2H, saisie=vrai_faux("V La nécessité du cathéter est réévaluée chaque jour | La nécessité du cathéter est réévaluée chaque semaine", "V Le point d’insertion est inspecté plusieurs fois par jour | Le point d’insertion n’est inspecté qu’au retrait", "F Un cathéter périphérique doit être changé toutes les 24 heures | Un cathéter périphérique n’est pas changé toutes les 24 heures", "F La fièvre ne fait pas suspecter le cathéter | Une fièvre fait suspecter le cathéter")))
C(Carte("abve-retrait", "229-05", "prises-en-charge", "Retrait d’une voie veineuse", "truefalse", 2,
    "Vrai ou faux sur le retrait d’un cathéter veineux ?",
    ["Retrait dès qu’il n’est plus utile"],
    ["Culture", "Embolie gazeuse"],
    "Retrait",
    "Retirer le cathéter dès qu’il n’est plus nécessaire ou en cas de complication locale. Retrait d’un cathéter périphérique : hygiène des mains, gants, retrait doux, compression, pansement. Mise en culture de l’extrémité seulement en cas de suspicion d’infection (pas systématiquement). Retrait d’un cathéter central : patient en décubitus (Trendelenburg ou à plat), retrait en expiration ou en apnée pour prévenir l’embolie gazeuse, compression, pansement occlusif ; vérification de l’intégrité du cathéter.",
    SF2HC, saisie=vrai_faux("V Un cathéter central se retire en décubitus", "V L’extrémité est mise en culture en cas de suspicion d’infection | L’extrémité n’est pas mise en culture en cas de suspicion d’infection", "F La culture de l’extrémité se fait à chaque retrait", "F Le patient est assis pour retirer une voie jugulaire")))
C(Carte("abve-central", "229-06", "prises-en-charge", "Conditions d’insertion d’une voie centrale", "multi", 3,
    "Conditions de pose d’un cathéter veineux central ?",
    ["Asepsie chirurgicale"],
    ["Repérage vasculaire", "Radiographie"],
    "Prévention des complications",
    "Pose d’un cathéter veineux central : indication argumentée (médicaments veinotoxiques, nutrition parentérale, catécholamines, absence d’abord périphérique, mesures hémodynamiques), opérateur formé, asepsie de type chirurgical (habillage stérile, champ large, antisepsie alcoolique), échoguidage recommandé (jugulaire interne surtout), site sous-clavier préféré pour le risque infectieux, fémoral à éviter si possible, vérification de la position de l’extrémité (radiographie du thorax ou échographie) et recherche d’un pneumothorax, traçabilité. Vérifier l’hémostase.",
    SF2HC, saisie=multiple("+Asepsie de type chirurgical", "+Échoguidage", "+Contrôle de la position de l’extrémité", "+Recherche d’un pneumothorax", "Site fémoral de première intention", "Pose sans radiographie ni échographie de contrôle")))
C(Carte("abve-traitement", "229-07", "prises-en-charge", "Traitement des complications", "match", 2,
    "Associez chaque complication de cathéter à sa conduite à tenir.",
    ["Bactériémie à S. aureus → retrait du cathéter"],
    ["Extravasation", "Thrombophlébite"],
    "Conduites",
    "Bactériémie liée au cathéter : hémocultures (périphérique et sur le cathéter, délai différentiel de positivité), retrait du cathéter en cas de choc, de complication, ou de germe à risque (S. aureus, Pseudomonas, levures), antibiothérapie adaptée. Thrombophlébite superficielle sur cathéter périphérique : retrait, antalgiques, surveillance. Thrombose veineuse profonde sur cathéter central : anticoagulation, retrait si cathéter inutile ou dysfonctionnel. Extravasation : arrêt de la perfusion, aspiration, surélévation, antidote selon le produit (chimiothérapie), avis spécialisé.",
    SF2H, saisie=appariement(("Bactériémie à S. aureus", "Retrait du cathéter et antibiotiques"), ("Thrombophlébite superficielle", "Retrait du cathéter périphérique"), ("Thrombose profonde sur voie centrale", "Anticoagulation"), ("Extravasation", "Arrêt de la perfusion et aspiration"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "abve-complications": "edn-229-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 14) ---
C(Carte("abve-n-vvp1", "229-03", "prises-en-charge", "Pose d’une voie veineuse périphérique", "order", 5,
    "VVP : remettre les étapes dans l’ordre",
    ["Ordre"],
    ["Asepsie", "Cathéter"],
    "Étapes",
    "Hygiène des mains, choix du site au membre supérieur (éviter les membres inférieurs chez l’adulte), antisepsie à la chlorhexidine alcoolique 2 % de préférence, ponction sans repalper le site, élimination immédiate du mandrin dans un collecteur, fixation par pansement stérile transparent semi-perméable.",
    SF2H, saisie=ordre("Hygiène des mains", "Antisepsie alcoolique", "Ponction sans repalper", "Mandrin au collecteur", "Pansement transparent")))
C(Carte("abve-n-vvp2", "229-03", "prises-en-charge", "Antiseptique pour VVP", "single", 4,
    "VVP : antiseptique recommandé ?",
    ["Chlorhexidine alcoolique 2 %"],
    ["Peau", "Séchage"],
    "Produit",
    "Antisepsie cutanée avant VVP : solution alcoolique, chlorhexidine alcoolique 2 % de préférence (ou povidone iodée alcoolique), laisser sécher.",
    SF2H, saisie=unique("+Chlorhexidine alcoolique 2 %", "Sérum physiologique", "Chlorhexidine aqueuse 0,05 %", "Éther")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("abve-o-cpl1", "229-02", "complications", "Complications des cathéters veineux", "match", 4,
    "Moment et complication d’un cathéter central : appariez.",
    ["Appariement"],
    ["Pose", "Infection"],
    "Complications",
    "À la pose : pneumothorax, ponction artérielle, embolie gazeuse, troubles du rythme (guide). Secondaires : infection du point d’insertion, bactériémie liée au cathéter (staphylocoques surtout), endocardite, thrombose veineuse, obstruction.",
    SF2H, saisie=appariement(("Pose sous-clavière", "Pneumothorax"), ("Guide trop avancé", "Troubles du rythme"), ("Ligne ouverte à l’air", "Embolie gazeuse"), ("Cathéter laissé longtemps", "Bactériémie à staphylocoque"))))
C(Carte("abve-o-cpl2", "229-02", "germes", "Infection de cathéter : germes", "unique", 3,
    "Bactériémie liée au cathéter : germes les plus fréquents ?",
    ["Staphylocoques"],
    ["Peau", "Insertion"],
    "Germes",
    "Les infections liées aux cathéters sont surtout dues aux staphylocoques (S. epidermidis, S. aureus), puis aux entérobactéries, Pseudomonas et Candida.",
    SF2HC, saisie=unique("+Staphylocoques", "Streptocoques A", "Anaérobies", "Mycobactéries")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("abve-i-typ1", "229-01", "prises-en-charge", "Abords veineux : types", "match", 4,
    "Abord veineux et position de l’extrémité : appariez.",
    ["Appariement"],
    ["Durée", "Cathéter"],
    "Abords",
    "Cathéter central (jugulaire, sous-clavier, PICC, chambre implantable) : extrémité à la jonction veine cave supérieure-oreillette droite. Midline : inséré par une veine du bras, extrémité dans la veine axillaire, quelques semaines. Chambre implantable : chimiothérapies au long cours. Aiguille épicrânienne : perfusion sous-cutanée ou courte.",
    SF2H, saisie=appariement(("PICC", "Jonction cave-oreillette"), ("Midline", "Veine axillaire"), ("Chambre implantable", "Chimiothérapie au long cours"))))
C(Carte("abve-i-typ2", "229-01", "prises-en-charge", "Midline", "unique", 4,
    "Midline : position de l’extrémité ?",
    ["Veine axillaire"],
    ["Bras", "Semaines"],
    "Périphérique",
    "Le Midline est inséré par une veine du bras et son extrémité reste dans la veine axillaire : abord périphérique pour quelques semaines, non adapté aux produits veinotoxiques.",
    SF2H, saisie=unique("+Veine axillaire", "Jonction cave-oreillette", "Veine fémorale", "Oreillette droite")))
C(Carte("abve-i-cvc2", "229-06", "prises-en-charge", "CVC : indications", "multiple", 4,
    "Cathéter veineux central : indications ?",
    ["Médicaments veinotoxiques", "Nutrition parentérale", "Absence d’abord périphérique", "Amines vasopressives"],
    ["Asepsie", "Échographie"],
    "Indications",
    "Indications du CVC : médicaments veinotoxiques (chimiothérapie, amines), nutrition parentérale, absence d’abord périphérique, monitorage hémodynamique, épuration extrarénale.",
    SF2HC, saisie=multiple("+Médicaments veinotoxiques", "+Nutrition parentérale", "+Absence d’abord périphérique", "+Amines vasopressives", "Antibiothérapie orale", "Prélèvement sanguin unique")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("abve-l-sur1", "229-04", "prises-en-charge", "Surveillance d’une voie veineuse", "multiple", 3,
    "Cathéter veineux en place : mesures de surveillance et d’entretien ?",
    ["Recherche d’un cordon veineux", "Compresses imprégnées d’antiseptique alcoolique", "Changement des tubulures selon protocole"],
    ["Perfusion", "Hygiène"],
    "Entretien",
    "Surveillance quotidienne du point d’insertion (douleur, rougeur, cordon veineux), pansement transparent ; friction hydroalcoolique avant toute manipulation ; manipulations aseptiques des lignes avec des compresses imprégnées d’antiseptique alcoolique ; changement des tubulures selon le protocole (SF2H 2019) ; retrait dès qu’il n’est plus utile.",
    SF2H, saisie=multiple("+Recherche d’un cordon veineux", "+Compresses imprégnées d’antiseptique alcoolique", "+Changement des tubulures selon protocole", "Changement du cathéter chaque jour", "Pansement opaque fermé une semaine")))
C(Carte("abve-l-ret1", "229-05", "prises-en-charge", "Retrait d’une voie veineuse centrale", "order", 3,
    "Retrait d’un cathéter veineux central : étapes ?",
    ["Hygiène des mains", "Retrait en apnée, patient allongé", "Compression", "Pansement occlusif", "Vérification de l’intégrité du cathéter"],
    ["Perfusion", "Embolie"],
    "Étapes",
    "Hygiène des mains, patient allongé tête basse, retrait en apnée (ou expiration) pour prévenir l’embolie gazeuse, compression, pansement occlusif, vérification de l’intégrité du cathéter. Culture du cathéter en cas de complication locale ou de suspicion d’infection.",
    SF2HC, saisie=ordre("Hygiène des mains", "Retrait en apnée, patient allongé", "Compression", "Pansement occlusif", "Vérification de l’intégrité du cathéter")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("abve-a-cpl1", "229-07", "prises-en-charge", "Complications des voies veineuses", "match", 3,
    "Complication et conduite : appariez.",
    ["Appariement"],
    ["Cathéter", "Traitement"],
    "Traitement",
    "Infection sur cathéter central : hémocultures couplées (délai différentiel de positivité), retrait du cathéter en cas de sepsis grave, de complication ou de germe à risque (S. aureus, Candida, Pseudomonas). Extravasation : arrêt de la perfusion, antidote selon le produit, avis spécialisé. Thrombose : anticoagulation.",
    SF2H, saisie=appariement(("Bactériémie à S. aureus sur cathéter", "Retrait du cathéter"), ("Extravasation", "Antidote selon le produit"), ("Thrombose sur cathéter", "Anticoagulation"))))
C(Carte("abve-a-cpl2", "229-07", "biologie", "Délai différentiel de positivité", "unique", 3,
    "Infection sur cathéter central : argument diagnostique ?",
    ["Délai différentiel de positivité"],
    ["Hémocultures", "Couplées"],
    "Diagnostic",
    "Des hémocultures couplées (cathéter et périphérie) avec un délai différentiel de positivité de plus de 2 heures en faveur du cathéter signent une infection liée au cathéter.",
    SF2H, saisie=unique("+Délai différentiel de positivité", "CRP supérieure à 100", "Fièvre isolée", "Écoulement au point de ponction")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("abve-y2-cvc1", "229-06", "prises-en-charge", "Pose d’un cathéter veineux central", "multiple", 2,
    "Pose de cathéter veineux central : précautions ?",
    ["Habillage stérile", "Échoguidage", "Site sous-clavier préféré"],
    ["Veine", "Asepsie"],
    "Pose",
    "Pose : indication argumentée (drogues vasoactives, nutrition parentérale, capital veineux, mesures hémodynamiques), asepsie chirurgicale (habillage stérile, antiseptique alcoolique), échoguidage ; site sous-clavier préféré pour le risque infectieux, fémoral à éviter si possible ; radiographie de contrôle.",
    SF2H, saisie=multiple("+Habillage stérile", "+Échoguidage", "+Site sous-clavier préféré", "Site fémoral préféré", "Pose sans asepsie chirurgicale")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("abve-e3-vvp1", "229-03", "prises-en-charge", "VVP : bonnes pratiques", "multiple", 1,
    "Voie veineuse périphérique : bonnes pratiques de pose ?",
    ["Friction hydroalcoolique", "Antiseptique alcoolique", "Pansement transparent stérile"],
    ["Veine", "Hygiène"],
    "Pratiques",
    "Pose d’une voie veineuse périphérique : hygiène des mains (friction hydroalcoolique), gants, garrot, préparation cutanée (antiseptique alcoolique, chlorhexidine alcoolique 2 % ou povidone iodée alcoolique), ponction veineuse, retrait du garrot, fixation et pansement transparent stérile, traçabilité, réévaluation quotidienne de l’indication.",
    SF2H, saisie=multiple("+Friction hydroalcoolique", "+Antiseptique alcoolique", "+Pansement transparent stérile", "Rasage de la zone", "Pose au pli du coude en première intention systématique")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("abve-k3-cvc1", "229-06", "prises-en-charge", "Cathéter veineux central : pose", "truefalse", 2,
    "Pose d’un cathéter veineux central : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cathéter", "Asepsie"],
    "Pose",
    "Indication argumentée (absence d’abord périphérique, produits veinotoxiques, mesures hémodynamiques) ; site sous-clavier préféré pour le risque infectieux, fémoral à éviter si possible ; échoguidage ; asepsie chirurgicale : antisepsie alcoolique, champ large, habillage stérile ; radiographie de contrôle.",
    SF2H, saisie=vrai_faux("V Site sous-clavier préféré | Site fémoral préféré", "V Antisepsie alcoolique | Antisepsie aqueuse", "F Champ stérile réduit | Champ stérile large")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-229-01", "229-01", "sante-publique", "Abords veineux", "unique", 7,
    "Chimiothérapie prévue plusieurs mois : quel abord choisir ?",
    ["Chambre implantable"],
    ["Aiguille de Huber", "Bain possible"],
    "Santé publique",
    "PICC : durée intermédiaire.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Chambre implantable", "Voie périphérique", "Fistule artérioveineuse", "Cathéter fémoral")))
C(Carte("v70-229-02", "229-01", "sante-publique", "Abords veineux", "unique", 7,
    "PICC-line : durée maximale d’utilisation ?",
    ["3 mois"],
    ["Insertion au bras", "Extrémité centrale"],
    "Repère",
    "Midline : 28 jours.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+3 mois", "24 heures", "7 jours", "5 ans")))
C(Carte("v70-229-03", "229-02", "complications", "Abords veineux", "unique", 7,
    "Embolie gazeuse au retrait d’un cathéter jugulaire : quelle position donner ?",
    ["Trendelenburg, décubitus latéral gauche"],
    ["Oxygène pur", "Pansement occlusif"],
    "Geste",
    "Caisson hyperbare.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Trendelenburg, décubitus latéral gauche", "Assise", "Debout", "Demi-assise jambes pendantes")))
C(Carte("v70-229-04", "229-03", "medicaments", "Voie veineuse", "unique", 7,
    "Voie veineuse périphérique : quand la changer ?",
    ["Si signe local ou inutile"],
    ["Contrôle quotidien", "Au plus tard 7 jours selon protocole"],
    "Traitement",
    "Retrait dès le relais oral.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Si signe local ou inutile", "Chaque jour", "Toutes les 12 heures", "À la demande de la famille")))
C(Carte("v70-229-05", "229-03", "medicaments", "Voie veineuse", "unique", 7,
    "Remplissage rapide : quel calibre de cathéter périphérique ?",
    ["14 à 16 G"],
    ["Gris ou orange", "Pli du coude"],
    "Repère",
    "Plus le chiffre est petit, plus il est gros.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+14 à 16 G", "24 G", "22 G", "26 G")))
C(Carte("v70-229-06", "229-04", "signes", "Voie veineuse", "unique", 7,
    "Cordon rouge induré sur le trajet d’une perfusion : quel diagnostic ?",
    ["Veinite"],
    ["Retrait immédiat", "Pansement alcoolisé"],
    "Sémiologie",
    "Score de phlébite.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Veinite", "Érysipèle", "Lymphangite", "Hématome")))
C(Carte("v70-229-07", "229-05", "complications", "Voie veineuse", "unique", 7,
    "Retrait d’un cathéter central : quel temps respiratoire choisir ?",
    ["Apnée ou expiration"],
    ["Malade allongé", "Prévenir l’embolie gazeuse"],
    "Complication",
    "Compression 5 minutes.",
    ("SF2H · Bonnes pratiques et gestion des risques associés au PICC et aux cathéters centraux (2013)", "https://www.sf2h.net"), saisie=unique("+Apnée ou expiration", "Inspiration profonde", "Toux", "Respiration rapide")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-229-08", "229-06", "sante-publique", "Cathéter central", "unique", 7,
    "Quel site veineux central s’infecte le plus ?",
    ["Fémoral"],
    ["Sous-clavier : pneumothorax", "Choix échoguidé"],
    "Santé publique",
    "Thromboses aussi.",
    ("SF2H · Bonnes pratiques et gestion des risques associés au PICC et aux cathéters centraux (2013)", "https://www.sf2h.net"), saisie=unique("+Fémoral", "Sous-clavier", "Jugulaire interne", "Brachial")))
C(Carte("v71-229-01", "229-06", "imagerie", "PICC-line", "unique", 6,
    "PICC-line posée sans contrôle électrique : quel examen vérifie la position de son extrémité ?",
    ["Radiographie thoracique"],
    ["Jonction veine cave et atrium droit", "Avant la première perfusion"],
    "Examen",
    "L’extrémité doit se trouver à la jonction entre la veine cave supérieure et l’atrium droit.",
    ("SF2H · Bonnes pratiques et gestion des risques associés au PICC et aux cathéters centraux (2013)", "https://www.sf2h.net"), saisie=unique("+Radiographie thoracique", "Scanner abdominal", "Échographie du bras", "Scintigraphie")))
C(Carte("v71-229-02", "229-01", "signes", "PICC line", "unique", 6,
    "PICC line : quelle veine du bras ponctionner de préférence ?",
    ["Veine basilique"],
    ["Sous échographie", "Face interne du bras"],
    "Veine",
    "La basilique est large, rectiligne et loin de l’artère. La céphalique, plus tortueuse, expose davantage à la thrombose.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Veine basilique", "Veine céphalique", "Veine médiane du coude", "Veine radiale")))
C(Carte("v71-229-03", "229-01", "prises-en-charge", "Chambre implantable", "unique", 5,
    "Chambre implantable : quelle aiguille utiliser pour la piquer ?",
    ["Aiguille de Huber"],
    ["Biseau tangentiel", "Membrane en silicone"],
    "Aiguille",
    "Son biseau particulier ne découpe pas la membrane. Une aiguille ordinaire l’abîme et crée des fuites.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Aiguille de Huber", "Aiguille de Tuohy", "Aiguille de Quincke", "Trocart de Mallarmé")))
C(Carte("v71-229-04", "229-01", "seuils", "Midline", "unique", 7,
    "Cathéter midline : quelle durée maximale d’utilisation ?",
    ["1 mois environ"],
    ["Voie périphérique longue", "Veines du bras"],
    "Durée",
    "Le midline couvre des traitements de quelques jours à 4 semaines. Au-delà, préférer un PICC line ou une chambre implantable.",
    ("SF2H, bonnes pratiques des cathéters périphériques et sous-cutanés, 2019", "https://www.sf2h.net"), saisie=unique("+1 mois environ", "3 jours", "3 mois", "1 an")))
C(Carte("v71-229-05", "229-07", "medicaments", "Extravasation", "unique", 8,
    "Extravasation d’une anthracycline : quel antidote par voie veineuse ?",
    ["Dexrazoxane"],
    ["Dans les 6 heures", "Trois jours de suite"],
    "Antidote",
    "Le dexrazoxane limite la nécrose cutanée après extravasation d’anthracyclines. La perfusion est arrêtée et on aspire par le cathéter.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Dexrazoxane", "Protamine", "Flumazénil", "Acide folinique")))
C(Carte("v71-229-06", "229-07", "biologie", "Culture de cathéter", "unique", 9,
    "Culture quantitative d’une extrémité de cathéter : quel seuil est significatif ?",
    ["1 000 UFC/mL"],
    ["Technique de Brun-Buisson", "Cathéter retiré"],
    "Seuil",
    "Technique de Brun-Buisson : au moins 10³ UFC/mL. Sous ce seuil, la contamination est probable.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+1 000 UFC/mL", "10 UFC/mL", "50 UFC/mL", "100 UFC/mL")))
C(Carte("v71-229-07", "229-03", "prises-en-charge", "Gros tuyau", "unique", 4,
    "Quel calibre de cathéter choisit-on pour remplir vite un patient en choc ?",
    ["14 à 16 G"],
    ["Deux voies", "Pli du coude"],
    "Calibre",
    "Plus le chiffre en gauge est petit, plus le cathéter est gros.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+14 à 16 G", "22 à 24 G", "26 G", "20 à 22 G")))
C(Carte("v71-229-08", "229-03", "prises-en-charge", "Fin de la perfusion", "unique", 4,
    "Quand retire-t-on un cathéter veineux périphérique ?",
    ["Signe local ou inutilité"],
    ["Vérification quotidienne", "Rougeur, douleur"],
    "Moment",
    "Le changement systématique à quatre jours n’a pas montré d’intérêt.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Signe local ou inutilité", "Chaque matin", "Après deux heures", "Au dixième jour")))
C(Carte("v71-229-09", "229-01", "medicaments", "Tout sous la peau", "unique", 4,
    "Quel abord veineux central reste entièrement sous la peau ?",
    ["Chambre implantable"],
    ["Bain possible", "Boîtier et cathéter"],
    "Abord",
    "Elle convient aux cures espacées sur plusieurs mois.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Chambre implantable", "PICC line", "Cathéter tunnelisé", "Cathéter fémoral")))
C(Carte("v71-229-10", "229-01", "mecanismes", "Veine médiale du bras", "unique", 6,
    "Quelle veine monte à la face médiale du bras vers l’axillaire ?",
    ["Veine basilique"],
    ["Large et droite", "Repérée à l’échographie"],
    "Veine",
    "La céphalique, latérale, forme un angle avant la sous-clavière.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Veine basilique", "Veine céphalique", "Veine saphène", "Veine jugulaire")))
C(Carte("v71-229-11", "229-01", "medicaments", "Pointe coudée", "unique", 5,
    "Quelle aiguille perce un septum en silicone sans le carotter ?",
    ["Aiguille de Huber"],
    ["Biseau tangentiel", "Changée tous les sept jours"],
    "Aiguille",
    "Une aiguille ordinaire ferait fuir la chambre.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Aiguille de Huber", "Aiguille de Tuohy", "Aiguille de Menghini", "Aiguille de Quincke")))
C(Carte("v71-229-12", "229-03", "prises-en-charge", "Quel flacon ?", "unique", 3,
    "Avant de piquer une veine : quelle solution sur une peau propre ?",
    ["Chlorhexidine alcoolique 2 %"],
    ["Séchage spontané", "Peau saine"],
    "Antiseptique",
    "Elle réduit les infections mieux que la povidone alcoolique.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Chlorhexidine alcoolique 2 %", "Hexamidine aqueuse", "Éosine aqueuse", "Povidone iodée moussante non rincée")))
C(Carte("v71-229-13", "229-03", "prises-en-charge", "Pas de date fixe", "unique", 4,
    "Qu’est-ce qui décide du retrait d’une voie périphérique ?",
    ["Signe local ou inutilité"],
    ["Inspection quotidienne", "Pas de rythme fixe"],
    "Motif",
    "Le changement systématique ne réduit pas les infections.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Signe local ou inutilité", "Délai de 96 heures atteint", "Changement d’équipe", "Nouvelle prescription d’antibiotiques")))
C(Carte("v71-229-14", "229-07", "biologie", "Le flacon du cathéter pousse d’abord", "unique", 2,
    "Hémocultures couplées cathéter et veine : quel argument accuse le cathéter ?",
    ["Délai différentiel de positivité"],
    ["Plus de deux heures", "Sans retirer la voie"],
    "Argument",
    "Un écart de plus de deux heures est retenu.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Délai différentiel de positivité", "Rapport des leucocytes", "Vitesse de sédimentation", "Écart de température")))
C(Carte("v71-229-15", "229-07", "medicaments", "La peau brûle autour de la voie", "unique", 3,
    "Doxorubicine passée sous la peau : quel antidote perfuser ?",
    ["Dexrazoxane"],
    ["Dans les six heures", "Veine à distance"],
    "Antidote",
    "Il se donne dans les six heures, sur trois jours.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Dexrazoxane", "Mesna", "Acide folinique", "Protamine")))
C(Carte("v71-229-16", "229-07", "seuils", "La culture du bout de cathéter", "unique", 3,
    "Extrémité de cathéter mise en culture : quel compte signe l’infection ?",
    ["1 000 UFC/mL"],
    ["Technique de Brun-Buisson", "Cathéter retiré"],
    "Seuil",
    "En dessous, on parle plutôt de colonisation faible.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+1 000 UFC/mL", "10 UFC/mL", "50 UFC/mL", "10 000 000 UFC/mL")))
C(Carte("v71-229-17", "229-04", "maladies", "Un cordon sous la peau", "unique", 1,
    "Cathéter retiré hier, traînée dure et chaude de l’avant-bras : quel diagnostic ?",
    ["Veinite"],
    ["Retirer le cathéter", "Collections à chercher"],
    "Diagnostic",
    "Le premier geste est de retirer le cathéter.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Veinite", "Érysipèle", "Hématome", "Lymphœdème")))
C(Carte("v71-229-18", "229-03", "prises-en-charge", "Pas de changement systématique", "unique", 2,
    "Cathéter veineux périphérique : quelle règle guide son retrait ?",
    ["Si signe local ou inutile"],
    ["Surveillance quotidienne du point de ponction", "Bactériémie évitable"],
    "Règle",
    "Chaque jour, on se demande s’il sert encore.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Si signe local ou inutile", "Toutes les 12 heures", "Une fois par semaine", "À la sortie du service")))
C(Carte("v71-229-19", "229-05", "prises-en-charge", "Ne pas aspirer d’air", "unique", 2,
    "Ablation d’une voie jugulaire interne : que demander au patient au moment de tirer ?",
    ["Apnée ou expiration"],
    ["Embolie gazeuse", "Tête basse, pansement occlusif"],
    "Temps respiratoire",
    "On l’allonge et on pose un pansement occlusif.",
    ("SF2H · Bonnes pratiques et gestion des risques associés au PICC et aux cathéters centraux (2013)", "https://www.sf2h.net"), saisie=unique("+Apnée ou expiration", "Inspiration profonde", "Toux répétée", "Position assise")))
C(Carte("v71-229-20", "229-02", "prises-en-charge", "Piéger la bulle", "unique", 7,
    "Bulles dans le ventricule droit : quelle position les immobilise ?",
    ["Trendelenburg, décubitus latéral gauche"],
    ["Oxygène à 100 %", "Aspiration par le cathéter"],
    "Position",
    "Occlure l’orifice de ponction est le tout premier geste.",
    ("SF2H · Prévention des infections liées aux cathéters périphériques vasculaires et sous-cutanés (2019)", "https://www.sf2h.net"), saisie=unique("+Trendelenburg, décubitus latéral gauche", "Assis, jambes pendantes", "Décubitus ventral, tête haute", "Demi-assis, latéral droit")))
