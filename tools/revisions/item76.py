"""Item 76 · Addiction à l'alcool."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

HAS = ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte")
SFA = ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2")

LOT = Lot(items=[76], theme={76: "psy"}, icone={76: "mind"}, etiquette={76: "Addiction à l’alcool"})
C = LOT.cartes.append

C(Carte("alc-verre", "76-06", "seuils", "Verre standard", "value", 2,
    "Quantité d’alcool pur contenue dans un verre standard ?",
    ["10 g", "10 grammes"],
    ["Unité d’alcool", "Même quantité quel que soit le type de boisson", "Ballon de vin, demi de bière, dose de whisky"],
    "Unité de mesure",
    "Un verre standard (« unité d’alcool ») contient environ 10 g d’alcool pur, quelle que soit la boisson servie au bar.",
    HAS, saisie=curseur("Alcool pur", 10, 2, 30, 1, "g")))
C(Carte("alc-reperes", "76-04", "seuils", "Repères de consommation à moindre risque", "value", 3,
    "Nombre maximal de verres standard par semaine pour une consommation à moindre risque ?",
    ["10 verres", "10"],
    ["Pas plus de 2 verres par jour", "Des jours sans consommation", "Repères Santé publique France 2017"],
    "Repères",
    "Repères actuels : pas plus de 10 verres standard par semaine, pas plus de 2 par jour, et des jours sans consommation.",
    HAS, saisie=curseur("Verres par semaine", 10, 2, 30, 1, "verres"),
    precisions=[P("Maximum par jour ?", saisie=curseur("Verres par jour", 2, 1, 6, 1, "verres"))]))
C(Carte("alc-auditc", "76-06", "scores", "Questionnaire AUDIT-C", "recall", 2,
    "Questionnaire court de repérage du mésusage d’alcool en trois questions ?",
    ["AUDIT-C", "AUDIT C"],
    ["Fréquence, quantité, épisodes de forte consommation", "Dérivé court d’un questionnaire de l’OMS", "Repérage au moins annuel"],
    "Repérage",
    "L’AUDIT-C (trois premières questions de l’AUDIT) repère le mésusage ; un score élevé conduit à l’AUDIT complet et à une intervention brève.",
    HAS, precisions=[P("Intervention proposée aux consommateurs à risque ?", ["Intervention brève", "RPIB"])]))
C(Carte("alc-categories", "76-02", "sante-publique", "Catégories d’usage de l’alcool", "sort", 4,
    "Range chaque catégorie : usage sans dommage ou mésusage ?",
    ["Non-usage et usage à faible risque ; mésusage : usage à risque, nocif, dépendance"],
    ["Cinq catégories", "Le mésusage en regroupe trois"],
    "Définitions",
    "On distingue non-usage, usage à faible risque, et le mésusage qui regroupe usage à risque, usage nocif et dépendance.",
    SFA, saisie=tri("Hors mésusage", "Mésusage", a=["Non-usage", "Usage à faible risque"],
                    b=["Usage à risque", "Usage nocif", "Dépendance"])))
C(Carte("alc-marqueurs", "76-11", "biologie", "Marqueurs biologiques de l’alcool", "signs", 3,
    "Quels marqueurs biologiques reflètent une consommation chronique d’alcool ?",
    ["GGT, VGM, CDT"],
    ["Peu sensibles pour le repérage", "Utiles pour le suivi", "Marqueur le plus spécifique"],
    "Biologie",
    "GGT, VGM (macrocytose) et transferrine désialylée (CDT) reflètent une consommation chronique ; ils servent surtout au suivi, pas au repérage.",
    SFA, saisie=multiple("+Gamma-GT", "+VGM", "+Transferrine désialylée (CDT)", "Lipase", "TSH")))
C(Carte("alc-sevrage-signes", "76-07", "signes", "Syndrome de sevrage alcoolique", "signs", 2,
    "Quels signes évoquent un syndrome de sevrage alcoolique ?",
    ["Tremblements, sueurs, tachycardie, anxiété, insomnie"],
    ["Quelques heures après la dernière prise", "Soulagés par l’alcool", "Peut évoluer vers des accidents"],
    "Sevrage",
    "Tremblements, sueurs, tachycardie, nausées, anxiété et insomnie apparaissent dans les heures suivant l’arrêt ; risque de crise convulsive et de delirium tremens.",
    SFA, saisie=multiple("+Tremblements", "+Sueurs", "+Tachycardie", "+Anxiété", "Bradycardie", "Myosis")))
C(Carte("alc-dt", "76-18", "complications", "Delirium tremens", "diagnosis", 3,
    "Sevrage avec confusion, hallucinations, agitation, fièvre et sueurs profuses ?",
    ["Delirium tremens", "DT"],
    ["Urgence vitale", "Déshydratation", "Hallucinations zoopsiques"],
    "Accident de sevrage",
    "Le delirium tremens associe confusion, agitation, hallucinations (souvent zoopsiques), fièvre et sueurs : urgence vitale en réanimation.",
    SFA, precisions=[P("Autre accident de sevrage précoce ?", ["Crise convulsive", "Convulsions", "Crise comitiale"])]))
C(Carte("alc-bzd", "76-17", "medicaments", "Benzodiazépines du sevrage", "treatment", 2,
    "Classe médicamenteuse qui prévient les accidents de sevrage alcoolique ?",
    ["Benzodiazépines", "Benzodiazépine", "BZD"],
    ["Diazépam ou oxazépam", "Durée courte, dégressive", "Oxazépam si insuffisance hépatique"],
    "Sevrage encadré",
    "Les benzodiazépines (diazépam, oxazépam si insuffisance hépatique) préviennent convulsions et delirium tremens, sur une durée courte.",
    SFA, precisions=[P("Vitamine systématique au sevrage ?", ["Vitamine B1", "Thiamine", "B1"])]))
C(Carte("alc-wernicke", "76-12", "complications", "Encéphalopathie de Gayet-Wernicke", "diagnosis", 4,
    "Confusion, ataxie et troubles oculomoteurs chez un patient alcoolodépendant dénutri ?",
    ["Gayet-Wernicke", "Encéphalopathie de Gayet-Wernicke", "Wernicke"],
    ["Carence en thiamine", "Urgence thérapeutique", "Risque de syndrome de Korsakoff"],
    "Carence vitaminique",
    "La carence en thiamine (B1) donne l’encéphalopathie de Gayet-Wernicke ; la thiamine est donnée sans attendre, avant tout apport glucosé.",
    SFA, precisions=[P("Séquelle amnésique possible ?", ["Syndrome de Korsakoff", "Korsakoff"])]))
C(Carte("alc-maintien", "76-20", "medicaments", "Médicaments du maintien de l’abstinence", "signs", 4,
    "Quels médicaments aident au maintien de l’abstinence ou à la réduction ?",
    ["Acamprosate, naltrexone, baclofène, nalméfène"],
    ["Disulfirame : effet antabuse", "Objectif de réduction possible", "Avec accompagnement psychosocial"],
    "Après sevrage",
    "Acamprosate et naltrexone (maintien de l’abstinence), nalméfène et baclofène (réduction), disulfirame en seconde intention.",
    SFA, saisie=multiple("+Acamprosate", "+Naltrexone", "+Nalméfène", "+Baclofène", "Méthadone", "Varénicline")))
C(Carte("alc-motivationnel", "76-16", "prises-en-charge", "Entretien motivationnel", "truefalse", 4,
    "Entretien motivationnel : vrai ou faux ?",
    ["Empathie, faire émerger l’ambivalence, éviter la confrontation"],
    ["Écoute réflective", "Renforcer le sentiment d’efficacité", "Le patient formule ses raisons"],
    "Communication",
    "L’entretien motivationnel repose sur l’empathie, l’exploration de l’ambivalence, l’évitement de la confrontation et le renforcement de l’efficacité personnelle.",
    SFA, saisie=vrai_faux("V Il explore l’ambivalence du patient | Il ignore l’ambivalence du patient", "V Il évite la confrontation directe | Il privilégie la confrontation directe",
                          "F Il impose l’abstinence comme objectif | Il laisse le patient choisir son objectif", "V Il renforce le sentiment d’efficacité personnelle | Il diminue le sentiment d’efficacité personnelle")))
C(Carte("alc-coma", "76-08", "prises-en-charge", "Intoxication alcoolique aiguë", "signs", 3,
    "Ivresse ou coma éthylique : quels diagnostics associés éliminer d’emblée ?",
    ["Hypoglycémie, traumatisme crânien, autres toxiques"],
    ["Glycémie capillaire", "Scanner si signe de localisation", "Inhalation"],
    "Ne pas tout attribuer à l’alcool",
    "Devant une ivresse ou un coma, rechercher hypoglycémie, traumatisme crânien, co-intoxication, hypothermie et inhalation.",
    SFA, saisie=multiple("+Hypoglycémie", "+Traumatisme crânien", "+Co-intoxication", "+Hypothermie",
                         "Hypercalcémie", "Hyperthyroïdie")))
C(Carte("alc-objectif", "76-15", "prises-en-charge", "Objectif de consommation", "recall", 4,
    "Objectif le plus sûr pour la plupart des patients alcoolodépendants ?",
    ["Abstinence"],
    ["Réduction possible selon le choix du patient", "Qualité de vie d’abord", "Décision partagée"],
    "Objectif thérapeutique",
    "L’abstinence est l’objectif le plus sûr en cas de dépendance ; la réduction est acceptable si le patient la choisit.",
    SFA))

BEH = ("BEH 2019 · Consommation d’alcool en France", "https://beh.santepubliquefrance.fr/beh/2019/5-6/index.html")
CIM = ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr")

C(Carte("alc2-chiffres", "76-01", "sante-publique", "Chiffres de l’alcool en France", "truefalse", 2,
    "Alcool en France (BEH 2019) : vrai ou faux ?",
    ["41 000 décès par an, deuxième cause de mortalité évitable"],
    ["Après le tabac", "Un adulte sur quatre au-dessus des repères"],
    "41 000",
    "Selon le BEH 2019, l’alcool est responsable d’environ 41 000 décès par an en France (2015), deuxième cause de mortalité évitable après le tabac (cancers, maladies cardiovasculaires et digestives, accidents). Environ un adulte sur quatre (18-75 ans) dépasse les repères de consommation à moindre risque, davantage les hommes ; la consommation moyenne baisse depuis les années 1960 mais reste parmi les plus élevées d’Europe.",
    BEH, saisie=vrai_faux("V L’alcool cause environ 41 000 décès par an | L’alcool cause environ 4 100 décès par an", "V C’est la deuxième cause de mortalité évitable | C’est la première cause de mortalité évitable", "F Les femmes dépassent plus souvent les repères | Les hommes dépassent plus souvent les repères", "V La consommation moyenne a baissé depuis 1960 | La consommation moyenne a augmenté depuis 1960")))
C(Carte("alc2-cim-dsm", "76-03", "scores", "CIM-11 ou DSM-5 ?", "sort", 3,
    "Range ces caractéristiques : dépendance CIM-11 ou trouble de l’usage DSM-5 ?",
    ["CIM-11 : catégoriel ; DSM-5 : dimensionnel avec sévérité"],
    ["2 critères sur 11", "3 groupes de critères"],
    "Catégoriel ou dimensionnel",
    "CIM-11 : approche catégorielle distinguant usage nocif et dépendance ; dépendance si au moins 2 des 3 caractéristiques (perte de contrôle, priorité croissante donnée à l’alcool, caractéristiques physiologiques : tolérance, sevrage) sur 12 mois ou trois mois d’usage continu. DSM-5 : approche dimensionnelle, trouble de l’usage d’alcool si au moins 2 des 11 critères sur 12 mois, sévérité légère (2-3), modérée (4-5), sévère (6 ou plus) ; le craving est un critère.",
    CIM, saisie=tri("CIM-11", "DSM-5", a=["Distingue usage nocif et dépendance", "Trois groupes de caractéristiques"], b=["Au moins 2 critères sur 11", "Sévérité légère, modérée ou sévère"])))
C(Carte("alc2-cim-diag", "76-05", "maladies", "Usage nocif ou dépendance selon la CIM-11", "single", 2,
    "Homme ivre chaque week-end, deux accidents, sans perte de contrôle : diagnostic CIM-11 ?",
    ["Usage nocif"],
    ["Dommages sans dépendance", "Pas de sevrage"],
    "Dommages",
    "Usage nocif (CIM-11) : mode de consommation ayant causé des dommages à la santé physique ou mentale ou à autrui (accidents, violences), sans dépendance. Dépendance : au moins 2 caractéristiques sur 3 (contrôle altéré, priorité croissante, tolérance ou sevrage).",
    CIM, saisie=unique("+Usage nocif", "Dépendance", "Usage à faible risque", "Sevrage")))
C(Carte("alc2-comorb", "76-09", "complications", "Comorbidités du mésusage d’alcool", "multi", 2,
    "Comorbidités fréquentes du mésusage d’alcool ?",
    ["Tabac, cannabis, benzodiazépines, dépression, anxiété, bipolarité"],
    ["Primaires ou secondaires", "Risque suicidaire"],
    "Comorbidités",
    "Le mésusage d’alcool s’associe très souvent à d’autres addictions (tabac chez la majorité, cannabis, benzodiazépines, jeux) et à des troubles psychiatriques (dépression, troubles anxieux, trouble bipolaire, TDAH, TSPT, troubles de la personnalité), primaires ou secondaires à l’alcool. Ils majorent le risque suicidaire et doivent être recherchés et traités conjointement.",
    SFA, saisie=multiple("+Tabagisme", "+Dépression", "+Mésusage de benzodiazépines", "+Trouble bipolaire", "Hyperthyroïdie", "Asthme")))
C(Carte("alc2-social", "76-10", "complications", "Complications sociales de l’alcool", "truefalse", 2,
    "Alcool et précarité : vrai ou faux ?",
    ["Perte d’emploi, rupture familiale, violences, justice ; lien réciproque avec la précarité"],
    ["Accidents de la route", "Désinsertion"],
    "Cercle vicieux",
    "Complications sociales : difficultés et perte d’emploi, désinsertion, ruptures familiales, violences conjugales et intrafamiliales, accidents (route, travail), problèmes judiciaires, endettement. Le lien avec la précarité est réciproque : l’alcool fait perdre emploi et logement, et la précarité favorise le mésusage.",
    SFA, saisie=vrai_faux("V La précarité favorise le mésusage | La précarité protège du mésusage", "V Les violences conjugales sont associées | Les violences conjugales sont sans lien avec l’alcool", "F Les complications sont seulement médicales | Les complications sont aussi sociales et familiales", "V L’alcool est en cause dans des accidents de la route | L’alcool n’intervient pas dans les accidents de la route")))
C(Carte("alc2-prevention", "76-13", "sante-publique", "Prévention primaire du mésusage d’alcool", "multi", 2,
    "Mesures de prévention primaire du mésusage d’alcool ?",
    ["Loi Évin, taxes, interdiction aux mineurs, repères, pictogramme grossesse"],
    ["Maximum 10 verres par semaine", "Pas tous les jours"],
    "Collectif",
    "Prévention primaire : loi Évin (encadrement de la publicité), taxation, interdiction de vente aux mineurs, contrôle de l’alcoolémie au volant, pictogramme femme enceinte, repères de consommation à moindre risque (maximum 10 verres standard par semaine, 2 par jour, pas tous les jours), campagnes d’information, éducation à la santé, réduction de l’offre.",
    SFA, saisie=multiple("+Loi Évin", "+Interdiction de vente aux mineurs", "+Taxation", "+Repères de consommation", "Sevrage hospitalier", "Baclofène")))
C(Carte("alc2-rpib", "76-14", "prises-en-charge", "Repérage précoce et intervention brève", "order", 2,
    "Ordonne les étapes du RPIB.",
    ["Repérage AUDIT-C, restitution, information, objectif, suivi"],
    ["5 à 20 minutes", "Entretien motivationnel"],
    "Intervention brève",
    "RPIB : repérage systématique (AUDIT-C, questionnaire FACE), puis intervention brève de 5 à 20 minutes : restitution du résultat, information sur les risques et les repères, échange sur les avantages d’une réduction, choix d’un objectif par le patient, conseils pratiques, remise de documentation, proposition de suivi, attitude empathique et non moralisatrice.",
    HAS, saisie=ordre("Repérage par questionnaire", "Restitution du résultat", "Information sur les risques", "Choix d’un objectif par le patient", "Proposition de suivi")))
C(Carte("alc2-entraide", "76-19", "prises-en-charge", "Structures de soins en addictologie", "match", 2,
    "Associe chaque structure à son rôle en addictologie.",
    ["CSAPA, ELSA, groupes d’entraide, CJC"],
    ["Alcooliques anonymes", "Gratuit et anonyme"],
    "Réseau",
    "CSAPA : centres de soins, d’accompagnement et de prévention en addictologie (ambulatoire, gratuit, pluridisciplinaire). ELSA : équipes de liaison et de soins en addictologie à l’hôpital. CJC : consultations jeunes consommateurs. SSR addictologiques : soins de suite après sevrage. Groupes d’entraide : Alcooliques anonymes, Vie libre, Croix bleue, Alcool assistance.",
    SFA, saisie=appariement(("CSAPA", "Soins ambulatoires gratuits"), ("ELSA", "Liaison à l’hôpital"), ("CJC", "Consultation des jeunes"), ("Alcooliques anonymes", "Groupe d’entraide"))))

LOT.combos += [
    ("Repérer", ["alc-verre", "alc-reperes", "alc-auditc", "alc-categories", "alc-marqueurs"]),
    ("Sevrage", ["alc-sevrage-signes", "alc-dt", "alc-bzd", "alc-wernicke"]),
    ("Accompagner", ["alc-objectif", "alc-motivationnel", "alc-maintien", "alc-coma"]),
]

# --- variantes 2026-12 ---
C(Carte("alc-v-coma-diff", "076-08", "signes", "Coma chez un patient alcoolisé", "truefalse", 5,
    "Patient comateux sentant l’alcool : vrai ou faux ?",
    ["Éliminer hypoglycémie, traumatisme, co-intoxication"],
    ["Alcoolémie", "Glycémie", "Scanner"],
    "Ne pas conclure trop vite",
    "Devant un coma chez un patient alcoolisé, l’ivresse ne doit être retenue qu’après avoir éliminé : hypoglycémie, traumatisme crânien (hématome), co-intoxication (benzodiazépines, autres), sevrage avec crise convulsive, encéphalopathie de Gayet-Wernicke, hépatique, infection. L’alcoolémie doit être cohérente avec la profondeur du coma.",
    SFA, saisie=vrai_faux("V Une alcoolémie faible pour le coma doit faire chercher une autre cause | Une alcoolémie faible suffit à expliquer le coma",
                          "V Une glycémie capillaire est faite d’emblée | La glycémie capillaire attend le dégrisement",
                          "F L’odeur d’alcool suffit au diagnostic | L’odeur d’alcool ne suffit pas au diagnostic")))
C(Carte("alc-v-pec", "076-15", "prises-en-charge", "Principes de prise en charge", "multi", 5,
    "Principes de prise en charge d’un trouble de l’usage d’alcool ?",
    ["Objectif négocié, sevrage encadré, suivi prolongé"],
    ["Abstinence", "Réduction", "Addictologie"],
    "Alliance",
    "Prise en charge : objectif fixé avec le patient (abstinence, la plus sûre en cas de dépendance sévère ou de complication, ou réduction de consommation), sevrage encadré (ambulatoire ou hospitalier), traitement de maintien (acamprosate, naltrexone, baclofène, nalméfène), prise en charge des comorbidités, suivi prolongé, groupes d’entraide.",
    SFA, saisie=multiple("+Objectif décidé avec le patient", "+Sevrage encadré", "+Suivi au long cours", "Sevrage brutal sans surveillance", "Disulfirame sans accord du patient")))
C(Carte("alc-v-motivationnel", "076-16", "prises-en-charge", "Entretien motivationnel", "single", 6,
    "Entretien motivationnel : attitude à adopter face à l’ambivalence ?",
    ["La faire exprimer"],
    ["Balance décisionnelle", "Empathie", "Questions ouvertes"],
    "Sans confronter",
    "L’entretien motivationnel est collaboratif et empathique : questions ouvertes, écoute réflexive, valorisation, résumés. Il fait exprimer l’ambivalence (avantages et inconvénients de la consommation) pour renforcer le discours-changement, sans confrontation ni injonction, en respectant l’autonomie du patient.",
    HAS, saisie=unique("+La faire exprimer", "La confronter fermement", "L’ignorer", "La juger sévèrement")))
C(Carte("alc-v-reperes-vf", "076-04", "sante-publique", "Repères de consommation", "truefalse", 5,
    "Repères de consommation d’alcool à moindre risque : vrai ou faux ?",
    ["2 verres par jour, 10 par semaine, des jours sans"],
    ["Verre standard", "Semaine", "Abstinence ponctuelle"],
    "Santé publique France",
    "Repères 2017 : au maximum 10 verres standard par semaine, pas plus de 2 verres par jour, et des jours sans consommation dans la semaine. Un verre standard contient environ 10 g d’alcool pur. Pas d’alcool pendant la grossesse.",
    BEH, saisie=vrai_faux("V Un verre standard contient environ 10 g d’alcool pur | Un verre standard contient environ 30 g d’alcool pur",
                          "V Des jours sans alcool sont recommandés | Une consommation quotidienne est recommandée",
                          "F 4 verres par jour restent un usage à faible risque | 4 verres par jour dépassent les repères")))
C(Carte("alc-v-cim", "076-05", "maladies", "Dépendance selon la CIM-11", "multi", 6,
    "Critères de dépendance à l’alcool selon la CIM-11 ?",
    ["Perte de contrôle, priorité, signes physiologiques"],
    ["Tolérance", "Craving", "Douze mois"],
    "Trois axes",
    "La CIM-11 définit la dépendance par au moins 2 des 3 éléments sur 12 mois (ou 3 mois si usage quotidien, 1 mois dans la première version de la CIM-11) : altération du contrôle (début, quantité, arrêt, craving), priorité croissante donnée à l’alcool malgré les conséquences, signes physiologiques (tolérance, sevrage, consommation pour soulager le sevrage). L’usage nocif est un usage causant des dommages sans dépendance.",
    CIM, saisie=multiple("+Perte de contrôle", "+Consommation prioritaire malgré les dommages", "+Syndrome de sevrage", "Ivresse unique", "Consommation festive rare")))
C(Carte("alc-v-dt", "076-07", "complications", "Delirium tremens", "truefalse", 6,
    "Delirium tremens : vrai ou faux ?",
    ["Confusion, hallucinations, fièvre, 2-4 jours après l’arrêt"],
    ["Zoopsies", "Hyperthermie", "Réanimation"],
    "Accident de sevrage",
    "Le delirium tremens survient 48 à 72 h (jusqu’à 4 jours) après l’arrêt : confusion, agitation, hallucinations (zoopsies), tremblements intenses, sueurs, fièvre, tachycardie, déshydratation. Urgence vitale : benzodiazépines, réhydratation, vitamine B1, surveillance en soins intensifs. Les convulsions de sevrage surviennent plus tôt (6 à 48 h).",
    SFA, saisie=vrai_faux("V Les hallucinations sont souvent visuelles | Les hallucinations sont surtout olfactives",
                          "V Les convulsions de sevrage précèdent souvent le delirium | Les convulsions surviennent après 10 jours",
                          "F Il survient dans les 2 heures après l’arrêt | Il survient 2 à 4 jours après l’arrêt")))
C(Carte("alc-v-comorb", "076-09", "maladies", "Comorbidités du mésusage d’alcool", "truefalse", 5,
    "Comorbidités du mésusage d’alcool : vrai ou faux ?",
    ["Tabac, dépression, anxiété fréquents"],
    ["Polyconsommation", "Humeur", "Suicide"],
    "Associations",
    "Le mésusage d’alcool est souvent associé au tabac (très fréquent), au cannabis, aux benzodiazépines, et à des troubles psychiatriques (dépression, troubles anxieux, trouble bipolaire, TDAH, troubles de la personnalité), primaires ou induits. Le risque suicidaire est majoré. Les deux troubles se traitent en même temps.",
    SFA, saisie=vrai_faux("V Une dépression peut être induite par l’alcool | L’alcool améliore la dépression",
                          "V Le risque suicidaire est majoré | Le risque suicidaire est diminué",
                          "F Le trouble psychiatrique se traite après le sevrage | Les deux troubles se traitent en même temps")))
C(Carte("alc-v-social", "076-10", "sante-publique", "Complications sociales de l’alcool", "multi", 5,
    "Complications sociales du mésusage d’alcool ?",
    ["Emploi, famille, violences, accidents"],
    ["Travail", "Justice", "Précarité"],
    "Retentissement",
    "Complications sociales : absentéisme et perte d’emploi, ruptures familiales, violences conjugales et intrafamiliales, accidents de la route et du travail, problèmes judiciaires, endettement, isolement. Le lien avec la précarité est réciproque : la précarité favorise le mésusage, qui aggrave la précarité.",
    BEH, saisie=multiple("+Perte d’emploi", "+Violences conjugales", "+Accidents de la route", "Amélioration du sommeil", "Gain de revenus")))
C(Carte("alc-v-compl", "076-12", "complications", "Complications médicales de l’alcool", "match", 5,
    "Associe chaque complication de l’alcool à l’organe atteint.",
    ["Cirrhose : foie ; neuropathie : nerf ; cardiomyopathie : cœur"],
    ["Organe", "Chronique", "Toxicité"],
    "Atteintes",
    "Complications médicales : hépatiques (stéatose, hépatite alcoolique, cirrhose), digestives (pancréatite, cancers ORL et œsophagiens), neurologiques (polyneuropathie, Gayet-Wernicke, Korsakoff, atrophie cérébelleuse), cardiovasculaires (HTA, cardiomyopathie dilatée, fibrillation atriale), hématologiques (macrocytose, thrombopénie).",
    SFA, saisie=appariement(("Cirrhose", "Foie"), ("Pancréatite chronique", "Pancréas"), ("Polyneuropathie", "Nerfs périphériques"), ("Cardiomyopathie dilatée", "Cœur"))))
C(Carte("alc-v-marqueurs-vf", "076-11", "biologie", "Marqueurs biologiques de l’alcool", "truefalse", 6,
    "Marqueurs biologiques de consommation d’alcool : vrai ou faux ?",
    ["GGT, VGM, CDT, chacun imparfait"],
    ["Transferrine", "Macrocytose", "Spécificité"],
    "Usage chronique",
    "Marqueurs de consommation chronique : GGT (sensible mais peu spécifique, normalisation en 4 à 10 semaines), VGM (macrocytose, normalisation en 3 mois), transferrine désialylée ou CDT (la plus spécifique, normalisation en 2-3 semaines). L’alcoolémie témoigne d’une consommation récente. Ils servent au suivi plus qu’au dépistage.",
    SFA, saisie=vrai_faux("V La CDT est le marqueur le plus spécifique | La CDT est le marqueur le moins spécifique",
                          "V Le VGM se normalise en environ 3 mois | Le VGM se normalise en 3 jours",
                          "F Une GGT élevée signe une consommation d’alcool | Une GGT élevée a d’autres causes possibles")))
C(Carte("alc-w-coma-glyc", "076-08", "biologie", "Intoxication alcoolique aiguë", "single", 5,
    "Patient comateux sentant l’alcool : premier examen au lit ?",
    ["Glycémie capillaire"],
    ["Hypoglycémie", "Doigt", "Immédiat"],
    "Cause curable",
    "Devant un coma chez un patient alcoolisé : glycémie capillaire immédiate (hypoglycémie fréquente), recherche d’un traumatisme crânien (scanner au moindre doute), d’une co-intoxication, d’une hypothermie. L’alcoolémie ne doit pas tout expliquer.",
    SFA, saisie=unique("+Glycémie capillaire", "Électroencéphalogramme", "Ponction lombaire", "IRM cérébrale")))
C(Carte("alc-w-pec-baclo", "076-15", "medicaments", "Prise en charge du mésusage d’alcool", "single", 6,
    "Maintien de l’abstinence après sevrage : médicament de première intention ?",
    ["Acamprosate ou naltrexone"],
    ["Envie", "Rechute", "Craving"],
    "Réduire le craving",
    "Après sevrage, l’acamprosate ou la naltrexone aident au maintien de l’abstinence ; le disulfirame est réservé à des patients motivés et encadrés. Le nalméfène et le baclofène visent la réduction de consommation.",
    SFA, saisie=unique("+Acamprosate ou naltrexone", "Benzodiazépine au long cours", "Neuroleptique sédatif", "Antidépresseur tricyclique")))
C(Carte("alc-w-motiv-reflet", "076-16", "prises-en-charge", "Entretien motivationnel", "truefalse", 6,
    "Entretien motivationnel : vrai ou faux ?",
    ["Questions ouvertes, reflets, valorisation"],
    ["Écoute", "Reformuler", "Autonomie"],
    "Outils de l’entretien",
    "Les outils de l’entretien motivationnel sont les questions ouvertes, la valorisation, les reflets et les résumés. Il respecte l’autonomie du patient, évite la confrontation et le réflexe correcteur, et fait émerger le discours-changement.",
    HAS, saisie=vrai_faux("V Les questions ouvertes sont privilégiées | Les questions fermées sont privilégiées",
                          "V L’autonomie du patient est respectée | Le médecin impose l’objectif",
                          "V Le réflexe correcteur est à éviter | Le réflexe correcteur est encouragé")))
C(Carte("alc-w-reperes-jour", "076-04", "seuils", "Repères de consommation", "single", 5,
    "Repères de consommation à moindre risque : maximum de verres par jour ?",
    ["2 verres"],
    ["Quotidien", "Verre standard", "Santé publique"],
    "Pas tous les jours",
    "Repères à moindre risque (Santé publique France) : pas plus de 10 verres standard par semaine, pas plus de 2 verres par jour, et des jours sans consommation. Zéro alcool pendant la grossesse.",
    BEH, saisie=unique("+2 verres", "4 verres", "6 verres", "1 verre par semaine")))
C(Carte("alc-w-cim-nocif", "076-05", "maladies", "Usage nocif et dépendance", "truefalse", 6,
    "Critères CIM-11 de l’alcool : vrai ou faux ?",
    ["Dépendance : perte de contrôle, priorité, signes physiques"],
    ["Maîtrise", "Tolérance", "Sevrage"],
    "Deux sur trois",
    "Dépendance CIM-11 : au moins 2 des 3 critères (altération du contrôle, priorité croissante à l’alcool, signes physiologiques : tolérance, sevrage), sur 12 mois (ou 3 mois si continu). Usage nocif : dommage physique ou mental, ou à autrui, sans dépendance.",
    CIM, saisie=vrai_faux("V La tolérance est un signe physiologique | La tolérance est un critère social",
                          "V L’usage nocif comporte un dommage | L’usage nocif est sans dommage",
                          "V La dépendance exige 2 critères sur 3 | La dépendance exige les 3 critères")))
C(Carte("alc-w-sevrage-prev", "076-07", "medicaments", "Sevrage alcoolique", "single", 6,
    "Prévention du syndrome de sevrage alcoolique : traitement de référence ?",
    ["Benzodiazépine"],
    ["Diazépam", "Convulsions", "Delirium"],
    "Selon le score de Cushman",
    "Les benzodiazépines (diazépam, ou oxazépam si insuffisance hépatique) préviennent le syndrome de sevrage et ses complications (convulsions, delirium tremens), adaptées au score de Cushman, avec hydratation et vitamine B1.",
    SFA, saisie=unique("+Benzodiazépine", "Neuroleptique incisif", "Antidépresseur", "Bêtabloquant")))
C(Carte("alc-w-comorb", "076-09", "maladies", "Comorbidités addictives et psychiatriques", "single", 6,
    "Alcoolodépendance : addiction associée la plus fréquente ?",
    ["Tabac"],
    ["Cigarette", "Nicotine", "Polyconsommation"],
    "Association fréquente",
    "Le tabac est l’addiction la plus fréquemment associée au mésusage d’alcool (plus de 80 % des alcoolodépendants fument). Les troubles anxieux et dépressifs, les troubles bipolaires et les autres substances sont fréquents.",
    SFA, saisie=unique("+Tabac", "Jeux vidéo", "Café", "Achats compulsifs")))
C(Carte("alc-w-social", "076-10", "sante-publique", "Alcool et précarité", "single", 6,
    "Mésusage d’alcool chez un patient précaire : dispositif médico-social spécialisé ?",
    ["CSAPA"],
    ["Addictologie", "Gratuit", "Ambulatoire"],
    "Centre de soins",
    "Les CSAPA (centres de soins, d’accompagnement et de prévention en addictologie) assurent gratuitement une prise en charge médico-psycho-sociale. Les CAARUD accueillent les usagers actifs (réduction des risques).",
    SFA, saisie=unique("+CSAPA", "Centre de vaccination", "Centre de planification", "Centre médico-psychologique de l’enfant")))
C(Carte("alc-w-compl-neuro", "076-12", "complications", "Complications médicales de l’alcool", "multi", 6,
    "Complications neurologiques du mésusage chronique d’alcool ?",
    ["Polyneuropathie, Wernicke, Korsakoff, atrophie cérébelleuse"],
    ["Nerfs", "Thiamine", "Mémoire"],
    "Système nerveux",
    "Complications neurologiques : polyneuropathie sensitivomotrice des membres inférieurs, encéphalopathie de Gayet-Wernicke, syndrome de Korsakoff, atrophie cérébelleuse, troubles cognitifs, crises d’épilepsie de sevrage.",
    SFA, saisie=multiple("+Polyneuropathie des membres inférieurs", "+Syndrome de Korsakoff", "+Atrophie cérébelleuse", "Sclérose en plaques", "Myasthénie")))
C(Carte("alc-w-marqueurs-cdt", "076-11", "biologie", "Marqueurs biologiques", "single", 6,
    "Marqueur biologique le plus spécifique d’une consommation chronique d’alcool ?",
    ["Transferrine désialylée"],
    ["CDT", "Spécificité", "Semaines"],
    "Plus spécifique que les GGT",
    "La transferrine désialylée (CDT) est le marqueur le plus spécifique d’une consommation chronique excessive ; elle se normalise en 2 à 4 semaines d’abstinence. Les GGT et le VGM sont moins spécifiques.",
    SFA, saisie=unique("+Transferrine désialylée", "Gamma-GT", "VGM", "Rapport des transaminases ASAT sur ALAT")))
C(Carte("alc-w-categories", "076-02", "maladies", "Définitions en addictologie", "single", 6,
    "Consommation au-delà des repères sans dommage actuel : catégorie ?",
    ["Usage à risque"],
    ["Repères", "Dommage", "Potentiel"],
    "Mésusage sans complication",
    "Usage à risque : consommation dépassant les repères ou dans des situations à risque (grossesse, conduite), sans dommage actuel. Usage nocif : dommage avéré sans dépendance. Dépendance : critères CIM-11.",
    CIM, saisie=unique("+Usage à risque", "Usage nocif", "Dépendance", "Usage à faible risque selon les repères")))
C(Carte("alc-w-dsm", "076-03", "scores", "CIM-11 et DSM-5", "single", 6,
    "Trouble de l’usage d’alcool DSM-5 : nombre minimal de critères sur 11 ?",
    ["2"],
    ["Sévérité", "Douze mois", "Dimensionnel"],
    "Léger, modéré ou sévère",
    "DSM-5 : trouble de l’usage si au moins 2 critères sur 11 en 12 mois ; léger (2-3), modéré (4-5), sévère (6 ou plus). La CIM-11 garde une approche catégorielle (usage nocif, dépendance).",
    CIM, saisie=unique("+2", "6", "11", "1")))
C(Carte("alc-w-prev-evin", "076-13", "sante-publique", "Prévention primaire", "truefalse", 6,
    "Prévention primaire du mésusage d’alcool : vrai ou faux ?",
    ["Loi Évin : encadre la publicité"],
    ["Marketing", "Mineurs", "Taxes"],
    "Mesures collectives",
    "Prévention primaire : loi Évin (encadrement de la publicité), interdiction de vente aux mineurs, taxation, pictogramme femme enceinte, repères de consommation, campagnes d’information (Dry January).",
    HAS, saisie=vrai_faux("V La vente aux mineurs est interdite | La vente aux mineurs est autorisée dès 16 ans",
                          "V Un pictogramme vise la grossesse | Le pictogramme vise la conduite automobile",
                          "V La taxation réduit la consommation | La taxation augmente la consommation")))
C(Carte("alc-w-auditc", "076-06", "scores", "Repérage du mésusage", "truefalse", 6,
    "AUDIT-C : vrai ou faux ?",
    ["Trois questions sur la consommation"],
    ["Fréquence", "Quantité", "Seuil"],
    "Repérage rapide",
    "L’AUDIT-C comporte 3 questions (fréquence, quantité habituelle, fréquence des consommations de 6 verres ou plus). Un score ≥ 3 chez la femme ou ≥ 4 chez l’homme évoque un mésusage ; ≥ 10 une dépendance probable.",
    HAS, saisie=vrai_faux("V Il comporte 3 questions | Il comporte 10 questions",
                          "V Le seuil est plus bas chez la femme | Le seuil est plus bas chez l’homme",
                          "V Un score élevé évoque une dépendance | Un score élevé évoque une abstinence")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("alc-z-co1", "076-12", "prises-en-charge", "Thiamine", "truefalse", 5,
    "Carence en thiamine chez le patient alcoolodépendant : vrai ou faux ?",
    ["Vrai"],
    ["Glucose", "Vitamine B1", "Délai"],
    "Prévention",
    "La carence en thiamine (vitamine B1) expose à l’encéphalopathie de Gayet-Wernicke : la thiamine est donnée sans attendre, avant tout apport glucosé.",
    SFA, saisie=vrai_faux("V La thiamine est donnée avant le glucose | Le glucose est donné avant la thiamine",
                          "V La thiamine est donnée sans attendre de dosage | La thiamine attend le résultat du dosage",
                          "V La carence expose au Gayet-Wernicke | La carence expose à la maladie de Parkinson")))
C(Carte("alc-z-co2", "076-12", "complications", "Complications générales", "sort", 5,
    "Complication de l’alcool : digestive ou neurologique ?",
    ["Digestive : cirrhose, pancréatite, cancers ORL-œsophage ; neurologique : polyneuropathie, Wernicke, épilepsie de sevrage"],
    ["Foie", "Nerfs", "Pancréas"],
    "Complications",
    "Complications médicales : digestives (stéatose, hépatite alcoolique, cirrhose, pancréatite, cancers ORL, œsophage, foie), neurologiques (polyneuropathie, Gayet-Wernicke, Korsakoff, atrophie cérébelleuse, crises d’épilepsie de sevrage), cardiovasculaires (cardiomyopathie, HTA, FA).",
    HAS, saisie=tri("Complication digestive", "Complication neurologique",
                    a=("Cirrhose", "Pancréatite chronique", "Cancer de l’œsophage"),
                    b=("Polyneuropathie", "Encéphalopathie de Gayet-Wernicke", "Crise d’épilepsie de sevrage"))))
C(Carte("alc-z-co3", "076-12", "complications", "Cardiovasculaire", "multi", 5,
    "Complications cardiovasculaires de l’alcool ?",
    ["Cardiomyopathie dilatée", "Hypertension artérielle", "Fibrillation atriale"],
    ["Myocarde", "Pression", "Rythme"],
    "Cœur",
    "L’alcool donne une cardiomyopathie dilatée, une HTA et des troubles du rythme (FA, « holiday heart syndrome »).",
    HAS, saisie=multiple("+Cardiomyopathie dilatée", "+Hypertension artérielle", "+Fibrillation atriale", "Rétrécissement mitral rhumatismal", "Péricardite constrictive tuberculeuse")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("alc-u-pec1", "076-15", "medicaments", "Médicaments du mésusage", "match", 5,
    "Associe chaque médicament à son objectif dans le mésusage d’alcool.",
    ["Acamprosate : maintien ; nalméfène : réduction"],
    ["Sevrage", "Boire moins", "Aversion"],
    "Buts thérapeutiques",
    "Maintien de l’abstinence : acamprosate, naltrexone ; réduction de consommation : nalméfène, baclofène ; le disulfirame (effet antabuse) est réservé à des patients motivés. L’abstinence est la plus sûre en cas de dépendance sévère, la réduction est acceptable si le patient la choisit.",
    SFA, saisie=appariement(("Acamprosate", "Maintien de l’abstinence"), ("Nalméfène", "Réduction de consommation"), ("Disulfirame", "Effet antabuse"))))
C(Carte("alc-u-pec2", "076-15", "prises-en-charge", "Objectif de consommation", "truefalse", 5,
    "Prise en charge du trouble de l’usage d’alcool : vrai ou faux ?",
    ["Objectif choisi avec le patient"],
    ["Abstinence", "Réduction", "Comorbidités"],
    "Principes",
    "L’objectif (abstinence ou réduction) se choisit avec le patient ; l’abstinence est la plus sûre en cas de dépendance sévère ; prise en charge des comorbidités psychiatriques et somatiques.",
    SFA, saisie=vrai_faux("V La réduction est acceptable si le patient la choisit | La réduction est inacceptable chez un patient dépendant",
                          "V L’abstinence est la plus sûre en dépendance sévère | La réduction est préférable en dépendance sévère",
                          "V Les comorbidités sont prises en charge | Les comorbidités attendent le sevrage complet")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("alc-q-coma1", "076-08", "biologie", "Alcoolémie et coma", "single", 6,
    "Coma profond, alcoolémie à 0,8 g/L : conduite ?",
    ["Chercher une autre cause"],
    ["Cohérence", "Discordance", "Profondeur"],
    "Raisonnement",
    "L’ivresse ne doit être retenue qu’après avoir éliminé hypoglycémie, traumatisme crânien (hématome), co-intoxication, méningite, sevrage avec crise convulsive, encéphalopathie de Gayet-Wernicke ; l’alcoolémie doit être cohérente avec la profondeur du coma.",
    SFA, saisie=unique("+Chercher une autre cause", "Retenir le coma éthylique", "Surveiller sans examen", "Retour à domicile")))
C(Carte("alc-q-coma2", "076-08", "imagerie", "Scanner après chute", "single", 5,
    "Ivresse avec plaie du scalp et somnolence croissante : examen ?",
    ["Scanner cérébral"],
    ["Traumatisme", "Hématome", "Chute"],
    "Examen",
    "Chez un patient alcoolisé, un traumatisme crânien ou une aggravation de la vigilance impose un scanner cérébral pour éliminer un hématome.",
    SFA, saisie=unique("+Scanner cérébral", "Électroencéphalogramme", "Radiographie du crâne", "Ponction lombaire")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("alc-f-rep1", "076-04", "seuils", "Alcool : grossesse", "single", 5,
    "Repère de consommation d’alcool pendant la grossesse ?",
    ["Zéro alcool"],
    ["Fœtus", "Repère"],
    "Grossesse",
    "Repères à moindre risque (Santé publique France) : maximum 10 verres standard par semaine, 2 par jour, des jours sans consommation ; zéro alcool pendant la grossesse.",
    HAS, saisie=unique("+Zéro alcool", "1 verre par jour", "Vin seulement", "2 verres par semaine")))
C(Carte("alc-f-ver1", "076-06", "seuils", "Verre standard : bière", "single", 5,
    "Demi de bière à 5 % servi au bar : nombre de verres standard ?",
    ["1"],
    ["10 g", "Équivalence"],
    "Équivalence",
    "Un verre standard contient 10 g d’alcool pur, quelle que soit la boisson servie au bar (25 cL de bière, 10 cL de vin, 3 cL d’alcool fort) ; AUDIT-C : fréquence de consommation, nombre de verres un jour typique, fréquence des consommations de 6 verres ou plus.",
    HAS, saisie=unique("+1", "2", "3", "0,5")))
C(Carte("alc-f-mq1", "076-11", "biologie", "GGT : abstinence", "single", 6,
    "GGT élevées par l’alcool : délai de normalisation après arrêt ?",
    ["4 à 10 semaines"],
    ["Abstinence", "Suivi"],
    "Cinétique",
    "Marqueurs d’une consommation chronique : GGT (se normalisent en 4 à 10 semaines d’abstinence selon le niveau de départ), VGM (environ 3 mois), transferrine désialylée (la plus spécifique, quelques semaines) ; chacun imparfait, ils servent au suivi plus qu’au dépistage ; l’alcoolémie témoigne d’une prise récente.",
    HAS, saisie=unique("+4 à 10 semaines", "48 heures", "6 mois", "1 an")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("alc-e-sev1", "076-07", "medicaments", "Sevrage : insuffisance hépatique", "single", 5,
    "Sevrage alcoolique avec insuffisance hépatique : benzodiazépine ?",
    ["Oxazépam"],
    ["Demi-vie courte", "Foie", "Glucuronoconjugaison"],
    "Molécule",
    "Prévention du sevrage : benzodiazépine à demi-vie longue (diazépam) ; oxazépam si insuffisance hépatique ou sujet âgé. Vitamine B1 associée.",
    SFA, saisie=unique("+Oxazépam", "Diazépam", "Clonazépam", "Bromazépam")))
C(Carte("alc-e-dt1", "076-07", "prises-en-charge", "Delirium tremens : lieu", "single", 4,
    "Delirium tremens : lieu de prise en charge ?",
    ["Soins intensifs"],
    ["Surveillance", "Hydratation", "Gravité"],
    "Lieu",
    "Le delirium tremens (confusion, hallucinations, fièvre, 2-4 jours après l’arrêt) impose une surveillance en soins intensifs ; le sevrage expose aussi au risque de crise convulsive.",
    SFA, saisie=unique("+Soins intensifs", "Domicile", "Psychiatrie libre", "Consultation")))
C(Carte("alc-e-rep1", "076-13", "seuils", "Repères de consommation", "single", 3,
    "Repère de consommation d’alcool à moindre risque : maximum par semaine ?",
    ["10 verres standard"],
    ["Santé publique", "2 par jour", "Jours sans"],
    "Repère",
    "Repères (SPF/INCa 2017) : maximum 10 verres standard par semaine, pas plus de 2 par jour, et des jours sans consommation.",
    BEH, saisie=unique("+10 verres standard", "21 verres standard", "14 verres standard", "5 verres standard")))
C(Carte("alc-e-cim1", "076-03", "scores", "CIM-11 : durée", "single", 6,
    "Dépendance à l’alcool CIM-11 : durée minimale si usage continu ?",
    ["Trois mois"],
    ["Quotidien", "Critères", "Période"],
    "Durée",
    "CIM-11 : dépendance si au moins 2 des 3 éléments (perte de contrôle, priorité croissante donnée à l’alcool, signes physiologiques) sur 12 mois, ou 3 mois d’usage quotidien ou presque. La première version de la CIM-11 demandait 1 mois : ce chiffre se lit encore dans certains cours.",
    CIM, saisie=unique("+Trois mois", "Une semaine", "Dix-huit mois", "Trois ans")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("alc-b-cim1", "076-05", "scores", "Usage nocif (CIM-11)", "single", 4,
    "Usage nocif d’alcool (CIM-11) : définition ?",
    ["Dommages à la santé, sans dépendance"],
    ["12 mois", "Tiers"],
    "Définition",
    "CIM-11 : usage nocif : mode de consommation ayant causé des dommages à la santé physique ou mentale, ou à autrui (accidents, violences), pendant au moins 12 mois (ou 1 mois si usage quotidien), sans dépendance. Dépendance : ≥ 2 des 3 : perte de contrôle (quantité, fréquence, arrêt), priorité croissante, signes physiologiques (tolérance, sevrage), sur 12 mois ou 3 mois si continu.",
    CIM, saisie=unique("+Dommages à la santé, sans dépendance", "Plus de 10 verres par semaine", "Ivresses répétées le week-end", "Syndrome de sevrage")))
C(Carte("alc-b-cim2", "076-05", "scores", "Dépendance (CIM-11)", "single", 5,
    "Dépendance (CIM-11) : nombre de dimensions requises ?",
    ["2 sur 3"],
    ["Contrôle", "Physiologique"],
    "Critère",
    "≥ 2 des 3 dimensions : perte de contrôle, priorité croissante, signes physiologiques ; sur 12 mois ou 3 mois si continu.",
    CIM, saisie=unique("+2 sur 3", "1 sur 3", "3 sur 3", "6 sur 11")))
C(Carte("alc-b-soc1", "076-10", "sante-publique", "CSAPA", "single", 4,
    "Structure assurant gratuitement une prise en charge médico-psycho-sociale des addictions ?",
    ["CSAPA"],
    ["Centres de soins", "Gratuit"],
    "Structure",
    "Complications sociales du mésusage d’alcool : perte d’emploi, ruptures familiales, problèmes judiciaires, précarité (cause et conséquence). Les CSAPA (centres de soins, d’accompagnement et de prévention en addictologie) assurent gratuitement une prise en charge médico-psycho-sociale ; les CAARUD accueillent les usagers actifs (réduction des risques).",
    HAS, saisie=unique("+CSAPA", "CAARUD", "PMI", "MDPH")))
C(Carte("alc-b-soc2", "076-10", "sante-publique", "CAARUD", "single", 5,
    "CAARUD : mission ?",
    ["Réduction des risques"],
    ["Usagers actifs", "Accueil"],
    "Mission",
    "Les CAARUD accueillent les usagers actifs : réduction des risques, matériel, accès aux droits.",
    HAS, saisie=unique("+Réduction des risques", "Sevrage hospitalier complet", "Expertise judiciaire", "Prescription de baclofène")))
C(Carte("alc2-b-med1", "076-20", "prises-en-charge", "Maintien de l’abstinence", "multi", 4,
    "Médicaments du maintien de l’abstinence en alcool ?",
    ["Acamprosate, naltrexone, disulfirame"],
    ["Rechute", "Craving"],
    "Molécules",
    "Médicaments de la dépendance à l’alcool : maintien de l’abstinence : acamprosate, naltrexone, disulfirame en seconde intention ; réduction de la consommation : nalméfène, baclofène.",
    SFA, saisie=multiple("+Acamprosate", "+Naltrexone", "+Disulfirame", "Diazépam au long cours", "Méthadone")))
C(Carte("alc2-b-med2", "076-20", "prises-en-charge", "Réduction de consommation", "single", 5,
    "Objectif de réduction de la consommation d’alcool : médicament ?",
    ["Nalméfène"],
    ["Opioïde", "À la demande"],
    "Molécule",
    "Réduction : nalméfène (ou baclofène) ; maintien de l’abstinence : acamprosate, naltrexone.",
    SFA, saisie=unique("+Nalméfène", "Disulfirame", "Acamprosate", "Buprénorphine")))
C(Carte("alc2-b-med3", "076-20", "prises-en-charge", "Disulfirame", "single", 5,
    "Disulfirame : place ?",
    ["Seconde intention"],
    ["Effet antabuse", "Aversion"],
    "Rang",
    "Le disulfirame (effet antabuse) est utilisé en seconde intention, chez un patient motivé.",
    SFA, saisie=unique("+Seconde intention", "Première intention", "Sevrage aigu", "Prévention du delirium")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("alc-n-sev1", "076-17", "prises-en-charge", "BZD du sevrage", "single", 4,
    "Sevrage d’alcool, insuffisance hépatique : benzodiazépine ?",
    ["Oxazépam"],
    ["Demi-vie courte", "Foie"],
    "Molécule",
    "Sevrage encadré : benzodiazépine à demi-vie longue (diazépam) sur une durée courte (7 à 10 jours), qui préviennent convulsions et delirium tremens ; oxazépam si insuffisance hépatique ou sujet âgé ; vitamine B1, hydratation, surveillance (score de Cushman).",
    SFA, saisie=unique("+Oxazépam", "Diazépam", "Clonazépam", "Zolpidem")))
C(Carte("alc-n-sev2", "076-17", "prises-en-charge", "Durée des BZD", "single", 5,
    "Sevrage d’alcool : durée de la benzodiazépine ?",
    ["Courte, 7-10 jours"],
    ["Dépendance", "Décroissance"],
    "Durée",
    "Les benzodiazépines du sevrage sont prescrites sur une durée courte (7 à 10 jours, décroissante) pour éviter une dépendance.",
    HAS, saisie=unique("+Courte, 7-10 jours", "3 mois", "6 mois", "Au long cours")))
C(Carte("alc-n-dt1", "076-18", "signes", "Delirium tremens", "single", 4,
    "Delirium tremens : hallucinations typiques ?",
    ["Zoopsiques"],
    ["Animaux", "Visuelles"],
    "Sémiologie",
    "Delirium tremens : confusion, agitation, hallucinations souvent zoopsiques, sueurs, fièvre, tachycardie, déshydratation : urgence vitale en réanimation (BZD IV, réhydratation, vitamine B1).",
    SFA, saisie=unique("+Zoopsiques", "Auditives élémentaires", "Olfactives", "Gustatives")))
C(Carte("alc-n-dt2", "076-18", "prises-en-charge", "Lieu de prise en charge", "single", 4,
    "Delirium tremens : lieu de prise en charge ?",
    ["Réanimation"],
    ["Urgence vitale", "Surveillance"],
    "Lieu",
    "Le delirium tremens est une urgence vitale prise en charge en réanimation ou soins intensifs.",
    HAS, saisie=unique("+Réanimation", "Domicile", "Hôpital de jour", "Consultation d’addictologie")))
C(Carte("alc-n-rpib1", "076-14", "prises-en-charge", "Intervention brève", "single", 4,
    "Intervention brève : durée ?",
    ["5 à 20 minutes"],
    ["RPIB", "Repérage"],
    "Durée",
    "RPIB : repérage (AUDIT-C) puis intervention brève de 5 à 20 minutes : restitution, information sur les risques, échange sur les avantages d’une réduction, conseils pratiques, objectif choisi par le patient, remise de documentation ; attitude empathique, non moralisatrice.",
    HAS, saisie=unique("+5 à 20 minutes", "1 heure", "1 minute", "3 heures")))
C(Carte("alc-n-rpib2", "076-14", "prises-en-charge", "Contenu de l’intervention brève", "multiple", 4,
    "Intervention brève : contenu ?",
    ["Restitution du score", "Avantages d’une réduction", "Conseils pratiques", "Documentation"],
    ["Empathie", "AUDIT"],
    "Contenu",
    "L’intervention brève restitue le résultat du repérage, échange sur les avantages d’une réduction, donne des conseils pratiques et une documentation, avec une attitude empathique et non moralisatrice.",
    HAS, saisie=multiple("+Restitution du score", "+Avantages d’une réduction", "+Conseils pratiques", "+Documentation", "Prescription de baclofène", "Sermon sur les dangers")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("adro-m-def1", "076-02", "maladies", "Usages de substances", "match", 5,
    "Associer usage et définition",
    ["Associer"],
    ["CIM-11", "Consommation"],
    "Définitions",
    "Usage à faible risque : consommation sous les repères. Usage à risque : sans dommage actuel mais consommation dépassant les repères ou contexte exposant (grossesse, conduite). Usage nocif (CIM-11) : dommages physiques ou psychiques. Dépendance : critères CIM-11 (contrôle altéré, priorité, signes physiologiques).",
    CIM, saisie=appariement(("Faible risque", "Sous les repères"), ("À risque", "Sans dommage actuel"), ("Nocif", "Dommages présents"), ("Dépendance", "Perte de contrôle"))))
C(Carte("adro-m-str1", "076-19", "sante-publique", "Structures en addictologie", "multiple", 5,
    "Addictologie : structures et groupes d’aide ?",
    ["CSAPA", "CAARUD", "Alcooliques anonymes", "SSR addictologiques"],
    ["Entraide", "Réduction des risques"],
    "Structures",
    "Structures : CSAPA (centres de soins, d’accompagnement et de prévention en addictologie, pluridisciplinaires), CAARUD (accueil et accompagnement à la réduction des risques), consultations jeunes consommateurs, ELSA à l’hôpital, SSR addictologiques (soins de suite après sevrage). Groupes d’entraide : Alcooliques anonymes, Croix bleue, Vie libre.",
    SFA, saisie=multiple("+CSAPA", "+CAARUD", "+Alcooliques anonymes", "+SSR addictologiques", "CMPP", "EHPAD")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("alc-r-em1", "076-16", "prises-en-charge", "Entretien motivationnel", "truefalse", 4,
    "Techniques de l’entretien motivationnel : vrai ou faux ?",
    ["Évaluer"],
    ["Ambivalence", "Collaboratif"],
    "Principes",
    "Style collaboratif, centré sur le patient, explorant l’ambivalence (avantages et inconvénients de la consommation et du changement) pour renforcer le discours-changement ; questions ouvertes, écoute réflexive, valorisation, résumés ; éviter la confrontation et le réflexe correcteur.",
    HAS, saisie=vrai_faux("V Collaboratif | Directif", "V Explore l’ambivalence | Évite d’aborder l’ambivalence", "V Renforce le discours-changement | Confronte le patient au déni", "V Questions ouvertes | Questions fermées privilégiées")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("alc-i-epi1", "076-01", "sante-publique", "Alcool en France : chiffres", "truefalse", 3,
    "Consommation d’alcool : chiffres français, vrai ou faux ?",
    ["Évaluer"],
    ["Repères", "Mortalité"],
    "Épidémiologie",
    "Selon le BEH 2019 : ≈ 41 000 décès attribuables à l’alcool en 2015 (cancers, maladies cardiovasculaires, digestives, accidents) ; environ un adulte sur quatre (18-75 ans) dépasse les repères de consommation à moindre risque.",
    BEH, saisie=vrai_faux("V ≈ 41 000 décès attribuables | ≈ 4 100 décès attribuables", "V Un adulte sur quatre au-delà des repères | Un adulte sur cent au-delà des repères", "V Cancers parmi les causes | Cancers hors des causes")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("alc-p-iaa1", "076-08", "prises-en-charge", "Coma éthylique : pièges", "multiple", 3,
    "Coma supposé éthylique : situations imposant un scanner cérébral ?",
    ["Aggravation de la vigilance", "Signe de localisation", "Coma disproportionné à l’alcoolémie"],
    ["Ivresse", "Urgence"],
    "Diagnostic différentiel",
    "L’alcoolémie doit être cohérente avec la profondeur du coma ; une aggravation de la vigilance, un signe de localisation ou un traumatisme imposent un scanner cérébral pour éliminer un hématome. Rechercher aussi hypoglycémie, sevrage avec crise convulsive, encéphalopathie de Gayet-Wernicke, inhalation.",
    SFA, saisie=multiple("+Aggravation de la vigilance", "+Signe de localisation", "+Coma disproportionné à l’alcoolémie", "Haleine alcoolisée", "Vomissements isolés")))
C(Carte("alc-p-iaa2", "076-08", "complications", "Complications de l’ivresse aiguë", "match", 3,
    "Signe et complication à évoquer chez l’alcoolisé : appariez.",
    ["Appariement"],
    ["Ivresse", "Complications"],
    "Complications",
    "Sueurs, confusion : hypoglycémie. Ophtalmoplégie, ataxie : encéphalopathie de Gayet-Wernicke. Toux et désaturation après vomissements : inhalation. Clonies généralisées à l’arrêt : sevrage avec crise convulsive.",
    SFA, saisie=appariement(("Sueurs et confusion", "Hypoglycémie"), ("Ophtalmoplégie et ataxie", "Gayet-Wernicke"), ("Désaturation après vomissements", "Inhalation"))))

# --- couverture 2026-12 (vague 27) ---

# --- couverture 2026-12 (vague 28) ---
C(Carte("alc-u2-sev1", "076-17", "prises-en-charge", "Sevrage encadré d’alcool", "multiple", 3,
    "Sevrage d’alcool encadré : prescriptions recommandées ?",
    ["Benzodiazépine à demi-vie longue", "Vitamine B1", "Hydratation orale", "Surveillance par le score de Cushman"],
    ["Alcool", "Hospitalisation"],
    "Prévention",
    "Sevrage encadré : benzodiazépine à demi-vie longue (diazépam) qui préviennent convulsions et delirium tremens, posologie guidée par le score de Cushman, durée courte pour éviter une dépendance (7-10 jours), vitamine B1 (Gayet-Wernicke), hydratation orale. Les neuroleptiques abaissent le seuil épileptogène.",
    HAS, saisie=multiple("+Benzodiazépine à demi-vie longue", "+Vitamine B1", "+Hydratation orale", "+Surveillance par le score de Cushman", "Neuroleptique sédatif d’emblée", "Restriction hydrique")))
C(Carte("alc-u2-dt1", "076-18", "prises-en-charge", "Delirium tremens", "multiple", 3,
    "Delirium tremens : éléments de la prise en charge ?",
    ["Hospitalisation en soins intensifs ou réanimation", "Benzodiazépine à forte dose", "Réhydratation intraveineuse", "Vitamine B1 parentérale"],
    ["Confusion", "Sevrage"],
    "Urgence vitale",
    "Delirium tremens : confusion, agitation, hallucinations, fièvre, sueurs, tachycardie, déshydratation : urgence vitale en réanimation ou soins intensifs. Traitement : benzodiazépine à forte dose, réhydratation IV et correction ionique, vitamine B1 parentérale avant le glucose, surveillance rapprochée.",
    HAS, saisie=multiple("+Hospitalisation en soins intensifs ou réanimation", "+Benzodiazépine à forte dose", "+Réhydratation intraveineuse", "+Vitamine B1 parentérale", "Contention sans sédation associée", "Perfusion de glucosé seule sans vitamine")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("alc-x2-med1", "076-20", "medicaments", "Médicaments de la dépendance à l’alcool", "match", 2,
    "Associer chaque médicament à son objectif.",
    ["Appariement"],
    ["Alcool", "Addiction"],
    "Objectif",
    "Maintien de l’abstinence : acamprosate, naltrexone ; disulfirame par effet antabuse (en 2e intention). Réduction de la consommation : nalméfène, baclofène.",
    HAS, saisie=appariement(("Acamprosate", "Maintien de l’abstinence"), ("Disulfirame", "Effet antabuse"), ("Nalméfène", "Réduction de la consommation"))))
C(Carte("alc-x2-rpib1", "076-14", "prises-en-charge", "Intervention brève", "truefalse", 2,
    "Repérage précoce et intervention brève (RPIB) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alcool", "Consultation"],
    "Attitude",
    "RPIB : repérage par questionnaire (AUDIT-C), restitution des résultats, information sur les risques, conseil de réduction, choix d’objectifs ; attitude empathique et non moralisatrice ; quelques minutes en soins primaires.",
    HAS, saisie=vrai_faux("V Attitude empathique | Attitude moralisatrice", "V Quelques minutes | Plusieurs heures", "V Réalisable en soins primaires | Réservé aux centres spécialisés")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("alc-a3-prev1", "076-13", "sante-publique", "Prévention primaire de l’alcool", "multiple", 2,
    "Alcool : mesures réglementaires de prévention primaire ?",
    ["Pictogramme femme enceinte", "Contrôles d’alcoolémie au volant", "Interdiction de vente aux mineurs"],
    ["Alcool", "Population"],
    "Prévention",
    "Prévention primaire : loi Évin (publicité), taxes, interdiction de vente aux mineurs, pictogramme femme enceinte, contrôle de l’alcoolémie au volant, campagnes d’information, éducation à la santé ; réduction de l’offre et de la demande.",
    HAS, saisie=multiple("+Pictogramme femme enceinte", "+Contrôles d’alcoolémie au volant", "+Interdiction de vente aux mineurs", "Baclofène en population", "Dosage annuel des GGT")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("alc-b3-cim1", "076-03", "sante-publique", "Dépendance CIM-11 : dimensions", "multiple", 2,
    "Dépendance à l’alcool (CIM-11) : dimensions ?",
    ["Perte de contrôle", "Priorité donnée à l’alcool", "Tolérance ou sevrage"],
    ["Alcool", "Classification"],
    "Dimensions",
    "Dépendance CIM-11 : au moins 2 des 3 dimensions (perte de contrôle, priorité croissante donnée à l’alcool, adaptations physiologiques : tolérance, sevrage) pendant 12 mois, ou 3 mois si usage continu. Trouble de l’usage DSM-5 : au moins 2 critères sur 11 en 12 mois, avec niveaux de sévérité.",
    CIM, saisie=multiple("+Perte de contrôle", "+Priorité donnée à l’alcool", "+Tolérance ou sevrage", "Consommation hebdomadaire > 10 verres", "Antécédent familial")))
C(Carte("alc-b3-rep1", "076-04", "seuils", "Repères de consommation : jours sans alcool", "truefalse", 1,
    "Alcool, repères de moindre risque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alcool", "Santé"],
    "Repères",
    "Repères (Santé publique France) : maximum 10 verres standard par semaine, pas plus de 2 verres par jour, et des jours sans consommation dans la semaine ; zéro alcool pendant la grossesse.",
    HAS, saisie=vrai_faux("V Des jours sans alcool | Consommation quotidienne conseillée", "V 2 verres par jour au plus | 4 verres par jour au plus", "V Zéro alcool en grossesse | Un verre par jour toléré en grossesse")))
C(Carte("alc-b3-nocif1", "076-05", "sante-publique", "Usage nocif : durée", "unique", 2,
    "Usage nocif d’alcool (CIM-11) : durée habituelle requise ?",
    ["12 mois"],
    ["Alcool", "Dommages"],
    "Durée",
    "Usage nocif (CIM-11) : mode de consommation ayant causé des dommages à la santé physique ou mentale (ou à autrui), sans dépendance, pendant au moins 12 mois, ou 1 mois si usage quotidien ou continu. Dépendance : 2 des 3 dimensions.",
    CIM, saisie=unique("+12 mois", "1 semaine", "3 mois", "5 ans")))
C(Carte("alc-b3-audit1", "076-06", "scores", "AUDIT-C : questions", "multiple", 2,
    "AUDIT-C : thèmes des trois questions ?",
    ["Fréquence de consommation", "Verres un jour typique", "Fréquence de 6 verres ou plus"],
    ["Questionnaire", "Repérage"],
    "Questions",
    "Verre standard : 10 g d’alcool pur, quelle que soit la boisson servie au bar. AUDIT-C : fréquence de consommation, nombre de verres un jour typique (quantité habituelle), fréquence des consommations de 6 verres ou plus en une occasion ; repère le mésusage et conduit à une intervention brève.",
    HAS, saisie=multiple("+Fréquence de consommation", "+Verres un jour typique", "+Fréquence de 6 verres ou plus", "Âge de la première ivresse", "Consommation des parents")))
C(Carte("alc-b3-sev1", "076-07", "medicaments", "Sevrage alcoolique : prévention", "unique", 2,
    "Prévention du sevrage alcoolique : adaptation des benzodiazépines ?",
    ["Score de Cushman"],
    ["Sevrage", "Tremblements"],
    "Adaptation",
    "Sevrage alcoolique : tremblements, sueurs, tachycardie, anxiété, puis crise convulsive ou delirium tremens (urgence vitale, confusion, hallucinations, fièvre). Les benzodiazépines (demi-vie longue, oxazépam si insuffisance hépatique) préviennent le syndrome de sevrage, à doses adaptées au score de Cushman ; vitamine B1, hydratation.",
    SFA, saisie=unique("+Score de Cushman", "Score de Glasgow", "Score AUDIT", "Score de Fagerström")))
C(Carte("alc-b3-csapa1", "076-10", "sante-publique", "CSAPA et CAARUD", "match", 2,
    "Associer chaque structure d’addictologie à sa mission.",
    ["Appariement"],
    ["Addiction", "Structures"],
    "Missions",
    "Les CSAPA (centres de soins, d’accompagnement et de prévention en addictologie) assurent gratuitement une prise en charge médico-psycho-sociale. Les CAARUD accueillent les usagers actifs pour la réduction des risques. Les CJC accueillent les jeunes consommateurs. Complications sociales : emploi, famille, violences, problèmes judiciaires, accès aux droits.",
    HAS, saisie=appariement(("CSAPA", "Soins médico-psycho-sociaux gratuits"), ("CAARUD", "Réduction des risques chez l’usager actif"), ("CJC", "Accueil des jeunes consommateurs"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("alc-c3-nlep1", "076-17", "medicaments", "Sevrage alcoolique : neuroleptiques", "unique", 2,
    "Sevrage alcoolique avec agitation : pourquoi éviter les neuroleptiques ?",
    ["Abaissent le seuil épileptogène"],
    ["Alcool", "Sevrage"],
    "Neuroleptiques",
    "Sevrage encadré : benzodiazépines à demi-vie longue (oxazépam si insuffisance hépatique) qui préviennent convulsions et delirium tremens, sur une durée courte (7-10 jours) ; hydratation, thiamine (prévention du Gayet-Wernicke). Les neuroleptiques abaissent le seuil épileptogène.",
    SFA, saisie=unique("+Abaissent le seuil épileptogène", "Aggravent l’hypoglycémie", "Majorent la cytolyse", "Provoquent une hyperthermie maligne au sevrage")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("alc-d3-dt1", "076-18", "prises-en-charge", "Delirium tremens : traitement", "multiple", 2,
    "Delirium tremens : prise en charge ?",
    ["Benzodiazépines", "Vitamine B1", "Réhydratation"],
    ["Sevrage", "Alcool"],
    "Prise en charge",
    "Delirium tremens : urgence vitale en réanimation ou soins intensifs : benzodiazépines à forte dose, réhydratation (déshydratation), correction ionique (hypokaliémie, hypomagnésémie, hypophosphatémie), vitamine B1 avant tout soluté glucosé, surveillance rapprochée.",
    SFA, saisie=multiple("+Benzodiazépines", "+Vitamine B1", "+Réhydratation", "Neuroleptique sédatif en première intention", "Restriction hydrique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("alc-e3-med1", "076-20", "medicaments", "Alcool : médicaments", "match", 2,
    "Médicament et objectif dans la dépendance à l’alcool : appariez.",
    ["Appariement"],
    ["Alcool", "Médicament"],
    "Objectifs",
    "Médicaments de la dépendance à l’alcool : maintien de l’abstinence : acamprosate, naltrexone, disulfirame (seconde intention, effet antabuse) ; réduction de la consommation : nalméfène, baclofène ; sevrage : benzodiazépines (diazépam) et vitamine B1.",
    SFA, saisie=appariement(("Nalméfène", "Réduction de la consommation"), ("Acamprosate", "Maintien de l’abstinence"), ("Disulfirame", "Effet antabuse"), ("Diazépam", "Sevrage"))))
C(Carte("alc-e3-str1", "076-19", "prises-en-charge", "Addictologie : structures", "match", 2,
    "Ressource en addictologie et rôle : appariez.",
    ["Appariement"],
    ["Alcool", "Addiction"],
    "Structures",
    "Structures en addictologie : CSAPA (soins ambulatoires, gratuits, anonymat possible), ELSA (équipe de liaison hospitalière), CJC (consultations jeunes consommateurs), SSR addictologiques (post-cure), groupes d’entraide (Alcooliques anonymes, Vie libre, Croix bleue) ; Alcool Info Service.",
    SFA, saisie=appariement(("CSAPA", "Soins ambulatoires"), ("SSR addictologique", "Post-cure"), ("Alcooliques anonymes", "Groupe d’entraide"), ("Alcool Info Service", "Ligne téléphonique"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("alc-f3-rep1", "076-04", "sante-publique", "Alcool : jours sans consommation", "unique", 1,
    "Repères à moindre risque : jours sans alcool par semaine ?",
    ["Plusieurs jours"],
    ["Boisson", "Prévention"],
    "Repère",
    "Repères de consommation d’alcool à moindre risque (Santé publique France 2017) : maximum 10 verres standard par semaine, maximum 2 verres par jour, avoir des jours dans la semaine sans consommation ; verre standard = 10 g d’alcool pur ; zéro alcool pendant la grossesse, avant la conduite, chez le mineur.",
    BEH, saisie=unique("+Plusieurs jours", "Zéro jour", "Un jour par mois", "Seulement le dimanche")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("alc-g3-iaa1", "076-08", "seuils", "Intoxication alcoolique : élimination", "unique", 3,
    "Vitesse moyenne d’élimination de l’alcool ?",
    ["0,10 à 0,15 g/L par heure"],
    ["Alcool", "Ivresse"],
    "Élimination",
    "Intoxication alcoolique aiguë : alcoolémie décroissant d’environ 0,10 à 0,15 g/L par heure ; coma éthylique au-delà de 3 g/L environ (variable selon la tolérance) ; discordance entre alcoolémie et profondeur du coma : chercher une autre cause (hypoglycémie, traumatisme, co-intoxication).",
    SFA, saisie=unique("+0,10 à 0,15 g/L par heure", "0,50 g/L par heure", "1 g/L par heure", "0,01 g/L par heure seulement, très lente")))
C(Carte("alc-g3-prev1", "076-13", "sante-publique", "Alcool : repères de consommation", "multiple", 2,
    "Repères de consommation d’alcool à moindre risque en France ?",
    ["Pas plus de 2 verres par jour", "Des jours sans alcool", "Zéro alcool pendant la grossesse"],
    ["Alcool", "Prévention"],
    "Repères",
    "Repères de consommation à moindre risque (SPF 2017) : maximum 10 verres standard par semaine, maximum 2 verres par jour, des jours sans consommation dans la semaine ; zéro alcool pendant la grossesse ; verre standard = 10 g d’alcool pur.",
    SFA, saisie=multiple("+Pas plus de 2 verres par jour", "+Des jours sans alcool", "+Zéro alcool pendant la grossesse", "4 verres par jour chez l’homme", "10 verres par semaine sans jour d’abstinence")))
C(Carte("alc-g3-gw1", "076-07", "complications", "Sevrage alcoolique : encéphalopathie de Gayet-Wernicke", "multiple", 2,
    "Encéphalopathie de Gayet-Wernicke : signes ?",
    ["Confusion", "Ataxie", "Troubles oculomoteurs"],
    ["Alcool", "Carence"],
    "Signes",
    "Encéphalopathie de Gayet-Wernicke (carence en thiamine, B1) : confusion, syndrome cérébelleux (ataxie), troubles oculomoteurs (nystagmus, paralysie oculomotrice) ; urgence : thiamine IV avant tout apport glucosé ; évolution possible vers le syndrome de Korsakoff (amnésie antérograde, fabulations).",
    HAS, saisie=multiple("+Confusion", "+Ataxie", "+Troubles oculomoteurs", "Hémiplégie brutale", "Hyperthermie maligne")))
C(Carte("alc-g3-soc1", "076-10", "seuils", "Alcool : conduite automobile", "unique", 2,
    "Seuil légal d’alcoolémie pour un conducteur titulaire du permis probatoire ?",
    ["0,2 g/L"],
    ["Alcool", "Route"],
    "Seuil",
    "Alcool et conduite (France) : seuil légal 0,5 g/L de sang (0,25 mg/L d’air expiré) ; 0,2 g/L pour les permis probatoires et les conducteurs de transport en commun ; ≥ 0,8 g/L : délit ; alcool impliqué dans ≈ 30 % des accidents mortels.",
    CIM, saisie=unique("+0,2 g/L", "0,5 g/L", "0,8 g/L", "1,0 g/L")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("alc-h3-audit1", "076-06", "scores", "AUDIT-C : items", "multiple", 2,
    "AUDIT-C : éléments interrogés ?",
    ["Fréquence de consommation", "Quantité habituelle", "6 verres ou plus en une occasion"],
    ["Alcool", "Dépistage"],
    "AUDIT-C",
    "Repérage du mésusage : verre standard = 10 g d’alcool pur quelle que soit la boisson servie au bar (25 cL de bière, 10 cL de vin) ; AUDIT-C (3 questions) : fréquence de consommation, quantité habituelle par occasion, fréquence des consommations de 6 verres ou plus en une occasion ; il repère le mésusage et conduit à une intervention brève.",
    SFA, saisie=multiple("+Fréquence de consommation", "+Quantité habituelle", "+6 verres ou plus en une occasion", "Âge de la première ivresse", "Couleur des boissons")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("alc-i3-sev1", "076-17", "medicaments", "Sevrage d’alcool encadré", "truefalse", 2,
    "Sevrage d’alcool encadré : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alcool", "Sevrage"],
    "Sevrage",
    "Sevrage encadré : benzodiazépines (diazépam) qui préviennent convulsions et delirium tremens, à posologie décroissante guidée par le score de Cushman, prescrites sur une durée courte (7 à 10 jours) ; hydratation ; vitamine B1 en prévention du Gayet-Wernicke.",
    SFA, saisie=vrai_faux("V Benzodiazépines sur une durée courte | Benzodiazépines au long cours", "V Vitamine B1 contre le Gayet-Wernicke | Vitamine C contre le Gayet-Wernicke", "F Posologie fixe sans évaluation | Posologie guidée par le score de Cushman")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("alc-j3-dt1", "076-18", "prises-en-charge", "Delirium tremens : prise en charge", "multiple", 2,
    "Confusion fébrile 3 jours après l’arrêt de l’alcool : mesures ?",
    ["Benzodiazépine à forte dose", "Correction ionique", "Vitamine B1"],
    ["Alcool", "Sevrage"],
    "Delirium",
    "Le delirium tremens associe confusion, agitation, hallucinations, tachycardie, fièvre, sueurs et déshydratation : urgence vitale en réanimation ou soins continus, benzodiazépine à forte dose, réhydratation, correction ionique, vitamine B1, surveillance rapprochée.",
    SFA, saisie=multiple("+Benzodiazépine à forte dose", "+Correction ionique", "+Vitamine B1", "Halopéridol en première intention", "Perfusion de glucosé seul")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("alc-l3-sev1", "076-07", "complications", "Sevrage alcoolique", "truefalse", 2,
    "Sevrage alcoolique et accidents : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alcool", "Sevrage"],
    "Sevrage",
    "Syndrome de sevrage : tremblements, sueurs, insomnie apparaissant dans les heures suivant l’arrêt ; accidents : crise convulsive (dans les 48 premières heures), delirium tremens qui impose une surveillance en soins intensifs ; prévention : benzodiazépine à demi-vie longue (diazépam) ; thiamine IV avant tout apport glucosé pour prévenir l’encéphalopathie de Gayet-Wernicke, évolution possible vers le syndrome de Korsakoff.",
    SFA, saisie=vrai_faux("V Thiamine avant tout apport glucosé | Thiamine après l’apport glucosé", "V Benzodiazépine à demi-vie longue | Benzodiazépine à demi-vie ultracourte", "F Delirium tremens géré en ambulatoire | Delirium tremens en soins intensifs")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("alc-m3-rep1", "076-04", "seuils", "Alcool : repères", "single", 2,
    "Repère de consommation à faible risque : nombre maximal de verres standard par semaine ?",
    ["10"],
    ["Alcool", "Repère"],
    "Repères",
    "Repères de consommation à faible risque (Santé publique France 2017) : maximum 10 verres standard par semaine, maximum 2 verres par jour, et des jours dans la semaine sans consommation ; pas d’alcool pendant la grossesse ni avant la conduite ; un verre standard = 10 g d’alcool pur.",
    HAS, saisie=unique("+10", "14", "21", "7")))
C(Carte("alc-m3-soc1", "076-10", "sante-publique", "Alcool : conséquences sociales", "match", 2,
    "Associer chaque repère alcool et société à sa valeur",
    ["Appariement"],
    ["Alcool", "Route"],
    "Social",
    "Seuil légal d’alcoolémie au volant : 0,5 g/L de sang (0,25 mg/L d’air expiré) ; 0,2 g/L pour les permis probatoires et les conducteurs de transport en commun ; alcool impliqué dans ≈ 30 % des accidents mortels de la route ; complications sociales : précarité, perte d’emploi, violences, problèmes judiciaires ; CSAPA : centres de soins, d’accompagnement et de prévention en addictologie, qui assurent gratuitement une prise en charge médico-psycho-sociale.",
    HAS, saisie=appariement(("Seuil légal général", "0,5 g/L de sang"), ("Air expiré", "0,25 mg/L"), ("Permis probatoire", "0,2 g/L"), ("Accidents mortels", "≈ 30 %"))))
C(Carte("alc-m3-cim1", "076-03", "maladies", "Dépendance CIM-11 vs trouble de l’usage DSM-5", "truefalse", 2,
    "Dépendance (CIM-11) et trouble de l’usage (DSM-5) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alcool", "Classification"],
    "Classifications",
    "CIM-11 : approche catégorielle distinguant usage nocif et dépendance, la dépendance si au moins 2 des 3 caractéristiques (altération du contrôle, priorité croissante donnée à l’alcool, adaptations physiologiques : tolérance, sevrage) sur 12 mois (ou 3 mois si usage continu) ; DSM-5 : approche dimensionnelle, trouble de l’usage de l’alcool si au moins 2 critères sur 11 pendant 12 mois : léger 2-3, modéré 4-5, sévère ≥ 6.",
    CIM, saisie=vrai_faux("V DSM-5 : sévère à partir de 6 critères | DSM-5 : sévère à partir de 2 critères", "V CIM-11 : 2 des 3 caractéristiques | CIM-11 : 6 des 11 critères", "F DSM-5 : approche catégorielle | DSM-5 : approche dimensionnelle")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("alc-n3-dt1", "076-18", "prises-en-charge", "Delirium tremens : prise en charge", "multiple", 2,
    "Delirium tremens : mesures de prise en charge ?",
    ["Benzodiazépines à fortes doses", "Vitamine B1 avant le glucose", "Réhydratation", "Surveillance continue"],
    ["Alcool", "Confusion"],
    "Prise en charge",
    "Le delirium tremens associe confusion, agitation, hallucinations, tremblements, fièvre, sueurs, déshydratation : urgence vitale en réanimation ou en unité de surveillance rapprochée ; benzodiazépines à fortes doses, réhydratation, vitamine B1 parentérale avant le glucose, correction des troubles ioniques, recherche de complications (infection, traumatisme).",
    SFA, saisie=multiple("+Benzodiazépines à fortes doses", "+Vitamine B1 avant le glucose", "+Réhydratation", "+Surveillance continue", "Contention prolongée sans sédation", "Perfusion de glucosé avant toute vitamine B1")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("alc-o3-rep1", "076-04", "sante-publique", "Alcool : repères à faible risque", "truefalse", 2,
    "Alcool : chiffres des repères à faible risque (verres, jours sans alcool), vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alcool", "Prévention"],
    "Repères",
    "Repères Santé publique France 2017 : pas plus de 10 verres standard par semaine, pas plus de 2 verres par jour, et des jours sans consommation dans la semaine ; pas d’alcool pendant la grossesse ni avant la conduite ; un verre standard contient 10 g d’alcool pur.",
    SFA, saisie=vrai_faux("V Maximum 10 verres par semaine | Maximum 21 verres par semaine", "V Maximum 2 verres par jour | Maximum 4 verres par jour", "F Un verre standard contient 20 g d’alcool | Un verre standard contient 10 g d’alcool")))
C(Carte("alc-o3-sev1", "076-07", "complications", "Sevrage alcoolique : accidents", "match", 2,
    "Associer chaque accident du sevrage alcoolique à sa prévention ou son signe",
    ["Appariement"],
    ["Alcool", "Sevrage"],
    "Accidents",
    "Le syndrome de sevrage (tremblements, sueurs, tachycardie, anxiété, insomnie) apparaît dans les heures suivant l’arrêt ; les benzodiazépines à doses adaptées au score de Cushman préviennent le syndrome de sevrage ; le sevrage expose aussi au risque de crise convulsive puis au delirium tremens ; thiamine IV avant tout apport glucosé pour prévenir l’encéphalopathie de Gayet-Wernicke (confusion, ataxie, oculomotricité), avec évolution possible vers le syndrome de Korsakoff.",
    HAS, saisie=appariement(("Gayet-Wernicke", "Thiamine avant le glucose"), ("Syndrome de sevrage", "Benzodiazépines selon Cushman"), ("Amnésie antérograde avec fabulations", "Korsakoff"), ("Confusion, hallucinations, fièvre", "Delirium tremens"))))
C(Carte("alc-o3-soc1", "076-10", "sante-publique", "Alcool : complications sociales", "multiple", 2,
    "Mésusage d’alcool : complications sociales ?",
    ["Perte d’emploi", "Violences conjugales", "Conduite en état d’ivresse", "Précarité"],
    ["Alcool", "Société"],
    "Social",
    "Complications sociales du mésusage d’alcool : difficultés professionnelles (absentéisme, perte d’emploi), problèmes familiaux (violences, séparation), problèmes judiciaires (conduite sous l’emprise : seuil légal d’alcoolémie au volant 0,5 g/L, 0,2 g/L pour les jeunes conducteurs et les conducteurs de transport en commun), précarité et isolement ; les CSAPA assurent gratuitement une prise en charge médico-psycho-sociale ; les CJC accueillent les jeunes consommateurs ; accès aux droits.",
    HAS, saisie=multiple("+Perte d’emploi", "+Violences conjugales", "+Conduite en état d’ivresse", "+Précarité", "Amélioration des liens sociaux", "Meilleure insertion professionnelle")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("alc-q3-src1", "076-04", "sante-publique", "Repères alcool : origine et conduite", "truefalse", 2,
    "Repères de consommation d’alcool : origine, conduite automobile et grossesse, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Boisson", "Prévention"],
    "Repères",
    "Repères Santé publique France/INCa 2017 pour une consommation à moindre risque : maximum 10 verres standard par semaine, pas plus de 2 verres par jour, des jours dans la semaine sans consommation ; pas d’alcool avant la conduite ni pendant la grossesse (zéro alcool).",
    BEH, saisie=vrai_faux("V Repères Santé publique France 2017 | Repères fixés par l’OMS en 1990", "V Pas d’alcool avant de conduire | Deux verres sans risque avant de conduire", "F Repères valables pendant la grossesse | Zéro alcool pendant la grossesse")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("alc-r3-vst1", "076-04", "seuils", "Verre standard", "unique", 2,
    "Verre standard d’alcool en France : quantité d’alcool pur ?",
    ["10 g"],
    ["Alcool", "Repères"],
    "Unité",
    "Repères de consommation d’alcool à moindre risque (Santé publique France, 2017) : pas plus de 10 verres standard par semaine, pas plus de 2 verres par jour, et des jours sans consommation dans la semaine ; un verre standard contient 10 g d’alcool pur ; pas d’alcool pendant la grossesse.",
    HAS, saisie=unique("+10 g", "20 g", "5 g", "30 g")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("alc-t3-dur1", "076-05", "seuils", "Usage nocif : forme continue", "unique", 2,
    "Usage nocif d’alcool (CIM-11), consommation continue : durée requise ?",
    ["Au moins 1 mois"],
    ["Alcool", "Durée"],
    "Durée",
    "CIM-11 : usage nocif, mode de consommation ayant causé des dommages à la santé physique ou mentale ou à autrui (accidents, violences), sur au moins 12 mois si épisodique, ou 1 mois si continu ; dépendance : au moins 2 des 3 dimensions (contrôle altéré, priorité croissante, adaptations physiologiques).",
    CIM, saisie=unique("+Au moins 1 mois", "Au moins 5 ans", "Une seule journée", "Au moins 10 ans")))
C(Carte("alc-t3-ib1", "076-06", "prises-en-charge", "AUDIT-C positif : suite", "unique", 2,
    "Mésusage d’alcool repéré par l’AUDIT-C : suite immédiate ?",
    ["Intervention brève"],
    ["Alcool", "Repérage"],
    "Suite",
    "Repérage du mésusage : consommation déclarée en verres standards (10 g d’alcool : 25 cL de bière à 5 %, 10 cL de vin, 3 cL d’alcool fort) ; l’AUDIT-C repère le mésusage et conduit à une intervention brève en soins primaires.",
    HAS, saisie=unique("+Intervention brève", "Sevrage hospitalier", "Disulfirame", "Aucune")))
C(Carte("alc-t3-tc1", "076-10", "seuils", "Conducteur de transport en commun", "unique", 2,
    "Conducteur de transport en commun : seuil légal d’alcoolémie ?",
    ["0,2 g/L"],
    ["Alcool", "Route"],
    "Seuil",
    "Complications sociales du mésusage d’alcool : accidents de la route, problèmes professionnels et judiciaires, violences, précarité ; seuil légal d’alcoolémie 0,5 g/L, abaissé à 0,2 g/L pour les permis probatoires et les conducteurs de transport en commun ; structures de prévention en addictologie (CSAPA) et accès aux droits.",
    HAS, saisie=unique("+0,2 g/L", "0,5 g/L", "0,8 g/L", "1 g/L")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("alc-ov4-sev1", "076-07", "signes", "Sevrage alcoolique : signes précoces", "unique", 4,
    "{8-15} verres par jour, {8-24} heures sans boire : tremblements, sueurs, tachycardie. Diagnostic ?",
    ["Syndrome de sevrage alcoolique"],
    ["Délai", "Neurovégétatif"],
    "Signes neurovégétatifs",
    "Le syndrome de sevrage débute 6 à 24 h après la dernière prise : tremblements, sueurs, tachycardie, hypertension, anxiété, insomnie, nausées. Complications : convulsions (12 à 48 h), delirium tremens (48 à 72 h, avec confusion et fièvre). Traitement : benzodiazépine à demi-vie longue (oxazépam si insuffisance hépatique), vitamine B1, hydratation, surveillance par le score de Cushman.",
    SFA, saisie=unique("+Syndrome de sevrage alcoolique", "Delirium tremens", "Thyrotoxicose", "Intoxication alcoolique aiguë")))
C(Carte("alc-ov4-conv1", "076-07", "complications", "Crise convulsive de sevrage", "unique", 5,
    "Convulsion {12-48} h après l’arrêt de l’alcool, glycémie normale : diagnostic ?",
    ["Crise de sevrage alcoolique"],
    ["Délai", "Benzodiazépine"],
    "Délai après l’arrêt",
    "Crise convulsive généralisée 6 à 48 h après l’arrêt ou la baisse de la consommation : accident de sevrage, souvent unique, pouvant annoncer un delirium tremens. Éliminer une hypoglycémie, un traumatisme crânien (scanner si crise focale, déficit ou chute) et un trouble ionique. Traitement : benzodiazépine, sans antiépileptique au long cours.",
    SFA, saisie=unique("+Crise de sevrage alcoolique", "Hypoglycémie", "Épilepsie généralisée idiopathique", "Intoxication alcoolique aiguë")))
C(Carte("alc-ov4-b1", "076-17", "medicaments", "Thiamine avant le glucose", "unique", 4,
    "Alcoolodépendance, dénutrition, sevrage hospitalier : supplément à donner avant le glucose ?",
    ["Vitamine B1"],
    ["Gayet-Wernicke", "Thiamine"],
    "Avant le glucose",
    "Chez l’alcoolodépendant dénutri, la vitamine B1 (thiamine) est donnée avant tout apport glucosé : le glucose consomme la thiamine et peut déclencher une encéphalopathie de Gayet-Wernicke (confusion, ataxie, troubles oculomoteurs). Voie parentérale à forte dose si Gayet-Wernicke suspectée.",
    SFA, saisie=unique("+Vitamine B1", "Vitamine B12 et folates", "Sulfate de magnésium IV", "Vitamine K")))
C(Carte("alc-ov4-kors1", "076-12", "complications", "Syndrome de Korsakoff", "unique", 7,
    "Ancien gros buveur, oublie à mesure et invente des souvenirs : diagnostic ?",
    ["Syndrome de Korsakoff"],
    ["Mémoire", "Thiamine"],
    "Fabulations",
    "Syndrome de Korsakoff : amnésie antérograde massive (oubli à mesure), fabulations, fausses reconnaissances, anosognosie, par carence en thiamine, souvent après une encéphalopathie de Gayet-Wernicke non ou mal traitée ; séquelle peu réversible, d’où la vitamine B1 préventive chez tout alcoolodépendant à risque.",
    SFA, saisie=unique("+Syndrome de Korsakoff", "Maladie d’Alzheimer", "Encéphalopathie de Gayet-Wernicke", "Démence frontotemporale")))
C(Carte("alc-ov4-coma1", "076-08", "prises-en-charge", "Ivresse : premier examen", "unique", 6,
    "Ivresse avec somnolence aux urgences : premier examen au lit ?",
    ["Glycémie capillaire"],
    ["Sucre", "Au lit"],
    "Premier geste",
    "Devant toute ivresse ou coma supposé éthylique : glycémie capillaire immédiate (hypoglycémie fréquente, surtout chez le dénutri), recherche d’un traumatisme crânien, d’une hypothermie et d’une co-intoxication. L’alcoolémie confirme l’intoxication mais un coma disproportionné à l’alcoolémie impose de chercher une autre cause.",
    SFA, saisie=unique("+Glycémie capillaire", "Alcoolémie", "Scanner cérébral", "Gaz du sang artériel")))
C(Carte("alc-ov4-mot1", "076-16", "prises-en-charge", "Entretien motivationnel : ambivalence", "unique", 7,
    "« Je bois trop, je sais, mais ça me détend » : attitude ?",
    ["Reformuler son ambivalence"],
    ["Empathie", "Changement"],
    "Sans confrontation",
    "Entretien motivationnel : faire exprimer et reformuler l’ambivalence (avantages et inconvénients de boire), sans confrontation ni injonction, en valorisant les arguments du patient en faveur du changement ; l’objectif (réduction ou abstinence) est choisi avec lui.",
    HAS, saisie=unique("+Reformuler son ambivalence", "Lister les risques de l’alcool", "Fixer l’abstinence comme objectif", "Proposer un sevrage hospitalier")))
C(Carte("alc-ov4-dep1", "076-05", "maladies", "Dépendance à l’alcool (CIM-11)", "unique", 6,
    "Boit dès le réveil, échecs répétés pour réduire : diagnostic CIM-11 ?",
    ["Dépendance à l’alcool"],
    ["Perte de contrôle", "Sevrage"],
    "Deux dimensions sur trois",
    "Dépendance (CIM-11) : au moins 2 des 3 dimensions, sur 12 mois (ou 3 mois si usage continu) : perte de contrôle (échecs pour réduire), priorité croissante donnée à l’alcool, signes physiologiques (tolérance, sevrage, boire pour le soulager, par exemple dès le réveil). L’usage nocif associe des dommages sans dépendance.",
    CIM, saisie=unique("+Dépendance à l’alcool", "Usage nocif", "Usage à risque", "Intoxication alcoolique aiguë")))

# --- questions nouvelles v69 ---
C(Carte("v69-076-01", "076-09", "prises-en-charge", "Dépression et alcool", "unique", 5,
    "Dépression chez un buveur : combien de temps après le sevrage la réévaluer ?",
    ["2 à 4 semaines"],
    ["Abstinence", "Symptômes souvent induits"],
    "Avant l’antidépresseur",
    "Beaucoup de symptômes dépressifs sont induits par l’alcool et cèdent après 2 à 4 semaines d’abstinence : on réévalue à ce moment avant un antidépresseur, sauf gravité ou risque suicidaire.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+2 à 4 semaines", "24 heures", "6 mois", "1 an")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-076-01", "076-02", "signes", "Alcool", "unique", 4,
    "Boire au moins 6 verres en une seule occasion : quel terme ?",
    ["Alcoolisation ponctuelle importante"],
    ["Binge drinking", "Jeunes adultes"],
    "Sémiologie",
    "L’API (6 verres ou plus en une occasion) expose aux accidents, violences et comas éthyliques.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+Alcoolisation ponctuelle importante", "Usage nocif chronique", "Usage simple", "Tolérance")))
C(Carte("v70-076-02", "076-09", "complications", "Alcool", "unique", 5,
    "Alcoolodépendance et insomnie : quel traitement éviter en ville ?",
    ["Benzodiazépines au long cours"],
    ["Dépendance croisée", "Dépression respiratoire"],
    "Complication",
    "Les benzodiazépines se limitent au sevrage : ensuite, risque de double dépendance.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Benzodiazépines au long cours", "Règles d’hygiène du sommeil", "Thérapie cognitive", "Mélatonine")))
C(Carte("v70-076-03", "076-09", "complications", "Alcool", "unique", 5,
    "Trouble anxieux souvent masqué par une consommation d’alcool ?",
    ["Phobie sociale"],
    ["Boire avant de voir du monde", "Automédication"],
    "Complication",
    "L’alcool sert souvent à atténuer l’anxiété sociale ; traiter le trouble anxieux réduit les rechutes.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Phobie sociale", "Phobie des animaux", "TOC de lavage", "Claustrophobie")))
C(Carte("v70-076-04", "076-09", "complications", "Alcool", "unique", 5,
    "Polyconsommation : que faire de l’arrêt du tabac lors d’un sevrage d’alcool ?",
    ["Le proposer aussi"],
    ["Pas de rechute accrue", "Bénéfice majeur"],
    "Complication",
    "Arrêter le tabac n’augmente pas la rechute alcoolique ; les alcoolodépendants meurent beaucoup du tabac.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Le proposer aussi", "L’interdire", "Le reporter de cinq ans", "Remplacer par du cannabis")))
C(Carte("v70-076-05", "076-11", "biologie", "Alcool", "unique", 5,
    "VGM : combien de temps avant normalisation après arrêt de l’alcool ?",
    ["3 mois"],
    ["Durée de vie des hématies", "Macrocytose"],
    "Délai",
    "Le VGM se normalise en environ 3 mois, durée de vie d’un globule rouge ; la GGT en quelques semaines.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+3 mois", "24 heures", "2 semaines", "2 ans")))
C(Carte("v70-076-06", "076-11", "biologie", "Alcool", "unique", 5,
    "Rapport des transaminases évocateur d’une hépatite alcoolique ?",
    ["ASAT/ALAT > 2"],
    ["Transaminases < 10 N", "GGT élevées"],
    "Biologie",
    "Un rapport ASAT/ALAT > 2 oriente vers l’alcool ; l’inverse vers une hépatite virale ou une stéatose métabolique.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+ASAT/ALAT > 2", "ALAT/ASAT > 5", "ASAT = ALAT", "ALAT isolée")))
C(Carte("v70-076-07", "076-15", "medicaments", "Alcool", "unique", 5,
    "Baclofène dans l’alcool : quel effet indésirable limite les fortes doses ?",
    ["Sédation"],
    ["Confusion", "Convulsions à l’arrêt brutal"],
    "Pharmacologie",
    "Le baclofène a une AMM pour réduire la consommation (80 mg/j max) ; sédation, confusion et convulsions à l’arrêt.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Sédation", "Hypertension", "Insomnie rebelle", "Hypercalcémie")))
C(Carte("v70-076-08", "076-15", "medicaments", "Alcool", "unique", 5,
    "Naltrexone : quel médicament ne doit pas être pris en même temps ?",
    ["Opioïde"],
    ["Antagoniste mu", "Syndrome de sevrage"],
    "Traitement",
    "La naltrexone bloque les récepteurs opioïdes : pas d’antalgique opioïde ni de traitement substitutif.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Opioïde", "Paracétamol", "Vitamine B1", "Statine")))
C(Carte("v70-076-09", "076-16", "prises-en-charge", "Entretien motivationnel", "unique", 5,
    "Entretien motivationnel : qui en est l’auteur principal ?",
    ["William Miller"],
    ["Avec Stephen Rollnick", "Années 1980"],
    "Acteur",
    "Miller et Rollnick ont décrit cette approche centrée sur la personne pour explorer l’ambivalence.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+William Miller", "Aaron Beck", "Carl Jung", "Elisabeth Kübler-Ross")))
C(Carte("v70-076-10", "076-16", "signes", "Entretien motivationnel", "unique", 5,
    "« J’aimerais arrêter pour mes enfants » : comment nomme-t-on ce type de phrase ?",
    ["Discours-changement"],
    ["À renforcer", "Émane du patient"],
    "Sémiologie",
    "Le soignant fait émerger et reflète les arguments du patient en faveur du changement.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+Discours-changement", "Résistance", "Déni", "Persuasion")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-076-11", "076-02", "maladies", "Addictions", "unique", 4,
    "Addiction : quel terme désigne le désir irrépressible de consommer ?",
    ["Craving"],
    ["Critère du DSM-5", "Rechute"],
    "Diagnostic",
    "Craving : envie impérieuse, prédictive de rechute.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+Craving", "Binge drinking", "Tolérance", "Sevrage")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-076-12", "076-11", "biologie", "Marqueurs de l’alcool", "unique", 6,
    "Éthylglucuronide urinaire : jusqu’à quand détecte-t-il une prise d’alcool ?",
    ["≈ 3 jours"],
    ["Métabolite direct", "Contrôle d’abstinence"],
    "Biologie",
    "L’alcoolémie se négative en quelques heures ; l’éthylglucuronide persiste 2 à 5 jours.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+≈ 3 jours", "≈ 1 heure", "≈ 3 heures", "≈ 1 an")))
C(Carte("v70-076-13", "076-12", "complications", "Alcool et cerveau", "unique", 7,
    "Alcoolisme et dénutrition, nécrose du corps calleux : quelle maladie ?",
    ["Marchiafava-Bignami"],
    ["IRM", "Dysconnexion entre les hémisphères"],
    "Complication",
    "Démyélinisation rare du corps calleux, avec démence ou coma.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Marchiafava-Bignami", "Gayet-Wernicke", "Korsakoff", "Sclérose en plaques")))
C(Carte("v70-076-14", "076-15", "medicaments", "Baclofène", "unique", 6,
    "Baclofène dans l’alcoolodépendance : dose maximale autorisée par jour ?",
    ["80 mg"],
    ["Augmentation progressive", "Arrêt progressif"],
    "Quantité",
    "Au-delà, plus de sédation, de confusion et de dépression respiratoire ; adapter au rein.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+80 mg", "10 mg", "300 mg", "600 mg")))
C(Carte("v70-076-15", "076-16", "prises-en-charge", "Entretien motivationnel", "unique", 5,
    "Entretien motivationnel : que fait coter une réglette de 0 à 10 ?",
    ["Importance et confiance"],
    ["Changement de comportement", "Outil visuel"],
    "Prise en charge",
    "« Pourquoi 4 et pas 0 ? » fait exprimer au patient ses propres raisons de changer.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+Importance et confiance", "Douleur et anxiété", "Quantité d’alcool bue", "Sincérité du patient")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-076-16", "076-01", "sante-publique", "Alcool", "unique", 6,
    "Alcool en France : quel rang parmi les causes évitables de décès ?",
    ["Deuxième"],
    ["Après le tabac", "Cancers en tête"],
    "Santé publique",
    "Environ 41 000 décès par an.",
    ("BEH 2019 · Consommation d’alcool en France", "https://beh.santepubliquefrance.fr/beh/2019/5-6/index.html"), saisie=unique("+Deuxième", "Première", "Cinquième", "Sixième")))
C(Carte("v70-076-17", "076-01", "sante-publique", "Alcool", "unique", 7,
    "France : quelle part de la population n’a pas bu depuis un an ?",
    ["≈ 15 %"],
    ["18-75 ans", "En légère hausse"],
    "Santé publique",
    "Près de 10 % boivent tous les jours, surtout après 65 ans.",
    ("BEH 2019 · Consommation d’alcool en France", "https://beh.santepubliquefrance.fr/beh/2019/5-6/index.html"), saisie=unique("+≈ 15 %", "≈ 1 %", "≈ 50 %", "≈ 70 %")))
C(Carte("v70-076-18", "076-02", "maladies", "Mésusage de l’alcool", "unique", 6,
    "Quel mot regroupe usage à risque, usage nocif et dépendance ?",
    ["Mésusage"],
    ["Au-delà des repères", "Spectre continu"],
    "Diagnostic",
    "L’usage à faible risque et l’abstinence en sont exclus.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+Mésusage", "Usage simple", "Craving", "Ivresse")))
C(Carte("v70-076-19", "076-03", "maladies", "Trouble de l’usage de l’alcool", "unique", 7,
    "Trouble de l’usage (DSM-5) : combien de critères au total ?",
    ["11"],
    ["Sur 12 mois", "Trois niveaux de sévérité"],
    "Nombre",
    "Léger 2-3, modéré 4-5, sévère à partir de 6.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+11", "3", "6", "20")))
C(Carte("v70-076-20", "076-09", "complications", "Alcool et psychiatrie", "unique", 7,
    "Alcoolisme : par combien le risque de suicide est-il multiplié ?",
    ["≈ 10"],
    ["Impulsivité, isolement", "Dépression secondaire"],
    "Complication",
    "L’alcoolisation aiguë facilite aussi le passage à l’acte.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+≈ 10", "≈ 1,2", "≈ 100", "≈ 50")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-076-21", "076-06", "scores", "Mésusage d’alcool", "unique", 7,
    "AUDIT complet : à partir de quel score suspecter une dépendance probable ?",
    ["Score de 13 chez l’homme"],
    ["10 questions", "Sur 40 points"],
    "Évaluation",
    "La femme est concernée dès 12.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+Score de 13 chez l’homme", "Score de 3 chez l’homme", "Score de 30 chez l’homme", "Score de 5 chez l’homme")))
C(Carte("v70-076-22", "076-11", "biologie", "Alcool", "unique", 7,
    "Quel marqueur capillaire témoigne des mois de consommation d’alcool ?",
    ["Éthylglucuronide"],
    ["Cheveux", "Fenêtre de plusieurs mois"],
    "Biologie",
    "Utile en médecine légale et en greffe.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Éthylglucuronide", "Acétone", "CDT", "Cortisol")))
C(Carte("v70-076-23", "076-16", "prises-en-charge", "Entretien motivationnel", "unique", 7,
    "« Changer tout de suite ? » : quelle réaction amplifie la résistance du patient ?",
    ["Argumenter"],
    ["Réflexe correcteur", "Affrontement"],
    "Prise en charge",
    "Rouler avec la résistance plutôt que la contrer.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+Argumenter", "Écouter", "Résumer", "Questionner ouvertement")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-076-24", "076-06", "biologie", "Mésusage d’alcool", "unique", 7,
    "Alcool : quel marqueur a la meilleure spécificité ?",
    ["CDT"],
    ["Demi-vie 15 jours", "Au moins 7 jours de consommation"],
    "Biologie",
    "Transferrine désialylée ; le PEth est plus performant encore.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+CDT", "ALAT", "Bilirubine", "Ferritine")))
C(Carte("v70-076-25", "076-09", "signes", "Mésusage d’alcool", "unique", 7,
    "Patient alcoolodépendant sevré : quelles fonctions cognitives sont souvent altérées ?",
    ["Fonctions exécutives"],
    ["MoCA à distance", "Réversible en partie"],
    "Sémiologie",
    "Il gêne l’adhésion aux soins.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Fonctions exécutives", "Reconnaissance des visages", "Lecture à voix haute", "Perception des couleurs")))
C(Carte("v70-076-26", "076-12", "complications", "Mésusage d’alcool", "unique", 7,
    "Arythmie d’un lendemain de fête bien arrosé : laquelle ?",
    ["Fibrillation atriale"],
    ["« Holiday heart »", "Souvent régressive"],
    "Complication",
    "L’abstinence réduit les récidives.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Fibrillation atriale", "Flutter ventriculaire", "Bloc complet", "Tachycardie jonctionnelle")))
C(Carte("v70-076-27", "076-13", "seuils", "Mésusage d’alcool", "unique", 6,
    "Conduite : quel seuil légal d’alcoolémie en France ?",
    ["0,5 g/L"],
    ["0,25 mg/L d’air expiré", "Permis de plus de 3 ans"],
    "Repère",
    "Permis probatoire : 0,2 g/L.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+0,5 g/L", "0,8 g/L", "1,2 g/L", "0,3 g/L")))
C(Carte("v70-076-28", "076-15", "medicaments", "Mésusage d’alcool", "unique", 7,
    "Acamprosate : quelle fonction vérifier avant la prescription ?",
    ["Fonction rénale"],
    ["Élimination urinaire", "Créatinine > 120 µmol/L"],
    "Traitement",
    "Peu d’interactions, bonne tolérance hépatique.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Fonction rénale", "Fonction thyroïdienne", "Fraction d’éjection", "Fonction respiratoire")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-076-29", "076-02", "signes", "Addictions", "unique", 7,
    "Addictologie : que signifie « tolérance » ?",
    ["Doses croissantes nécessaires"],
    ["Effet atténué à dose égale", "Adaptation cérébrale"],
    "Sémiologie",
    "Sevrage : signes à l’arrêt.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+Doses croissantes nécessaires", "Manque à l’arrêt", "Acceptation sociale", "Envie irrépressible")))
C(Carte("v70-076-30", "076-03", "signes", "Addictions", "unique", 7,
    "Trouble de l’usage DSM-5 : sur quelle période compter les critères ?",
    ["12 mois"],
    ["Au moins deux critères", "Onze possibles"],
    "Durée",
    "Rémission précoce : 3 mois sans critère.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+12 mois", "1 mois", "3 mois", "2 semaines")))
C(Carte("v70-076-31", "076-05", "signes", "Trouble de l’usage d’alcool", "unique", 7,
    "CIM-11 : quel signe physiologique appartient à la dépendance ?",
    ["Tolérance"],
    ["Doses croissantes", "Ou sevrage"],
    "Sémiologie",
    "Un des trois critères.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+Tolérance", "Rougeur du visage", "Cleptomanie", "Bâillement")))
C(Carte("v70-076-32", "076-08", "complications", "Trouble de l’usage d’alcool", "unique", 7,
    "Coma éthylique : quelle infection respiratoire redouter au réveil ?",
    ["Pneumopathie d’inhalation"],
    ["Vomissements", "Lobe inférieur droit"],
    "Complication",
    "D’où la position latérale.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Pneumopathie d’inhalation", "Tuberculose", "Coqueluche", "Bronchiolite")))
C(Carte("v70-076-33", "076-13", "sante-publique", "Alcool", "unique", 7,
    "Loi Évin : sur quel média la publicité pour l’alcool est-elle interdite ?",
    ["Télévision"],
    ["Cinéma aussi", "Message sanitaire ailleurs"],
    "Cadre légal",
    "Loi de 1991.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Télévision", "Affichage", "Presse pour adultes", "Radio la nuit")))
C(Carte("v70-076-34", "076-19", "sante-publique", "Alcool", "unique", 7,
    "Alcooliques anonymes : quel principe fondateur ?",
    ["Abstinence et entraide"],
    ["Douze étapes", "Groupes de parole"],
    "Santé publique",
    "Gratuit, anonyme.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Abstinence et entraide", "Consommation contrôlée", "Traitement médicamenteux", "Consultation payante")))
C(Carte("v70-076-35", "076-19", "sante-publique", "Alcool", "unique", 7,
    "Entourage d’un buveur : quel groupe peut-il rejoindre ?",
    ["Al-Anon"],
    ["Proches et conjoints", "Partage d’expérience"],
    "Santé publique",
    "Alateen pour les adolescents.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Al-Anon", "CAARUD", "CJC", "Narcotiques anonymes")))
C(Carte("v71-076-01", "076-07", "seuils", "Delirium tremens", "unique", 6,
    "Sevrage alcoolique : combien de temps après le dernier verre survient le delirium tremens ?",
    ["48 à 72 heures"],
    ["Confusion et hallucinations", "Sueurs et tremblements"],
    "Délai",
    "Les premiers signes de sevrage apparaissent dès 6 à 24 heures ; le delirium tremens survient en général entre 48 et 72 heures.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+48 à 72 heures", "1 à 2 heures", "7 à 10 jours", "3 à 4 semaines")))
C(Carte("v71-076-02", "076-03", "scores", "Critères du DSM-5", "unique", 4,
    "À partir de combien de critères le DSM-5 retient-il un trouble de l’usage ?",
    ["2"],
    ["Sur douze mois", "Léger, modéré, sévère"],
    "Nombre",
    "Deux à trois : léger ; quatre à cinq : modéré ; six ou plus : sévère.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+2", "1", "5", "9")))
C(Carte("v71-076-03", "076-03", "scores", "Fenêtre d’observation", "unique", 4,
    "Sur quelle durée compte-t-on les critères d’addiction du DSM-5 ?",
    ["12 mois"],
    ["Critères simultanés", "Passé récent"],
    "Durée",
    "Après trois mois sans critère, hors craving, on parle de rémission précoce.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+12 mois", "1 semaine", "1 mois", "5 ans")))
C(Carte("v71-076-04", "076-03", "scores", "Grille complète", "unique", 3,
    "Combien de critères contient la grille du DSM-5 pour les substances ?",
    ["11"],
    ["Craving ajouté", "Abus et dépendance réunis"],
    "Total",
    "Le DSM-IV séparait abus et dépendance ; le DSM-5 les a fusionnés.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+11", "3", "7", "25")))
C(Carte("v71-076-05", "076-03", "scores", "Usage continu", "unique", 8,
    "Combien de temps d’usage quotidien suffit à la CIM-11 pour parler de dépendance ?",
    ["3 mois"],
    ["Sinon douze mois", "Deux dimensions sur trois"],
    "Durée",
    "Perte de contrôle, priorité donnée au produit et signes physiologiques.",
    ("OMS · CIM-11, troubles dus à l’usage d’alcool", "https://icd.who.int/browse/2024-01/mms/fr"), saisie=unique("+3 mois", "3 jours", "2 ans", "5 ans")))
C(Carte("v71-076-06", "076-06", "prises-en-charge", "Dix minutes d’entretien", "unique", 4,
    "Comment appelle-t-on l’entretien court proposé à un buveur à risque ?",
    ["Intervention brève"],
    ["Cinq à vingt minutes", "Sans jugement"],
    "Nom",
    "Elle réduit la consommation, avec un bon niveau de preuve.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+Intervention brève", "Thérapie cognitive", "Sevrage programmé", "Cure de postcure")))
C(Carte("v71-076-07", "076-06", "scores", "Trois questions", "unique", 3,
    "Quel test d’alcool se limite aux questions sur la fréquence et la quantité ?",
    ["AUDIT-C"],
    ["Trois questions", "Version courte"],
    "Test",
    "Positif à 3 chez la femme et 4 chez l’homme.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+AUDIT-C", "CAGE", "MAST", "CIWA")))
C(Carte("v71-076-08", "076-06", "biologie", "Alcool des semaines passées", "unique", 6,
    "Quel marqueur sanguin suit l’abstinence d’alcool avec le moins de faux positifs ?",
    ["CDT"],
    ["Transferrine", "Deux à quatre semaines"],
    "Marqueur",
    "Elle est utile au suivi, peu sensible en dépistage.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+CDT", "VGM", "Gamma-GT", "ASAT")))
C(Carte("v71-076-09", "076-14", "prises-en-charge", "Vite fait, bien fait", "unique", 3,
    "Combien de temps dure une intervention brève en alcoologie ?",
    ["5 à 20 minutes"],
    ["Consultation ordinaire", "Score, conseils, brochure"],
    "Durée",
    "Même cinq minutes réduisent la consommation à un an.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+5 à 20 minutes", "10 secondes", "2 heures", "1 journée")))
C(Carte("v71-076-10", "076-13", "sante-publique", "Un ou deux verres", "unique", 2,
    "Quelle alcoolémie ne pas atteindre au volant en France ?",
    ["0,5 g/L"],
    ["Deux verres environ", "0,2 en période probatoire"],
    "Seuil",
    "Le risque d’accident augmente dès le premier verre.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+0,5 g/L", "0,2 g/L", "0,8 g/L", "1 g/L")))
C(Carte("v71-076-11", "076-12", "complications", "Cœur du lundi", "unique", 3,
    "Excès d’alcool d’un soir, palpitations le lendemain : quel trouble du rythme ?",
    ["Fibrillation atriale"],
    ["« Holiday heart »", "Retour spontané fréquent"],
    "Arythmie",
    "L’abstinence réduit nettement les récidives.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Fibrillation atriale", "Tachycardie ventriculaire", "Bloc sino-auriculaire", "Flutter ventriculaire")))
C(Carte("v71-076-12", "076-11", "seuils", "La gamma-GT redescend", "unique", 3,
    "Combien de temps la GGT reste-t-elle haute chez l’abstinent ?",
    ["4 à 10 semaines"],
    ["Demi-vie longue", "Contrôle après sevrage"],
    "Durée",
    "Une GGT qui remonte fait évoquer une reprise.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+4 à 10 semaines", "2 à 3 jours", "6 à 12 mois", "24 à 48 heures au maximum")))
C(Carte("v71-076-13", "076-11", "seuils", "Le temps d’un globule rouge", "unique", 3,
    "Macrocytose alcoolique : en combien de temps disparaît-elle chez l’abstinent ?",
    ["3 mois"],
    ["Durée de vie des hématies", "Folates normaux"],
    "Durée",
    "Le renouvellement des globules rouges explique ce délai.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+3 mois", "3 jours", "1 semaine", "2 semaines au plus")))
C(Carte("v71-076-14", "076-11", "biologie", "Deux enzymes, un indice", "unique", 4,
    "Quel profil de transaminases oriente vers l’alcool plutôt que vers un virus ?",
    ["ASAT/ALAT > 2"],
    ["Cytolyse modérée", "GGT élevées"],
    "Profil",
    "Dans l’hépatite virale, l’ALAT domine.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+ASAT/ALAT > 2", "ALAT/ASAT > 2", "ASAT/ALAT < 0,5", "ASAT et ALAT à 50 fois la normale")))
C(Carte("v71-076-15", "076-11", "seuils", "Trahi par l’urine", "unique", 4,
    "EtG dans les urines : quelle fenêtre de détection ?",
    ["≈ 3 jours"],
    ["Métabolite direct", "Contrôle de l’abstinence"],
    "Fenêtre",
    "L’alcoolémie, elle, s’annule en quelques heures.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+≈ 3 jours", "≈ 3 semaines", "≈ 3 heures", "≈ 3 mois")))
C(Carte("v71-076-16", "076-11", "biologie", "Trois initiales", "unique", 4,
    "Quel métabolite direct de l’alcool se dose dans l’urine ou le cheveu ?",
    ["Éthylglucuronide"],
    ["Fenêtre longue", "Expertise médico-légale"],
    "Métabolite",
    "Un centimètre de cheveu reflète environ un mois.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Éthylglucuronide", "Acétaldéhyde", "Homocystéine", "Gamma-glutamyltransférase")))
C(Carte("v71-076-17", "076-07", "medicaments", "Avant la crise de sevrage", "unique", 1,
    "Quelle classe agit comme l’alcool sur les récepteurs GABA ?",
    ["Benzodiazépine"],
    ["Demi-vie longue le plus souvent", "Dose dégressive"],
    "Classe",
    "On hydrate et on donne de la thiamine en plus.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Benzodiazépine", "Neuroleptique", "Antidépresseur tricyclique", "Bêtabloquant")))
C(Carte("v71-076-18", "076-07", "medicaments", "Sans métabolite actif", "unique", 2,
    "Sevrage d’un cirrhotique décompensé : quelle molécule sans métabolite actif ?",
    ["Oxazépam"],
    ["Glucuronoconjugaison", "Demi-vie courte"],
    "Molécule",
    "Elle s’accumule moins quand le foie est défaillant.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Oxazépam", "Diazépam", "Clorazépate", "Prazépam")))
C(Carte("v71-076-19", "076-07", "prises-en-charge", "Il voit des araignées", "unique", 1,
    "Hallucinations, fièvre et tremblements de sevrage alcoolique : où hospitaliser ?",
    ["Soins intensifs"],
    ["Mortalité sans traitement", "Scope et perfusion"],
    "Lieu",
    "La mortalité est réelle sans traitement.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Soins intensifs", "Hôpital de jour", "Service de psychiatrie fermé", "Domicile avec infirmière")))
C(Carte("v71-076-20", "076-07", "signes", "Pouls, sueurs, tremblements", "unique", 2,
    "Sueurs, tremblement, pouls, tension : quel score les additionne dans le sevrage ?",
    ["Score de Cushman"],
    ["Répété plusieurs fois par jour", "Adapte la dose"],
    "Score",
    "Il est répété pour adapter la dose.",
    ("SFA · Mésusage de l’alcool : dépistage, diagnostic et traitement", "https://santepubliquefrance.fr/content/download/103886/1692014?version=2"), saisie=unique("+Score de Cushman", "Score de Child-Pugh", "Score AUDIT-C", "Score de Fagerström")))
C(Carte("v71-076-21", "076-10", "sante-publique", "Sans exiger l’arrêt", "unique", 1,
    "Matériel stérile, accueil anonyme, tests rapides : quelle mission remplit un CAARUD ?",
    ["Réduction des risques"],
    ["Anonyme et gratuit", "Seringues, pipes"],
    "Mission",
    "Les CSAPA assurent le soin et la substitution.",
    ("HAS · Repérage précoce et intervention brève (2021)", "https://www.has-sante.fr/jcms/c_1795221/fr/outil-d-aide-au-reperage-precoce-et-intervention-breve-alcool-cannabis-tabac-chez-l-adulte"), saisie=unique("+Réduction des risques", "Sevrage hospitalier", "Prescription de méthadone", "Contrôle judiciaire")))
