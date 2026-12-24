"""Item 321 · Principe du bon usage du médicament et des thérapeutiques non médicamenteuses."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNPM = ("Collège national de pharmacologie médicale · Référentiel, item 321 Bon usage du médicament", "https://pharmacomedicale.org")
ANSM = ("ANSM · Autorisations de mise sur le marché, accès précoce et compassionnel", "https://ansm.sante.fr")

LOT = Lot(items=[321], theme={321: "prevention"}, icone={321: "drug"}, etiquette={321: "Bon usage du médicament"})
C = LOT.cartes.append

C(Carte("bonu-amm", "321-01", "medicaments", "AMM et bon usage", "truefalse", 2,
    "Vrai ou faux sur le bon usage et l’autorisation des médicaments ?",
    ["L’AMM repose sur le rapport bénéfice-risque"],
    ["RCP", "SMR"],
    "AMM",
    "Bon usage : prescrire le bon médicament, au bon patient, à la bonne dose, au bon moment, pour la bonne durée, selon les données de l’AMM et les recommandations. L’autorisation de mise sur le marché (AMM, européenne par l’EMA ou nationale par l’ANSM) évalue qualité, efficacité et sécurité (rapport bénéfice-risque) et fixe le résumé des caractéristiques du produit (RCP). Ensuite, la HAS (commission de la transparence) évalue le service médical rendu (SMR, remboursement) et l’amélioration du service médical rendu (ASMR, prix négocié par le CEPS). Prescription hors AMM possible sous la responsabilité du médecin, en l’absence d’alternative, en le justifiant et en informant le patient.",
    ANSM, saisie=vrai_faux("V L’AMM évalue le rapport bénéfice-risque | L’AMM fixe le prix du médicament", "V Le SMR conditionne le remboursement | Le SMR est sans lien avec le remboursement", "F L’ANSM fixe le prix du médicament | Le CEPS fixe le prix du médicament", "F La prescription hors AMM est interdite | La prescription hors AMM est possible sous conditions")))
C(Carte("bonu-stp", "321-02", "biologie", "Suivi thérapeutique pharmacologique", "multi", 2,
    "Caractéristiques des médicaments justifiant un suivi thérapeutique pharmacologique ?",
    ["Marge thérapeutique étroite"],
    ["Dosage", "Interindividuelle"],
    "Dosage plasmatique",
    "Suivi thérapeutique pharmacologique : dosage de la concentration sanguine d’un médicament pour adapter la posologie individuellement. Indiqué pour les médicaments à marge thérapeutique étroite, à forte variabilité pharmacocinétique, avec une relation concentration-effet établie et sans critère clinique simple d’efficacité : aminosides, vancomycine, lithium, digoxine, anticalcineurines (tacrolimus, ciclosporine), certains antiépileptiques (phénytoïne), méthotrexate à forte dose. Prélèvement à un moment défini (résiduel ou pic), à l’état d’équilibre.",
    CNPM, saisie=multiple("+Marge thérapeutique étroite", "+Forte variabilité pharmacocinétique", "+Relation concentration-effet établie", "+Exemple du lithium", "Large marge thérapeutique", "Absence de variabilité entre patients")))
C(Carte("bonu-circuit", "321-03", "prises-en-charge", "Circuit du médicament", "order", 2,
    "Ordonnez les étapes de la prise en charge médicamenteuse à l’hôpital.",
    ["Prescription médicale"],
    ["Dispensation", "Administration"],
    "Circuit",
    "Circuit du médicament : prescription (médecin, informatisée de préférence), analyse pharmaceutique et dispensation (pharmacien), préparation, administration (infirmier, avec vérification des 5 B : bon patient, bon médicament, bonne dose, bonne voie, bon moment) et traçabilité, puis surveillance de l’efficacité et de la tolérance. Conciliation médicamenteuse à l’admission et à la sortie pour éviter les erreurs de transition. En ville : prescription, dispensation et conseil par le pharmacien, prise par le patient (éducation, observance).",
    CNPM, saisie=ordre("Prescription", "Analyse pharmaceutique", "Dispensation", "Administration", "Surveillance")))
C(Carte("bonu-effet", "321-04", "medicaments", "Effets indésirables : détection et déclaration", "truefalse", 1,
    "Vrai ou faux sur la déclaration d’un effet indésirable ?",
    ["Déclaration au CRPV ou sur le portail national"],
    ["Imputabilité", "Grave"],
    "Déclarer",
    "Effet indésirable : réaction nocive et non voulue à un médicament, y compris en cas de mésusage, d’erreur ou de surdosage. Grave : décès, mise en jeu du pronostic vital, hospitalisation ou prolongation, incapacité, anomalie congénitale. Détection : y penser devant tout symptôme nouveau (chronologie), recherche d’imputabilité (critères chronologiques, sémiologiques, bibliographiques). Déclaration obligatoire par le professionnel de santé au centre régional de pharmacovigilance ou sur le portail national des signalements, même sans certitude. Prise en compte : arrêt ou adaptation, information du patient, mention dans le dossier.",
    CNPM, saisie=vrai_faux("V Un effet suspecté suffit pour déclarer", "V Une hospitalisation définit un effet grave | Une hospitalisation ne définit pas un effet grave", "F Il faut une imputabilité certaine pour déclarer", "F Le laboratoire est le déclarant exclusif | Les professionnels et les patients peuvent déclarer")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "bonu-stp": "edn-321-02-v58",
    "bonu-amm": "lot-321-01",
    "bonu-circuit": "lot-321-03",
    "bonu-effet": "lot-321-04"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 12) ---
C(Carte("bonu-d-stp1", "321-02", "prises-en-charge", "Suivi thérapeutique pharmacologique", "single", 4,
    "Suivi thérapeutique pharmacologique : définition ?",
    ["Adapter la dose à la concentration"],
    ["Individuel", "Sanguin"],
    "Principe",
    "STP : dosage de la concentration sanguine d’un médicament pour adapter la posologie individuellement ; indiqué pour les médicaments à marge thérapeutique étroite, à forte variabilité, sans critère clinique simple d’efficacité : aminosides, vancomycine, digoxine, lithium, ciclosporine, tacrolimus, certains antiépileptiques, méthotrexate à forte dose. Prélèvement à un moment défini (résiduel ou pic), à l’état d’équilibre.",
    CNPM, saisie=unique("+Adapter la dose à la concentration", "Appliquer une dose fixe standard", "Rechercher une allergie", "Génotyper le patient")))
C(Carte("bonu-d-stp2", "321-02", "prises-en-charge", "Médicaments dosés", "multi", 5,
    "Médicaments relevant d’un suivi thérapeutique pharmacologique ?",
    ["Lithium, vancomycine, tacrolimus, digoxine"],
    ["Marge étroite", "Variabilité"],
    "Exemples",
    "Marge thérapeutique étroite, variabilité forte : lithium, digoxine, aminosides, vancomycine, ciclosporine, tacrolimus, méthotrexate à forte dose.",
    CNPM, saisie=multiple("+Lithium", "+Vancomycine", "+Tacrolimus", "Paracétamol", "Oméprazole")))
C(Carte("bonu-d-stp3", "321-02", "prises-en-charge", "Moment du dosage", "single", 5,
    "Dosage résiduel : quand prélever ?",
    ["Juste avant la dose suivante"],
    ["Équilibre", "Creux"],
    "Moment",
    "Le résiduel se prélève juste avant la prise suivante, à l’état d’équilibre (≈ 5 demi-vies).",
    CNPM, saisie=unique("+Juste avant la dose suivante", "Juste après l’injection", "À n’importe quel moment", "Au premier jour")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("bonu-r-pv1", "321-04", "sante-publique", "Pharmacovigilance", "truefalse", 4,
    "Pharmacovigilance, champ et gravité : vrai ou faux ?",
    ["Évaluer"],
    ["CRPV", "Nocive"],
    "Déclaration",
    "Effet indésirable : réaction nocive et non voulue à un médicament, y compris en cas de mésusage, abus, erreur ou surdosage ; grave si décès, mise en jeu du pronostic vital, hospitalisation, incapacité, anomalie congénitale ; y penser devant tout symptôme nouveau ; déclaration obligatoire par le professionnel de santé au centre régional de pharmacovigilance (les patients peuvent aussi déclarer).",
    ANSM, saisie=vrai_faux("V Mésusage pris en compte | Mésusage hors du champ", "V Déclaration au centre régional de pharmacovigilance | Déclaration réservée au laboratoire", "V Patients autorisés à déclarer | Patients non autorisés à déclarer", "V Hospitalisation : critère de gravité | Hospitalisation : sans lien avec la gravité")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("bonu-l-cir1", "321-03", "prises-en-charge", "Circuit du médicament", "order", 3,
    "Circuit du médicament à l’hôpital : étapes ?",
    ["Prescription informatisée", "Analyse pharmaceutique", "Dispensation", "Administration avec les 5 B", "Surveillance"],
    ["Hôpital", "Sécurité"],
    "Étapes",
    "Conciliation médicamenteuse à l’admission, prescription (informatisée de préférence), analyse pharmaceutique, dispensation, administration avec vérification des 5 B (bon patient, bon médicament, bonne dose, bonne voie, bon moment), puis surveillance de l’efficacité et de la tolérance ; conciliation à la sortie pour éviter les erreurs de transition.",
    CNPM, saisie=ordre("Prescription informatisée", "Analyse pharmaceutique", "Dispensation", "Administration avec les 5 B", "Surveillance")))
C(Carte("bonu-l-con1", "321-03", "prises-en-charge", "Conciliation médicamenteuse", "unique", 3,
    "Conciliation médicamenteuse : objectif ?",
    ["Éviter les erreurs de transition"],
    ["Admission", "Sortie"],
    "Objectif",
    "La conciliation médicamenteuse, à l’admission et à la sortie, compare de façon exhaustive les traitements du patient avant et après la transition pour prévenir les erreurs (omissions, doublons, erreurs de dose).",
    CNPM, saisie=unique("+Éviter les erreurs de transition", "Réduire le prix des traitements", "Remplacer la prescription médicale", "Choisir les génériques")))
C(Carte("bonu-l-amm1", "321-01", "sante-publique", "AMM et remboursement", "match", 3,
    "Instance et rôle : appariez.",
    ["Appariement"],
    ["Médicament", "Accès"],
    "Instances",
    "Bon usage : le bon médicament, au bon patient, à la bonne dose, pour la bonne durée. L’autorisation de mise sur le marché (ANSM ou EMA) évalue qualité, efficacité et sécurité et fixe le résumé des caractéristiques du produit. La commission de la transparence (HAS) évalue SMR et ASMR pour le remboursement ; le CEPS fixe le prix. Accès précoce en l’absence d’alternative.",
    ANSM, saisie=appariement(("AMM", "Fixe le résumé des caractéristiques du produit"), ("Commission de la transparence", "SMR et ASMR"), ("CEPS", "Fixe le prix"), ("Accès précoce", "En l’absence d’alternative"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("bonu-w2-stp1", "321-02", "medicaments", "Moment du dosage pharmacologique", "unique", 2,
    "Suivi thérapeutique pharmacologique : moment du prélèvement ?",
    ["À l’état d’équilibre"],
    ["Dosage", "Concentration"],
    "Moment",
    "Suivi thérapeutique pharmacologique : dosage de la concentration sanguine d’un médicament pour adapter la posologie individuellement. Prélèvement à un moment défini (souvent résiduel, avant la prise suivante), à l’état d’équilibre, atteint après environ 5 demi-vies.",
    CNPM, saisie=unique("+À l’état d’équilibre", "Dès la première prise", "Au hasard de la journée", "Après l’arrêt du traitement")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("bonu-ov2-li1", "321-02", "medicaments", "Lithémie : moment du prélèvement", "unique", 3,
    "Lithium : délai entre la dernière prise et le prélèvement de la lithémie ?",
    ["12 heures"],
    ["Résiduel", "Psychiatrie"],
    "Prélèvement",
    "La lithémie se dose en résiduel, 12 heures après la dernière prise, à l’état d’équilibre (5 à 7 jours après tout changement de dose) ; cibles habituelles 0,5-0,8 mmol/L (forme à libération immédiate) et 0,8-1,2 mmol/L (forme LP) ; principe du suivi thérapeutique pharmacologique : adapter la dose à la concentration des médicaments à marge étroite.",
    CNPM, saisie=unique("+12 heures", "2 heures", "6 heures", "24 heures")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-321-01", "321-04", "sante-publique", "Effet indésirable", "unique", 4,
    "Qui peut déclarer un effet indésirable médicamenteux ?",
    ["Tout le monde, patient compris"],
    ["Portail en ligne", "Obligation pour les soignants"],
    "Acteur",
    "Obligatoire pour médecins, pharmaciens, sages-femmes, dentistes ; possible pour tout usager.",
    ("Collège national de pharmacologie médicale · Référentiel, item 321 Bon usage du médicament", "https://pharmacomedicale.org"), saisie=unique("+Tout le monde, patient compris", "Le médecin hospitalier seul", "Tout soignant, sauf les infirmiers", "Le pharmacien chef seul")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-321-02", "321-01", "sante-publique", "Bon usage du médicament", "unique", 6,
    "ASMR V : que signifie ce niveau ?",
    ["Aucun progrès"],
    ["Comparaison à l’existant", "Commission de la transparence"],
    "Santé publique",
    "Il influe sur le prix négocié.",
    ("ANSM · Autorisations de mise sur le marché, accès précoce et compassionnel", "https://ansm.sante.fr"), saisie=unique("+Aucun progrès", "Progrès majeur", "Médicament dangereux", "Remboursement à 100 %")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-321-03", "321-04", "sante-publique", "Pharmacovigilance", "unique", 6,
    "Effet indésirable grave d’un médicament : quel délai de déclaration pour le médecin ?",
    ["Immédiatement"],
    ["Portail en ligne", "CRPV"],
    "Pharmacologie",
    "Même sans preuve de causalité.",
    ("Collège national de pharmacologie médicale · Référentiel, item 321 Bon usage du médicament", "https://pharmacomedicale.org"), saisie=unique("+Immédiatement", "Sous 1 an", "Sous 6 mois", "À la fin du traitement")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-321-04", "321-01", "sante-publique", "Bon usage du médicament", "unique", 7,
    "SMR insuffisant : quelle conséquence ?",
    ["Pas de remboursement"],
    ["Commission de la transparence", "HAS"],
    "Santé publique",
    "SMR important : 65 %.",
    ("ANSM · Autorisations de mise sur le marché, accès précoce et compassionnel", "https://ansm.sante.fr"), saisie=unique("+Pas de remboursement", "Retrait de l’AMM", "Prix doublé", "Prescription hospitalière")))
C(Carte("v70-321-05", "321-01", "sante-publique", "Bon usage du médicament", "unique", 7,
    "Indication non autorisée : quelle mention écrire sur l’ordonnance ?",
    ["« Hors AMM »"],
    ["Patient informé", "Non remboursé en principe"],
    "Santé publique",
    "Justifiée au dossier.",
    ("ANSM · Autorisations de mise sur le marché, accès précoce et compassionnel", "https://ansm.sante.fr"), saisie=unique("+« Hors AMM »", "« Urgent »", "« Non substituable »", "« Confidentiel »")))
C(Carte("v71-321-01", "321-01", "sante-publique", "Pas mieux que l’existant", "unique", 1,
    "Nouveau comprimé jugé équivalent à ceux du marché : que dit la note V ?",
    ["Aucun progrès"],
    ["Commission de la transparence", "Prix sans surcote"],
    "Signification",
    "Le prix ne peut pas dépasser celui du comparateur.",
    ("ANSM · Autorisations de mise sur le marché, accès précoce et compassionnel", "https://ansm.sante.fr"), saisie=unique("+Aucun progrès", "Progrès majeur", "Progrès important", "Progrès mineur")))
C(Carte("v71-321-02", "321-01", "sante-publique", "À la charge du patient", "unique", 1,
    "Service médical rendu jugé nul par la HAS : quel effet pour l’assuré ?",
    ["Pas de remboursement"],
    ["Vente toujours possible", "Prix libre"],
    "Conséquence",
    "Le médicament reste vendu, à prix libre.",
    ("ANSM · Autorisations de mise sur le marché, accès précoce et compassionnel", "https://ansm.sante.fr"), saisie=unique("+Pas de remboursement", "Prise en charge à 100 %", "Retrait du marché", "Vente interdite")))
C(Carte("v71-321-03", "321-01", "sante-publique", "Deux mots à écrire", "unique", 1,
    "Baclofène ou gabapentine prescrits en dehors du RCP : que doit-on noter ?",
    ["« Hors AMM »"],
    ["Information du patient", "Pas de remboursement en principe"],
    "Mention",
    "Le patient doit être informé.",
    ("ANSM · Autorisations de mise sur le marché, accès précoce et compassionnel", "https://ansm.sante.fr"), saisie=unique("+« Hors AMM »", "« Non substituable »", "« Usage compassionnel »", "« Secret »")))
C(Carte("v71-321-04", "321-02", "seuils", "Attendre cinq demi-vies", "unique", 3,
    "Digoxine débutée hier : quand un dosage aura-t-il un sens ?",
    ["À l’état d’équilibre"],
    ["Cinq demi-vies", "Sauf suspicion de surdosage"],
    "Moment",
    "Une suspicion de surdosage fait exception.",
    ("Collège national de pharmacologie médicale · Référentiel, item 321 Bon usage du médicament", "https://pharmacomedicale.org"), saisie=unique("+À l’état d’équilibre", "À la première heure", "Après une double dose", "Le jour de l’arrêt")))
C(Carte("v71-321-05", "321-02", "seuils", "Du soir au matin", "unique", 2,
    "Téralithe pris à 20 heures : à quel intervalle de la prise mesure-t-on le taux ?",
    ["12 heures"],
    ["Avant la prise du matin", "24 heures pour la forme LP"],
    "Intervalle",
    "Un prélèvement trop précoce surestime le taux.",
    ("Collège national de pharmacologie médicale · Référentiel, item 321 Bon usage du médicament", "https://pharmacomedicale.org"), saisie=unique("+12 heures", "1 heure", "48 heures", "3 heures")))
C(Carte("v71-321-06", "321-02", "methodologie", "Un dosage qui sert à quelque chose", "unique", 2,
    "Vancomycine, ciclosporine, lithium : dans quel but mesure-t-on leur taux sanguin ?",
    ["Adapter la dose à la concentration"],
    ["Marge thérapeutique étroite", "Variabilité entre patients"],
    "But",
    "Il suppose une relation entre concentration et effet.",
    ("Collège national de pharmacologie médicale · Référentiel, item 321 Bon usage du médicament", "https://pharmacomedicale.org"), saisie=unique("+Adapter la dose à la concentration", "Vérifier la marque du médicament", "Dépister une allergie", "Mesurer l’efficacité du rein")))
C(Carte("v71-321-07", "321-02", "prises-en-charge", "Le creux avant la prise", "unique", 1,
    "Concentration résiduelle du tacrolimus : à quel moment piquer ?",
    ["Juste avant la dose suivante"],
    ["C0", "Heure notée sur le tube"],
    "Moment",
    "On note l’heure exacte de la prise et du prélèvement.",
    ("Collège national de pharmacologie médicale · Référentiel, item 321 Bon usage du médicament", "https://pharmacomedicale.org"), saisie=unique("+Juste avant la dose suivante", "Une heure après la prise", "Au milieu de la nuit", "N’importe quand")))
C(Carte("v71-321-08", "321-04", "sante-publique", "Un geste pour les autres", "unique", 6,
    "Choc après une injection de fer : quand prévenir la pharmacovigilance ?",
    ["Immédiatement"],
    ["Effet grave", "Portail de signalement"],
    "Moment",
    "Le doute suffit, l’imputabilité est jugée ensuite.",
    ("Collège national de pharmacologie médicale · Référentiel, item 321 Bon usage du médicament", "https://pharmacomedicale.org"), saisie=unique("+Immédiatement", "Dans les 6 mois", "Après enquête judiciaire", "Après accord du laboratoire")))
