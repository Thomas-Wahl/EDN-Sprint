"""Item 121 · Le handicap psychique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

AESP = ("AESP · Référentiel de psychiatrie, item 121 Handicap psychique", "https://www.asso-aesp.fr")
LOI = ("Loi n° 2005-102 du 11 février 2005 ; Code civil art. 425 et suivants (protection juridique des majeurs)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[121], theme={121: "psy"}, icone={121: "mind"}, etiquette={121: "Handicap psychique"})
C = LOT.cartes.append

C(Carte("hpsy-definition", "121-01", "sante-publique", "Handicap psychique et intellectuel", "sort", 2,
    "Classez chaque caractéristique : handicap psychique ou intellectuel ?",
    ["Psychique : capacités intellectuelles préservées"],
    ["Fluctuant", "Dès l’enfance"],
    "Origine et évolution",
    "Handicap psychique (reconnu par la loi de 2005) : conséquence d’une maladie psychiatrique sévère et durable (schizophrénie, trouble bipolaire, TOC sévère), apparaissant souvent à l’adolescence ou à l’âge adulte, avec capacités intellectuelles préservées mais difficultés à les mobiliser (troubles cognitifs, motivation, cognition sociale), évolution fluctuante, soins nécessaires. Handicap intellectuel (mental) : déficience des capacités intellectuelles présente dès l’enfance (trouble du développement intellectuel), stable, sans soins psychiatriques obligatoires.",
    AESP, saisie=tri("Psychique", "Intellectuel", a=["Capacités intellectuelles préservées", "Évolution fluctuante", "Secondaire à une maladie psychiatrique"], b=["Présent dès l’enfance", "Déficience intellectuelle stable", "QI inférieur à 70"])))
C(Carte("hpsy-pec", "121-02", "prises-en-charge", "Principes de prise en charge du handicap psychique", "multi", 2,
    "Principes de prise en charge du handicap psychique ?",
    ["Soins et accompagnement associés"],
    ["Compensation", "Coordination"],
    "Global et coordonné",
    "Prise en charge : articulation des soins (psychiatrie de secteur, traitement de la maladie et des comorbidités somatiques) et de l’accompagnement médico-social (SAVS, SAMSAH, foyers, ESAT) via la MDPH (AAH, PCH, RQTH, orientation), logement (dispositifs « Un chez-soi d’abord »), emploi accompagné, soutien des aidants, coordination par un case manager ; visée de rétablissement (autonomie, inclusion, projet de vie de la personne).",
    AESP, saisie=multiple("+Soins et accompagnement associés", "+Droits ouverts par la MDPH", "+Visée de rétablissement", "Hospitalisation au long cours", "Prise en charge médicamenteuse isolée")))
C(Carte("hpsy-psychotherapie", "121-03", "prises-en-charge", "Psychothérapies dans le handicap psychique", "multi", 3,
    "Psychothérapies utiles dans le handicap psychique ?",
    ["Psychoéducation"],
    ["TCC", "Compétences du quotidien"],
    "Approches validées",
    "Approches psychothérapeutiques : psychoéducation du patient et des familles (connaissance de la maladie, des traitements, des signes de rechute ; programme Profamille), TCC (symptômes résistants, gestion du stress), entraînement aux habiletés sociales, remédiation cognitive, éducation thérapeutique, psychothérapie de soutien, interventions familiales (réduction des émotions exprimées, moins de rechutes).",
    AESP, saisie=multiple("+Psychoéducation", "+Entraînement aux habiletés sociales", "+Interventions familiales", "Isolement social thérapeutique", "Abandon des soins")))
C(Carte("hpsy-rehabilitation", "121-04", "prises-en-charge", "Réhabilitation psychosociale", "single", 2,
    "Objectif principal de la réhabilitation psychosociale ?",
    ["Rétablissement et inclusion sociale"],
    ["Centres de réhabilitation", "Pair-aidance"],
    "Projet de vie",
    "La réhabilitation psychosociale vise le rétablissement : permettre à la personne de mener une vie satisfaisante et autonome, avec ou malgré des symptômes, en s’appuyant sur ses ressources et ses choix (empowerment). Outils : évaluation fonctionnelle et cognitive, remédiation cognitive, entraînement aux habiletés sociales, psychoéducation, emploi accompagné (job coaching), logement accompagné, pair-aidance (médiateurs de santé pairs), groupes d’entraide mutuelle. Centres référents de réhabilitation psychosociale dans chaque région.",
    AESP, saisie=unique("+Rétablissement et inclusion", "Suppression des symptômes", "Hospitalisation longue", "Arrêt des traitements")))
C(Carte("hpsy-judiciaire", "121-05", "prises-en-charge", "Protection juridique des majeurs", "match", 3,
    "Associez chaque mesure à son principe.",
    ["Tutelle → représentation pour les actes de la vie civile"],
    ["Curatelle", "Sauvegarde de justice"],
    "Gradation",
    "Mesures de protection juridique (juge des contentieux de la protection, sur certificat circonstancié d’un médecin inscrit sur la liste du procureur) : sauvegarde de justice (temporaire, la personne conserve ses droits, actes contestables), curatelle (assistance pour les actes importants : la personne agit mais avec son curateur), tutelle (représentation pour les actes de la vie civile), habilitation familiale (un proche représente ou assiste), mandat de protection future (organisé à l’avance). Principes : nécessité, subsidiarité, proportionnalité.",
    LOI, saisie=appariement(("Sauvegarde de justice", "Mesure temporaire, droits conservés"), ("Curatelle", "Assistance pour les actes importants"), ("Tutelle", "Représentation continue"), ("Habilitation familiale", "Un proche est désigné"))))
C(Carte("hpsy-certificat", "121-05", "methodologie", "Certificat de mise sous protection", "single", 3,
    "Qui rédige le certificat circonstancié pour une tutelle ?",
    ["Médecin inscrit sur la liste du procureur"],
    ["Juge des contentieux de la protection", "Payant"],
    "Certificat circonstancié",
    "La demande de mesure de protection (curatelle, tutelle) doit être accompagnée d’un certificat médical circonstancié rédigé par un médecin inscrit sur une liste établie par le procureur de la République (il peut consulter le médecin traitant), décrivant l’altération des facultés et ses conséquences. Le juge des contentieux de la protection décide, après audition de la personne. Une sauvegarde de justice médicale peut être déclarée par le médecin au procureur.",
    LOI, saisie=unique("+Médecin de la liste du procureur", "Médecin traitant", "Le juge lui-même", "L’assistante sociale")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hpsy-definition": "edn-121-01-v58",
    "hpsy-judiciaire": "edn-121-05-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 21) ---
C(Carte("hpsy-a-pec1", "121-02", "prises-en-charge", "Handicap psychique : prise en charge", "multiple", 3,
    "Schizophrénie stabilisée et handicap : accompagnement ?",
    ["Coordination par un case manager", "Traitement des comorbidités somatiques", "Accompagnement médico-social"],
    ["Secteur", "Parcours"],
    "Principes",
    "Prise en charge globale : traitement de la maladie (psychiatrie de secteur), des comorbidités somatiques, réhabilitation psychosociale et accompagnement médico-social (SAMSAH, SAVS), avec coordination par un case manager.",
    AESP, saisie=multiple("+Coordination par un case manager", "+Traitement des comorbidités somatiques", "+Accompagnement médico-social", "Hospitalisation au long cours", "Arrêt des soins après stabilisation")))
C(Carte("hpsy-a-pec2", "121-02", "prises-en-charge", "Services d’accompagnement", "unique", 3,
    "Handicap psychique à domicile : service médico-social d’accompagnement ?",
    ["SAMSAH"],
    ["Domicile", "Médico-social"],
    "Accompagnement",
    "Le SAMSAH (service d’accompagnement médico-social pour adultes handicapés) et le SAVS soutiennent la vie à domicile, sur orientation de la CDAPH.",
    LOI, saisie=unique("+SAMSAH", "UHSA", "SMUR", "CAMSP")))
C(Carte("hpsy-a-reh1", "121-04", "prises-en-charge", "Réhabilitation psychosociale", "truefalse", 3,
    "Réhabilitation psychosociale : vrai ou faux ?",
    ["Évaluer"],
    ["Rétablissement", "Pairs"],
    "Principes",
    "La réhabilitation psychosociale vise à permettre à la personne de mener une vie satisfaisante malgré des symptômes (rétablissement) : remédiation cognitive, entraînement aux habiletés sociales, psychoéducation, médiateurs de santé pairs, groupes d’entraide mutuelle. Centres référents de réhabilitation dans chaque région.",
    AESP, saisie=vrai_faux("V Vie satisfaisante malgré des symptômes | Disparition des symptômes exigée", "V Médiateurs de santé pairs | Pairs exclus des soins", "V Centres référents régionaux | Centres limités à Paris")))
C(Carte("hpsy-a-reh2", "121-04", "prises-en-charge", "Entraide mutuelle", "unique", 3,
    "Lieu associatif géré par des usagers en santé mentale ?",
    ["Groupe d’entraide mutuelle"],
    ["Pairs", "Rétablissement"],
    "Réhabilitation",
    "Les groupes d’entraide mutuelle (GEM) sont des associations d’usagers, lieux de lien social et de soutien par les pairs.",
    AESP, saisie=unique("+Groupe d’entraide mutuelle", "Centre médico-psychologique", "Unité pour malades difficiles", "Maison d’accueil spécialisée")))
C(Carte("hpsy-a-def1", "121-01", "maladies", "Handicap psychique et intellectuel", "match", 3,
    "Type de handicap et caractéristique : appariez.",
    ["Appariement"],
    ["Différence", "Loi"],
    "Définitions",
    "Handicap psychique : conséquence d’un trouble psychique (schizophrénie, trouble bipolaire), apparaissant souvent à l’adolescence ou chez l’adulte jeune, capacités intellectuelles préservées mais troubles cognitifs fréquents, évolution variable, reconnu par la loi de 2005. Handicap intellectuel : trouble du développement intellectuel, présent dès l’enfance, stable, sans soins psychiatriques obligatoires.",
    LOI, saisie=appariement(("Handicap psychique", "Débute souvent à l’adolescence"), ("Handicap intellectuel", "Présent dès l’enfance"), ("Loi de 2005", "Reconnaissance du handicap psychique"))))
C(Carte("hpsy-a-def2", "121-01", "maladies", "Handicap psychique", "truefalse", 3,
    "Handicap psychique : vrai ou faux ?",
    ["Évaluer"],
    ["Schizophrénie", "Cognition"],
    "Définition",
    "Le handicap psychique résulte d’un trouble psychique sévère (schizophrénie, trouble bipolaire) ; les capacités intellectuelles sont préservées mais des troubles cognitifs sont fréquents ; l’évolution est variable, avec des soins nécessaires.",
    LOI, saisie=vrai_faux("V Capacités intellectuelles préservées | Déficit intellectuel constitutif", "V Évolution variable | Évolution figée", "V Troubles cognitifs fréquents | Troubles cognitifs absents")))
C(Carte("hpsy-a-psy1", "121-03", "prises-en-charge", "Psychoéducation familiale", "multiple", 3,
    "Psychoéducation des familles (schizophrénie) : objectifs ?",
    ["Connaissance de la maladie", "Réduction des émotions exprimées", "Gestion du stress"],
    ["Profamille", "Rechute"],
    "Psychoéducation",
    "Les programmes de psychoéducation familiale (Profamille) améliorent la connaissance de la maladie, réduisent les émotions exprimées (critiques, hostilité) et le risque de rechute, et aident à la gestion du stress. Les TCC ciblent les symptômes résistants ; la remédiation cognitive les troubles cognitifs.",
    AESP, saisie=multiple("+Connaissance de la maladie", "+Réduction des émotions exprimées", "+Gestion du stress", "Interprétation des rêves", "Arrêt des antipsychotiques")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("hpsy-c-jur1", "121-05", "sante-publique", "Mesures de protection juridique", "match", 3,
    "Mesure de protection et fonctionnement : appariez.",
    ["Appariement"],
    ["Majeur protégé", "Juge"],
    "Mesures",
    "Sauvegarde de justice : mesure temporaire, la personne conserve ses droits ; peut être médicale, déclarée par le médecin au procureur. Curatelle : la personne agit mais avec son curateur. Tutelle : représentation. Mandat de protection future : anticipé par la personne.",
    LOI, saisie=appariement(("Sauvegarde de justice", "Déclaration médicale au procureur"), ("Curatelle", "Assistance par le curateur"), ("Tutelle", "Représentation"), ("Mandat de protection future", "Choix anticipé de la personne"))))
C(Carte("hpsy-c-jur2", "121-05", "sante-publique", "Juge des tutelles", "unique", 3,
    "Mesure de curatelle ou tutelle : qui décide ?",
    ["Juge des contentieux de la protection"],
    ["Droit", "Majeur"],
    "Décision",
    "Le juge des contentieux de la protection décide, sur certificat d’un médecin inscrit sur la liste du procureur ; il peut consulter le médecin traitant.",
    LOI, saisie=unique("+Juge des contentieux de la protection", "Mandataire judiciaire à la protection", "Directeur de l’hôpital", "Médecin traitant du patient hospitalisé")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("hpsy-e3-psy1", "121-03", "prises-en-charge", "Handicap psychique : psychothérapies", "multiple", 2,
    "Handicap psychique : approches psychothérapeutiques ?",
    ["Psychoéducation des familles", "Remédiation cognitive", "Habiletés sociales"],
    ["Psychiatrie", "Réhabilitation"],
    "Approches",
    "Handicap psychique : psychothérapies de soutien, psychoéducation du patient et des familles (connaissance de la maladie, gestion des crises, réduction des rechutes et de l’expression émotionnelle), remédiation cognitive, entraînement aux habiletés sociales, TCC, réhabilitation psychosociale, pair-aidance.",
    AESP, saisie=multiple("+Psychoéducation des familles", "+Remédiation cognitive", "+Habiletés sociales", "Psychanalyse exclusive", "Hypnose seule")))
C(Carte("v71-121-01", "121-04", "sante-publique", "Un café entre pairs", "unique", 2,
    "GEM : que signifie ce sigle pour un usager en psychiatrie ?",
    ["Groupe d’entraide mutuelle"],
    ["Association d’usagers", "Pas un lieu de soins"],
    "Lieu",
    "On y vient sans prescription.",
    ("AESP · Référentiel de psychiatrie, item 121 Handicap psychique", "https://www.asso-aesp.fr"), saisie=unique("+Groupe d’entraide mutuelle", "Gestion d’établissement médical", "Garde d’enfants malades", "Guide d’évaluation mentale")))
C(Carte("v71-121-02", "121-05", "sante-publique", "Un certificat particulier", "unique", 2,
    "Certificat circonstancié, coût forfaitaire : quel rédacteur ?",
    ["Médecin de la liste du procureur"],
    ["Certificat circonstancié", "Coût forfaitaire"],
    "Rédacteur",
    "Le médecin traitant peut donner son avis au confrère.",
    ("Loi n° 2005-102 du 11 février 2005 ; Code civil art. 425 et suivants (protection juridique des majeurs)", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin de la liste du procureur", "Notaire de la famille", "Maire de la commune", "Infirmier coordinateur")))
C(Carte("v71-121-03", "121-05", "sante-publique", "Qui signe la décision", "unique", 1,
    "Majeur protégé : quel magistrat ouvre la mesure ?",
    ["Juge des contentieux de la protection"],
    ["Ancien juge des tutelles", "Tribunal judiciaire"],
    "Magistrat",
    "La mesure est limitée dans le temps et révisée.",
    ("Loi n° 2005-102 du 11 février 2005 ; Code civil art. 425 et suivants (protection juridique des majeurs)", "https://www.legifrance.gouv.fr"), saisie=unique("+Juge des contentieux de la protection", "Juge d’instruction", "Juge de l’application des peines", "Juge des enfants")))
C(Carte("v71-121-04", "121-02", "sante-publique", "Un service qui vient chez soi", "unique", 3,
    "Schizophrène vivant seul, soins et courses difficiles : quel service vient à domicile ?",
    ["SAMSAH"],
    ["Équipe médico-sociale", "Orientation MDPH"],
    "Service",
    "Le SAVS offre un appui semblable sans volet soignant.",
    ("AESP · Référentiel de psychiatrie, item 121 Handicap psychique", "https://www.asso-aesp.fr"), saisie=unique("+SAMSAH", "EHPAD", "CSAPA", "SESSAD")))
C(Carte("v71-121-05", "121-04", "prises-en-charge", "Au-delà des symptômes", "unique", 2,
    "Schizophrénie stabilisée : que vise la réhabilitation psychosociale ?",
    ["Rétablissement et inclusion"],
    ["Emploi, logement, relations", "Remédiation cognitive"],
    "But",
    "Elle s’appuie sur les forces de la personne.",
    ("AESP · Référentiel de psychiatrie, item 121 Handicap psychique", "https://www.asso-aesp.fr"), saisie=unique("+Rétablissement et inclusion", "Hospitalisation prolongée et repos", "Sédation et surveillance", "Isolement et protection")))
