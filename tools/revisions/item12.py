"""Item 12 · Violences sexuelles."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CP = ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr")
HAS_VC = ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr")
CNOM = ("Ordre des médecins · Signalement et certificats", "https://www.conseil-national.medecin.fr")
MIPROF = ("MIPROF · Violences faites aux femmes, chiffres clés", "https://arretonslesviolences.gouv.fr")
CNS = ("CNS-ANRS · Recommandations de prise en charge VIH, traitement post-exposition", "https://cns.sante.fr")
OMS = ("OMS · Mutilations sexuelles féminines", "https://www.who.int")
SFML = ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr")

LOT = Lot(items=[12], theme={12: "prevention"}, icone={12: "shield"}, etiquette={12: "Violences sexuelles"})
C = LOT.cartes.append

C(Carte("vsx-def", "12-01", "sante-publique", "Viol et agression sexuelle", "sort", 2,
    "Range chaque acte non consenti : viol ou agression sexuelle ?",
    ["Viol : pénétration ou acte bucco-génital"],
    ["Code pénal", "Crime ou délit"],
    "Pénétration",
    "Viol : tout acte de pénétration sexuelle, de quelque nature qu’il soit, ou tout acte bucco-génital, imposé à autrui (crime, 15 ans de réclusion). Agression sexuelle : atteinte sexuelle sans pénétration (délit). Harcèlement sexuel et exhibition sont d’autres violences sexuelles.",
    CP, saisie=tri("Viol", "Agression sexuelle", a=["Pénétration digitale vaginale", "Acte bucco-génital imposé"],
                   b=["Attouchement des seins", "Baiser forcé"])))
C(Carte("vsx-consent", "12-01", "sante-publique", "Consentement", "truefalse", 2,
    "Vrai ou faux sur le consentement à un acte sexuel",
    ["Ni le silence ni la sidération ne valent consentement"],
    ["Libre et éclairé", "Révocable"],
    "Consentement",
    "Le consentement doit être libre et éclairé, spécifique, préalable et révocable ; il ne se déduit pas du silence ni de l’absence de résistance (sidération). La loi de 2025 a fait du non-consentement le cœur de la définition ; l’ancienne formulation visait la violence, la contrainte, la menace ou la surprise. Avant 15 ans, toute pénétration par un majeur ayant au moins 5 ans de plus est un viol.",
    CP, saisie=vrai_faux("V Une victime sidérée n’a pas consenti | Une victime sidérée a consenti faute d’avoir résisté", "V Le consentement peut être retiré à tout moment | Le consentement donné ne peut plus être retiré",
                         "F Le mariage vaut consentement | Le mariage ne vaut pas consentement", "V Une personne sous l’effet de substances ne peut consentir librement | Une personne sous l’effet de substances peut consentir librement")))
C(Carte("vsx-epi", "12-02", "sante-publique", "Épidémiologie des violences sexuelles", "truefalse", 4,
    "Vrai ou faux sur les violences sexuelles en France",
    ["Agresseur connu dans la grande majorité des cas"],
    ["Enquêtes de victimation", "Chiffres nationaux"],
    "Connu",
    "Environ 90 000 à 100 000 femmes majeures déclarent chaque année un viol ou une tentative ; l’agresseur est connu de la victime dans environ 9 cas sur 10, souvent le conjoint ou l’ex-conjoint ; moins d’une victime sur dix porte plainte.",
    MIPROF, saisie=vrai_faux("V L’agresseur est le plus souvent connu de la victime | L’agresseur est le plus souvent un inconnu", "V Moins d’une victime sur dix porte plainte | La majorité des victimes porte plainte",
                             "F Les agresseurs sont surtout des inconnus | Les agresseurs sont surtout des proches", "V Les femmes sont majoritairement victimes | Les hommes sont majoritairement victimes")))
C(Carte("vsx-loi", "12-03", "sante-publique", "Dérogations au secret", "match", 3,
    "Associe chaque victime à la règle de signalement",
    ["Mineur : signalement sans accord"],
    ["Article 226-14 du Code pénal", "Majeur : accord en règle générale"],
    "Accord",
    "Mineur ou personne vulnérable : signalement au procureur possible sans accord. Majeur : accord de la victime requis en règle générale. Violences conjugales : signalement sans accord possible si danger immédiat et emprise (loi de 2020), en informant la victime. Le médecin qui signale de bonne foi ne peut être sanctionné.",
    CP, saisie=appariement(("Mineure de 14 ans", "Signalement sans accord"), ("Majeure capable, sans danger immédiat", "Accord de la victime requis"),
                           ("Conjointe sous emprise en danger immédiat", "Signalement sans accord, victime informée"))))
C(Carte("vsx-conj", "12-04", "maladies", "Violences sexuelles dans le couple", "truefalse", 2,
    "Vrai ou faux sur les violences sexuelles conjugales",
    ["Le viol conjugal est un viol aggravé"],
    ["Emprise", "Repérage systématique"],
    "Couple",
    "Le viol entre conjoints est reconnu et la qualité de conjoint est une circonstance aggravante. Les violences sexuelles s’intègrent souvent dans un cycle de violences physiques, psychologiques et économiques avec emprise. La HAS recommande un repérage systématique, même sans signe d’appel.",
    HAS_VC, saisie=vrai_faux("V Le statut de conjoint aggrave la peine | Le statut de conjoint atténue la peine", "V Le repérage est systématique, même sans signe d’appel | Le repérage se limite aux patientes avec des signes d’appel",
                             "F Le mariage exclut la qualification de viol | Le viol entre époux est reconnu par la loi", "V L’emprise explique l’absence de départ | L’emprise ne joue pas de rôle dans l’absence de départ")))
C(Carte("vsx-conj2", "12-04", "signes", "Signes d’alerte de violences conjugales", "multi", 2,
    "Signes devant faire évoquer des violences conjugales ?",
    ["Lésions inexpliquées, consultations répétées, conjoint omniprésent"],
    ["Grossesse : période à risque", "Poser la question"],
    "Repérage",
    "Signes d’alerte : lésions mal expliquées, consultations répétées pour plaintes vagues, troubles psychiques, IST ou IVG répétées, conjoint qui répond à la place de la patiente, retard aux soins, début ou aggravation pendant la grossesse.",
    HAS_VC, saisie=multiple("+Ecchymoses d’âges différents", "+Conjoint qui répond à sa place", "+IVG répétées", "+Plaintes somatiques répétées", "Consultation annuelle de contraception", "Couple consultant ensemble sereinement")))
C(Carte("vsx-signal", "12-05", "sante-publique", "Signalement et réquisition", "match", 2,
    "Associe chaque acte à sa définition",
    ["Réquisition : demande d’une autorité judiciaire"],
    ["Procureur de la République", "Certificat descriptif"],
    "Justice",
    "Signalement : écrit du médecin au procureur de la République portant à sa connaissance des faits graves. Réquisition : demande écrite d’un officier de police judiciaire ou d’un magistrat de réaliser un acte médical (examen, prélèvements) ; le médecin requis doit y déférer. Information préoccupante : transmission à la CRIP du département pour un mineur en danger.",
    CNOM, saisie=appariement(("Écrit du médecin au procureur", "Signalement"), ("Demande d’examen par un officier de police judiciaire", "Réquisition"),
                             ("Mineur en risque de danger, sans urgence", "Information préoccupante à la CRIP"))))
C(Carte("vsx-signal2", "12-06", "prises-en-charge", "Situations de signalement", "multi", 2,
    "Situations justifiant un signalement au procureur ?",
    ["Mineur victime, personne vulnérable, danger immédiat avec emprise"],
    ["Article 226-14", "Danger grave et immédiat : procureur"],
    "Signaler",
    "Signalement judiciaire : violences sexuelles sur mineur, sur personne hors d’état de se protéger (âge, handicap, maladie, grossesse), ou violences conjugales avec danger immédiat et emprise. Chez le majeur capable sans danger immédiat : informer, orienter, certificat, accord avant tout signalement.",
    CP, saisie=multiple("+Viol d’une adolescente de 13 ans", "+Agression d’une personne handicapée vulnérable", "+Femme sous emprise menacée de mort",
                        "Majeure capable refusant la démarche, sans danger immédiat", "Dispute verbale entre adultes sans violence")))
C(Carte("vsx-obj", "12-07", "prises-en-charge", "Objectifs de la prise en charge", "multi", 2,
    "Objectifs de la prise en charge d’une victime d’agression sexuelle ?",
    ["Soigner, prévenir IST et grossesse, constater, soutenir"],
    ["Urgence médico-légale", "Unité médico-judiciaire"],
    "Quatre objectifs",
    "Objectifs : soins des lésions, prévention des IST et de la grossesse, constatations médico-légales et prélèvements pour la preuve, soutien psychologique et prévention du stress post-traumatique, orientation sociale et juridique (UMJ, associations), certificat.",
    SFML, saisie=multiple("+Prévenir une grossesse", "+Prévenir les IST", "+Recueillir des preuves", "+Soutien psychologique", "Obtenir des aveux de l’agresseur", "Confronter la victime à l’agresseur")))
C(Carte("vsx-exam", "12-08", "prises-en-charge", "Examen d’une victime", "order", 3,
    "Ordonne la consultation d’une victime récente d’agression sexuelle",
    ["Accueil, consentement, récit, examen, prélèvements, certificat"],
    ["Consentement à chaque étape", "Schéma des lésions"],
    "Étapes",
    "Accueil bienveillant, consentement éclairé, entretien (circonstances, actes, préservatif, toilette, dernier rapport consenti, antécédents), examen général puis génital et anal avec schéma et photographies, prélèvements médico-légaux, traitements préventifs, certificat descriptif avec ITT.",
    SFML, saisie=ordre("Accueil et consentement", "Recueil du récit", "Examen général puis génital", "Prélèvements", "Traitements préventifs", "Certificat descriptif")))
C(Carte("vsx-prelev", "12-08", "biologie", "Prélèvements médico-légaux", "truefalse", 3,
    "Vrai ou faux sur les prélèvements après agression sexuelle",
    ["Idéalement avant toute toilette, dans les 72 h"],
    ["ADN", "Toxicologie si soumission chimique"],
    "Preuves",
    "Les prélèvements à visée ADN (vaginaux, anaux, buccaux, cutanés selon les faits) sont faits idéalement avant toute toilette et dans les 72 h ; ils peuvent être conservés en attente d’une plainte. Sang et urines rapidement si soumission chimique suspectée ; cheveux plus tard.",
    SFML, saisie=vrai_faux("V Les prélèvements se font idéalement dans les 72 heures | Les prélèvements se font idéalement après une semaine", "V Ils peuvent être conservés sans plainte immédiate | Ils sont détruits en l’absence de plainte immédiate",
                           "F Une toilette rend l’examen inutile | Une toilette ne rend pas l’examen inutile", "V Les urines servent à rechercher une soumission chimique | Les urines sont inutiles à l’enquête")))
C(Carte("vsx-risque", "12-09", "complications", "Risques médicaux après agression", "multi", 2,
    "Risques médicaux à prévenir en urgence après un viol ?",
    ["Grossesse, VIH, hépatite B, IST bactériennes, stress aigu"],
    ["Délais courts", "Soumission chimique"],
    "Urgence",
    "Risques : grossesse, transmission du VIH, de l’hépatite B, de la syphilis, de Chlamydia et du gonocoque, lésions traumatiques, soumission chimique, état de stress aigu et risque suicidaire.",
    CNS, saisie=multiple("+Grossesse", "+Infection par le VIH", "+Hépatite B", "+Risque suicidaire", "Rubéole congénitale immédiate", "Varicelle")))
C(Carte("vsx-soumission", "12-09", "biologie", "Soumission chimique", "multi", 3,
    "Éléments évocateurs de soumission chimique ?",
    ["Amnésie, somnolence brutale, réveil dans un lieu inconnu"],
    ["GHB, benzodiazépines", "Prélèvements sang et urines rapides"],
    "Souvenirs",
    "Soumission chimique : amnésie lacunaire, somnolence ou malaise brutal après une boisson, réveil désorienté ou dénudé. Prélever sang et urines au plus vite (GHB éliminé en quelques heures), puis cheveux 4 à 6 semaines plus tard.",
    SFML, saisie=multiple("+Amnésie lacunaire", "+Somnolence brutale après une boisson", "+Réveil dans un lieu inconnu", "Souvenir précis de la soirée", "Ivresse volontaire reconnue")))
C(Carte("vsx-lesions", "12-10", "signes", "Lésions associées", "sort", 3,
    "Range chaque manifestation : lésion tégumentaire ou retentissement psychique ?",
    ["Tégumentaire : ecchymoses de préhension ; psychique : sidération"],
    ["Absence de lésion fréquente", "Certificat descriptif"],
    "Corps et psyché",
    "L’examen est souvent normal : l’absence de lésion n’exclut pas l’agression. Lésions tégumentaires : ecchymoses de préhension (bras, cuisses), griffures, morsures, lésions de défense. Retentissement psychique : sidération, dissociation, état de stress aigu puis post-traumatique, dépression.",
    SFML, saisie=tri("Lésion tégumentaire", "Retentissement psychique", a=["Ecchymoses de préhension des bras", "Morsure", "Griffures du cou"],
                     b=["Sidération", "Dissociation", "Reviviscences"])))
C(Carte("vsx-msf", "12-11", "maladies", "Mutilations sexuelles féminines", "match", 3,
    "Associe chaque type de mutilation (OMS) à sa description",
    ["Type III : infibulation"],
    ["Crime en France", "Chirurgie réparatrice remboursée"],
    "Classification OMS",
    "OMS : type I, ablation partielle ou totale du gland clitoridien ; type II, ablation du clitoris et des petites lèvres ; type III, infibulation (rétrécissement de l’orifice vaginal) ; type IV, autres atteintes. Ce sont des crimes en France ; signaler une mineure menacée. La chirurgie réparatrice est prise en charge.",
    OMS, saisie=appariement(("Type I", "Ablation du gland clitoridien"), ("Type II", "Clitoris et petites lèvres"), ("Type III", "Infibulation"), ("Type IV", "Autres atteintes"))))
C(Carte("vsx-urg", "12-12", "medicaments", "Traitements d’urgence après un viol", "match", 2,
    "Associe chaque risque au traitement d’urgence",
    ["VIH : traitement post-exposition"],
    ["Délais à respecter", "Prise en charge à 100 %"],
    "Prévention",
    "Grossesse : contraception d’urgence (lévonorgestrel, ulipristal ou DIU au cuivre). VIH : traitement post-exposition dans les 48 h, idéalement dans les 4 h, pour 28 jours. Hépatite B : vaccination ± immunoglobulines. IST bactériennes : antibioprophylaxie ou dépistage différé. Tétanos selon les plaies.",
    CNS, saisie=appariement(("Grossesse", "Contraception d’urgence"), ("VIH", "Traitement post-exposition"), ("Hépatite B non vacciné", "Vaccination et immunoglobulines")),
    precisions=[P("Délai maximal pour débuter le traitement post-exposition VIH ?", ["48 heures", "48 h"])]))
C(Carte("vsx-urg2", "12-12", "prises-en-charge", "Suivi après agression sexuelle", "multi", 3,
    "Éléments du suivi après une agression sexuelle ?",
    ["Sérologies de contrôle, suivi psychologique, test de grossesse"],
    ["Calendrier infectieux", "Soutien extérieur"],
    "Suivi",
    "Suivi : sérologies VIH, VHB, VHC, syphilis initiales puis de contrôle (6 semaines et 3 mois), test de grossesse, tolérance du traitement post-exposition, suivi psychologique (repérage du stress post-traumatique), accompagnement juridique et associatif.",
    CNS, saisie=multiple("+Sérologies de contrôle", "+Test de grossesse", "+Suivi psychologique", "+Orientation vers une association d’aide", "Arrêt du suivi dès la sortie des urgences", "Confrontation avec l’agresseur")))

LOT.combos += [
    ("Loi", ["vsx-def", "vsx-consent", "vsx-loi", "vsx-signal", "vsx-signal2"]),
    ("Urgence", ["vsx-obj", "vsx-exam", "vsx-prelev", "vsx-urg", "vsx-risque"]),
]

# --- variantes 2026-12 ---
C(Carte("vsx-v-signal", "012-06", "prises-en-charge", "Signalement des violences", "truefalse", 6,
    "Signalement au procureur de violences : vrai ou faux ?",
    ["Possible sans accord pour un mineur ou une personne vulnérable"],
    ["Article 226-14", "Danger immédiat", "Emprise"],
    "Dérogation au secret",
    "L’article 226-14 du Code pénal autorise le médecin à signaler sans l’accord de la victime les violences sur mineur ou sur personne hors d’état de se protéger. Depuis 2020, il peut aussi signaler des violences conjugales sans accord si la vie de la victime est en danger immédiat et qu’elle est sous emprise. Le médecin de bonne foi ne peut pas être sanctionné.",
    CP, saisie=vrai_faux("V Un mineur victime peut être signalé sans son accord | Un mineur victime ne peut être signalé qu’avec son accord",
                         "V Le signalement de bonne foi ne peut pas être sanctionné | Le signalement de bonne foi expose à une sanction disciplinaire",
                         "F Une victime majeure capable sans danger immédiat est signalée sans accord | Une victime majeure capable sans danger immédiat n’est pas signalée sans accord",
                         "F L’emprise empêche tout signalement | L’emprise avec danger immédiat permet le signalement")))
C(Carte("vsx-w-sig-min", "012-06", "methodologie", "Signalement judiciaire", "single", 6,
    "Violences sexuelles sur mineur : accord nécessaire pour signaler au procureur ?",
    ["Non"],
    ["Dérogation", "Secret", "Protection"],
    "Mineur",
    "Article 226-14 du Code pénal : le médecin peut signaler au procureur, sans accord, les sévices sur un mineur ou une personne vulnérable ; pour un majeur, accord requis sauf violences conjugales avec danger immédiat et emprise. Aucune sanction disciplinaire pour un signalement de bonne foi.",
    CP, saisie=unique("+Non", "Oui, celui de l’enfant", "Oui, celui des deux parents", "Non, sauf après 15 ans")))
C(Carte("vsx-w-sig-maj", "012-06", "methodologie", "Signalement judiciaire", "single", 6,
    "Femme majeure, viol conjugal, danger immédiat et emprise : signalement possible sans accord ?",
    ["Oui"],
    ["Loi de 2020", "Dérogation", "Procureur"],
    "Exception au secret",
    "Depuis 2020, le médecin peut signaler sans accord des violences conjugales mettant la vie de la victime en danger immédiat lorsqu’elle est sous emprise ; il doit s’efforcer d’obtenir son accord et l’informer du signalement.",
    CP, saisie=unique("+Oui", "Non, secret absolu", "Non, il faut une plainte de la victime", "Oui, si elle a un enfant mineur")))
C(Carte("vsx-w-sig-dest", "012-06", "methodologie", "Signalement judiciaire", "single", 6,
    "Signalement judiciaire d’une maltraitance sexuelle : destinataire ?",
    ["Procureur de la République"],
    ["Parquet", "Justice", "Écrit"],
    "Autorité judiciaire",
    "Signalement : écrit adressé au procureur de la République (danger grave ou immédiat). Information préoccupante : adressée à la CRIP du conseil départemental (enfant en danger ou en risque). Ne pas désigner d’auteur, rapporter les dires entre guillemets.",
    CNOM, saisie=unique("+Procureur de la République", "Conseil départemental de l’Ordre", "Médecin scolaire", "Commissariat le plus proche du domicile")))
C(Carte("vsx-w-risq-tpe", "012-09", "prises-en-charge", "Risques médicaux", "single", 6,
    "Après un viol : délai maximal pour débuter un TPE VIH ?",
    ["48 heures"],
    ["Post-exposition", "Antirétroviral", "Urgence"],
    "Fenêtre d’efficacité",
    "Risques médicaux après viol : VIH (TPE idéalement < 4 h, au plus tard 48 h), VHB (sérovaccination), autres IST (traitement présomptif), grossesse (contraception d’urgence), lésions traumatiques, psychotraumatisme.",
    CNS, saisie=unique("+48 heures", "7 jours", "1 mois", "2 heures")))
C(Carte("vsx-w-risq-grss", "012-09", "medicaments", "Risques médicaux", "single", 6,
    "Après un viol, à J4 : contraception d’urgence orale possible ?",
    ["Ulipristal"],
    ["Pilule", "Cinq jours", "Grossesse"],
    "Délai prolongé",
    "Contraception d’urgence : lévonorgestrel jusqu’à 72 h, ulipristal acétate jusqu’à 120 h, DIU au cuivre jusqu’à 5 jours (le plus efficace). βhCG de contrôle à 3 semaines.",
    CNS, saisie=unique("+Ulipristal", "Lévonorgestrel", "Pilule œstroprogestative", "Délai dépassé pour les méthodes orales")))
C(Carte("vsx-w-risq-chim", "012-09", "biologie", "Risques médicaux", "single", 6,
    "Suspicion de soumission chimique : prélèvements à réaliser ?",
    ["Sang et urines"],
    ["Toxicologie", "Amnésie", "Précoce"],
    "Recherche toxique",
    "Soumission chimique (amnésie, réveil inexpliqué) : prélèvements de sang et d’urines le plus tôt possible (± cheveux à distance) avec chaîne de garde, sur réquisition, recherche de GHB, benzodiazépines, hypnotiques.",
    SFML, saisie=unique("+Sang et urines", "Liquide cérébrospinal", "Selles", "Sueur recueillie par patch cutané")))
C(Carte("vsx-w-exam-ord", "012-08", "methodologie", "Interrogatoire et examen", "single", 6,
    "Examen d’une victime de viol récent : prélèvements médico-légaux, délai utile ?",
    ["Jusqu’à 72 heures ou plus"],
    ["ADN", "Écouvillons", "Délai"],
    "Fenêtre de prélèvement",
    "Examen médico-légal : avec accord, idéalement rapide (prélèvements ADN utiles jusqu’à 72 h, parfois 5-7 jours), sans toilette préalable, description précise des lésions avec schémas, conservation des vêtements, certificat avec ITT.",
    SFML, saisie=unique("+Jusqu’à 72 heures ou plus", "Dans les 2 premières heures", "Une semaine minimum", "Un mois après les faits, pas avant")))
C(Carte("vsx-w-exam-int", "012-08", "methodologie", "Interrogatoire et examen", "single", 6,
    "Interrogatoire d’une victime d’agression sexuelle : façon de rapporter ses propos ?",
    ["Entre guillemets, mot pour mot"],
    ["Certificat", "Citation", "Neutralité"],
    "Rédaction",
    "Interrogatoire : climat de confiance, questions ouvertes, sans jugement ni suggestion ; noter les dires de la victime entre guillemets, sans interpréter ni désigner d’auteur ; recueillir date, heure, nature des actes, antécédents gynécologiques, contraception.",
    SFML, saisie=unique("+Entre guillemets, mot pour mot", "Résumés par le médecin", "Interprétés en termes juridiques", "Avec le nom de l’auteur présumé")))
C(Carte("vsx-w-def-viol", "012-01", "maladies", "Définitions", "single", 6,
    "Élément qui distingue un viol d’une autre agression sexuelle ?",
    ["Pénétration ou acte bucco-génital"],
    ["Code pénal", "Crime", "Cour d’assises"],
    "Qualification",
    "Viol : tout acte de pénétration sexuelle, de quelque nature qu’il soit, ou tout acte bucco-génital, commis sur autrui ou sur l’auteur par violence, contrainte, menace ou surprise (crime). Agression sexuelle : autre atteinte sexuelle avec ces mêmes moyens (délit).",
    CP, saisie=unique("+Pénétration ou acte bucco-génital", "Lieu de l’agression", "Âge de l’auteur", "Lésions génitales visibles")))
C(Carte("vsx-w-def-age", "012-01", "seuils", "Consentement", "single", 6,
    "Âge sous lequel un mineur ne peut consentir à un acte sexuel avec un majeur ?",
    ["15 ans"],
    ["Loi de 2021", "Majeur", "Écart d’âge"],
    "Seuil légal",
    "Loi du 21 avril 2021 : tout acte de pénétration sexuelle ou bucco-génital commis par un majeur sur un mineur de moins de 15 ans (si écart d’âge ≥ 5 ans) est un viol, sans avoir à prouver violence, contrainte, menace ou surprise. Seuil de 18 ans en cas d’inceste.",
    CP, saisie=unique("+15 ans", "13 ans révolus", "18 ans", "16 ans quelle que soit la relation")))
C(Carte("vsx-w-coupl1", "012-04", "signes", "Violences conjugales", "single", 6,
    "Repérage des violences conjugales recommandé par la HAS : modalité ?",
    ["Questionner toutes les patientes"],
    ["Systématique", "Dépistage", "Question ouverte"],
    "Repérage",
    "La HAS recommande de questionner toutes les patientes sur les violences, même sans signe d’appel. Signes d’alerte : plaintes somatiques répétées, dépression, conduites addictives, lésions inexpliquées, conjoint omniprésent en consultation.",
    HAS_VC, saisie=unique("+Questionner toutes les patientes", "Attendre qu’elle en parle spontanément", "Interroger le conjoint", "Questionner les seules femmes avec ecchymoses")))
C(Carte("vsx-w-coupl2", "012-04", "signes", "Violences conjugales", "single", 6,
    "Période à risque d’apparition des violences conjugales ?",
    ["Grossesse"],
    ["Périnatal", "Vulnérabilité", "Suivi"],
    "Moment clé",
    "Les violences conjugales débutent ou s’aggravent souvent pendant la grossesse et en post-partum, ainsi qu’au moment de la séparation. Le viol conjugal est reconnu et aggravé par la qualité de conjoint.",
    MIPROF, saisie=unique("+Grossesse", "Ménopause", "Retraite", "Vacances")))
C(Carte("vsx-w-obj", "012-07", "prises-en-charge", "Objectifs de prise en charge", "single", 6,
    "Agression sexuelle récente : objectif médical prioritaire ?",
    ["Prévenir infections et grossesse"],
    ["Urgence", "Délai", "Prévention"],
    "Priorité médicale",
    "Objectifs : soins des lésions, prévention des IST, du VIH et de la grossesse, constatations et prélèvements médico-légaux, certificat, soutien psychologique et prévention du psychotraumatisme, orientation sociale et juridique.",
    SFML, saisie=unique("+Prévenir infections et grossesse", "Identifier l’auteur", "Obtenir des aveux", "Décider des poursuites")))
C(Carte("vsx-w-psy", "012-10", "complications", "Lésions associées", "single", 6,
    "Après un viol, reviviscences et évitement au-delà d’un mois : diagnostic ?",
    ["Trouble de stress post-traumatique"],
    ["Cauchemars", "Hypervigilance", "Psychotraumatisme"],
    "Retentissement psychique",
    "Retentissement psychique : état de stress aigu (< 1 mois), trouble de stress post-traumatique (> 1 mois : reviviscences, évitement, hypervigilance, altérations cognitives), dépression, addictions, risque suicidaire.",
    SFML, saisie=unique("+Trouble de stress post-traumatique", "Trouble bipolaire", "Schizophrénie", "Personnalité antisociale")))
C(Carte("vsx-w-mutil", "012-11", "maladies", "Mutilations sexuelles", "single", 6,
    "Mutilation sexuelle féminine de type III (OMS) ?",
    ["Infibulation"],
    ["Rétrécissement", "Suture", "Orifice"],
    "Classification OMS",
    "Mutilations sexuelles féminines (OMS) : type I clitoridectomie, type II excision (clitoris et petites lèvres), type III infibulation (rétrécissement de l’orifice vaginal), type IV autres. Interdites en France (crime), y compris commises à l’étranger sur une mineure résidant en France.",
    OMS, saisie=unique("+Infibulation", "Excision", "Clitoridectomie", "Incision isolée de la muqueuse vaginale")))
C(Carte("vsx-w-loi", "012-03", "sante-publique", "Législation", "single", 6,
    "Viol sur mineur : point de départ du délai de prescription ?",
    ["Majorité de la victime"],
    ["Trente ans", "Plainte", "Mineur"],
    "Prescription",
    "Viol sur mineur : prescription de 30 ans à compter de la majorité de la victime. Viol sur majeur : 20 ans à compter des faits. Le médecin peut donc être sollicité pour des faits anciens.",
    CP, saisie=unique("+Majorité de la victime", "Date de commission des faits", "Date de la plainte", "Date du premier certificat")))
C(Carte("vsx-w-requis", "012-05", "methodologie", "Réquisition judiciaire", "single", 6,
    "Médecin requis par un officier de police judiciaire : obligation ?",
    ["Déférer à la réquisition"],
    ["Obligation légale", "Mission", "Sanction"],
    "Devoir du médecin",
    "Réquisition judiciaire : demande écrite d’une autorité (OPJ, procureur) ; le médecin requis doit y déférer, sauf impossibilité (inaptitude technique, médecin traitant de la personne, lien de parenté). Signalement : démarche du médecin vers le procureur.",
    CNOM, saisie=unique("+Déférer à la réquisition", "Refuser au nom du secret", "Demander l’accord de l’Ordre", "Transmettre le dossier médical complet")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("vsx-x-ce1", "012-09", "medicaments", "Contraception d’urgence après viol", "match", 5,
    "Associe chaque contraception d’urgence à son délai maximal.",
    ["Lévonorgestrel : 72 h"],
    ["Délai", "Hormonal", "Dispositif"],
    "Fenêtres",
    "Contraception d’urgence : lévonorgestrel jusqu’à 72 h, ulipristal acétate jusqu’à 120 h, DIU au cuivre jusqu’à 5 jours (le plus efficace) ; βhCG de contrôle à 3 semaines.",
    HAS_VC, saisie=appariement(("Lévonorgestrel", "72 heures"), ("Ulipristal acétate", "120 heures"), ("DIU au cuivre", "5 jours"))))
C(Carte("vsx-x-tp1", "012-09", "medicaments", "Prophylaxie après viol", "truefalse", 5,
    "Traitement post-exposition au VIH après viol : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Urgence", "Évaluation"],
    "TPE",
    "Le TPE VIH se débute idéalement dans les 4 heures, au plus tard dans les 48 heures, après évaluation du risque ; il s’associe à une sérovaccination hépatite B si besoin, à un traitement présomptif des IST bactériennes et à la contraception d’urgence.",
    HAS_VC, saisie=vrai_faux("V Il se débute idéalement dans les 4 heures | Il se débute idéalement après une semaine",
                         "V Il n’est plus indiqué au-delà de 48 heures | Il reste indiqué jusqu’à 1 mois",
                         "V Il s’associe à un traitement présomptif des IST | Il remplace le traitement des IST bactériennes")))
C(Carte("vsx-x-sc1", "012-09", "biologie", "Soumission chimique", "order", 5,
    "Suspicion de soumission chimique : ordonne les prélèvements.",
    ["Sang et urines au plus tôt"],
    ["Délai", "Élimination", "Traçabilité"],
    "Chronologie",
    "Soumission chimique : prélèvements sanguins et urinaires au plus tôt (le GHB est éliminé en quelques heures), avec chaîne de garde, puis cheveux 4 à 6 semaines plus tard pour documenter une exposition ponctuelle.",
    SFML, saisie=ordre("Sang et urines au plus tôt", "Conservation avec chaîne de garde", "Cheveux 4 à 6 semaines plus tard")))
C(Carte("vsx-x-sc2", "012-09", "germes", "Soumission chimique", "single", 5,
    "Soumission chimique : substance éliminée en quelques heures ?",
    ["GHB"],
    ["Délai court", "Drogue", "Amnésie"],
    "Urgence du prélèvement",
    "Le GHB est éliminé en quelques heures : les prélèvements sanguins et urinaires doivent être faits au plus tôt ; les cheveux permettent une recherche différée.",
    SFML, saisie=unique("+GHB", "Cannabis", "Benzodiazépine à demi-vie longue", "Plomb")))
C(Carte("vsx-x-ri1", "012-09", "complications", "Risques après violences sexuelles", "multi", 5,
    "Violences sexuelles : risques médicaux à évaluer en urgence ?",
    ["Lésions traumatiques", "Soumission chimique", "Grossesse", "Infections sexuellement transmissibles"],
    ["Corps", "Toxique", "Procréation"],
    "Évaluation initiale",
    "Après des violences sexuelles : lésions traumatiques, soumission chimique, risque de grossesse (contraception d’urgence), IST dont VIH et VHB (TPE, sérovaccination, traitement présomptif), stress aigu et psychotraumatisme.",
    HAS_VC, saisie=multiple("+Lésions traumatiques", "+Soumission chimique", "+Grossesse", "Hypertension artérielle", "Hypothyroïdie", "Diabète de type 1")))
C(Carte("vsx-x-ce2", "012-09", "biologie", "Suivi après viol", "single", 5,
    "Après contraception d’urgence suite à un viol : contrôle biologique ?",
    ["βhCG à 3 semaines"],
    ["Grossesse", "Délai", "Contrôle"],
    "Suivi",
    "Après une contraception d’urgence, contrôle des βhCG à 3 semaines ; suivi sérologique des IST (VIH, VHB, VHC, syphilis) selon le calendrier, et suivi psychologique.",
    HAS_VC, saisie=unique("+βhCG à 3 semaines", "Échographie pelvienne à J1", "βhCG le lendemain", "Frottis cervical immédiat")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("vsx-z-certif", "012-08", "sante-publique", "Examen et certificat", "truefalse", 5,
    "Examen après agression sexuelle : vrai ou faux ?",
    ["Décrire, sans désigner d’auteur"],
    ["Schéma", "Propos", "Objectivité"],
    "Rédaction",
    "Examen médico-légal : description précise des lésions (génitales, anales, extragénitales) avec schémas ; propos rapportés entre guillemets, au conditionnel, sans interpréter ni désigner d’auteur.",
    SFML, saisie=vrai_faux("V Les lésions sont décrites précisément avec un schéma | Les lésions sont résumées sans localisation",
                           "V Le médecin ne désigne pas d’auteur | Le médecin nomme l’auteur rapporté par la victime",
                           "V Les propos sont rapportés entre guillemets | Les propos sont reformulés comme des faits établis")))
C(Carte("vsx-z-dernier", "012-08", "sante-publique", "Interrogatoire", "single", 5,
    "Interrogatoire après viol : élément utile à l’interprétation des prélèvements ADN ?",
    ["Date du dernier rapport consenti"],
    ["Interprétation", "Génétique", "Chronologie"],
    "Interrogatoire",
    "L’interrogatoire précise les circonstances, la date et l’heure des faits, la toilette éventuelle et la date du dernier rapport consenti, indispensable pour interpréter les prélèvements génétiques.",
    SFML, saisie=unique("+Date du dernier rapport consenti", "Âge des premières règles", "Groupe sanguin de la victime", "Nombre de grossesses antérieures")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("vsx-s-def1", "012-01", "sante-publique", "Mineur de moins de 15 ans", "single", 6,
    "Pénétration d’un majeur sur un mineur de {13-14} ans, écart d’âge de {6-12} ans : qualification ?",
    ["Viol"],
    ["Loi de 2021", "Consentement", "Âge"],
    "Définition",
    "Depuis la loi du 21 avril 2021, toute pénétration ou tout acte bucco-génital commis par un majeur sur un mineur de moins de 15 ans, avec au moins 5 ans d’écart, est un viol, sans qu’il soit besoin de prouver violence, contrainte, menace ou surprise.",
    CP, saisie=unique("+Viol", "Atteinte sexuelle simple", "Agression sexuelle sans pénétration", "Exhibition sexuelle")))
C(Carte("vsx-s-def2", "012-01", "sante-publique", "Agression sexuelle", "single", 5,
    "Attouchement imposé par surprise, sans pénétration : qualification ?",
    ["Agression sexuelle"],
    ["Violence", "Contrainte", "Menace"],
    "Définition",
    "Une agression sexuelle est une atteinte sexuelle commise avec violence, contrainte, menace ou surprise ; elle devient un viol en cas de pénétration ou d’acte bucco-génital.",
    CP, saisie=unique("+Agression sexuelle", "Viol", "Harcèlement moral", "Outrage sexiste")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("vsx-q-les1", "012-10", "signes", "Examen souvent normal", "truefalse", 5,
    "Examen d’une victime d’agression sexuelle : vrai ou faux ?",
    ["Examen souvent normal"],
    ["Lésions", "Hymen"],
    "Constatations",
    "Après une agression sexuelle, l’examen est souvent normal : l’absence de lésion n’exclut pas l’agression ; rechercher les lésions tégumentaires (ecchymoses de préhension, griffures) et le retentissement psychique (état de stress aigu, puis TSPT).",
    HAS_VC, saisie=vrai_faux("V L’absence de lésion n’exclut pas l’agression | Une lésion est nécessaire pour retenir l’agression",
                             "V Des ecchymoses de préhension sont à rechercher | Les ecchymoses de préhension sont sans intérêt",
                             "F L’état de stress aigu dure plus d’un mois | L’état de stress aigu dure moins d’un mois")))
C(Carte("vsx-q-les2", "012-10", "signes", "Stress aigu", "single", 5,
    "Agression sexuelle il y a 5 jours, dissociation et reviviscences : diagnostic ?",
    ["État de stress aigu"],
    ["Délai", "Précoce", "Moins d’un mois"],
    "Psychique",
    "Dans le mois suivant le traumatisme, reviviscences, dissociation, évitement et hyperéveil définissent l’état de stress aigu ; au-delà d’un mois, on parle de TSPT.",
    HAS_VC, saisie=unique("+État de stress aigu", "Trouble de stress post-traumatique", "Épisode dépressif caractérisé", "Trouble psychotique bref")))
C(Carte("vsx-q-obj1", "012-07", "medicaments", "Contraception d’urgence", "single", 4,
    "Viol il y a 2 jours, sans contraception : prévention de la grossesse ?",
    ["Contraception d’urgence"],
    ["Lévonorgestrel", "Ulipristal", "Grossesse"],
    "Prévention",
    "Objectifs : soins des lésions, prévention des IST (trithérapie post-exposition VIH, hépatite B) et de la grossesse (contraception d’urgence), constatations et prélèvements médico-légaux, soutien psychologique et prévention du stress post-traumatique.",
    HAS_VC, saisie=unique("+Contraception d’urgence", "Test de grossesse à trois semaines", "Pilule œstroprogestative au long cours", "IVG médicamenteuse d’emblée")))
C(Carte("vsx-q-obj2", "012-07", "medicaments", "Prophylaxie VIH", "single", 5,
    "Viol avec pénétration il y a 24 heures : délai maximal du TPE VIH ?",
    ["48 heures"],
    ["Post-exposition", "Urgence", "Antirétroviraux"],
    "Délai",
    "Le traitement post-exposition au VIH doit débuter le plus tôt possible, idéalement dans les 4 heures et au plus tard 48 heures après l’exposition.",
    HAS_VC, saisie=unique("+48 heures", "6 heures après les faits", "7 jours", "1 mois et demi")))
C(Carte("vsx-q-mut1", "012-11", "methodologie", "Mutilation : signalement", "single", 5,
    "Mutilation sexuelle féminine chez une mineure : conduite médico-légale ?",
    ["Signalement au procureur"],
    ["Mineure", "Justice", "Protection"],
    "Conduite",
    "Les mutilations sexuelles féminines sont punies en France, y compris commises à l’étranger sur une mineure résidant en France ; chez la mineure, le médecin peut signaler au procureur de la République ; la chirurgie réparatrice est prise en charge.",
    MIPROF, saisie=unique("+Signalement au procureur", "Simple mention dans le dossier", "Information du médecin scolaire", "Consultation de contrôle à un an")))
C(Carte("vsx-q-mut2", "012-11", "signes", "Mutilation de type I", "single", 5,
    "Mutilation sexuelle féminine de type I (OMS) ?",
    ["Clitoridectomie"],
    ["Ablation", "Gland", "Classification"],
    "Type",
    "Classification OMS : type I clitoridectomie (ablation partielle ou totale du gland du clitoris), type II excision (clitoris et petites lèvres), type III infibulation (rétrécissement de l’orifice vaginal), type IV autres pratiques.",
    OMS, saisie=unique("+Clitoridectomie", "Infibulation", "Excision", "Scarification")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("vsx-h-urg1", "012-12", "medicaments", "Agression sexuelle : contraception", "single", 5,
    "Agression sexuelle récente : contraception d’urgence la plus efficace ?",
    ["DIU au cuivre"],
    ["Grossesse", "5 jours"],
    "Urgence",
    "Traitements d’urgence : contraception d’urgence (DIU au cuivre jusqu’à 5 jours, ulipristal ou lévonorgestrel), prophylaxie post-exposition VIH idéalement dans les 4 h et au plus tard à 48 h, prévention VHB et IST ; suivi sérologique, test de grossesse, repérage du stress post-traumatique.",
    HAS_VC, saisie=unique("+DIU au cuivre", "Lévonorgestrel 1,5 mg", "Ulipristal acétate", "Pilule œstroprogestative")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("vsx-d-crip1", "012-06", "sante-publique", "Information préoccupante", "single", 4,
    "Mineur en danger sans urgence vitale : destinataire de l’information préoccupante ?",
    ["CRIP du conseil départemental"],
    ["Département", "Enfance"],
    "Hors urgence",
    "Mineur en danger ou en risque, sans urgence : information préoccupante à la CRIP du conseil départemental. Danger grave et immédiat ou violences sexuelles : signalement au procureur (article 226-14 du Code pénal, sans accord de la victime pour un mineur ou une personne hors d’état de se protéger). Rapporter les dires entre guillemets, ne pas désigner d’auteur.",
    CP, saisie=unique("+CRIP du conseil départemental", "Commissariat", "Conseil de l’Ordre", "Médecin scolaire")))
C(Carte("vsx-d-sign2", "012-06", "sante-publique", "Rédaction du signalement", "multi", 4,
    "Règles de rédaction d’un signalement au procureur ?",
    ["Dires entre guillemets, faits constatés, pas d’auteur désigné"],
    ["Article 226-14", "Objectivité"],
    "Écrire juste",
    "Le signalement décrit les faits constatés, rapporte les dires entre guillemets et au conditionnel, ne désigne pas d’auteur. Pour un majeur, le médecin s’efforce d’obtenir l’accord, sauf violences conjugales avec danger immédiat et emprise (depuis 2020).",
    CP, saisie=multiple("+Dires rapportés entre guillemets", "+Faits constatés décrits", "Nom de l’auteur présumé affirmé", "Diagnostic d’agression certain", "+Date et signature")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("vsx-b-leg1", "012-03", "sante-publique", "Prescription pour un mineur", "single", 4,
    "Viol sur mineur : délai de prescription de l’action publique ?",
    ["30 ans après la majorité"],
    ["Faits anciens", "Mineur"],
    "Délai",
    "Violences sexuelles : viol sur majeur prescrit 20 ans à compter des faits ; sur mineur, 30 ans après la majorité : le médecin peut donc être sollicité pour des faits anciens. Signalement sans accord pour un mineur ou une personne vulnérable ; violences conjugales : levée du secret possible en cas de danger immédiat et d’emprise (loi de 2020). Le médecin qui signale de bonne foi ne peut être sanctionné.",
    CP, saisie=unique("+30 ans après la majorité", "3 ans après les faits", "10 ans après les faits", "1 an après le dépôt de plainte")))
C(Carte("vsx-b-leg2", "012-03", "sante-publique", "Signalement de bonne foi", "single", 5,
    "Médecin ayant signalé de bonne foi des violences : responsabilité ?",
    ["Aucune sanction possible"],
    ["226-14", "Protection"],
    "Protection",
    "Le signalement de bonne foi ne peut engager la responsabilité civile, pénale ou disciplinaire du médecin.",
    CP, saisie=unique("+Aucune sanction possible", "Poursuite pour violation du secret", "Sanction ordinale probable", "Responsabilité civile engagée")))
C(Carte("vsx-b-leg3", "012-03", "sante-publique", "Violences conjugales", "single", 5,
    "Violences conjugales, danger immédiat et emprise : levée du secret ?",
    ["Possible sans accord (loi de 2020)"],
    ["Procureur", "Majeure"],
    "Dérogation",
    "Depuis la loi de 2020, le médecin peut signaler au procureur, même sans accord, en cas de danger immédiat et d’emprise ; il s’efforce d’obtenir l’accord et informe la victime.",
    CP, saisie=unique("+Possible sans accord (loi de 2020)", "Interdite sans accord écrit de la victime", "Imposée après chaque certificat", "Réservée au médecin légiste")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("vsx-r-req1", "012-05", "sante-publique", "Réquisition judiciaire", "multiple", 5,
    "Réquisition : motifs légitimes de refus ?",
    ["Inaptitude technique", "Lien de parenté", "Médecin traitant de la personne"],
    ["Magistrat", "Obligation"],
    "Réquisition",
    "Réquisition : injonction d’un magistrat ou d’un officier de police judiciaire de réaliser un acte médical ; obligation de déférer sauf impossibilité (inaptitude technique, état de santé, lien de parenté, être le médecin traitant de la personne pour un examen d’expertise). Signalement : écrit du médecin au procureur de la République portant à sa connaissance des faits graves.",
    CP, saisie=multiple("+Inaptitude technique", "+Lien de parenté", "+Médecin traitant de la personne", "Fin de garde imminente", "Désaccord avec l’enquête")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("vsx-i-epi1", "012-02", "seuils", "Viols déclarés en France", "unique", 4,
    "Femmes majeures déclarant chaque année un viol ou une tentative ?",
    ["≈ 90 000 à 100 000"],
    ["Enquête", "Victimation"],
    "Épidémiologie",
    "Environ 90 000 à 100 000 femmes majeures déclarent chaque année avoir été victimes d’un viol ou d’une tentative ; l’auteur est le plus souvent connu, souvent le conjoint ou l’ex-conjoint ; moins d’une victime sur 10 porte plainte.",
    MIPROF, saisie=unique("+≈ 90 000 à 100 000", "≈ 900 à 1 000", "≈ 9 000 à 10 000", "≈ 1 million")))
C(Carte("vsx-i-epi2", "012-02", "sante-publique", "Auteurs des violences sexuelles", "truefalse", 3,
    "Violences sexuelles : chiffres et profils, vrai ou faux ?",
    ["Évaluer"],
    ["Auteur", "Plainte"],
    "Épidémiologie",
    "L’auteur est le plus souvent connu de la victime, souvent le conjoint ou l’ex-conjoint ; les tentatives sont comptées avec les viols ; une minorité de victimes porte plainte.",
    MIPROF, saisie=vrai_faux("V Auteur le plus souvent connu | Auteur le plus souvent inconnu", "V Conjoint fréquemment en cause | Conjoint rarement en cause", "V Minorité de plaintes | Majorité de plaintes")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("vsx-p-def1", "012-01", "sante-publique", "Agression sexuelle et viol", "truefalse", 3,
    "Violences sexuelles en droit pénal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Code pénal", "Victime"],
    "Définition",
    "Agression sexuelle : atteinte sexuelle commise avec violence, contrainte, menace ou surprise. Viol : acte de pénétration sexuelle de quelque nature qu’il soit, ou acte bucco-génital, commis avec ces mêmes moyens. Depuis la loi du 21 avril 2021, tout acte sexuel d’un majeur sur un mineur de moins de 15 ans est un crime sans qu’il soit besoin de prouver violence, contrainte, menace ou surprise (écart d’âge d’au moins 5 ans).",
    CP, saisie=vrai_faux("V Viol : pénétration de quelque nature qu’elle soit | Viol : pénétration vaginale requise", "V Mineur de moins de 15 ans : contrainte à prouver non requise | Mineur de moins de 15 ans : contrainte à prouver", "V Agression : violence, contrainte, menace ou surprise | Agression : violence physique exigée")))
C(Carte("vsx-p-def2", "012-01", "seuils", "Loi du 21 avril 2021", "unique", 3,
    "Loi d’avril 2021 : âge sous lequel l’absence de consentement est présumée ?",
    ["15 ans"],
    ["Mineur", "Loi"],
    "Seuil",
    "Depuis la loi du 21 avril 2021, un acte de pénétration par un majeur sur un mineur de moins de 15 ans est un viol sans qu’il soit besoin de prouver violence, contrainte, menace ou surprise (écart d’âge ≥ 5 ans ; 18 ans en cas d’inceste).",
    CP, saisie=unique("+15 ans", "13 ans", "16 ans", "18 ans hors inceste")))
C(Carte("vsx-p-urg1", "012-07", "prises-en-charge", "Victime d’agression sexuelle : urgences", "multiple", 3,
    "Victime d’un viol il y a 6 heures : mesures prioritaires ?",
    ["Prophylaxie VIH précoce", "Contraception d’urgence", "Prélèvements médico-légaux", "Prévention du stress post-traumatique"],
    ["Victime", "Accueil"],
    "Objectifs",
    "Prophylaxie post-exposition VIH le plus tôt possible (idéalement dans les 4 h, au plus tard 48 h), contraception d’urgence, constatations et prélèvements médico-légaux, prévention des IST et du tétanos selon les plaies, repérage et prévention du stress post-traumatique.",
    HAS_VC, saisie=multiple("+Prophylaxie VIH précoce", "+Contraception d’urgence", "+Prélèvements médico-légaux", "+Prévention du stress post-traumatique", "Confrontation avec l’agresseur", "Toilette avant l’examen")))
C(Carte("vsx-p-urg2", "012-12", "seuils", "Délai de la prophylaxie VIH", "unique", 3,
    "Prophylaxie post-exposition VIH : délai maximal après l’exposition ?",
    ["48 heures"],
    ["Victime", "Trithérapie"],
    "Délai",
    "Le traitement post-exposition au VIH doit débuter le plus tôt possible, idéalement dans les 4 h et au plus tard 48 h après l’exposition ; durée 28 jours, sérologies de contrôle à 6 semaines.",
    HAS_VC, saisie=unique("+48 heures", "4 heures", "7 jours", "72 heures après le premier test")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("vsx-q2-mut1", "012-11", "sante-publique", "Mutilations sexuelles féminines", "truefalse", 3,
    "Mutilations sexuelles féminines : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Excision", "Loi"],
    "Droit",
    "Crimes en France, punis y compris lorsqu’ils sont commis à l’étranger sur une mineure résidant en France ; signalement au procureur si menace. Complications : douleurs, infections, rétrécissement de l’orifice vaginal (infibulation), dystocie. La chirurgie réparatrice est prise en charge par l’Assurance maladie.",
    CP, saisie=vrai_faux("V Punies si commises à l’étranger | Impunies si commises à l’étranger", "V Chirurgie réparatrice remboursée | Chirurgie réparatrice non remboursée", "V Qualifiées de crime | Qualifiées de contravention")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("vsx-z2-pep1", "012-12", "seuils", "Délai idéal de la prophylaxie VIH après agression", "unique", 2,
    "Agression sexuelle : délai idéal pour débuter la prophylaxie VIH ?",
    ["Dans les 4 heures"],
    ["Agression", "Urgence"],
    "Délai",
    "Après agression sexuelle : prophylaxie post-exposition VIH idéalement dans les 4 heures, au plus tard 48 heures ; contraception d’urgence, prévention hépatite B, tétanos selon les plaies ; sérologies initiales (VIH, VHB, VHC, syphilis) puis dépistage différé à 6 semaines et 3 mois ; repérage du stress post-traumatique.",
    CNS, saisie=unique("+Dans les 4 heures", "Après 72 heures", "Après 7 jours", "Après 24 heures de réflexion")))
C(Carte("vsx-z2-suv1", "012-12", "prises-en-charge", "Suivi après agression sexuelle", "truefalse", 2,
    "Suivi après agression sexuelle : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Agression", "Suivi"],
    "Suivi",
    "Sérologies initiales (VIH, VHB, VHC, syphilis), puis dépistage différé à 6 semaines et 3 mois ; vaccination ou sérovaccination VHB selon le statut ; tétanos selon les plaies ; repérage du stress post-traumatique et suivi psychologique.",
    CNS, saisie=vrai_faux("V Sérologies de contrôle à 3 mois | Sérologies initiales suffisantes", "V Tétanos selon les plaies | Tétanos sans intérêt", "V Repérer un stress post-traumatique | Suivi psychologique superflu")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("vsx-a3-soum1", "012-09", "biologie", "Soumission chimique : prélèvements", "multiple", 2,
    "Soumission chimique suspectée : prélèvements utiles ?",
    ["Sang au plus tôt", "Urines au plus tôt", "Cheveux en différé"],
    ["Amnésie", "Drogue"],
    "Prélèvements",
    "Soumission chimique : prélèvements sanguins et urinaires au plus tôt (GHB éliminé en quelques heures) ; les cheveux permettent une recherche différée de plusieurs semaines ; après contraception d’urgence, βhCG de contrôle.",
    SFML, saisie=multiple("+Sang au plus tôt", "+Urines au plus tôt", "+Cheveux en différé", "Salive à J15", "Biopsie cutanée du point d’injection")))
C(Carte("vsx-a3-mut1", "012-11", "sante-publique", "Mutilations sexuelles : statut pénal", "truefalse", 2,
    "Mutilations sexuelles féminines, statut pénal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Excision", "Mineure"],
    "Droit",
    "Ce sont des crimes en France, punis y compris lorsqu’ils sont commis à l’étranger sur une mineure résidant habituellement en France ; levée du secret pour signalement ; la chirurgie réparatrice est prise en charge par l’Assurance maladie. Type I : clitoridectomie ; II : excision ; III : infibulation.",
    OMS, saisie=vrai_faux("V Crime en France | Simple délit en France", "V Punissable si commise à l’étranger | Impunie si commise à l’étranger", "V Chirurgie réparatrice remboursée | Chirurgie réparatrice à la charge de la patiente")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("vsx-b3-obj1", "012-07", "prises-en-charge", "Agression sexuelle : volets de la prise en charge", "multiple", 2,
    "Victime d’agression sexuelle : volets de la prise en charge ?",
    ["Soins des lésions", "Orientation sociale", "Soutien psychologique"],
    ["Violence", "Victime"],
    "Volets",
    "Objectifs : soigner les lésions, prévenir les infections (TPE VIH le plus tôt possible, idéalement dans les 4 heures, au plus tard 48 heures ; VHB ; IST bactériennes) et la grossesse, recueillir les preuves (certificat, prélèvements), soutien psychologique et orientation sociale et judiciaire.",
    CNS, saisie=multiple("+Soins des lésions", "+Orientation sociale", "+Soutien psychologique", "Confrontation avec l’agresseur", "Examen différé à J8")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("vsx-d3-sig1", "012-05", "sante-publique", "Signalement : destinataire", "unique", 2,
    "Signalement judiciaire d’une maltraitance : destinataire ?",
    ["Procureur de la République"],
    ["Justice", "Médecin"],
    "Destinataire",
    "Signalement judiciaire : écrit du médecin au procureur de la République portant à sa connaissance des faits graves (maltraitance de mineur ou de personne vulnérable) ; réquisition : injonction d’un magistrat ou d’un officier de police judiciaire de réaliser un acte médical précis (examen, certificat d’état de santé, prélèvements).",
    HAS_VC, saisie=unique("+Procureur de la République", "Directeur de l’ARS", "Conseil départemental de l’Ordre", "Préfet du département")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("vsx-i3-req1", "012-05", "methodologie", "Signalement et réquisition", "match", 2,
    "Associer chaque acte médico-judiciaire à sa définition",
    ["Appariement"],
    ["Justice", "Procédure"],
    "Définitions",
    "Signalement judiciaire : écrit du médecin au procureur de la République portant à sa connaissance des faits graves (maltraitance) ; réquisition : injonction d’un magistrat ou d’un officier de police judiciaire de réaliser un acte médical précis (examen, certificat d’état de santé, prélèvements) ; le médecin requis peut refuser s’il est le médecin traitant de la personne pour un examen d’expertise.",
    CP, saisie=appariement(("Signalement", "Écrit au procureur"), ("Réquisition", "Injonction d’un magistrat ou d’un OPJ"), ("Refus de réquisition possible", "Médecin traitant de la personne"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("vsx-r3-del1", "012-08", "prises-en-charge", "Agression sexuelle : délai d’examen", "unique", 2,
    "Victime d’agression sexuelle récente : délai de l’examen médico-légal ?",
    ["Le plus tôt possible"],
    ["Victime", "Prélèvements"],
    "Délai",
    "Examen médico-légal après agression sexuelle : le plus tôt possible (prélèvements médico-légaux utiles surtout dans les 72 heures à 5 jours), même sans plainte ; l’interrogatoire précise les circonstances et la date du dernier rapport consenti, indispensable pour interpréter les prélèvements génétiques ; examen complet, certificat descriptif, prévention des IST et de la grossesse.",
    CP, saisie=unique("+Le plus tôt possible", "Après une semaine", "Après le dépôt de plainte seulement", "Si lésions visibles")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("vsx-s3-tpe1", "012-09", "prises-en-charge", "Agression sexuelle : traitement post-exposition", "unique", 2,
    "Agression sexuelle : délai maximal pour débuter un traitement post-exposition VIH ?",
    ["48 heures"],
    ["VIH", "Victime"],
    "Délai",
    "Situations à risque après violences sexuelles : IST (traitement post-exposition VIH le plus tôt possible et au plus tard dans les 48 heures ; il s’associe à une sérovaccination hépatite B si besoin), grossesse (contraception d’urgence puis test de grossesse à 3 semaines), soumission chimique (prélèvements sanguins et urinaires au plus tôt, GHB éliminé en quelques heures).",
    CNS, saisie=unique("+48 heures", "7 jours", "1 mois", "6 heures au plus")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("vsx-ov4-tpe1", "012-12", "prises-en-charge", "TPE VIH : délai de 48 h dépassé", "unique", 4,
    "Viol à J{3-4}, statut VIH de l’agresseur inconnu : TPE ?",
    ["Hors délai"],
    ["48 heures", "Sérologies de suivi"],
    "Plus de 48 h",
    "Le traitement post-exposition VIH se débute au mieux dans les 4 heures et au plus tard 48 heures après l’exposition, pour 28 jours. Au-delà de 48 heures, il n’est plus indiqué : sérologies VIH, VHB, VHC et syphilis initiales et de suivi, contraception d’urgence si encore possible, prévention des autres IST et suivi psychologique.",
    CNS, saisie=unique("+Hors délai", "Trithérapie 28 jours", "Bithérapie 7 jours", "Après sérologie de l’agresseur")))
C(Carte("vsx-ov4-mineur1", "012-06", "prises-en-charge", "Viol d’une mineure : signalement", "unique", 8,
    "Mineure, viol par un oncle, révélé en consultation : conduite médico-légale ?",
    ["Signalement au procureur"],
    ["Mineure", "Crime"],
    "Victime mineure",
    "Violences sexuelles sur mineur : signalement au procureur de la République, sans accord nécessaire de la victime ni des parents (dérogation légale au secret, art. 226-14 du Code pénal), avec mise à l’abri si l’agresseur vit au domicile. L’information préoccupante à la CRIP concerne le danger ou le risque de danger sans infraction grave avérée.",
    CP, saisie=unique("+Signalement au procureur", "Information préoccupante", "Accord parental préalable", "Plainte de la victime requise")))
C(Carte("vsx-ov4-conj1", "012-04", "signes", "Repérer les violences au sein du couple", "unique", 6,
    "Grossesse, ecchymoses d’âges différents, compagnon qui répond à sa place : hypothèse ?",
    ["Violences du conjoint"],
    ["Grossesse", "Emprise"],
    "Ecchymoses d’âges différents",
    "Violences au sein du couple : lésions d’âges différents ou mal expliquées, conjoint omniprésent qui répond à la place de la patiente, consultations répétées, plaintes somatiques, IVG répétées ; la grossesse est une période à risque. La HAS recommande de poser la question à toutes les patientes, de recevoir la femme seule et de rédiger un certificat descriptif.",
    HAS_VC, saisie=unique("+Violences du conjoint", "Maladie de Willebrand", "Chutes accidentelles", "Purpura vasculaire")))
C(Carte("vsx-ov4-soum1", "012-09", "signes", "Soumission chimique", "unique", 7,
    "Réveil en lieu inconnu, amnésie après un verre en soirée : hypothèse ?",
    ["Soumission chimique probable"],
    ["Amnésie lacunaire", "Somnolence brutale"],
    "Réveil dans un lieu inconnu",
    "Soumission chimique : administration à l’insu de la victime d’une substance (GHB, benzodiazépines, hypnotiques, alcool) pour commettre une agression ; somnolence brutale, amnésie lacunaire, réveil dans un lieu inconnu. Prélèvements de sang et d’urines au plus tôt, cheveux à distance ; examen médico-légal et orientation vers une unité spécialisée.",
    SFML, saisie=unique("+Soumission chimique probable", "Intoxication alcoolique aiguë", "Ictus amnésique", "Amnésie dissociative")))
C(Carte("vsx-ov4-majeur1", "012-03", "sante-publique", "Victime majeure : signalement avec son accord", "unique", 7,
    "Majeure non vulnérable, viol par un inconnu, refuse de porter plainte : signalement ?",
    ["Sous réserve de son accord"],
    ["Secret médical", "Victime majeure"],
    "Majeure non vulnérable",
    "Victime majeure non vulnérable : le médecin ne peut signaler au procureur qu’avec son accord (art. 226-14 du Code pénal). Exceptions sans accord : mineur ou personne vulnérable (âge, maladie, handicap, grossesse) et, depuis 2020, violences conjugales avec danger immédiat et emprise. Dans tous les cas : certificat descriptif remis à la victime et information sur les associations d’aide.",
    CNOM, saisie=unique("+Sous réserve de son accord", "Signalement sans son accord", "Information préoccupante", "Interdit au médecin")))
C(Carte("vsx-ov4-ghb1", "012-09", "biologie", "GHB après 48 h : cheveux", "unique", 7,
    "Amnésie d’une soirée il y a {2-3} jours, GHB suspecté : prélèvement ?",
    ["Cheveux à distance"],
    ["Élimination rapide", "Analyse segmentaire"],
    "Plus de 48 h",
    "Le GHB disparaît du sang en 6 à 8 heures et des urines en 10 à 12 heures : au-delà, seule une analyse de cheveux prélevés 4 à 6 semaines après les faits (analyse segmentaire) peut prouver l’exposition. Chez toute victime vue précocement, prélever sang et urines dès que possible.",
    SFML, saisie=unique("+Cheveux à distance", "Prise de sang", "Recueil d’urines", "Prélèvement vaginal")))

# --- questions nouvelles v69 ---
C(Carte("v69-012-01", "012-04", "sante-publique", "Viol conjugal", "unique", 4,
    "Rapport sexuel imposé par le mari : comment la loi le qualifie-t-elle ?",
    ["Viol aggravé"],
    ["Mariage", "Absence d’accord"],
    "Lien avec l’auteur",
    "Le mariage ne vaut pas consentement : un acte sexuel imposé par le conjoint, concubin ou partenaire (même ancien) est un viol, et ce lien est une circonstance aggravante.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+Viol aggravé", "Devoir conjugal", "Simple contravention", "Différend familial")))
C(Carte("v69-012-02", "012-06", "sante-publique", "Signalement d’un inceste", "unique", 5,
    "Inceste révélé en consultation : faut-il prévenir les parents avant de signaler ?",
    ["Non, si cela expose l’enfant"],
    ["Mineur", "Auteur dans la famille"],
    "Priorité à la sécurité",
    "Les parents sont en principe informés d’une transmission, sauf si cela est contraire à l’intérêt de l’enfant (auteur présumé au domicile, risque de pression). Le signalement va au procureur.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, si cela expose l’enfant", "Oui, par lettre recommandée", "Oui, avec leur accord écrit", "Non, c’est à l’enfant de le faire")))
C(Carte("v69-012-03", "012-08", "prises-en-charge", "Avant l’examen médico-légal", "unique", 3,
    "Viol récent, victime au téléphone : que lui conseiller d’éviter avant l’examen ?",
    ["Se laver ou se changer"],
    ["Traces biologiques", "Examen à venir"],
    "ADN de l’agresseur",
    "Avant l’examen : ne pas se doucher, ne pas changer de vêtements, ou les apporter. Une toilette n’empêche pas les prélèvements mais en réduit le rendement.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Se laver ou se changer", "Parler à un proche", "Boire de l’eau", "Marcher")))
C(Carte("v69-012-04", "012-08", "prises-en-charge", "Conservation des vêtements", "unique", 5,
    "Sous-vêtements portés lors d’un viol : dans quel contenant les garder ?",
    ["Enveloppe en papier"],
    ["Scellé", "Trace biologique"],
    "Éviter l’humidité",
    "Les vêtements sont séchés et conservés dans du papier kraft : le plastique retient l’humidité, favorise les moisissures et dégrade l’ADN.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Enveloppe en papier", "Sac plastique fermé", "Flacon de formol", "Bocal rempli d’eau")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-012-01", "012-01", "maladies", "Violences sexuelles", "unique", 4,
    "Loi de 2025 : comment doit être le consentement sexuel ?",
    ["Libre, spécifique, préalable, révocable"],
    ["Éclairé", "Apprécié selon les circonstances"],
    "Cadre légal",
    "Loi du 6 novembre 2025 : consentement libre, éclairé, spécifique, préalable, révocable.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Libre, spécifique, préalable, révocable", "Écrit, daté, signé, définitif", "Tacite si aucune résistance", "Présumé dans le couple")))
C(Carte("v70-012-02", "012-01", "maladies", "Violences sexuelles", "unique", 4,
    "Victime figée et muette pendant l’acte : y a-t-il consentement ?",
    ["Non, le silence n’y suffit pas"],
    ["Sidération", "Loi de 2025"],
    "Principe",
    "Le consentement ne se déduit ni du silence ni de l’absence de réaction.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, le silence n’y suffit pas", "Non, sauf si elle connaît l’auteur", "Oui, qui ne dit mot consent", "Oui, faute de résistance")))
C(Carte("v70-012-03", "012-04", "maladies", "Violences sexuelles du couple", "unique", 4,
    "Mariage : crée-t-il un devoir de relations sexuelles ?",
    ["Non, chaque acte exige un accord"],
    ["Viol conjugal", "Circonstance aggravante"],
    "Principe",
    "Aucun devoir conjugal sexuel ; viol conjugal puni de 20 ans.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+Non, chaque acte exige un accord", "Non, sauf contrat de mariage signé", "Oui, une fois par mois", "Oui, au titre du devoir conjugal")))
C(Carte("v70-012-04", "012-04", "signes", "Violences sexuelles du couple", "unique", 4,
    "Partenaire qui sabote la contraception : quel nom ?",
    ["Coercition reproductive"],
    ["Grossesses non désirées", "Contrôle"],
    "Sémiologie",
    "Sabotage contraceptif, pression pour grossesse ou IVG.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+Coercition reproductive", "Dysfonction sexuelle du couple", "Désir de grossesse partagé", "Oubli de pilule")))
C(Carte("v70-012-05", "012-04", "complications", "Violences sexuelles du couple", "unique", 5,
    "Violences sexuelles du conjoint : quel symptôme gynécologique chronique ?",
    ["Douleurs pelviennes"],
    ["Dyspareunie", "Bilan normal"],
    "Complication",
    "Algies pelviennes chroniques, dyspareunie, infections répétées.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+Douleurs pelviennes", "Bouffées de chaleur", "Galactorrhée", "Hirsutisme")))
C(Carte("v70-012-06", "012-04", "prises-en-charge", "Violences sexuelles du couple", "unique", 4,
    "Patiente violentée par son conjoint : quelle mesure du juge aux affaires familiales ?",
    ["Ordonnance de protection"],
    ["Sans plainte préalable", "Six jours"],
    "Cadre légal",
    "Délivrée en 6 jours au plus, sans dépôt de plainte nécessaire, 12 mois.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+Ordonnance de protection", "Mandat de dépôt", "Curatelle renforcée", "Obligation de soins psychiatriques")))
C(Carte("v70-012-07", "012-06", "prises-en-charge", "Signalement", "unique", 4,
    "Signalement au procureur : quel contenu ?",
    ["Faits constatés et propos cités"],
    ["Guillemets", "Neutralité"],
    "Prise en charge",
    "Faits, dires entre guillemets, sans accusation ni interprétation.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Faits constatés et propos cités", "Identité certaine du coupable", "Avis du médecin sur la peine", "Rumeurs rapportées")))
C(Carte("v70-012-08", "012-06", "prises-en-charge", "Signalement", "unique", 4,
    "Signalement judiciaire urgent : à qui l’adresse-t-on la nuit ?",
    ["Parquet de permanence"],
    ["Procureur", "Téléphone puis écrit"],
    "Acteur",
    "Permanence du parquet 24 h/24, joignable via le 17.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Parquet de permanence", "Conseil départemental", "Service social scolaire", "Agence régionale de santé")))
C(Carte("v70-012-09", "012-06", "prises-en-charge", "Signalement", "unique", 4,
    "Médecin qui signale de bonne foi : quelle conséquence disciplinaire ?",
    ["Aucune"],
    ["Article 226-14", "Secret levé"],
    "Prise en charge",
    "L’article 226-14 du code pénal protège le signalant de bonne foi.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Aucune", "Blâme", "Radiation", "Avertissement")))
C(Carte("v70-012-10", "012-06", "prises-en-charge", "Signalement", "unique", 4,
    "Information préoccupante : à quelle situation correspond-elle ?",
    ["Mineur en risque sans urgence"],
    ["CRIP", "Évaluation sociale"],
    "Prise en charge",
    "IP : danger ou risque sans urgence ; signalement : danger grave immédiat.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Mineur en risque sans urgence", "Majeur vulnérable en danger vital", "Crime flagrant sur mineur", "Fugue résolue")))
C(Carte("v70-012-11", "012-06", "sante-publique", "Signalement", "unique", 5,
    "Viol sur mineur : jusqu’à quel âge la victime peut-elle porter plainte ?",
    ["48 ans"],
    ["Prescription de 30 ans", "Majorité"],
    "Repère",
    "30 ans après la majorité (loi 2018), prolongeable.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+48 ans", "25 ans", "21 ans", "28 ans")))
C(Carte("v70-012-12", "012-08", "prises-en-charge", "Victime de viol", "unique", 4,
    "Viol récent : jusqu’à quand proposer un traitement postexposition au VIH ?",
    ["48 heures"],
    ["Au mieux dans les 4 heures", "28 jours"],
    "Délai",
    "Au plus tard 48 heures ; durée 28 jours.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+48 heures", "7 jours", "2 semaines", "1 mois")))
C(Carte("v70-012-13", "012-08", "prises-en-charge", "Victime de viol", "unique", 4,
    "Viol récent : quel contraceptif d’urgence couvre jusqu’à 5 jours ?",
    ["Ulipristal"],
    ["DIU au cuivre aussi", "30 mg"],
    "Prise en charge",
    "Ulipristal et DIU cuivre : 120 h ; lévonorgestrel : 72 h.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Ulipristal", "Lévonorgestrel", "Progestérone", "Désogestrel")))
C(Carte("v70-012-14", "012-08", "prises-en-charge", "Victime de viol", "unique", 4,
    "Examen médico-légal après un viol : qui décide d’y mettre fin ?",
    ["La personne examinée"],
    ["À tout moment", "Consentement"],
    "Cadre légal",
    "Chaque étape est proposée, jamais imposée, même sur réquisition.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+La personne examinée", "Le médecin légiste seul", "Le procureur requérant", "L’officier de police")))
C(Carte("v70-012-15", "012-08", "prises-en-charge", "Victime de viol", "unique", 5,
    "Prélèvements génétiques : comment les conserver ?",
    ["Secs, à température ambiante"],
    ["Écouvillons", "Enveloppe papier"],
    "Prise en charge",
    "Écouvillons secs conservés à température ambiante ou au frais, jamais en milieu liquide.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Secs, à température ambiante", "Congelés dans du sérum", "Dans un flacon de formol", "Dans un sac plastique humide")))
C(Carte("v70-012-16", "012-08", "prises-en-charge", "Victime de viol", "unique", 5,
    "Soumission chimique ancienne : quel prélèvement garde la trace ?",
    ["Cheveux"],
    ["Un mois après", "Segments"],
    "Exploration",
    "Mèche de cheveux 4 à 6 semaines après les faits.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Cheveux", "Urines", "Sang", "Salive")))
C(Carte("v70-012-17", "012-10", "complications", "Violences sexuelles", "unique", 4,
    "Agression vécue « comme un film », hors de son corps : quel phénomène ?",
    ["Dissociation"],
    ["Péritraumatique", "Facteur de TSPT"],
    "Complication",
    "Dissociation péritraumatique : risque accru de stress post-traumatique.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Dissociation", "Dépersonnalisation toxique", "Accès maniaque", "Simulation")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-012-18", "012-01", "seuils", "Inceste", "unique", 5,
    "Rapport sexuel avec un ascendant : âge sous lequel aucun consentement ne compte ?",
    ["18 ans"],
    ["Loi de 2021", "Lien familial"],
    "Repère",
    "Hors famille, le seuil est de 15 ans ; il monte à 18 ans pour l’inceste.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+18 ans", "13 ans", "15 ans", "16 ans")))
C(Carte("v70-012-19", "012-04", "seuils", "Viol conjugal", "unique", 6,
    "Viol commis par le conjoint : peine maximale encourue ?",
    ["20 ans de réclusion"],
    ["Circonstance aggravante", "Crime"],
    "Durée",
    "Le viol simple est puni de 15 ans ; le lien conjugal est une circonstance aggravante.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+20 ans de réclusion", "5 ans d’emprisonnement", "7 ans d’emprisonnement", "10 ans de réclusion")))
C(Carte("v70-012-20", "012-06", "seuils", "Viol sur majeur", "unique", 6,
    "Viol sur une personne majeure : délai de prescription ?",
    ["20 ans"],
    ["Crime", "Victime adulte"],
    "Échéance",
    "Crime sur majeur : 20 ans ; sur mineur : 30 ans après la majorité.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+20 ans", "3 ans", "6 ans", "10 ans")))
C(Carte("v70-012-21", "012-06", "seuils", "Agression sexuelle", "unique", 6,
    "Agression sexuelle sur une personne majeure : délai de prescription ?",
    ["6 ans"],
    ["Délit", "Sans pénétration"],
    "Échéance",
    "C’est un délit : 6 ans, contre 20 ans pour le viol, qui est un crime.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+6 ans", "1 an", "3 ans", "20 ans")))
C(Carte("v70-012-22", "012-08", "signes", "Examen médico-légal", "unique", 6,
    "Fillette victime d’agression : quelle position pour l’examen génital ?",
    ["Sur le dos, en grenouille"],
    ["Sans spéculum", "Présence d’un proche"],
    "Geste",
    "Cuisses fléchies et écartées, sur les genoux d’un proche si besoin, sans spéculum avant la puberté.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Sur le dos, en grenouille", "Sur le ventre, jambes serrées", "Debout, penchée en avant", "Assise, genoux joints")))
C(Carte("v70-012-23", "012-09", "seuils", "Suivi après viol", "unique", 6,
    "Après un viol sans traitement préventif : dernière sérologie VIH à quel délai ?",
    ["6 semaines"],
    ["Test combiné", "Fenêtre sérologique"],
    "Échéance",
    "Un test de 4e génération négatif à 6 semaines exclut l’infection.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+6 semaines", "10 jours", "2 semaines", "6 mois")))
C(Carte("v70-012-24", "012-10", "signes", "Violences sexuelles", "unique", 6,
    "Fellation forcée récente : quelle lésion chercher au palais ?",
    ["Pétéchies"],
    ["Succion", "Examen de la bouche"],
    "Sémiologie",
    "La succion et le choc donnent des pétéchies ou ecchymoses du palais mou, vues quelques jours.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Pétéchies", "Aphtes", "Leucoplasie", "Muguet")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-012-25", "012-04", "sante-publique", "Violences sexuelles", "unique", 4,
    "Viol d’une femme majeure : dans combien de cas l’auteur est-il connu ?",
    ["≈ 90 %"],
    ["Entourage", "Conjoint ou ex-conjoint"],
    "Santé publique",
    "L’agresseur inconnu est l’exception.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+≈ 90 %", "≈ 5 %", "≈ 20 %", "≈ 40 %")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-012-26", "012-01", "sante-publique", "Violences sexuelles", "unique", 7,
    "Violences sexuelles : dans quelle proportion l’auteur est-il connu de la victime ?",
    ["Environ 9 fois sur 10"],
    ["Famille, conjoint, ami", "Idée reçue de l’inconnu"],
    "Seuil",
    "Une victime sur dix environ porte plainte.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Environ 9 fois sur 10", "Environ 1 fois sur 10", "Environ 3 fois sur 10", "Environ la moitié")))
C(Carte("v70-012-27", "012-04", "signes", "Violences conjugales", "unique", 7,
    "Suivi gynécologique : quel signe évoque des violences sexuelles passées ?",
    ["Refus de l’examen au spéculum"],
    ["Crispation, dissociation", "Demander l’accord à chaque geste"],
    "Sémiologie",
    "Proposer l’auto-insertion ou reporter l’examen.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+Refus de l’examen au spéculum", "Demande d’échographie", "Règles régulières", "Choix du prénom")))
C(Carte("v70-012-28", "012-07", "prises-en-charge", "Agression sexuelle", "unique", 6,
    "Viol récent, victime non immunisée : quelle hépatite prévenir ?",
    ["Hépatite B"],
    ["Vaccin sans délai", "Immunoglobulines selon l’agresseur"],
    "Prise en charge",
    "Aucun vaccin ni prophylaxie n’existe contre l’hépatite C.",
    ("HAS · Repérage des femmes victimes de violences au sein du couple (2019)", "https://www.has-sante.fr"), saisie=unique("+Hépatite B", "Hépatite C", "Hépatite A", "Hépatite E")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-012-29", "012-08", "prises-en-charge", "Violences sexuelles", "unique", 7,
    "Certificat après agression sexuelle : quelle mention est interdite ?",
    ["« Viol confirmé »"],
    ["Qualification juridique", "Rôle du juge"],
    "Prise en charge",
    "Décrire, sans interpréter.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+« Viol confirmé »", "« Lésion compatible »", "« Selon ses dires »", "« Prélèvement remis »")))
C(Carte("v70-012-30", "012-09", "medicaments", "Violences sexuelles", "unique", 7,
    "Après un viol : quels deux antibiotiques préviennent chlamydia et gonocoque ?",
    ["Ceftriaxone et doxycycline"],
    ["500 mg à 1 g IM", "100 mg deux fois par jour"],
    "Antibiothérapie",
    "Dépistage à répéter.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Ceftriaxone et doxycycline", "Amoxicilline et métronidazole", "Vancomycine et gentamicine", "Cotrimoxazole et fosfomycine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-012-31", "012-01", "sante-publique", "Violences sexuelles", "unique", 7,
    "Harcèlement sexuel : quel caractère des propos le définit ?",
    ["Répété et imposé"],
    ["Atteinte à la dignité", "Ou pression grave unique"],
    "Santé publique",
    "Délit : jusqu’à deux ans de prison.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Répété et imposé", "Unique et amical", "Secret", "Écrit seulement")))
C(Carte("v70-012-32", "012-01", "sante-publique", "Violences sexuelles", "unique", 7,
    "Viol : quelle qualification pénale ?",
    ["Crime"],
    ["Cour criminelle ou d’assises", "15 ans de réclusion"],
    "Santé publique",
    "Agression sexuelle : délit.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Crime", "Délit", "Contravention", "Faute civile")))
C(Carte("v70-012-33", "012-05", "sante-publique", "Médecine légale", "unique", 7,
    "Réquisition : que doit faire le médecin requis pour examiner un patient qu’il suit ?",
    ["Se récuser"],
    ["Conflit de rôle", "Médecin traitant ≠ expert"],
    "Santé publique",
    "Sauf urgence, seul médecin disponible.",
    ("Ordre des médecins · Signalement et certificats", "https://www.conseil-national.medecin.fr"), saisie=unique("+Se récuser", "Accepter sans rien dire", "Demander l’accord du patient", "Rédiger un faux motif")))
C(Carte("v70-012-34", "012-05", "sante-publique", "Médecine légale", "unique", 7,
    "Refus injustifié de déférer à une réquisition : quelle sanction ?",
    ["Amende"],
    ["3 750 euros", "Infraction pénale"],
    "Santé publique",
    "Article L. 4163-7 du Code de la santé publique.",
    ("Ordre des médecins · Signalement et certificats", "https://www.conseil-national.medecin.fr"), saisie=unique("+Amende", "Prison ferme systématique", "Aucune", "Radiation automatique")))
C(Carte("v70-012-35", "012-06", "sante-publique", "Violences sexuelles", "unique", 7,
    "Victime âgée et dépendante : quelle règle de consentement pour signaler ?",
    ["Accord non exigé"],
    ["Âge, maladie, handicap", "Incapacité à se protéger"],
    "Principe",
    "Article 226-14 du Code pénal.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Accord non exigé", "Accord écrit exigé", "Accord de la famille", "Accord du juge")))
C(Carte("v70-012-36", "012-06", "sante-publique", "Violences sexuelles", "unique", 7,
    "Un signalement judiciaire : quel temps employer pour les faits rapportés ?",
    ["Conditionnel et guillemets"],
    ["Jamais d’accusation", "Dires distingués des constats"],
    "Santé publique",
    "Ne pas nommer l’auteur comme coupable.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Conditionnel et guillemets", "Impératif", "Interprétation personnelle", "Affirmatif sans citation")))
C(Carte("v70-012-37", "012-10", "signes", "Violences sexuelles", "unique", 7,
    "Agression sexuelle : quelle zone corporelle montre des ecchymoses de préhension ?",
    ["Face interne des bras"],
    ["Et des cuisses", "Traces de doigts"],
    "Sémiologie",
    "Photographier avec une échelle.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Face interne des bras", "Plante des pieds", "Dos du nez", "Cuir chevelu")))
C(Carte("v70-012-38", "012-10", "signes", "Violences sexuelles", "unique", 7,
    "Après une agression sexuelle : quel risque psychique immédiat évaluer ?",
    ["Risque suicidaire"],
    ["Sidération, honte", "Avis psychiatrique"],
    "Sémiologie",
    "Consultation de psychotraumatologie.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Risque suicidaire", "Trouble du langage", "Trouble des apprentissages", "Démence")))
C(Carte("v70-012-39", "012-10", "sante-publique", "Violences sexuelles", "unique", 7,
    "Agression sexuelle : jusqu’à quand chercher l’ADN de l’agresseur au col ?",
    ["5 jours"],
    ["Écouvillons avant toilette", "Kit de réquisition"],
    "Délai",
    "Garder les vêtements dans du papier.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+5 jours", "1 heure", "1 mois", "6 mois")))
C(Carte("v70-012-40", "012-11", "sante-publique", "Mutilations sexuelles", "unique", 7,
    "Excision : qui propose la réparation du clitoris ?",
    ["Équipe pluridisciplinaire"],
    ["Chirurgien, sexologue, psychologue", "Remboursée"],
    "Acteur",
    "La chirurgie n’est pas toujours nécessaire.",
    ("OMS · Mutilations sexuelles féminines", "https://www.who.int"), saisie=unique("+Équipe pluridisciplinaire", "Sage-femme seule", "Infirmière scolaire", "Dermatologue")))
C(Carte("v70-012-41", "012-11", "signes", "Mutilations sexuelles", "unique", 7,
    "Type II de mutilation : quelles structures sont coupées en plus du clitoris ?",
    ["Petites lèvres"],
    ["Excision proprement dite", "Sans rétrécissement vulvaire"],
    "Sémiologie",
    "Type I : gland clitoridien.",
    ("OMS · Mutilations sexuelles féminines", "https://www.who.int"), saisie=unique("+Petites lèvres", "Urètre", "Hymen", "Glandes de Skene")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-012-42", "012-08", "prises-en-charge", "Agression sexuelle", "unique", 7,
    "Prélèvements après un viol : que porter pour éviter une contamination par votre ADN ?",
    ["Gants et masque"],
    ["À changer entre deux sites", "Scellés"],
    "Prise en charge",
    "Écouvillons secs, en double.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Gants et masque", "Lunettes seules", "Sabots", "Tablier de plomb")))
C(Carte("v70-012-43", "012-08", "biologie", "Agression sexuelle", "unique", 7,
    "Viol récent : quelle sérologie répéter à 3 mois ?",
    ["VIH"],
    ["TPE débuté", "Syphilis aussi"],
    "Biologie",
    "Le traitement post-exposition peut retarder la séroconversion.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+VIH", "Rubéole", "Toxoplasmose", "CMV")))
C(Carte("v71-012-01", "012-09", "medicaments", "Contraception à J4", "unique", 5,
    "Quelle pilule du lendemain agit encore quatre jours après un viol ?",
    ["Ulipristal"],
    ["Jusqu’à 120 heures", "DIU au cuivre aussi"],
    "Pilule",
    "Le lévonorgestrel est limité à 72 heures. Le dispositif au cuivre est le plus efficace.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Ulipristal", "Lévonorgestrel", "Désogestrel", "Œstradiol")))
C(Carte("v71-012-02", "012-09", "biologie", "Drogue fugace", "unique", 6,
    "Quelle drogue du violeur quitte l’urine en moins de douze heures ?",
    ["GHB"],
    ["Sang et urines au plus tôt", "Cheveux ensuite"],
    "Drogue",
    "On prélève sans attendre le dépôt de plainte, dans des tubes gardés au froid.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+GHB", "Cannabis", "Benzodiazépine longue", "Cocaïne")))
C(Carte("v71-012-03", "012-09", "biologie", "Trace tardive", "unique", 6,
    "Où cherche-t-on un sédatif quand l’urine est redevenue négative ?",
    ["Cheveux"],
    ["Prélever quatre semaines plus tard", "Un cm par mois"],
    "Prélèvement",
    "On coupe une mèche au ras de la peau, à l’arrière du crâne, sans l’arracher.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Cheveux", "Salive", "Selles", "Sueur")))
C(Carte("v71-012-04", "012-09", "medicaments", "Antibiotiques après viol", "unique", 7,
    "Quelle association prévient les IST bactériennes après une agression sexuelle ?",
    ["Ceftriaxone et doxycycline"],
    ["Gonocoque", "Chlamydia"],
    "Association",
    "On y ajoute au besoin la prophylaxie du VIH avant 48 heures et le vaccin hépatite B.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Ceftriaxone et doxycycline", "Amoxicilline et métronidazole", "Ciprofloxacine et rifampicine", "Vancomycine et gentamicine")))
C(Carte("v71-012-05", "012-01", "sante-publique", "Pénétration sans consentement", "unique", 3,
    "Comment la loi nomme-t-elle toute pénétration sexuelle imposée ?",
    ["Viol"],
    ["Crime", "Cour criminelle ou d’assises"],
    "Qualification",
    "L’acte bucco-génital imposé est aussi concerné.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Viol", "Agression sexuelle", "Harcèlement", "Exhibition")))
C(Carte("v71-012-06", "012-01", "sante-publique", "Geste imposé", "unique", 3,
    "Quelle infraction désigne un attouchement imposé sans pénétration ?",
    ["Agression sexuelle"],
    ["Délit", "Tribunal correctionnel"],
    "Infraction",
    "Fesses, seins, sexe, cuisses et bouche sont les zones retenues.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Agression sexuelle", "Viol", "Injure", "Harcèlement moral")))
C(Carte("v71-012-07", "012-01", "sante-publique", "Auteur connu", "unique", 4,
    "Combien d’agresseurs sexuels sur dix sont connus de la victime ?",
    ["Neuf"],
    ["Famille, couple, amis", "Peu de plaintes"],
    "Nombre",
    "L’inconnu dans la rue est l’exception.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Neuf", "Un", "Trois", "Cinq")))
C(Carte("v71-012-08", "012-01", "sante-publique", "Âge et inceste", "unique", 6,
    "Avant quel âge un acte sexuel avec un ascendant est-il un viol d’office ?",
    ["18 ans"],
    ["Loi de 2021", "15 ans hors famille"],
    "Âge",
    "Hors inceste, le seuil est 15 ans avec cinq ans d’écart.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+18 ans", "11 ans", "13 ans", "21 ans")))
C(Carte("v71-012-09", "012-01", "sante-publique", "Silence de la victime", "unique", 4,
    "Se taire ou rester immobile vaut-il un accord ?",
    ["Non"],
    ["Sidération", "Loi de 2025"],
    "Réponse",
    "Le consentement est libre, éclairé, spécifique, préalable et révocable.",
    ("Légifrance · Code pénal, articles 222-22 à 222-33 et 226-14", "https://www.legifrance.gouv.fr"), saisie=unique("+Non", "Oui, au-delà de 18 ans", "Oui, dans le couple", "Oui, sans violence")))
C(Carte("v71-012-10", "012-09", "biologie", "Urine des douze heures", "unique", 6,
    "Pourquoi le GHB échappe-t-il souvent aux analyses ?",
    ["Élimination rapide"],
    ["12 heures dans les urines", "Cheveux plus tard"],
    "Raison",
    "Une mèche se prélève quatre à six semaines après.",
    ("Société française de médecine légale · Prise en charge des victimes", "https://www.sfml.fr"), saisie=unique("+Élimination rapide", "Absence de toxicité", "Fixation osseuse", "Dégradation par l’air")))
