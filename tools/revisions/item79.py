"""Item 79 · Addictions comportementales."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUNEA = ("CUNEA · Référentiel d’addictologie, item 79 Addictions comportementales", "https://www.cunea.fr")
OFDT = ("OFDT et Observatoire des jeux · Baromètre santé, jeux d’argent et de hasard (2019-2023) ; ANJ", "https://www.ofdt.fr")

LOT = Lot(items=[79], theme={79: "psy"}, icone={79: "mind"}, etiquette={79: "Addictions comportementales"})
C = LOT.cartes.append

C(Carte("addc-definition", "79-01", "maladies", "Définition de l’addiction comportementale", "multi", 2,
    "Critères d’une addiction comportementale ?",
    ["Perte de contrôle"],
    ["Conséquences négatives", "Sans substance"],
    "Addiction sans drogue",
    "Addiction comportementale : répétition d’un comportement procurant du plaisir ou soulageant un malaise, avec perte de contrôle, envie irrépressible (craving), poursuite malgré les conséquences négatives (financières, familiales, professionnelles), place envahissante dans la vie, sans prise de substance. Le DSM-5 ne reconnaît officiellement que le jeu d’argent pathologique (rangé avec les troubles liés aux substances) ; la CIM-11 ajoute le trouble du jeu vidéo (gaming disorder). Les autres (achats, sexe, sport) restent discutés.",
    CUNEA, saisie=multiple("+Perte de contrôle", "+Poursuite malgré les dommages", "+Craving", "Prise d’une substance", "Plaisir sans conséquence")))
C(Carte("addc-reconnues", "79-01", "maladies", "Addictions reconnues par les classifications", "single", 3,
    "Addiction comportementale reconnue dans le DSM-5 ?",
    ["Jeu d’argent pathologique"],
    ["Seule reconnue", "Jeu vidéo en annexe"],
    "DSM-5",
    "Le DSM-5 classe le jeu d’argent pathologique (gambling disorder) parmi les troubles addictifs, seule addiction comportementale reconnue ; le trouble lié au jeu sur internet figure en annexe (à étudier). La CIM-11 (OMS, 2019) reconnaît le trouble du jeu d’argent et le trouble du jeu vidéo. Divergence entre classifications à connaître : l’addiction au jeu vidéo est reconnue par la CIM-11, pas encore par le DSM-5-TR.",
    CUNEA, saisie=unique("+Jeu d’argent pathologique", "Achats compulsifs répétés", "Addiction au sport", "Addiction sexuelle")))
C(Carte("addc-prevalence", "79-02", "sante-publique", "Prévalence du jeu pathologique", "single", 3,
    "Ordre de grandeur du jeu excessif chez l’adulte en France ?",
    ["Environ 1 %"],
    ["Baromètre santé", "ICJE"],
    "Ordre de grandeur",
    "En population adulte française, le jeu excessif (pathologique) concerne de l’ordre de 1 % (0,5 à 2 % selon les enquêtes et les vagues du Baromètre santé, indice canadien du jeu excessif) et le jeu à risque modéré quelques pour cent supplémentaires. La proportion est bien plus élevée parmi les joueurs réguliers et en ligne (poker, paris sportifs) et chez les hommes jeunes. Une minorité de joueurs excessifs concentre une part importante des dépenses.",
    OFDT, saisie=unique("+Environ 1 %", "Moins de 0,01 %", "Environ 15 %", "Environ 40 %")))
C(Carte("addc-fdr", "79-03", "etiologies", "Facteurs de risque du jeu pathologique", "multi", 2,
    "Facteurs de risque du jeu d’argent pathologique ?",
    ["Homme jeune"],
    ["Traits de personnalité", "Jeux rapides en ligne"],
    "Individu, objet, environnement",
    "Facteurs de risque : liés à l’individu (homme jeune, impulsivité, recherche de sensations, antécédents familiaux d’addiction, troubles anxieux ou dépressifs, TDAH, précarité, initiation précoce), au jeu (jeux à renforcement rapide : machines à sous, paris en ligne, poker ; « presque gagné » ; gain initial important) et à l’environnement (accessibilité, publicité, jeu en ligne 24 h/24). Le traitement dopaminergique (agonistes dans la maladie de Parkinson) peut induire un jeu pathologique.",
    CUNEA, saisie=multiple("+Homme jeune", "+Impulsivité", "+Agonistes dopaminergiques", "Sexe féminin âgé", "Jeux à gains très différés")))
C(Carte("addc-evolution", "79-03", "complications", "Évolution et pronostic", "multi", 3,
    "Évolution et complications du jeu pathologique ?",
    ["Surendettement"],
    ["Gravité", "Chronicité"],
    "Pronostic",
    "Évolution souvent chronique avec rechutes ; phases classiques : gain, perte (« se refaire » : chasing), désespoir. Complications : surendettement, délits (vols, escroqueries), conflits conjugaux et familiaux, perte d’emploi, dépression et risque suicidaire élevé (tentatives fréquentes), autres addictions. Rémissions spontanées possibles. Mesures : interdiction volontaire de jeu (ANJ, 3 ans renouvelables), commission de surendettement, mesures de protection.",
    CUNEA, saisie=multiple("+Surendettement", "+Risque suicidaire élevé", "+Rechutes fréquentes", "Guérison constante en 1 mois", "Pas de conséquence sociale")))
C(Carte("addc-types", "79-04", "maladies", "Types d’addictions comportementales", "multi", 1,
    "Principales addictions comportementales ?",
    ["Jeu d’argent pathologique"],
    ["Écrans", "Dépenses"],
    "Sans substance",
    "Principales addictions comportementales : jeu d’argent et de hasard pathologique, jeux vidéo (trouble du jeu vidéo), achats compulsifs, addiction sexuelle (hypersexualité), addiction à l’exercice physique, usage problématique des écrans et réseaux sociaux. Certaines formes de troubles du comportement alimentaire (hyperphagie boulimique) partagent des mécanismes addictifs.",
    CUNEA, saisie=multiple("+Jeu d’argent pathologique", "+Jeux vidéo", "+Achats compulsifs", "Trouble obsessionnel compulsif", "Kleptomanie isolée")))
C(Carte("addc-comorbidites", "79-05", "complications", "Comorbidités des addictions comportementales", "multi", 2,
    "Comorbidités fréquentes du jeu pathologique ?",
    ["Dépression"],
    ["Autres addictions", "Neurodéveloppement"],
    "Rechercher systématiquement",
    "Comorbidités : troubles de l’humeur (dépression, trouble bipolaire : rechercher une phase maniaque devant un jeu excessif récent), troubles anxieux, TDAH, troubles de la personnalité (antisociale, borderline), addictions aux substances (tabac, alcool, cannabis : très fréquentes), risque suicidaire. Elles aggravent le pronostic et doivent être traitées conjointement.",
    CUNEA, saisie=multiple("+Dépression", "+Trouble de l’usage d’alcool", "+TDAH", "Démence frontotemporale constante", "Absence de comorbidité")))
C(Carte("addc-pec", "79-06", "prises-en-charge", "Prise en charge des addictions comportementales", "multi", 2,
    "Principes de prise en charge du jeu pathologique ?",
    ["TCC"],
    ["Ambivalence", "CSAPA"],
    "Psychothérapie",
    "Prise en charge ambulatoire en CSAPA ou consultation spécialisée : entretien motivationnel, TCC (distorsions cognitives : illusion de contrôle, superstitions ; prévention de la rechute), objectif d’arrêt ou de contrôle du comportement selon le patient, traitement des comorbidités, aide sociale et budgétaire (gestion financière, surendettement), thérapie de couple ou familiale, groupes d’entraide (Joueurs anonymes). Aucun médicament n’a d’AMM ; les antagonistes opioïdes sont discutés.",
    CUNEA, saisie=multiple("+TCC", "+Entretien motivationnel", "+Traitement des comorbidités", "Médicament avec AMM spécifique", "Hospitalisation sans consentement")))
C(Carte("addc-prevention", "79-07", "sante-publique", "Prévention du jeu pathologique", "sort", 3,
    "Classez chaque mesure : prévention primaire ou secondaire ?",
    ["Primaire : interdiction de vente aux mineurs"],
    ["Repérage précoce", "Autoexclusion"],
    "Avant ou après",
    "Prévention primaire : interdiction du jeu aux mineurs, encadrement de la publicité, régulation par l’Autorité nationale des jeux (ANJ), messages de prévention, information sur les probabilités de gain. Prévention secondaire : repérage précoce des joueurs à risque (questionnaires ICJE, Lie/Bet), modérateurs de jeu (plafonds de dépôt et de mise obligatoires en ligne), autoexclusion et interdiction volontaire de jeu, ligne d’aide Joueurs Info Service.",
    OFDT, saisie=tri("Primaire", "Secondaire", a=["Interdiction aux mineurs", "Encadrement de la publicité", "Information sur les probabilités"], b=["Repérage par questionnaire", "Plafonds de dépôt", "Interdiction volontaire de jeu"])))
C(Carte("addc-mesures", "79-08", "prises-en-charge", "Mesures associées", "multi", 3,
    "Mesures associées au soin du jeu pathologique ?",
    ["Dossier de surendettement"],
    ["Démarche du joueur", "Protection juridique"],
    "Social et juridique",
    "Mesures associées : interdiction volontaire de jeu auprès de l’ANJ (casinos et sites en ligne, 3 ans), dossier de surendettement auprès de la Banque de France, aide d’un travailleur social, gestion des moyens de paiement par un tiers, mesure de protection juridique (sauvegarde de justice, curatelle) si mise en danger du patrimoine, soutien et information de l’entourage. Penser aussi à arrêter ou réduire un agoniste dopaminergique en cause.",
    CUNEA, saisie=multiple("+Interdiction volontaire de jeu", "+Dossier de surendettement", "+Curatelle si besoin", "Retrait automatique du permis de conduire", "Signalement au procureur")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "addc-definition": "edn-079-01-v58",
    "addc-prevalence": "edn-079-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("addc-i-typ1", "079-04", "maladies", "Addictions comportementales", "multiple", 3,
    "Addictions comportementales reconnues ou discutées ?",
    ["Jeu d’argent pathologique", "Trouble du jeu vidéo", "Addiction à l’exercice physique", "Usage problématique des écrans"],
    ["Comportement", "Récompense"],
    "Types",
    "Principales addictions comportementales : jeu d’argent pathologique (seule dans le DSM-5), trouble du jeu vidéo (CIM-11), addiction à l’exercice physique, usage problématique des écrans, addiction sexuelle, certaines formes de troubles du comportement alimentaire ; elles partagent des mécanismes addictifs.",
    CUNEA, saisie=multiple("+Jeu d’argent pathologique", "+Trouble du jeu vidéo", "+Addiction à l’exercice physique", "+Usage problématique des écrans", "Trouble panique", "Phobie sociale")))
C(Carte("addc-i-typ2", "079-04", "maladies", "Jeu pathologique et DSM-5", "unique", 3,
    "Addiction comportementale classée dans le DSM-5 ?",
    ["Addiction aux jeux d’argent"],
    ["Classification", "Comportement"],
    "DSM-5",
    "Le jeu d’argent pathologique est la seule addiction comportementale classée dans le DSM-5 avec les addictions aux substances ; le trouble du jeu vidéo figure dans la CIM-11.",
    CUNEA, saisie=unique("+Addiction aux jeux d’argent", "Addiction aux achats", "Addiction au travail", "Addiction au sport")))
C(Carte("addc-i-com1", "079-05", "maladies", "Comorbidités des addictions comportementales", "truefalse", 4,
    "Jeu pathologique et comorbidités : vrai ou faux ?",
    ["Évaluer"],
    ["Manie", "Pronostic"],
    "Comorbidités",
    "Comorbidités très fréquentes : addictions aux substances, troubles de l’humeur (rechercher une phase maniaque devant un jeu excessif récent), anxiété, TDAH, risque suicidaire. Elles aggravent le pronostic et doivent être traitées conjointement.",
    CUNEA, saisie=vrai_faux("V Phase maniaque à rechercher | Phase maniaque sans rapport", "V Comorbidités traitées conjointement | Comorbidités traitées après le jeu", "V Risque suicidaire accru | Risque suicidaire réduit")))
C(Carte("addc-i-com2", "079-05", "maladies", "Jeu excessif récent", "unique", 4,
    "Jeu d’argent excessif d’apparition récente chez un adulte : rechercher ?",
    ["Épisode maniaque"],
    ["Humeur", "Agonistes"],
    "Indice",
    "Un jeu excessif récent doit faire rechercher un épisode maniaque ou hypomaniaque, ou une cause iatrogène (agonistes dopaminergiques dans la maladie de Parkinson).",
    OFDT, saisie=unique("+Épisode maniaque", "Hypothyroïdie", "Trouble panique", "Phobie sociale")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("addc-l-def1", "079-01", "maladies", "Addictions comportementales : classifications", "match", 4,
    "Classification et trouble : appariez.",
    ["Appariement"],
    ["Jeu", "Écrans"],
    "Classifications",
    "Addiction comportementale : répétition d’un comportement procurant du plaisir, avec perte de contrôle et poursuite malgré les conséquences. DSM-5 : jeu d’argent pathologique rangé avec les troubles liés aux substances ; trouble lié au jeu sur internet en annexe. CIM-11 : ajoute le trouble du jeu vidéo parmi les troubles addictifs.",
    CUNEA, saisie=appariement(("DSM-5, corps du texte", "Jeu d’argent pathologique"), ("DSM-5, annexe", "Jeu sur internet"), ("CIM-11", "Trouble du jeu vidéo reconnu"))))
C(Carte("addc-l-def2", "079-01", "maladies", "Addiction comportementale : définition", "truefalse", 3,
    "Addiction comportementale : vrai ou faux ?",
    ["Évaluer"],
    ["Jeu", "Plaisir"],
    "Définition",
    "Addiction comportementale : répétition d’un comportement procurant initialement du plaisir, avec perte de contrôle, poursuite malgré les conséquences négatives et retentissement. Le jeu d’argent pathologique est rangé avec les troubles liés aux substances (DSM-5) ; la CIM-11 reconnaît le trouble du jeu vidéo.",
    OFDT, saisie=vrai_faux("V Sans substance | Associée à une substance par définition", "V Jeu vidéo reconnu par la CIM-11 | Jeu vidéo absent de la CIM-11", "V Perte de contrôle | Contrôle conservé")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("addc-a-pec2", "079-06", "mecanismes", "Distorsions du joueur", "unique", 3,
    "Joueur pathologique : distorsion cognitive typique ?",
    ["Illusion de contrôle"],
    ["Hasard", "TCC"],
    "Cognition",
    "Les distorsions cognitives du joueur (illusion de contrôle, croyance au « coup proche », superstitions) sont la cible des TCC.",
    CUNEA, saisie=unique("+Illusion de contrôle", "Délire de persécution", "Fuite des idées", "Anosognosie")))
C(Carte("addc-a-pec3", "079-06", "medicaments", "Médicaments du jeu pathologique", "unique", 3,
    "Jeu pathologique : classe médicamenteuse discutée ?",
    ["Antagonistes opioïdes"],
    ["Craving", "Hors AMM"],
    "Traitement",
    "Pas de médicament avec AMM ; les antagonistes opioïdes (naltrexone) sont discutés pour réduire le craving.",
    CUNEA, saisie=unique("+Antagonistes opioïdes", "Agonistes dopaminergiques", "Psychostimulants", "Benzodiazépines")))
C(Carte("addc-a-mes2", "079-08", "medicaments", "Jeu et Parkinson", "unique", 3,
    "Jeu pathologique sous traitement antiparkinsonien : conduite ?",
    ["Réduire l’agoniste dopaminergique"],
    ["Impulsivité", "Parkinson"],
    "Iatrogénie",
    "Les agonistes dopaminergiques induisent des troubles du contrôle des impulsions (jeu, achats, hypersexualité) : on réduit ou arrête l’agoniste en cause.",
    CUNEA, saisie=unique("+Réduire l’agoniste dopaminergique", "Augmenter la lévodopa", "Ajouter un antidépresseur", "Poursuivre sans changement")))
C(Carte("addc-a-fdr1", "079-03", "etiologies", "Jeu pathologique : facteurs de risque", "match", 3,
    "Facteur de risque et catégorie : appariez.",
    ["Appariement"],
    ["Addiction", "Modèle"],
    "Facteurs",
    "Liés à l’individu : antécédents familiaux d’addiction, impulsivité, sexe masculin jeune. Liés au jeu : jeux à renforcement rapide (machines à sous, paris en ligne), gain initial important. Iatrogènes : agonistes dopaminergiques dans la maladie de Parkinson. Rémissions spontanées possibles.",
    CUNEA, saisie=appariement(("Antécédents familiaux d’addiction", "Individu"), ("Machines à sous", "Jeu"), ("Agoniste dopaminergique", "Médicament"))))
C(Carte("addc-a-fdr2", "079-03", "etiologies", "Jeux à risque", "unique", 3,
    "Jeu d’argent le plus addictogène ?",
    ["Jeu à renforcement rapide"],
    ["Fréquence", "Mise"],
    "Facteurs",
    "Les jeux à renforcement rapide (machines à sous, paris sportifs en ligne, poker) sont les plus addictogènes ; un gain initial important est aussi un facteur de risque.",
    CUNEA, saisie=unique("+Jeu à renforcement rapide", "Loto hebdomadaire", "Jeu sans argent", "Tirage annuel")))
C(Carte("addc-a-fdr3", "079-03", "complications", "Jeu pathologique : évolution", "truefalse", 3,
    "Jeu pathologique : vrai ou faux ?",
    ["Évaluer"],
    ["Rémission", "Gain"],
    "Évolution",
    "Le gain initial important favorise l’installation ; l’évolution est chronique avec dettes, comorbidités et risque suicidaire, mais des rémissions spontanées sont possibles.",
    CUNEA, saisie=vrai_faux("V Rémissions spontanées possibles | Rémission spontanée non décrite", "V Gain initial important favorisant | Gain initial important protecteur", "V Risque suicidaire accru | Risque suicidaire diminué")))
C(Carte("addc-a-fdr4", "079-03", "etiologies", "Jeu et dopamine", "unique", 3,
    "Patient parkinsonien devenu joueur : médicament suspect ?",
    ["Agoniste dopaminergique"],
    ["Impulsions", "Iatrogénie"],
    "Facteurs",
    "Les agonistes dopaminergiques (pramipexole, ropinirole) favorisent les troubles du contrôle des impulsions, dont le jeu pathologique.",
    CUNEA, saisie=unique("+Agoniste dopaminergique", "Inhibiteur de la pompe à protons", "Paracétamol", "Statine")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("addc-c-pre1", "079-07", "prises-en-charge", "Prévention du jeu pathologique", "multiple", 3,
    "Jeux d’argent : mesures de prévention ?",
    ["Modérateurs de jeu", "Joueurs Info Service", "Repérage précoce"],
    ["Prévention", "Régulation"],
    "Prévention",
    "Régulation par l’Autorité nationale des jeux, modérateurs de jeu (limites de mise obligatoires en ligne, interdiction volontaire), messages de prévention, repérage précoce des joueurs à risque, ligne d’aide Joueurs Info Service.",
    CUNEA, saisie=multiple("+Modérateurs de jeu", "+Joueurs Info Service", "+Repérage précoce", "Gains garantis", "Publicité ciblée")))
C(Carte("addc-c-epi1", "079-02", "seuils", "Prévalence du jeu pathologique", "unique", 3,
    "Adultes français : prévalence du jeu excessif ?",
    ["0,5 à 2 %"],
    ["Joueurs", "Baromètre"],
    "Prévalence",
    "En population adulte française, le jeu excessif concerne 0,5 à 2 % selon les enquêtes (Baromètre santé), et le jeu à risque modéré quelques pour cent supplémentaires ; la proportion est bien plus élevée parmi les joueurs réguliers.",
    OFDT, saisie=unique("+0,5 à 2 %", "15 à 20 %", "0,001 %", "30 à 40 %")))
C(Carte("addc-c-epi2", "079-02", "sante-publique", "Concentration des dépenses de jeu", "truefalse", 3,
    "Jeu d’argent pathologique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Joueurs", "Dépenses"],
    "Épidémiologie",
    "Une minorité de joueurs excessifs concentre une part importante des dépenses ; la proportion de joueurs excessifs est bien plus élevée parmi les joueurs réguliers.",
    OFDT, saisie=vrai_faux("V Minorité concentrant les dépenses | Dépenses réparties à parts égales", "V Plus fréquent chez les joueurs réguliers | Plus fréquent chez les joueurs occasionnels", "V Joueurs excessifs minoritaires | Joueurs excessifs majoritaires")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("addc-y2-cog1", "079-06", "prises-en-charge", "Distorsions cognitives du joueur", "unique", 2,
    "Joueur pathologique : croyance au « coup proche » ?",
    ["Distorsion cognitive"],
    ["Jeu", "Cognition"],
    "TCC",
    "Les distorsions cognitives du joueur (illusion de contrôle, croyance au « coup proche », chasse aux pertes) sont la cible des TCC. Prise en charge ambulatoire en CSAPA, prévention de la rechute ; certains médicaments (naltrexone) sont discutés pour réduire le craving.",
    CUNEA, saisie=unique("+Distorsion cognitive", "Symptôme psychotique", "Trouble obsessionnel", "Hallucination auditive")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("addc-e3-cog1", "079-06", "mecanismes", "Jeu : distorsions cognitives", "multiple", 2,
    "Joueur pathologique : distorsions cognitives ?",
    ["Illusion de contrôle", "Erreur du joueur", "Volonté de se refaire"],
    ["Jeu", "Cognition"],
    "Distorsions",
    "Prise en charge du jeu pathologique : TCC (restructuration des distorsions cognitives), entretien motivationnel, traitement des comorbidités ; distorsions : illusion de contrôle, croyance au « coup proche » (quasi-gain), superstitions, erreur du joueur (croire qu’une série doit s’inverser), « se refaire » (chasing) ; antagonistes opioïdes discutés.",
    CUNEA, saisie=multiple("+Illusion de contrôle", "+Erreur du joueur", "+Volonté de se refaire", "Aversion au risque", "Perception juste des probabilités")))
C(Carte("addc-e3-prev1", "079-07", "sante-publique", "Jeux d’argent : prévention", "match", 2,
    "Mesure de prévention et niveau : appariez.",
    ["Appariement"],
    ["Jeu", "Prévention"],
    "Niveaux",
    "Prévention du jeu pathologique : primaire (interdiction de vente aux mineurs, encadrement de la publicité, information sur les risques), secondaire (repérage précoce, modérateurs de jeu : limites de dépôt et de mise, auto-exclusion, aide en ligne Joueurs Info Service), tertiaire (soins et réinsertion).",
    OFDT, saisie=appariement(("Interdiction de vente aux mineurs", "Primaire"), ("Limites de dépôt en ligne", "Secondaire"), ("Soins en CSAPA", "Tertiaire"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("addc-k3-jeu1", "079-08", "prises-en-charge", "Jeu pathologique : mesures associées", "multiple", 2,
    "Jeu pathologique : mesures associées ?",
    ["Interdiction volontaire de jeu", "Dossier de surendettement", "Réduire un agoniste dopaminergique en cause"],
    ["Jeu", "Argent"],
    "Mesures",
    "Mesures associées : interdiction volontaire de jeu auprès de l’ANJ, gestion des moyens de paiement par un tiers, aide d’un travailleur social, dossier de surendettement auprès de la Banque de France, mesure de protection juridique si mise en danger du patrimoine ; les agonistes dopaminergiques induisent des troubles du contrôle des impulsions : réduire un agoniste dopaminergique en cause.",
    CUNEA, saisie=multiple("+Interdiction volontaire de jeu", "+Dossier de surendettement", "+Réduire un agoniste dopaminergique en cause", "Augmenter la lévodopa", "Ouverture d’un crédit")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-079-01", "079-04", "signes", "Addictions comportementales", "unique", 7,
    "Trouble du jeu vidéo : quelle durée minimale selon la CIM-11 ?",
    ["12 mois"],
    ["Perte de contrôle", "Priorité donnée au jeu"],
    "Repère",
    "Plus court si sévère.",
    ("CUNEA · Référentiel d’addictologie, item 79 Addictions comportementales", "https://www.cunea.fr"), saisie=unique("+12 mois", "2 semaines", "1 mois", "5 ans")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-079-02", "079-07", "signes", "Jeu pathologique", "unique", 7,
    "Jeu d’argent : quel questionnaire repère le jeu excessif ?",
    ["ICJE"],
    ["Neuf questions", "≥ 8 : joueur excessif"],
    "Évaluation",
    "Lie-Bet : 2 questions.",
    ("OFDT et Observatoire des jeux · Baromètre santé, jeux d’argent et de hasard (2019-2023) ; ANJ", "https://www.ofdt.fr"), saisie=unique("+ICJE", "AUDIT", "DETA", "CAST")))
C(Carte("v71-079-01", "079-07", "sante-publique", "Jeux d’argent et mineurs", "unique", 5,
    "Jeux d’argent en France : à partir de quel âge sont-ils autorisés ?",
    ["18 ans"],
    ["Grattage compris", "Contrôle par le vendeur"],
    "Âge",
    "Vente interdite aux mineurs pour tous les jeux d’argent, en point de vente comme en ligne.",
    ("OFDT et Observatoire des jeux · Baromètre santé, jeux d’argent et de hasard (2019-2023) ; ANJ", "https://www.ofdt.fr"), saisie=unique("+18 ans", "12 ans", "16 ans", "21 ans")))
C(Carte("v71-079-02", "079-08", "prises-en-charge", "Interdiction volontaire de jeu", "unique", 7,
    "Interdiction volontaire de jeu : quelle durée minimale ?",
    ["3 ans"],
    ["Casinos et jeux en ligne", "Démarche personnelle"],
    "Durée",
    "Inscription à la demande du joueur, auprès de l’Autorité nationale des jeux, pour 3 ans au moins, renouvelable.",
    ("Autorité nationale des jeux, interdiction volontaire de jeux", "https://anj.fr"), saisie=unique("+3 ans", "1 mois", "6 mois", "10 ans")))
C(Carte("v71-079-03", "079-05", "etiologies", "La chance ou l’humeur ?", "unique", 2,
    "Casino tous les soirs depuis dix jours, dort peu, parle vite : quelle cause psychiatrique ?",
    ["Épisode maniaque"],
    ["Dépenses, euphorie, désinhibition", "Agoniste dopaminergique à écarter aussi"],
    "Cause",
    "On écarte aussi un agoniste dopaminergique.",
    ("CUNEA · Référentiel d’addictologie, item 79 Addictions comportementales", "https://www.cunea.fr"), saisie=unique("+Épisode maniaque", "Phobie sociale", "Dépression mélancolique", "Trouble panique")))
