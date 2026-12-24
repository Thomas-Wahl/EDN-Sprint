"""Item 73 · Différents types de techniques psychothérapeutiques."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

AESP = ("AESP · Référentiel de psychiatrie, item 73 Techniques psychothérapeutiques", "https://www.asso-aesp.fr")
LEGI = ("Code de la santé publique, article 52 de la loi n° 2004-806 et décret n° 2010-534 (titre de psychothérapeute)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[73], theme={73: "psy"}, icone={73: "speech"}, etiquette={73: "Psychothérapies"})
C = LOT.cartes.append

C(Carte("pthe-definition", "73-01", "prises-en-charge", "Définition de la psychothérapie", "single", 2,
    "Définition d’une psychothérapie ?",
    ["Traitement par moyens psychologiques, cadre défini"],
    ["Relation thérapeutique", "Méthode validée"],
    "Parole",
    "Psychothérapie : traitement des troubles psychiques ou somatiques par des moyens psychologiques, reposant sur une relation entre un patient et un thérapeute formé, dans un cadre défini (objectifs, durée, fréquence, lieu, rémunération), selon une méthode théorisée et, idéalement, évaluée. Elle vise un changement (symptômes, comportement, fonctionnement psychique).",
    AESP, saisie=unique("+Soin par moyens psychologiques", "Conversation réconfortante", "Conseil de vie d’un proche", "Traitement par psychotropes")))
C(Carte("pthe-limites", "73-02", "prises-en-charge", "Ce qui est ou n’est pas une psychothérapie", "sort", 3,
    "Classez : psychothérapie ou approche qui n’en est pas une ?",
    ["Psychothérapie : TCC"],
    ["Coaching", "Psychanalyse"],
    "Cadre thérapeutique",
    "Psychothérapies : TCC, psychothérapies psychodynamiques et psychanalyse, thérapies systémiques et familiales, psychothérapie de soutien, thérapie interpersonnelle, EMDR. S’en rapprochent sans en être au sens strict : psychoéducation, éducation thérapeutique, entretien motivationnel, relaxation, groupes de parole, remédiation cognitive (technique de soin). N’en sont pas : coaching, développement personnel, conseils amicaux, pratiques sans cadre ni formation (risque de dérives sectaires, signalables à la Miviludes).",
    AESP, saisie=tri("Psychothérapie", "N’en est pas une", a=["TCC", "Psychanalyse", "Thérapie systémique familiale"], b=["Coaching", "Développement personnel", "Conseils amicaux"])))
C(Carte("pthe-reglementation", "73-03", "sante-publique", "Titre de psychothérapeute", "multi", 3,
    "Aspects réglementaires du titre de psychothérapeute ?",
    ["Titre protégé depuis 2010"],
    ["Inscription ARS", "Médecins, psychologues"],
    "Loi de 2004",
    "Le titre de psychothérapeute est protégé (loi de 2004, décret de 2010) : inscription sur un registre auprès de l’ARS, réservée aux titulaires d’un doctorat en médecine ou d’un master de psychologie ou de psychanalyse ayant suivi une formation en psychopathologie clinique (400 heures) et un stage. Les psychiatres sont psychothérapeutes de droit. Remboursement : consultations de psychiatre ; séances de psychologue conventionné dans le dispositif « Mon soutien psy » (12 séances par an, sur adressage médical ou en accès direct depuis 2024).",
    LEGI, saisie=multiple("+Titre protégé par la loi", "+Registre tenu par l’ARS", "+Formation en psychopathologie exigée", "Titre libre sans formation", "Remboursement impossible des psychologues")))
C(Carte("pthe-courants", "73-04", "prises-en-charge", "Courants psychothérapeutiques", "match", 2,
    "Associez chaque courant à son principe.",
    ["Systémique → famille comme système"],
    ["Psychodynamique", "Cognitivo-comportemental"],
    "Grands courants",
    "Courants : psychodynamique et psychanalytique (conflits inconscients, transfert, interprétation, prise de conscience) ; cognitivo-comportemental (apprentissage, modification des pensées automatiques et comportements, exercices, ici et maintenant, protocoles brefs évalués) ; systémique (symptôme compris dans le système familial ou relationnel, thérapies familiales) ; humaniste (centrée sur la personne, Rogers). S’y ajoutent l’EMDR (trauma), la thérapie interpersonnelle et les thérapies de 3e vague (pleine conscience, ACT).",
    AESP, saisie=appariement(("Psychodynamique", "Conflits inconscients, transfert"), ("Cognitivo-comportemental", "Pensées automatiques et apprentissage"), ("Systémique", "Famille comme système"), ("Humaniste", "Centrée sur la personne"))))
C(Carte("pthe-communs", "73-05", "prises-en-charge", "Facteurs communs aux psychothérapies", "multi", 3,
    "Principes communs à toutes les psychothérapies ?",
    ["Alliance thérapeutique"],
    ["Cadre", "Attitude"],
    "Facteurs communs",
    "Principes communs : alliance thérapeutique (premier facteur d’efficacité, quelle que soit la technique), cadre explicite (contrat, fréquence, durée, confidentialité), écoute empathique et non jugeante, explication du trouble et du traitement, espoir de changement, engagement actif du patient, réévaluation régulière des objectifs. L’indication tient compte du trouble, des preuves disponibles, de la préférence du patient et de l’accessibilité.",
    AESP, saisie=multiple("+Alliance thérapeutique", "+Cadre explicite", "+Empathie et non-jugement", "Absence de cadre", "Directivité et jugement moral")))
C(Carte("pthe-soutien", "73-06", "prises-en-charge", "Psychothérapie de soutien", "single", 2,
    "Psychothérapie la plus pratiquée par tout médecin ?",
    ["Psychothérapie de soutien"],
    ["Écoute", "Réassurance"],
    "Non spécialisée",
    "La psychothérapie de soutien, pratiquée par tout médecin (généraliste, somaticien, psychiatre), vise à soulager la souffrance, renforcer les défenses et l’estime de soi, aider à faire face à une situation de crise ou à une maladie : écoute empathique, réassurance, conseils, information, valorisation des ressources, sans visée de restructuration profonde. Elle accompagne souvent un traitement médicamenteux.",
    AESP, saisie=unique("+Thérapie de soutien", "Psychanalyse", "EMDR", "Thérapie familiale")))
C(Carte("pthe-tcc", "73-07", "prises-en-charge", "Thérapies cognitivo-comportementales", "multi", 2,
    "Caractéristiques des TCC ?",
    ["Brèves, structurées, évaluées"],
    ["Comportement", "Pensées automatiques"],
    "Ici et maintenant",
    "TCC : thérapies brèves (10 à 25 séances), structurées, centrées sur le problème actuel, avec objectifs définis et évaluation par échelles ; analyse fonctionnelle, psychoéducation, techniques comportementales (exposition graduée avec prévention de la réponse dans les phobies et le TOC, activation comportementale dans la dépression, affirmation de soi) et cognitives (identification et restructuration des pensées automatiques et des schémas dysfonctionnels) ; tâches entre les séances. Efficacité démontrée dans les troubles anxieux, la dépression, le TOC, l’insomnie, les troubles du comportement alimentaire.",
    AESP, saisie=multiple("+Brèves et structurées", "+Exposition graduée", "+Restructuration cognitive", "Interprétation du transfert", "Durée de plusieurs années")))
C(Carte("pthe-remediation", "73-08", "prises-en-charge", "Remédiation cognitive", "single", 3,
    "Objectif de la remédiation cognitive dans la schizophrénie ?",
    ["Améliorer les fonctions cognitives altérées"],
    ["Mémoire, attention", "Réhabilitation psychosociale"],
    "Entraînement",
    "La remédiation cognitive vise à améliorer les fonctions cognitives altérées (attention, mémoire de travail, fonctions exécutives, cognition sociale) par des exercices structurés et répétés, pour un meilleur fonctionnement quotidien et une meilleure insertion sociale et professionnelle. Elle s’intègre à la réhabilitation psychosociale (schizophrénie, troubles bipolaires) avec la psychoéducation et l’entraînement aux habiletés sociales.",
    AESP, saisie=unique("+Améliorer mémoire et attention", "Interpréter les rêves", "Supprimer les hallucinations", "Remplacer les antipsychotiques")))
C(Carte("pthe-indications", "73-09", "prises-en-charge", "Indications des psychothérapies", "match", 3,
    "Associez chaque trouble à la psychothérapie de référence.",
    ["TSPT → TCC centrée trauma ou EMDR"],
    ["TOC", "Trouble borderline"],
    "Indications validées",
    "Indications de référence : TOC et phobies : TCC avec exposition et prévention de la réponse ; état de stress post-traumatique : TCC centrée sur le trauma ou EMDR ; dépression légère à modérée : TCC, thérapie interpersonnelle ; insomnie chronique : TCC de l’insomnie en première ligne ; personnalité borderline : thérapie comportementale dialectique ; anorexie de l’adolescent : thérapie familiale ; schizophrénie : psychoéducation, remédiation cognitive, TCC des symptômes résistants.",
    AESP, saisie=appariement(("TOC", "Exposition avec prévention de la réponse"), ("TSPT", "EMDR ou TCC centrée trauma"), ("Personnalité borderline", "Thérapie comportementale dialectique"), ("Insomnie chronique", "TCC de l’insomnie"), ("Anorexie de l’adolescente", "Thérapie familiale"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pthe-definition": "edn-073-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 20) ---
C(Carte("pthe-l-def1", "073-01", "prises-en-charge", "Définition de la psychothérapie", "multiple", 3,
    "Psychothérapie : ce qui la définit ?",
    ["Relation patient-thérapeute", "Méthode théorisée", "Thérapeute formé"],
    ["Psychisme", "Changement"],
    "Définition",
    "La psychothérapie est un traitement des troubles psychiques reposant sur une relation entre un patient et un thérapeute formé, selon une méthode théorisée et évaluable ; elle vise un changement (symptômes, comportement, fonctionnement psychique). Le titre de psychothérapeute est réglementé.",
    AESP, saisie=multiple("+Relation patient-thérapeute", "+Méthode théorisée", "+Thérapeute formé", "Prescription médicamenteuse associée", "Conseils de bon sens d’un proche")))
C(Carte("pthe-l-def2", "073-01", "prises-en-charge", "Titre de psychothérapeute", "truefalse", 3,
    "Psychothérapie : vrai ou faux ?",
    ["Évaluer"],
    ["Psychisme", "Changement"],
    "Cadre",
    "La psychothérapie vise un changement du fonctionnement psychique par une méthode théorisée ; elle est un traitement à part entière des troubles psychiques. L’usage du titre de psychothérapeute est réglementé (inscription sur un registre, formation en psychopathologie).",
    LEGI, saisie=vrai_faux("V Titre réglementé | Titre libre d’usage", "V Traitement à part entière | Simple soutien sans effet thérapeutique", "V Méthode théorisée | Pratique sans référence théorique")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pthe-a-tcc1", "073-07", "prises-en-charge", "TCC : principes", "truefalse", 2,
    "Thérapies cognitivo-comportementales : vrai ou faux ?",
    ["Évaluer"],
    ["Séances", "Problème"],
    "TCC",
    "Les TCC sont brèves (10 à 25 séances), centrées sur le problème actuel, avec des techniques structurées : exposition graduée avec prévention de la réponse (phobies, TOC), restructuration des pensées automatiques, activation comportementale dans la dépression. Efficacité démontrée dans les troubles anxieux et dépressifs.",
    AESP, saisie=vrai_faux("V Centrées sur le problème actuel | Centrées sur l’enfance", "V 10 à 25 séances | Plusieurs années", "V Efficacité dans les troubles anxieux | Inefficaces dans les troubles anxieux")))
C(Carte("pthe-a-tcc2", "073-07", "prises-en-charge", "Techniques de TCC", "match", 3,
    "Indication et technique de TCC : appariez.",
    ["Appariement"],
    ["Comportement", "Cognition"],
    "Techniques",
    "Phobie : exposition graduée. TOC : exposition avec prévention de la réponse. Dépression : activation comportementale et restructuration des pensées automatiques.",
    AESP, saisie=appariement(("Phobie spécifique", "Exposition graduée"), ("TOC", "Prévention de la réponse"), ("Dépression", "Activation comportementale"))))
C(Carte("pthe-a-tcc3", "073-07", "prises-en-charge", "Restructuration cognitive", "unique", 3,
    "TCC : technique ciblant les pensées automatiques ?",
    ["Restructuration cognitive"],
    ["Pensées", "Croyances"],
    "Techniques",
    "La restructuration cognitive identifie et remet en question les pensées automatiques négatives et les croyances dysfonctionnelles.",
    AESP, saisie=unique("+Restructuration cognitive", "Association libre", "Hypnose", "Analyse des rêves")))
C(Carte("pthe-a-rem1", "073-08", "prises-en-charge", "Remédiation cognitive", "truefalse", 3,
    "Remédiation cognitive : vrai ou faux ?",
    ["Évaluer"],
    ["Schizophrénie", "Exercices"],
    "Remédiation",
    "La remédiation cognitive entraîne les fonctions altérées (attention, mémoire de travail, fonctions exécutives, cognition sociale) par des exercices structurés, pour un meilleur fonctionnement quotidien et une meilleure insertion sociale. Elle s’intègre à la réhabilitation psychosociale, avec l’entraînement aux habiletés sociales.",
    AESP, saisie=vrai_faux("V Exercices structurés | Exercices libres sans cadre", "V Vise l’insertion sociale | Vise la disparition du délire", "V Partie de la réhabilitation psychosociale | Alternative aux antipsychotiques")))
C(Carte("pthe-a-rem2", "073-08", "prises-en-charge", "Cibles de la remédiation", "multiple", 3,
    "Remédiation cognitive : fonctions ciblées ?",
    ["Mémoire de travail", "Attention", "Fonctions exécutives"],
    ["Schizophrénie", "Réhabilitation"],
    "Cibles",
    "Elle cible les fonctions neurocognitives (attention, mémoire de travail, fonctions exécutives) et la cognition sociale.",
    AESP, saisie=multiple("+Mémoire de travail", "+Attention", "+Fonctions exécutives", "Hallucinations", "Humeur dépressive")))
C(Carte("pthe-a-sou1", "073-06", "prises-en-charge", "Psychothérapie de soutien", "truefalse", 2,
    "Psychothérapie de soutien : vrai ou faux ?",
    ["Évaluer"],
    ["Crise", "Médecin"],
    "Soutien",
    "La psychothérapie de soutien vise à soulager la souffrance et aider à faire face à une situation de crise en renforçant les défenses, sans visée de restructuration profonde. Elle peut être pratiquée par tout médecin et accompagne souvent un traitement médicamenteux.",
    AESP, saisie=vrai_faux("V Sans restructuration profonde | Avec restructuration de la personnalité", "V Pratiquée par tout médecin | Réservée aux psychanalystes", "V Renforce les défenses | Démonte les défenses")))
C(Carte("pthe-a-sou2", "073-06", "prises-en-charge", "Soutien : objectif", "unique", 2,
    "Psychothérapie de soutien : objectif ?",
    ["Soulager la souffrance"],
    ["Crise", "Défenses"],
    "Soutien",
    "Elle vise à soulager la souffrance et à aider à traverser une situation de crise, en renforçant les défenses.",
    AESP, saisie=unique("+Soulager la souffrance", "Restructurer la personnalité", "Interpréter l’inconscient", "Exposer aux situations redoutées")))
C(Carte("pthe-a-def1", "073-02", "prises-en-charge", "Psychothérapie ou non", "match", 3,
    "Pratique et statut : appariez.",
    ["Appariement"],
    ["Cadre", "Formation"],
    "Statut",
    "Psychothérapie : TCC, thérapie psychodynamique, systémique. S’en rapprochent sans en être au sens strict : entretien motivationnel, groupes de parole, remédiation cognitive. N’en sont pas : pratiques sans cadre ni formation, avec risque de dérives sectaires.",
    AESP, saisie=appariement(("TCC", "Psychothérapie"), ("Groupe de parole", "S’en rapproche"), ("Pratique sans cadre", "N’en est pas"))))
C(Carte("pthe-a-def2", "073-02", "prises-en-charge", "Dérives", "unique", 3,
    "Pratique « thérapeutique » sans cadre ni formation : risque principal ?",
    ["Dérive sectaire"],
    ["Miviludes", "Emprise"],
    "Limites",
    "Les pratiques sans cadre ni formation reconnue ne sont pas des psychothérapies et exposent à des dérives sectaires (emprise, rupture de soins).",
    AESP, saisie=unique("+Dérive sectaire", "Syndrome sérotoninergique", "Dépendance aux benzodiazépines", "Risque d’hyperthyroïdie")))
C(Carte("pthe-a-cou1", "073-04", "prises-en-charge", "Courants psychothérapeutiques", "match", 3,
    "Courant et principe : appariez.",
    ["Appariement"],
    ["Psychothérapie", "École"],
    "Courants",
    "Psychodynamique : prise de conscience des conflits inconscients. TCC : protocoles brefs évalués. Systémique (thérapies familiales) : symptôme compris dans le système familial. S’y ajoutent l’EMDR et la thérapie interpersonnelle.",
    AESP, saisie=appariement(("Psychodynamique", "Prise de conscience"), ("TCC", "Protocoles brefs évalués"), ("Systémique", "Symptôme dans la famille"))))
C(Carte("pthe-a-cou2", "073-04", "prises-en-charge", "Autres psychothérapies", "multiple", 3,
    "Psychothérapies structurées reconnues ?",
    ["EMDR", "Thérapie interpersonnelle", "Thérapie familiale"],
    ["Courants", "Évaluées"],
    "Courants",
    "Outre les approches psychodynamiques et cognitivo-comportementales, l’EMDR (TSPT), la thérapie interpersonnelle (dépression) et les thérapies familiales systémiques sont reconnues.",
    AESP, saisie=multiple("+EMDR", "+Thérapie interpersonnelle", "+Thérapie familiale", "Lithothérapie", "Naturopathie")))
C(Carte("pthe-a-com1", "073-05", "prises-en-charge", "Principes communs", "multiple", 3,
    "Psychothérapies : facteurs communs d’efficacité ?",
    ["Alliance thérapeutique", "Espoir de changement", "Objectifs réévalués"],
    ["Technique", "Relation"],
    "Principes",
    "Principes communs : cadre défini, alliance thérapeutique (premier facteur d’efficacité quelle que soit la technique), espoir de changement, réévaluation régulière des objectifs. L’indication tient compte du trouble, de la demande et des préférences du patient.",
    AESP, saisie=multiple("+Alliance thérapeutique", "+Espoir de changement", "+Objectifs réévalués", "Durée de plusieurs années", "Prescription médicamenteuse associée")))
C(Carte("pthe-a-com2", "073-05", "prises-en-charge", "Premier facteur d’efficacité", "unique", 2,
    "Psychothérapie : premier facteur d’efficacité ?",
    ["Alliance thérapeutique"],
    ["Relation", "Technique"],
    "Principes",
    "Quelle que soit la technique, l’alliance thérapeutique est le premier facteur d’efficacité d’une psychothérapie.",
    AESP, saisie=unique("+Alliance thérapeutique", "Durée des séances", "Prix des séances", "Ancienneté du thérapeute")))
C(Carte("pthe-a-reg1", "073-03", "sante-publique", "Titre de psychothérapeute", "truefalse", 3,
    "Psychothérapie : aspects réglementaires, vrai ou faux ?",
    ["Évaluer"],
    ["Titre", "ARS"],
    "Réglementation",
    "Le titre de psychothérapeute impose une inscription sur un registre auprès de l’ARS ; les psychiatres sont psychothérapeutes de droit ; médecins, psychologues et psychanalystes peuvent y accéder après une formation en psychopathologie clinique. Le dispositif « Mon soutien psy » rembourse des séances de psychologue conventionné, en accès direct depuis 2024.",
    LEGI, saisie=vrai_faux("V Registre auprès de l’ARS | Titre libre d’usage", "V Psychiatres psychothérapeutes de droit | Psychiatres exclus du titre", "V Mon soutien psy en accès direct | Mon soutien psy sur avis du psychiatre")))
C(Carte("pthe-a-reg2", "073-03", "sante-publique", "Psychiatre et psychothérapeute", "unique", 3,
    "Psychothérapeute de droit sans formation complémentaire ?",
    ["Psychiatre"],
    ["Titre", "Registre"],
    "Réglementation",
    "Les psychiatres sont psychothérapeutes de droit ; les autres médecins, psychologues et psychanalystes doivent justifier d’une formation en psychopathologie clinique pour l’inscription au registre.",
    LEGI, saisie=unique("+Psychiatre", "Psychologue", "Psychanalyste", "Infirmier en psychiatrie")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("pthe-c-ind1", "073-09", "prises-en-charge", "Indications des psychothérapies", "match", 3,
    "Trouble et psychothérapie de référence : appariez.",
    ["Appariement"],
    ["TCC", "Indications"],
    "Indications",
    "Insomnie chronique : TCC de l’insomnie en première ligne. État de stress post-traumatique : TCC centrée sur le trauma ou EMDR. Dépression légère à modérée : psychothérapie seule possible. Schizophrénie : remédiation cognitive et TCC des symptômes résistants.",
    AESP, saisie=appariement(("Insomnie chronique", "TCC de l’insomnie"), ("Stress post-traumatique", "EMDR"), ("Schizophrénie", "Remédiation cognitive"))))
C(Carte("pthe-c-ind2", "073-09", "prises-en-charge", "Insomnie chronique", "unique", 3,
    "Insomnie chronique de l’adulte : traitement de première ligne ?",
    ["Thérapie cognitivo-comportementale"],
    ["Sommeil", "Psychothérapie"],
    "Recommandation",
    "La TCC de l’insomnie est le traitement de première ligne de l’insomnie chronique, avant les hypnotiques.",
    AESP, saisie=unique("+Thérapie cognitivo-comportementale", "Benzodiazépine au long cours", "Antipsychotique sédatif", "Psychanalyse")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pthe-e3-sout1", "073-06", "prises-en-charge", "Psychothérapie de soutien", "multiple", 2,
    "Psychothérapie de soutien : techniques ?",
    ["Écoute empathique", "Réassurance", "Valorisation"],
    ["Psychothérapie", "Relation"],
    "Techniques",
    "Psychothérapie de soutien : pratiquée par tout médecin, fondée sur l’alliance thérapeutique ; objectif : soulager la souffrance et renforcer les capacités d’adaptation ; techniques : écoute empathique, réassurance, valorisation, conseils, information, aide à la résolution de problèmes ; pas de recherche d’un changement profond de la personnalité.",
    AESP, saisie=multiple("+Écoute empathique", "+Réassurance", "+Valorisation", "Interprétation du transfert", "Hypnose profonde")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-073-01", "073-07", "medicaments", "Psychothérapies", "unique", 7,
    "TCC de la dépression : quelle technique remet en mouvement ?",
    ["Activation comportementale"],
    ["Agenda d’activités plaisantes", "Tâches entre les séances"],
    "Traitement",
    "Plus restructuration cognitive.",
    ("AESP · Référentiel de psychiatrie, item 73 Techniques psychothérapeutiques", "https://www.asso-aesp.fr"), saisie=unique("+Activation comportementale", "Immersion", "Libre association", "Suggestion")))
C(Carte("v71-073-01", "073-07", "mecanismes", "TCC des phobies", "unique", 5,
    "Phobie traitée par exposition : quel phénomène fait baisser l’angoisse ?",
    ["Habituation"],
    ["Répétition", "Durée suffisante"],
    "Phénomène",
    "Rester assez longtemps dans la situation redoutée, sans l’éviter, fait décroître l’angoisse à chaque séance.",
    ("AESP · Référentiel de psychiatrie, item 73 Techniques psychothérapeutiques", "https://www.asso-aesp.fr"), saisie=unique("+Habituation", "Refoulement", "Transfert", "Suggestion")))
C(Carte("v71-073-02", "073-04", "prises-en-charge", "Hypnose et EMDR", "unique", 6,
    "EMDR : que fait le patient pendant qu’il évoque le souvenir traumatique ?",
    ["Des mouvements oculaires"],
    ["Stimulation bilatérale alternée", "Protocole structuré"],
    "Technique",
    "La stimulation bilatérale alternée, visuelle ou tactile, accompagne le rappel du souvenir. Indication reconnue : stress post-traumatique.",
    ("AESP · Référentiel de psychiatrie, item 73 Techniques psychothérapeutiques", "https://www.asso-aesp.fr"), saisie=unique("+Des mouvements oculaires", "De l’écriture libre", "Une relaxation musculaire", "Un jeu de rôle")))
C(Carte("v71-073-03", "073-07", "maladies", "Troisième vague", "unique", 7,
    "Prévenir les rechutes dépressives : quelle thérapie associe méditation et TCC ?",
    ["Pleine conscience (MBCT)"],
    ["Groupe de huit semaines", "Patient en rémission"],
    "Thérapie",
    "La MBCT réduit les rechutes chez les patients ayant eu au moins trois épisodes dépressifs.",
    ("AESP · Référentiel de psychiatrie, item 73 Techniques psychothérapeutiques", "https://www.asso-aesp.fr"), saisie=unique("+Pleine conscience (MBCT)", "Psychanalyse", "Thérapie systémique", "Psychodrame")))
C(Carte("v71-073-04", "073-08", "medicaments", "Réentraîner le cerveau", "unique", 1,
    "Schizophrène stabilisé, mémoire et attention en berne : que vise l’entraînement sur ordinateur ?",
    ["Améliorer les fonctions cognitives"],
    ["Attention, mémoire, planification", "Réinsertion facilitée"],
    "Objectif",
    "La réinsertion en est facilitée.",
    ("AESP · Référentiel de psychiatrie, item 73 Techniques psychothérapeutiques", "https://www.asso-aesp.fr"), saisie=unique("+Améliorer les fonctions cognitives", "Supprimer les hallucinations", "Remplacer l’antipsychotique", "Réduire le poids")))
