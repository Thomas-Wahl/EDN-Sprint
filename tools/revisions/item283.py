"""Item 283 · Constipation chez l’enfant et l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org")
ROME = ("Critères de Rome IV, troubles fonctionnels intestinaux (2016), doi:10.1053/j.gastro.2016.02.031", "https://doi.org/10.1053/j.gastro.2016.02.031")

LOT = Lot(items=[283], theme={283: "gastro"}, icone={283: "stomach"}, etiquette={283: "Constipation"})
C = LOT.cartes.append

C(Carte("cnst-epidemio-enfant", "283-01", "sante-publique", "Constipation de l’enfant : fréquence", "truefalse", 3,
    "Vrai ou faux sur la constipation de l’enfant ?",
    ["Fréquente et le plus souvent fonctionnelle"],
    ["Fonctionnelle", "Propreté"],
    "Fréquente",
    "La constipation touche environ 10 % des enfants (3 à 30 % selon les définitions) et représente une part importante des consultations de gastro-entérologie pédiatrique. Elle est fonctionnelle dans plus de 90 % des cas, avec des pics de fréquence lors de la diversification alimentaire, de l’acquisition de la propreté et de l’entrée à l’école. Chez l’adulte, prévalence d’environ 15 à 20 %, prédominance féminine, augmentation avec l’âge.",
    CDU, saisie=vrai_faux("V Elle est fonctionnelle dans plus de 90 % des cas", "V L’acquisition de la propreté est une période à risque | L’acquisition de la propreté protège de la constipation", "F Elle est exceptionnelle chez l’enfant | Elle est fréquente chez l’enfant", "F Elle est le plus souvent organique")))
C(Carte("cnst-definition", "283-02", "signes", "Définition de la constipation chronique", "multi", 1,
    "Critères de constipation chronique de l’adulte (Rome IV) ?",
    ["Moins de 3 selles par semaine"],
    ["6 mois", "Défécation"],
    "Rome IV",
    "Constipation chronique : symptômes évoluant depuis au moins 6 mois (présents les 3 derniers mois). Critères de Rome IV, au moins 2 parmi : moins de 3 selles spontanées par semaine, efforts de poussée, selles dures ou fragmentées (Bristol 1-2), sensation d’évacuation incomplète, sensation de blocage anorectal, manœuvres digitales, dans plus d’un quart des défécations. On distingue la constipation de transit (ralentissement colique) et la constipation terminale (dyschésie, trouble de l’évacuation rectale).",
    ROME, saisie=multiple("+Moins de 3 selles par semaine", "+Efforts de poussée", "+Selles dures", "+Sensation d’évacuation incomplète", "Selles liquides plus de 3 fois par jour", "Selles quotidiennes molles")))
C(Carte("cnst-origine-enfant", "283-03", "mecanismes", "Constipation fonctionnelle ou organique chez l’enfant", "single", 3,
    "Cause congénitale à évoquer devant un retard d’émission du méconium ?",
    ["Maladie de Hirschsprung"],
    ["Méconium", "48 heures"],
    "Aganglionose",
    "Chez l’enfant, la constipation fonctionnelle (rétention volontaire après une défécation douloureuse, cercle vicieux) est de loin la plus fréquente. Origine organique à évoquer : maladie de Hirschsprung (absence congénitale de cellules ganglionnaires des plexus nerveux du côlon distal, retard d’émission du méconium au-delà de 48 heures, constipation dès la naissance, ballonnement, ampoule rectale vide), malformations anorectales, mucoviscidose (iléus méconial), hypothyroïdie, causes neurologiques médullaires, maladie cœliaque, intoxication au plomb, allergie aux protéines du lait de vache.",
    CDU, saisie=unique("+Maladie de Hirschsprung", "Fissure anale", "Allergie aux protéines du lait", "Constipation fonctionnelle")))
C(Carte("cnst-imagerie", "283-04", "imagerie", "Indications de l’imagerie", "truefalse", 3,
    "Vrai ou faux sur les examens devant une constipation ?",
    ["Coloscopie si signe d’alarme"],
    ["Signes inquiétants", "Temps de transit"],
    "Alarme",
    "Adulte : pas d’examen systématique en l’absence de signe d’alarme ; coloscopie en cas de signes d’alarme (âge supérieur à 50 ans sans dépistage antérieur, rectorragies, anémie, amaigrissement, constipation récente ou modifiée, antécédent familial de cancer colorectal) ; bilan biologique (TSH, calcémie, glycémie). Constipation rebelle : temps de transit colique aux marqueurs radio-opaques, manométrie anorectale, défécographie. Enfant : abdomen sans préparation inutile en routine ; lavement opaque, manométrie anorectale et biopsie rectale si suspicion de Hirschsprung.",
    CDU, saisie=vrai_faux("V Une coloscopie est indiquée devant des rectorragies | Une coloscopie est inutile devant des rectorragies", "V Le temps de transit explore une constipation rebelle | Le temps de transit est l’examen de première intention", "F Un abdomen sans préparation est systématique chez l’enfant | Un abdomen sans préparation n’est pas systématique chez l’enfant", "F Une coloscopie est systématique chez tout constipé | Une coloscopie n’est pas systématique chez le constipé")))
C(Carte("cnst-clinique", "283-05", "signes", "Caractéristiques cliniques et diagnostic différentiel", "multi", 2,
    "Signes d’alarme devant une constipation de l’adulte ?",
    ["Rectorragies"],
    ["Changement du transit", "Altération de l’état général"],
    "Alarme",
    "Examen clinique : interrogatoire (ancienneté, fréquence et consistance des selles, échelle de Bristol, efforts, manœuvres digitales, médicaments constipants : opioïdes, anticholinergiques, fer, inhibiteurs calciques, antidépresseurs), examen abdominal, examen proctologique et toucher rectal (fécalome, rectocèle, anisme, fissure). Signes d’alarme : début récent après 50 ans, rectorragies, anémie, amaigrissement, masse. Diagnostics différentiels : syndrome de l’intestin irritable à prédominance de constipation (douleur au premier plan), fausse diarrhée du constipé, occlusion.",
    CDU, saisie=multiple("+Rectorragies", "+Constipation récente après 50 ans", "+Amaigrissement", "+Anémie ferriprive", "Selles dures depuis l’enfance", "Constipation ancienne stable sans signe associé")))
C(Carte("cnst-causes", "283-06", "etiologies", "Causes de constipation", "sort", 2,
    "Constipation fonctionnelle ou cause organique ?",
    ["Hypothyroïdie : organique"],
    ["Médicaments", "Endocrinien"],
    "Éliminer",
    "Constipation fonctionnelle (diagnostic le plus fréquent, après élimination d’une cause) : transit lent, dyssynergie abdomino-pelvienne. Causes organiques ou secondaires : médicaments (opioïdes, anticholinergiques, neuroleptiques, fer, inhibiteurs calciques, sétrons), endocriniennes et métaboliques (hypothyroïdie, hypercalcémie, diabète avec neuropathie, hypokaliémie), neurologiques (Parkinson, sclérose en plaques, lésion médullaire), obstacle (cancer colorectal, sténose), causes congénitales chez l’enfant (Hirschsprung, malformations anorectales).",
    CDU, saisie=tri("Fonctionnelle", "Organique", a=["Transit lent idiopathique", "Dyssynergie abdomino-pelvienne"], b=["Hypothyroïdie", "Hypercalcémie", "Traitement opioïde", "Cancer colorectal"])))
C(Carte("cnst-mhd", "283-07", "prises-en-charge", "Règles hygiéno-diététiques", "multi", 1,
    "Règles hygiéno-diététiques devant une constipation ?",
    ["Enrichir l’alimentation en fibres"],
    ["Hydratation", "Horaire"],
    "Alimentation",
    "Règles hygiéno-diététiques : enrichissement progressif en fibres (fruits, légumes, céréales complètes, 20 à 30 g par jour), hydratation suffisante (sans excès inutile), activité physique, ne pas différer le besoin, présentation régulière aux toilettes (après le repas, réflexe gastro-colique), position favorisant l’exonération (pieds surélevés sur un marchepied). Chez l’enfant : passage régulier aux toilettes, apprentissage de la propreté sans contrainte.",
    CDU, saisie=multiple("+Enrichir l’alimentation en fibres", "+Ne pas différer le besoin", "+Activité physique", "+Pieds surélevés sur un marchepied", "Supprimer les fruits", "Réduire l’apport hydrique")))
C(Carte("cnst-complications-enfant", "283-08", "complications", "Complications de la constipation de l’enfant", "multi", 2,
    "Complications de la constipation chronique de l’enfant ?",
    ["Encoprésie"],
    ["Rétention stercorale", "Vessie voisine"],
    "Souillures",
    "Complications chez l’enfant : fécalome, encoprésie (fuites de selles par regorgement autour d’un fécalome, souvent confondue avec une diarrhée), fissure anale et douleurs entretenant la rétention, douleurs abdominales récurrentes, troubles mictionnels et infections urinaires (compression vésicale), retentissement psychologique et social (moqueries, absentéisme), conflits familiaux.",
    CDU, saisie=multiple("+Encoprésie", "+Fécalome", "+Infections urinaires récidivantes", "+Fissure anale", "Occlusion sur volvulus du grêle", "Diabète de type 1")))
C(Carte("cnst-traitement", "283-09", "medicaments", "Traitement de la constipation chronique", "order", 2,
    "Ordonnez la prise en charge d’une constipation chronique fonctionnelle de l’adulte.",
    ["Règles hygiéno-diététiques d’abord"],
    ["Macrogol", "Biofeedback"],
    "Paliers",
    "Prise en charge : règles hygiéno-diététiques, puis laxatifs osmotiques (macrogol, lactulose) ou de lest (psyllium), en première intention ; laxatifs stimulants (bisacodyl, séné) en traitement court ou de recours ; suppositoires ou lavements en cas de constipation terminale ; prucalopride en cas d’échec. Constipation terminale par dyssynergie : rééducation par biofeedback. Chez l’enfant : désimpaction du fécalome (macrogol à forte dose), puis traitement d’entretien par macrogol prolongé (plusieurs mois), accompagnement comportemental.",
    CDU, saisie=ordre("Règles hygiéno-diététiques", "Laxatif osmotique ou de lest", "Laxatif stimulant ou voie rectale", "Avis spécialisé et explorations")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "cnst-epidemio-enfant": "edn-283-01-v58",
    "cnst-definition": "edn-283-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("cnst-w-rhd", "283-07", "prises-en-charge", "Règles hygiénodiététiques", "single", 6,
    "Constipation fonctionnelle : apport en fibres recommandé ?",
    ["25 à 30 g par jour"],
    ["Progressif", "Hydratation", "Légumes"],
    "Quantité",
    "Règles hygiénodiététiques : fibres alimentaires progressivement augmentées (25-30 g/j), hydratation suffisante, activité physique, présentation régulière aux toilettes, position adaptée (marchepied).",
    CDU, saisie=unique("+25 à 30 g par jour", "5 g par jour", "80 g par jour", "Pas plus de 10 g par jour pour éviter les ballonnements")))
C(Carte("cnst-w-diff", "283-05", "signes", "Constipation : diagnostic différentiel", "single", 6,
    "Constipation récente après 50 ans : examen à réaliser ?",
    ["Coloscopie"],
    ["Cancer colorectal", "Signe d’alarme", "Récent"],
    "Exploration endoscopique",
    "Constipation : critères de Rome IV. Signes d’alarme (début récent après 50 ans, rectorragies, amaigrissement, anémie, antécédent familial de cancer colorectal) : coloscopie.",
    ROME, saisie=unique("+Coloscopie", "Manométrie anorectale", "Temps de transit colique", "Échographie abdominale suivie d’un régime riche en fibres")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("cnst-f-cli1", "283-05", "maladies", "Constipation : SII-C", "single", 6,
    "Constipation chronique avec douleur abdominale au premier plan, soulagée par l’exonération : diagnostic ?",
    ["SII à constipation"],
    ["Douleur", "Fonctionnel"],
    "Différentiel",
    "Constipation chronique : rechercher des signes d’alarme (âge > 50 ans, rectorragies, AEG, anémie, antécédent familial de cancer colorectal → coloscopie) ; si la douleur est au premier plan, il s’agit d’un syndrome de l’intestin irritable à prédominance de constipation.",
    ROME, saisie=unique("+SII à constipation", "Dyschésie isolée", "Cancer du rectum", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("cnst-e-gc1", "283-07", "mecanismes", "Réflexe gastro-colique", "single", 4,
    "Constipation : moment conseillé pour aller aux toilettes ?",
    ["Après un repas"],
    ["Réflexe", "Régularité", "Matin"],
    "Moment",
    "Règles hygiéno-diététiques : fibres, hydratation, activité physique, présentation régulière aux toilettes en profitant du réflexe gastro-colique (après le petit-déjeuner), position adaptée.",
    CDU, saisie=unique("+Après un repas", "À jeun le soir", "Au coucher", "Avant le repas")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("cnst-m-def2", "283-02", "seuils", "Constipation chronique : durée", "single", 4,
    "Rome IV : ancienneté des symptômes de constipation chronique ?",
    ["6 mois"],
    ["Rome", "Chronicité"],
    "Durée",
    "Symptômes évoluant depuis au moins 6 mois, critères présents au cours des 3 derniers mois.",
    ROME, saisie=unique("+6 mois", "1 mois", "3 semaines", "2 ans")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("cnst-o-trt1", "283-09", "prises-en-charge", "Constipation chronique : traitement", "order", 3,
    "Constipation chronique de l’adulte : étapes du traitement ?",
    ["Mesures hygiéno-diététiques", "Laxatif osmotique", "Laxatif stimulant en traitement court"],
    ["Fibres", "Macrogol"],
    "Paliers",
    "En première intention : fibres, hydratation, activité physique, présentation régulière aux toilettes ; puis laxatif osmotique (macrogol) ; laxatif stimulant en traitement court ; lavements ou suppositoires en cas de constipation terminale ; prucalopride en cas d’échec.",
    CDU, saisie=ordre("Mesures hygiéno-diététiques", "Laxatif osmotique", "Laxatif stimulant en traitement court")))
C(Carte("cnst-o-trt2", "283-09", "prises-en-charge", "Fécalome de l’enfant", "unique", 4,
    "Constipation de l’enfant avec fécalome : traitement initial ?",
    ["Macrogol à forte dose"],
    ["Désimpaction", "Entretien"],
    "Désimpaction",
    "Désimpaction par macrogol à forte dose (ou lavements), puis traitement d’entretien par macrogol prolongé plusieurs mois, avec mesures hygiéno-diététiques et rééducation comportementale.",
    ROME, saisie=unique("+Macrogol à forte dose", "Laxatif stimulant prolongé", "Lopéramide", "Régime sans fibres")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("cnst-l-org1", "283-06", "etiologies", "Constipation : causes organiques", "multiple", 3,
    "Constipation de l’adulte : causes secondaires ?",
    ["Inhibiteurs calciques", "Diabète avec neuropathie", "Sclérose en plaques"],
    ["Transit", "Côlon"],
    "Causes",
    "La constipation fonctionnelle est le diagnostic le plus fréquent, posé après élimination d’une cause : médicaments (opioïdes, inhibiteurs calciques, anticholinergiques, fer), métaboliques et endocriniennes (hypothyroïdie, hypercalcémie, diabète avec neuropathie), neurologiques (Parkinson, sclérose en plaques), obstacle (cancer colorectal). Causes congénitales chez l’enfant (Hirschsprung).",
    ROME, saisie=multiple("+Inhibiteurs calciques", "+Diabète avec neuropathie", "+Sclérose en plaques", "Hyperthyroïdie", "Hypocalcémie")))
C(Carte("cnst-l-enf1", "283-03", "etiologies", "Constipation de l’enfant : fonctionnelle ou organique", "match", 3,
    "Indice et origine : appariez.",
    ["Appariement"],
    ["Enfant", "Méconium"],
    "Distinction",
    "Fonctionnelle (la plus fréquente) : rétention volontaire après une défécation douloureuse, ampoule rectale pleine. Maladie de Hirschsprung : absence congénitale de cellules ganglionnaires des plexus du côlon distal, retard d’émission du méconium au-delà de 48 heures, ampoule rectale vide. Autres causes organiques : hypothyroïdie, allergie aux protéines du lait de vache.",
    CDU, saisie=appariement(("Méconium émis après 48 h", "Hirschsprung"), ("Rétention après défécation douloureuse", "Fonctionnelle"), ("Début au sevrage du lait maternel", "Allergie aux protéines du lait"))))
C(Carte("cnst-l-enf2", "283-03", "maladies", "Maladie de Hirschsprung", "truefalse", 3,
    "Maladie de Hirschsprung : vrai ou faux ?",
    ["Évaluer"],
    ["Enfant", "Méconium"],
    "Diagnostic",
    "Maladie de Hirschsprung : absence congénitale de cellules ganglionnaires des plexus nerveux du côlon distal ; retard d’émission du méconium au-delà de 48 heures, ballonnement, ampoule rectale vide au toucher avec débâcle ; diagnostic par biopsie rectale.",
    CDU, saisie=vrai_faux("V Ampoule rectale vide | Ampoule rectale pleine de selles dures", "V Méconium retardé au-delà de 48 h | Méconium émis normalement", "V Absence de cellules ganglionnaires | Excès de cellules ganglionnaires")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("cnst-a-cpl1", "283-08", "maladies", "Encoprésie", "unique", 3,
    "Constipation de l’enfant : fuites de selles liquides, mécanisme ?",
    ["Regorgement sur fécalome"],
    ["Souillures", "Rétention"],
    "Mécanisme",
    "L’encoprésie correspond à des fuites de selles par regorgement autour d’un fécalome, souvent confondue avec une diarrhée.",
    CDU, saisie=unique("+Regorgement sur fécalome", "Gastro-entérite virale", "Intolérance au lactose", "Malabsorption digestive")))
C(Carte("cnst-a-exa1", "283-04", "imagerie", "Explorer une constipation", "match", 4,
    "Examen et indication dans la constipation : appariez.",
    ["Appariement"],
    ["Exploration", "Côlon"],
    "Indications",
    "Coloscopie si signe d’alarme, âge > 50 ans sans dépistage ou antécédent familial de cancer colorectal. Temps de transit aux marqueurs radio-opaques si constipation de transit rebelle. Manométrie anorectale et biopsie rectale si suspicion de Hirschsprung.",
    ROME, saisie=appariement(("Coloscopie", "Signe d’alarme"), ("Marqueurs radio-opaques", "Transit lent suspecté"), ("Biopsie rectale", "Suspicion de Hirschsprung"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("cnst-c-epi1", "283-01", "sante-publique", "Constipation de l’enfant", "truefalse", 2,
    "Constipation de l’enfant : pics de fréquence, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pédiatrie", "Fréquence"],
    "Épidémiologie",
    "Prévalence de 3 à 30 % selon les définitions (environ 15 à 20 %), part importante des consultations de gastro-entérologie pédiatrique, pics de fréquence lors de la diversification alimentaire, de l’apprentissage de la propreté et de l’entrée à l’école.",
    ROME, saisie=vrai_faux("V Pic à l’entrée à l’école | Pic à l’adolescence tardive", "V Pic à la diversification | Pic à la naissance", "V Motif fréquent en gastro-pédiatrie | Motif rare en gastro-pédiatrie")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("cnst-r2-sii1", "283-05", "signes", "Constipation : diagnostic différentiel", "truefalse", 3,
    "Constipation de l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Transit", "Rome IV"],
    "Différentiel",
    "Si la douleur est au premier plan, il s’agit d’un syndrome de l’intestin irritable à prédominance de constipation (critères de Rome IV). Fausse diarrhée du constipé : selles liquides émises en amont d’un fécalome. Signes d’alarme ou antécédent familial de cancer colorectal → coloscopie.",
    CDU, saisie=vrai_faux("V Douleur au premier plan : SII | Douleur au premier plan : constipation simple", "V Fausse diarrhée : fécalome possible | Fausse diarrhée : gastro-entérite", "V ATCD familial de cancer : coloscopie | ATCD familial : pas d’examen")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("cnst-u2-rhd1", "283-07", "prises-en-charge", "Constipation de l’enfant : règles hygiénodiététiques", "multiple", 2,
    "Constipation de l’enfant : règles hygiénodiététiques ?",
    ["Présentation aux toilettes après les repas", "Position avec pieds surélevés", "Apports suffisants en eau et en fibres", "Apprentissage de la propreté sans contrainte", "Suppositoires quotidiens au long cours"],
    ["Selles", "Enfant"],
    "Habitudes",
    "Règles hygiéno-diététiques : présentation régulière aux toilettes en profitant du réflexe gastro-colique (après les repas), position favorisant l’exonération (pieds surélevés sur un marchepied), apports suffisants en eau et en fibres, activité physique, apprentissage de la propreté sans contrainte. Laxatif osmotique (macrogol) en traitement de fond.",
    CDU, saisie=multiple("+Présentation aux toilettes après les repas", "+Position avec pieds surélevés", "+Apports suffisants en eau et en fibres", "+Apprentissage de la propreté sans contrainte", "Suppositoires quotidiens au long cours", "Restriction des boissons")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("cnst-w2-rom1", "283-02", "scores", "Critères de Rome IV de la constipation", "truefalse", 3,
    "Constipation chronique (Rome IV) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Transit"],
    "Critères",
    "Critères de Rome IV : au moins 2 parmi efforts de poussée, selles dures (Bristol 1-2), sensation d’évacuation incomplète, sensation de blocage anorectal, manœuvres digitales, < 3 selles par semaine, dans plus d’un quart des défécations ; critères présents au cours des 3 derniers mois, début ≥ 6 mois. On distingue la constipation de transit et le trouble de l’évacuation rectale (dyschésie).",
    ROME, saisie=vrai_faux("V Moins de 3 selles par semaine | Moins de 3 selles par jour", "V Bristol 1-2 | Bristol 6-7", "V Critères sur les 3 derniers mois | Critères sur les 3 derniers jours")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("cnst-y2-org1", "283-06", "etiologies", "Constipation organique de l’enfant", "multiple", 2,
    "Constipation de l’enfant : causes organiques ou congénitales ?",
    ["Maladie de Hirschsprung", "Hypothyroïdie", "Maladie cœliaque"],
    ["Selles", "Enfant"],
    "Organique",
    "La constipation fonctionnelle est posée après élimination d’une cause : causes congénitales (maladie de Hirschsprung, malformations anorectales), lésion médullaire, hypothyroïdie, hypercalcémie, maladie cœliaque, mucoviscidose, médicaments.",
    ROME, saisie=multiple("+Maladie de Hirschsprung", "+Hypothyroïdie", "+Maladie cœliaque", "Diversification alimentaire", "Allaitement maternel")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("cnst-d3-ala1", "283-05", "signes", "Constipation : signes d’alarme", "multiple", 1,
    "Constipation de l’adulte : signes d’alarme ?",
    ["Rectorragies", "Amaigrissement", "Anémie ferriprive"],
    ["Transit", "Côlon"],
    "Alarme",
    "Constipation : signes d’alarme imposant une coloscopie : apparition récente après 50 ans, rectorragies, anémie ferriprive, amaigrissement, antécédent familial de cancer colorectal, masse abdominale ou rectale, syndrome rectal ; diagnostic différentiel : syndrome de l’intestin irritable à constipation (douleur abdominale au premier plan, soulagée par l’exonération).",
    CDU, saisie=multiple("+Rectorragies", "+Amaigrissement", "+Anémie ferriprive", "Ballonnements post-prandiaux", "Constipation ancienne stable")))
C(Carte("cnst-d3-hd1", "283-07", "prises-en-charge", "Constipation : RHD", "multiple", 1,
    "Constipation : règles hygiéno-diététiques ?",
    ["Fibres alimentaires", "Toilettes après un repas", "Pieds surélevés sur un tabouret"],
    ["Transit", "Alimentation"],
    "Règles",
    "Règles hygiéno-diététiques de la constipation : enrichir l’alimentation en fibres (25 à 30 g/j) progressivement, hydratation suffisante, activité physique, présentation régulière aux toilettes après un repas (réflexe gastrocolique), position adaptée (pieds surélevés), ne pas retenir le besoin ; laxatifs osmotiques ou de lest en première intention si échec.",
    CDU, saisie=multiple("+Fibres alimentaires", "+Toilettes après un repas", "+Pieds surélevés sur un tabouret", "Laxatifs stimulants quotidiens", "Réduction des boissons")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("cnst-e3-lax1", "283-09", "medicaments", "Constipation : laxatifs", "match", 2,
    "Laxatif et mécanisme : appariez.",
    ["Appariement"],
    ["Transit", "Médicament"],
    "Mécanismes",
    "Traitement de la constipation chronique : règles hygiéno-diététiques (fibres, hydratation, activité, présentation aux toilettes), laxatifs osmotiques (macrogol, lactulose : 1re intention), de lest (psyllium, ispaghul), lubrifiants (huile de paraffine), stimulants (bisacodyl : courte durée), par voie rectale (suppositoires, lavements) ; prucalopride en 2e ligne.",
    CDU, saisie=appariement(("Macrogol", "Osmotique"), ("Psyllium", "De lest"), ("Huile de paraffine", "Lubrifiant"), ("Bisacodyl", "Stimulant"))))
C(Carte("cnst-e3-hir1", "283-06", "signes", "Constipation : alerte néonatale", "multiple", 3,
    "Constipation du nouveau-né : signes évocateurs de Hirschsprung ?",
    ["Retard d’émission du méconium", "Distension abdominale", "Débâcle au toucher rectal"],
    ["Nouveau-né", "Transit"],
    "Hirschsprung",
    "Constipation : fonctionnelle dans la grande majorité ; causes organiques ou congénitales à évoquer chez l’enfant : maladie de Hirschsprung (retard d’émission du méconium > 48 h, distension abdominale, débâcle au toucher rectal, ampoule rectale vide), malformation anorectale, hypothyroïdie, mucoviscidose, maladie cœliaque, atteinte médullaire.",
    ROME, saisie=multiple("+Retard d’émission du méconium", "+Distension abdominale", "+Débâcle au toucher rectal", "Ampoule rectale pleine de selles dures", "Méconium émis avant 24 heures")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("cnst-i3-dd1", "283-05", "signes", "Constipation : diagnostic", "truefalse", 2,
    "Constipation chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Selles"],
    "Diagnostic",
    "Constipation : critères de Rome IV, consistance des selles (échelle de Bristol) ; fausse diarrhée : selles liquides émises en amont d’un fécalome ; si douleurs abdominales dominantes : syndrome de l’intestin irritable à prédominance de constipation ; signes d’alarme imposant une coloscopie (début récent après 50 ans, rectorragies, AEG, anémie).",
    ROME, saisie=vrai_faux("V Fausse diarrhée en amont d’un fécalome | Fausse diarrhée par excès de fibres", "V Début récent après 50 ans : coloscopie | Début récent après 50 ans : laxatifs sans examen", "F Douleurs dominantes : constipation simple | Douleurs dominantes : SII à prédominance de constipation")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("cnst-j3-rhd1", "283-07", "prises-en-charge", "Constipation : règles hygiéno-diététiques", "truefalse", 1,
    "Règles hygiéno-diététiques de la constipation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Fibres"],
    "Hygiène",
    "Règles hygiéno-diététiques : enrichissement progressif en fibres, hydratation suffisante, activité physique, présentation régulière aux toilettes en profitant du réflexe gastro-colique, position favorisant l’exonération (pieds surélevés) ; chez l’enfant apprentissage de la propreté sans contrainte ; laxatifs osmotiques ou de lest en première intention si échec.",
    CDU, saisie=vrai_faux("V Profiter du réflexe gastro-colique | Éviter le réflexe gastro-colique", "V Enrichissement progressif en fibres | Enrichissement brutal en fibres", "F Laxatifs stimulants en première intention | Laxatifs osmotiques en première intention")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("cnst-k3-comp1", "283-08", "complications", "Constipation de l’enfant : complications", "multiple", 2,
    "Constipation chronique de l’enfant : complications ?",
    ["Encoprésie par regorgement", "Fissure anale", "Infections urinaires"],
    ["Enfant", "Selles"],
    "Complications",
    "Complications chez l’enfant : encoprésie (fuites de selles par regorgement autour d’un fécalome, souvent confondue avec une diarrhée), fissure anale avec douleurs entretenant la rétention, douleurs abdominales récurrentes, troubles mictionnels et infections urinaires par compression vésicale.",
    CDU, saisie=multiple("+Encoprésie par regorgement", "+Fissure anale", "+Infections urinaires", "Hypertension portale", "Diabète")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("cnst-ov2-fec1", "283-05", "maladies", "Constipation : fausse diarrhée", "unique", 3,
    "Sujet âgé constipé, selles liquides peu abondantes, masse dure au toucher rectal : diagnostic ?",
    ["Fausse diarrhée sur fécalome"],
    ["Rectum", "Transit"],
    "Piège",
    "Chez le sujet âgé constipé, des selles liquides peu abondantes doivent faire évoquer une fausse diarrhée (liquéfaction en amont d’un fécalome) : le toucher rectal fait le diagnostic ; les antidiarrhéiques aggraveraient la situation ; évacuation par lavements puis prévention de la constipation.",
    CDU, saisie=unique("+Fausse diarrhée sur fécalome", "Gastroentérite virale", "Colite à Clostridioides difficile", "Syndrome de l’intestin irritable")))
C(Carte("cnst-n3-enf1", "283-08", "complications", "Constipation de l’enfant : complications", "multiple", 2,
    "Enfant constipé chronique : conséquences possibles ?",
    ["Encoprésie", "Fissure anale", "Infections urinaires", "Retentissement psychologique"],
    ["Enfant", "Selles"],
    "Complications",
    "Complications chez l’enfant : encoprésie (fuites de selles par regorgement autour d’un fécalome, souvent confondue avec une diarrhée), fissure anale avec douleurs entretenant la rétention, douleurs abdominales récurrentes, troubles mictionnels (énurésie, infections urinaires), retentissement psychologique et social.",
    CDU, saisie=multiple("+Encoprésie", "+Fissure anale", "+Infections urinaires", "+Retentissement psychologique", "Occlusion sur volvulus du grêle", "Diabète insipide")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("cnst-o3-bri1", "283-05", "signes", "Échelle de Bristol", "match", 2,
    "Associer chaque type de l’échelle de Bristol à sa signification",
    ["Appariement"],
    ["Échelle", "Consistance"],
    "Bristol",
    "L’échelle de Bristol permet d’évaluer la consistance des selles : types 1-2 (selles dures, en billes ou en saucisse grumeleuse : constipation, transit lent), types 3-4 (normales), types 5-7 (molles à liquides : diarrhée) ; elle sert aux critères de Rome IV de la constipation (depuis ≥ 6 mois) et des sous-types de SII.",
    ROME, saisie=appariement(("Type 1 : billes dures séparées", "Transit lent"), ("Type 4 : saucisse lisse", "Selles normales"), ("Type 7 : entièrement liquide", "Diarrhée"), ("Type 2 : saucisse grumeleuse", "Constipation"))))

# --- couverture 2026-12 (vague 48) ---
C(Carte("cnst-p3-cpl1", "283-08", "complications", "Constipation de l’enfant : complications", "multiple", 2,
    "Constipation chronique de l’enfant : complications urinaires et psychosociales ?",
    ["Troubles mictionnels", "Infections urinaires", "Moqueries et conflits familiaux"],
    ["Enfant", "Transit"],
    "Complications",
    "Complications de la constipation chronique de l’enfant : encoprésie (fuites par regorgement autour d’un fécalome, souvent confondue avec une diarrhée), fissure anale entretenant la rétention, douleurs abdominales récurrentes, troubles mictionnels et infections urinaires, retentissement psychosocial (moqueries, conflits familiaux).",
    CDU, saisie=multiple("+Troubles mictionnels", "+Infections urinaires", "+Moqueries et conflits familiaux", "Retard de croissance constant", "Hypertension artérielle")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-283-01", "283-07", "medicaments", "Constipation", "unique", 7,
    "Constipation : quel laxatif en première intention ?",
    ["Osmotique"],
    ["Macrogol, lactulose", "Avec fibres et eau"],
    "Traitement",
    "Stimulants : usage bref.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Osmotique", "Stimulant", "Lubrifiant au long cours", "Lavement quotidien")))
C(Carte("v70-283-02", "283-07", "medicaments", "Constipation", "unique", 7,
    "Opioïde au long cours : quelle prévention digestive ?",
    ["Laxatif systématique"],
    ["Dès la première prescription", "Pas d’accoutumance"],
    "Traitement",
    "Macrogol ; naloxégol si échec.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Laxatif systématique", "Antiacide", "Probiotique", "Lopéramide")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-283-03", "283-01", "medicaments", "Constipation de l’enfant", "unique", 7,
    "Constipation de l’enfant : combien de temps maintenir le macrogol ?",
    ["Au moins 2 à 3 mois"],
    ["Jusqu’à selles molles régulières", "Baisse lente"],
    "Durée",
    "Présenter aux toilettes après les repas.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Au moins 2 à 3 mois", "3 jours", "24 heures", "Toute la vie")))
C(Carte("v70-283-04", "283-04", "imagerie", "Constipation", "unique", 7,
    "Constipation terminale : quel examen étudie la défécation ?",
    ["Manométrie anorectale"],
    ["Dyssynergie", "Test d’expulsion du ballonnet"],
    "Exploration",
    "Traitement : rééducation.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Manométrie anorectale", "Coloscopie", "Entéro-IRM", "Calprotectine")))
C(Carte("v70-283-05", "283-06", "signes", "Constipation de l’enfant", "unique", 7,
    "Hirschsprung : quel délai d’émission du premier méconium ?",
    ["Plus de 48 heures"],
    ["Ballonnement, vomissements", "Biopsie rectale"],
    "Échéance",
    "Risque d’entérocolite.",
    ("Critères de Rome IV, troubles fonctionnels intestinaux (2016), doi:10.1053/j.gastro.2016.02.031", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Plus de 48 heures", "Moins d’une heure", "Moins de 6 heures", "Juste après la tétée")))
C(Carte("v70-283-06", "283-09", "medicaments", "Constipation", "unique", 7,
    "Constipation sous morphine : quelle prescription d’emblée ?",
    ["Laxatif osmotique systématique"],
    ["Dès le premier jour", "Pas de tolérance à cet effet"],
    "Traitement",
    "Échec : antagoniste périphérique.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Laxatif osmotique systématique", "Fibres seules", "Lavement hebdomadaire", "Aucune avant symptôme")))
C(Carte("v71-283-01", "283-09", "medicaments", "Fécalome de l’enfant", "unique", 7,
    "Fécalome de l’enfant : quelle dose de macrogol par jour ?",
    ["1 à 1,5 g/kg"],
    ["3 à 6 jours", "Désimpaction"],
    "Dose",
    "1 à 1,5 g/kg/j pendant 3 à 6 jours pour évacuer le fécalome, puis entretien autour de 0,4 g/kg/j, adapté aux selles.",
    ("ESPGHAN, 2014", "https://doi.org/10.1097/MPG.0000000000000266"), saisie=unique("+1 à 1,5 g/kg", "0,1 g/kg", "5 à 10 g/kg", "15 mg/kg")))
C(Carte("v71-283-02", "283-06", "imagerie", "Preuve du Hirschsprung", "unique", 6,
    "Maladie de Hirschsprung : quel examen apporte la preuve ?",
    ["Biopsie rectale"],
    ["Cellules ganglionnaires absentes", "Acétylcholinestérase"],
    "Preuve",
    "La biopsie rectale montre l’absence de cellules ganglionnaires. Le lavement opaque et la manométrie orientent.",
    ("Critères de Rome IV, troubles fonctionnels intestinaux (2016), doi:10.1053/j.gastro.2016.02.031", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Biopsie rectale", "Coloscopie totale", "Échographie abdominale", "Scanner injecté")))
C(Carte("v71-283-03", "283-06", "etiologies", "Terrain du Hirschsprung", "unique", 6,
    "Maladie de Hirschsprung : quelle anomalie chromosomique lui est associée ?",
    ["Trisomie 21"],
    ["10 % des cas environ", "Hypotonie"],
    "Terrain",
    "Environ 10 % des enfants atteints ont une trisomie 21 : y penser devant une constipation précoce.",
    ("Critères de Rome IV, troubles fonctionnels intestinaux (2016), doi:10.1053/j.gastro.2016.02.031", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Trisomie 21", "Trisomie 18", "Monosomie X", "Délétion 22q11")))
C(Carte("v71-283-04", "283-04", "imagerie", "Manométrie et Hirschsprung", "unique", 8,
    "Hirschsprung : quel réflexe manque à la manométrie ?",
    ["Réflexe recto-anal inhibiteur"],
    ["Sphincter interne", "Distension rectale"],
    "Physiologie",
    "Normalement, la distension du rectum relâche le sphincter anal interne. Sans cellules ganglionnaires, il ne se relâche pas.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Réflexe recto-anal inhibiteur", "Réflexe bulbocaverneux", "Réflexe crémastérien", "Réflexe gastro-colique")))
C(Carte("v71-283-05", "283-07", "medicaments", "Constipation des opioïdes", "unique", 7,
    "Constipation sous morphine malgré les laxatifs : quelle classe ajouter ?",
    ["Antagoniste opioïde périphérique"],
    ["Naldémédine", "Antalgie préservée"],
    "Classe",
    "Naldémédine, naloxégol ou méthylnaltrexone : ils bloquent les récepteurs µ digestifs sans lever l’antalgie. Contre-indiqués en cas d’occlusion.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Antagoniste opioïde périphérique", "Anticholinergique", "Ralentisseur du transit", "Antagoniste 5-HT3")))
C(Carte("v71-283-06", "283-09", "medicaments", "Huile de paraffine", "unique", 5,
    "Quel laxatif éviter en cas de troubles de la déglutition ?",
    ["Huile de paraffine"],
    ["Fausse route", "Poumon"],
    "Sécurité",
    "Inhalée, elle provoque une pneumopathie lipidique. À éviter aussi au coucher et chez le sujet alité.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Huile de paraffine", "Macrogol", "Lactulose", "Psyllium")))
C(Carte("v71-283-07", "283-09", "complications", "Abus de laxatifs stimulants", "unique", 5,
    "Abus de laxatifs stimulants : quelle anomalie ionique craindre ?",
    ["Hypokaliémie"],
    ["Crampes", "Troubles du rythme"],
    "Biologie",
    "La perte digestive de potassium entraîne crampes et troubles du rythme, surtout avec un digitalique ou un diurétique.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Hypokaliémie", "Hyperkaliémie", "Hypercalcémie", "Hyperphosphatémie")))
C(Carte("v71-283-08", "283-05", "complications", "Fécalome du sujet âgé", "unique", 4,
    "Fécalome du sujet âgé : quelle complication urinaire provoque-t-il ?",
    ["Rétention d’urines"],
    ["Agitation", "Toucher rectal"],
    "Complication",
    "Le fécalome comprime l’urètre et le col vésical. Rechercher un globe devant toute confusion du sujet âgé, et un fécalome devant tout globe.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Rétention d’urines", "Lithiase vésicale", "Protéinurie", "Polyurie osmotique")))
C(Carte("v71-283-09", "283-09", "prises-en-charge", "Dyssynergie périnéale", "unique", 7,
    "Constipation par dyssynergie abdomino-périnéale : quel traitement ?",
    ["Rééducation par biofeedback"],
    ["Difficulté d’exonération", "Kinésithérapie"],
    "Traitement",
    "Le patient contracte le sphincter au lieu de le relâcher : la rééducation périnéale par biofeedback lui réapprend la poussée.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Rééducation par biofeedback", "Colectomie subtotale", "Laxatif stimulant à vie", "Toxine botulique d’emblée")))
C(Carte("v71-283-10", "283-09", "medicaments", "Prucalopride", "unique", 8,
    "Prucalopride dans la constipation : quel mécanisme ?",
    ["Agoniste 5-HT4"],
    ["Prokinétique", "Échec des laxatifs"],
    "Pharmacologie",
    "Prokinétique colique réservé à la constipation chronique résistant à deux laxatifs bien pris.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Agoniste 5-HT4", "Antagoniste 5-HT3", "Antagoniste H2", "Agoniste opioïde µ")))
C(Carte("v71-283-11", "283-05", "signes", "Selles normales", "unique", 3,
    "Échelle de Bristol : quels types correspondent à des selles normales ?",
    ["Types 3 et 4"],
    ["Saucisse lisse", "Consistance"],
    "Échelle",
    "1 et 2 : constipation ; 3 et 4 : normal ; 5 : tendance à la diarrhée ; 6 et 7 : diarrhée.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Types 3 et 4", "Types 1 et 2", "Types 6 et 7", "Types 2 et 6")))
C(Carte("v71-283-12", "283-09", "complications", "Lavement phosphaté", "unique", 8,
    "Lavement au phosphate chez l’enfant ou l’insuffisant rénal : quel trouble grave ?",
    ["Hypocalcémie"],
    ["Hyperphosphatémie", "Tétanie"],
    "Sécurité",
    "Le phosphate absorbé chélate le calcium : hyperphosphatémie, hypocalcémie, tétanie, troubles du rythme. Contre-indiqué chez le petit enfant.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Hypocalcémie", "Hypercalcémie", "Hyponatrémie", "Alcalose métabolique")))
C(Carte("v71-283-13", "283-02", "seuils", "Un semestre de recul", "unique", 2,
    "Constipation fonctionnelle : depuis combien de temps les troubles ont-ils débuté ?",
    ["6 mois"],
    ["Rome IV", "Présents les trois derniers mois"],
    "Ancienneté",
    "Ils doivent être actifs les trois derniers mois.",
    ("Critères de Rome IV, troubles fonctionnels intestinaux (2016), doi:10.1053/j.gastro.2016.02.031", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+6 mois", "1 semaine", "15 jours", "5 ans")))
C(Carte("v71-283-14", "283-06", "seuils", "Une couche trop longtemps sèche", "unique", 1,
    "Aganglionose colique : quel retard du premier transit du nouveau-né ?",
    ["Plus de 48 heures"],
    ["Ballonnement", "Débâcle à la sonde"],
    "Délai",
    "Un nouveau-né normal l’élimine le premier jour.",
    ("Critères de Rome IV, troubles fonctionnels intestinaux (2016), doi:10.1053/j.gastro.2016.02.031", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Plus de 48 heures", "Plus de 6 heures", "Plus de 2 semaines", "Plus de 12 heures")))
C(Carte("v71-283-15", "283-06", "biologie", "Chercher des neurones", "unique", 1,
    "Absence de cellules ganglionnaires dans la paroi du côlon : par quel examen la prouver ?",
    ["Biopsie rectale"],
    ["Cellules ganglionnaires absentes", "Prélèvement à la pince aspirante"],
    "Examen",
    "Une manométrie peut servir au dépistage.",
    ("Critères de Rome IV, troubles fonctionnels intestinaux (2016), doi:10.1053/j.gastro.2016.02.031", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Biopsie rectale", "Coproculture", "Transit du grêle", "Test de la sueur")))
C(Carte("v71-283-16", "283-06", "etiologies", "Un chromosome en plus", "unique", 2,
    "Maladie de Hirschsprung et hypotonie, fentes obliques des paupières : quelle anomalie associée ?",
    ["Trisomie 21"],
    ["Cardiopathie aussi", "Caryotype"],
    "Anomalie",
    "Elle est présente dans environ un cas sur dix.",
    ("Critères de Rome IV, troubles fonctionnels intestinaux (2016), doi:10.1053/j.gastro.2016.02.031", "https://doi.org/10.1053/j.gastro.2016.02.031"), saisie=unique("+Trisomie 21", "Monosomie X", "Délétion 22q11", "Trisomie 18")))
C(Carte("v71-283-17", "283-07", "prises-en-charge", "Écouter son côlon", "unique", 1,
    "Rééduquer ses habitudes : à quel moment de la journée se présenter aux toilettes ?",
    ["Après un repas"],
    ["Réflexe gastrocolique", "Sans se presser"],
    "Moment",
    "Un marchepied sous les pieds facilite l’évacuation.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Après un repas", "Avant de dormir", "En pleine nuit", "Juste avant le sport")))
C(Carte("v71-283-18", "283-07", "medicaments", "Attirer l’eau", "unique", 1,
    "Règles hygiéniques insuffisantes contre la constipation : quel type de laxatif ?",
    ["Osmotique"],
    ["Macrogol ou lactulose", "Usage prolongé possible"],
    "Type",
    "L’effet apparaît en un à deux jours.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Osmotique", "Stimulant", "Lubrifiant", "Lavement")))
C(Carte("v71-283-19", "283-07", "medicaments", "Avec chaque morphinique", "unique", 1,
    "Première ordonnance d’opioïde fort : que joindre pour l’intestin ?",
    ["Laxatif systématique"],
    ["Dès le premier jour", "Pas d’accoutumance à cet effet"],
    "Prévention",
    "Les nausées, elles, s’atténuent en quelques jours.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Laxatif systématique", "Pansement gastrique", "Antidiarrhéique", "Probiotique")))
C(Carte("v71-283-20", "283-07", "medicaments", "Bloquer dehors, pas dedans", "unique", 3,
    "Macrogol à dose forte sans effet sous oxycodone : quelle classe débloque l’intestin ?",
    ["Antagoniste opioïde périphérique"],
    ["Méthylnaltrexone, naloxégol", "Antalgie conservée"],
    "Classe",
    "Une occlusion doit être éliminée avant.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Antagoniste opioïde périphérique", "Agoniste dopaminergique", "Anticholinergique", "Benzodiazépine")))
C(Carte("v71-283-21", "283-07", "seuils", "Un pruneau ne suffit pas", "unique", 1,
    "Constipé chronique : quelle quantité de fibres viser ?",
    ["25 à 30 g par jour"],
    ["Augmentation progressive", "Ballonnements au début"],
    "Apport",
    "Une introduction trop rapide provoque des douleurs.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+25 à 30 g par jour", "2 à 5 g par jour", "80 à 100 g par jour", "200 g par jour")))
C(Carte("v71-283-22", "283-05", "prises-en-charge", "Un transit qui change", "unique", 1,
    "Selles rares depuis deux mois à 58 ans : quel examen ne pas oublier ?",
    ["Coloscopie"],
    ["Cancer du côlon", "Test immunologique insuffisant ici"],
    "Examen",
    "Un symptôme n’est pas un dépistage : le test fécal ne suffit pas.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Coloscopie", "Échographie pelvienne", "Entéroscanner", "Fibroscopie gastrique")))
C(Carte("v71-283-23", "283-05", "maladies", "La douleur avant tout", "unique", 2,
    "Ventre douloureux chaque semaine, selles dures, mieux après : quel diagnostic ?",
    ["SII à constipation"],
    ["Critères de Rome IV", "Ballonnement"],
    "Diagnostic",
    "Dans la constipation fonctionnelle, la douleur n’est pas au premier plan.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+SII à constipation", "Occlusion chronique", "Maladie de Hirschsprung", "Diverticulite")))
C(Carte("v71-283-24", "283-05", "complications", "Deux bouchons à la fois", "unique", 2,
    "Résident alité, rectum plein : quelle conséquence sur la vessie ?",
    ["Rétention d’urines"],
    ["Globe", "Agitation"],
    "Conséquence",
    "Vider le rectum fait parfois repartir les urines sans sonde.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Rétention d’urines", "Polyurie osmotique", "Cystite hémorragique", "Reflux urétéral")))
C(Carte("v71-283-25", "283-05", "scores", "Des selles en images", "unique", 1,
    "Bristol : où se situent les selles idéales ?",
    ["Types 3 et 4"],
    ["Saucisse lisse ou craquelée", "Échelle en sept images"],
    "Types",
    "Les deux premiers types signent un transit lent.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Types 3 et 4", "Types 1 et 2", "Types 5 et 6", "Types 6 et 7")))
C(Carte("v71-283-26", "283-09", "medicaments", "Vider avant d’entretenir", "unique", 2,
    "Encoprésie par rétention à 5 ans : que donner pour vider le rectum ?",
    ["Macrogol à forte dose"],
    ["Voie orale", "Quelques jours"],
    "Traitement",
    "Un traitement d’entretien de plusieurs mois suit.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Macrogol à forte dose", "Lopéramide au coucher", "Bisacodyl au long cours", "Sorbitol en goutte")))
C(Carte("v71-283-27", "283-09", "medicaments", "Compter en grammes par kilo", "unique", 3,
    "Désimpaction par PEG à 5 ans : quelle posologie quotidienne ?",
    ["1 à 1,5 g/kg"],
    ["Trois à six jours", "Puis dose d’entretien"],
    "Posologie",
    "L’entretien se fait autour de 0,4 g/kg.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+1 à 1,5 g/kg", "0,05 g/kg", "5 g/kg", "10 g/kg")))
C(Carte("v71-283-28", "283-09", "biologie", "Côlon brun, muscles faibles", "unique", 2,
    "Prise cachée de séné depuis des années : quel trouble ionique attendre ?",
    ["Hypokaliémie"],
    ["Mélanose colique", "Pertes digestives"],
    "Trouble",
    "Une fuite digestive entretient crampes et constipation.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Hypokaliémie", "Hypercalcémie", "Hyperphosphatémie", "Hypermagnésémie")))
C(Carte("v71-283-29", "283-09", "prises-en-charge", "Réapprendre à relâcher", "unique", 2,
    "Sphincter qui se contracte à la poussée : quelle prise en charge ?",
    ["Rééducation par biofeedback"],
    ["Anisme", "Sonde de pression"],
    "Prise en charge",
    "Le test d’expulsion du ballonnet dépiste ce trouble.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Rééducation par biofeedback", "Toxine botulique gastrique", "Colectomie totale", "Régime sans fibres")))
C(Carte("v71-283-30", "283-09", "mecanismes", "Réveiller le côlon", "unique", 3,
    "Constipation rebelle de la femme : comment agit la prucalopride ?",
    ["Agoniste 5-HT4"],
    ["Entérocinétique", "Après échec des laxatifs"],
    "Action",
    "Elle stimule les contractions propagées du côlon.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Agoniste 5-HT4", "Antagoniste 5-HT3", "Agoniste opioïde", "Inhibiteur de pompe")))
C(Carte("v71-283-31", "283-09", "complications", "Un lavement dangereux", "unique", 3,
    "Lavement phosphaté chez un nourrisson : quel trouble du sang redouter ?",
    ["Hypocalcémie"],
    ["Hyperphosphatémie", "Tétanie"],
    "Trouble",
    "Ce lavement est à éviter chez l’insuffisant rénal.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Hypocalcémie", "Hypercalcémie", "Hypouricémie", "Hypoglycémie")))
C(Carte("v71-283-32", "283-04", "biologie", "Un sphincter qui ne cède pas", "unique", 8,
    "Manométrie d’un nourrisson constipé : quelle réponse absente signe un Hirschsprung ?",
    ["Réflexe recto-anal inhibiteur"],
    ["Ballonnet rectal", "Biopsie ensuite"],
    "Réponse",
    "Sa présence élimine pratiquement la maladie.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 283 Constipation", "https://www.snfge.org"), saisie=unique("+Réflexe recto-anal inhibiteur", "Réflexe gastrocolique", "Réflexe crémastérien", "Réflexe de succion")))
