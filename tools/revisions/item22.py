"""Item 22 · Maladies rares."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PNMR = ("Ministère de la Santé · Plan national maladies rares 4 (2025-2030)", "https://sante.gouv.fr")
ORPHA = ("Orphanet · Portail des maladies rares et des médicaments orphelins", "https://www.orpha.net")

LOT = Lot(items=[22], theme={22: "prevention"}, icone={22: "family"}, etiquette={22: "Maladies rares"})
C = LOT.cartes.append

C(Carte("mrar-definition", "22-01", "seuils", "Définition d’une maladie rare", "single", 1,
    "Seuil de prévalence définissant une maladie rare en Europe ?",
    ["Moins de 1 personne sur 2 000"],
    ["Prévalence", "Europe"],
    "1 sur 2 000",
    "En Europe, une maladie est dite rare lorsqu’elle touche moins d’une personne sur 2 000. Il existe plus de 7 000 maladies rares, d’origine génétique pour environ 80 % d’entre elles, souvent chroniques, graves, évolutives, débutant dans l’enfance pour la moitié. Une maladie orpheline est une maladie rare sans traitement curatif.",
    ORPHA, saisie=unique("+Moins de 1 personne sur 2 000", "Moins de 1 personne sur 200", "Moins de 1 personne sur 100 000", "Moins de 1 000 cas en France")))
C(Carte("mrar-organisation", "22-02", "sante-publique", "Organisation des soins", "match", 2,
    "Associez chaque structure maladies rares à son rôle.",
    ["Centre de référence → expertise nationale"],
    ["Filière", "Centre de compétence"],
    "Trois niveaux",
    "Organisation (plans nationaux maladies rares depuis 2005) : centres de référence maladies rares (expertise, recours, recherche, rédaction des protocoles nationaux de diagnostic et de soins, PNDS), centres de compétence (prise en charge de proximité), filières de santé maladies rares (23 filières qui coordonnent les acteurs d’un groupe de maladies), réseaux européens de référence (ERN), plateformes d’expertise, plan France médecine génomique (séquençage du génome). Orphanet : portail d’information. Banque nationale de données maladies rares.",
    PNMR, saisie=appariement(("Centre de référence", "Expertise et recours national"), ("Centre de compétence", "Prise en charge de proximité"), ("Filière de santé", "Coordination d’un groupe de maladies"), ("PNDS", "Protocole de soins de référence"))))
C(Carte("mrar-exemples", "22-03", "maladies", "Maladies rares parmi les plus fréquentes", "multi", 2,
    "Maladies rares parmi les plus fréquentes en France ?",
    ["Drépanocytose"],
    ["Moins d’une personne sur 2 000", "Génétique"],
    "Exemples",
    "Parmi les maladies rares les plus fréquentes : drépanocytose (maladie génétique la plus fréquente en France), mucoviscidose, hémophilie, myopathie de Duchenne, sclérose latérale amyotrophique, maladie de Huntington, neurofibromatose de type 1, syndrome de l’X fragile, sclérodermie systémique, amylose, maladies lysosomales, phénylcétonurie (dépistée à la naissance).",
    ORPHA, saisie=multiple("+Drépanocytose", "+Mucoviscidose", "+Neurofibromatose de type 1", "+Myopathie de Duchenne", "Diabète de type 2", "Hypertension artérielle")))
C(Carte("mrar-epidemio", "22-04", "sante-publique", "Épidémiologie des maladies rares", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie des maladies rares ?",
    ["Environ 3 millions de personnes en France"],
    ["Génétique", "Enfance"],
    "Rares mais nombreuses",
    "Prises individuellement rares, les maladies rares sont collectivement fréquentes : environ 3 millions de personnes en France (4,5 % de la population) et 30 millions en Europe. Environ 80 % sont d’origine génétique, la moitié débute avant 5 ans, beaucoup entraînent un handicap ou réduisent l’espérance de vie. Moins de 5 % disposent d’un traitement spécifique.",
    PNMR, saisie=vrai_faux("V Elles concernent environ 3 millions de personnes en France | Elles concernent environ 30 000 personnes en France", "V Elles sont majoritairement génétiques | Elles sont majoritairement infectieuses", "F La plupart ont un traitement curatif | La plupart n’ont pas de traitement curatif", "F Elles débutent surtout après 60 ans | Elles débutent souvent dans l’enfance")))
C(Carte("mrar-errance", "22-05", "methodologie", "Errance et impasse diagnostiques", "single", 1,
    "Aucun diagnostic malgré toutes les investigations disponibles : comment l’appeler ?",
    ["Impasse diagnostique"],
    ["Errance", "Échec des investigations"],
    "Terminologie",
    "Errance diagnostique : période pendant laquelle le diagnostic n’est pas posé faute d’avoir réalisé les investigations appropriées ou d’avoir orienté vers l’expert (délai moyen de plusieurs années, consultations multiples, examens inutiles, retard de prise en charge). Impasse diagnostique : absence de diagnostic malgré la réalisation de toutes les investigations disponibles en l’état actuel des connaissances ; le patient doit être suivi et réévalué (séquençage, cohortes de patients sans diagnostic).",
    PNMR, saisie=unique("+Impasse diagnostique", "Errance diagnostique", "Retard diagnostique", "Erreur diagnostique")))
C(Carte("mrar-ville", "22-06", "prises-en-charge", "Prise en charge en ville", "multi", 2,
    "Rôle du médecin généraliste dans les maladies rares ?",
    ["Évoquer le diagnostic et orienter vers un centre expert"],
    ["ALD", "Coordination"],
    "Rôle de proximité",
    "Le médecin généraliste évoque une maladie rare (symptômes inhabituels, atteinte multisystémique, histoire familiale, consanguinité), oriente vers un centre de référence ou de compétence, coordonne le parcours de soins en lien avec l’équipe experte, s’appuie sur le PNDS et sur Orphanet, demande la prise en charge en affection de longue durée, accompagne le patient et sa famille (conseil génétique, MDPH, associations de patients, éducation thérapeutique), gère les urgences (carte d’urgence maladie rare).",
    PNMR, saisie=multiple("+Orienter vers un centre de référence", "+Demander l’ALD", "+Coordonner avec l’équipe experte", "+Orienter vers les associations de patients", "Poser les diagnostics génétiques", "Prescrire seul les traitements innovants hospitaliers")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "mrar-definition": "edn-022-01-v57",
    "mrar-errance": "edn-022-05-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("mrar-w-err", "22-05", "seuils", "Errance et impasse diagnostiques", "single", 6,
    "Maladie rare dont la cause reste inconnue malgré toutes les investigations : terme ?",
    ["Impasse diagnostique"],
    ["Bilan complet", "Échec", "Sans nom"],
    "Investigations épuisées",
    "Errance diagnostique : retard au diagnostic faute d’orientation adaptée (examens non réalisés). Impasse diagnostique : absence de diagnostic malgré la mise en œuvre de toutes les investigations disponibles.",
    PNMR, saisie=unique("+Impasse diagnostique", "Errance diagnostique", "Diagnostic différentiel", "Diagnostic d’exclusion après bilan simplifié")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("mrar-e-err1", "022-05", "sante-publique", "Errance diagnostique", "single", 3,
    "Diagnostic non posé faute d’investigations appropriées : terme ?",
    ["Errance diagnostique"],
    ["Maladie rare", "Retard", "Orientation"],
    "Terme",
    "Errance diagnostique : période durant laquelle le diagnostic n’est pas posé faute d’avoir réalisé les investigations appropriées (retard d’orientation). Impasse diagnostique : absence de diagnostic malgré toutes les investigations disponibles.",
    PNMR, saisie=unique("+Errance diagnostique", "Impasse diagnostique", "Nomadisme médical", "Sous-diagnostic")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("mrar-b-def1", "022-01", "maladies", "Maladie orpheline", "single", 4,
    "Maladie orpheline : définition ?",
    ["Maladie rare sans traitement curatif"],
    ["Prévalence basse", "Thérapeutique"],
    "Définition",
    "Maladie rare : prévalence < 1/2 000 (Europe) ; plus de 7 000 maladies, d’origine génétique pour environ 80 % d’entre elles, débutant dans l’enfance pour la moitié, souvent chroniques, évolutives et invalidantes. Une maladie orpheline est une maladie rare sans traitement curatif.",
    PNMR, saisie=unique("+Maladie rare sans traitement curatif", "Maladie fréquente sans spécialiste référent", "Maladie touchant les enfants abandonnés", "Maladie infectieuse émergente")))
C(Carte("mrar-b-def2", "022-01", "etiologies", "Origine des maladies rares", "single", 5,
    "Maladies rares : part d’origine génétique ?",
    ["Environ 80 %"],
    ["Héréditaire", "Proportion"],
    "Origine",
    "Environ 80 % des maladies rares sont d’origine génétique ; la moitié débute dans l’enfance.",
    PNMR, saisie=unique("+Environ 80 %", "Environ 5 %", "Environ 30 %", "Environ 50 %")))
C(Carte("mrar-b-def3", "022-01", "maladies", "Maladies rares : caractères", "multi", 5,
    "Maladies rares : caractéristiques fréquentes ?",
    ["Chroniques, évolutives, début dans l’enfance pour la moitié"],
    ["Handicap", "Errance"],
    "Profil",
    "Souvent chroniques, évolutives, invalidantes ; la moitié débute dans l’enfance ; errance diagnostique fréquente.",
    PNMR, saisie=multiple("+Souvent chroniques", "+Évolutives", "+Début dans l’enfance pour la moitié", "Guérison spontanée habituelle", "Origine infectieuse majoritaire")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("mrar-t-ville1", "022-06", "prises-en-charge", "Maladie rare en ville", "multiple", 4,
    "Maladie rare : rôle du médecin traitant ?",
    ["Demander l’ALD", "Suivre le PNDS", "Remettre la carte d’urgence"],
    ["Centre de référence", "Coordination"],
    "Parcours",
    "Le médecin traitant demande la prise en charge en affection de longue durée, s’appuie sur le PNDS (protocole national de diagnostic et de soins), remet la carte d’urgence maladie rare et coordonne avec le centre de référence ou de compétence.",
    PNMR, saisie=multiple("+Demander l’ALD", "+Suivre le PNDS", "+Remettre la carte d’urgence", "Arrêter le suivi en ville", "Prescrire hors AMM d’emblée")))
C(Carte("mrar-t-evoq1", "022-06", "signes", "Évoquer une maladie rare", "multiple", 4,
    "Signes évocateurs d’une maladie rare ?",
    ["Atteinte multisystémique", "Histoire familiale", "Symptômes inhabituels"],
    ["Errance", "Orphanet"],
    "Repérage",
    "Évoquer une maladie rare devant une atteinte multisystémique, une histoire familiale, des symptômes inhabituels ou résistants aux traitements usuels ; limiter l’errance diagnostique.",
    ORPHA, saisie=multiple("+Atteinte multisystémique", "+Histoire familiale", "+Symptômes inhabituels", "Réponse rapide au traitement usuel", "Début après 80 ans")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("mrar-o-ex1", "022-03", "maladies", "Maladies rares fréquentes", "match", 4,
    "Maladie rare : particularité ?",
    ["Appariement"],
    ["Fréquence", "Hérédité"],
    "Exemples",
    "Parmi les maladies rares les plus fréquentes : mucoviscidose (maladie génétique grave la plus fréquente en France), drépanocytose (maladie génétique la plus fréquente en France), syndrome de l’X fragile (déficience intellectuelle héréditaire), maladie de Huntington, sclérose latérale amyotrophique, sclérodermie systémique.",
    ORPHA, saisie=appariement(("Drépanocytose", "Génétique la plus fréquente"), ("X fragile", "Déficience intellectuelle héréditaire"), ("Huntington", "Transmission dominante"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("mrar-a-org1", "022-02", "sante-publique", "Organisation maladies rares", "multiple", 3,
    "Maladies rares : organisation en France ?",
    ["Centres de référence", "Plans nationaux depuis 2005", "Réseaux européens de référence"],
    ["Filières", "Orphanet"],
    "Organisation",
    "Organisation : plans nationaux maladies rares depuis 2005, centres de référence et de compétence, filières de santé maladies rares, réseaux européens de référence, portail d’information Orphanet, plan France médecine génomique (séquençage du génome).",
    PNMR, saisie=multiple("+Centres de référence", "+Plans nationaux depuis 2005", "+Réseaux européens de référence", "Prise en charge en ville sans centre", "Absence de coordination européenne")))
C(Carte("mrar-a-org2", "022-02", "sante-publique", "Outils maladies rares", "match", 3,
    "Dispositif et rôle : appariez.",
    ["Appariement"],
    ["Rare", "Diagnostic"],
    "Dispositifs",
    "Orphanet : portail d’information. Plan France médecine génomique : accès au séquençage du génome. Réseaux européens de référence : expertise partagée entre pays. Centres de référence : expertise nationale.",
    ORPHA, saisie=appariement(("Orphanet", "Portail d’information"), ("France médecine génomique", "Séquençage du génome"), ("Réseaux européens de référence", "Expertise entre pays"))))
C(Carte("mrar-a-epi1", "022-04", "sante-publique", "Épidémiologie des maladies rares", "truefalse", 2,
    "Maladies rares en chiffres : vrai ou faux ?",
    ["Évaluer"],
    ["Prévalence", "Génétique"],
    "Épidémiologie",
    "Les maladies rares (moins de 1 sur 2 000) sont collectivement fréquentes (environ 4,5 % de la population). Environ 80 % sont d’origine génétique, la moitié débute avant 5 ans, beaucoup entraînent un handicap ; moins de 5 % disposent d’un traitement spécifique.",
    ORPHA, saisie=vrai_faux("V Environ 80 % d’origine génétique | Environ 20 % d’origine génétique", "V Moins de 5 % ont un traitement spécifique | Plus de la moitié ont un traitement spécifique", "V La moitié débute avant 5 ans | La plupart débutent après 60 ans")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("mrar-s2-err1", "022-05", "sante-publique", "Errance et impasse diagnostiques", "match", 2,
    "Associer chaque notion à sa définition dans les maladies rares.",
    ["Appariement"],
    ["Rare", "Diagnostic"],
    "Définitions",
    "Errance diagnostique : retard au diagnostic faute d’orientation adaptée (consultations multiples, délai moyen de plusieurs années, retard de prise en charge), alors qu’un diagnostic aurait été possible. Impasse diagnostique : absence de diagnostic malgré la réalisation de toutes les investigations disponibles en l’état actuel des connaissances, après avoir orienté vers l’expert.",
    PNMR, saisie=appariement(("Errance", "Orientation inadaptée"), ("Impasse", "Investigations complètes sans réponse"), ("Centre de référence", "Expertise maladies rares"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("mrar-w2-def1", "022-01", "seuils", "Définition d’une maladie rare", "unique", 1,
    "Maladie rare en Europe : prévalence maximale ?",
    ["1 personne sur 2 000"],
    ["Orphelin", "Prévalence"],
    "Seuil européen",
    "Maladie rare : prévalence inférieure à 1 personne sur 2 000 (seuil européen). Environ 7 000 maladies rares, 3 millions de personnes concernées en France, 80 % d’origine génétique, souvent chroniques, graves et invalidantes, avec une errance diagnostique fréquente.",
    PNMR, saisie=unique("+1 personne sur 2 000", "1 personne sur 200", "1 personne sur 100 000", "1 personne sur 20 000")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("mrar-b3-err1", "022-05", "sante-publique", "Errance vs impasse diagnostique", "match", 2,
    "Maladies rares, notions clés : appariez.",
    ["Appariement"],
    ["Rare", "Errance"],
    "Notions",
    "Errance diagnostique : retard au diagnostic faute d’orientation adaptée alors qu’un diagnostic aurait été possible (délai moyen de plusieurs années, consultations multiples, retard de prise en charge). Impasse diagnostique : absence de diagnostic malgré la réalisation de toutes les investigations disponibles en l’état des connaissances.",
    PNMR, saisie=appariement(("Errance diagnostique", "Diagnostic possible mais retardé"), ("Impasse diagnostique", "Pas de diagnostic malgré un bilan complet"), ("Filière de santé maladies rares", "Coordination nationale par groupe de maladies"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("mrar-d3-fr1", "022-01", "sante-publique", "Maladies rares en France", "multiple", 2,
    "Maladies rares en France : caractéristiques ?",
    ["3 millions de personnes", "Errance diagnostique fréquente", "Environ 80 % génétiques"],
    ["Rare", "Épidémiologie"],
    "Caractéristiques",
    "Maladie rare : prévalence < 1/2 000 (seuil européen) ; ≈ 7 000 maladies, 3 millions de personnes concernées en France ; 80 % d’origine génétique, souvent chroniques, évolutives, débutant dans l’enfance ; errance diagnostique fréquente ; plans nationaux maladies rares, centres de référence et filières.",
    PNMR, saisie=multiple("+3 millions de personnes", "+Errance diagnostique fréquente", "+Environ 80 % génétiques", "Prévalence inférieure à 1 sur 100", "Moins de 1 000 personnes atteintes en France")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("mrar-e3-ville1", "022-06", "prises-en-charge", "Maladies rares : ressources", "multiple", 2,
    "Maladie rare : ressources pour le médecin généraliste ?",
    ["Orphanet", "Centres de référence", "PNDS de la HAS"],
    ["Maladie rare", "Ville"],
    "Ressources",
    "Prise en charge des maladies rares en ville : le médecin généraliste évoque le diagnostic, oriente vers un centre de référence ou de compétence (filières de santé maladies rares), coordonne, demande l’ALD ; ressources : Orphanet (informations et annuaires), PNDS de la HAS, Maladies Rares Info Services, associations de patients, carte d’urgence.",
    ORPHA, saisie=multiple("+Orphanet", "+Centres de référence", "+PNDS de la HAS", "Forum de patients non modéré", "Réseaux sociaux grand public")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("mrar-f3-err1", "022-05", "sante-publique", "Errance diagnostique : durée", "unique", 2,
    "Maladies rares en France : durée moyenne d’errance diagnostique ?",
    ["Environ 5 ans"],
    ["Rareté", "Parcours"],
    "Durée",
    "Errance diagnostique : absence de diagnostic faute d’accès aux investigations ou aux experts adaptés (durée moyenne ≈ 5 ans pour une maladie rare en France, plus d’un quart des patients attendent plus de 5 ans) ; impasse diagnostique : absence de diagnostic malgré toutes les investigations disponibles ; leviers : centres de référence, filières, séquençage (PFMG 2025).",
    PNMR, saisie=unique("+Environ 5 ans", "Environ 3 semaines", "Environ 6 mois", "Plus de 40 ans en moyenne")))
C(Carte("mrar-f3-imp1", "022-05", "sante-publique", "Impasse diagnostique : leviers", "multiple", 2,
    "Maladie rare sans diagnostic : leviers pour sortir de l’errance ?",
    ["Centre de référence maladies rares", "Séquençage du génome", "Réévaluation régulière"],
    ["Rareté", "Parcours"],
    "Leviers",
    "Pour réduire l’errance et l’impasse diagnostiques : orientation vers un centre de référence ou de compétence maladies rares, filières de santé maladies rares, réunions de concertation pluridisciplinaire, séquençage du génome (plan France médecine génomique), registre national (BNDMR), réévaluation régulière des patients en impasse.",
    ORPHA, saisie=multiple("+Centre de référence maladies rares", "+Séquençage du génome", "+Réévaluation régulière", "Arrêt du suivi spécialisé", "Attendre sans exploration")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("mrar-k3-freq1", "022-03", "maladies", "Maladies rares fréquentes", "match", 2,
    "Associer chaque maladie rare à son trait",
    ["Appariement"],
    ["Rare", "Orphelin"],
    "Exemples",
    "Parmi les maladies rares les plus fréquentes : mucoviscidose (maladie génétique grave la plus fréquente en France, dépistée à la naissance), drépanocytose, hémophilie, phénylcétonurie, sclérose latérale amyotrophique, sclérodermie systémique, myopathie de Duchenne, maladies lysosomales.",
    PNMR, saisie=appariement(("Mucoviscidose", "Maladie génétique grave la plus fréquente"), ("Phénylcétonurie", "Régime pauvre en phénylalanine"), ("Hémophilie", "Déficit en facteur de coagulation"), ("Sclérose latérale amyotrophique", "Atteinte des motoneurones"))))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-022-01", "022-06", "sante-publique", "Maladies rares", "unique", 7,
    "Quel site français décrit les maladies rares et leurs centres ?",
    ["Orphanet"],
    ["Inserm", "Fiches d’urgence"],
    "Santé publique",
    "Cartes d’urgence aussi.",
    ("Ministère de la Santé · Plan national maladies rares 4 (2025-2030)", "https://sante.gouv.fr"), saisie=unique("+Orphanet", "Cochrane", "PubMed", "CRAT")))
