"""Item 180 · Risques sanitaires liés aux irradiations. Radioprotection."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

ASN = ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr")
CIPR = ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org")

LOT = Lot(items=[180], theme={180: "prevention"}, icone={180: "scan"}, etiquette={180: "Radioprotection"})
C = LOT.cartes.append

C(Carte("radp-sources", "180-01", "sante-publique", "Sources d’exposition aux rayonnements ionisants", "single", 2,
    "En France, première source d’exposition de la population aux rayonnements ionisants ?",
    ["Radon"],
    ["Naturelle", "Médicale"],
    "Gaz du sous-sol",
    "Rayonnements ionisants : électromagnétiques (X, gamma) ou particulaires (alpha, bêta, neutrons), capables d’ioniser la matière. Exposition moyenne en France ≈ 4,5 mSv/an : environ deux tiers d’origine naturelle (radon, premier poste, rayonnement tellurique et cosmique, incorporation alimentaire) et environ un tiers d’origine médicale (imagerie, surtout scanner), qui est la première source artificielle. L’industrie nucléaire et les retombées représentent moins de 1 %.",
    ASN, saisie=unique("+Radon", "Scanner", "Centrales nucléaires", "Rayonnement cosmique")))
C(Carte("radp-unites", "180-02", "seuils", "Unités de dosimétrie", "match", 1,
    "Associez chaque grandeur à son unité.",
    ["Dose efficace → sievert"],
    ["Gray", "Becquerel"],
    "Unités",
    "Activité d’une source : becquerel (Bq, une désintégration par seconde). Dose absorbée (énergie déposée par kilogramme de matière) : gray (Gy = J/kg), utilisée pour les effets déterministes et en radiothérapie. Dose équivalente (pondérée par le type de rayonnement) et dose efficace (pondérée en plus par la radiosensibilité des tissus) : sievert (Sv), utilisée pour le risque stochastique et la radioprotection. Ordres de grandeur : radiographie thoracique ≈ 0,02 mSv, scanner abdomino-pelvien ≈ 10 mSv.",
    CIPR, saisie=appariement(("Dose absorbée", "Gray"), ("Dose efficace", "Sievert"), ("Activité d’une source", "Becquerel"))))
C(Carte("radp-risques", "180-03", "mecanismes", "Effets déterministes et stochastiques", "sort", 2,
    "Effet déterministe ou effet stochastique ?",
    ["Cancer radio-induit : stochastique"],
    ["Dose-dépendance de la gravité", "Probabilité"],
    "Seuil",
    "Effets déterministes (réactions tissulaires) : mort cellulaire, apparaissent au-delà d’un seuil de dose, gravité proportionnelle à la dose, délai court (radiodermite, alopécie, aplasie, stérilité, cataracte, mort in utero ou malformation au-delà d’environ 100 mGy). Effets stochastiques (aléatoires) : mutation cellulaire, sans seuil admis (modèle linéaire sans seuil), probabilité proportionnelle à la dose mais gravité indépendante, délai long (cancers, leucémies, effets héréditaires).",
    CIPR, saisie=tri("Déterministe", "Stochastique", a=["Radiodermite", "Aplasie médullaire", "Cataracte"], b=["Leucémie radio-induite", "Cancer solide", "Effet héréditaire"])))
C(Carte("radp-definition", "180-04", "sante-publique", "Définition de la radioprotection", "truefalse", 1,
    "Vrai ou faux sur la radioprotection ?",
    ["Protéger l’homme et l’environnement"],
    ["Prévention", "Exposition"],
    "Définition",
    "La radioprotection est l’ensemble des règles, procédures et moyens de prévention et de surveillance visant à empêcher ou réduire les effets nocifs des rayonnements ionisants sur les personnes (patients, travailleurs, public) et sur l’environnement. Elle concerne trois populations : patients (pas de limite de dose, mais justification et optimisation), travailleurs (limite 20 mSv/an corps entier) et public (limite 1 mSv/an hors exposition médicale et naturelle).",
    ASN, saisie=vrai_faux("V Elle protège patients, travailleurs, public et environnement | Elle ignore l’environnement", "V La limite de dose du public est de 1 mSv par an | La limite de dose du public est de 20 mSv par an", "F Une limite de dose réglementaire s’applique au patient | Aucune limite de dose ne s’applique au patient", "F Elle ne concerne que les travailleurs exposés")))
C(Carte("radp-principes", "180-05", "prises-en-charge", "Trois principes de radioprotection", "multi", 1,
    "Principes fondamentaux de la radioprotection ?",
    ["Justification, optimisation, limitation"],
    ["ALARA", "Bénéfice"],
    "Trois principes",
    "Trois principes (Code de la santé publique, CIPR) : justification (le bénéfice attendu doit dépasser le risque ; privilégier une technique non irradiante, échographie ou IRM, si elle répond à la question), optimisation (ALARA : dose aussi basse que raisonnablement possible, avec les niveaux de référence diagnostiques) et limitation des doses (travailleurs et public seulement ; ne s’applique pas au patient). Protection pratique : distance, temps, écran.",
    CIPR, saisie=multiple("+Justification", "+Optimisation", "+Limitation des doses", "Gratuité", "Consentement écrit")))
C(Carte("radp-information", "180-06", "sante-publique", "Information du patient sur l’irradiation", "truefalse", 2,
    "Vrai ou faux sur l’information du patient exposé aux rayonnements ?",
    ["Dose mentionnée dans le compte rendu"],
    ["Compte rendu", "Grossesse"],
    "Information",
    "Le patient est informé du bénéfice attendu et du risque de l’examen irradiant, de façon adaptée. Le compte rendu d’acte doit mentionner les informations utiles à l’estimation de la dose reçue (arrêté du 22 septembre 2006). Toute femme en âge de procréer est interrogée sur une possible grossesse avant un examen irradiant ; en cas de grossesse, l’exposition est justifiée, optimisée et la dose à l’utérus estimée. Pas de consentement écrit obligatoire pour un examen diagnostique.",
    ASN, saisie=vrai_faux("V Le compte rendu mentionne les éléments de dose | Le compte rendu ne mentionne pas la dose", "V Une grossesse est recherchée chez la femme en âge de procréer | La grossesse n’a pas à être recherchée", "F Un consentement écrit est obligatoire pour tout scanner | Aucun consentement écrit n’est requis pour un scanner standard", "F L’information ne concerne que la radiothérapie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "radp-definition": "edn-180-04-v58",
    "radp-information": "edn-180-06-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("radp-w-source", "180-01", "sante-publique", "Sources de rayonnements", "single", 6,
    "Rayonnement ionisant d’origine naturelle le plus important en France ?",
    ["Radon"],
    ["Gaz", "Sol granitique", "Habitat"],
    "Source naturelle",
    "Exposition moyenne en France ≈ 4,5 mSv/an : radon (principale source naturelle), rayonnement tellurique et cosmique, alimentation ; exposition médicale (imagerie) ≈ 1,5 mSv/an.",
    ASN, saisie=unique("+Radon", "Téléphonie mobile", "Lignes à haute tension", "Fours à micro-ondes domestiques")))
C(Carte("radp-w-unit", "180-02", "seuils", "Unités de dosimétrie", "single", 6,
    "Unité de la dose efficace ?",
    ["Sievert"],
    ["Risque stochastique", "Pondération", "mSv"],
    "Unité",
    "Dose absorbée : gray (Gy, J/kg). Dose équivalente et dose efficace : sievert (Sv), pondérée selon le rayonnement et la sensibilité des tissus. Activité : becquerel (Bq).",
    CIPR, saisie=unique("+Sievert", "Gray", "Becquerel", "Électronvolt")))
C(Carte("radp-w-risk", "180-03", "complications", "Risques des irradiations", "single", 6,
    "Effet des rayonnements ionisants sans seuil, probabiliste ?",
    ["Cancer radio-induit"],
    ["Stochastique", "Tardif", "Probabilité"],
    "Effet stochastique",
    "Effets déterministes (tissulaires) : à seuil, gravité proportionnelle à la dose (érythème, cataracte, aplasie). Effets stochastiques : sans seuil, probabilité proportionnelle à la dose (cancers, effets héréditaires).",
    CIPR, saisie=unique("+Cancer radio-induit", "Radiodermite", "Cataracte", "Aplasie médullaire après forte dose")))
C(Carte("radp-w-def", "180-04", "sante-publique", "Définition de la radioprotection", "single", 6,
    "Radioprotection : définition ?",
    ["Protection contre les effets des rayonnements"],
    ["Personnes", "Environnement", "Exposition"],
    "Objectif",
    "Radioprotection : ensemble des règles et moyens visant à prévenir ou réduire les effets nocifs des rayonnements ionisants sur les personnes (patients, travailleurs, public) et l’environnement.",
    ASN, saisie=unique("+Protection contre les effets des rayonnements", "Dosage du radon domestique", "Traitement par radiothérapie", "Mesure précise de la dose délivrée à la tumeur")))
C(Carte("radp-w-princ", "180-05", "sante-publique", "Principes de radioprotection", "single", 6,
    "Principe de radioprotection imposant le bénéfice supérieur au risque ?",
    ["Justification"],
    ["Indication", "Bénéfice", "Alternative"],
    "Principe",
    "Trois principes : justification (bénéfice > risque, alternatives non irradiantes), optimisation (ALARA : dose aussi basse que raisonnablement possible), limitation des doses (travailleurs, public, hors patients).",
    CIPR, saisie=unique("+Justification", "Optimisation", "Limitation", "Précaution individuelle renforcée")))
C(Carte("radp-w-info", "180-06", "sante-publique", "Information des patients", "single", 6,
    "Compte rendu d’un examen irradiant : information obligatoire ?",
    ["Dose délivrée"],
    ["Traçabilité", "Dosimétrie", "Compte rendu"],
    "Mention",
    "Le compte rendu d’un acte d’imagerie irradiant doit mentionner les informations dosimétriques ; le patient est informé des bénéfices et risques ; femme en âge de procréer : rechercher une grossesse.",
    ASN, saisie=unique("+Dose délivrée", "Nom du manipulateur", "Prix de l’examen", "Marque de l’appareil utilisé")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("radp-e-det1", "180-03", "mecanismes", "Effets déterministes", "single", 4,
    "Effets déterministes des rayonnements : caractéristique ?",
    ["Au-delà d’un seuil de dose"],
    ["Radiodermite", "Gravité", "Précoce"],
    "Caractéristique",
    "Effets déterministes : apparaissent au-delà d’un seuil de dose, gravité croissante avec la dose (radiodermite, cataracte, aplasie) ; effets stochastiques : sans seuil, probabilité proportionnelle à la dose mais gravité indépendante (cancer).",
    CIPR, saisie=unique("+Au-delà d’un seuil de dose", "Sans seuil", "Gravité indépendante de la dose", "Héréditaires")))
C(Carte("radp-e-grav1", "180-03", "mecanismes", "Stochastique : gravité", "single", 5,
    "Cancer radio-induit : effet de la dose reçue ?",
    ["Augmente la probabilité"],
    ["Stochastique", "Hasard", "Gravité"],
    "Effet",
    "Pour les effets stochastiques, la probabilité est proportionnelle à la dose mais la gravité en est indépendante.",
    CIPR, saisie=unique("+Augmente la probabilité", "Augmente la gravité", "Raccourcit le délai", "Sans effet")))
C(Carte("radp-e-foet1", "180-03", "seuils", "Malformation fœtale : seuil", "single", 6,
    "Irradiation fœtale : seuil approximatif de risque malformatif ?",
    ["Environ 100 mGy"],
    ["Organogenèse", "Grossesse", "Déterministe"],
    "Seuil",
    "Le risque malformatif fœtal est un effet déterministe, au-delà d’environ 100 mGy (organogenèse) ; les examens diagnostiques usuels délivrent des doses bien inférieures.",
    CIPR, saisie=unique("+Environ 100 mGy", "Environ 1 mGy", "Environ 10 Gy", "Environ 0,1 mGy")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("radp-d-un2", "180-02", "scores", "Dose d’un scanner", "single", 5,
    "Scanner abdomino-pelvien : dose efficace approximative ?",
    ["≈ 10 mSv"],
    ["Radiographie thoracique", "Ordre de grandeur"],
    "Exposition",
    "Scanner abdomino-pelvien ≈ 10 mSv, soit environ 500 radiographies thoraciques (≈ 0,02 mSv).",
    CIPR, saisie=unique("+≈ 10 mSv", "≈ 0,02 mSv", "≈ 1 000 mSv", "≈ 0,1 µSv")))
C(Carte("radp-d-un3", "180-02", "scores", "Dose absorbée", "single", 5,
    "Gray : grandeur mesurée ?",
    ["Énergie déposée par kilogramme"],
    ["Joule", "Effets déterministes"],
    "Définition",
    "1 Gy = 1 J/kg : dose absorbée, utilisée pour les effets déterministes (à seuil).",
    CIPR, saisie=unique("+Énergie déposée par kilogramme", "Nombre de désintégrations par seconde", "Risque de cancer radio-induit", "Charge électrique par litre d’air")))
C(Carte("radp-d-pr1", "180-05", "sante-publique", "Principes de radioprotection", "multi", 4,
    "Radioprotection des patients : trois principes ?",
    ["Justification, optimisation, limitation"],
    ["Code de la santé publique", "ALARA"],
    "Principes",
    "Trois principes (Code de la santé publique) : justification (le bénéfice attendu doit dépasser le risque ; privilégier une technique non irradiante), optimisation (ALARA : dose aussi basse que raisonnablement possible, comparée avec les niveaux de référence diagnostiques), limitation des doses (travailleurs et public, pas pour les patients).",
    ASN, saisie=multiple("+Justification", "+Optimisation", "+Limitation", "Mutualisation", "Délégation")))
C(Carte("radp-d-pr2", "180-05", "sante-publique", "Optimisation", "single", 5,
    "Optimisation des doses en imagerie : outil de comparaison ?",
    ["Niveaux de référence diagnostiques"],
    ["ALARA", "Comparaison"],
    "Repère",
    "L’optimisation compare les doses délivrées aux niveaux de référence diagnostiques (NRD) établis pour chaque examen courant.",
    ASN, saisie=unique("+Niveaux de référence diagnostiques", "Limites annuelles des travailleurs", "Dose létale médiane", "Seuil d’effet déterministe")))
C(Carte("radp-d-pr3", "180-05", "sante-publique", "Justification", "single", 5,
    "Principe de justification : consigne pratique ?",
    ["Privilégier une technique non irradiante"],
    ["Échographie", "IRM"],
    "Alternative",
    "Justification : un examen irradiant n’est fait que si le bénéfice attendu dépasse le risque, et si aucune technique non irradiante (échographie, IRM) ne répond à la question.",
    ASN, saisie=unique("+Privilégier une technique non irradiante", "Doubler le temps d’exposition", "Répéter l’examen pour comparer", "Réduire la distance au tube")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("radp-b-src1", "180-01", "sante-publique", "Exposition moyenne", "single", 4,
    "Exposition moyenne aux rayonnements en France ?",
    ["≈ 4,5 mSv/an"],
    ["Naturelle", "Médicale"],
    "Dose",
    "Exposition moyenne en France ≈ 4,5 mSv/an : environ deux tiers d’origine naturelle (radon, tellurique, cosmique, interne) et environ un tiers d’origine médicale, première source artificielle ; industrie et retombées < 1 %.",
    ASN, saisie=unique("+≈ 4,5 mSv/an", "≈ 0,1 mSv/an", "≈ 50 mSv/an", "≈ 20 mSv/an")))
C(Carte("radp-b-src2", "180-01", "sante-publique", "Première source artificielle", "single", 4,
    "Première source artificielle d’exposition ?",
    ["Imagerie médicale"],
    ["Scanner", "Tiers"],
    "Source",
    "L’exposition médicale (scanner surtout) représente environ un tiers de la dose moyenne et est la première source artificielle ; les retombées et l’industrie nucléaire représentent moins de 1 %.",
    ASN, saisie=unique("+Imagerie médicale", "Centrales nucléaires", "Retombées des essais", "Téléphones portables")))
C(Carte("radp-b-src3", "180-01", "sante-publique", "Rayonnements ionisants", "single", 5,
    "Rayonnement ionisant : définition ?",
    ["Capable d’arracher des électrons"],
    ["Énergie", "Matière"],
    "Définition",
    "Un rayonnement ionisant a assez d’énergie pour ioniser la matière (arracher des électrons) : X, gamma, alpha, bêta, neutrons. Les ultrasons et l’IRM ne sont pas ionisants.",
    CIPR, saisie=unique("+Capable d’arracher des électrons", "Émis par l’IRM", "Onde sonore à haute fréquence", "Lumière visible")))
C(Carte("radp-b-src4", "180-01", "sante-publique", "Part naturelle", "single", 5,
    "Exposition naturelle : part de la dose moyenne ?",
    ["Environ deux tiers"],
    ["Radon", "Tellurique"],
    "Proportion",
    "Environ deux tiers de la dose moyenne sont d’origine naturelle, le radon en tête.",
    ASN, saisie=unique("+Environ deux tiers", "Moins de 10 %", "Environ un tiers", "La totalité")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("radp-r-def1", "180-04", "sante-publique", "Radioprotection", "multiple", 4,
    "Radioprotection : populations concernées ?",
    ["Patients", "Travailleurs", "Public"],
    ["mSv", "Limite"],
    "Définition",
    "Ensemble des règles, procédures et moyens de prévention et de surveillance visant à empêcher ou réduire les effets nocifs des rayonnements ionisants sur les personnes ; trois populations : patients (justification, optimisation, pas de limite de dose), travailleurs (20 mSv/an), public (limite 1 mSv/an hors exposition médicale).",
    ASN, saisie=multiple("+Patients", "+Travailleurs", "+Public", "Animaux d’élevage", "Matériel médical")))
C(Carte("radp-r-lim1", "180-04", "seuils", "Limites de dose", "match", 4,
    "Associer population et limite de dose annuelle",
    ["Associer"],
    ["Rayonnements", "Annuelle"],
    "Limites",
    "Public : 1 mSv/an hors exposition médicale ; travailleurs exposés : 20 mSv/an ; patients : pas de limite, principes de justification et d’optimisation.",
    ASN, saisie=appariement(("Public", "1 mSv/an"), ("Travailleur exposé", "20 mSv/an"), ("Patient", "Pas de limite"))))
C(Carte("radp-r-inf1", "180-06", "sante-publique", "Information avant examen irradiant", "multiple", 4,
    "Information du patient avant un examen irradiant ?",
    ["Bénéfice attendu", "Risque de l’examen", "Possible grossesse recherchée"],
    ["Femme", "Arrêté"],
    "Information",
    "Le patient est informé de façon adaptée du bénéfice attendu et du risque de l’examen irradiant ; toute femme en âge de procréer est interrogée sur une possible grossesse ; en cas de grossesse : dose à l’utérus estimée ; dose mentionnée dans le compte rendu (arrêté du 22 septembre 2006).",
    ASN, saisie=multiple("+Bénéfice attendu", "+Risque de l’examen", "+Possible grossesse recherchée", "Signature d’un consentement écrit", "Information réservée au médecin traitant")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("radp-s2-eff1", "180-03", "mecanismes", "Effets des rayonnements ionisants", "match", 3,
    "Associer chaque type d’effet des rayonnements à sa caractéristique.",
    ["Appariement"],
    ["Rayons", "Radioprotection"],
    "Effets",
    "Effets déterministes (réactions tissulaires) : mort cellulaire, au-delà d’un seuil, gravité croissante avec la dose (radiodermite, aplasie, cataracte). Effets stochastiques (cancers, effets héréditaires) : probabilité proportionnelle à la dose mais gravité indépendante, modèle linéaire sans seuil. Les examens diagnostiques usuels délivrent des doses bien inférieures aux seuils déterministes.",
    CIPR, saisie=appariement(("Déterministe", "Seuil et gravité croissante"), ("Stochastique", "Probabilité liée à la dose"), ("Radiodermite", "Réaction tissulaire"))))
C(Carte("radp-s2-src1", "180-01", "sante-publique", "Sources des rayonnements ionisants", "truefalse", 2,
    "Sources d’exposition aux rayonnements ionisants en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rayons", "Exposition"],
    "Sources",
    "Un rayonnement ionisant a assez d’énergie pour ioniser la matière (X, γ, α, β, neutrons). Exposition moyenne : sources naturelles majoritaires (radon, principale source naturelle, rayonnement tellurique et cosmique) ; l’imagerie médicale est la première source artificielle ; l’industrie nucléaire et les retombées représentent moins de 1 %.",
    ASN, saisie=vrai_faux("V Radon : principale source naturelle | Radon : source négligeable", "V Médical : 1re source artificielle | Nucléaire : 1re source artificielle", "V Industrie nucléaire < 1 % | Industrie nucléaire > 50 %")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("radp-u2-uni1", "180-02", "mecanismes", "Unités en radioprotection", "match", 2,
    "Associer chaque unité à la grandeur mesurée.",
    ["Appariement"],
    ["Rayonnement", "Mesure"],
    "Unités",
    "Becquerel (Bq) : activité, une désintégration par seconde. Gray (Gy) : dose absorbée, utilisée pour les effets déterministes. Sievert (Sv) : dose efficace, pondérée par le type de rayonnement et en plus par la radiosensibilité des tissus, utilisée pour le risque stochastique. Radiographie thoracique ≈ 0,02 mSv ; scanner thoracique ≈ 10 mSv, soit environ 500 radiographies thoraciques.",
    ASN, saisie=appariement(("Becquerel", "Activité"), ("Gray", "Dose absorbée"), ("Sievert", "Dose efficace"))))
C(Carte("radp-u2-pri1", "180-05", "methodologie", "Principes de radioprotection", "match", 2,
    "Associer chaque principe de radioprotection à sa définition.",
    ["Appariement"],
    ["Patient", "Rayonnement"],
    "Trois principes",
    "Trois principes (Code de la santé publique) : justification (un examen irradiant n’est fait que si le bénéfice attendu dépasse le risque ; préférer un examen non irradiant s’il répond à la question), optimisation (dose aussi basse que raisonnablement possible, ALARA ; niveaux de référence diagnostiques établis pour chaque examen courant), limitation des doses (travailleurs et public, pas pour le patient).",
    ASN, saisie=appariement(("Justification", "Bénéfice supérieur au risque"), ("Optimisation", "ALARA"), ("Limitation", "Plafonds pour travailleurs et public"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("radp-d3-lim1", "180-05", "sante-publique", "Limites de dose", "match", 2,
    "Population et limite de dose efficace annuelle : appariez.",
    ["Appariement"],
    ["Rayonnements", "Dose"],
    "Limites",
    "Principes de radioprotection : justification, optimisation (ALARA, niveaux de référence diagnostiques), limitation des doses (ne s’applique pas aux patients) ; limites de dose efficace annuelle : public 1 mSv, travailleur exposé catégorie A 20 mSv ; femme enceinte travailleuse : 1 mSv à l’enfant à naître pendant la grossesse.",
    ASN, saisie=appariement(("Public", "1 mSv"), ("Travailleur exposé", "20 mSv"), ("Patient", "Pas de limite"))))
C(Carte("radp-d3-ala1", "180-04", "sante-publique", "Radioprotection : moyens", "multiple", 2,
    "Radioprotection du travailleur : moyens de réduire l’exposition ?",
    ["Réduire le temps d’exposition", "Augmenter la distance à la source", "Interposer un écran plombé"],
    ["Rayonnements", "Travail"],
    "Moyens",
    "La radioprotection protège l’homme et l’environnement des effets des rayonnements ionisants (patients, travailleurs, public) ; principes pratiques de protection externe : réduire le temps d’exposition, augmenter la distance à la source (dose inversement proportionnelle au carré de la distance), interposer des écrans (tablier plombé) ; dosimétrie.",
    ASN, saisie=multiple("+Réduire le temps d’exposition", "+Augmenter la distance à la source", "+Interposer un écran plombé", "Augmenter la dose par cliché", "Se rapprocher de la source")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("radp-j3-def1", "180-04", "sante-publique", "Radioprotection : définition", "truefalse", 2,
    "Radioprotection : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rayons", "Dose"],
    "Radioprotection",
    "La radioprotection est l’ensemble des règles, procédures et moyens de prévention et de surveillance visant à empêcher ou réduire les effets nocifs des rayonnements ionisants sur les personnes et l’environnement ; trois populations : patients, travailleurs, public (limite 1 mSv/an hors exposition médicale) ; protection externe : temps, distance (dose inversement proportionnelle au carré de la distance), écran.",
    ASN, saisie=vrai_faux("V Protège patients, travailleurs et public | Protège les travailleurs, pas les patients", "V Dose inversement proportionnelle au carré de la distance | Dose proportionnelle à la distance", "F Limite du public : 20 mSv/an | Limite du public : 1 mSv/an")))
C(Carte("radp-j3-pr1", "180-05", "sante-publique", "Principes de radioprotection", "match", 2,
    "Associer chaque principe à sa mise en œuvre",
    ["Appariement"],
    ["Rayons", "Patient"],
    "Principes",
    "Principes (Code de la santé publique) : justification (un examen irradiant n’est fait que si le bénéfice attendu dépasse le risque ; préférer un examen non irradiant s’il répond à la question), optimisation (ALARA : dose aussi basse que raisonnablement possible, comparaison aux niveaux de référence diagnostiques), limitation (travailleurs ; 1 mSv à l’enfant à naître de la femme enceinte travailleuse).",
    ASN, saisie=appariement(("Justification", "Bénéfice attendu supérieur au risque"), ("Optimisation", "Niveaux de référence diagnostiques"), ("Limitation", "Plafond de dose des travailleurs"))))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-180-01", "180-06", "sante-publique", "Radioprotection", "unique", 4,
    "Scanner injecté chez une mère qui donne le sein : que conseiller ?",
    ["Ne rien changer"],
    ["Passage minime", "Iode ou gadolinium"],
    "Santé publique",
    "Allaitement possible après contraste iodé ou gadoliné.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Ne rien changer", "Sevrage définitif", "Arrêt de 7 jours", "Lait jeté pendant 1 mois")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-180-02", "180-06", "methodologie", "Radioprotection", "unique", 6,
    "Femme enceinte irradiée par erreur lors d’une radio du thorax : que conclure ?",
    ["Risque fœtal négligeable"],
    ["Dose utérine < 0,01 mGy", "Seuil d’alerte : 100 mGy"],
    "Méthode",
    "Rassurer et calculer la dose avec le radiophysicien si abdomen exposé.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Risque fœtal négligeable", "IVG recommandée", "Amniocentèse nécessaire", "Malformation probable")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-180-03", "180-02", "seuils", "Radioprotection", "unique", 7,
    "Radiographie de thorax : quelle dose efficace ?",
    ["≈ 0,05 mSv"],
    ["Quelques jours d’exposition naturelle", "Très faible"],
    "Repère",
    "Irradiation naturelle : ≈ 3 mSv par an.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+≈ 0,05 mSv", "≈ 5 mSv", "≈ 20 mSv", "≈ 100 mSv")))
C(Carte("v70-180-04", "180-03", "complications", "Radioprotection", "unique", 7,
    "Irradiation : quel organe fait craindre une cataracte ?",
    ["Cristallin"],
    ["Radiologue interventionnel", "Lunettes plombées"],
    "Anatomie",
    "Limite : 20 mSv par an.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+Cristallin", "Conjonctive", "Rétine", "Sclère")))
C(Carte("v71-180-01", "180-05", "medicaments", "Accident nucléaire", "unique", 5,
    "Rejet d’iode radioactif après un accident nucléaire : quel comprimé protège la thyroïde ?",
    ["Iodure de potassium"],
    ["Sur consigne du préfet", "Le plus tôt possible"],
    "Comprimé",
    "L’iode stable sature la thyroïde : 130 mg chez l’adulte, pris dans l’heure qui précède ou au plus tard dans les 24 heures.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Iodure de potassium", "Bleu de Prusse", "Lévothyroxine", "Carbimazole")))
C(Carte("v71-180-02", "180-04", "sante-publique", "Distance et rayons", "unique", 6,
    "Reculer de un à deux mètres d’une source : que devient la dose ?",
    ["Elle est divisée par quatre"],
    ["Carré de la distance", "Travailleur"],
    "Dose",
    "Temps court, distance, écran : trois moyens simples qui se cumulent.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Elle est divisée par quatre", "Elle est divisée par deux", "Elle ne change pas", "Elle double")))
C(Carte("v71-180-03", "180-04", "sante-publique", "Protéger des rayons", "unique", 3,
    "Médecine nucléaire, bloc et réacteurs : quelle discipline limite les effets des rayonnements ?",
    ["Radioprotection"],
    ["Justifier, optimiser, limiter", "ASNR"],
    "Discipline",
    "Elle protège les patients, les travailleurs, le public et l’environnement.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Radioprotection", "Radiothérapie", "Radiosensibilité", "Matériovigilance")))
C(Carte("v71-180-04", "180-04", "mecanismes", "Distance et dose", "unique", 5,
    "Que vaut la dose quand on double la distance à une source ?",
    ["Quatre fois moins"],
    ["Inverse du carré", "Un pas en arrière"],
    "Dose",
    "À trois fois la distance, elle est divisée par neuf.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Quatre fois moins", "Deux fois moins", "Dix fois moins", "Autant")))
C(Carte("v71-180-05", "180-04", "sante-publique", "Discipline des rayons", "unique", 3,
    "Comment appelle-t-on la protection contre les rayonnements ionisants ?",
    ["Radioprotection"],
    ["Justifier, optimiser, limiter", "Temps, distance, écran"],
    "Discipline",
    "La limitation des doses ne s’applique pas aux patients.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Radioprotection", "Radiothérapie", "Dosimétrie", "Radiologie")))
C(Carte("v71-180-06", "180-04", "mecanismes", "Deux fois plus loin", "unique", 3,
    "Quelle loi relie dose de rayons et distance ?",
    ["Inverse du carré"],
    ["Quatre fois moins à double distance", "S’éloigner"],
    "Loi",
    "Temps, distance et écran : les trois moyens de protection.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Inverse du carré", "Proportionnelle", "Logarithme", "Double exponentielle")))
C(Carte("v71-180-07", "180-05", "sante-publique", "Écho ou IRM d’abord ?", "unique", 3,
    "Radioprotection : comment appliquer la justification devant deux examens équivalents ?",
    ["Privilégier une technique non irradiante"],
    ["Échographie ou IRM", "Femme enceinte"],
    "Consigne",
    "Vient ensuite l’optimisation de la dose.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Privilégier une technique non irradiante", "Choisir le scanner le plus rapide", "Répéter à faible dose", "Alterner deux appareils")))
C(Carte("v71-180-08", "180-05", "medicaments", "Une pastille contre un nuage", "unique", 3,
    "Accident de centrale : quel médicament sature la thyroïde ?",
    ["Iodure de potassium"],
    ["Dans les heures avant ou après", "Enfants prioritaires"],
    "Médicament",
    "L’idéal est une prise une heure avant l’exposition.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Iodure de potassium", "Bleu de Prusse", "Lévothyroxine", "Carbonate de lithium")))
C(Carte("v71-180-09", "180-06", "imagerie", "Deux sigles sur le compte rendu", "unique", 2,
    "IDSV et PDL sur un compte rendu de scanner : que renseignent-ils ?",
    ["Dose délivrée"],
    ["Mention obligatoire", "mGy et mGy·cm"],
    "Information",
    "Ils permettent d’estimer l’exposition du patient.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Dose délivrée", "Qualité du contraste", "Durée de l’examen", "Épaisseur des coupes")))
C(Carte("v71-180-10", "180-06", "prises-en-charge", "Le biberon peut attendre", "unique", 2,
    "Produit iodé et lait maternel : quelle conduite pour les tétées ?",
    ["Ne rien changer"],
    ["Passage infime", "Même règle pour le gadolinium macrocyclique"],
    "Conduite",
    "Moins de 1 % de la dose passe dans le lait.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Ne rien changer", "Suspendre une semaine", "Jeter le lait deux jours", "Sevrer l’enfant")))
C(Carte("v71-180-11", "180-06", "complications", "Moins qu’un vol transatlantique", "unique", 2,
    "Radiographie pulmonaire à 6 SA, grossesse ignorée : que répondre à la mère inquiète ?",
    ["Risque fœtal négligeable"],
    ["Moins de 0,01 mGy à l’utérus", "Seuil à 100 mGy"],
    "Réponse",
    "On est très loin du seuil d’inquiétude.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Risque fœtal négligeable", "Interruption à discuter", "Amniocentèse nécessaire", "Malformation probable")))
C(Carte("v71-180-12", "180-02", "seuils", "Quelques années de soleil et de roches", "unique", 2,
    "TDM de l’abdomen et du pelvis : quel équivalent de dose ?",
    ["≈ 10 mSv"],
    ["Environ trois ans de rayonnement naturel", "Protocole à optimiser"],
    "Dose",
    "L’irradiation naturelle annuelle est d’environ 3 mSv.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+≈ 10 mSv", "≈ 0,1 mSv", "≈ 100 mSv", "≈ 1 Sv")))
C(Carte("v71-180-13", "180-02", "mecanismes", "Un joule quelque part", "unique", 2,
    "Que quantifie une dose absorbée, exprimée en gray ?",
    ["Énergie déposée par kilogramme"],
    ["Un joule", "Indépendante du type de tissu"],
    "Grandeur",
    "Le sievert tient compte du rayonnement et de l’organe.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+Énergie déposée par kilogramme", "Risque de cancer induit", "Nombre de désintégrations", "Tension du tube")))
C(Carte("v71-180-14", "180-02", "seuils", "Moins qu’un vol transatlantique", "unique", 2,
    "Cliché du thorax de face : quelle exposition pour le patient ?",
    ["≈ 0,05 mSv"],
    ["Quelques jours d’irradiation naturelle", "Comparable à un vol long"],
    "Exposition",
    "Cela équivaut à quelques jours d’exposition naturelle.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+≈ 0,05 mSv", "≈ 5 mSv", "≈ 10 mSv", "≈ 50 mSv")))
C(Carte("v71-180-15", "180-03", "complications", "Un effet au hasard", "unique", 1,
    "Quel dommage des rayons peut survenir des décennies après une faible dose ?",
    ["Cancer radio-induit"],
    ["Aucune dose seuil admise", "Latence de 10 à 40 ans"],
    "Effet",
    "Le principe ALARA découle de cette absence de seuil.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+Cancer radio-induit", "Radiodermite aiguë", "Cataracte précoce", "Aplasie médullaire")))
C(Carte("v71-180-16", "180-03", "mecanismes", "Brûlé par les rayons", "unique", 2,
    "Radiodermite et stérilité : dans quelle condition ces effets apparaissent-ils ?",
    ["Au-delà d’un seuil de dose"],
    ["Gravité croissante ensuite", "Cellules tuées en masse"],
    "Condition",
    "Leur délai d’apparition est souvent court.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+Au-delà d’un seuil de dose", "Dès la moindre exposition", "Au hasard chez un sujet", "Après plusieurs générations")))
C(Carte("v71-180-17", "180-03", "mecanismes", "Plus de rayons, et alors ?", "unique", 2,
    "Effet stochastique : que change une dose plus forte ?",
    ["Augmente la probabilité"],
    ["Gravité indépendante", "Relation linéaire sans seuil"],
    "Effet de la dose",
    "Un cancer dû à 10 mSv n’est pas moins grave qu’un autre.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+Augmente la probabilité", "Augmente la gravité", "Supprime la latence", "Ne change rien")))
C(Carte("v71-180-18", "180-03", "seuils", "Rassurer avec un chiffre", "unique", 2,
    "Scanner fait en ignorant la grossesse : à partir de quelle dose s’alarmer ?",
    ["Environ 100 mGy"],
    ["Dose à l’utérus", "Rarement atteinte en diagnostic"],
    "Seuil",
    "Un scanner du pelvis délivre environ 10 à 25 mGy.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+Environ 100 mGy", "Environ 1 mGy", "Environ 5 mGy", "Environ 1 000 mGy")))
C(Carte("v71-180-19", "180-03", "complications", "Des lunettes au plomb", "unique", 1,
    "Radiologue interventionnel : quelle partie de l’œil protéger par des lunettes plombées ?",
    ["Cristallin"],
    ["Limite de 20 mSv par an", "Opacification progressive"],
    "Structure",
    "La cataracte postérieure sous-capsulaire en est la lésion typique.",
    ("CIPR · Publication 103, recommandations 2007 de la Commission internationale de protection radiologique", "https://www.icrp.org"), saisie=unique("+Cristallin", "Cornée", "Rétine", "Glande lacrymale")))
C(Carte("v71-180-20", "180-04", "prises-en-charge", "Un pas en arrière", "unique", 2,
    "Radioprotection du travailleur : quel effet a un éloignement de deux mètres au lieu d’un ?",
    ["Une dose divisée par quatre"],
    ["Inverse du carré", "Source ponctuelle"],
    "Effet",
    "Réduire le temps et interposer un écran complètent la mesure.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Une dose divisée par quatre", "Une dose divisée par deux", "Une dose inchangée", "Une dose doublée")))
C(Carte("v71-180-21", "180-04", "prises-en-charge", "Le tablier du bloc", "unique", 1,
    "Radioprotection du travailleur : que place-t-on entre la source et lui ?",
    ["Un écran plombé"],
    ["Tablier, paravent", "Rayonnement diffusé"],
    "Protection",
    "Distance et temps sont les deux autres leviers.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Un écran plombé", "Un rideau de coton", "Un champ stérile", "Un masque chirurgical")))
C(Carte("v71-180-22", "180-04", "prises-en-charge", "Moins de scopie", "unique", 1,
    "Radioprotection : quel levier, avec la distance et l’écran ?",
    ["Réduire le temps d’exposition"],
    ["Dose proportionnelle", "Scopie pulsée"],
    "Levier",
    "Le dosimètre vérifie ensuite la dose reçue.",
    ("Autorité de sûreté nucléaire et de radioprotection · Radioprotection des patients", "https://www.asnr.fr"), saisie=unique("+Réduire le temps d’exposition", "Augmenter l’intensité", "Fermer les yeux", "Boire davantage")))
