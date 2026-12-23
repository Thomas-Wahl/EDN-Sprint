"""Item 36 · Contraception."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

HAS = ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr")
OMS = ("OMS · Critères de recevabilité médicale pour l’adoption des méthodes contraceptives", "https://www.who.int")
CNGOF = ("CNGOF · Recommandations contraception (2018)", "https://www.cngof.fr")
ANSM = ("ANSM · Contraceptifs oraux combinés et risque thromboembolique", "https://ansm.sante.fr")
LOI = ("Légifrance · Code de la santé publique, stérilisation à visée contraceptive", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[36], theme={36: "gyn"}, icone={36: "shield"}, etiquette={36: "Contraception"})
C = LOT.cartes.append

C(Carte("ctr-modal", "36-01", "medicaments", "Méthodes contraceptives", "sort", 1,
    "Range chaque méthode : hormonale ou non hormonale ?",
    ["Hormonales : pilule, implant ; non hormonales : DIU cuivre, préservatif"],
    ["Choix éclairé de la patiente", "Efficacité variable"],
    "Hormonale ou non",
    "Méthodes hormonales : estroprogestatives (pilule, patch, anneau), progestatives (pilule, implant, injection, DIU au lévonorgestrel). Non hormonales : DIU au cuivre, barrières, méthodes naturelles, stérilisation.",
    HAS, saisie=tri("Hormonale", "Non hormonale", a=["Implant à l’étonogestrel", "Anneau vaginal", "DIU au lévonorgestrel"],
                    b=["DIU au cuivre", "Préservatif masculin", "Vasectomie"])))
C(Carte("ctr-op-voies", "36-02", "medicaments", "Estroprogestatifs : voies", "match", 2,
    "Associe chaque forme estroprogestative à son rythme",
    ["Patch : un par semaine"],
    ["Mêmes contre-indications quelle que soit la voie", "Éthinylestradiol ou estradiol"],
    "Voies",
    "Pilule : un comprimé par jour (21 ou 28 jours). Patch transdermique : un par semaine pendant 3 semaines. Anneau vaginal : 3 semaines puis 1 semaine d’arrêt. Le risque thrombotique ne diminue pas avec la voie non orale.",
    HAS, saisie=appariement(("Pilule", "Un comprimé par jour"), ("Patch", "Un par semaine"), ("Anneau vaginal", "Trois semaines sur quatre"))))
C(Carte("ctr-op-gen", "36-02", "medicaments", "Générations de pilules", "match", 3,
    "Associe chaque progestatif à sa génération",
    ["Lévonorgestrel : 2e génération"],
    ["Classement selon le progestatif", "Risque thrombotique variable"],
    "Progestatif",
    "1re génération : noréthistérone. 2e : lévonorgestrel. 3e : désogestrel, gestodène, norgestimate. Autres : drospirénone, diénogest, nomégestrol, chlormadinone, cyprotérone. Les 2e génération ont le plus faible risque thromboembolique.",
    ANSM, saisie=appariement(("Lévonorgestrel", "2e génération"), ("Désogestrel", "3e génération"), ("Noréthistérone", "1re génération"), ("Drospirénone", "Hors générations classiques"))))
C(Carte("ctr-proges", "36-03", "medicaments", "Contraceptions progestatives", "match", 2,
    "Associe chaque contraception progestative à sa durée d’action",
    ["Implant : 3 ans"],
    ["Sans estrogène", "Possibles si risque vasculaire"],
    "Durée",
    "Microprogestatif oral : quotidien, en continu. Implant à l’étonogestrel : 3 ans. Acétate de médroxyprogestérone injectable : toutes les 12 semaines. DIU au lévonorgestrel : 5 à 8 ans selon le dosage.",
    HAS, saisie=appariement(("Implant à l’étonogestrel", "3 ans"), ("Injection de médroxyprogestérone", "12 semaines"), ("Microprogestatif oral", "Un comprimé par jour en continu"),
                            ("DIU au lévonorgestrel 52 mg", "Jusqu’à 8 ans"))))
C(Carte("ctr-urg", "36-04", "medicaments", "Contraception d’urgence", "match", 2,
    "Associe chaque contraception d’urgence à son délai maximal",
    ["Lévonorgestrel : 72 heures"],
    ["Le plus tôt possible", "DIU au cuivre : la plus efficace"],
    "Délai",
    "Lévonorgestrel 1,5 mg : jusqu’à 72 h. Ulipristal acétate 30 mg : jusqu’à 120 h. DIU au cuivre : jusqu’à 5 jours, méthode la plus efficace. Délivrance en pharmacie sans ordonnance, gratuite.",
    HAS, saisie=appariement(("Lévonorgestrel 1,5 mg", "72 heures"), ("Ulipristal acétate", "120 heures"), ("DIU au cuivre", "5 jours"))))
C(Carte("ctr-urg2", "36-04", "prises-en-charge", "Contraception d’urgence : modalités", "truefalse", 2,
    "Vrai ou faux sur la contraception d’urgence",
    ["Sans ordonnance, gratuite"],
    ["Test de grossesse si retard de règles", "Préservatif jusqu’aux règles suivantes"],
    "Accès",
    "Les contraceptions d’urgence orales sont délivrées en pharmacie sans ordonnance et gratuitement, y compris aux mineures, sans consentement parental. Préservatif jusqu’aux règles suivantes et test de grossesse en cas de retard.",
    HAS, saisie=vrai_faux("V Elle est délivrée sans ordonnance | Elle est délivrée sur ordonnance", "F Une mineure doit avoir l’accord parental | Une mineure n’a pas besoin de l’accord parental", "V Le DIU au cuivre est la méthode la plus efficace | Le lévonorgestrel est la méthode la plus efficace",
                          "F L’ulipristal agit jusqu’à 10 jours | L’ulipristal agit jusqu’à 5 jours")))
C(Carte("ctr-meca", "36-05", "mecanismes", "Mécanismes d’action des contraceptions", "match", 4,
    "Associe chaque contraception à son mécanisme principal",
    ["Estroprogestatif : blocage de l’ovulation"],
    ["Action centrale ou locale", "Glaire cervicale"],
    "Mécanisme",
    "Estroprogestatifs : blocage gonadotrope de l’ovulation, plus atrophie endométriale et glaire épaisse. Microprogestatif au lévonorgestrel : glaire cervicale. DIU au cuivre : réaction inflammatoire toxique pour les spermatozoïdes. Contraception d’urgence orale : retard de l’ovulation.",
    CNGOF, saisie=appariement(("Pilule estroprogestative", "Blocage de l’ovulation"), ("DIU au cuivre", "Toxicité pour les spermatozoïdes"),
                              ("Microprogestatif au lévonorgestrel", "Épaississement de la glaire"), ("Ulipristal acétate", "Retard de l’ovulation"))))
C(Carte("ctr-barr", "36-06", "medicaments", "Méthodes barrières et naturelles", "truefalse", 1,
    "Vrai ou faux sur le préservatif et les méthodes naturelles",
    ["Seul le préservatif protège des IST"],
    ["Double protection", "Efficacité pratique limitée"],
    "IST",
    "Le préservatif (masculin ou féminin) est la seule méthode qui protège des IST ; son indice de Pearl pratique est d’environ 13. Les méthodes naturelles (retrait, abstinence périodique) sont peu efficaces ; la MAMA exige allaitement exclusif, aménorrhée et moins de 6 mois.",
    HAS, saisie=vrai_faux("V Le préservatif protège des IST | Le préservatif ne protège pas des IST", "F Le retrait est une méthode fiable | Le retrait n’est pas une méthode fiable", "V Le préservatif masculin est remboursé sur prescription | Le préservatif masculin n’est pas remboursé",
                          "V La méthode de l’allaitement exige une aménorrhée | La méthode de l’allaitement est fiable malgré le retour de couches")))
C(Carte("ctr-ci-op", "36-07", "prises-en-charge", "Contre-indications des estroprogestatifs", "multi", 1,
    "Contre-indications des estroprogestatifs ?",
    ["Thrombose, migraine avec aura, tabac après 35 ans, HTA"],
    ["Risque thromboembolique et artériel", "Rechercher systématiquement"],
    "Vasculaire",
    "Contre-indications : antécédent de thrombose veineuse ou artérielle, thrombophilie, migraine avec aura, tabagisme après 35 ans, HTA non contrôlée, diabète compliqué, dyslipidémie sévère, cancer du sein, hépatopathie sévère, post-partum de moins de 6 semaines.",
    OMS, saisie=multiple("+Antécédent de thrombose veineuse", "+Migraine avec aura", "+Tabagisme après 35 ans", "+Cancer du sein", "Nulliparité", "Acné")))
C(Carte("ctr-ci-diu", "36-07", "prises-en-charge", "Contre-indications du DIU et des progestatifs", "sort", 3,
    "Range chaque situation : contre-indication du DIU ou non ?",
    ["Infection génitale en cours : contre-indication"],
    ["Nulliparité possible", "Grossesse exclue avant pose"],
    "DIU",
    "DIU : contre-indiqué en cas de grossesse, infection génitale haute en cours, malformation utérine, saignements inexpliqués, cancer du col ou de l’endomètre ; maladie de Wilson pour le cuivre. La nulliparité et l’antécédent de GEU ne sont pas des contre-indications. Progestatifs : cancer du sein, thrombose évolutive, hépatopathie sévère.",
    OMS, saisie=tri("Contre-indication", "Pas une contre-indication", a=["Infection génitale haute en cours", "Saignements génitaux inexpliqués", "Grossesse"],
                    b=["Nulliparité", "Adolescente", "Antécédent de GEU"])))
C(Carte("ctr-1re", "36-08", "medicaments", "Estroprogestatif de première intention", "single", 2,
    "Pilule estroprogestative de première intention ?",
    ["2e génération au lévonorgestrel"],
    ["Plus faible risque thromboembolique", "Remboursée"],
    "Progestatif de référence",
    "En première intention, une pilule de 2e génération (lévonorgestrel + éthinylestradiol), qui a le risque thromboembolique le plus faible des combinés.",
    ANSM, saisie=unique("+2e génération au lévonorgestrel", "3e génération au gestodène", "Drospirénone", "Patch transdermique")))
C(Carte("ctr-cs", "36-09", "prises-en-charge", "Consultation de contraception", "multi", 2,
    "Éléments indispensables avant de prescrire une contraception hormonale ?",
    ["Antécédents thrombotiques, tabac, migraine, pression artérielle"],
    ["Examen gynécologique non obligatoire d’emblée", "Choix éclairé"],
    "Interrogatoire",
    "Rechercher antécédents personnels et familiaux de thrombose, facteurs de risque cardiovasculaire (tabac, HTA, diabète, dyslipidémie), migraine avec aura ; mesurer poids et pression artérielle. L’examen gynécologique et des seins peut être différé.",
    HAS, saisie=multiple("+Antécédents familiaux de thrombose", "+Tabagisme", "+Pression artérielle", "+Type de migraine", "Frottis cervical avant prescription", "Échographie pelvienne systématique")))
C(Carte("ctr-ei", "36-10", "medicaments", "Effets indésirables des contraceptifs", "match", 3,
    "Associe chaque contraception à son effet indésirable typique",
    ["Implant : saignements irréguliers"],
    ["Cause d’arrêt", "Informer avant"],
    "Tolérance",
    "Estroprogestatifs : thrombose veineuse, mastodynies, nausées, HTA. Implant et microprogestatifs : troubles du cycle (spotting, aménorrhée). Médroxyprogestérone injectable : prise de poids, perte osseuse. DIU au cuivre : règles abondantes et douloureuses.",
    HAS, saisie=appariement(("Pilule estroprogestative", "Thrombose veineuse"), ("Implant", "Saignements irréguliers"),
                            ("DIU au cuivre", "Règles abondantes"), ("Médroxyprogestérone injectable", "Perte de densité osseuse"))))
C(Carte("ctr-bio", "36-11", "biologie", "Bilan biologique sous estroprogestatif", "multi", 3,
    "Bilan biologique à l’initiation d’un estroprogestatif sans antécédent ?",
    ["Cholestérol total, triglycérides, glycémie à jeun"],
    ["Dans les 3 à 6 mois", "Thrombophilie seulement si antécédent familial"],
    "Lipides et glucose",
    "Sans facteur de risque : cholestérol total, triglycérides et glycémie à jeun dans les 3 à 6 mois suivant l’initiation, puis tous les 5 ans. Bilan de thrombophilie seulement si antécédent familial de thrombose au premier degré.",
    HAS, saisie=multiple("+Cholestérol total", "+Triglycérides", "+Glycémie à jeun", "Bilan de thrombophilie", "Dosage de FSH")))
C(Carte("ctr-presc", "36-12", "prises-en-charge", "Démarrage de la contraception", "truefalse", 3,
    "Vrai ou faux sur le démarrage d’une pilule",
    ["Démarrage rapide possible"],
    ["Début immédiat", "Préservatif 7 jours"],
    "Quick start",
    "Une pilule peut être débutée le premier jour des règles (efficace d’emblée) ou n’importe quel jour si une grossesse est exclue (démarrage rapide), avec préservatif pendant 7 jours. Les sages-femmes peuvent aussi prescrire une contraception.",
    HAS, saisie=vrai_faux("V La pilule débutée le premier jour des règles est efficace d’emblée | La pilule débutée le premier jour des règles impose 7 jours de préservatif", "V Le démarrage un autre jour impose 7 jours de préservatif | Le démarrage un autre jour est efficace d’emblée",
                          "F Il faut attendre un bilan lipidique avant de prescrire | Le bilan lipidique peut suivre la prescription", "V Les sages-femmes peuvent prescrire une contraception | Les médecins sont les prescripteurs exclusifs de contraception")))
C(Carte("ctr-pearl", "36-13", "scores", "Indice de Pearl", "order", 3,
    "Ordonne du plus efficace au moins efficace (usage courant)",
    ["Implant, DIU, pilule, préservatif"],
    ["Grossesses pour 100 femmes-années", "Écart théorique et pratique"],
    "Pearl",
    "Indice de Pearl pratique : implant 0,05, DIU au lévonorgestrel 0,2, DIU au cuivre 0,8, pilule environ 7 (0,3 en usage parfait), préservatif masculin 13, retrait 20. Les méthodes indépendantes de l’observance sont les plus efficaces.",
    HAS, saisie=ordre("Implant", "DIU au lévonorgestrel", "Pilule estroprogestative", "Préservatif masculin", "Retrait"),
    precisions=[P("Définition de l’indice de Pearl ?", ["Grossesses pour 100 femmes-années", "Nombre de grossesses pour 100 femmes par an"])]))
C(Carte("ctr-oubli", "36-14", "prises-en-charge", "Oubli de pilule", "order", 2,
    "Oubli de plus de 12 h d’une pilule combinée : ordonne la conduite",
    ["Prendre la pilule oubliée, poursuivre, préservatif 7 jours"],
    ["Rapport dans les 5 jours : urgence", "Enchaîner si fin de plaquette"],
    "Plus de 12 h",
    "Oubli de moins de 12 h : prendre le comprimé et poursuivre. Plus de 12 h : prendre le dernier oublié, poursuivre la plaquette, préservatif 7 jours, contraception d’urgence si rapport dans les 5 jours précédents ; si moins de 7 comprimés restants, enchaîner sans pause.",
    HAS, saisie=ordre("Prendre le comprimé oublié", "Poursuivre la plaquette", "Préservatif pendant 7 jours", "Contraception d’urgence si rapport récent"),
    precisions=[P("Délai d’oubli toléré pour un microprogestatif au lévonorgestrel ?", ["3 heures", "3 h"])]))
C(Carte("ctr-avantages", "36-15", "prises-en-charge", "Avantages et inconvénients", "sort", 3,
    "Range chaque argument : avantage du DIU au cuivre ou de l’implant ?",
    ["DIU cuivre : sans hormone ; implant : 3 ans"],
    ["Choix éclairé", "Méthodes de longue durée"],
    "Comparer",
    "DIU au cuivre : sans hormone, efficace jusqu’à 10 ans, utilisable en contraception d’urgence, mais règles plus abondantes. Implant : le plus efficace, pose simple au bras pour 3 ans, mais saignements irréguliers fréquents.",
    CNGOF, saisie=tri("DIU au cuivre", "Implant", a=["Aucune hormone", "Utilisable en contraception d’urgence"],
                      b=["Pose sous la peau du bras", "Méthode la plus efficace", "Durée de 3 ans"])))
C(Carte("ctr-interac", "36-16", "medicaments", "Interactions avec les contraceptifs", "multi", 2,
    "Médicaments diminuant l’efficacité des contraceptifs hormonaux ?",
    ["Inducteurs enzymatiques : rifampicine, carbamazépine, millepertuis"],
    ["Cytochrome P450 3A4", "DIU ou préservatif pendant le traitement"],
    "Inducteurs",
    "Les inducteurs enzymatiques (rifampicine, carbamazépine, phénytoïne, phénobarbital, topiramate, millepertuis, certains antirétroviraux) réduisent l’efficacité ; préférer un DIU ou la médroxyprogestérone. Inversement, les estroprogestatifs diminuent la lamotrigine.",
    HAS, saisie=multiple("+Rifampicine", "+Carbamazépine", "+Millepertuis", "+Phénytoïne", "Amoxicilline", "Paracétamol")))
C(Carte("ctr-suivi", "36-17", "prises-en-charge", "Suivi d’une contraception", "truefalse", 3,
    "Vrai ou faux sur le suivi d’une contraception",
    ["Revoir à 3 mois puis chaque année"],
    ["Pression artérielle", "Fils du DIU"],
    "Suivi",
    "Revoir la patiente à 3 mois puis chaque année (pression artérielle, poids, tolérance). Bilan lipidique et glycémique tous les 5 ans sous estroprogestatif. Après pose de DIU, contrôle à 1 à 3 mois (fils, tolérance).",
    HAS, saisie=vrai_faux("V Une consultation à 3 mois est recommandée | Le premier contrôle est recommandé à 2 ans", "V La pression artérielle est mesurée à chaque consultation | La pression artérielle n’est mesurée qu’à la prescription initiale",
                          "F L’échographie annuelle du DIU est systématique | L’échographie annuelle du DIU n’est pas systématique", "V Le bilan lipidique est refait tous les 5 ans | Le bilan lipidique est refait tous les ans")))
C(Carte("ctr-risquev", "36-18", "prises-en-charge", "Contraception et risque vasculaire", "single", 3,
    "Femme de {36-45} ans, fumeuse, hypertendue : contraception adaptée ?",
    ["DIU ou progestatif"],
    ["Estroprogestatifs contre-indiqués", "Sevrage tabagique"],
    "Sans estrogène",
    "En cas de risque vasculaire (tabac après 35 ans, HTA, diabète, dyslipidémie, migraine avec aura), préférer une méthode sans estrogène : DIU (cuivre ou lévonorgestrel), implant, microprogestatif.",
    OMS, saisie=unique("+DIU au cuivre", "Pilule de 2e génération", "Patch estroprogestatif", "Anneau vaginal")))
C(Carte("ctr-mineure", "36-19", "sante-publique", "Contraception de la mineure", "truefalse", 2,
    "Vrai ou faux sur la contraception chez une mineure",
    ["Pas de consentement parental requis"],
    ["Secret médical", "Gratuité jusqu’à 26 ans"],
    "Confidentialité",
    "Une mineure peut obtenir une contraception sans consentement parental, avec respect du secret ; elle est prise en charge à 100 % et anonymement jusqu’à 26 ans (contraceptifs remboursables, consultation, examens). Tous les moyens sont possibles, y compris le DIU.",
    LOI, saisie=vrai_faux("V Le consentement parental n’est pas requis | Le consentement parental est requis", "V La contraception est gratuite jusqu’à 26 ans | La contraception n’est gratuite que jusqu’à 15 ans", "F Le DIU est interdit avant 18 ans | Le DIU est possible avant 18 ans",
                          "F Les parents doivent être informés | Les parents n’ont pas à être informés")))
C(Carte("ctr-steril", "36-20", "sante-publique", "Stérilisation à visée contraceptive", "multi", 2,
    "Conditions légales de la stérilisation à visée contraceptive ?",
    ["Majeur, information, délai de réflexion de 4 mois"],
    ["Loi de 2001", "Vasectomie ou méthode tubaire"],
    "Loi",
    "Stérilisation (loi du 4 juillet 2001) : personne majeure, information écrite, délai de réflexion de 4 mois, consentement écrit ; interdite chez le mineur, et chez le majeur protégé sauf décision du juge. Femme : salpingectomie ou clips par cœlioscopie. Homme : vasectomie, efficace après spermogramme de contrôle à 3 mois.",
    LOI, saisie=multiple("+Personne majeure", "+Délai de réflexion de 4 mois", "+Consentement écrit", "Accord du conjoint", "Au moins deux enfants"),
    precisions=[P("Examen confirmant l’efficacité d’une vasectomie ?", ["Spermogramme", "Spermogramme à 3 mois"])]))

C(Carte("ctr-ancien", "36-07", "prises-en-charge", "Anciennes règles de contraception", "sort", 3,
    "Contraception : ancienne règle ou règle actuelle ?",
    ["Actuelle : DIU possible chez la nullipare"],
    ["Piège fréquent des annales", "Recommandations abandonnées"],
    "Ancienne ou actuelle",
    "Les concepteurs utilisent volontiers les règles abandonnées comme distracteurs. Actuel (HAS) : DIU possible chez la nullipare et l’adolescente, examen gynécologique différable à la première prescription, contraception d’urgence orale sans ordonnance et gratuite.",
    HAS, saisie=tri("Ancienne règle", "Règle actuelle", a=["DIU contre-indiqué chez la nullipare", "Examen gynécologique obligatoire avant la pilule"],
                    b=["DIU possible chez la nullipare", "Examen gynécologique différable", "Contraception d’urgence sans ordonnance"])))
LOT.combos += [
    ("Contre-indications", ["ctr-ci-op", "ctr-ci-diu", "ctr-risquev", "ctr-1re"]),
    ("Urgence et oubli", ["ctr-urg", "ctr-urg2", "ctr-oubli", "ctr-interac"]),
]

# --- variantes 2026-12 ---
C(Carte("ctr-v-modal", "036-01", "medicaments", "Modalités de contraception", "truefalse", 5,
    "Modalités de contraception : vrai ou faux ?",
    ["Hormonale, DIU, barrière, naturelle, définitive"],
    ["LARC", "Cuivre", "Préservatif"],
    "Panorama",
    "Contraceptions : hormonales œstroprogestatives (pilule, patch, anneau), progestatives (pilule, implant, injection, DIU au lévonorgestrel), DIU au cuivre (non hormonal), barrières (préservatifs masculin et féminin, diaphragme, spermicides), méthodes naturelles, stérilisation. Les méthodes de longue durée (implant, DIU) sont les plus efficaces en usage courant.",
    HAS, saisie=vrai_faux("V Le DIU au cuivre est non hormonal | Le DIU au cuivre libère un progestatif",
                          "V L’implant est une méthode de longue durée | L’implant se renouvelle chaque mois",
                          "F Le patch contient seulement un progestatif | Le patch contient un œstrogène et un progestatif")))
C(Carte("ctr-v-proges", "036-03", "medicaments", "Contraceptions progestatives", "single", 6,
    "Contraception progestative injectable : intervalle entre deux injections ?",
    ["12 semaines"],
    ["Médroxyprogestérone", "Intramusculaire", "Trimestre"],
    "Durée d’action",
    "Contraceptions progestatives : pilule microprogestative (désogestrel, drospirénone, prise continue), implant à l’étonogestrel (3 ans), DIU au lévonorgestrel (3 à 8 ans selon le modèle), injection de médroxyprogestérone tous les 3 mois (12 semaines), réservée aux situations où les autres méthodes ne conviennent pas (perte osseuse, prise de poids).",
    HAS, saisie=unique("+12 semaines", "1 semaine", "52 semaines", "156 semaines")))
C(Carte("ctr-v-barr", "036-06", "medicaments", "Contraceptions barrières et naturelles", "match", 5,
    "Associe chaque méthode à sa caractéristique.",
    ["Préservatif : IST ; retrait : peu fiable"],
    ["IST", "Fiabilité", "Cycle"],
    "Méthodes non hormonales",
    "Le préservatif (masculin ou féminin) est la seule méthode qui protège des IST ; son efficacité contraceptive en usage courant est modeste (≈ 13 % d’échecs à 1 an). Méthodes naturelles (retrait, abstinence périodique, température, glaire) : peu fiables. MAMA (allaitement exclusif) : efficace jusqu’à 6 mois sous conditions strictes.",
    OMS, saisie=appariement(("Préservatif", "Protection contre les IST"), ("Retrait", "Efficacité faible"), ("Méthode MAMA", "Allaitement exclusif"))))
C(Carte("ctr-v-steril", "036-20", "medicaments", "Stérilisation contraceptive", "truefalse", 5,
    "Stérilisation à visée contraceptive : vrai ou faux ?",
    ["Personne majeure, délai de 4 mois"],
    ["Loi de 2001", "Vasectomie", "Consentement"],
    "Législation",
    "La stérilisation à visée contraceptive (loi de 2001) est accessible à toute personne majeure, après information et un délai de réflexion de 4 mois entre la première consultation et l’intervention, avec consentement écrit. Pas d’accord du conjoint ni de condition d’âge ou de nombre d’enfants. Femme : ligature, clips ou salpingectomie. Homme : vasectomie.",
    LOI, saisie=vrai_faux("V La vasectomie est une méthode masculine | La vasectomie est une méthode féminine",
                          "V Un consentement écrit est requis | Un accord oral suffit",
                          "F L’accord du conjoint est requis | L’accord du conjoint n’est pas requis")))
C(Carte("ctr-v-ei", "036-10", "medicaments", "Effets indésirables des contraceptifs", "truefalse", 6,
    "Tolérance des contraceptifs hormonaux : vrai ou faux ?",
    ["Œstroprogestatifs : risque thromboembolique veineux"],
    ["Thrombose", "Saignements", "Génération"],
    "Balance",
    "Œstroprogestatifs : risque thromboembolique veineux (plus élevé avec les progestatifs de 3e-4e génération), artériel chez la fumeuse de plus de 35 ans, HTA, céphalées, mastodynies. Progestatifs : troubles des règles (spotting, aménorrhée), acné. DIU au cuivre : règles plus abondantes et douloureuses.",
    ANSM, saisie=vrai_faux("V Les pilules de 2e génération sont privilégiées en première intention | Les pilules de 4e génération sont privilégiées en première intention",
                           "V Le DIU au cuivre peut rendre les règles plus abondantes | Le DIU au cuivre supprime les règles",
                           "F Les microprogestatifs ont un risque thrombotique supérieur aux œstroprogestatifs | Les microprogestatifs ont un risque thrombotique moindre")))
C(Carte("ctr-v-urgence", "036-13", "medicaments", "Contraception d’urgence", "match", 6,
    "Associe chaque contraception d’urgence à son délai d’utilisation.",
    ["Lévonorgestrel : 72 h ; ulipristal : 5 j ; DIU : 5 j"],
    ["Rapport", "Délai", "Efficacité"],
    "Vitesse",
    "Contraception d’urgence : DIU au cuivre (le plus efficace, jusqu’à 5 jours après le rapport), ulipristal acétate (jusqu’à 120 h), lévonorgestrel 1,5 mg (jusqu’à 72 h, efficacité décroissante). Les comprimés sont sans ordonnance, gratuits en pharmacie. Efficacité réduite par les inducteurs enzymatiques (lévonorgestrel à double dose ou DIU).",
    HAS, saisie=appariement(("Lévonorgestrel", "Jusqu’à 72 heures"), ("Ulipristal", "Jusqu’à 120 heures"), ("DIU au cuivre", "Jusqu’à 5 jours, le plus efficace"))))
C(Carte("ctr-v-interac", "036-16", "medicaments", "Interactions et contraception", "single", 6,
    "Femme sous carbamazépine voulant une contraception fiable. Choix ?",
    ["DIU"],
    ["Inducteur", "Non concerné", "Utérin"],
    "Insensible aux inducteurs",
    "Les inducteurs enzymatiques (rifampicine, carbamazépine, phénytoïne, phénobarbital, millepertuis, certains antirétroviraux) diminuent l’efficacité des contraceptions hormonales orales, du patch, de l’anneau et de l’implant. Préférer un DIU (cuivre ou lévonorgestrel) ou l’injection de médroxyprogestérone.",
    HAS, saisie=unique("+DIU", "Pilule microprogestative", "Implant", "Anneau vaginal")))
C(Carte("ctr-w-modal-diu", "036-01", "medicaments", "Modalités de contraception", "single", 6,
    "Durée d’efficacité d’un DIU au cuivre ?",
    ["5 à 10 ans"],
    ["Intra-utérin", "Années", "Pose"],
    "Longue durée",
    "Le DIU au cuivre est efficace 5 à 10 ans selon le modèle ; le DIU au lévonorgestrel 3 à 8 ans ; l’implant à l’étonogestrel 3 ans. Ce sont des contraceptions de longue durée réversibles.",
    HAS, saisie=unique("+5 à 10 ans", "6 mois", "1 an", "20 ans sans contrôle")))
C(Carte("ctr-w-proges-implant", "036-03", "medicaments", "Contraception progestative", "single", 6,
    "Implant contraceptif : effet indésirable le plus fréquent ?",
    ["Saignements irréguliers"],
    ["Cycle", "Spotting", "Arrêt"],
    "Cause d’abandon",
    "L’implant à l’étonogestrel (3 ans) entraîne fréquemment des saignements irréguliers ou une aménorrhée, principale cause de retrait. Il n’augmente pas le risque thromboembolique.",
    HAS, saisie=unique("+Saignements irréguliers", "Thrombose veineuse", "Hypertension sévère", "Prise de poids de 20 kg")))
C(Carte("ctr-w-barr-ist", "036-06", "prises-en-charge", "Contraceptions barrières", "truefalse", 6,
    "Méthodes barrières et naturelles : vrai ou faux ?",
    ["Préservatif : protection contre les IST"],
    ["Infections", "Retrait", "Fiabilité"],
    "Transmission sexuelle",
    "Le préservatif (masculin ou féminin) est la méthode qui protège des IST ; son efficacité contraceptive en usage courant est modérée. Les méthodes naturelles (retrait, abstinence périodique) sont peu fiables.",
    HAS, saisie=vrai_faux("V Le retrait est peu fiable | Le retrait est très fiable",
                          "V Le préservatif féminin existe | Le préservatif est réservé aux hommes",
                          "V Le préservatif peut compléter une autre méthode | Le préservatif est incompatible avec la pilule")))
C(Carte("ctr-w-steril-delai", "036-20", "sante-publique", "Stérilisation à visée contraceptive", "single", 6,
    "Stérilisation à visée contraceptive : délai légal de réflexion ?",
    ["4 mois"],
    ["Consentement", "Écrit", "Majeur"],
    "Loi de 2001",
    "La stérilisation à visée contraceptive (ligature tubaire, vasectomie) est autorisée chez la personne majeure, après information, avec un délai de réflexion de 4 mois et un consentement écrit. Interdite chez le mineur.",
    LOI, saisie=unique("+4 mois", "7 jours", "1 an", "48 heures")))
C(Carte("ctr-w-ei-op", "036-10", "medicaments", "Effets indésirables", "single", 6,
    "Effet indésirable grave des œstroprogestatifs ?",
    ["Thrombose veineuse"],
    ["Éthinylestradiol", "Phlébite", "Embolie"],
    "Risque vasculaire",
    "Les œstroprogestatifs augmentent le risque thromboembolique veineux (surtout la première année, plus avec les 3e-4e générations) et, plus rarement, artériel (AVC, infarctus) chez la fumeuse ou l’hypertendue.",
    ANSM, saisie=unique("+Thrombose veineuse", "Aplasie médullaire", "Insuffisance surrénale", "Fibrose pulmonaire")))
C(Carte("ctr-w-urg-diu", "036-13", "medicaments", "Contraception d’urgence", "single", 6,
    "Contraception d’urgence la plus efficace ?",
    ["DIU au cuivre"],
    ["Pose", "Cinq jours", "Efficacité"],
    "Méthode mécanique",
    "Le DIU au cuivre, posé jusqu’à 5 jours après le rapport, est la contraception d’urgence la plus efficace et assure ensuite une contraception. Ulipristal : jusqu’à 120 h ; lévonorgestrel : jusqu’à 72 h.",
    HAS, saisie=unique("+DIU au cuivre", "Lévonorgestrel 1,5 mg", "Ulipristal acétate", "Pilule œstroprogestative doublée")))
C(Carte("ctr-w-interac-rif", "036-16", "medicaments", "Interactions médicamenteuses", "single", 6,
    "Femme sous pilule œstroprogestative débutant de la rifampicine : conduite ?",
    ["Méthode non hormonale"],
    ["Inducteur", "Cuivre", "Préservatif"],
    "Inducteur enzymatique",
    "La rifampicine (inducteur enzymatique puissant) diminue l’efficacité des contraceptifs hormonaux (pilules, implant, patch) : utiliser une méthode non hormonale (DIU au cuivre, préservatifs) pendant le traitement et 4 semaines après.",
    HAS, saisie=unique("+Méthode non hormonale", "Poursuivre la pilule sans changement", "Doubler la dose de pilule", "Passer à une micropilule progestative")))
C(Carte("ctr-w-op-anneau", "036-02", "medicaments", "Œstroprogestatifs", "single", 6,
    "Anneau vaginal œstroprogestatif : rythme d’utilisation ?",
    ["3 semaines puis 1 semaine sans"],
    ["Vagin", "Mensuel", "Pause"],
    "Cycle",
    "L’anneau vaginal combiné est laissé en place 3 semaines puis retiré 1 semaine ; le patch se change chaque semaine pendant 3 semaines, suivi d’une semaine sans. Mêmes contre-indications que la pilule combinée.",
    HAS, saisie=unique("+3 semaines puis 1 semaine sans", "Changé chaque jour", "Laissé en place 1 an", "Posé juste avant chaque rapport sexuel")))
C(Carte("ctr-w-urg-ulipri", "036-04", "medicaments", "Contraception d’urgence", "truefalse", 6,
    "Contraception d’urgence hormonale : vrai ou faux ?",
    ["Ulipristal jusqu’à 120 heures"],
    ["Délai", "Pharmacie", "Mineure"],
    "Le plus tôt possible",
    "Lévonorgestrel jusqu’à 72 h, ulipristal acétate jusqu’à 120 h, d’autant plus efficaces que la prise est précoce ; délivrés en pharmacie sans ordonnance, gratuitement. Moins efficaces en cas de surpoids.",
    HAS, saisie=vrai_faux("V L’ulipristal est utilisable jusqu’à 120 h | L’ulipristal est utilisable jusqu’à 24 h",
                          "V La délivrance est possible sans ordonnance | Une ordonnance est exigée",
                          "V L’efficacité baisse avec le délai | L’efficacité augmente avec le délai")))
C(Carte("ctr-w-1re-vf", "036-08", "medicaments", "Choix d’un œstroprogestatif", "truefalse", 6,
    "Première prescription d’une pilule combinée : vrai ou faux ?",
    ["2e génération au lévonorgestrel"],
    ["Progestatif", "Thrombose", "Risque"],
    "Moindre risque",
    "En première intention, une pilule combinée de 2e génération au lévonorgestrel est recommandée (risque thromboembolique plus faible que les 3e et 4e générations).",
    ANSM, saisie=vrai_faux("V Le lévonorgestrel est privilégié | Le désogestrel est privilégié",
                           "V Les 3e générations ont un risque thrombotique plus élevé | Les 3e générations ont un risque plus faible",
                           "V Le choix tient compte du risque vasculaire | Le choix ignore le risque vasculaire")))
C(Carte("ctr-w-cs-ta", "036-09", "signes", "Consultation avant contraception", "single", 6,
    "Avant un œstroprogestatif : mesure clinique indispensable ?",
    ["Pression artérielle"],
    ["Tension", "Brassard", "HTA"],
    "Contre-indication à éliminer",
    "Avant de prescrire un œstroprogestatif : interrogatoire (antécédents thrombotiques personnels et familiaux, migraine avec aura, tabac), mesure de la pression artérielle et du poids. Examen gynécologique non obligatoire à la première consultation.",
    HAS, saisie=unique("+Pression artérielle", "Examen des seins sous échographie", "Frottis cervical", "Électrocardiogramme")))
C(Carte("ctr-w-bio", "036-11", "biologie", "Bilan biologique sous œstroprogestatif", "single", 6,
    "Bilan biologique à l’initiation d’un œstroprogestatif sans facteur de risque : délai ?",
    ["Dans les 3 à 6 mois"],
    ["Lipides", "Glycémie", "Initiation"],
    "Après le début",
    "Sans facteur de risque, le bilan (cholestérol total, triglycérides, glycémie à jeun) est réalisé 3 à 6 mois après le début ; il précède la prescription en cas d’antécédent personnel ou familial de dyslipidémie ou de diabète.",
    HAS, saisie=unique("+Dans les 3 à 6 mois", "Avant la prescription chez chaque femme", "Chaque mois", "Pas de bilan")))
C(Carte("ctr-w-presc-quick", "036-12", "medicaments", "Prescription d’une contraception", "single", 6,
    "Démarrage d’une pilule en dehors des règles (quick start) : mesure associée ?",
    ["Préservatif 7 jours"],
    ["Délai", "Protection", "Grossesse"],
    "Efficacité différée",
    "Le démarrage rapide (quick start) est possible à tout moment du cycle si une grossesse est raisonnablement exclue, avec préservatifs pendant les 7 premiers jours (2 jours pour une pilule progestative).",
    HAS, saisie=unique("+Préservatif 7 jours", "Abstinence de 3 mois", "Pas de mesure associée", "Test de grossesse quotidien")))
C(Carte("ctr-w-oubli", "036-14", "prises-en-charge", "Oubli de pilule", "truefalse", 6,
    "Oubli de pilule combinée de plus de 12 heures : vrai ou faux ?",
    ["Prendre le comprimé oublié et préservatif 7 jours"],
    ["Rapport", "Urgence", "Plaquette"],
    "Risque de grossesse",
    "Oubli de plus de 12 h : prendre le comprimé oublié, poursuivre la plaquette, préservatifs 7 jours ; contraception d’urgence si rapport dans les 5 jours précédents. Si l’oubli survient dans les 7 derniers comprimés actifs, enchaîner sans pause.",
    HAS, saisie=vrai_faux("V Une contraception d’urgence se discute après un rapport récent | Une contraception d’urgence n’a pas d’intérêt",
                          "V La plaquette est poursuivie | La plaquette est arrêtée",
                          "V Les préservatifs sont utilisés 7 jours | Les préservatifs sont utilisés 1 jour")))
C(Carte("ctr-w-avantages", "036-15", "medicaments", "Avantages et inconvénients", "single", 6,
    "Avantage non contraceptif du DIU au lévonorgestrel ?",
    ["Réduction des ménorragies"],
    ["Règles", "Saignement", "Endomètre"],
    "Effet local",
    "Le DIU au lévonorgestrel diminue l’abondance des règles (indiqué dans les ménorragies fonctionnelles) et les dysménorrhées. Le DIU au cuivre peut au contraire augmenter les règles.",
    HAS, saisie=unique("+Réduction des ménorragies", "Protection contre les IST", "Prévention de l’ostéoporose", "Hausse de la libido")))
C(Carte("ctr-w-risquev", "036-18", "medicaments", "Contraception à risque vasculaire", "truefalse", 6,
    "Contraception chez une femme à risque vasculaire : vrai ou faux ?",
    ["Œstroprogestatifs contre-indiqués si fumeuse après 35 ans"],
    ["Tabac", "Âge", "Migraine"],
    "Terrain vasculaire",
    "Les œstroprogestatifs sont contre-indiqués chez la fumeuse de plus de 35 ans, en cas de migraine avec aura, d’HTA non contrôlée, d’antécédent thromboembolique. Alternatives : DIU, implant, pilule progestative.",
    OMS, saisie=vrai_faux("V La migraine avec aura les contre-indique | La migraine avec aura les autorise",
                          "V Le DIU est une alternative | Le DIU est contre-indiqué en cas de risque vasculaire",
                          "V L’implant progestatif reste possible | L’implant progestatif est contre-indiqué")))
C(Carte("ctr-w-mineure", "036-19", "sante-publique", "Contraception de la mineure", "single", 6,
    "Mineure demandant une contraception sans ses parents : conduite ?",
    ["Prescription confidentielle"],
    ["Secret", "Gratuité", "Consentement"],
    "Droit de la mineure",
    "La mineure peut obtenir une contraception sans consentement parental, de façon confidentielle et gratuite (prise en charge à 100 % jusqu’à 25 ans), y compris la contraception d’urgence en pharmacie.",
    HAS, saisie=unique("+Prescription confidentielle", "Accord parental exigé", "Refus jusqu’à 18 ans", "Signalement au procureur de la République")))
C(Carte("ctr-w-ci-diu", "036-07", "medicaments", "Contre-indications du DIU", "single", 6,
    "Contre-indication à la pose d’un DIU ?",
    ["Infection génitale haute en cours"],
    ["Salpingite", "Pelvis", "Pose"],
    "Situation aiguë",
    "Contre-indications du DIU : grossesse, infection génitale haute en cours ou récente, saignements inexpliqués, malformation utérine, cancer du col ou de l’endomètre. La nulliparité n’est pas une contre-indication.",
    OMS, saisie=unique("+Infection génitale haute en cours", "Nulliparité", "Âge de 17 ans", "Antécédent de césarienne programmée ancienne")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("ctr-s-eff1", "036-13", "prises-en-charge", "Efficacité", "single", 5,
    "Méthodes contraceptives les plus efficaces en usage courant ?",
    ["Indépendantes de l’observance"],
    ["Implant", "DIU", "Oubli"],
    "Efficacité",
    "Les méthodes indépendantes de l’observance (implant, DIU, stérilisation) sont les plus efficaces en usage courant ; la pilule a un indice de Pearl de 0,3 en usage parfait mais bien plus élevé en usage courant ; efficacité réduite par les inducteurs enzymatiques.",
    HAS, saisie=unique("+Indépendantes de l’observance", "Pilules œstroprogestatives", "Préservatifs masculins", "Méthodes naturelles d’observation du cycle")))
C(Carte("ctr-s-eff2", "036-13", "medicaments", "Contraception d’urgence et inducteur", "single", 6,
    "Femme sous inducteur enzymatique : contraception d’urgence recommandée ?",
    ["DIU au cuivre"],
    ["Interaction", "Pose", "5 jours"],
    "Urgence",
    "Les contraceptions d’urgence hormonales voient leur efficacité réduite par les inducteurs enzymatiques ; le DIU au cuivre, posé jusqu’à 5 jours après le rapport, est la méthode d’urgence la plus efficace.",
    HAS, saisie=unique("+DIU au cuivre", "Lévonorgestrel simple dose", "Ulipristal acétate", "Pilule œstroprogestative")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("ctr-q-int1", "036-16", "medicaments", "Lamotrigine", "single", 6,
    "Œstroprogestatif chez une patiente sous lamotrigine : interaction ?",
    ["Baisse de la lamotrigine"],
    ["Glucuronidation", "Épilepsie", "Crises"],
    "Interaction",
    "Les inducteurs enzymatiques (rifampicine, carbamazépine, phénytoïne, millepertuis, certains antirétroviraux) diminuent l’efficacité des contraceptions hormonales orales (préférer un DIU, poursuivre 4 semaines après l’arrêt de l’inducteur) ; à l’inverse, les estroprogestatifs diminuent la lamotrigine.",
    ANSM, saisie=unique("+Baisse de la lamotrigine", "Hausse de la lamotrigine", "Échec de la pilule", "Interaction sans conséquence")))
C(Carte("ctr-q-int2", "036-16", "medicaments", "Millepertuis", "single", 5,
    "Plante inductrice enzymatique réduisant l’efficacité de la pilule ?",
    ["Millepertuis"],
    ["Phytothérapie", "Antidépresseur", "Inducteur"],
    "Interaction",
    "Le millepertuis est un inducteur enzymatique qui diminue l’efficacité des contraceptifs hormonaux.",
    ANSM, saisie=unique("+Millepertuis", "Valériane", "Camomille", "Passiflore en gélules")))
C(Carte("ctr-q-int3", "036-16", "seuils", "Après l’inducteur", "single", 6,
    "Arrêt d’un inducteur enzymatique : durée de contraception complémentaire ensuite ?",
    ["4 semaines"],
    ["Persistance", "Induction", "Délai"],
    "Durée",
    "L’effet inducteur persiste après l’arrêt : maintenir une contraception non hormonale 4 semaines après la dernière prise de l’inducteur.",
    ANSM, saisie=unique("+4 semaines", "24 heures", "3 jours", "6 mois et demi")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("ctr-j-ci1", "036-07", "medicaments", "Post-partum", "single", 5,
    "Post-partum non allaitant : délai avant estroprogestatif ?",
    ["6 semaines"],
    ["Thrombose", "Accouchement", "Risque veineux"],
    "Délai",
    "Contre-indications des estroprogestatifs : antécédent thromboembolique, thrombophilie, migraine avec aura, tabac après 35 ans, HTA, post-partum de moins de 6 semaines (risque veineux), cancer du sein ; DIU : infection génitale en cours, malformation utérine, saignement inexpliqué.",
    HAS, saisie=unique("+6 semaines", "3 jours", "6 mois", "1 an après l’accouchement")))
C(Carte("ctr-j-ci2", "036-07", "medicaments", "Progestatif seul : CI", "single", 6,
    "Contre-indication commune à toutes les contraceptions progestatives ?",
    ["Cancer du sein"],
    ["Hormonodépendant", "Tumeur", "Absolue"],
    "Contre-indication",
    "Le cancer du sein évolutif ou récent contre-indique toute contraception hormonale, y compris progestative seule ; on propose un DIU au cuivre.",
    HAS, saisie=unique("+Cancer du sein", "Tabagisme", "Âge de 40 ans", "Varices des membres inférieurs")))
C(Carte("ctr-j-op1", "036-02", "medicaments", "Patch : thrombose", "truefalse", 5,
    "Estroprogestatifs non oraux : vrai ou faux ?",
    ["Même risque vasculaire"],
    ["Voie", "Patch"],
    "Principe",
    "Patch (un par semaine 3 semaines sur 4), anneau vaginal (3 semaines puis 1 semaine sans) : le risque thrombotique ne diminue pas avec la voie non orale ; mêmes contre-indications que la pilule combinée ; progestatifs de 2e génération (lévonorgestrel) préférés.",
    ANSM, saisie=vrai_faux("V Le patch garde les contre-indications de la pilule | Le patch n’a pas de contre-indication vasculaire",
                           "V Le risque thrombotique persiste par voie vaginale | Le risque thrombotique disparaît par voie vaginale",
                           "F Le patch se change chaque jour | Le patch se change chaque semaine")))
C(Carte("ctr-j-pr1", "036-03", "medicaments", "DIU hormonal : durée", "single", 5,
    "DIU au lévonorgestrel : durée d’action selon le dosage ?",
    ["5 à 8 ans"],
    ["Dispositif", "Lévonorgestrel", "Dosage"],
    "Durée",
    "Progestatifs : pilule microprogestative (désogestrel), implant à l’étonogestrel (3 ans), injection de médroxyprogestérone tous les 3 mois (réservée aux situations où les autres méthodes ne conviennent pas), DIU au lévonorgestrel (5 à 8 ans selon le dosage).",
    HAS, saisie=unique("+5 à 8 ans", "1 an", "3 mois", "15 ans quel que soit le dosage")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ctr-f-bio1", "036-11", "biologie", "Contraception : thrombophilie", "single", 6,
    "Œstroprogestatif : indication d’un bilan de thrombophilie ?",
    ["Thrombose familiale au premier degré"],
    ["Famille", "Phlébite"],
    "Indication",
    "Initiation d’un œstroprogestatif sans facteur de risque : bilan lipidique et glycémie dans les 3 à 6 mois ; il précède la prescription en cas d’antécédent personnel ou familial ; bilan de thrombophilie seulement si antécédent familial de thrombose au premier degré.",
    HAS, saisie=unique("+Thrombose familiale au premier degré", "Première prescription", "Tabagisme", "Âge > 25 ans")))
C(Carte("ctr-f-av1", "036-15", "medicaments", "Implant : inconvénient", "single", 5,
    "Implant à l’étonogestrel : inconvénient principal ?",
    ["Saignements irréguliers"],
    ["Cycle", "Tolérance"],
    "Inconvénient",
    "DIU au cuivre : sans hormone, mais règles plus abondantes ; DIU au lévonorgestrel : diminue l’abondance des règles, indiqué dans les ménorragies fonctionnelles ; implant : efficace 3 ans mais saignements irréguliers fréquents.",
    HAS, saisie=unique("+Saignements irréguliers", "Prise de poids massive", "Risque thrombotique élevé", "Efficacité faible")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ctr-d-cs1", "036-09", "prises-en-charge", "Examen avant contraception", "single", 4,
    "Première prescription contraceptive : examen gynécologique obligatoire ?",
    ["Non"],
    ["Différé", "Interrogatoire"],
    "Pas d’emblée",
    "Avant un œstroprogestatif : interrogatoire (antécédents personnels et familiaux thrombotiques, facteurs de risque cardiovasculaire, tabac, migraine avec aura), poids, pression artérielle. L’examen gynécologique et des seins peut être différé ; bilan lipidique et glycémie selon les facteurs de risque.",
    HAS, saisie=unique("+Non", "Oui", "Oui, avec frottis", "Non, sauf chez la mineure")))
C(Carte("ctr-d-cs2", "036-09", "biologie", "Bilan avant œstroprogestatif", "single", 5,
    "Œstroprogestatif chez une femme sans facteur de risque : bilan biologique ?",
    ["Cholestérol, triglycérides, glycémie"],
    ["Dans les 3-6 mois", "Lipides"],
    "Bilan",
    "Bilan glucido-lipidique (cholestérol total, triglycérides, glycémie à jeun) dans les 3 à 6 mois après la mise sous œstroprogestatif, plus tôt si facteur de risque. Pas de bilan de thrombophilie systématique sans antécédent familial.",
    HAS, saisie=unique("+Cholestérol, triglycérides, glycémie", "Bilan de thrombophilie", "Dosage de la FSH", "Dosage de la prolactine")))
C(Carte("ctr-d-nat1", "036-06", "prises-en-charge", "MAMA", "single", 4,
    "Méthode de l’allaitement maternel (MAMA) : efficace jusqu’à quand ?",
    ["6 mois"],
    ["Aménorrhée", "Exclusif"],
    "Durée",
    "MAMA : efficace jusqu’à 6 mois après l’accouchement si allaitement exclusif et aménorrhée. Préservatif masculin : seule méthode qui protège des IST ; indice de Pearl pratique ≈ 13 (13 % d’échecs à 1 an). Méthodes naturelles (abstinence périodique, température) : efficacité modeste.",
    OMS, saisie=unique("+6 mois", "6 semaines", "1 an", "2 ans")))
C(Carte("ctr-d-ster1", "036-20", "prises-en-charge", "Vasectomie", "single", 4,
    "Vasectomie : contrôle avant de considérer la contraception efficace ?",
    ["Spermogramme à 3 mois"],
    ["Délai", "Azoospermie"],
    "Contrôle",
    "Stérilisation contraceptive (loi du 4 juillet 2001) : personne majeure, information, délai de réflexion de 4 mois, sans condition d’âge ni de nombre d’enfants ; interdite chez le mineur, chez le majeur protégé sur décision du juge. Femme : ligature ou clips par cœlioscopie. Homme : vasectomie efficace après spermogramme de contrôle à 3 mois.",
    LOI, saisie=unique("+Spermogramme à 3 mois", "Échographie scrotale", "Dosage de la testostérone", "Dosage de la LH")))
C(Carte("ctr-d-ster2", "036-20", "prises-en-charge", "Conditions légales", "truefalse", 5,
    "Stérilisation contraceptive : vrai ou faux ?",
    ["Loi de 2001"],
    ["Majeur", "Délai"],
    "Loi",
    "Loi du 4 juillet 2001 : majeur, information, délai de réflexion de 4 mois, pas de condition d’âge ou de nombre d’enfants. Interdite chez le mineur.",
    LOI, saisie=vrai_faux("V Aucun nombre d’enfants n’est exigé | Il faut au moins deux enfants", "V Elle est interdite chez le mineur | Elle est permise chez le mineur", "V Le délai de réflexion est de 4 mois | Le délai de réflexion est de 15 jours")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ctr-b-ei1", "036-10", "complications", "Estroprogestatifs : risque veineux", "single", 4,
    "Estroprogestatif : progestatifs au risque veineux le plus élevé ?",
    ["3e-4e génération"],
    ["Thrombose", "Lévonorgestrel"],
    "Génération",
    "Contraceptifs hormonaux : risque thromboembolique veineux augmenté avec les estroprogestatifs, plus élevé avec les progestatifs de 3e-4e génération (désogestrel, gestodène, drospirénone) qu’avec le lévonorgestrel ; risque artériel chez la fumeuse de plus de 35 ans. Effets fréquents : troubles du cycle, spotting, mastodynies, céphalées, prise de poids modérée, acné ou baisse de libido.",
    HAS, saisie=unique("+3e-4e génération", "1re génération", "2e génération", "Lévonorgestrel en microdose")))
C(Carte("ctr-b-ei2", "036-10", "complications", "Effets indésirables mineurs", "multi", 5,
    "Contraception hormonale : effets indésirables fréquents ?",
    ["Spotting, mastodynies, céphalées, troubles du cycle"],
    ["Tolérance", "Bénins"],
    "Effets",
    "Spotting, troubles du cycle, mastodynies, céphalées, prise de poids modérée.",
    HAS, saisie=multiple("+Spotting", "+Mastodynies", "+Troubles du cycle", "Hirsutisme sévère", "Hypothyroïdie")))
C(Carte("ctr-b-ei3", "036-10", "complications", "Risque artériel", "single", 5,
    "Estroprogestatif : situation à risque artériel majeur ?",
    ["Fumeuse de plus de 35 ans"],
    ["Infarctus", "Tabac"],
    "Terrain",
    "Tabac après 35 ans : contre-indication des estroprogestatifs (infarctus, AVC).",
    HAS, saisie=unique("+Fumeuse de plus de 35 ans", "Femme de 20 ans sans facteur de risque", "Nullipare de 25 ans", "Antécédent d’acné")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ctr-n-cop1", "036-08", "prises-en-charge", "Pilule de 1re intention", "single", 4,
    "Contraception estroprogestative de 1re intention : progestatif ?",
    ["Lévonorgestrel"],
    ["2e génération", "Thrombose"],
    "Molécule",
    "En première intention : pilule de 2e génération (lévonorgestrel) avec éthinylestradiol ≤ 30 µg, au moindre risque thromboembolique, après recherche des contre-indications (tabac après 35 ans, antécédent thromboembolique, migraine avec aura, HTA, thrombophilie).",
    HAS, saisie=unique("+Lévonorgestrel", "Désogestrel associé à l’éthinylestradiol", "Cyprotérone associée à l’éthinylestradiol", "Drospirénone associée à l’éthinylestradiol")))
C(Carte("ctr-n-cop2", "036-08", "prises-en-charge", "Dose d’estrogène", "single", 5,
    "Pilule de 1re intention : dose d’éthinylestradiol ?",
    ["≤ 30 µg"],
    ["Minidosée", "Thrombose"],
    "Dose",
    "Pilule minidosée : éthinylestradiol ≤ 30 µg (20 à 30 µg) associé au lévonorgestrel.",
    ANSM, saisie=unique("+≤ 30 µg", "50 µg", "100 µg", "Pas d’estrogène")))
C(Carte("ctr-n-qs1", "036-12", "prises-en-charge", "Quick start", "single", 4,
    "Quick start : quand débuter la contraception ?",
    ["N’importe quel jour"],
    ["Grossesse exclue", "Protection"],
    "Début",
    "Quick start : la contraception est possible à tout moment du cycle si une grossesse est raisonnablement exclue, avec une contraception complémentaire 7 jours pour une pilule estroprogestative, 2 jours pour une pilule progestative.",
    HAS, saisie=unique("+N’importe quel jour", "Le 1er jour des règles, pas avant", "Après un test sanguin de grossesse à J14", "Après la consultation suivante")))
C(Carte("ctr-n-qs2", "036-12", "prises-en-charge", "Protection complémentaire progestative", "single", 5,
    "Pilule progestative débutée en quick start : protection complémentaire ?",
    ["2 jours"],
    ["Préservatif", "Délai"],
    "Durée",
    "Protection complémentaire (préservatif) : 7 jours pour une pilule estroprogestative, 2 jours pour une pilule progestative.",
    HAS, saisie=unique("+2 jours", "7 jours", "21 jours", "1 mois")))
C(Carte("ctr-n-urg1", "036-12", "prises-en-charge", "Contraception d’urgence la plus efficace", "single", 4,
    "Contraception d’urgence la plus efficace ?",
    ["DIU au cuivre"],
    ["5 jours", "Pose"],
    "Méthode",
    "Contraception d’urgence : DIU au cuivre (≤ 5 jours, la plus efficace), ulipristal (≤ 5 jours), lévonorgestrel 1,5 mg (≤ 72 h).",
    HAS, saisie=unique("+DIU au cuivre", "Lévonorgestrel 1,5 mg", "Ulipristal acétate", "Pilule estroprogestative double dose")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ctr-r-vas1", "036-18", "medicaments", "Contraception et risque vasculaire", "single", 4,
    "Femme fumeuse, migraine avec aura : contraception ?",
    ["Sans estrogène"],
    ["Thrombose", "AVC"],
    "Risque vasculaire",
    "Risque vasculaire (antécédent thromboembolique, HTA non contrôlée, migraine avec aura, tabac après 35 ans, dyslipidémie, diabète compliqué) : préférer une méthode sans estrogène : DIU au cuivre ou au lévonorgestrel, implant, microprogestatif.",
    HAS, saisie=unique("+Sans estrogène", "Pilule combinée de 2e génération", "Anneau vaginal", "Patch estroprogestatif")))
C(Carte("ctr-r-min1", "036-19", "sante-publique", "Contraception de la mineure", "truefalse", 4,
    "Mineure, gratuité et secret de la contraception : vrai ou faux ?",
    ["Évaluer"],
    ["Secret", "Gratuité"],
    "Prescription",
    "Consultation et contraception prises en charge à 100 % (jusqu’à 25 ans révolus), sans autorisation parentale, avec respect du secret ; contraception d’urgence gratuite et sans ordonnance en pharmacie.",
    LOI, saisie=vrai_faux("V Pas d’autorisation parentale | Autorisation parentale exigée", "V Contraception d’urgence gratuite en pharmacie | Contraception d’urgence réservée à la prescription médicale", "V Secret respecté vis-à-vis des parents | Parents informés par le médecin")))
C(Carte("ctr-r-mod1", "036-01", "medicaments", "Durée des contraceptions", "match", 4,
    "Associer contraception et durée d’action",
    ["Associer"],
    ["LARC", "Efficacité"],
    "Méthodes",
    "Contraceptions réversibles de longue durée, les plus efficaces en usage courant : implant 3 ans, DIU au lévonorgestrel 3 à 8 ans selon le modèle, DIU au cuivre 5 à 10 ans ; injection trimestrielle ; autres : estroprogestatives, microprogestatifs, barrières (préservatif, diaphragme), stérilisation.",
    HAS, saisie=appariement(("Implant", "3 ans"), ("DIU au cuivre", "5 à 10 ans"), ("Injection progestative", "12 semaines"), ("DIU au lévonorgestrel", "3 à 8 ans"))))
C(Carte("ctr-r-urg1", "036-04", "medicaments", "Contraception d’urgence : délais", "match", 4,
    "Associer contraception d’urgence et délai maximal",
    ["Associer"],
    ["Rapport", "Précoce"],
    "Urgence",
    "DIU au cuivre jusqu’à 5 jours (le plus efficace) ; ulipristal jusqu’à 120 h ; lévonorgestrel jusqu’à 72 h ; méthodes hormonales d’autant plus efficaces que la prise est précoce ; préservatif jusqu’aux règles suivantes ; test de grossesse en cas de retard.",
    HAS, saisie=appariement(("Lévonorgestrel", "72 h"), ("Ulipristal", "120 h"), ("DIU au cuivre", "5 jours"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ctr-o-mec1", "036-05", "mecanismes", "Mécanismes des contraceptifs", "match", 4,
    "Contraceptif et mécanisme principal : appariez.",
    ["Appariement"],
    ["Contraceptif", "Endomètre"],
    "Mécanismes",
    "Estroprogestatif : blocage de l’ovulation. DIU au cuivre : réaction inflammatoire toxique pour les gamètes. Microprogestatif lévonorgestrel : épaississement de la glaire. Ulipristal : retard de l’ovulation (urgence).",
    HAS, saisie=appariement(("Estroprogestatif", "Blocage de l’ovulation"), ("DIU au cuivre", "Inflammation toxique pour les gamètes"), ("Microprogestatif lévonorgestrel", "Glaire épaissie"), ("Ulipristal", "Ovulation retardée"))))
C(Carte("ctr-o-urg1", "036-05", "medicaments", "Contraception d’urgence", "unique", 4,
    "Contraception d’urgence la plus efficace ?",
    ["DIU au cuivre"],
    ["Rapport non protégé", "Cinq jours"],
    "Urgence",
    "DIU au cuivre : la plus efficace, posable jusqu’à 5 jours après le rapport (ou l’ovulation). Ulipristal : jusqu’à 120 h ; lévonorgestrel 1,5 mg : jusqu’à 72 h, sans ordonnance, gratuit en pharmacie.",
    HAS, saisie=unique("+DIU au cuivre", "Lévonorgestrel oral", "Ulipristal oral", "Œstrogène fortement dosé")))
C(Carte("ctr-o-sui1", "036-17", "biologie", "Suivi d’une contraception estroprogestative", "multiple", 3,
    "Estroprogestatif : bilan biologique de suivi ?",
    ["Cholestérol total", "Triglycérides", "Glycémie à jeun"],
    ["Trois à six mois", "Cinq ans"],
    "Surveillance",
    "Bilan lipidique (cholestérol total, triglycérides) et glycémie à jeun 3 à 6 mois après le début, puis tous les 5 ans si normaux ; plus tôt si antécédent familial. Pas d’hémostase systématique sauf antécédent thromboembolique familial.",
    HAS, saisie=multiple("+Cholestérol total", "+Triglycérides", "+Glycémie à jeun", "Hémostase d’emblée", "Dosage de l’estradiol")))
C(Carte("ctr-o-sui2", "036-17", "prises-en-charge", "Suivi après pose de DIU", "unique", 3,
    "Après pose de DIU : contrôle ?",
    ["Consultation à 1-3 mois"],
    ["Fils", "Expulsion"],
    "DIU",
    "Consultation de contrôle 1 à 3 mois après la pose (vérifier les fils, tolérance, éliminer une expulsion), puis annuelle ; échographie seulement si les fils ne sont pas visibles ou en cas de douleur.",
    HAS, saisie=unique("+Consultation à 1-3 mois", "Échographie mensuelle la première année", "Premier contrôle à 5 ans", "Hystéroscopie à 6 mois")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ctr-c-pea1", "036-13", "methodologie", "Efficacité théorique et pratique", "unique", 3,
    "Pilule : indice de Pearl en usage parfait ?",
    ["0,3"],
    ["Contraception", "Échecs"],
    "Efficacité",
    "La pilule a un indice de Pearl de 0,3 en usage parfait, mais bien plus élevé (≈ 7-9) en usage courant ; l’implant (0,05) et les DIU ont une efficacité pratique proche de la théorique.",
    HAS, saisie=unique("+0,3", "9", "18", "28")))
C(Carte("ctr-c-pea2", "036-13", "medicaments", "Classer les contraceptions", "order", 3,
    "Indice de Pearl pratique : du plus efficace au moins efficace ?",
    ["Implant", "DIU au cuivre", "Pilule", "Préservatif masculin"],
    ["Efficacité", "Usage courant"],
    "Classement",
    "Indice de Pearl pratique : implant 0,05 ; DIU au lévonorgestrel 0,2 ; DIU au cuivre 0,8 ; pilule ≈ 7 ; préservatif masculin ≈ 13 ; méthodes naturelles plus élevées.",
    HAS, saisie=ordre("Implant", "DIU au cuivre", "Pilule", "Préservatif masculin")))
C(Carte("ctr-c-urg1", "036-13", "medicaments", "Contraception d’urgence", "truefalse", 3,
    "Contraception d’urgence : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rapport", "Délai"],
    "Urgence",
    "Le DIU au cuivre, la méthode la plus efficace, est posé jusqu’à 5 jours après le rapport ; ulipristal jusqu’à 5 jours, lévonorgestrel jusqu’à 3 jours ; les inducteurs enzymatiques réduisent l’efficacité des méthodes hormonales (double dose de lévonorgestrel ou DIU).",
    HAS, saisie=vrai_faux("V DIU au cuivre jusqu’à 5 jours | DIU au cuivre jusqu’à 24 heures", "V Inducteurs : efficacité hormonale réduite | Inducteurs : efficacité hormonale accrue", "V DIU au cuivre le plus efficace | Lévonorgestrel le plus efficace")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ctr-p-pro1", "036-03", "medicaments", "Contraceptions progestatives", "match", 3,
    "Contraception progestative et inconvénient typique : appariez.",
    ["Appariement"],
    ["Contraception", "Effets"],
    "Tolérance",
    "Implant : saignements irréguliers, principale cause de retrait. Injection d’acétate de médroxyprogestérone : perte osseuse, prise de poids, réservée aux situations où les autres méthodes ne conviennent pas. Microprogestatif oral : prise à heure fixe. Aucun n’augmente le risque thromboembolique.",
    HAS, saisie=appariement(("Implant", "Saignements irréguliers"), ("Injection trimestrielle", "Perte osseuse"), ("Pilule microprogestative", "Prise à heure fixe"))))
C(Carte("ctr-p-pro2", "036-03", "medicaments", "Progestatifs et thrombose", "truefalse", 3,
    "Contraceptions progestatives seules : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Contraception", "Veines"],
    "Tolérance",
    "Les contraceptions progestatives seules n’augmentent pas le risque thromboembolique ; l’injectable expose à une perte osseuse et une prise de poids ; les saignements irréguliers sont la principale cause de retrait de l’implant.",
    HAS, saisie=vrai_faux("V Pas de hausse du risque thromboembolique | Hausse du risque thromboembolique", "V Injectable : perte osseuse | Injectable : gain de densité osseuse", "V Implant retiré surtout pour saignements | Implant retiré surtout pour acné")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("ctr-n2-int2", "036-16", "medicaments", "Lamotrigine et estroprogestatifs", "unique", 4,
    "Estroprogestatif chez une épileptique sous lamotrigine : risque ?",
    ["Baisse de la lamotrigine"],
    ["Pilule", "Épilepsie"],
    "Interaction",
    "Les estroprogestatifs diminuent la lamotrigine (risque de crises) ; inversement, les inducteurs (carbamazépine, rifampicine, certains antirétroviraux) réduisent l’efficacité des contraceptifs hormonaux.",
    ANSM, saisie=unique("+Baisse de la lamotrigine", "Toxidermie par surdosage", "Contraception inefficace", "Hépatite médicamenteuse")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("ctr-q2-ci1", "036-07", "medicaments", "Contre-indications contraceptives", "match", 3,
    "Contraception et contre-indication : appariez.",
    ["Appariement"],
    ["Contraception", "Contre-indication"],
    "Contre-indication",
    "Estroprogestatifs : antécédent thromboembolique, migraine avec aura, tabac > 35 ans, diabète compliqué, dyslipidémie sévère, hépatopathie sévère. DIU au cuivre : maladie de Wilson, malformation utérine, infection génitale en cours. Progestatifs : cancer du sein, accident thromboembolique évolutif.",
    HAS, saisie=appariement(("Estroprogestatif", "Migraine avec aura"), ("DIU au cuivre", "Maladie de Wilson"), ("Microprogestatif", "Cancer du sein évolutif"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("ctr-r2-ei1", "036-10", "medicaments", "Effets indésirables des contraceptifs", "match", 3,
    "Contraceptif et effet indésirable typique : appariez.",
    ["Appariement"],
    ["Contraception", "Tolérance"],
    "Tolérance",
    "Estroprogestatifs : thrombose veineuse (surtout 1re année, tabac après 35 ans = contre-indication), mastodynies, nausées. Microprogestatifs et implant : saignements irréguliers, spottings. DIU au cuivre : ménorragies, dysménorrhée. Acétate de médroxyprogestérone injectable : prise de poids modérée, baisse de densité osseuse.",
    HAS, saisie=appariement(("Estroprogestatif", "Thrombose veineuse"), ("Implant", "Saignements irréguliers"), ("DIU au cuivre", "Ménorragies"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("ctr-s2-bil1", "036-11", "biologie", "Œstroprogestatif : bilan", "truefalse", 3,
    "Bilan à l’initiation d’un œstroprogestatif : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pilule", "Prescription"],
    "Bilan",
    "Sans facteur de risque : bilan glucido-lipidique (cholestérol total, triglycérides, glycémie à jeun) dans les 3 à 6 mois après l’initiation, puis tous les 5 ans. En cas d’antécédent personnel ou familial (dyslipidémie, thrombose), il précède la prescription. Pas de bilan de thrombophilie systématique hors antécédent familial.",
    HAS, saisie=vrai_faux("V Bilan lipidique dans les 3 à 6 mois | Bilan lipidique avant chaque boîte", "V Renouvelé tous les 5 ans | Renouvelé chaque mois", "V Antécédent : bilan avant prescription | Antécédent : bilan inutile")))
C(Carte("ctr-s2-diu1", "036-15", "medicaments", "Avantages des contraceptions", "match", 3,
    "Associer chaque contraception à un avantage à expliquer.",
    ["Appariement"],
    ["Contraception", "Conseil"],
    "Bénéfices",
    "DIU au lévonorgestrel : diminue l’abondance des règles, indiqué dans les ménorragies fonctionnelles et les dysménorrhées. DIU au cuivre : sans hormone, contraception d’urgence possible. Implant : très efficace, 3 ans. Œstroprogestatif : régularise les cycles, réduit l’acné. Préservatif : protège des IST.",
    HAS, saisie=appariement(("DIU au lévonorgestrel", "Règles moins abondantes"), ("DIU au cuivre", "Sans hormone"), ("Préservatif", "Protection contre les IST"), ("Implant", "Efficace 3 ans"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("ctr-z2-ind2", "036-16", "medicaments", "Contraceptions non affectées par les inducteurs", "multiple", 2,
    "Inducteur enzymatique au long cours : contraceptions restant efficaces ?",
    ["DIU au cuivre", "DIU au lévonorgestrel", "Médroxyprogestérone injectable"],
    ["Contraception", "Cytochrome"],
    "Choix",
    "Les inducteurs enzymatiques (rifampicine, carbamazépine, phénytoïne, certains antirétroviraux, millepertuis) réduisent l’efficacité des contraceptifs hormonaux oraux, de l’implant et du patch. Restent efficaces : DIU au cuivre, DIU au lévonorgestrel, injection de médroxyprogestérone.",
    HAS, saisie=multiple("+DIU au cuivre", "+DIU au lévonorgestrel", "+Médroxyprogestérone injectable", "Implant à l’étonogestrel", "Pilule œstroprogestative")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ctr-a3-ei1", "036-10", "medicaments", "Effets fréquents des contraceptifs hormonaux", "multiple", 2,
    "Contraceptifs hormonaux : effets indésirables fréquents ?",
    ["Mastodynies", "Baisse de libido", "Spotting"],
    ["Pilule", "Tolérance"],
    "Fréquents",
    "Effets fréquents : spotting, mastodynies, céphalées, nausées, prise de poids modérée, baisse de libido, acné (progestatifs). Grave : thrombose veineuse (œstroprogestatifs). Tabac après 35 ans = contre-indication des œstroprogestatifs.",
    HAS, saisie=multiple("+Mastodynies", "+Baisse de libido", "+Spotting", "Hirsutisme majeur", "Cytolyse hépatique")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ctr-b3-bil1", "036-09", "biologie", "Œstroprogestatif : bilan biologique", "unique", 2,
    "Œstroprogestatif sans facteur de risque : quand faire le bilan glucido-lipidique ?",
    ["Dans les 3 à 6 mois"],
    ["Pilule", "Prescription"],
    "Délai",
    "Avant une contraception hormonale : rechercher antécédents personnels et familiaux (thrombose), facteurs de risque cardiovasculaire, tabac, PA, poids ; examen gynécologique et des seins non obligatoire à la première consultation (peut être différé) ; bilan glucido-lipidique dans les 3 à 6 mois après la mise sous œstroprogestatif (avant si facteurs de risque).",
    HAS, saisie=unique("+Dans les 3 à 6 mois", "Avant la prescription", "Après 5 ans d’utilisation", "À partir de 35 ans")))
C(Carte("ctr-b3-pres1", "036-06", "seuils", "Préservatif : efficacité pratique", "unique", 2,
    "Préservatif masculin : taux d’échec en usage courant à 1 an ?",
    ["Environ 13 %"],
    ["Barrière", "Contraception"],
    "Échec",
    "Le préservatif masculin est la seule méthode protégeant contre les IST, mais son efficacité contraceptive en usage courant est modeste (indice de Pearl pratique d’environ 13, ≈ 13 % d’échecs à 1 an). Méthodes naturelles (retrait, abstinence périodique) peu fiables ; MAMA efficace jusqu’à 6 mois sous conditions.",
    HAS, saisie=unique("+Environ 13 %", "Environ 0,3 %", "Environ 1 %", "Environ 50 %")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ctr-c3-ci1", "036-07", "medicaments", "Œstroprogestatifs : contre-indications métaboliques", "multiple", 2,
    "Contre-indications métaboliques ou hépatiques des œstroprogestatifs ?",
    ["Diabète compliqué", "Dyslipidémie sévère", "Hépatopathie sévère"],
    ["Contraception", "Hormones"],
    "Métabolique",
    "Contre-indications des estroprogestatifs : antécédent de thrombose, thrombophilie, migraine avec aura, tabac après 35 ans, HTA, diabète compliqué, dyslipidémie sévère, hépatopathie sévère, cancer du sein ; DIU : infection génitale en cours, malformation utérine ; cancer du sein : contre-indication de toute contraception hormonale, y compris progestative seule.",
    HAS, saisie=multiple("+Diabète compliqué", "+Dyslipidémie sévère", "+Hépatopathie sévère", "Nulliparité", "Asthme")))
C(Carte("ctr-c3-avt1", "036-15", "medicaments", "Œstroprogestatif : avantages", "multiple", 2,
    "Contraception œstroprogestative : bénéfices non contraceptifs ?",
    ["Régularisation des cycles", "Réduction de l’acné", "Moins de dysménorrhées"],
    ["Contraception", "Bénéfices"],
    "Bénéfices",
    "Œstroprogestatif : régularise les cycles, réduit l’acné et les dysménorrhées, diminue le risque de cancer de l’ovaire et de l’endomètre. DIU au lévonorgestrel : indiqué dans les ménorragies fonctionnelles. Implant : saignements irréguliers. DIU au cuivre : sans hormone, longue durée.",
    HAS, saisie=multiple("+Régularisation des cycles", "+Réduction de l’acné", "+Moins de dysménorrhées", "Prévention des thromboses", "Prévention des IST")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ctr-d3-ci1", "036-08", "medicaments", "Œstroprogestatifs : contre-indications", "multiple", 2,
    "Contraception œstroprogestative : contre-indications ?",
    ["Migraine avec aura", "Tabac après 35 ans", "Antécédent thromboembolique"],
    ["Pilule", "Thrombose"],
    "CI",
    "Pilule minidosée de deuxième génération (lévonorgestrel) en première intention, après recherche des contre-indications : antécédent thromboembolique, thrombophilie, tabac après 35 ans, migraine avec aura, HTA non contrôlée, diabète compliqué, cancer du sein, hépatopathie sévère.",
    HAS, saisie=multiple("+Migraine avec aura", "+Tabac après 35 ans", "+Antécédent thromboembolique", "Dysménorrhée", "Acné")))
C(Carte("ctr-d3-oub1", "036-14", "prises-en-charge", "Oubli de moins de 12 h", "unique", 1,
    "Oubli de pilule combinée de moins de 12 heures : conduite ?",
    ["Prendre le comprimé et continuer"],
    ["Pilule", "Oubli"],
    "Conduite",
    "Oubli de moins de 12 h : prendre le comprimé oublié, poursuivre normalement, pas de risque ; plus de 12 h : prendre le comprimé, poursuivre, préservatif 7 jours, contraception d’urgence si rapport dans les 5 jours précédents, et si moins de 7 comprimés restants enchaîner sans pause.",
    HAS, saisie=unique("+Prendre le comprimé et continuer", "Préservatif pendant 7 jours", "Contraception d’urgence", "Arrêter la plaquette et en recommencer une nouvelle le lendemain")))
C(Carte("ctr-d3-vasc1", "036-18", "medicaments", "Risque vasculaire : contraceptions", "multiple", 2,
    "Femme à risque vasculaire : contraceptions possibles ?",
    ["DIU au cuivre", "Implant à l’étonogestrel", "Microprogestatif"],
    ["Contraception", "Thrombose"],
    "Possibles",
    "Femme à risque vasculaire (tabac après 35 ans, HTA, diabète compliqué, migraine avec aura, d’antécédent thromboembolique) : préférer une méthode sans estrogène : DIU au cuivre ou au lévonorgestrel, implant, microprogestatif (désogestrel).",
    HAS, saisie=multiple("+DIU au cuivre", "+Implant à l’étonogestrel", "+Microprogestatif", "Anneau vaginal œstroprogestatif", "Patch œstroprogestatif")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("ctr-f3-ipp1", "036-16", "medicaments", "Contraception : contraceptifs et anticonvulsivants", "multiple", 2,
    "Contraception sous inducteur enzymatique : méthodes efficaces ?",
    ["DIU au cuivre", "DIU au lévonorgestrel", "Médroxyprogestérone injectable"],
    ["Contraception", "Interaction"],
    "Méthodes",
    "Interactions avec les contraceptifs hormonaux : inducteurs enzymatiques (rifampicine, carbamazépine, phénytoïne, topiramate, millepertuis, certains antirétroviraux) diminuent l’efficacité des œstroprogestatifs, microprogestatifs et de l’implant ; méthodes conservant leur efficacité : DIU au cuivre, DIU au lévonorgestrel, injection de médroxyprogestérone ; contraception d’urgence : lévonorgestrel double dose ou DIU.",
    ANSM, saisie=multiple("+DIU au cuivre", "+DIU au lévonorgestrel", "+Médroxyprogestérone injectable", "Implant à l’étonogestrel", "Pilule œstroprogestative standard")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ctr-g3-nat1", "036-06", "prises-en-charge", "Méthode MAMA : conditions", "multiple", 3,
    "Méthode MAMA : conditions d’efficacité ?",
    ["Allaitement exclusif", "Aménorrhée persistante", "Moins de 6 mois après l’accouchement"],
    ["Post-partum", "Contraception"],
    "Conditions",
    "Méthode de l’allaitement maternel et de l’aménorrhée (MAMA) : efficace si allaitement exclusif (jour et nuit, intervalles courts), aménorrhée persistante et moins de 6 mois après l’accouchement ; sinon contraception complémentaire.",
    OMS, saisie=multiple("+Allaitement exclusif", "+Aménorrhée persistante", "+Moins de 6 mois après l’accouchement", "Biberon de complément quotidien", "Retour de couches survenu")))
C(Carte("ctr-g3-ex1", "036-09", "prises-en-charge", "Contraception : migraine avec aura", "unique", 2,
    "Migraine avec aura : contraception hormonale contre-indiquée ?",
    ["Œstroprogestatif"],
    ["Contraception", "Risque"],
    "Contre-indication",
    "Avant contraception : antécédents personnels et familiaux thrombotiques, tabac, migraine (avec aura : contre-indication des œstroprogestatifs, risque d’AVC), HTA, diabète compliqué, dyslipidémie, cancer du sein ; mesure de la pression artérielle et du poids ; bilan glucido-lipidique selon le contexte.",
    HAS, saisie=unique("+Œstroprogestatif", "Microprogestatif au désogestrel", "DIU au lévonorgestrel", "Implant à l’étonogestrel")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ctr-h3-ci1", "036-07", "prises-en-charge", "Contre-indications du DIU", "multiple", 3,
    "Contre-indications du DIU ?",
    ["Malformation utérine", "Infection génitale haute en cours", "Cancer de l’endomètre"],
    ["Utérus", "Contraception"],
    "DIU",
    "DIU : contre-indications : grossesse, infection génitale haute en cours ou récente, malformation utérine ou fibrome déformant la cavité, saignements inexpliqués, cancer du col ou de l’endomètre ; DIU au cuivre : maladie de Wilson ; œstroprogestatifs : antécédent thromboembolique artériel ou veineux, HTA non contrôlée, migraine avec aura.",
    HAS, saisie=multiple("+Malformation utérine", "+Infection génitale haute en cours", "+Cancer de l’endomètre", "Nulliparité", "Antécédent de césarienne")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ctr-i3-oub1", "036-14", "prises-en-charge", "Oubli de pilule", "truefalse", 2,
    "Oubli de pilule œstroprogestative : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Contraception", "Oubli"],
    "Oubli",
    "Oubli de moins de 12 h : prendre le comprimé oublié, continuer normalement ; plus de 12 h : prendre le dernier comprimé oublié, poursuivre, préservatif 7 jours, contraception d’urgence si rapport dans les 5 jours précédents, et si moins de 7 comprimés restants enchaîner sans pause.",
    HAS, saisie=vrai_faux("V Oubli < 12 h : prendre et continuer | Oubli < 12 h : contraception d’urgence", "V Moins de 7 comprimés : enchaîner sans pause | Moins de 7 comprimés : pause de 7 jours", "F Oubli > 12 h : préservatif inutile | Oubli > 12 h : préservatif 7 jours")))
C(Carte("ctr-i3-vasc1", "036-18", "medicaments", "Contraception et risque vasculaire", "multiple", 2,
    "Femme à risque vasculaire : contraception adaptée ?",
    ["DIU au cuivre", "Microprogestatif", "DIU au lévonorgestrel"],
    ["Contraception", "Vaisseaux"],
    "Risque",
    "Femme à risque vasculaire (tabac après 35 ans, HTA non contrôlée, antécédent thromboembolique, diabète compliqué, dyslipidémie, migraine avec aura) : préférer une méthode sans estrogène : DIU au cuivre ou au lévonorgestrel, implant, microprogestatif.",
    HAS, saisie=multiple("+DIU au cuivre", "+Microprogestatif", "+DIU au lévonorgestrel", "Pilule œstroprogestative de 2e génération", "Patch œstroprogestatif")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ctr-j3-av1", "036-15", "medicaments", "Contraceptions : avantages et inconvénients", "match", 3,
    "Associer chaque contraception à une caractéristique",
    ["Appariement"],
    ["Contraception", "Femme"],
    "Comparaison",
    "Œstroprogestatif : diminue le risque de cancer de l’ovaire et de l’endomètre, risque thromboembolique ; DIU au lévonorgestrel : indiqué dans les ménorragies fonctionnelles ; implant à l’étonogestrel : pose simple au bras, efficace 3 ans mais saignements irréguliers fréquents ; DIU au cuivre : sans hormone, peut augmenter les règles.",
    HAS, saisie=appariement(("Œstroprogestatif", "Baisse du risque de cancer de l’ovaire"), ("DIU au lévonorgestrel", "Ménorragies fonctionnelles"), ("Implant à l’étonogestrel", "Pose au bras pour 3 ans"), ("DIU au cuivre", "Sans hormone"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("ctr-l3-ind1", "036-16", "medicaments", "Contraception et inducteurs", "single", 2,
    "Sous inducteur enzymatique, contraception dont l’efficacité est conservée ?",
    ["DIU au cuivre"],
    ["Pilule", "Enzyme"],
    "Inducteurs",
    "Les inducteurs enzymatiques (rifampicine, certains antiépileptiques, millepertuis, antirétroviraux) diminuent l’efficacité des œstroprogestatifs et des progestatifs oraux ou implant ; méthodes conservant leur efficacité : DIU au cuivre ou au lévonorgestrel, progestatif injectable ; l’effet inducteur persiste après l’arrêt : maintenir une contraception non hormonale 4 semaines après la dernière prise de l’inducteur ; les estroprogestatifs diminuent la lamotrigine.",
    HAS, saisie=unique("+DIU au cuivre", "Implant à l’étonogestrel", "Pilule œstroprogestative", "Pilule microprogestative")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ctr-m3-ci1", "036-07", "medicaments", "Contraception : contre-indications", "truefalse", 2,
    "Contre-indications contraceptives : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Contraception", "Risque"],
    "Contre-indications",
    "Œstroprogestatifs : contre-indiqués en cas d’antécédent thromboembolique veineux ou artériel, HTA non contrôlée, migraine avec aura, tabac après 35 ans, diabète compliqué ; un cancer du sein récent contre-indique toute contraception hormonale, y compris progestative seule ; DIU : fibrome déformant la cavité, infection génitale en cours, grossesse ; examen gynécologique différable à la première prescription ; contraception gratuite jusqu’à 25 ans.",
    HAS, saisie=vrai_faux("V Cancer du sein récent : pas de microprogestatif | Cancer du sein récent : microprogestatif conseillé", "V DIU : fibrome déformant la cavité | DIU : nulliparité", "F Examen gynécologique exigé à la première prescription | Examen gynécologique différable")))
C(Carte("ctr-m3-exa1", "036-09", "prises-en-charge", "Contraception : consultation", "multiple", 2,
    "Avant une contraception œstroprogestative : éléments à rechercher ?",
    ["Antécédent familial thromboembolique", "Tension artérielle", "Migraine avec aura"],
    ["Pilule", "Consultation"],
    "Entretien",
    "Rechercher antécédents personnels et familiaux thromboemboliques, facteurs de risque cardiovasculaire (tabac, HTA, migraine avec aura, diabète), mesurer poids et tension artérielle ; examen gynécologique et des seins peut être différé (non obligatoire à la première consultation) ; bilan glucido-lipidique dans les 3 à 6 mois après la mise sous œstroprogestatif (selon le contexte) ; pas de bilan de thrombophilie systématique sans antécédent familial.",
    HAS, saisie=multiple("+Antécédent familial thromboembolique", "+Tension artérielle", "+Migraine avec aura", "Bilan de thrombophilie de routine", "Échographie pelvienne systématique")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ctr-n3-vasc1", "036-18", "medicaments", "Contraception et risque vasculaire", "truefalse", 2,
    "Femme à risque vasculaire : méthodes contraceptives permises, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Contraception", "Thrombose"],
    "Risque vasculaire",
    "En cas d’antécédent thromboembolique, d’HTA non contrôlée, de diabète compliqué, de dyslipidémie sévère, de tabagisme après 35 ans ou de migraine avec aura : préférer une méthode sans estrogène : DIU au cuivre, DIU au lévonorgestrel, progestatif seul (désogestrel, implant) ; les estroprogestatifs sont contre-indiqués.",
    HAS, saisie=vrai_faux("V DIU au cuivre possible | DIU au cuivre contre-indiqué", "V Désogestrel possible | Désogestrel contre-indiqué", "F Pilule estroprogestative de 2e génération possible | Pilule estroprogestative contre-indiquée")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ctr-o3-int1", "036-16", "medicaments", "Contraception : inducteurs enzymatiques", "truefalse", 2,
    "Inducteurs enzymatiques et contraception hormonale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Contraception", "Interactions"],
    "Interactions",
    "Les inducteurs enzymatiques (rifampicine, carbamazépine, phénytoïne, millepertuis, certains antirétroviraux) réduisent l’efficacité des contraceptifs hormonaux oraux, de l’implant et du patch ; méthodes conservant leur efficacité : DIU au cuivre ou au lévonorgestrel, progestatif injectable ; l’effet inducteur persiste après l’arrêt : poursuivre 4 semaines après l’arrêt de l’inducteur ; les estroprogestatifs diminuent la lamotrigine.",
    ANSM, saisie=vrai_faux("V DIU au cuivre efficace | DIU au cuivre inefficace", "V Millepertuis inducteur | Millepertuis sans interaction", "F Effet inducteur cesse le jour de l’arrêt | Effet inducteur persiste 4 semaines")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("ctr-p3-exa1", "036-09", "prises-en-charge", "Contraception : examen clinique initial", "truefalse", 2,
    "Première consultation de contraception : examens des seins et gynécologique, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Consultation", "Femme"],
    "Examen",
    "Avant une contraception hormonale : rechercher antécédents personnels et familiaux (thrombose, cancer du sein), facteurs de risque cardiovasculaire (tabac, migraine) ; mesurer poids et pression artérielle ; l’examen gynécologique n’est pas obligatoire à la première consultation et l’examen des seins peut être différé ; bilan glucido-lipidique dans les 3 à 6 mois après la mise sous œstroprogestatif, plus tôt selon le contexte.",
    HAS, saisie=vrai_faux("V Examen gynécologique non obligatoire à la 1re consultation | Examen gynécologique exigé à la 1re consultation", "V Examen des seins différable | Examen des seins exigé d’emblée", "V Mesurer poids et pression artérielle | Poids et pression artérielle facultatifs")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("ctr-t3-pre1", "036-04", "prises-en-charge", "Après contraception d’urgence", "unique", 2,
    "Après une contraception d’urgence hormonale : protection jusqu’aux règles suivantes ?",
    ["Préservatif"],
    ["Contraception", "Urgence"],
    "Protection",
    "Contraception d’urgence : DIU au cuivre (jusqu’à 5 jours, la plus efficace), ulipristal acétate 30 mg (5 jours), lévonorgestrel 1,5 mg (3 jours) ; méthodes hormonales d’autant plus efficaces que la prise est précoce ; préservatif jusqu’aux règles suivantes ; test de grossesse en cas de retard.",
    HAS, saisie=unique("+Préservatif", "Aucune précaution", "Arrêt définitif de la pilule", "Abstinence de 6 mois")))
C(Carte("ctr-t3-nat1", "036-06", "prises-en-charge", "Abstinence périodique : efficacité", "unique", 2,
    "Méthodes d’abstinence périodique : efficacité contraceptive en usage courant ?",
    ["Faible"],
    ["Contraception", "Cycle"],
    "Efficacité",
    "Méthodes barrières et naturelles : préservatif masculin (protège aussi des IST, mais son efficacité contraceptive en usage courant est modeste : son indice de Pearl pratique est d’environ 13), diaphragme, spermicides ; méthode MAMA (allaitement exclusif, aménorrhée, < 6 mois) ; abstinence périodique : efficacité faible.",
    HAS, saisie=unique("+Faible", "Équivalente au DIU", "Supérieure à la pilule", "Totale")))
C(Carte("ctr-t3-tut1", "036-20", "sante-publique", "Stérilisation : majeur protégé", "unique", 2,
    "Stérilisation contraceptive chez un majeur protégé : condition ?",
    ["Décision du juge des tutelles"],
    ["Stérilisation", "Loi"],
    "Condition",
    "La stérilisation à visée contraceptive (loi 2001) : majeur, consentement libre et éclairé, information, délai de réflexion de 4 mois, interdite chez le mineur et chez le majeur protégé sauf décision du juge ; femme : ligature tubaire, clips par cœlioscopie ; homme : vasectomie (spermogramme de contrôle).",
    LOI, saisie=unique("+Décision du juge des tutelles", "Accord du tuteur seul", "Accord du médecin traitant seul", "Aucune, comme tout adulte")))

# --- surapprentissage 2026-12 (S3) ---
C(Carte("ctr-ov3-rif1", "036-16", "medicaments", "Rifampicine et contraception hormonale", "unique", 6,
    "Sous pilule, tuberculose traitée : antibiotique qui la rend inefficace ?",
    ["Rifampicine"],
    ["Inducteur enzymatique", "Méthode non hormonale"],
    "Induction du CYP3A4",
    "Rifampicine (et rifabutine) : puissant inducteur enzymatique qui rend inefficaces les contraceptions hormonales (pilules, patch, anneau, implant, microprogestatifs) → DIU au cuivre ou au lévonorgestrel, ou progestatif injectable, à poursuivre 4 semaines après l’arrêt ; isoniazide, éthambutol et pyrazinamide n’ont pas cette interaction.",
    HAS, saisie=unique("+Rifampicine", "Isoniazide", "Éthambutol", "Pyrazinamide")))
C(Carte("ctr-ov3-ind1", "036-16", "medicaments", "Après un inducteur enzymatique : 4 semaines", "unique", 6,
    "Sous pilule, {carbamazépine|rifampicine} arrêtée hier : protection complémentaire combien de temps ?",
    ["4 semaines"],
    ["Induction enzymatique persistante", "Préservatif"],
    "Délai de désinduction",
    "Inducteurs enzymatiques (rifampicine, carbamazépine, phénytoïne, millepertuis…) : l’induction persiste environ 4 semaines après l’arrêt → contraception complémentaire (préservatif) ou méthode non hormonale pendant le traitement et 4 semaines après.",
    HAS, saisie=unique("+4 semaines", "Jusqu’aux règles suivantes", "8 jours", "6 à 8 semaines")))
C(Carte("ctr-ov3-uli1", "036-04", "medicaments", "Contraception d’urgence au-delà de 72 h", "unique", 4,
    "Rapport à risque il y a {4-5} jours : pilule d’urgence ?",
    ["Ulipristal acétate"],
    ["Jusqu’à 120 h", "Sans ordonnance"],
    "Au-delà de 72 h",
    "Contraception d’urgence : DIU au cuivre (jusqu’à 5 jours, la plus efficace) ; ulipristal acétate 30 mg jusqu’à 120 h ; lévonorgestrel 1,5 mg jusqu’à 72 h (moins efficace) ; délivrance sans ordonnance, gratuite ; préservatif jusqu’aux règles suivantes et test de grossesse en cas de retard.",
    HAS, saisie=unique("+Ulipristal acétate", "Lévonorgestrel", "Mifépristone", "Pilule combinée")))
C(Carte("ctr-ov3-diu1", "036-13", "prises-en-charge", "Contraception d’urgence la plus efficace", "unique", 6,
    "IMC {31-40}, rapport non protégé {hier|avant-hier} : contraception d’urgence la plus efficace ?",
    ["DIU au cuivre"],
    ["Efficacité non liée au poids", "Pose jusqu’à 5 jours"],
    "Méthode non hormonale",
    "Contraception d’urgence la plus efficace : DIU au cuivre (jusqu’à 5 jours après le rapport, efficacité > 99 %, indépendante du poids) ; l’efficacité des pilules d’urgence baisse en cas d’obésité, surtout celle du lévonorgestrel ; l’ulipristal est plus efficace que le lévonorgestrel.",
    HAS, saisie=unique("+DIU au cuivre", "Ulipristal", "Lévonorgestrel 1,5 mg", "Lévonorgestrel 3 mg")))
C(Carte("ctr-ov3-vas1", "036-20", "prises-en-charge", "Vasectomie : spermogramme de contrôle", "unique", 6,
    "Vasectomie réalisée : examen avant d’arrêter l’autre contraception ?",
    ["Spermogramme à 3 mois"],
    ["Azoospermie à vérifier", "Spermatozoïdes résiduels"],
    "Efficacité différée",
    "Vasectomie : efficacité non immédiate (spermatozoïdes résiduels dans les voies séminales) → poursuivre une contraception jusqu’à un spermogramme à 3 mois montrant une azoospermie ; loi de 2001 : personne majeure, information, délai de réflexion de 4 mois, consentement écrit.",
    LOI, saisie=unique("+Spermogramme à 3 mois", "Spermogramme à 1 mois", "Échographie scrotale", "Dosage de la testostérone")))
C(Carte("ctr-ov3-tvp1", "036-10", "complications", "Pilule de 3e génération : thrombose", "unique", 6,
    "Sous pilule combinée au {gestodène|désogestrel}, mollet chaud et douloureux : diagnostic ?",
    ["Thrombose veineuse"],
    ["Progestatif de 3e génération", "Écho-doppler des membres inférieurs"],
    "Risque estrogénique",
    "Estroprogestatifs : risque de thrombose veineuse multiplié par 2 à 4, plus élevé avec les progestatifs de 3e génération (gestodène, désogestrel), la drospirénone et la cyprotérone qu’avec le lévonorgestrel, maximal la 1re année → écho-doppler, anticoagulation et arrêt définitif des estrogènes.",
    ANSM, saisie=unique("+Thrombose veineuse", "Érysipèle", "Rupture de kyste poplité", "Lymphangite")))
C(Carte("ctr-ov3-lng1", "036-08", "medicaments", "Première pilule : lévonorgestrel", "unique", 6,
    "Première pilule combinée, sans antécédent : progestatif à privilégier ?",
    ["Lévonorgestrel"],
    ["2e génération", "Éthinylestradiol ≤ 30 µg"],
    "Moindre risque thrombotique",
    "Première contraception estroprogestative (HAS) : pilule de 2e génération au lévonorgestrel avec ≤ 30 µg d’éthinylestradiol, au risque thromboembolique veineux le plus faible ; les progestatifs de 3e génération (désogestrel, gestodène), la drospirénone et la cyprotérone ne sont pas de 1re intention.",
    HAS, saisie=unique("+Lévonorgestrel", "Désogestrel", "Cyprotérone", "Drospirénone")))
C(Carte("ctr-ov3-mama1", "036-06", "prises-en-charge", "MAMA : trois conditions", "unique", 5,
    "Allaitement exclusif, bébé de {2-5} mois, retour des règles : condition MAMA manquante ?",
    ["Aménorrhée persistante"],
    ["Retour de couches", "Trois conditions"],
    "Méthode de l’allaitement maternel",
    "Méthode MAMA : efficace (≈ 98 %) seulement si les trois conditions sont réunies : allaitement exclusif (jour et nuit, tétées rapprochées), aménorrhée persistante et moins de 6 mois après l’accouchement ; le retour de couches impose une autre contraception (microprogestatif, DIU, préservatif).",
    OMS, saisie=unique("+Aménorrhée persistante", "Allaitement sans biberon", "Moins de 6 mois après l’accouchement", "Accouchement par voie basse")))
C(Carte("ctr-ov3-fum1", "036-07", "medicaments", "Contre-indication des estroprogestatifs", "unique", 5,
    "Demande de pilule combinée : situation qui la contre-indique ?",
    ["Fumeuse de plus de 35 ans"],
    ["Risque artériel", "Tabac et âge"],
    "Risque d’infarctus",
    "Contre-indications des estroprogestatifs : antécédent ou risque élevé de thrombose veineuse ou artérielle, tabagisme après 35 ans, migraine avec aura, HTA non contrôlée, diabète compliqué, cancer du sein, hépatopathie sévère, post-partum précoce ; l’acné, la nulliparité, des varices et un antécédent de grossesse extra-utérine n’en sont pas.",
    HAS, saisie=unique("+Fumeuse de plus de 35 ans", "Nullipare de 18 ans", "Antécédent de grossesse extra-utérine", "Varices")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-036-01", "036-01", "medicaments", "Contraception", "unique", 4,
    "Contraception la plus efficace en pratique courante ?",
    ["Implant"],
    ["Indice de Pearl typique < 0,1", "Pas d’observance"],
    "Traitement",
    "L’implant et les DIU ont une efficacité pratique proche de l’efficacité théorique car ils ne dépendent pas de l’observance.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Implant", "Pilule", "Préservatif", "Retrait")))
C(Carte("v70-036-02", "036-01", "mecanismes", "Contraception", "unique", 4,
    "Que mesure l’indice de Pearl ?",
    ["Grossesses pour 100 femmes-années"],
    ["Efficacité contraceptive", "Bas = efficace"],
    "Évaluation",
    "L’indice de Pearl est le nombre de grossesses pour 100 femmes utilisant la méthode pendant un an.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Grossesses pour 100 femmes-années", "Risque de thrombose", "Durée d’action", "Taux d’arrêt")))
C(Carte("v70-036-03", "036-01", "medicaments", "Contraception", "unique", 4,
    "Seule contraception qui protège aussi des IST ?",
    ["Préservatif"],
    ["Masculin ou féminin", "Barrière"],
    "Traitement",
    "Seuls les préservatifs, externe ou interne, protègent des IST ; ils s’associent à une méthode plus efficace.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Préservatif", "DIU au cuivre", "Pilule", "Implant")))
C(Carte("v70-036-04", "036-02", "medicaments", "Contraception œstroprogestative", "unique", 5,
    "Œstroprogestatif : anomalie de l’hémostase qui le contre-indique formellement ?",
    ["Thrombophilie connue"],
    ["Facteur V Leiden", "Antécédent familial précoce"],
    "Traitement",
    "Un antécédent personnel de thrombose ou une thrombophilie biologique connue contre-indique tous les œstroprogestatifs.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Thrombophilie connue", "Groupe sanguin O", "Carence martiale", "Hémophilie A mineure")))
C(Carte("v70-036-05", "036-02", "medicaments", "Contraception œstroprogestative", "unique", 5,
    "Tabac ≥ 15 cigarettes par jour : dès quel âge interdit-il la pilule combinée ?",
    ["35 ans"],
    ["Risque artériel", "Infarctus et AVC"],
    "Repère",
    "À partir de 35 ans, un tabagisme important contre-indique les œstroprogestatifs ; préférer DIU ou progestatif.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+35 ans", "20 ans", "25 ans", "50 ans")))
C(Carte("v70-036-06", "036-02", "prises-en-charge", "Contraception œstroprogestative", "unique", 4,
    "Pilule combinée oubliée depuis plus de 12 heures : durée du préservatif ?",
    ["7 jours"],
    ["Prise immédiate du comprimé", "Poursuite de la plaquette"],
    "Repère",
    "Au-delà de 12 h : prendre le comprimé, continuer la plaquette et se protéger 7 jours ; contraception d’urgence si rapport récent.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+7 jours", "24 heures", "48 heures", "1 mois")))
C(Carte("v70-036-07", "036-03", "mecanismes", "Contraception progestative", "unique", 5,
    "Pilule au désogestrel : retard maximal toléré ?",
    ["12 heures"],
    ["Bloque l’ovulation", "Prise continue"],
    "Durée",
    "Le désogestrel tolère 12 h de retard ; le lévonorgestrel microdosé seulement 3 h.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+12 heures", "3 heures", "24 heures", "48 heures")))
C(Carte("v70-036-08", "036-03", "complications", "Contraception progestative", "unique", 5,
    "Acétate de médroxyprogestérone injectable : effet osseux ?",
    ["Baisse de densité minérale"],
    ["Utilisation prolongée", "Hypo-œstrogénie"],
    "Complication",
    "La perte osseuse fait limiter la durée d’usage, surtout chez l’adolescente ; un risque de méningiome est aussi décrit.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Baisse de densité minérale", "Ostéocondensation", "Fractures du calcanéum", "Maladie de Paget")))
C(Carte("v70-036-09", "036-04", "prises-en-charge", "Contraception d’urgence", "unique", 5,
    "Contraception d’urgence chez une femme obèse : quelle option préférer ?",
    ["DIU au cuivre"],
    ["Efficacité indépendante du poids", "Pose avant 5 jours"],
    "Prise en charge",
    "L’efficacité du lévonorgestrel baisse avec le poids ; le DIU au cuivre reste le plus efficace quel que soit le poids.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+DIU au cuivre", "Lévonorgestrel simple dose", "Pilule combinée", "Préservatif")))
C(Carte("v70-036-10", "036-04", "prises-en-charge", "Contraception d’urgence", "unique", 5,
    "Après ulipristal, quand débuter une contraception hormonale ?",
    ["Après 5 jours"],
    ["Effet antagoniste", "Préservatif en attendant"],
    "Délai",
    "Un progestatif pris trop tôt réduit l’effet de l’ulipristal : attendre 5 jours, avec préservatif jusqu’aux prochaines règles.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Après 5 jours", "Le jour même", "Après 24 heures", "Après 1 mois")))
C(Carte("v70-036-11", "036-19", "sante-publique", "Contraception", "unique", 4,
    "Jusqu’à quel âge la contraception est-elle prise à 100 % sans avance de frais ?",
    ["Moins de 26 ans"],
    ["Depuis 2022", "Filles et garçons pour le préservatif"],
    "Repère",
    "La gratuité (consultation, examens, contraceptifs) est étendue jusqu’à 25 ans inclus depuis janvier 2022.",
    ("Légifrance · Code de la santé publique, stérilisation à visée contraceptive", "https://www.legifrance.gouv.fr"), saisie=unique("+Moins de 26 ans", "Moins de 15 ans", "Moins de 18 ans", "Moins de 30 ans")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-036-12", "036-01", "mecanismes", "Contraception", "unique", 4,
    "DIU au cuivre : quel mode d’action principal ?",
    ["Toxique pour les spermatozoïdes"],
    ["Sans hormone", "Réaction inflammatoire locale"],
    "Mécanisme",
    "Les ions cuivre immobilisent les spermatozoïdes et l’endomètre devient hostile.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Toxique pour les spermatozoïdes", "Blocage de l’ovulation", "Fermeture du col", "Obstruction des trompes")))
C(Carte("v70-036-13", "036-02", "medicaments", "Contraception", "unique", 5,
    "Œstroprogestatif : quel effet sur le bilan lipidique surveiller ?",
    ["Hausse des triglycérides"],
    ["Œstrogènes", "Contrôle après le début"],
    "Exploration",
    "Bilan lipidique et glycémie dans les 3 à 6 mois suivant le début de la pilule.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Hausse des triglycérides", "Baisse du HDL à zéro", "Baisse des triglycérides", "Hausse isolée des chylomicrons à jeun")))
C(Carte("v70-036-14", "036-20", "prises-en-charge", "Vasectomie", "unique", 4,
    "Avant une vasectomie : que proposer pour préserver un projet futur ?",
    ["Conservation de sperme"],
    ["Méthode jugée définitive", "CECOS"],
    "Prise en charge",
    "La reperméabilisation est incertaine : l’autoconservation est proposée avant le geste.",
    ("Légifrance · Code de la santé publique, stérilisation à visée contraceptive", "https://www.legifrance.gouv.fr"), saisie=unique("+Conservation de sperme", "Traitement hormonal", "Biopsie testiculaire", "Spermogramme annuel")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-036-15", "036-07", "etiologies", "Contraception progestative", "unique", 7,
    "Méningiome découvert : quelle contraception arrêter ?",
    ["Progestative"],
    ["Récepteurs hormonaux", "IRM de contrôle"],
    "Étiologie",
    "Risque connu pour cyprotérone, nomégestrol, chlormadinone, médroxyprogestérone, désogestrel.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Progestative", "DIU au cuivre", "Préservatif", "Diaphragme")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-036-16", "036-01", "sante-publique", "Contraception", "unique", 6,
    "Quelle question ouvre une consultation de contraception ?",
    ["« Qu’en attendez-vous ? »"],
    ["Modèle BERCER", "Choix partagé"],
    "Santé publique",
    "L’efficacité pratique dépend de l’adhésion.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+« Qu’en attendez-vous ? »", "« Êtes-vous mariée ? »", "« Avez-vous des enfants ? »", "« Fumez-vous ? »")))
C(Carte("v70-036-17", "036-03", "medicaments", "Contraception progestative", "unique", 7,
    "Quelle interaction rend l’implant inefficace ?",
    ["Inducteur enzymatique"],
    ["Rifampicine, carbamazépine", "Métabolisme accéléré"],
    "Traitement",
    "Préférer un DIU au cuivre.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Inducteur enzymatique", "Paracétamol", "Anti-inflammatoire", "Antihistaminique")))
C(Carte("v70-036-18", "036-04", "medicaments", "Contraception d’urgence", "unique", 6,
    "Contraception d’urgence : quel IMC réduit l’effet du lévonorgestrel ?",
    ["Au-delà de 26 à 30"],
    ["Surpoids", "DIU au cuivre alors"],
    "Traitement",
    "L’ulipristal est moins influencé, jusqu’à 35.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Au-delà de 26 à 30", "Moins de 18", "De 20 à 22", "De 18 à 20")))
C(Carte("v70-036-19", "036-06", "sante-publique", "Contraception barrière", "unique", 6,
    "Préservatif masculin : quel produit le fragilise ?",
    ["Lubrifiant gras"],
    ["Latex", "Vaseline, huile"],
    "Santé publique",
    "L’eau et la silicone sont compatibles.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Lubrifiant gras", "Gel au pH neutre", "Lubrifiant à la silicone", "Savon doux")))
C(Carte("v70-036-20", "036-11", "biologie", "Contraception œstroprogestative", "unique", 7,
    "Femme sans facteur de risque : quand renouveler le bilan lipidique ?",
    ["Tous les 5 ans"],
    ["Si le premier est normal", "Glycémie avec"],
    "Délai",
    "En cas de dyslipidémie familiale, plus tôt.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Tous les 5 ans", "Tous les 2 mois", "Tous les 6 mois", "Tous les 20 ans")))
C(Carte("v70-036-21", "036-14", "prises-en-charge", "Oubli de pilule", "unique", 7,
    "Oubli de plus de 12 h dans la 3e semaine : que faire de l’arrêt ?",
    ["Enchaîner les plaquettes"],
    ["Sans intervalle libre", "Préservatif 7 jours"],
    "Prise en charge",
    "L’intervalle ne doit pas dépasser 7 jours.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Enchaîner les plaquettes", "La compléter par un AINS", "Doubler la dose 7 jours", "Changer de méthode")))
C(Carte("v70-036-22", "036-19", "sante-publique", "Contraception de la mineure", "unique", 7,
    "Pilule prescrite à une jeune fille : quelle mention garantit la confidentialité ?",
    ["« Contraception mineure »"],
    ["Gratuité", "Secret possible"],
    "Santé publique",
    "Pharmacien, laboratoire et médecin appliquent la même règle.",
    ("Légifrance · Code de la santé publique, stérilisation à visée contraceptive", "https://www.legifrance.gouv.fr"), saisie=unique("+« Contraception mineure »", "Le numéro des parents", "« Urgent »", "« Non remboursable »")))
C(Carte("v70-036-23", "036-20", "sante-publique", "Stérilisation", "unique", 7,
    "Ligature des trompes : quelles conditions légales ?",
    ["4 mois et accord écrit"],
    ["Majeur", "Information écrite remise"],
    "Échéance",
    "Le médecin peut refuser mais doit orienter.",
    ("Légifrance · Code de la santé publique, stérilisation à visée contraceptive", "https://www.legifrance.gouv.fr"), saisie=unique("+4 mois et accord écrit", "7 jours et ordonnance", "2 ans et avis du conjoint", "24 heures et témoin")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-036-24", "036-02", "medicaments", "Contraception", "unique", 7,
    "Patch contraceptif : au-delà de quel poids perd-il en efficacité ?",
    ["90 kg"],
    ["Un par semaine", "Peau sèche"],
    "Seuil",
    "Autre défaut : œstradiol plus élevé qu’avec la pilule.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+90 kg", "45 kg", "60 kg", "150 kg")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-036-25", "036-07", "medicaments", "Contraception", "unique", 7,
    "Implant progestatif : quel médicament le rend inefficace ?",
    ["Carbamazépine"],
    ["Inducteur enzymatique", "Ajouter un préservatif"],
    "Traitement",
    "DIU non concerné.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Carbamazépine", "Amoxicilline", "Paracétamol", "Lamotrigine seule")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-036-26", "036-08", "medicaments", "Contraception", "unique", 7,
    "Pilule combinée : quelle migraine la contre-indique ?",
    ["Avec aura"],
    ["Risque d’AVC ischémique", "À tout âge"],
    "Traitement",
    "Progestatif seul possible.",
    ("ANSM · Contraceptifs oraux combinés et risque thromboembolique", "https://ansm.sante.fr"), saisie=unique("+Avec aura", "Sans aura avant 35 ans", "Cataméniale isolée", "De tension")))
C(Carte("v70-036-27", "036-15", "complications", "Contraception", "unique", 7,
    "DIU au cuivre : quel effet indésirable principal ?",
    ["Règles plus abondantes"],
    ["Dysménorrhée", "AINS"],
    "Pharmacologie",
    "DIU hormonal : effet inverse.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Règles plus abondantes", "Aménorrhée", "Baisse de libido", "Acné")))
C(Carte("v70-036-28", "036-18", "medicaments", "Contraception", "unique", 7,
    "Antécédent de phlébite sous pilule : quelle contraception éviter malgré son dosage faible ?",
    ["Anneau vaginal combiné"],
    ["Éthinylestradiol", "Passage systémique"],
    "Biologie",
    "Patch : même interdiction.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Anneau vaginal combiné", "DIU au cuivre", "Implant", "Préservatif")))
C(Carte("v70-036-29", "036-19", "medicaments", "Contraception", "unique", 7,
    "Adolescente : quelles contraceptions réversibles sont les plus efficaces ?",
    ["Implant et DIU"],
    ["Sans observance", "Nulliparité non bloquante"],
    "Traitement",
    "Associer le préservatif contre les IST.",
    ("Légifrance · Code de la santé publique, stérilisation à visée contraceptive", "https://www.legifrance.gouv.fr"), saisie=unique("+Implant et DIU", "Pilule et patch", "Préservatif et retrait", "Spermicide et diaphragme")))
C(Carte("v71-036-01", "036-03", "medicaments", "Quatre fois par an", "unique", 4,
    "Tous les combien fait-on l’injection contraceptive de médroxyprogestérone ?",
    ["12 semaines"],
    ["Trois mois", "Deux ans au plus en général"],
    "Rythme",
    "Elle convient mal aux jeunes : os et poids.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+12 semaines", "2 semaines", "4 semaines", "52 semaines")))
C(Carte("v71-036-02", "036-03", "medicaments", "Oubli de microprogestative", "unique", 4,
    "Combien d’heures d’oubli avant de perdre la protection du désogestrel ?",
    ["12 heures"],
    ["Lévonorgestrel : trois heures", "Prise continue"],
    "Retard",
    "Au-delà : préservatif pendant sept jours.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+12 heures", "1 heure", "24 heures", "48 heures")))
C(Carte("v71-036-03", "036-03", "medicaments", "Implant et épilepsie", "unique", 5,
    "Quel type de médicament annule l’effet de l’implant ?",
    ["Inducteur enzymatique"],
    ["Carbamazépine, rifampicine", "DIU au cuivre à la place"],
    "Type",
    "Le millepertuis en fait partie.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Inducteur enzymatique", "Antihistaminique", "Antalgique", "Antiacide")))
C(Carte("v71-036-04", "036-03", "medicaments", "Règles en désordre", "unique", 3,
    "Quel trouble du cycle annonce-t-on avant de poser un implant ?",
    ["Saignements irréguliers"],
    ["Prévenir avant la pose", "Sans gravité"],
    "Effet",
    "Ils s’atténuent parfois après quelques mois.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Saignements irréguliers", "Prise de poids massive", "Phlébite", "Migraine avec aura")))
C(Carte("v71-036-05", "036-03", "medicaments", "Os et piqûre", "unique", 5,
    "Que perd l’os sous médroxyprogestérone injectable prolongée ?",
    ["Densité minérale"],
    ["Réversible à l’arrêt", "Éviter chez l’adolescente"],
    "Perte",
    "L’œstradiol baisse sous ce traitement.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Densité minérale", "Vascularisation", "Cartilage", "Moelle rouge")))
C(Carte("v71-036-06", "036-03", "seuils", "Un petit T bien durable", "unique", 2,
    "Stérilet hormonal : pendant combien d’années protège-t-il ?",
    ["5 à 8 ans"],
    ["52 mg, la plus longue", "Règles moins abondantes"],
    "Durée",
    "Les modèles faiblement dosés durent cinq ans au plus.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+5 à 8 ans", "1 à 2 ans", "15 à 20 ans", "6 à 12 mois")))
C(Carte("v71-036-07", "036-20", "prises-en-charge", "Au cas où", "unique", 2,
    "Homme de 38 ans décidé à une contraception définitive : quelle précaution lui offrir ?",
    ["Conservation de sperme"],
    ["CECOS", "Quatre mois de réflexion"],
    "Précaution",
    "La réversibilité chirurgicale n’est pas garantie.",
    ("Légifrance · Code de la santé publique, stérilisation à visée contraceptive", "https://www.legifrance.gouv.fr"), saisie=unique("+Conservation de sperme", "Traitement par testostérone", "Biopsie testiculaire", "Port d’un suspensoir")))
C(Carte("v71-036-08", "036-20", "sante-publique", "Une décision qui ne se délègue pas", "unique", 4,
    "Majeure protégée, projet de ligature des trompes : quelle autorisation obtenir ?",
    ["Décision du juge des tutelles"],
    ["Audition de la personne", "Comité d’experts"],
    "Autorisation",
    "La personne est entendue et son avis recherché.",
    ("Légifrance · Code de la santé publique, stérilisation à visée contraceptive", "https://www.legifrance.gouv.fr"), saisie=unique("+Décision du juge des tutelles", "Accord écrit du tuteur", "Avis du maire", "Signature de deux infirmiers")))
C(Carte("v71-036-09", "036-06", "signes", "Température et calendrier", "unique", 1,
    "Méthode Ogino ou courbe de température : quelle efficacité contraceptive ?",
    ["Faible"],
    ["Cycles variables", "Contraintes quotidiennes"],
    "Efficacité",
    "Le taux de grossesses dépasse largement celui de la pilule.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Faible", "Comparable à la pilule", "Comparable au DIU", "Élevée si cycles réguliers")))
C(Carte("v71-036-10", "036-06", "medicaments", "L’ennemi du latex", "unique", 1,
    "Vaseline, huile de massage : quelle catégorie de produit abîme le latex ?",
    ["Lubrifiant gras"],
    ["Déchirure", "Préférer l’eau ou le silicone"],
    "Produit",
    "Un gel à base d’eau ou de silicone est compatible.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Lubrifiant gras", "Gel spermicide aqueux", "Lubrifiant à l’eau", "Gel au silicone")))
C(Carte("v71-036-11", "036-09", "medicaments", "L’aura change tout", "unique", 1,
    "Quelle contraception double le risque d’AVC d’une migraineuse avec aura ?",
    ["Œstroprogestatif"],
    ["Patch et anneau aussi", "Risque artériel"],
    "Contraception",
    "Les progestatifs seuls et le DIU restent possibles.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Œstroprogestatif", "Microprogestatif", "DIU au cuivre", "Implant à l’étonogestrel")))
C(Carte("v71-036-12", "036-09", "biologie", "Un bilan simple", "unique", 2,
    "Première pilule combinée : que dose-t-on dans le sang ?",
    ["Cholestérol, triglycérides, glycémie"],
    ["À jeun", "Répété tous les cinq ans"],
    "Dosages",
    "Une thrombophilie n’est cherchée qu’en cas d’antécédent familial.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Cholestérol, triglycérides, glycémie", "TSH, prolactine et cortisol", "Facteur V, protéine C", "Ferritine, folates")))
C(Carte("v71-036-13", "036-14", "prises-en-charge", "Sauter la pause", "unique", 2,
    "Comprimé manqué au jour 18 : comment gérer la semaine sans hormone ?",
    ["Enchaîner les plaquettes"],
    ["Pas d’intervalle libre", "Préservatif 7 jours"],
    "Conduite",
    "La suppression ovarienne est ainsi maintenue.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Enchaîner les plaquettes", "Allonger la pause à dix jours", "Arrêter deux mois", "Doubler les prises suivantes")))
C(Carte("v71-036-14", "036-01", "seuils", "Longtemps tranquille", "unique", 1,
    "Dispositif intra-utérin au cuivre : combien d’années est-il efficace ?",
    ["5 à 10 ans"],
    ["Selon le modèle", "Retrait possible à la demande"],
    "Durée",
    "Après 40 ans, il peut rester en place jusqu’à la ménopause.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+5 à 10 ans", "1 à 2 ans", "3 mois", "15 à 20 ans")))
C(Carte("v71-036-15", "036-01", "medicaments", "La moins faillible", "unique", 1,
    "Taux d’échec le plus bas en vie réelle : quelle contraception réversible ?",
    ["Implant"],
    ["Étonogestrel", "Sous la peau du bras"],
    "Méthode",
    "Elle ne dépend pas de l’observance.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Implant", "Pilule", "Préservatif", "Patch")))
C(Carte("v71-036-16", "036-01", "methodologie", "Comparer les méthodes", "unique", 2,
    "Indice de Pearl à 8 pour la pilule en pratique courante : que compte-t-il ?",
    ["Grossesses pour 100 femmes-années"],
    ["Efficacité théorique ou pratique", "Plus il est bas, mieux c’est"],
    "Mesure",
    "Un indice bas signe une méthode efficace.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Grossesses pour 100 femmes-années", "Oublis pour 100 plaquettes", "Arrêts pour 100 prescriptions", "Kystes pour 100 utilisatrices")))
C(Carte("v71-036-17", "036-01", "medicaments", "Double protection", "unique", 1,
    "Nouveau partenaire, dépistages non faits : quelle contraception choisir en plus de la pilule ?",
    ["Préservatif"],
    ["Interne ou externe", "VIH et chlamydia"],
    "Méthode",
    "On parle de double protection avec une pilule ou un implant.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Préservatif", "Implant", "Patch", "Anneau vaginal")))
C(Carte("v71-036-18", "036-01", "prises-en-charge", "Commencer par écouter", "unique", 1,
    "Méthode BERCER : par quelle question ouverte débuter l’entretien ?",
    ["« Qu’en attendez-vous ? »"],
    ["Projet et préférences", "Écoute active"],
    "Question",
    "Le choix de la patiente conditionne l’observance.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+« Qu’en attendez-vous ? »", "« Fumez-vous ? »", "« Combien pesez-vous ? »", "« Avez-vous des migraines ? »")))
C(Carte("v71-036-19", "036-01", "mecanismes", "L’effet du cuivre", "unique", 2,
    "Comment agit surtout le cuivre d’un dispositif intra-utérin ?",
    ["Toxique pour les spermatozoïdes"],
    ["Inflammation de l’endomètre", "Sans hormone"],
    "Mécanisme",
    "Il gêne aussi l’implantation par une inflammation locale.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Toxique pour les spermatozoïdes", "Bloque l’ovulation", "Dissout la glaire cervicale", "Ferme les trompes")))
C(Carte("v71-036-20", "036-18", "medicaments", "Petit dosage, même danger", "unique", 2,
    "Phlébite passée : quelle contraception locale reste interdite ?",
    ["Anneau vaginal combiné"],
    ["Éthinylestradiol absorbé", "Passage dans le sang"],
    "Contraception",
    "Les estrogènes passent dans le sang, même par cette voie.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Anneau vaginal combiné", "DIU au cuivre", "Diaphragme", "Implant sous-cutané")))
C(Carte("v71-036-21", "036-18", "medicaments", "Un trouble visuel qui change tout", "unique", 1,
    "Scintillements puis céphalée chez une fumeuse : quelle famille de contraception reste permise ?",
    ["Sans estrogène"],
    ["Risque d’AVC", "Progestatif ou cuivre"],
    "Famille",
    "Le risque d’AVC est multiplié par l’association des deux.",
    ("HAS · Fiches mémo contraception (2019)", "https://www.has-sante.fr"), saisie=unique("+Sans estrogène", "Pilule combinée", "Patch", "Anneau vaginal")))
