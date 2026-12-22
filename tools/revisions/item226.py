"""Item 226 · Thrombose veineuse profonde et embolie pulmonaire."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

ESC = ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405")

LOT = Lot(items=[226], theme={226: "pneumo"}, icone={226: "lungs"}, etiquette={226: "TVP et embolie pulmonaire"})
C = LOT.cartes.append

C(Carte("mtev-ddimeres", "226-06", "biologie", "D-dimères", "exam", 2,
    "Dosage qui exclut une EP si probabilité clinique non forte et résultat négatif ?",
    ["D-dimères", "Dosage des D-dimères", "DDimères"],
    ["Excellente valeur prédictive négative", "Peu spécifiques", "Inutiles si probabilité forte"],
    "Exclusion",
    "Des D-dimères négatifs excluent une EP en cas de probabilité clinique faible ou intermédiaire ; ils sont inutiles si la probabilité est forte.",
    ESC, precisions=[P("Seuil ajusté après 50 ans ?", saisie=unique("+Âge × 10 µg/L", "500 µg/L fixe", "Âge × 100 µg/L"))]))
C(Carte("mtev-proba", "226-04", "scores", "Probabilité clinique d’EP", "recall", 2,
    "Scores de probabilité clinique pré-test de l’EP ?",
    ["Wells et Genève", "Score de Wells", "Score de Genève révisé", "Wells"],
    ["Faible, intermédiaire, forte", "Conditionne la stratégie", "PERC si très faible"],
    "Probabilité pré-test",
    "La probabilité clinique (score de Wells ou de Genève révisé) guide la stratégie : D-dimères si non forte, imagerie d’emblée si forte.",
    ESC, saisie=multiple("+Score de Wells", "+Score de Genève révisé", "Score de Glasgow", "CHA2DS2-VA")))
C(Carte("mtev-angioscanner", "226-08", "imagerie", "Angioscanner thoracique", "imaging", 2,
    "Examen de référence pour confirmer une EP chez un patient stable ?",
    ["Angioscanner thoracique", "Angio-TDM thoracique", "Angioscanner pulmonaire", "Angioscanner"],
    ["Lacune endoluminale", "Contre-indication : insuffisance rénale sévère, allergie", "Scintigraphie si contre-indiqué"],
    "Confirmation",
    "L’angioscanner thoracique confirme l’EP (lacune endoluminale) ; la scintigraphie de ventilation-perfusion est l’alternative.",
    ESC, precisions=[P("Alternative si contre-indication à l’iode ?", ["Scintigraphie de ventilation-perfusion", "Scintigraphie V/Q", "Scintigraphie pulmonaire"])]))
C(Carte("mtev-echodoppler", "226-07", "imagerie", "Écho-doppler veineux", "imaging", 2,
    "Examen de première intention devant une suspicion de TVP ?",
    ["Écho-doppler veineux", "Échodoppler veineux", "Écho-doppler", "Échographie de compression"],
    ["Critère principal", "Proximale ou distale", "TVP proximale chez un suspect d’EP : confirme la MTEV"],
    "Diagnostic de TVP",
    "L’écho-doppler veineux montre une veine incompressible ; une TVP proximale chez un patient suspect d’EP suffit à confirmer la MTEV.",
    ESC))
C(Carte("mtev-haut-risque", "226-05", "maladies", "EP à haut risque", "diagnosis", 3,
    "EP avec choc ou hypotension persistante : quelle catégorie de risque ?",
    ["Haut risque", "EP à haut risque", "EP grave"],
    ["Ex-« EP massive »", "Échocardiographie au lit", "Thrombolyse"],
    "Instabilité",
    "L’EP à haut risque associe choc ou hypotension persistante ; l’échocardiographie au lit montre une dysfonction VD et la thrombolyse est indiquée.",
    ESC, precisions=[P("Traitement de reperfusion ?", ["Thrombolyse", "Fibrinolyse", "Thrombolyse systémique"])]))
C(Carte("mtev-pesi", "226-09", "scores", "Score sPESI", "recall", 4,
    "Score pronostique qui identifie l’EP pouvant être traitée en ambulatoire ?",
    ["sPESI", "PESI", "PESI simplifié"],
    ["Âge, cancer, insuffisance cardiaque ou respiratoire", "FC ≥ 110, PAS < 100, SpO2 < 90 %", "Score 0 : faible risque"],
    "Pronostic",
    "Un sPESI à 0 (avec l’absence de dysfonction VD) identifie une EP à faible risque éligible à une sortie précoce.",
    ESC))
C(Carte("mtev-fdr", "226-02", "etiologies", "Facteurs favorisant la MTEV", "sort", 3,
    "Range chaque facteur : transitoire ou persistant ?",
    ["Transitoire : chirurgie, immobilisation ; persistant : cancer, thrombophilie"],
    ["Conditionne la durée du traitement", "Facteur majeur ou mineur"],
    "Circonstances",
    "Facteurs transitoires (chirurgie, plâtre, alitement, contraception œstroprogestative, grossesse) ou persistants (cancer actif, thrombophilie, MICI).",
    ESC, saisie=tri("Transitoire", "Persistant", a=["Chirurgie orthopédique", "Immobilisation plâtrée", "Alitement prolongé"],
                    b=["Cancer actif", "Syndrome des antiphospholipides", "Maladie inflammatoire chronique"])))
C(Carte("mtev-aod", "226-10", "medicaments", "Traitement initial de l’EP non grave", "treatment", 2,
    "Anticoagulant de première intention d’une EP non grave sans cancer ni insuffisance rénale sévère ?",
    ["AOD", "Anticoagulant oral direct", "Apixaban", "Rivaroxaban"],
    ["Pas de relais héparinique pour certaines molécules", "Sinon HBPM relais AVK", "Pas chez la femme enceinte"],
    "Traitement",
    "Les AOD (apixaban, rivaroxaban d’emblée) sont recommandés en première intention ; HBPM si grossesse ou situations particulières.",
    ESC))
C(Carte("mtev-duree", "226-14", "seuils", "Durée minimale d’anticoagulation", "time", 3,
    "Durée minimale d’anticoagulation d’une EP ou TVP proximale ?",
    ["3 mois", "Trois mois"],
    ["Facteur déclenchant transitoire", "Prolongée si persistant ou non provoquée", "Durée minimale incompressible"],
    "Durée",
    "Au moins 3 mois pour toute EP ou TVP proximale ; 3 mois suffisent si facteur transitoire majeur, prolongation si facteur persistant ou MTEV non provoquée.",
    ESC, saisie=curseur("Durée", 3, 1, 12, 1, "mois")))
C(Carte("mtev-contraception", "226-12", "medicaments", "Contraception après MTEV", "truefalse", 3,
    "Contraception après MTEV : vrai ou faux ?",
    ["Œstroprogestatifs contre-indiqués ; DIU et progestatifs possibles"],
    ["Pilule œstroprogestative, patch, anneau", "DIU au cuivre"],
    "Contre-indication",
    "Toute contraception œstroprogestative (pilule, patch, anneau) est contre-indiquée après MTEV ; DIU (cuivre ou lévonorgestrel) et microprogestatifs restent possibles.",
    ESC, saisie=vrai_faux("F La pilule œstroprogestative reste possible | La pilule œstroprogestative est contre-indiquée", "V Le DIU au cuivre est possible | Le DIU au cuivre est contre-indiqué",
                          "F Le patch contraceptif est une alternative sûre | Le patch contraceptif est contre-indiqué", "V L’anneau vaginal est contre-indiqué | L’anneau vaginal est une alternative sûre")))
C(Carte("mtev-cteph", "226-17", "complications", "HTP thromboembolique chronique", "recall", 5,
    "Complication à rechercher devant une dyspnée persistante à 3 mois d’une EP ?",
    ["HTP thromboembolique chronique", "Hypertension pulmonaire thromboembolique chronique", "HTPTEC", "CTEPH"],
    ["Échocardiographie", "Puis scintigraphie V/Q", "Avant d’arrêter l’anticoagulation"],
    "Séquelle",
    "Devant une dyspnée persistante après une EP, rechercher une hypertension pulmonaire thromboembolique chronique (échographie puis scintigraphie).",
    ESC, precisions=[P("Examen de dépistage de première intention ?", ["Échocardiographie", "ETT", "Échographie cardiaque"])]))
C(Carte("mtev-signes", "226-04", "signes", "Signes de l’embolie pulmonaire", "signs", 2,
    "Quels signes cliniques évoquent une embolie pulmonaire ?",
    ["Dyspnée brutale, douleur thoracique, tachycardie, hémoptysie"],
    ["Signes de TVP", "Syncope", "Peu spécifiques"],
    "Clinique",
    "Dyspnée brutale, douleur thoracique pleurale, tachycardie, hémoptysie, syncope ; les signes sont peu spécifiques, d’où les scores.",
    ESC, saisie=multiple("+Dyspnée brutale", "+Douleur thoracique", "+Tachycardie", "Bradypnée", "Bradycardie", "Fièvre élevée isolée")))

SMV = ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf")
HAS_COMP = ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques")

C(Carte("mtev2-def", "226-01", "maladies", "Définitions de la MTEV", "match", 2,
    "Associe chaque terme de MTEV à sa définition.",
    ["Proximale : poplitée et au-dessus ; distale : jambière ; EP à haut risque : choc"],
    ["Hypotension", "Veines surales"],
    "Niveau",
    "TVP proximale : thrombose de la veine poplitée ou au-dessus (fémorale, iliaque, cave). TVP distale : veines sous-poplitées (tibiales, fibulaires, surales). Embolie pulmonaire : obstruction d’artères pulmonaires par un thrombus. EP à haut risque : état de choc ou hypotension (PAS < 90 mmHg) ; risque intermédiaire : sPESI ≥ 1, avec ou sans dysfonction VD et troponine ; faible risque : sPESI 0.",
    ESC, saisie=appariement(("TVP poplitée", "TVP proximale"), ("TVP des veines fibulaires", "TVP distale"), ("EP avec choc", "EP à haut risque"), ("EP avec sPESI à 0", "EP à faible risque"))))
C(Carte("mtev2-physio", "226-03", "mecanismes", "Triade de Virchow et thrombophilies", "sort", 2,
    "Range ces facteurs : thrombophilie héréditaire ou acquise ?",
    ["Virchow : stase, lésion pariétale, hypercoagulabilité"],
    ["Facteur V Leiden", "SAPL"],
    "Virchow",
    "La thrombose veineuse résulte de la triade de Virchow : stase, lésion pariétale, hypercoagulabilité. Thrombophilies héréditaires : facteur V Leiden (résistance à la protéine C activée), mutation G20210A du gène de la prothrombine, déficits en antithrombine, protéine C, protéine S. Acquises : syndrome des antiphospholipides, cancer, syndrome néphrotique, œstrogènes, grossesse.",
    ESC, saisie=tri("Héréditaire", "Acquise", a=["Facteur V Leiden", "Déficit en antithrombine", "Mutation de la prothrombine"], b=["Syndrome des antiphospholipides", "Cancer actif", "Syndrome néphrotique"])))
C(Carte("mtev2-compression", "226-11", "prises-en-charge", "Compression élastique après TVP", "truefalse", 3,
    "Compression élastique dans la TVP : vrai ou faux ?",
    ["Pour les symptômes ; contre-indiquée si IPS < 0,6, phlegmatia"],
    ["Classe 3", "Syndrome post-thrombotique"],
    "Contre-indications",
    "Après une TVP proximale, la compression élastique (classe 3, 20 à 36 mmHg selon la norme française) est proposée pour soulager les symptômes, le plus tôt possible ; son effet préventif du syndrome post-thrombotique est discuté depuis l’essai SOX, d’où des recommandations plus nuancées. Contre-indications : AOMI avec IPS < 0,6, microangiopathie diabétique évoluée, phlegmatia caerulea dolens, thrombose septique.",
    HAS_COMP, saisie=vrai_faux("V Une AOMI sévère la contre-indique | Une AOMI sévère n’empêche pas la compression", "V La phlegmatia caerulea la contre-indique | La phlegmatia caerulea l’impose", "F Elle remplace l’anticoagulation | Elle s’ajoute à l’anticoagulation", "V Elle soulage les symptômes | Elle aggrave les symptômes")))
C(Carte("mtev2-prevention", "226-13", "prises-en-charge", "Situations nécessitant une prévention de la MTEV", "multi", 2,
    "Situations justifiant une thromboprophylaxie ?",
    ["Chirurgie orthopédique majeure, chirurgie carcinologique, alitement médical aigu"],
    ["HBPM ou fondaparinux", "Facteurs individuels"],
    "Risque élevé",
    "Thromboprophylaxie (HBPM, fondaparinux, AOD en orthopédie, compression) : chirurgie orthopédique majeure (prothèse de hanche ou de genou, fracture de l’extrémité supérieure du fémur), chirurgie abdominale ou pelvienne carcinologique, hospitalisation pour affection médicale aiguë avec alitement (insuffisance cardiaque, infection, poussée inflammatoire) chez un patient à risque, plâtre ou immobilisation du membre inférieur selon le risque, grossesse ou post-partum à risque.",
    SMV, saisie=multiple("+Prothèse totale de hanche", "+Chirurgie pelvienne carcinologique", "Entorse de cheville sans alitement", "+Fracture du col fémoral", "Consultation de médecine générale", "Arthroscopie diagnostique courte sans facteur de risque")))
C(Carte("mtev2-cancer", "226-15", "prises-en-charge", "Recherche de cancer après MTEV", "truefalse", 2,
    "MTEV non provoquée : recherche de cancer, vrai ou faux ?",
    ["Examen clinique, biologie simple, radiographie thoracique, dépistages"],
    ["Pas de scanner systématique", "Selon âge et sexe"],
    "Bilan limité",
    "Après une MTEV non provoquée : interrogatoire et examen clinique complets (seins, toucher rectal, pelvien), NFS, calcémie, bilan hépatique, radiographie thoracique, mise à jour des dépistages organisés selon l’âge et le sexe (mammographie, test immunologique fécal, frottis). Pas de scanner thoraco-abdomino-pelvien ni de marqueurs tumoraux systématiques. Bilan orienté si signes d’appel.",
    SMV, saisie=vrai_faux("V L’examen clinique complet est la base | L’examen clinique est inutile", "F Un TEP-scanner est systématique | Un TEP-scanner n’est pas systématique", "V Les dépistages organisés sont mis à jour | Les dépistages organisés sont sans objet", "F Les marqueurs tumoraux sont systématiques | Les marqueurs tumoraux ne sont pas systématiques")))
C(Carte("mtev2-long-terme", "226-16", "complications", "Complications tardives de la MTEV", "match", 2,
    "Associe chaque complication tardive à sa présentation.",
    ["Syndrome post-thrombotique ; HTAP thromboembolique chronique"],
    ["Dyspnée persistante après 3 mois", "Ulcère veineux"],
    "Séquelles",
    "Syndrome post-thrombotique (20 à 50 % après TVP proximale) : lourdeur, œdème, varices, troubles trophiques, ulcère veineux. HTAP thromboembolique chronique (quelques pour cent après EP) : dyspnée persistante après au moins 3 mois d’anticoagulation ; dépistage par échocardiographie, diagnostic par scintigraphie de ventilation-perfusion puis cathétérisme droit ; traitement possible par endartériectomie.",
    ESC, saisie=appariement(("Ulcère de jambe après TVP", "Syndrome post-thrombotique"), ("Dyspnée persistante après EP", "HTAP thromboembolique chronique"), ("Examen de dépistage de l’HTAP", "Échocardiographie"))))
C(Carte("mtev2-tvs", "226-18", "prises-en-charge", "Thrombose veineuse superficielle", "match", 2,
    "Associe chaque thrombose veineuse superficielle à son traitement.",
    ["Fondaparinux 45 jours ; jonction proche : dose curative"],
    ["Écho-doppler systématique", "Moins de 3 cm de la jonction"],
    "Distance à la jonction",
    "Toute thrombose veineuse superficielle impose un écho-doppler (TVP associée dans 25 % des cas). TVS d’au moins 5 cm, à plus de 3 cm de la jonction saphéno-fémorale : fondaparinux 2,5 mg/j pendant 45 jours. À moins de 3 cm de la jonction ou TVP associée : anticoagulation curative comme une TVP proximale. TVS de moins de 5 cm : traitement symptomatique. TVS sur veine saine : rechercher une cause (cancer, thrombophilie, maladie de Behçet).",
    SMV, saisie=appariement(("TVS de 8 cm à 10 cm de la jonction", "Fondaparinux 45 jours"), ("TVS à 2 cm de la jonction", "Anticoagulation curative"), ("TVS de 3 cm", "Traitement symptomatique"))))

LOT.combos += [
    ("Diagnostiquer l’EP", ["mtev-signes", "mtev-proba", "mtev-ddimeres", "mtev-angioscanner", "mtev-echodoppler"]),
    ("Gravité", ["mtev-haut-risque", "mtev-pesi"]),
    ("Traiter", ["mtev-fdr", "mtev-aod", "mtev-duree", "mtev-contraception", "mtev-cteph"]),
]

# --- variantes 2026-12 ---
C(Carte("mtev-v-haut-risque", "226-05", "prises-en-charge", "EP à haut risque : démarche", "single", 6,
    "Suspicion d’EP en état de choc, angioscanner impossible. Examen pour décider ?",
    ["Échocardiographie au lit"],
    ["Ventricule droit", "Transport impossible", "Thrombolyse"],
    "Au chevet",
    "EP suspectée à haut risque (choc, hypotension persistante) : si l’angioscanner n’est pas immédiatement accessible ou le patient intransportable, une échocardiographie au lit montrant une dilatation du ventricule droit suffit pour décider d’une thrombolyse. Héparine non fractionnée IV dès la suspicion.",
    ESC, saisie=unique("+Échocardiographie au lit", "D-dimères", "Scintigraphie pulmonaire", "Radiographie du thorax au lit")))
C(Carte("mtev-v-ambulatoire", "226-09", "scores", "EP traitée en ambulatoire", "truefalse", 6,
    "EP traitée en ambulatoire : vrai ou faux ?",
    ["sPESI à 0 ou Hestia négatif"],
    ["Pronostic", "Domicile", "Critères"],
    "Bas risque",
    "Une EP à bas risque (sPESI = 0 ou critères Hestia négatifs, pas de dysfonction VD), sans comorbidité ni problème social, avec un traitement bien conduit et un suivi organisé, peut être traitée à domicile ou après une courte hospitalisation. Les signes de gravité sont l’hypotension, la dysfonction VD et l’élévation de la troponine.",
    ESC, saisie=vrai_faux("V Un sPESI à 0 classe en bas risque | Un sPESI à 0 classe en haut risque",
                          "V La troponine élevée oriente vers un risque intermédiaire | La troponine élevée oriente vers un bas risque",
                          "F Une hypotension autorise un traitement à domicile | Une hypotension impose l’hospitalisation")))
C(Carte("mtev-v-ttt-initial", "226-10", "medicaments", "Traitement initial d’une MTEV non grave", "truefalse", 5,
    "TVP ou EP non grave, phase initiale : vrai ou faux ?",
    ["AOD d’emblée ou HBPM puis relais"],
    ["Apixaban", "Rivaroxaban", "Durée"],
    "Anticoagulation",
    "Traitement initial d’une TVP proximale ou d’une EP non grave : anticoagulation d’emblée, en privilégiant un AOD (apixaban, rivaroxaban d’emblée à dose de charge) en l’absence de cancer actif, d’insuffisance rénale sévère ou de grossesse ; sinon HBPM (cancer) ou HBPM puis AVK. Durée minimale 3 mois. Lever précoce.",
    SMV, saisie=vrai_faux("V L’apixaban peut être débuté d’emblée | L’apixaban impose 5 jours d’HBPM avant",
                          "V La durée minimale est de 3 mois | La durée minimale est de 3 semaines",
                          "F Un alitement strict est recommandé | Le lever précoce est recommandé")))
C(Carte("mtev-v-compression", "226-11", "prises-en-charge", "Compression élastique et TVP", "single", 6,
    "TVP des membres inférieurs : contre-indication de la compression élastique ?",
    ["Artériopathie avec IPS < 0,6"],
    ["Pouls", "Ischémie", "Index de pression"],
    "Artères",
    "La compression élastique (classe 3) est proposée dans la TVP pour réduire les symptômes. Contre-indications : artériopathie oblitérante avec IPS < 0,6, phlegmatia cærulea, microangiopathie diabétique évoluée, dermatose suintante.",
    SMV, saisie=unique("+Artériopathie avec IPS < 0,6", "TVP distale", "Âge de plus de 75 ans", "Grossesse au troisième trimestre")))
C(Carte("mtev-v-contraception", "226-12", "medicaments", "Contraception après MTEV", "sort", 5,
    "Après une MTEV, classe ces contraceptions selon leur usage.",
    ["Interdits : œstroprogestatifs ; possibles : DIU, progestatifs"],
    ["Éthinylestradiol", "Cuivre", "Lévonorgestrel"],
    "Œstrogènes",
    "Après une MTEV, les contraceptions contenant un œstrogène (pilule, patch, anneau) sont contre-indiquées. Possibles : DIU au cuivre, DIU au lévonorgestrel, progestatif seul (désogestrel), implant. L’acétate de cyprotérone et les fortes doses de progestatifs de type macroprogestatif sont à éviter.",
    SMV, saisie=tri("Contre-indiquée", "Possible", a=["Pilule œstroprogestative", "Patch contraceptif", "Anneau vaginal"], b=["DIU au cuivre", "Implant progestatif", "Désogestrel"])))
C(Carte("mtev-v-prevention", "226-13", "prises-en-charge", "Thromboprophylaxie", "truefalse", 5,
    "Prévention de la MTEV : vrai ou faux ?",
    ["Selon le risque du geste et du patient"],
    ["Prothèse", "Alitement", "HBPM"],
    "Risque cumulé",
    "La thromboprophylaxie dépend du risque lié à la situation (chirurgie orthopédique majeure, carcinologique, immobilisation plâtrée, alitement médical aigu) et au patient (âge, cancer, antécédent de MTEV, obésité). Moyens : lever précoce, HBPM ou fondaparinux, AOD après prothèse de hanche ou de genou, compression mécanique si risque hémorragique.",
    SMV, saisie=vrai_faux("V Un AOD peut prévenir la MTEV après prothèse de hanche | Un AOD est contre-indiqué après prothèse de hanche",
                          "V Une compression mécanique se discute si risque hémorragique | Une compression mécanique est inutile si risque hémorragique",
                          "F Un antécédent de MTEV diminue le risque | Un antécédent de MTEV augmente le risque")))
C(Carte("mtev-v-ddimeres-age", "226-06", "biologie", "D-dimères ajustés à l’âge", "single", 6,
    "Patient de 80 ans, probabilité d’EP non forte : seuil de D-dimères ?",
    ["800 µg/L"],
    ["Âge × 10", "Ajustement", "Après 50 ans"],
    "Calcul",
    "Les D-dimères s’utilisent si la probabilité clinique est faible ou intermédiaire (non forte). Après 50 ans, le seuil d’exclusion de l’EP est ajusté à l’âge : âge × 10 µg/L (800 µg/L à 80 ans). En probabilité forte, on fait d’emblée l’imagerie. Ils sont peu utiles chez le patient hospitalisé, la femme enceinte ou en cas de cancer.",
    ESC, saisie=unique("+800 µg/L", "500 µg/L", "80 µg/L", "1 500 µg/L")))
C(Carte("mtev-v-echodoppler", "226-07", "imagerie", "Place de l’écho-doppler", "truefalse", 6,
    "Écho-doppler veineux dans la MTEV : vrai ou faux ?",
    ["Incompressibilité veineuse = TVP"],
    ["Sonde", "Compression", "EP"],
    "Critère",
    "Le critère diagnostique de TVP est l’incompressibilité de la veine sous la sonde. Une TVP proximale à l’écho-doppler chez un patient suspect d’EP suffit à retenir le diagnostic de MTEV et à traiter. Un écho-doppler normal n’élimine pas une EP. Limites : opérateur-dépendant, veines iliaques et distales moins bien explorées.",
    SMV, saisie=vrai_faux("V Une TVP proximale chez un patient suspect d’EP permet de traiter | Une TVP proximale ne change rien à la suspicion d’EP",
                          "V L’examen dépend de l’opérateur | L’examen est indépendant de l’opérateur",
                          "F Un écho-doppler normal écarte l’EP | Un écho-doppler normal n’écarte pas l’EP")))
C(Carte("mtev-v-imagerie-ep", "226-08", "imagerie", "Imagerie de l’EP", "match", 6,
    "Associe chaque situation à l’imagerie de l’EP la plus adaptée.",
    ["Stable : angioscanner ; insuffisance rénale : scintigraphie"],
    ["Iode", "Rein", "Chevet"],
    "Selon le terrain",
    "Patient stable : angioscanner thoracique (référence). Insuffisance rénale sévère, allergie à l’iode ou grossesse : scintigraphie de ventilation-perfusion. Patient instable intransportable : échocardiographie au lit (dilatation VD). La radiographie thoracique sert surtout aux diagnostics différentiels.",
    ESC, saisie=appariement(("Patient stable", "Angioscanner thoracique"), ("Insuffisance rénale sévère", "Scintigraphie de ventilation-perfusion"), ("Choc, transport impossible", "Échocardiographie au lit"))))
C(Carte("mtev-v-fdr-majeurs", "226-02", "etiologies", "Facteurs de risque de MTEV", "multi", 5,
    "Facteurs transitoires majeurs de MTEV ?",
    ["Chirurgie, immobilisation, plâtre, alitement"],
    ["Moins de 3 mois", "Provoqué", "Durée du traitement"],
    "Réversible",
    "Un facteur transitoire majeur (chirurgie avec anesthésie générale > 30 min, fracture ou plâtre d’un membre inférieur, alitement > 3 jours dans les 3 mois) définit une MTEV provoquée : traitement de 3 mois. Les facteurs persistants (cancer actif, thrombophilie majeure, maladie inflammatoire) font prolonger le traitement.",
    SMV, saisie=multiple("+Chirurgie sous anesthésie générale", "+Plâtre du membre inférieur", "+Alitement de plus de 3 jours", "Hypertension artérielle", "Tabagisme isolé", "Asthme")))
C(Carte("mtev-v-def-vf", "226-01", "maladies", "Définitions de la MTEV", "truefalse", 5,
    "Définitions de la maladie thromboembolique : vrai ou faux ?",
    ["Proximale : poplitée ou plus haut"],
    ["Mollet", "Jambe", "Veine"],
    "Seuil anatomique",
    "TVP proximale : thrombose de la veine poplitée ou d’une veine située au-dessus (fémorale, iliaque, cave). TVP distale : veines jambières sous la poplitée (tibiales, fibulaires, surales). EP à haut risque : EP avec choc ou hypotension persistante (PAS < 90 mmHg).",
    SMV, saisie=vrai_faux("V Une thrombose de la veine fémorale est proximale | Une thrombose de la veine fémorale est distale",
                          "V Une thrombose surale est distale | Une thrombose surale est proximale",
                          "F La veine poplitée est un territoire distal | La veine poplitée est un territoire proximal")))
C(Carte("mtev-w-hr-thrombolyse", "226-05", "prises-en-charge", "EP à haut risque", "single", 6,
    "EP confirmée avec choc, sans contre-indication : traitement de reperfusion ?",
    ["Thrombolyse intraveineuse"],
    ["Altéplase", "Choc", "Reperfusion"],
    "Fibrinolyse",
    "EP à haut risque (choc, hypotension persistante) : héparine non fractionnée et thrombolyse IV (altéplase) en l’absence de contre-indication ; sinon embolectomie chirurgicale ou traitement percutané.",
    ESC, saisie=unique("+Thrombolyse intraveineuse", "AOD par voie orale en ambulatoire", "Filtre cave en première intention", "Compression élastique de classe 3")))
C(Carte("mtev-w-hr-def", "226-05", "maladies", "EP à haut risque", "truefalse", 6,
    "EP à haut risque : vrai ou faux ?",
    ["Définie par le choc ou l’hypotension"],
    ["PAS", "Hémodynamique", "Ventricule droit"],
    "Instabilité",
    "L’EP à haut risque est définie par un arrêt cardiaque, un choc obstructif ou une hypotension persistante (PAS < 90 mmHg). Chez un patient instable, l’échocardiographie au lit montrant une dilatation du VD suffit pour traiter si l’angioscanner est impossible.",
    ESC, saisie=vrai_faux("V Une PAS sous 90 mmHg persistante la définit | Une tachycardie isolée la définit",
                          "V L’échographie au lit peut suffire si le patient est instable | L’angioscanner est requis même en arrêt cardiaque",
                          "V La dilatation du VD est attendue | Un VD normal est attendu")))
C(Carte("mtev-w-amb-hestia", "226-09", "scores", "EP traitée en ambulatoire", "single", 6,
    "EP stable : élément excluant une prise en charge ambulatoire ?",
    ["Troponine élevée et VD dilaté"],
    ["Risque intermédiaire", "Biomarqueur", "Échographie"],
    "sPESI insuffisant seul",
    "L’ambulatoire est possible si sPESI = 0 (ou Hestia négatif), sans dysfonction VD ni élévation de troponine, avec un entourage et un suivi adaptés. Un VD dilaté avec troponine positive classe l’EP en risque intermédiaire élevé.",
    ESC, saisie=unique("+Troponine élevée et VD dilaté", "Âge de 45 ans", "Douleur thoracique contrôlée par paracétamol", "D-dimères positifs connus")))
C(Carte("mtev-w-gravite-signes", "226-09", "signes", "Gravité d’une EP", "multi", 6,
    "EP : signes de gravité cliniques ?",
    ["Hypotension, signes droits, syncope, désaturation"],
    ["Tension", "Jugulaires", "Malaise"],
    "Retentissement",
    "Signes de gravité : hypotension ou choc, syncope, signes d’insuffisance cardiaque droite (turgescence jugulaire, reflux hépatojugulaire), tachycardie > 110/min, désaturation, marbrures.",
    ESC, saisie=multiple("+Hypotension artérielle", "+Turgescence jugulaire", "+Syncope", "Douleur basithoracique pleurale isolée", "Fièvre à 38 °C")))
C(Carte("mtev-w-ttt-cancer", "226-10", "medicaments", "Traitement initial de la MTEV", "single", 6,
    "TVP proximale chez un patient atteint de cancer actif : anticoagulant ?",
    ["HBPM ou AOD selon le contexte"],
    ["Cancer", "Saignement digestif", "Interactions"],
    "MTEV associée au cancer",
    "Dans la MTEV associée au cancer, les HBPM ou certains AOD (apixaban, rivaroxaban, édoxaban) sont recommandés ; les HBPM sont préférées en cas de cancer digestif ou urogénital à risque hémorragique ou d’interactions. Les AVK sont évités.",
    SMV, saisie=unique("+HBPM ou AOD selon le contexte", "AVK en première intention", "Aspirine à faible dose", "Héparine calcique sans contrôle")))
C(Carte("mtev-w-ttt-ci", "226-10", "medicaments", "Contre-indications des AOD", "truefalse", 6,
    "AOD dans la MTEV : vrai ou faux ?",
    ["Évités si clairance inférieure à 30 mL/min"],
    ["Rein", "Grossesse", "Valve"],
    "Contre-indications",
    "Les AOD sont évités en cas d’insuffisance rénale sévère (clairance < 30 mL/min selon la molécule), de grossesse et d’allaitement, de syndrome des antiphospholipides triple positif et de valve mécanique. HBPM ou HNF et AVK sont alors utilisés.",
    SMV, saisie=vrai_faux("V Ils sont évités pendant la grossesse | Ils sont recommandés pendant la grossesse",
                          "V Ils sont évités dans le SAPL triple positif | Ils sont recommandés dans le SAPL triple positif",
                          "V L’apixaban débute sans HBPM préalable | L’apixaban débute après 5 jours d’HBPM")))
C(Carte("mtev-w-comp-but", "226-11", "prises-en-charge", "Compression élastique", "single", 6,
    "TVP proximale : objectif de la compression élastique ?",
    ["Soulager les symptômes"],
    ["Œdème", "Douleur", "Jambe"],
    "Confort",
    "La compression veineuse (classe 3, 30-40 mmHg) est proposée pour soulager les symptômes (douleur, œdème) d’une TVP ; son effet préventif sur le syndrome post-thrombotique est discuté. Contre-indiquée si IPS < 0,6, phlegmatia cærulea, microangiopathie diabétique sévère.",
    HAS_COMP, saisie=unique("+Soulager les symptômes", "Dissoudre le thrombus en 48 heures", "Remplacer l’anticoagulation curative", "Prévenir l’embolie pulmonaire en phase aiguë")))
C(Carte("mtev-w-comp-ci", "226-11", "prises-en-charge", "Contre-indications de la compression", "multi", 6,
    "Contre-indications de la compression élastique ?",
    ["IPS < 0,6, phlegmatia, microangiopathie sévère"],
    ["Artère", "Ischémie", "Diabète"],
    "Risque ischémique",
    "Contre-indications de la compression : artériopathie oblitérante avec IPS < 0,6, phlegmatia cærulea dolens, microangiopathie diabétique évoluée (pour une pression > 30 mmHg), thrombose septique.",
    HAS_COMP, saisie=multiple("+IPS à 0,5", "+Phlegmatia cærulea dolens", "+Microangiopathie diabétique évoluée", "Varices des membres inférieurs", "Œdème de la cheville")))
C(Carte("mtev-w-contra-ap", "226-12", "medicaments", "Contraception après MTEV", "single", 5,
    "Femme aux antécédents d’EP : contraception à privilégier ?",
    ["DIU au cuivre"],
    ["Intra-utérin", "Sans hormone", "Long cours"],
    "Sans œstrogène",
    "Après une MTEV, les œstroprogestatifs (pilule, patch, anneau) sont contre-indiqués. Sont possibles : DIU au cuivre ou au lévonorgestrel, implant ou pilule progestative.",
    SMV, saisie=unique("+DIU au cuivre", "Pilule œstroprogestative minidosée", "Anneau vaginal combiné", "Patch œstroprogestatif hebdomadaire")))
C(Carte("mtev-w-contra-vf", "226-12", "medicaments", "Contraception après MTEV", "truefalse", 6,
    "Contraception chez une femme aux antécédents de TVP : vrai ou faux ?",
    ["Œstroprogestatifs contre-indiqués"],
    ["Éthinylestradiol", "Progestatif", "Voie"],
    "Pas d’œstrogène",
    "Les œstroprogestatifs sont contre-indiqués après une MTEV, quelle que soit la voie (orale, transdermique, vaginale). Les progestatifs seuls et les DIU restent utilisables.",
    SMV, saisie=vrai_faux("V L’anneau vaginal combiné est contre-indiqué | L’anneau vaginal combiné est autorisé",
                          "V L’implant progestatif est utilisable | L’implant progestatif est contre-indiqué",
                          "V Le patch combiné est contre-indiqué | Le patch combiné est autorisé")))
C(Carte("mtev-w-prev-med", "226-13", "prises-en-charge", "Prévention de la MTEV en médecine", "single", 6,
    "Sujet âgé alité pour pneumonie, mobilité réduite : prévention de la MTEV ?",
    ["HBPM à dose préventive"],
    ["Alitement", "Médecine", "Sous-cutané"],
    "Risque modéré",
    "En médecine, une affection aiguë avec alitement de plus de 3 jours chez un patient à risque (âge > 40 ans, infection, insuffisance cardiaque ou respiratoire, cancer) justifie une thromboprophylaxie par HBPM ou fondaparinux à dose préventive.",
    SMV, saisie=unique("+HBPM à dose préventive", "Aspirine à 75 mg par jour", "AVK avec INR cible 2-3", "Bas de contention sans autre mesure")))
C(Carte("mtev-w-prev-chir", "226-13", "prises-en-charge", "Prévention de la MTEV en chirurgie", "truefalse", 6,
    "Prévention de la MTEV après prothèse totale de hanche : vrai ou faux ?",
    ["Prophylaxie prolongée environ 5 semaines"],
    ["Orthopédie", "Durée", "Lever"],
    "Risque élevé",
    "Après prothèse totale de hanche, la thromboprophylaxie (HBPM, fondaparinux ou AOD à dose préventive) est prolongée environ 35 jours ; après prothèse de genou, environ 14 jours. Le lever précoce est associé.",
    SMV, saisie=vrai_faux("V Le lever précoce est associé | Le lever est différé de 2 semaines",
                          "V Un AOD à dose préventive est possible | Un AOD est contre-indiqué en orthopédie",
                          "V La durée est plus longue que pour le genou | La durée est plus courte que pour le genou")))
C(Carte("mtev-w-dd-age", "226-06", "seuils", "D-dimères ajustés à l’âge", "value", 6,
    "Seuil de D-dimères (µg/L) chez un patient de 70 ans suspect d’EP ?",
    ["700 µg/L"],
    ["Âge × 10", "Après 50 ans", "Exclusion"],
    "Ajustement",
    "Après 50 ans, le seuil des D-dimères pour exclure une EP (probabilité non forte) est âge × 10 µg/L : 700 µg/L à 70 ans. Ce seuil ajusté n’est pas validé pour la TVP.",
    ESC, saisie=curseur("D-dimères (µg/L)", 700, 300, 1200, 50, "µg/L")))
C(Carte("mtev-w-doppler-dist", "226-07", "imagerie", "Limites de l’écho-doppler", "single", 6,
    "Suspicion d’EP, écho-doppler montrant une TVP proximale : conduite ?",
    ["Retenir l’EP"],
    ["Angioscanner", "Thrombus", "Stable"],
    "Diagnostic indirect",
    "Chez un patient suspect d’EP, la mise en évidence d’une TVP proximale à l’écho-doppler suffit à retenir le diagnostic de MTEV et à traiter. Un doppler normal n’élimine pas l’EP.",
    ESC, saisie=unique("+Retenir l’EP", "Doser les D-dimères avant de conclure", "Répéter l’écho-doppler à 1 semaine", "Abandonner le diagnostic d’EP")))
C(Carte("mtev-w-scinti", "226-08", "imagerie", "Imagerie de l’EP", "single", 6,
    "Suspicion d’EP chez une femme enceinte, radiographie normale : examen à préférer ?",
    ["Scintigraphie de perfusion"],
    ["Irradiation", "Sein", "Isotope"],
    "Moins irradiante pour le sein",
    "Chez la femme enceinte, après écho-doppler veineux, la scintigraphie de perfusion est privilégiée si la radiographie est normale (irradiation mammaire moindre) ; l’angioscanner reste possible.",
    ESC, saisie=unique("+Scintigraphie de perfusion", "IRM cardiaque de stress", "Coronarographie diagnostique", "Échographie abdominale")))
C(Carte("mtev-w-fdr-persist", "226-02", "etiologies", "Facteurs de risque de MTEV", "single", 6,
    "TVP proximale sans facteur déclenchant : facteur à rechercher ?",
    ["Cancer"],
    ["Examen clinique", "Biologie", "Âge"],
    "MTEV non provoquée",
    "Après une MTEV non provoquée, rechercher un cancer par l’interrogatoire, l’examen clinique, une biologie simple et les dépistages recommandés selon l’âge. Le bilan de thrombophilie n’est pas réalisé chez chaque patient.",
    SMV, saisie=unique("+Cancer", "Hypothyroïdie fruste", "Carence en fer", "Hyperuricémie isolée")))
C(Carte("mtev-w-def-distale", "226-01", "maladies", "Définitions de la MTEV", "single", 5,
    "TVP limitée aux veines tibiales postérieures : quel type ?",
    ["TVP distale"],
    ["Jambe", "Sous-poplitée", "Mollet"],
    "Sous le genou",
    "Une TVP est distale quand elle siège sous la veine poplitée (veines tibiales, fibulaires, musculaires), proximale quand elle atteint la poplitée ou au-dessus.",
    SMV, saisie=unique("+TVP distale", "TVP proximale", "Thrombose veineuse superficielle", "Thrombose de la veine cave inférieure")))
C(Carte("mtev-w-diag-wells", "226-04", "prises-en-charge", "Stratégie diagnostique de l’EP", "order", 6,
    "EP suspectée chez un patient stable : ordonne la démarche.",
    ["Probabilité clinique → D-dimères si non forte → angioscanner"],
    ["Score", "Biologie", "Imagerie"],
    "Démarche séquentielle",
    "Patient stable : évaluer la probabilité clinique (Wells, Genève), doser les D-dimères si la probabilité n’est pas forte (négatifs = EP exclue), sinon angioscanner thoracique (ou scintigraphie).",
    ESC, saisie=ordre("Probabilité clinique", "D-dimères", "Angioscanner thoracique")))
C(Carte("mtev-w-duree", "226-14", "medicaments", "Durée de l’anticoagulation", "single", 6,
    "EP non provoquée, faible risque hémorragique : durée de l’anticoagulation ?",
    ["Prolongée au-delà de 6 mois"],
    ["Récidive", "Facteur", "Réévaluation"],
    "Sans facteur déclenchant",
    "Durée : 3 mois si facteur transitoire majeur ; au moins 6 mois puis discussion d’un traitement prolongé si MTEV non provoquée à faible risque hémorragique ; prolongée tant que le cancer est actif.",
    SMV, saisie=unique("+Prolongée au-delà de 6 mois", "6 semaines puis arrêt", "10 jours d’HBPM puis arrêt", "3 mois puis arrêt sans discussion")))
C(Carte("mtev-w-tvs", "226-18", "prises-en-charge", "Thrombose veineuse superficielle", "truefalse", 6,
    "Thrombose veineuse superficielle de jambe : vrai ou faux ?",
    ["Écho-doppler pour chercher une TVP associée"],
    ["Saphène", "Jonction", "Fondaparinux"],
    "Extension profonde",
    "Toute TVS justifie un écho-doppler (TVP associée fréquente). Une TVS ≥ 5 cm à plus de 3 cm de la jonction : fondaparinux 2,5 mg pendant 45 jours. À moins de 3 cm de la jonction : anticoagulation curative.",
    SMV, saisie=vrai_faux("V Une TVP associée est fréquente | Une TVP associée est exceptionnelle",
                          "V Le fondaparinux est utilisé 45 jours | Le fondaparinux est utilisé 5 jours",
                          "V Près de la jonction on traite comme une TVP | Près de la jonction on surveille sans traiter")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("mtev-y-dd1", "226-06", "biologie", "Seuil ajusté à l’âge", "value", 5,
    "Suspicion d’EP chez un patient de 85 ans : seuil ajusté des D-dimères ?",
    ["850"],
    ["Âge × 10", "Après 50 ans", "Ajustement"],
    "Seuil",
    "Après 50 ans, le seuil d’exclusion de l’EP est ajusté à l’âge : âge × 10 µg/L ; à 85 ans, 850 µg/L. Avant 50 ans, seuil de 500 µg/L.",
    ESC, saisie=curseur("Seuil de D-dimères", 850, 500, 1200, 50, "µg/L")))
C(Carte("mtev-y-dd2", "226-06", "biologie", "Indications des D-dimères", "truefalse", 5,
    "D-dimères dans la suspicion d’EP : vrai ou faux ?",
    ["Vrai"],
    ["Probabilité", "Imagerie", "Score"],
    "Indication",
    "Les D-dimères se dosent si la probabilité clinique est faible ou intermédiaire (ou EP non probable) ; négatifs, ils excluent l’EP. Si la probabilité est forte, on fait d’emblée l’imagerie : ils sont inutiles.",
    ESC, saisie=vrai_faux("V Ils sont inutiles si la probabilité clinique est forte | Ils sont indispensables si la probabilité clinique est forte",
                          "V Négatifs avec probabilité faible, ils excluent l’EP | Négatifs avec probabilité faible, ils confirment l’EP",
                          "V Le seuil est ajusté à l’âge après 50 ans | Le seuil est ajusté à l’âge dès 18 ans")))
C(Carte("mtev-y-dd3", "226-06", "biologie", "Situations peu contributives", "multi", 5,
    "Situations où les D-dimères sont peu utiles car souvent élevés ?",
    ["Patient hospitalisé", "Grossesse", "Cancer actif"],
    ["Spécificité", "Inflammation", "Terrain"],
    "Limites",
    "Les D-dimères ont une faible spécificité : souvent élevés chez le patient hospitalisé, la femme enceinte, en cas de cancer, d’infection, de chirurgie récente ou chez le sujet très âgé ; leur valeur prédictive négative reste utile si négatifs.",
    ESC, saisie=multiple("+Patient hospitalisé", "+Grossesse", "+Cancer actif", "Adulte jeune ambulatoire", "Probabilité clinique faible aux urgences")))
C(Carte("mtev-y-dd4", "226-06", "prises-en-charge", "Probabilité forte", "single", 4,
    "Suspicion d’EP à probabilité clinique forte, patient stable : examen ?",
    ["Angioscanner thoracique"],
    ["Imagerie", "Directe", "Artères pulmonaires"],
    "Stratégie",
    "Si la probabilité clinique est forte, on fait d’emblée l’angioscanner thoracique (ou la scintigraphie de ventilation/perfusion) sans doser les D-dimères.",
    ESC, saisie=unique("+Angioscanner thoracique", "D-dimères puis attendre le résultat", "Radiographie thoracique isolée", "Gaz du sang artériel isolés")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("mtev-z-dg1", "226-04", "methodologie", "Stratégie diagnostique de l’EP", "truefalse", 5,
    "Stratégie diagnostique de l’EP chez le patient stable : vrai ou faux ?",
    ["Vrai"],
    ["Pré-test", "Exclusion", "Imagerie"],
    "Stratégie",
    "Les signes sont peu spécifiques : la probabilité clinique (Wells, Genève) guide la stratégie ; D-dimères si probabilité non forte (négatifs = EP exclue) ; imagerie d’emblée si forte (angioscanner ou scintigraphie).",
    ESC, saisie=vrai_faux("V La probabilité clinique guide la stratégie | La probabilité clinique est sans intérêt",
                          "V Des D-dimères négatifs avec probabilité non forte excluent l’EP | Des D-dimères négatifs confirment l’EP",
                          "V Si la probabilité est forte, on fait l’imagerie d’emblée | Si la probabilité est forte, on dose d’abord les D-dimères")))
C(Carte("mtev-z-dg2", "226-04", "imagerie", "TVP", "single", 4,
    "Suspicion de thrombose veineuse profonde du membre inférieur : examen de confirmation ?",
    ["Écho-doppler veineux"],
    ["Compression", "Ultrasons", "Jambe"],
    "Confirmation",
    "La TVP se confirme par écho-doppler veineux (incompressibilité de la veine) ; une TVP proximale chez un patient suspect d’EP permet de retenir la maladie thromboembolique.",
    ESC, saisie=unique("+Écho-doppler veineux", "Phlébographie de première intention", "Radiographie de jambe", "IRM du membre inférieur")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("mtev-s-hr1", "226-05", "prises-en-charge", "Anticoagulation", "single", 5,
    "Suspicion d’EP à haut risque : anticoagulant à débuter dès la suspicion ?",
    ["Héparine non fractionnée IV"],
    ["Thrombolyse", "Antidote", "Demi-vie courte"],
    "Traitement",
    "EP à haut risque (choc ou hypotension persistante) : héparine non fractionnée IV dès la suspicion, échocardiographie au lit (dilatation du VD) si l’angioscanner est impossible, thrombolyse IV en l’absence de contre-indication.",
    ESC, saisie=unique("+Héparine non fractionnée IV", "AOD par voie orale à dose curative", "AVK d’emblée", "Aspirine à faible dose")))
C(Carte("mtev-s-hr2", "226-05", "imagerie", "Échocardiographie", "single", 5,
    "EP à haut risque, angioscanner impossible : signe échographique qui suffit pour traiter ?",
    ["Dilatation du ventricule droit"],
    ["Cavités", "Au lit", "Thrombolyse"],
    "Démarche",
    "En cas d’instabilité empêchant l’angioscanner, une échocardiographie au lit montrant une dysfonction ou une dilatation du ventricule droit suffit pour décider d’une thrombolyse.",
    ESC, saisie=unique("+Dilatation du ventricule droit", "Épanchement péricardique minime", "Hypertrophie ventriculaire gauche", "Insuffisance mitrale minime")))
C(Carte("mtev-s-fdr1", "226-02", "etiologies", "Contraception", "single", 5,
    "Femme jeune, TVP sous pilule : facteur de risque hormonal ?",
    ["Contraception œstroprogestative"],
    ["Œstrogènes", "Coagulation", "Arrêt"],
    "Facteurs",
    "Facteurs de MTEV : transitoires (chirurgie, immobilisation, plâtre, grossesse et post-partum, contraception œstroprogestative, traitement hormonal) ou persistants (cancer, thrombophilie) ; après une MTEV non provoquée, les facteurs persistants font prolonger le traitement ; le bilan de thrombophilie n’est pas réalisé chez chaque patient.",
    ESC, saisie=unique("+Contraception œstroprogestative", "Microprogestatif", "DIU au cuivre", "Implant progestatif à l’étonogestrel")))
C(Carte("mtev-s-fdr2", "226-02", "etiologies", "Thrombophilie", "single", 5,
    "Bilan de thrombophilie après une première TVP provoquée ?",
    ["Non indiqué"],
    ["Ciblé", "Jeune", "Antécédents familiaux"],
    "Indication",
    "Le bilan de thrombophilie n’est pas réalisé chez chaque patient : il se discute après une MTEV non provoquée du sujet jeune, en cas d’antécédents familiaux, de récidive ou de localisation inhabituelle.",
    ESC, saisie=unique("+Non indiqué", "Indiqué en urgence", "Indiqué avant l’anticoagulation", "Indiqué après chaque thrombose")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("mtev-q-amb1", "226-09", "scores", "Hestia", "truefalse", 6,
    "EP traitée en ambulatoire : vrai ou faux ?",
    ["Faible risque et entourage"],
    ["Sortie", "Conditions"],
    "Critères",
    "Le sPESI à 0 ou la règle d’Hestia négative identifient une EP à faible risque éligible à une sortie précoce, sans comorbidité ni problème social, avec un traitement bien conduit et un suivi organisé ; troponine élevée avec VD dilaté = risque intermédiaire.",
    ESC, saisie=vrai_faux("V Un sPESI à 0 autorise l’ambulatoire | Un sPESI à 0 impose l’hospitalisation",
                          "V Un problème social empêche la sortie | Un problème social n’empêche pas la sortie",
                          "F Une hypoxie nécessitant de l’oxygène est compatible | Une hypoxie nécessitant de l’oxygène exclut l’ambulatoire")))
C(Carte("mtev-q-amb2", "226-09", "signes", "EP à haut risque", "single", 5,
    "EP avec PAS < 90 mmHg persistante : niveau de risque ?",
    ["Haut risque"],
    ["Choc", "Thrombolyse", "Instabilité"],
    "Gravité",
    "L’EP à haut risque est définie par une instabilité hémodynamique (choc, PAS < 90 mmHg persistante) et relève d’une thrombolyse ; risque intermédiaire : dysfonction VD et/ou troponine élevée.",
    ESC, saisie=unique("+Haut risque", "Risque faible", "Risque intermédiaire bas", "Risque nul")))
C(Carte("mtev-q-img1", "226-08", "imagerie", "Radiographie thoracique", "single", 4,
    "Suspicion d’EP : rôle de la radiographie thoracique ?",
    ["Éliminer un diagnostic différentiel"],
    ["Pneumothorax", "Normale", "Autres causes"],
    "Place",
    "La radiographie thoracique ne fait pas le diagnostic d’EP (souvent normale) mais sert surtout aux diagnostics différentiels et à interpréter une scintigraphie ; angioscanner chez le patient stable ; scintigraphie si insuffisance rénale, allergie ou grossesse (irradiation mammaire moindre), souvent après écho-doppler veineux.",
    ESC, saisie=unique("+Éliminer un diagnostic différentiel", "Confirmer l’embolie", "Quantifier l’obstruction artérielle", "Évaluer le VD")))
C(Carte("mtev-q-img2", "226-08", "imagerie", "Écho-doppler et grossesse", "single", 6,
    "Femme enceinte, suspicion d’EP avec signes de TVP : premier examen ?",
    ["Écho-doppler veineux"],
    ["Irradiation", "Membres inférieurs", "Thrombose"],
    "Stratégie",
    "Chez la femme enceinte, l’écho-doppler veineux des membres inférieurs est réalisé d’abord : s’il montre une TVP, le diagnostic est retenu sans irradiation.",
    ESC, saisie=unique("+Écho-doppler veineux", "Angioscanner d’emblée", "Artériographie pulmonaire", "IRM thoracique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("mtev-j-ctr1", "226-12", "medicaments", "MTEV : macroprogestatifs", "single", 5,
    "Antécédent de TVP : contraception à éviter parmi les progestatifs ?",
    ["Macroprogestatifs"],
    ["Fortes doses", "Thrombose"],
    "Contraception",
    "Après une MTEV, les œstroprogestatifs sont contre-indiqués et les macroprogestatifs (fortes doses) à éviter ; DIU au cuivre ou au lévonorgestrel, implant et microprogestatifs restent possibles.",
    HAS_COMP, saisie=unique("+Macroprogestatifs", "Microprogestatif oral", "Implant à l’étonogestrel", "DIU au lévonorgestrel")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("mtev-h-dop1", "226-07", "imagerie", "Écho-doppler : limites", "truefalse", 5,
    "Écho-doppler veineux et MTEV : vrai ou faux ?",
    ["Normal, il n’élimine pas une EP"],
    ["Compressibilité", "Proximale"],
    "Limites",
    "Critère de TVP : incompressibilité de la veine sous la sonde. Une TVP proximale à l’écho-doppler suffit à retenir une MTEV devant une suspicion d’EP. Un écho-doppler normal n’élimine pas une EP ; sa sensibilité est moindre pour les TVP distales et pelviennes.",
    ESC, saisie=vrai_faux("V Une TVP proximale permet de retenir une EP suspectée | Une TVP proximale ne change rien à une EP suspectée",
                          "V Il est moins performant pour les veines pelviennes | Il est plus performant pour les veines pelviennes",
                          "F Le flux Doppler est le critère principal de TVP | L’incompressibilité est le critère principal de TVP")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("mtev-e-riva1", "226-10", "medicaments", "Rivaroxaban : schéma initial", "single", 5,
    "TVP traitée par rivaroxaban : modalité initiale ?",
    ["Dose de charge d’emblée"],
    ["Trois semaines", "Sans HBPM", "Relais"],
    "Modalité",
    "Rivaroxaban et apixaban sont utilisés d’emblée à dose de charge (sans HBPM préalable) ; dabigatran et édoxaban nécessitent 5 jours d’héparine. Les AOD sont recommandés en première intention mais évités en cas d’insuffisance rénale sévère.",
    ESC, saisie=unique("+Dose de charge d’emblée", "Après 5 jours d’HBPM", "Après INR > 2", "Demi-dose initiale")))
C(Carte("mtev-e-cl1", "226-10", "medicaments", "AOD et rein", "single", 4,
    "EP non grave, clairance à 20 mL/min : AOD ?",
    ["Évités"],
    ["Élimination", "Accumulation", "Héparine"],
    "AOD",
    "Les AOD sont évités en cas d’insuffisance rénale sévère (clairance < 30 mL/min, < 15 pour certains) : héparine non fractionnée puis AVK.",
    ESC, saisie=unique("+Évités", "Recommandés", "Dose doublée", "Préférés aux AVK")))
C(Carte("mtev2-e-pres1", "226-11", "seuils", "Compression : pression", "single", 5,
    "Compression veineuse après TVP : classe de pression habituelle ?",
    ["20 à 36 mmHg"],
    ["Bas", "Classe", "Norme française"],
    "Pression",
    "Compression élastique pour les symptômes de TVP : 20 à 36 mmHg selon la norme française (30-40 mmHg dans la norme européenne) ; son effet préventif du syndrome post-thrombotique est discuté depuis l’essai SOX.",
    HAS_COMP, saisie=unique("+20 à 36 mmHg", "5 à 10 mmHg", "60 à 80 mmHg", "100 mmHg")))
C(Carte("mtev2-e-sox1", "226-11", "prises-en-charge", "Essai SOX", "single", 6,
    "Compression après TVP : apport discuté depuis l’essai SOX ?",
    ["Prévention du post-thrombotique"],
    ["Bas", "Placebo", "Séquelles"],
    "Apport",
    "L’essai SOX n’a pas montré de bénéfice des bas de compression pour prévenir le syndrome post-thrombotique ; la compression reste indiquée pour soulager les symptômes.",
    SMV, saisie=unique("+Prévention du post-thrombotique", "Soulagement de la douleur", "Réduction de l’œdème", "Confort de marche")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("mtev-d-prev1", "226-13", "prises-en-charge", "Prévention en médecine", "single", 4,
    "Affection médicale aiguë : critère de thromboprophylaxie ?",
    ["Alitement > 3 jours avec facteur de risque"],
    ["Hospitalisation", "Immobilité"],
    "Indication",
    "La thromboprophylaxie dépend du risque lié à la situation et au patient : chirurgie orthopédique majeure (prothèse de hanche, de genou, fracture de l’extrémité supérieure du fémur), chirurgie carcinologique, hospitalisation pour affection médicale aiguë avec alitement de plus de 3 jours chez un patient à risque, immobilisation du membre inférieur selon le risque, post-partum à risque.",
    ESC, saisie=unique("+Alitement > 3 jours avec facteur de risque", "Consultation aux urgences", "Vol de deux heures", "Hospitalisation de jour")))
C(Carte("mtev-d-prev2", "226-13", "prises-en-charge", "Chirurgie à haut risque", "multi", 5,
    "Situations chirurgicales à haut risque de MTEV ?",
    ["Prothèse de hanche, de genou, fracture du col fémoral"],
    ["Orthopédie", "Prophylaxie"],
    "Risque",
    "Prothèse totale de hanche ou de genou, fracture de l’extrémité supérieure du fémur, chirurgie carcinologique abdomino-pelvienne.",
    ESC, saisie=multiple("+Prothèse totale de hanche", "+Fracture de l’extrémité supérieure du fémur", "+Prothèse totale de genou", "Arthroscopie diagnostique courte", "Exérèse de naevus")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("mtev-b-dur1", "226-14", "prises-en-charge", "Durée après facteur transitoire", "single", 4,
    "EP après chirurgie orthopédique : durée d’anticoagulation ?",
    ["3 mois"],
    ["Transitoire", "Majeur"],
    "Durée",
    "TVP proximale ou EP : 3 mois suffisent si facteur transitoire majeur (chirurgie, immobilisation) ; prolongation (indéfinie) si facteur persistant ou MTEV non provoquée selon le risque hémorragique ; si cancer, au moins 6 mois et prolongée tant que le cancer est actif.",
    ESC, saisie=unique("+3 mois", "6 semaines", "1 an", "À vie")))
C(Carte("mtev-b-dur2", "226-14", "prises-en-charge", "MTEV et cancer", "single", 4,
    "EP sur cancer actif : durée d’anticoagulation ?",
    ["Tant que le cancer est actif"],
    ["Au moins 6 mois", "Évolutif"],
    "Durée",
    "En cas de cancer, l’anticoagulation dure au moins 6 mois et est prolongée tant que le cancer est actif ou traité.",
    SMV, saisie=unique("+Tant que le cancer est actif", "3 mois", "6 semaines", "10 jours")))
C(Carte("mtev-b-dur3", "226-14", "prises-en-charge", "Facteur persistant", "single", 5,
    "EP avec syndrome des antiphospholipides : durée ?",
    ["Prolongée"],
    ["Persistant", "AVK"],
    "Durée",
    "Un facteur de risque persistant majeur (SAPL, récidive non provoquée) justifie une anticoagulation prolongée (AVK dans le SAPL).",
    ESC, saisie=unique("+Prolongée", "3 mois", "6 semaines", "Arrêt à la sortie")))
C(Carte("mtev-b-dur4", "226-14", "prises-en-charge", "TVP non provoquée", "single", 5,
    "TVP proximale non provoquée : durée minimale ?",
    ["Au moins 6 mois"],
    ["Idiopathique", "Récidive"],
    "Durée",
    "MTEV non provoquée : au moins 6 mois, prolongation discutée selon le risque de récidive et hémorragique.",
    SMV, saisie=unique("+Au moins 6 mois", "6 semaines", "10 jours", "3 semaines puis arrêt")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("mtev-r-can1", "226-15", "prises-en-charge", "MTEV et recherche de cancer", "multiple", 5,
    "MTEV non provoquée : recherche de cancer de première intention ?",
    ["Interrogatoire et examen complet", "Toucher rectal et pelvien", "Radiographie thoracique", "Dépistages organisés à jour"],
    ["Signes d’appel", "Occulte"],
    "Bilan",
    "Après une MTEV non provoquée : interrogatoire, examen clinique complet (dont toucher rectal, examen des seins et pelvien), NFS, bilan hépatique, radiographie thoracique, mise à jour des dépistages organisés (mammographie, test immunologique fécal, frottis, PSA selon contexte) ; bilan orienté si signes d’appel ; pas de scanner TAP systématique.",
    HAS_COMP, saisie=multiple("+Interrogatoire et examen complet", "+Toucher rectal et pelvien", "+Radiographie thoracique", "+Dépistages organisés à jour", "TEP-scanner d’emblée", "Marqueurs tumoraux multiples")))
C(Carte("mtev-r-hpt1", "226-17", "complications", "HTP post-embolique", "single", 5,
    "Dyspnée persistante 3 mois après une EP : examen de dépistage ?",
    ["Échocardiographie"],
    ["Pulmonaire", "Chronique"],
    "Avant l’arrêt",
    "Devant une dyspnée persistante après une EP : rechercher une hypertension pulmonaire thromboembolique chronique (HTP-TEC) par échographie cardiaque, puis scintigraphie de ventilation-perfusion ; avant d’arrêter l’anticoagulation.",
    ESC, saisie=unique("+Échocardiographie", "Écho-doppler veineux", "D-dimères", "EFR seules")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("mtev-t-ltc1", "226-16", "complications", "Complications tardives de la MTEV", "match", 4,
    "Complication tardive : caractéristique ?",
    ["Appariement"],
    ["Long terme", "Fréquence"],
    "Complications",
    "Syndrome post-thrombotique : 20 à 50 % après TVP proximale, lourdeur, œdème, troubles trophiques, ulcère. HTP thromboembolique chronique : quelques pour cent après EP, diagnostic par scintigraphie de ventilation-perfusion puis cathétérisme droit, traitement possible par endartériectomie.",
    ESC, saisie=appariement(("Syndrome post-thrombotique", "20 à 50 % après TVP"), ("HTP thromboembolique", "Quelques % après EP"), ("Endartériectomie", "HTP thromboembolique"))))
C(Carte("mtev-t-ltc2", "226-16", "imagerie", "Dépistage de l’HTP post-embolique", "single", 4,
    "Dyspnée persistante après EP : examen de dépistage ?",
    ["Scintigraphie de ventilation-perfusion"],
    ["Cathétérisme", "3 mois"],
    "Diagnostic",
    "Dyspnée persistante à 3 mois d’une EP : échocardiographie puis scintigraphie de ventilation-perfusion (meilleur examen de dépistage), confirmation par cathétérisme droit.",
    ESC, saisie=unique("+Scintigraphie de ventilation-perfusion", "Radiographie thoracique de face et profil", "D-dimères", "Spirométrie")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("mtev-i-def1", "226-01", "maladies", "EP à haut risque", "unique", 4,
    "Embolie pulmonaire à haut risque : critère ?",
    ["Instabilité hémodynamique"],
    ["Choc", "Mortalité"],
    "Gravité",
    "EP à haut risque : instabilité hémodynamique (arrêt cardiaque, choc, PAS < 90 mmHg ou hypotension persistante). Risque intermédiaire : sPESI ≥ 1, dysfonction VD ou troponine élevée. Faible risque : sPESI 0, sans dysfonction VD.",
    ESC, saisie=unique("+Instabilité hémodynamique", "Troponine élevée isolée", "Dysfonction VD isolée", "Thrombus proximal bilatéral")))
C(Carte("mtev-i-tvs1", "226-18", "prises-en-charge", "Thrombose veineuse superficielle", "multiple", 4,
    "TVS sur veine saine : conduite ?",
    ["Écho-doppler veineux", "Rechercher une cause", "Anticoagulation si ≥ 5 cm de long", "Recherche d’une TVP associée"],
    ["Cancer", "Behçet"],
    "TVS",
    "TVS : écho-doppler pour mesurer l’étendue et rechercher une TVP associée. TVS ≥ 5 cm à plus de 3 cm de la jonction : fondaparinux 2,5 mg 45 jours. TVS sur veine saine : rechercher une cause (cancer, thrombophilie, maladie de Behçet, Buerger).",
    ESC, saisie=multiple("+Écho-doppler veineux", "+Rechercher une cause", "+Anticoagulation si ≥ 5 cm de long", "+Recherche d’une TVP associée", "Antibiothérapie d’emblée", "Simple AINS sans exploration")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("mtev-l-vir1", "226-03", "mecanismes", "Triade de Virchow", "match", 3,
    "Composante de la triade et exemple : appariez.",
    ["Appariement"],
    ["Thrombose", "Veine"],
    "Triade",
    "La thrombose veineuse résulte de la triade de Virchow : stase (alitement, plâtre, voyage), lésion pariétale (cathéter, chirurgie), hypercoagulabilité, héréditaire (facteur V Leiden avec résistance à la protéine C activée, mutation de la prothrombine, déficits en antithrombine, protéine C ou S) ou acquise (œstrogènes, grossesse, cancer, SAPL).",
    ESC, saisie=appariement(("Stase", "Immobilisation plâtrée"), ("Lésion pariétale", "Cathéter veineux"), ("Hypercoagulabilité héréditaire", "Facteur V Leiden"), ("Hypercoagulabilité acquise", "Œstrogènes"))))
C(Carte("mtev-l-vir2", "226-03", "etiologies", "Facteur V Leiden", "unique", 3,
    "Facteur V Leiden : mécanisme ?",
    ["Résistance à la protéine C activée"],
    ["Thrombophilie", "Héréditaire"],
    "Mécanisme",
    "La mutation facteur V Leiden rend le facteur V résistant à son inactivation par la protéine C activée : c’est la thrombophilie héréditaire la plus fréquente.",
    SMV, saisie=unique("+Résistance à la protéine C activée", "Déficit en antithrombine", "Excès de prothrombine", "Anticorps antiphospholipides de type lupique acquis")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("mtev-p-fdr1", "226-02", "biologie", "Bilan de thrombophilie", "unique", 3,
    "Bilan de thrombophilie : situation où il se discute ?",
    ["MTEV non provoquée du sujet jeune"],
    ["Coagulation", "Hérédité"],
    "Indications",
    "Le bilan de thrombophilie n’est pas réalisé chez chaque patient ; il se discute après une MTEV non provoquée du sujet jeune, surtout avec antécédents familiaux.",
    ESC, saisie=unique("+MTEV non provoquée du sujet jeune", "Thrombose après une chirurgie de hanche", "Embolie sous chimiothérapie", "Phlébite d’un patient de 85 ans plâtré")))
C(Carte("mtev-p-fdr2", "226-02", "biologie", "Recherche de cancer après MTEV", "multiple", 4,
    "MTEV non provoquée : recherche de cancer recommandée ?",
    ["Examen clinique", "Biologie simple", "Dépistages selon l’âge"],
    ["Coagulation", "Néoplasie"],
    "Bilan",
    "Après une MTEV non provoquée : examen clinique, biologie simple (NFS, calcémie, bilan hépatique), radiographie thoracique et dépistages recommandés selon l’âge ; pas de scanner corps entier systématique.",
    HAS_COMP, saisie=multiple("+Examen clinique", "+Biologie simple", "+Dépistages selon l’âge", "TEP-scanner corps entier", "Panel de marqueurs tumoraux sériques")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("mtev-n2-hr1", "226-05", "prises-en-charge", "Embolie pulmonaire à haut risque", "order", 4,
    "EP suspectée en état de choc : ordonnez la démarche.",
    ["Ordre"],
    ["Choc", "Poumon"],
    "Haut risque",
    "Choc ou hypotension : échocardiographie au lit (dysfonction VD) si l’angioscanner n’est pas immédiatement accessible ou si le patient est intransportable → héparine non fractionnée → thrombolyse (altéplase). Si contre-indication ou échec : embolectomie chirurgicale ou traitement percutané.",
    ESC, saisie=ordre("Échocardiographie au lit", "Héparine non fractionnée", "Thrombolyse par altéplase", "Embolectomie si échec")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("mtev-q2-img1", "226-08", "imagerie", "Imagerie de l’EP", "truefalse", 3,
    "Imagerie de l’embolie pulmonaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Imagerie"],
    "Imagerie",
    "Angioscanner : lacune endoluminale ; limites : insuffisance rénale, allergie à l’iode, irradiation. Scintigraphie de ventilation-perfusion : alternative (irradiation mammaire moindre). Grossesse : l’écho-doppler veineux des membres inférieurs est réalisé d’abord ; si TVP, le diagnostic est retenu sans irradiation ; sinon l’angioscanner reste possible.",
    ESC, saisie=vrai_faux("V Grossesse : doppler veineux d’abord | Grossesse : angioscanner d’emblée", "V Lacune endoluminale | Hyperdensité spontanée", "V Scintigraphie : alternative | Scintigraphie : contre-indiquée en cas d’allergie à l’iode")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("mtev-u2-dur1", "226-14", "prises-en-charge", "Durée de l’anticoagulation", "match", 3,
    "Associer chaque contexte de TVP proximale ou d’EP à la durée d’anticoagulation.",
    ["Appariement"],
    ["Thrombose", "Embolie"],
    "Durée",
    "3 mois suffisent si facteur transitoire majeur (chirurgie, immobilisation). Un facteur de risque persistant majeur (cancer actif, SAPL) : traitement prolongé tant qu’il persiste. Première MTEV non provoquée : au moins 6 mois, prolongation discutée ; récidive non provoquée : traitement prolongé.",
    ESC, saisie=appariement(("Après chirurgie", "3 mois"), ("Cancer actif", "Tant que le cancer est actif"), ("Récidive non provoquée", "Prolongée sans terme fixé"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("mtev-w2-htp1", "226-17", "complications", "HTP thromboembolique chronique", "order", 3,
    "Dyspnée persistante après une EP : ordonner le dépistage d’HTP-TEC.",
    ["Ordre"],
    ["Embolie", "Dyspnée"],
    "Dépistage",
    "Devant une dyspnée persistante après une EP (à 3-6 mois d’anticoagulation), avant d’arrêter l’anticoagulation : dépister une hypertension pulmonaire thromboembolique chronique par échographie cardiaque, puis scintigraphie de ventilation-perfusion (défauts de perfusion persistants), puis cathétérisme cardiaque droit et avis en centre expert.",
    ESC, saisie=ordre("Échographie cardiaque", "Scintigraphie ventilation-perfusion", "Cathétérisme cardiaque droit")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("mtev-z2-k1", "226-02", "imagerie", "Recherche de cancer après MTEV non provoquée", "truefalse", 2,
    "MTEV non provoquée : recherche de cancer, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thrombose", "Tumeur"],
    "Bilan",
    "MTEV non provoquée : examen clinique complet, biologie usuelle, radiographie thoracique, dépistages recommandés selon l’âge ; pas de scanner corps entier systématique. Le bilan de thrombophilie n’est pas réalisé chez chaque patient : discuté chez le sujet jeune, en cas d’antécédents familiaux ou de localisation inhabituelle.",
    ESC, saisie=vrai_faux("V Dépistages selon l’âge | Scanner corps entier de routine", "V Examen clinique complet | Examen clinique sans intérêt", "V Thrombophilie si localisation inhabituelle | Thrombophilie chez chaque patient")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("mtev-a3-hes1", "226-09", "scores", "EP : sortie précoce", "truefalse", 2,
    "EP à faible risque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Embolie", "Ambulatoire"],
    "Faible",
    "Le sPESI à 0 ou la règle d’Hestia négative identifient une EP à faible risque éligible à une sortie précoce, après une courte hospitalisation, avec un traitement bien conduit et un entourage ; sans dysfonction VD ni élévation de troponine. L’EP à haut risque est définie par une instabilité hémodynamique (PAS < 90 mmHg).",
    ESC, saisie=vrai_faux("V sPESI à 0 | sPESI ≥ 2", "V Hestia négative | Hestia positive", "V Instabilité = haut risque | Instabilité = risque intermédiaire")))
C(Carte("mtev-a3-dab1", "226-10", "medicaments", "AOD nécessitant une héparine initiale", "multiple", 3,
    "MTEV : AOD nécessitant 5 jours d’héparine au préalable ?",
    ["Dabigatran", "Édoxaban"],
    ["Thrombose", "Relais"],
    "Héparine",
    "Les AOD sont recommandés en première intention en l’absence de cancer actif et d’insuffisance rénale sévère ; rivaroxaban et apixaban d’emblée avec dose de charge ; dabigatran et édoxaban nécessitent 5 jours d’héparine préalable.",
    ESC, saisie=multiple("+Dabigatran", "+Édoxaban", "Rivaroxaban", "Apixaban")))
C(Carte("mtev-a3-ctr1", "226-12", "medicaments", "Contraception après MTEV", "multiple", 2,
    "Antécédent de MTEV : contraceptions contre-indiquées ?",
    ["Patch transdermique", "Anneau vaginal", "Acétate de cyprotérone"],
    ["Thrombose", "Œstrogène"],
    "Interdites",
    "Après MTEV : contre-indication des contraceptions contenant un œstrogène, quelle que soit la voie (pilule, anneau, patch transdermique), et de l’acétate de cyprotérone ; DIU au cuivre ou au lévonorgestrel, implant et microprogestatifs restent possibles.",
    HAS_COMP, saisie=multiple("+Patch transdermique", "+Anneau vaginal", "+Acétate de cyprotérone", "DIU au lévonorgestrel", "Implant à l’étonogestrel")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("mtev-b3-dist1", "226-07", "imagerie", "Écho-doppler : limites", "truefalse", 2,
    "Écho-doppler veineux : critère et limites, vrai ou faux ?",
    ["Vrai/Faux"],
    ["TVP", "Doppler"],
    "Limites",
    "Le critère diagnostique de TVP est l’incompressibilité de la veine sous la sonde ; sensibilité excellente pour les TVP proximales, moindre pour les TVP distales (moins bien explorées) ; une TVP proximale chez un patient suspect d’EP permet de retenir la maladie thromboembolique ; un doppler normal n’élimine pas une EP.",
    SMV, saisie=vrai_faux("V Moins sensible pour les TVP distales | Plus sensible pour les TVP distales", "V Critère : incompressibilité veineuse | Critère : flux accéléré", "V Normal, il n’élimine pas une EP | Normal, il élimine une EP")))
C(Carte("mtev-b3-sign1", "226-04", "signes", "TVP : signes cliniques", "multiple", 2,
    "Thrombose veineuse profonde du mollet : signes cliniques ?",
    ["Œdème unilatéral", "Douleur du mollet", "Dilatation veineuse superficielle"],
    ["TVP", "Jambe"],
    "Clinique",
    "TVP : douleur du mollet, œdème unilatéral, augmentation de chaleur, dilatation veineuse superficielle ; les signes sont peu spécifiques, d’où le score de probabilité clinique (Wells), les D-dimères si probabilité non forte et l’écho-doppler (incompressibilité de la veine).",
    HAS_COMP, saisie=multiple("+Œdème unilatéral", "+Douleur du mollet", "+Dilatation veineuse superficielle", "Abolition des pouls distaux", "Pâleur et froideur du pied")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("mtev-d3-htp1", "226-17", "complications", "HTP thromboembolique chronique", "unique", 2,
    "Dyspnée persistante après EP, écho évocatrice d’HTP : examen suivant ?",
    ["Scintigraphie de ventilation-perfusion"],
    ["Embolie", "Poumon"],
    "Examen",
    "Avant d’arrêter l’anticoagulation après une EP, rechercher une dyspnée persistante faisant craindre une hypertension pulmonaire thromboembolique chronique (HTP-TEC, ≈ 3 %) : échocardiographie de dépistage, puis scintigraphie pulmonaire de ventilation-perfusion (examen de référence : défects persistants), cathétérisme cardiaque droit de confirmation, avis de centre expert (endartériectomie pulmonaire).",
    ESC, saisie=unique("+Scintigraphie de ventilation-perfusion", "Épreuves fonctionnelles respiratoires avec DLCO", "Dosage des D-dimères", "Écho-Doppler veineux des membres inférieurs")))
C(Carte("mtev-d3-kc1", "226-15", "etiologies", "MTEV et cancer", "truefalse", 2,
    "Cancer occulte après MTEV non provoquée : bilan, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thrombose", "Cancer"],
    "Cancer",
    "MTEV non provoquée : recherche de cancer limitée : interrogatoire et examen clinique complets (dont touchers pelviens selon le contexte), NFS, plaquettes, bilan hépatique, calcémie, radiographie thoracique, dépistages organisés à jour (sein, col, côlon, PSA selon l’âge) ; scanner thoraco-abdomino-pelvien non systématique (pas de bénéfice démontré).",
    ESC, saisie=vrai_faux("V Examen clinique complet | Examen clinique non requis", "V Dépistages organisés à jour | Dépistages organisés inutiles", "F Scanner TAP en première ligne | Scanner TAP non systématique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("mtev-e3-spt1", "226-16", "complications", "Syndrome post-thrombotique : signes", "multiple", 2,
    "Syndrome post-thrombotique : signes cliniques ?",
    ["Œdème de jambe", "Dermite ocre", "Ulcère veineux"],
    ["Membre", "Veine"],
    "Signes",
    "Complications tardives de la MTEV : syndrome post-thrombotique (lourdeur, œdème, varices secondaires, dermite ocre, ulcère veineux ; score de Villalta), HTAP thromboembolique chronique (dyspnée persistante après EP : scintigraphie de ventilation-perfusion), récidive.",
    ESC, saisie=multiple("+Œdème de jambe", "+Dermite ocre", "+Ulcère veineux", "Claudication intermittente", "Nécrose sèche des orteils")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("mtev-g3-thr1", "226-09", "prises-en-charge", "EP à haut risque : traitement", "unique", 2,
    "EP avec choc : traitement de reperfusion ?",
    ["Thrombolyse systémique"],
    ["Poumon", "Choc"],
    "Reperfusion",
    "Embolie pulmonaire à haut risque (choc, PAS < 90 mmHg persistante) : héparine non fractionnée IV puis thrombolyse systémique (altéplase) en l’absence de contre-indication ; si contre-indication ou échec : embolectomie chirurgicale ou traitement percutané ; risque intermédiaire-élevé : surveillance en soins intensifs.",
    ESC, saisie=unique("+Thrombolyse systémique", "AOD per os", "Filtre cave d’emblée", "Contention veineuse et surveillance")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("mtev-j3-htp1", "226-17", "complications", "Avant d’arrêter l’anticoagulation après EP", "truefalse", 2,
    "Avant d’arrêter l’anticoagulation après une EP : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Caillot"],
    "HTP-TEC",
    "Avant d’arrêter l’anticoagulation après une EP (à 3-6 mois), rechercher une dyspnée persistante faisant craindre une hypertension pulmonaire thromboembolique chronique, à dépister par échographie cardiaque ; la scintigraphie de ventilation-perfusion est l’examen de référence (défects persistants) ; avis en centre expert.",
    ESC, saisie=vrai_faux("V Rechercher une dyspnée persistante | Ignorer une dyspnée persistante", "V Scintigraphie de ventilation-perfusion de référence | Radiographie thoracique de référence", "F Échocardiographie sans intérêt | Échocardiographie de dépistage")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("mtev-k3-haut1", "226-05", "imagerie", "EP à haut risque : démarche", "truefalse", 3,
    "Embolie pulmonaire à haut risque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Choc", "Poumon"],
    "Haut risque",
    "EP à haut risque (choc, hypotension) : angioscanner si possible ; si l’angioscanner n’est pas immédiatement accessible, une échocardiographie au lit montrant une dilatation ou une dysfonction du ventricule droit suffit pour décider d’une thrombolyse ; si contre-indication : traitement percutané, sinon embolectomie chirurgicale.",
    ESC, saisie=vrai_faux("V Échographie au lit suffisante si angioscanner impossible | Échographie au lit peu utile dans l’EP grave", "V Thrombolyse en cas de choc | Thrombolyse contre-indiquée en cas de choc", "F D-dimères avant la décision | D-dimères inutiles en cas de choc")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("mtev-m3-gr1", "226-09", "scores", "Embolie pulmonaire : gravité", "truefalse", 2,
    "Gravité d’une embolie pulmonaire et sortie précoce : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Caillot"],
    "Gravité",
    "EP à haut risque : PAS < 90 mmHg persistante ou choc : thrombolyse ; signes d’insuffisance cardiaque droite (turgescence jugulaire), dysfonction VD et élévation de troponine : risque intermédiaire ; un score sPESI à 0 ou la règle d’Hestia négative identifient une EP à faible risque éligible à une sortie précoce (sans dysfonction VD ni élévation de troponine), après une courte hospitalisation, avec un traitement bien conduit et un suivi organisé.",
    ESC, saisie=vrai_faux("V PAS < 90 mmHg persistante : thrombolyse | PAS < 90 mmHg persistante : traitement ambulatoire", "V sPESI à 0 : sortie précoce possible | sPESI à 0 : réanimation", "F Hestia positive : sortie précoce | Hestia négative : sortie précoce")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("mtev-s3-alt1", "226-05", "prises-en-charge", "EP à haut risque : si thrombolyse impossible", "multiple", 2,
    "EP à haut risque, thrombolyse contre-indiquée : alternatives ?",
    ["Embolectomie chirurgicale", "Traitement percutané par cathéter"],
    ["Embolie", "Choc"],
    "Reperfusion",
    "EP à haut risque (choc) : héparine non fractionnée dès la suspicion, angioscanner ou, si l’angioscanner n’est pas immédiatement accessible, échocardiographie au lit qui montre une dysfonction VD ; reperfusion par thrombolyse systémique, sinon embolectomie chirurgicale ou traitement percutané.",
    ESC, saisie=multiple("+Embolectomie chirurgicale", "+Traitement percutané par cathéter", "Filtre cave seul", "AOD per os")))
C(Carte("mtev-s3-pesi1", "226-09", "scores", "EP : score pronostique", "unique", 2,
    "Embolie pulmonaire : score clinique pronostique ?",
    ["sPESI"],
    ["Embolie", "Pronostic"],
    "Score",
    "Gravité d’une EP : haut risque si choc ou PAS < 90 mmHg persistante ; sinon score sPESI, dysfonction VD et troponine ; EP à faible risque (sPESI 0, sans dysfonction VD ni élévation de troponine) : traitement ambulatoire ou sortie après une courte hospitalisation, avec un traitement bien conduit ; signes d’insuffisance cardiaque droite = gravité.",
    ESC, saisie=unique("+sPESI", "Wells", "Genève", "CHA₂DS₂-VA")))
C(Carte("mtev-s3-aod1", "226-10", "medicaments", "AOD dans la MTEV : contre-indications", "multiple", 2,
    "AOD dans la MTEV : situations où ils sont évités ?",
    ["Insuffisance rénale sévère", "Grossesse", "SAPL triple positif"],
    ["Anticoagulant", "Thrombose"],
    "Contre-indications",
    "Traitement d’une TVP ou EP non grave : les AOD (apixaban, rivaroxaban) sont recommandés en première intention mais évités en cas d’insuffisance rénale sévère, de grossesse et allaitement, de SAPL triple positif, d’interactions médicamenteuses majeures ; dans le cancer actif, HBPM ou AOD selon le risque hémorragique (prudence si cancer digestif).",
    ESC, saisie=multiple("+Insuffisance rénale sévère", "+Grossesse", "+SAPL triple positif", "Âge > 75 ans", "Obésité modérée")))
C(Carte("mtev-s3-con1", "226-12", "medicaments", "Après MTEV : contraceptions possibles", "multiple", 2,
    "Antécédent de MTEV : contraceptions possibles ?",
    ["DIU au cuivre", "DIU au lévonorgestrel", "Microprogestatif"],
    ["Contraception", "Thrombose"],
    "Contraception",
    "Après une MTEV : contre-indication des contraceptions contenant un œstrogène quelle que soit la voie (pilule, patch, anneau) ; DIU au cuivre, DIU au lévonorgestrel, implant et microprogestatifs restent possibles.",
    HAS_COMP, saisie=multiple("+DIU au cuivre", "+DIU au lévonorgestrel", "+Microprogestatif", "Anneau vaginal œstroprogestatif", "Patch œstroprogestatif")))
C(Carte("mtev-s3-pla1", "226-13", "prises-en-charge", "Plâtre : prévention de la MTEV", "unique", 2,
    "Immobilisation plâtrée du membre inférieur : prévention de la MTEV ?",
    ["Selon le risque individuel"],
    ["Plâtre", "Thrombose"],
    "Prévention",
    "Situations nécessitant une prévention de la MTEV : chirurgie à haut risque (prothèse de hanche ou de genou, chirurgie carcinologique), affection médicale aiguë avec mobilité réduite (insuffisance cardiaque, infection), immobilisation du membre inférieur selon le risque individuel, post-partum à risque ; une thromboprophylaxie par HBPM est alors justifiée.",
    ESC, saisie=unique("+Selon le risque individuel", "Aspirine seule pour tous les patients", "Jamais", "Toujours pendant 6 mois")))
C(Carte("mtev-s3-dd1", "226-06", "biologie", "D-dimères : quand ne pas doser", "unique", 2,
    "Suspicion d’EP : probabilité clinique où les D-dimères ne doivent pas être dosés ?",
    ["Forte"],
    ["Embolie", "Biologie"],
    "Indication",
    "D-dimères : à doser seulement si la probabilité clinique est faible ou intermédiaire (ou EP peu probable), avec seuil ajusté à l’âge après 50 ans ; s’ils sont négatifs, leur valeur prédictive négative reste utile ; si la probabilité est forte, on fait d’emblée l’imagerie (angioscanner ou la scintigraphie de ventilation/perfusion) ; peu utiles chez le patient hospitalisé, en cas de cancer ou chez la femme enceinte.",
    ESC, saisie=unique("+Forte", "Faible", "Intermédiaire", "Non évaluée chez un sujet jeune")))
C(Carte("mtev-s3-inc1", "226-07", "imagerie", "Écho-Doppler : critère de TVP", "unique", 2,
    "Écho-Doppler veineux : critère diagnostique d’une TVP ?",
    ["Veine incompressible sous la sonde"],
    ["Veine", "Doppler"],
    "Critère",
    "Écho-Doppler veineux : examen de première intention devant une suspicion de TVP ; le critère diagnostique de TVP est l’incompressibilité de la veine sous la sonde ; sensibilité excellente pour les TVP proximales, veines distales moins bien explorées ; une TVP proximale chez un patient suspect d’EP confirme la MTEV.",
    SMV, saisie=unique("+Veine incompressible sous la sonde", "Accélération du flux veineux au Doppler", "Dilatation de la veine sans autre anomalie", "Reflux veineux à la manœuvre de Valsalva")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("mtev-ov1-acc", "226-10", "prises-en-charge", "EP non grave : traitement", "unique", 3,
    "Embolie pulmonaire confirmée à faible risque, sans contre-indication : traitement ?",
    ["Anticoagulation curative"],
    ["AOD", "Ambulatoire"],
    "Hémodynamique stable",
    "Embolie pulmonaire non grave : anticoagulation curative immédiate (AOD, apixaban ou rivaroxaban d’emblée, ou HBPM avec relais par AVK), prise en charge ambulatoire possible si sPESI à 0 sans critère d’exclusion ; thrombolyse réservée à l’EP à haut risque (choc) ; filtre cave seulement si les anticoagulants sont contre-indiqués.",
    ESC, saisie=unique("+Anticoagulation curative", "Thrombolyse intraveineuse", "Filtre cave", "Embolectomie chirurgicale")))
C(Carte("mtev-ov1-scin", "226-08", "imagerie", "Suspicion d’EP et insuffisance rénale", "unique", 3,
    "Suspicion d’embolie pulmonaire, clairance de la créatinine à 20 mL/min : imagerie ?",
    ["Scintigraphie pulmonaire"],
    ["Ventilation-perfusion", "Sans contraste iodé"],
    "Alternative",
    "Embolie pulmonaire suspectée chez un patient ayant une insuffisance rénale sévère ou une allergie aux produits de contraste iodés : scintigraphie pulmonaire de ventilation-perfusion, après un écho-Doppler veineux des membres inférieurs (une TVP proximale suffit au diagnostic) ; l’angioscanner thoracique reste l’examen de référence dans les autres cas.",
    ESC, saisie=unique("+Scintigraphie pulmonaire", "Angioscanner thoracique", "IRM thoracique", "Radiographie thoracique")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("mtev-ov4-dd1", "226-06", "seuils", "D-dimères ajustés à l’âge", "unique", 7,
    "{80-89} ans, probabilité d’EP non forte, D-dimères à {550-780} µg/L : conduite ?",
    ["EP exclue"],
    ["Seuil ajusté", "Âge × 10"],
    "Âge × 10 µg/L",
    "Après 50 ans, le seuil des D-dimères est ajusté à l’âge (âge × 10 µg/L) : entre 80 et 89 ans, il va de 800 à 890 µg/L. Une probabilité clinique non forte avec des D-dimères sous ce seuil élimine l’EP sans imagerie. En cas de probabilité forte, on ne dose pas les D-dimères : angioscanner d’emblée.",
    ESC, saisie=unique("+EP exclue", "Angioscanner thoracique", "Écho-doppler veineux", "Scintigraphie pulmonaire")))
C(Carte("mtev-ov4-int1", "226-09", "scores", "EP : risque intermédiaire élevé", "unique", 6,
    "EP, PA normale, sPESI à 1, VD dilaté, troponine positive : risque ?",
    ["Intermédiaire élevé"],
    ["sPESI", "VD et troponine"],
    "VD dilaté et troponine",
    "Classification ESC de l’EP : haut risque = choc ou hypotension persistante. Sans instabilité, sPESI ≥ 1 = risque intermédiaire, élevé si dysfonction VD et troponine positive (surveillance en soins intensifs, thrombolyse de sauvetage si dégradation), faible si un seul ou aucun des deux. sPESI à 0 = faible risque, traitement ambulatoire possible.",
    ESC, saisie=unique("+Intermédiaire élevé", "Intermédiaire faible", "Faible risque", "Haut risque")))
C(Carte("mtev-ov4-amb1", "226-09", "prises-en-charge", "EP à faible risque : ambulatoire", "unique", 6,
    "EP, sPESI à 0, VD normal, entourage présent : prise en charge ?",
    ["Traitement ambulatoire"],
    ["sPESI à 0", "Critères de Hestia"],
    "Faible risque",
    "EP à faible risque (sPESI à 0, pas de dysfonction VD, aucun critère de Hestia) chez un patient entouré, observant, sans risque hémorragique : traitement ambulatoire ou sortie précoce sous AOD, avec consultation de contrôle rapprochée. Hospitalisation si sPESI ≥ 1, insuffisance rénale sévère, besoin d’oxygène, douleur nécessitant de la morphine ou contexte social défavorable.",
    ESC, saisie=unique("+Traitement ambulatoire", "Hospitalisation conventionnelle", "Hospitalisation en soins intensifs", "Thrombolyse intraveineuse")))
C(Carte("mtev-ov4-prox1", "226-01", "maladies", "TVP poplitée : proximale", "unique", 6,
    "Mollet {droit|gauche} gonflé, thrombose poplitée à l’écho-doppler : type ?",
    ["TVP proximale"],
    ["Niveau anatomique", "Poplitée et au-dessus"],
    "Veine poplitée",
    "TVP proximale : thrombose de la veine poplitée ou au-dessus (fémorale, iliaque, cave), risque embolique élevé, anticoagulation curative d’au moins 3 mois. TVP distale : veines sous-poplitées (tibiales, fibulaires, musculaires). Thrombose veineuse superficielle : réseau saphène.",
    SMV, saisie=unique("+TVP proximale", "TVP distale", "Thrombose veineuse superficielle", "Phlegmatia cærulea dolens")))
C(Carte("mtev-ov4-tvs1", "226-18", "prises-en-charge", "TVS loin de la crosse : traitement", "unique", 6,
    "TVS saphène {6-9} cm, à {5-8} cm de la crosse : traitement ?",
    ["Fondaparinux 45 jours"],
    ["Plus de 3 cm de la jonction", "Au moins 5 cm de long"],
    "Dose préventive",
    "Thrombose veineuse superficielle d’au moins 5 cm, à plus de 3 cm de la jonction saphéno-fémorale : fondaparinux 2,5 mg/j pendant 45 jours, après écho-doppler éliminant une TVP associée. À 3 cm ou moins de la jonction : anticoagulation curative 3 mois comme une TVP proximale. Compression possible pour les symptômes.",
    SMV, saisie=unique("+Fondaparinux 45 jours", "Anticoagulation curative 3 mois", "AINS", "Crossectomie")))
C(Carte("mtev-ov4-preg1", "226-10", "medicaments", "MTEV et grossesse : anticoagulant", "unique", 6,
    "Grossesse de {12-30} SA, {TVP proximale|EP non grave} : anticoagulant ?",
    ["HBPM"],
    ["Ne passe pas le placenta", "AOD et AVK contre-indiqués"],
    "Grossesse",
    "MTEV pendant la grossesse : HBPM à dose curative adaptée au poids pendant toute la grossesse et au moins 6 semaines après l’accouchement (au moins 3 mois au total). Les AVK (tératogènes, risque hémorragique fœtal) et les AOD (passage placentaire) sont contre-indiqués ; les AVK redeviennent possibles en post-partum, y compris pendant l’allaitement.",
    ESC, saisie=unique("+HBPM", "Apixaban", "Rivaroxaban", "AVK")))
C(Carte("mtev-ov4-proph1", "226-13", "prises-en-charge", "Prophylaxie en médecine", "unique", 7,
    "{76-90} ans, pneumonie, alitement prévu {4-7} jours : thromboprophylaxie ?",
    ["HBPM à dose préventive"],
    ["Affection médicale aiguë", "Alitement > 3 jours"],
    "Âge > 75 ans",
    "Prévention en médecine : patient de plus de 40 ans hospitalisé plus de 3 jours pour une affection aiguë (insuffisance cardiaque ou respiratoire décompensée, infection, maladie inflammatoire) avec un facteur de risque (âge > 75 ans, cancer, antécédent de MTEV, obésité…) : HBPM ou fondaparinux à dose préventive, compression si anticoagulant contre-indiqué. L’aspirine n’est pas une prophylaxie de la MTEV en médecine.",
    SMV, saisie=unique("+HBPM à dose préventive", "Aspirine faible dose", "Anticoagulation curative", "Abstention de prophylaxie")))
C(Carte("mtev-ov4-ctr1", "226-12", "prises-en-charge", "Après MTEV et règles abondantes : contraception", "unique", 7,
    "Antécédent de TVP, règles abondantes : contraception la plus adaptée ?",
    ["DIU au lévonorgestrel"],
    ["Progestatif local", "Diminue les saignements"],
    "Règles abondantes",
    "Après une MTEV, les œstrogènes sont contre-indiqués quelle que soit la voie (pilule combinée, patch, anneau), ainsi que les macroprogestatifs. Restent possibles : DIU au cuivre, DIU au lévonorgestrel, microprogestatif, implant. En cas de règles abondantes, le DIU au lévonorgestrel est préféré car il les réduit, alors que le DIU au cuivre tend à les augmenter.",
    HAS_COMP, saisie=unique("+DIU au lévonorgestrel", "DIU au cuivre", "Anneau vaginal", "Patch œstroprogestatif")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-226-01", "226-01", "maladies", "Thrombose veineuse", "unique", 5,
    "Phlébite du confluent sous-clavier après effort chez un sportif : syndrome ?",
    ["Paget-Schrœtter"],
    ["Défilé thoraco-brachial", "Bras gonflé"],
    "Diagnostic",
    "Thrombose du membre supérieur par compression du défilé costo-claviculaire.",
    ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf"), saisie=unique("+Paget-Schrœtter", "Raynaud", "Budd-Chiari", "May-Thurner")))
C(Carte("v70-226-02", "226-04", "signes", "Thrombose veineuse", "unique", 5,
    "Phlébite : œdème du mollet, différence de circonférence significative ?",
    ["> 3 cm"],
    ["Score de Wells", "10 cm sous la tubérosité"],
    "Seuil",
    "Critère de Wells : > 3 cm par rapport au côté sain.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+> 3 cm", "> 1 mm", "> 5 mm", "> 20 cm")))
C(Carte("v70-226-03", "226-04", "biologie", "Thrombose veineuse", "unique", 5,
    "D-dimères : seuil ajusté après 50 ans ?",
    ["Âge × 10 µg/L"],
    ["Probabilité non forte", "Sujet âgé"],
    "Biologie",
    "Seuil ajusté = âge × 10 au-delà de 50 ans, probabilité faible ou intermédiaire.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Âge × 10 µg/L", "Âge × 2 µg/L", "500 à tout âge", "Âge + 100 µg/L")))
C(Carte("v70-226-04", "226-04", "scores", "Embolie pulmonaire", "unique", 5,
    "Règle PERC : à quoi sert-elle ?",
    ["Éviter les D-dimères"],
    ["Huit critères", "Probabilité faible"],
    "Évaluation",
    "Probabilité clinique très faible et 8 critères négatifs : pas d’examen.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Éviter les D-dimères", "Choisir l’anticoagulant", "Dater l’embolie", "Prédire la récidive")))
C(Carte("v70-226-05", "226-05", "medicaments", "Embolie pulmonaire", "unique", 5,
    "EP à haut risque : contre-indication absolue de la thrombolyse ?",
    ["AVC hémorragique ancien"],
    ["Chirurgie récente aussi", "Embolectomie"],
    "Pharmacologie",
    "AVC hémorragique, tumeur cérébrale, chirurgie récente : embolectomie ou cathéter.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+AVC hémorragique ancien", "Âge de 65 ans", "HTA équilibrée ancienne", "HTA traitée")))
C(Carte("v70-226-06", "226-07", "imagerie", "Thrombose veineuse", "unique", 5,
    "Écho-Doppler douteux au mollet : conduite ?",
    ["Contrôle à une semaine"],
    ["Sans extension proximale", "Répéter"],
    "Imagerie",
    "Contrôle à 5-7 jours si doute et D-dimères positifs.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Contrôle à une semaine", "IRM en urgence", "Arrêt du bilan", "Anticoagulant à vie")))
C(Carte("v70-226-07", "226-07", "imagerie", "Thrombose veineuse", "unique", 5,
    "Avantage du doppler des 4 points dans la suspicion d’EP ?",
    ["Évite l’irradiation"],
    ["Fémorales et poplitées", "Femme enceinte"],
    "Imagerie",
    "TVP proximale trouvée : traiter sans angioscanner.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Évite l’irradiation", "Voit le cœur droit", "Dose la troponine", "Mesure la PaO₂")))
C(Carte("v70-226-08", "226-08", "imagerie", "Embolie pulmonaire", "unique", 5,
    "Radio de thorax dans l’EP : résultat le plus trompeur ?",
    ["Normale"],
    ["Une fois sur quatre", "Discordance"],
    "Imagerie",
    "Souvent normale ou peu parlante : atélectasie, coupole surélevée, épanchement.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Normale", "Pneumothorax", "Fracture", "Goitre")))
C(Carte("v70-226-09", "226-11", "medicaments", "Thrombose veineuse", "unique", 5,
    "Phlébite proximale : bas de contention, quelle classe française ?",
    ["Classe 3"],
    ["20-36 mmHg", "Si symptômes"],
    "Traitement",
    "Chaussettes de classe 3 (20-36 mmHg), à but symptomatique.",
    ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques"), saisie=unique("+Classe 3", "Classe 1", "Classe 5", "Aucune")))
C(Carte("v70-226-10", "226-11", "signes", "Thrombose veineuse", "unique", 5,
    "Compression élastique : que vérifier avant ?",
    ["Pouls distaux ou IPS"],
    ["Artériopathie", "Neuropathie"],
    "Sémiologie",
    "Une ischémie contre-indique : palper les pouls, mesurer l’IPS.",
    ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques"), saisie=unique("+Pouls distaux ou IPS", "Réflexe achilléen", "Groupe sanguin", "Densité osseuse")))
C(Carte("v70-226-11", "226-11", "medicaments", "Thrombose veineuse", "unique", 5,
    "TVP : la compression remplace-t-elle l’anticoagulant ?",
    ["Non, elle s’y ajoute"],
    ["Symptômes", "Lever précoce"],
    "Principe",
    "L’anticoagulation est le traitement ; la compression soulage.",
    ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques"), saisie=unique("+Non, elle s’y ajoute", "Non, elle le contre-indique", "Oui, si distale", "Oui, si âge > 80 ans")))
C(Carte("v70-226-12", "226-12", "medicaments", "Contraception et thrombose", "unique", 5,
    "Antécédent de phlébite : contraception d’urgence possible ?",
    ["Oui, lévonorgestrel"],
    ["DIU cuivre aussi", "Pas d’œstrogène"],
    "Principe",
    "Lévonorgestrel, ulipristal ou DIU au cuivre sont utilisables.",
    ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques"), saisie=unique("+Oui, lévonorgestrel", "Oui, œstroprogestatif", "Non, aucune", "Non, sauf hospitalisation")))
C(Carte("v70-226-13", "226-13", "medicaments", "Thrombose veineuse", "unique", 5,
    "Prothèse de hanche : durée de la thromboprophylaxie ?",
    ["35 jours"],
    ["14 jours pour le genou", "AOD ou HBPM"],
    "Repère",
    "Hanche : 28-35 jours ; genou : 10-14 jours.",
    ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf"), saisie=unique("+35 jours", "2 jours", "7 jours", "10 heures")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-226-14", "226-01", "signes", "Maladie thromboembolique", "unique", 6,
    "Jambe blanche, énorme et douloureuse sur phlébite : quel nom ?",
    ["Phlegmatia alba dolens"],
    ["Pouls perçus", "TVP iliofémorale"],
    "Sémiologie",
    "La forme bleue menace la jambe par ischémie.",
    ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf"), saisie=unique("+Phlegmatia alba dolens", "Syndrome de Cockett", "Érysipèle", "Lymphangite")))
C(Carte("v70-226-15", "226-04", "signes", "Embolie pulmonaire", "unique", 6,
    "EP : quel point du score de Wells compte le plus ?",
    ["EP plus probable qu’un autre diagnostic"],
    ["3 points", "Jugement du clinicien"],
    "Évaluation",
    "Signes de TVP : 3 points aussi ; les autres 1 ou 1,5.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+EP plus probable qu’un autre diagnostic", "Hémoptysie", "Fréquence > 100/min", "Cancer actif")))
C(Carte("v70-226-16", "226-05", "mecanismes", "Embolie pulmonaire", "unique", 6,
    "EP grave : quel ventricule défaille ?",
    ["Le droit"],
    ["Postcharge brutale", "Septum paradoxal"],
    "Mécanisme",
    "Il se dilate et comprime le ventricule gauche.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Le droit", "Le gauche", "Les deux d’emblée", "Aucun")))
C(Carte("v70-226-17", "226-05", "medicaments", "Embolie pulmonaire", "unique", 7,
    "EP avec choc : quel fibrinolytique utiliser ?",
    ["Altéplase"],
    ["100 mg en 2 heures", "rt-PA"],
    "Traitement",
    "Dose réduite de 0,6 mg/kg en 15 minutes en cas d’arrêt cardiaque.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Altéplase", "Héparine", "Acide tranexamique", "Tirofiban")))
C(Carte("v70-226-18", "226-06", "mecanismes", "D-dimères", "unique", 5,
    "D-dimères : que marquent-ils ?",
    ["Dégradation de la fibrine"],
    ["Peu spécifiques", "Montent avec l’âge"],
    "Mécanisme",
    "L’inflammation, le cancer et la grossesse les augmentent aussi.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Dégradation de la fibrine", "Activation des plaquettes", "Synthèse de prothrombine", "Lésion hépatique")))
C(Carte("v70-226-19", "226-13", "medicaments", "Prévention thromboembolique", "unique", 5,
    "Énoxaparine préventive chez un patient médical alité : quelle dose ?",
    ["4 000 UI par jour"],
    ["Une injection sous-cutanée", "Risque élevé"],
    "Quantité",
    "Réduire à 2 000 UI si clairance de 15 à 30 mL/min.",
    ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf"), saisie=unique("+4 000 UI par jour", "400 UI par jour", "10 000 UI deux fois par jour", "40 000 UI par jour")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-226-20", "226-01", "prises-en-charge", "Thrombose veineuse", "unique", 8,
    "Thrombose saphène à 2 cm de la crosse : comment la traiter ?",
    ["Comme une TVP proximale"],
    ["Anticoagulant à dose curative", "3 mois"],
    "Prise en charge",
    "Plus loin de la crosse : fondaparinux 2,5 mg pendant 45 jours.",
    ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf"), saisie=unique("+Comme une TVP proximale", "Par AINS en gel", "Par bas de contention seul", "Par ponction")))
C(Carte("v70-226-21", "226-07", "imagerie", "Thrombose veineuse", "unique", 8,
    "Récidive de TVP au même endroit : quelle hausse de diamètre veineux ?",
    ["4 mm"],
    ["Veine comprimée", "Comparer à l’examen antérieur"],
    "Seuil",
    "Une séquelle peut rester incompressible.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+4 mm", "0,5 mm", "15 mm", "2 cm")))
C(Carte("v70-226-22", "226-07", "imagerie", "Thrombose veineuse", "unique", 6,
    "Fin d’anticoagulation : à quoi sert un écho-Doppler de contrôle ?",
    ["Image de référence"],
    ["Séquelles", "Comparaison ultérieure"],
    "Repère",
    "Il ne décide pas, à lui seul, de la durée.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Image de référence", "Autorisation de voyager", "Calcul de l’INR", "Dépistage d’un cancer")))
C(Carte("v70-226-23", "226-08", "imagerie", "Embolie pulmonaire", "unique", 7,
    "Angioscanner d’EP : quel rapport VD/VG est anormal ?",
    ["Supérieur à 1"],
    ["Coupe axiale", "Risque intermédiaire"],
    "Imagerie",
    "À croiser avec la troponine.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Supérieur à 1", "Supérieur à 0,5", "Supérieur à 3", "Inférieur à 0,8")))
C(Carte("v70-226-24", "226-08", "imagerie", "Embolie pulmonaire", "unique", 7,
    "Scintigraphie : quelle image évoque une EP ?",
    ["Zone ventilée non perfusée"],
    ["Mismatch", "Systématisée"],
    "Imagerie",
    "Une perfusion normale élimine l’EP.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Zone ventilée non perfusée", "Foyer très fixant", "Fixation diffuse", "Zone ni ventilée ni perfusée")))
C(Carte("v70-226-25", "226-11", "prises-en-charge", "Compression veineuse", "unique", 5,
    "Bas de contention : à quel moment les enfiler ?",
    ["Avant de se lever"],
    ["Jambe dégonflée", "Retirés la nuit"],
    "Prise en charge",
    "Changer les bas tous les 4 à 6 mois.",
    ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques"), saisie=unique("+Avant de se lever", "Au coucher", "Après la marche", "Après le déjeuner")))
C(Carte("v70-226-26", "226-11", "complications", "Compression veineuse", "unique", 7,
    "Neuropathie diabétique : quel risque sous compression élastique ?",
    ["Plaie indolore"],
    ["Points de pression", "Inspection quotidienne"],
    "Complication",
    "Mesurer l’IPS avant de prescrire.",
    ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques"), saisie=unique("+Plaie indolore", "Hypoglycémie", "Allergie au glucose", "Lymphœdème")))
C(Carte("v70-226-27", "226-12", "medicaments", "Contraception et thrombose", "unique", 6,
    "Mère victime d’EP à 38 ans : quelle contraception éviter ?",
    ["Œstroprogestative"],
    ["Parent du premier degré, avant 50 ans", "Tabac aussi"],
    "Traitement",
    "Préférer un progestatif seul ou un DIU.",
    ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques"), saisie=unique("+Œstroprogestative", "DIU au cuivre", "DIU au lévonorgestrel", "Préservatif")))
C(Carte("v70-226-28", "226-12", "medicaments", "Contraception et thrombose", "unique", 7,
    "Antécédent de phlébite : quel contraceptif injectable éviter ?",
    ["Médroxyprogestérone"],
    ["Trimestriel", "Prise de poids"],
    "Traitement",
    "Les microprogestatifs, eux, sont permis.",
    ("HAS 2010 · Dispositifs de compression médicale", "https://www.has-sante.fr/jcms/c_1056657/fr/la-compression-medicale-dans-les-affections-veineuses-chroniques"), saisie=unique("+Médroxyprogestérone", "Énoxaparine", "Lévonorgestrel", "Étonogestrel")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-226-29", "226-02", "etiologies", "Maladie veineuse", "unique", 7,
    "TVP iliaque gauche de la femme jeune : quelle compression anatomique ?",
    ["Syndrome de May-Thurner"],
    ["Artère iliaque droite", "Récidive sous anticoagulant"],
    "Étiologie",
    "Traitement : stent veineux.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Syndrome de May-Thurner", "Syndrome de Paget-Schroetter", "Syndrome de Raynaud", "Syndrome de Leriche")))
C(Carte("v70-226-30", "226-06", "biologie", "Embolie pulmonaire", "unique", 7,
    "Score YEARS sans aucun critère : quel seuil de D-dimères exclut l’EP ?",
    ["1 000 µg/L"],
    ["Trois critères", "Moins de scanners"],
    "Repère",
    "Un critère ou plus : 500 µg/L.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+1 000 µg/L", "50 µg/L", "250 µg/L", "5 000 µg/L")))
C(Carte("v70-226-31", "226-10", "medicaments", "Embolie pulmonaire", "unique", 7,
    "EP non grave : quel score autorise le retour à domicile ?",
    ["sPESI à 0"],
    ["Entourage présent", "Pas d’oxygène"],
    "Évaluation",
    "Alternative : critères de Hestia.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+sPESI à 0", "CHA2DS2-VASc à 0", "HAS-BLED à 3", "Wells à 6")))
C(Carte("v70-226-32", "226-13", "prises-en-charge", "Maladie veineuse", "unique", 7,
    "Risque hémorragique majeur, patient alité : quelle prévention des phlébites ?",
    ["Compression pneumatique intermittente"],
    ["Manchons gonflables", "Relais dès que possible"],
    "Prise en charge",
    "Lever précoce et hydratation en complément.",
    ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf"), saisie=unique("+Compression pneumatique intermittente", "HBPM à dose curative", "Aspirine à forte dose", "Filtre cave systématique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-226-33", "226-03", "mecanismes", "Thrombose", "unique", 7,
    "Triade de Virchow : quels trois mécanismes ?",
    ["Stase, lésion pariétale, hypercoagulabilité"],
    ["Thrombose veineuse", "Facteurs cumulés"],
    "Repère",
    "Transitoires ou permanents.",
    ("ESC 2019 · Embolie pulmonaire aiguë", "https://doi.org/10.1093/eurheartj/ehz405"), saisie=unique("+Stase, lésion pariétale, hypercoagulabilité", "Fièvre, douleur, œdème", "Anémie, fièvre, thrombopénie", "Hypotension, turgescence, bruits assourdis")))
C(Carte("v70-226-34", "226-15", "sante-publique", "Embolie pulmonaire", "unique", 7,
    "Phlébite non provoquée : quelle fréquence d’un cancer à un an ?",
    ["≈ 5 %"],
    ["Pas de scanner systématique", "Examen clinique"],
    "Santé publique",
    "Dépistages selon l’âge.",
    ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf"), saisie=unique("+≈ 5 %", "≈ 50 %", "≈ 0,01 %", "≈ 80 %")))
C(Carte("v70-226-35", "226-18", "medicaments", "Phlébite superficielle", "unique", 7,
    "Thrombose saphène à 2 cm de la crosse : quel traitement ?",
    ["Anticoagulation curative"],
    ["Risque d’extension profonde", "Trois mois"],
    "Repère",
    "À moins de 3 cm de la jonction.",
    ("SMV-SFMV 2019 · Prise en charge de la MTEV", "https://www.portailvasculaire.fr/sites/default/files/docs/2019_recommandations_mtev.pdf"), saisie=unique("+Anticoagulation curative", "AINS locaux", "Compression seule", "Aucun")))
