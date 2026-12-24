"""Item 313 · Tumeurs du testicule."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CFU = ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org")
AFU = ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org")

LOT = Lot(items=[313], theme={313: "uro"}, icone={313: "onco"}, etiquette={313: "Tumeurs du testicule"})
C = LOT.cartes.append

C(Carte("ttes-types", "313-01", "maladies", "Types histologiques des tumeurs du testicule", "sort", 2,
    "Tumeur germinale séminomateuse ou non séminomateuse ?",
    ["Choriocarcinome : non séminomateuse"],
    ["Séminome", "Mixte"],
    "Germinales",
    "Trois grands types : tumeurs germinales (95 %), tumeurs des cordons sexuels et du stroma (Leydig, Sertoli), lymphomes (homme de plus de 60 ans). Tumeurs germinales : séminomateuses (séminome pur) et non séminomateuses (carcinome embryonnaire, tumeur vitelline ou du sac vitellin, choriocarcinome, tératome, tumeurs mixtes). Toute tumeur contenant un contingent non séminomateux est traitée comme non séminomateuse. Elles dérivent d’une néoplasie germinale in situ.",
    CFU, saisie=tri("Séminomateuse", "Non séminomateuse", a=["Séminome pur"], b=["Carcinome embryonnaire", "Tumeur vitelline", "Choriocarcinome", "Tératome"])))
C(Carte("ttes-epidemio", "313-02", "sante-publique", "Épidémiologie des tumeurs du testicule", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie des tumeurs du testicule ?",
    ["Premier cancer de l’homme de 15 à 35 ans"],
    ["Adulte jeune", "Guérison"],
    "Homme jeune",
    "Les tumeurs du testicule représentent 1 à 2 % des cancers masculins, mais sont le premier cancer solide de l’homme de 15 à 35 ans. Incidence en augmentation (environ 2 800 cas par an en France). Pic vers 30 ans pour les non séminomateuses, 35-40 ans pour les séminomes. Pronostic excellent : guérison dans plus de 95 % des cas tous stades confondus, grâce à la chimiosensibilité (cisplatine).",
    CFU, saisie=vrai_faux("V C’est le premier cancer solide de l’homme jeune", "V La guérison dépasse 95 % tous stades confondus | La guérison est inférieure à 50 %", "F Son incidence diminue | Son incidence augmente", "F Ces tumeurs touchent surtout l’homme de plus de 70 ans | Ces tumeurs touchent surtout l’homme de 15 à 35 ans")))
C(Carte("ttes-histoire", "313-03", "mecanismes", "Histoire naturelle des tumeurs germinales", "single", 3,
    "Premier relais ganglionnaire d’une tumeur du testicule ?",
    ["Ganglions lombo-aortiques rétropéritonéaux"],
    ["Rétropéritoine", "Embryologie"],
    "Drainage gonadique",
    "Les tumeurs germinales dérivent d’une néoplasie germinale in situ. Extension lymphatique vers les ganglions rétropéritonéaux lombo-aortiques (le testicule migre depuis la région lombaire pendant l’embryogenèse), au niveau du hile rénal, sans passer par les ganglions inguinaux (sauf envahissement du scrotum ou chirurgie scrotale antérieure). Puis extension médiastinale, sus-claviculaire gauche, et hématogène (poumons, foie, os, cerveau), plus précoce pour le choriocarcinome.",
    CFU, saisie=unique("+Ganglions lombo-aortiques", "Ganglions inguinaux superficiels homolatéraux", "Ganglions iliaques externes", "Ganglions axillaires")))
C(Carte("ttes-fdr", "313-04", "etiologies", "Facteurs de risque des tumeurs germinales", "multi", 1,
    "Facteurs de risque des tumeurs germinales du testicule ?",
    ["Cryptorchidie"],
    ["Histoire personnelle", "Fertilité"],
    "Anomalie de migration",
    "Facteurs de risque : cryptorchidie (même opérée, risque multiplié par 4 à 6, y compris du côté controlatéral), antécédent personnel de tumeur du testicule controlatéral, antécédent familial au premier degré (père, frère), infertilité et altération du spermogramme, syndrome de Klinefelter (tumeurs germinales médiastinales), dysgénésies gonadiques, microlithiases testiculaires associées à un autre facteur de risque. L’autopalpation est conseillée chez les sujets à risque.",
    CFU, saisie=multiple("+Cryptorchidie", "+Antécédent de tumeur controlatérale", "+Antécédent familial au premier degré", "+Infertilité", "Varicocèle", "Vasectomie")))
C(Carte("ttes-clinique", "313-05", "signes", "Présentations cliniques", "multi", 1,
    "Circonstances révélant une tumeur du testicule ?",
    ["Masse testiculaire indolore"],
    ["Sécrétion hormonale", "Métastases"],
    "Palpation scrotale",
    "Présentations : masse ou augmentation de volume indolore d’un testicule découverte par le patient (le plus souvent), pesanteur scrotale, douleur aiguë pseudo-orchite (10 %, saignement intratumoral), hydrocèle réactionnelle, gynécomastie (sécrétion d’hCG, tumeur de Leydig), infertilité, métastases révélatrices (masse abdominale, lombalgies, adénopathie sus-claviculaire gauche, dyspnée), découverte échographique fortuite.",
    CFU, saisie=multiple("+Masse testiculaire indolore", "+Gynécomastie", "+Lombalgies", "+Infertilité", "Fièvre et brûlures mictionnelles", "Hématurie")))
C(Carte("ttes-examen", "313-06", "signes", "Examen clinique du testicule tumoral", "truefalse", 2,
    "Vrai ou faux sur l’examen d’une tumeur du testicule ?",
    ["Masse dure intratesticulaire"],
    ["Comparatif", "Épididyme"],
    "Dure",
    "Examen bilatéral et comparatif, debout et couché : masse dure, irrégulière, indolore, faisant corps avec le testicule (intratesticulaire), épididyme et cordon libres ; perte de la sensibilité testiculaire à la pression ; transillumination négative. Examen général : aires ganglionnaires sus-claviculaires (gauche), palpation abdominale (masse rétropéritonéale), seins (gynécomastie). Toute masse intratesticulaire est une tumeur maligne jusqu’à preuve du contraire.",
    CFU, saisie=vrai_faux("V La masse est dure et intratesticulaire | La masse est molle et extratesticulaire", "V Les aires sus-claviculaires sont palpées | Les aires sus-claviculaires ne sont pas palpées", "F L’épididyme est le siège habituel de la tumeur", "F La transillumination est positive | La transillumination est négative")))
C(Carte("ttes-demarche", "313-07", "prises-en-charge", "Démarche diagnostique", "order", 2,
    "Ordonnez la démarche diagnostique devant une masse testiculaire.",
    ["Examen clinique puis échographie scrotale"],
    ["Orchidectomie", "Marqueurs"],
    "Inguinale",
    "Démarche : examen clinique, échographie scrotale bilatérale, dosage des marqueurs sériques avant l’orchidectomie, proposition de cryoconservation de sperme (CECOS) avant tout traitement, puis orchidectomie par voie inguinale avec ligature première du cordon (jamais de biopsie ni d’abord scrotal, risque de dissémination), qui apporte le diagnostic histologique, et bilan d’extension par scanner. Prothèse testiculaire proposée. Discussion en RCP.",
    AFU, saisie=ordre("Examen clinique", "Échographie scrotale", "Marqueurs sériques", "Cryoconservation de sperme", "Orchidectomie par voie inguinale")))
C(Carte("ttes-echographie", "313-08", "imagerie", "Échographie scrotale", "single", 1,
    "Examen de première intention devant une masse testiculaire ?",
    ["Échographie scrotale bilatérale"],
    ["Hypoéchogène", "Doppler"],
    "Imagerie non irradiante",
    "L’échographie scrotale bilatérale avec Doppler est l’examen de première intention : elle confirme le caractère intratesticulaire de la masse (lésion le plus souvent hypoéchogène, vascularisée au Doppler), recherche une lésion controlatérale et des microlithiases, et distingue les masses extra-testiculaires (kyste de l’épididyme, hydrocèle). L’IRM scrotale est réservée aux cas douteux.",
    CFU, saisie=unique("+Échographie scrotale", "Scanner", "IRM scrotale", "Biopsie testiculaire")))
C(Carte("ttes-extension", "313-09", "biologie", "Bilan d’extension et marqueurs", "match", 2,
    "Associez chaque marqueur à son interprétation.",
    ["AFP élevée → contingent non séminomateux"],
    ["hCG", "LDH"],
    "Trois marqueurs",
    "Trois marqueurs sériques, dosés avant et après orchidectomie (pronostic, suivi) : alpha-fœtoprotéine (AFP, tumeur vitelline ou carcinome embryonnaire ; une AFP élevée exclut un séminome pur), hCG totale (choriocarcinome, parfois modérée dans le séminome), LDH (reflet de la masse tumorale). Bilan d’extension : scanner thoraco-abdomino-pelvien injecté ; IRM cérébrale si métastases multiples ou hCG très élevée. Classification TNM et pronostique IGCCCG.",
    AFU, saisie=appariement(("AFP élevée", "Contingent non séminomateux"), ("hCG très élevée", "Choriocarcinome"), ("LDH", "Masse tumorale"))))
C(Carte("ttes-differentiels", "313-10", "maladies", "Diagnostics différentiels", "multi", 2,
    "Diagnostics différentiels d’une tumeur germinale du testicule ?",
    ["Kyste de l’épididyme"],
    ["Extra-testiculaire", "Bénigne"],
    "Différentiels",
    "Diagnostics différentiels : masses extra-testiculaires (kyste de l’épididyme ou du cordon, spermatocèle, hydrocèle, varicocèle, hernie inguino-scrotale, épididymite chronique, tuberculose), tumeurs testiculaires bénignes (kyste épidermoïde, tumeur de Leydig souvent bénigne avec gynécomastie), orchite, hématome post-traumatique, torsion ancienne. L’échographie et parfois l’IRM orientent ; une petite lésion non palpable peut justifier une chirurgie partielle avec examen extemporané.",
    CFU, saisie=multiple("+Kyste de l’épididyme", "+Hydrocèle", "+Orchi-épididymite", "+Kyste épidermoïde", "Cryptorchidie", "Hypospadias")))
C(Carte("ttes-andrologie", "313-11", "prises-en-charge", "Prise en charge andrologique", "truefalse", 2,
    "Vrai ou faux sur la prise en charge andrologique d’une tumeur du testicule ?",
    ["Cryoconservation de sperme avant traitement"],
    ["CECOS", "Testostérone"],
    "Fertilité",
    "La prise en charge andrologique est concomitante : information sur la fertilité, spermogramme et cryoconservation de sperme au CECOS proposés systématiquement avant l’orchidectomie et avant toute chimiothérapie ou radiothérapie (altération fréquente du spermogramme dès le diagnostic) ; dosage de la testostérone (risque d’hypogonadisme, surtout si tumeur bilatérale ou testicule controlatéral atrophique) ; proposition de prothèse testiculaire ; accompagnement de la sexualité.",
    AFU, saisie=vrai_faux("V La cryoconservation est proposée avant l’orchidectomie | La cryoconservation est proposée après la chimiothérapie", "V Un hypogonadisme est possible après traitement | Un hypogonadisme n’est pas possible après traitement", "F La conservation du sperme est réservée aux patients mariés | La conservation du sperme est proposée à tous", "F La fertilité est normale avant le traitement | La fertilité peut être altérée avant le traitement")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ttes-fdr": "edn-313-04-v58",
    "ttes-types": "lot-313-01",
    "ttes-epidemio": "lot-313-02",
    "ttes-histoire": "lot-313-03",
    "ttes-clinique": "lot-313-05",
    "ttes-examen": "lot-313-06",
    "ttes-demarche": "lot-313-07",
    "ttes-echographie": "lot-313-08",
    "ttes-extension": "lot-313-09",
    "ttes-differentiels": "lot-313-10",
    "ttes-andrologie": "lot-313-11"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 13) ---
C(Carte("ttes-b-pre1", "313-05", "signes", "Présentation du cancer du testicule", "single", 4,
    "Cancer du testicule : présentation la plus fréquente ?",
    ["Masse indolore"],
    ["Autopalpation", "Jeune"],
    "Clinique",
    "Présentations : augmentation de volume indolore d’un testicule découverte par le patient (la plus fréquente), pesanteur scrotale ; douleur aiguë pseudo-orchite (saignement intratumoral) ; découverte échographique fortuite (infertilité) ; métastases : adénopathie sus-claviculaire gauche, lombalgies (rétropéritoine) ; gynécomastie (hCG).",
    CFU, saisie=unique("+Masse indolore", "Orchite fébrile", "Hydrocèle bilatérale", "Varicocèle gauche")))
C(Carte("ttes-b-pre2", "313-05", "signes", "Pseudo-orchite", "single", 5,
    "Tumeur du testicule douloureuse aiguë : mécanisme ?",
    ["Saignement intratumoral"],
    ["Pseudo-orchite", "Échographie"],
    "Mécanisme",
    "Une tumeur peut se révéler par une douleur aiguë pseudo-orchite liée à un saignement intratumoral ; toute « orchite » qui ne guérit pas impose une échographie.",
    AFU, saisie=unique("+Saignement intratumoral", "Torsion du cordon", "Infection associée", "Compression nerveuse")))
C(Carte("ttes-b-pre3", "313-05", "signes", "Métastase révélatrice", "single", 5,
    "Cancer du testicule : adénopathie métastatique palpable ?",
    ["Sus-claviculaire gauche"],
    ["Troisier", "Rétropéritoine"],
    "Métastase",
    "Le drainage lymphatique se fait vers le rétropéritoine (lombo-aortique) puis le canal thoracique : adénopathie sus-claviculaire gauche possible ; les adénopathies inguinales ne sont pas le premier relais.",
    CFU, saisie=unique("+Sus-claviculaire gauche", "Inguinale homolatérale", "Axillaire droite", "Prétragienne")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ttes-n-dem1", "313-07", "prises-en-charge", "Démarche devant une masse testiculaire", "order", 5,
    "Tumeur du testicule : ordre de la démarche",
    ["Ordre"],
    ["Inguinal", "Dissémination"],
    "Démarche",
    "Échographie scrotale, marqueurs (AFP, hCG, LDH), orchidectomie par voie inguinale qui apporte le diagnostic histologique, bilan d’extension par scanner ; jamais de biopsie ni d’abord scrotal (risque de dissémination) ; prothèse testiculaire proposée, conservation de sperme.",
    AFU, saisie=ordre("Échographie scrotale", "Marqueurs tumoraux", "Orchidectomie inguinale", "Scanner d’extension")))
C(Carte("ttes-n-dem2", "313-07", "prises-en-charge", "Voie d’abord du testicule", "single", 5,
    "Tumeur testiculaire : voie de l’orchidectomie ?",
    ["Inguinale"],
    ["Dissémination", "Lymphatique"],
    "Voie",
    "L’orchidectomie se fait par voie inguinale avec ligature haute du cordon ; un abord scrotal ou une biopsie exposent à une dissémination.",
    AFU, saisie=unique("+Inguinale", "Scrotale", "Biopsie transcutanée", "Périnéale")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ttes-r-echo1", "313-08", "imagerie", "Échographie scrotale", "multiple", 4,
    "Masse testiculaire : apports de l’échographie ?",
    ["Caractère intratesticulaire", "Lésion hypoéchogène", "Vascularisation au Doppler", "Lésion controlatérale"],
    ["IRM", "Bourse"],
    "Imagerie",
    "Examen de première intention : confirme le caractère intratesticulaire de la masse et la distingue des masses extra-testiculaires (souvent bénignes) ; lésion le plus souvent hypoéchogène, vascularisée au Doppler ; recherche une lésion controlatérale ; IRM scrotale réservée aux cas douteux.",
    AFU, saisie=multiple("+Caractère intratesticulaire", "+Lésion hypoéchogène", "+Vascularisation au Doppler", "+Lésion controlatérale", "Biopsie transscrotale guidée", "Dosage du PSA")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ttes-o-typ1", "313-01", "maladies", "Tumeurs du testicule : types", "truefalse", 4,
    "Tumeurs du testicule : vrai ou faux ?",
    ["Évaluer"],
    ["Germinales", "Séminome"],
    "Histologie",
    "Trois grands types : tumeurs germinales (≈ 95 %, dérivées d’une néoplasie germinale in situ : séminomes et non séminomateuses), tumeurs des cordons sexuels (Leydig, Sertoli), lymphomes (homme de plus de 60 ans). Toute tumeur contenant un contingent non séminomateux est traitée comme non séminomateuse.",
    CFU, saisie=vrai_faux("V Tumeurs germinales ≈ 95 % | Tumeurs germinales ≈ 5 %", "V Lymphome plutôt après 60 ans | Lymphome plutôt chez l’adolescent", "V Contingent mixte traité comme non séminomateux | Contingent mixte traité comme séminome")))
C(Carte("ttes-o-exa1", "313-06", "signes", "Examen d’un testicule tumoral", "multiple", 3,
    "Tumeur du testicule : données de l’examen ?",
    ["Masse dure faisant corps avec le testicule", "Perte de la sensibilité à la pression", "Épididyme et cordon libres", "Palpation abdominale"],
    ["Bilatéral", "Gynécomastie"],
    "Examen",
    "Examen bilatéral et comparatif : masse dure, irrégulière, indolore, faisant corps avec le testicule, perte de la sensibilité testiculaire à la pression, épididyme et cordon libres ; examen général : palpation abdominale (masse rétropéritonéale), aires sus-claviculaires, gynécomastie.",
    AFU, saisie=multiple("+Masse dure faisant corps avec le testicule", "+Perte de la sensibilité à la pression", "+Épididyme et cordon libres", "+Palpation abdominale", "Transillumination positive", "Masse séparée du testicule")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ttes-l-dif1", "313-10", "maladies", "Masse scrotale : diagnostics différentiels", "match", 3,
    "Masse et diagnostic : appariez.",
    ["Appariement"],
    ["Bourse", "Échographie"],
    "Différentiel",
    "Masses extra-testiculaires : kyste de l’épididyme, hydrocèle, varicocèle, hernie inguino-scrotale. Tumeurs testiculaires bénignes : tumeur de Leydig souvent bénigne avec gynécomastie, kyste épidermoïde. Hématome post-traumatique ; orchi-épididymite. Une petite lésion non palpable peut justifier une chirurgie partielle avec examen extemporané.",
    AFU, saisie=appariement(("Tumeur de Leydig", "Gynécomastie"), ("Hernie inguino-scrotale", "Masse extra-testiculaire réductible"), ("Hydrocèle", "Transillumination positive"), ("Petite lésion non palpable", "Chirurgie partielle avec extemporané"))))
C(Carte("ttes-l-nat2", "313-03", "mecanismes", "Histoire naturelle des tumeurs germinales", "truefalse", 3,
    "Tumeurs germinales du testicule : vrai ou faux ?",
    ["Évaluer"],
    ["Embryologie", "Drainage"],
    "Histoire naturelle",
    "Les tumeurs germinales dérivent d’une néoplasie germinale in situ ; extension lymphatique aux ganglions lombo-aortiques (hile rénal), sans passer par les ganglions inguinaux sauf envahissement du scrotum ou chirurgie scrotale antérieure ; puis hématogène (poumon, foie, cerveau). D’où l’orchidectomie par voie inguinale.",
    AFU, saisie=vrai_faux("V Néoplasie germinale in situ précurseur | Adénome précurseur", "V Inguinaux si chirurgie scrotale antérieure | Inguinaux en premier relais habituel", "V Orchidectomie par voie inguinale | Biopsie par voie scrotale")))
C(Carte("ttes-l-bil1", "313-09", "biologie", "Marqueurs des tumeurs germinales", "match", 3,
    "Marqueur et intérêt : appariez.",
    ["Appariement"],
    ["Bourse", "Sérum"],
    "Marqueurs",
    "Trois marqueurs sériques, dosés avant et après orchidectomie : alpha-fœtoprotéine (tumeur vitelline, tumeurs non séminomateuses ; jamais élevée dans le séminome pur), hCG totale (choriocarcinome, parfois séminome), LDH (masse tumorale). Bilan d’extension : scanner thoraco-abdomino-pelvien injecté, IRM cérébrale si métastases multiples ou hCG très élevée.",
    AFU, saisie=appariement(("Alpha-fœtoprotéine", "Tumeur vitelline"), ("hCG totale", "Choriocarcinome"), ("LDH", "Masse tumorale"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ttes-a-fdr1", "313-04", "etiologies", "Facteurs de risque du cancer du testicule", "multiple", 3,
    "Tumeur germinale du testicule : facteurs de risque ?",
    ["Cryptorchidie même opérée", "Antécédent controlatéral", "Infertilité"],
    ["Germinale", "Terrain"],
    "Facteurs",
    "Cryptorchidie même opérée (risque × 4 à 6, y compris du côté controlatéral), antécédent personnel ou familial, infertilité avec altération du spermogramme, microlithiases associées à un autre facteur de risque. Autopalpation conseillée chez les sujets à risque.",
    AFU, saisie=multiple("+Cryptorchidie même opérée", "+Antécédent controlatéral", "+Infertilité", "Varicocèle", "Vasectomie")))
C(Carte("ttes-a-fdr2", "313-04", "seuils", "Cryptorchidie et cancer", "unique", 3,
    "Cryptorchidie : multiplication du risque de cancer testiculaire ?",
    ["× 4 à 6"],
    ["Testicule", "Ectopie"],
    "Risque relatif",
    "La cryptorchidie multiplie le risque par 4 à 6, même opérée, y compris du côté controlatéral.",
    AFU, saisie=unique("+× 4 à 6", "× 1,1", "× 50", "× 200")))
C(Carte("ttes-a-and1", "313-11", "prises-en-charge", "Volet andrologique", "multiple", 3,
    "Cancer du testicule : volet andrologique avant traitement ?",
    ["Autoconservation de sperme", "Dosage de testostérone", "Spermogramme"],
    ["Fertilité", "Hormones"],
    "Andrologie",
    "Prise en charge andrologique concomitante : spermogramme (altération fréquente dès le diagnostic) et autoconservation avant orchidectomie, dosage de la testostérone surtout si tumeur bilatérale ou testicule controlatéral atrophique, prothèse testiculaire proposée, accompagnement de la sexualité.",
    AFU, saisie=multiple("+Autoconservation de sperme", "+Dosage de testostérone", "+Spermogramme", "Biopsie prostatique", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ttes-c-epi1", "313-02", "sante-publique", "Cancer du testicule en chiffres", "truefalse", 3,
    "Cancer du testicule : âge, fréquence, pronostic, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Homme jeune", "Pronostic"],
    "Épidémiologie",
    "1 à 2 % des cancers masculins, environ 2 800 cas par an en France, premier cancer de l’homme jeune ; pic vers 30 ans pour les non séminomateuses, 35-40 ans pour les séminomes ; pronostic excellent grâce à la chimiosensibilité.",
    AFU, saisie=vrai_faux("V Pronostic excellent | Pronostic sombre", "V Non séminomateuses plus précoces | Séminomes plus précoces", "V ≈ 1 à 2 % des cancers masculins | ≈ 20 % des cancers masculins")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ttes-w2-pre1", "313-05", "signes", "Présentation des tumeurs du testicule", "truefalse", 2,
    "Tumeur du testicule : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bourse", "Jeune"],
    "Présentation",
    "Tumeur du testicule : le plus souvent augmentation de volume indolore découverte par le patient ; parfois douleur aiguë pseudo-orchite (saignement intratumoral) : toute orchite qui ne guérit pas impose une échographie. Drainage lymphatique lomboaortique : les ganglions inguinaux ne sont pas le premier relais.",
    AFU, saisie=vrai_faux("V Masse indolore découverte par le patient | Masse douloureuse dans la majorité des cas", "V Orchite traînante : échographie | Orchite traînante : simple surveillance", "V Ganglions inguinaux non premier relais | Ganglions inguinaux premier relais")))
C(Carte("ttes-w2-eco2", "313-08", "imagerie", "Masses extra-testiculaires", "multiple", 2,
    "Échographie scrotale : masses extra-testiculaires ?",
    ["Kyste de l’épididyme", "Hydrocèle", "Varicocèle"],
    ["Bourse", "Doppler"],
    "Localisation",
    "L’échographie distingue les masses intra-testiculaires (suspectes de tumeur) des masses extra-testiculaires, habituellement bénignes : kyste de l’épididyme, hydrocèle, varicocèle, spermatocèle.",
    AFU, saisie=multiple("+Kyste de l’épididyme", "+Hydrocèle", "+Varicocèle", "Séminome", "Tumeur de Leydig")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ttes-e3-echo1", "313-08", "imagerie", "Échographie scrotale : aspect", "unique", 2,
    "Tumeur germinale du testicule : aspect échographique habituel ?",
    ["Lésion intratesticulaire hypoéchogène"],
    ["Testicule", "Échographie"],
    "Aspect",
    "Échographie scrotale bilatérale : examen de première intention devant une masse scrotale ; précise le caractère intra- ou extratesticulaire (kyste de l’épididyme, hydrocèle) ; tumeur germinale : lésion intratesticulaire hypoéchogène, hétérogène, vascularisée au doppler ; recherche de microcalcifications et de lésion controlatérale.",
    CFU, saisie=unique("+Lésion intratesticulaire hypoéchogène", "Kyste anéchogène de l’épididyme", "Lame liquidienne péritesticulaire isolée sans masse", "Veines spermatiques dilatées")))
C(Carte("ttes-e3-mark1", "313-07", "biologie", "Tumeur du testicule : marqueurs", "match", 2,
    "Marqueur tumoral et tumeur testiculaire : appariez.",
    ["Appariement"],
    ["Testicule", "Marqueurs"],
    "Marqueurs",
    "Démarche devant une masse testiculaire : examen clinique, échographie scrotale bilatérale, marqueurs sériques (AFP : composante vitelline, jamais élevée dans le séminome pur ; hCG totale : choriocarcinome, parfois séminome ; LDH : masse tumorale), conservation de sperme (CECOS), orchidectomie par voie inguinale, scanner TAP.",
    AFU, saisie=appariement(("AFP élevée", "Tumeur vitelline"), ("hCG très élevée", "Choriocarcinome"), ("LDH", "Masse tumorale"))))
C(Carte("ttes-e3-hist1", "313-03", "maladies", "Tumeur testiculaire : types", "truefalse", 2,
    "Tumeurs germinales testiculaires : drainage et curabilité, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Métastase"],
    "Histoire naturelle",
    "Tumeurs germinales du testicule (95 % des tumeurs testiculaires) : séminomes et tumeurs germinales non séminomateuses ; dissémination lymphatique vers les ganglions lombo-aortiques rétropéritonéaux (pas inguinaux sauf effraction scrotale), puis hématogène (poumons) ; très chimiosensibles : guérison > 90 %.",
    AFU, saisie=vrai_faux("V Guérison dans plus de 90 % des cas | Guérison dans moins de 20 % des cas", "V Drainage vers les ganglions lombo-aortiques | Drainage vers les ganglions inguinaux", "F Biopsie scrotale transcutanée recommandée | Biopsie scrotale transcutanée proscrite")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ttes-i3-echo1", "313-08", "imagerie", "Masse testiculaire : échographie", "truefalse", 2,
    "Masse scrotale : échographie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Masse"],
    "Échographie",
    "L’échographie scrotale bilatérale avec Doppler est l’examen de première intention : elle confirme le caractère intratesticulaire de la masse (suspecte de tumeur) et distingue les masses extra-testiculaires (souvent bénignes) ; l’IRM scrotale est réservée aux cas douteux.",
    AFU, saisie=vrai_faux("V Échographie bilatérale avec Doppler | Échographie unilatérale sans Doppler", "V Masse intratesticulaire : suspecte | Masse intratesticulaire : bénigne", "F IRM en première intention | IRM réservée aux cas douteux")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ttes-k3-fdr1", "313-04", "etiologies", "Tumeurs du testicule : facteurs de risque", "multiple", 2,
    "Homme jeune : terrains exposant au cancer du testicule ?",
    ["Cryptorchidie", "Antécédent familial au premier degré", "Dysgénésie gonadique"],
    ["Testicule", "Homme jeune"],
    "Facteurs",
    "Facteurs de risque : cryptorchidie (risque multiplié par 4 à 6, y compris du côté controlatéral), antécédent personnel de tumeur testiculaire, antécédent familial au premier degré, infertilité avec altération du spermogramme, syndrome de Klinefelter, dysgénésies gonadiques, microlithiases testiculaires associées à un autre facteur de risque ; l’autopalpation est conseillée chez les sujets à risque.",
    AFU, saisie=multiple("+Cryptorchidie", "+Antécédent familial au premier degré", "+Dysgénésie gonadique", "Varicocèle gauche", "Hydrocèle")))
C(Carte("ttes-k3-dd1", "313-10", "maladies", "Masse scrotale : diagnostics différentiels", "match", 3,
    "Associer chaque masse scrotale à son indice",
    ["Appariement"],
    ["Testicule", "Masse"],
    "Différentiel",
    "Diagnostics différentiels : tumeurs extra-testiculaires (spermatocèle, kyste de l’épididyme, varicocèle, hydrocèle), orchi-épididymite, hématome post-traumatique, torsion ancienne ; tumeurs testiculaires bénignes : tumeur de Leydig souvent bénigne avec gynécomastie, kyste épidermoïde ; l’échographie et parfois l’IRM orientent ; une petite lésion non palpable peut justifier une chirurgie partielle avec examen extemporané.",
    AFU, saisie=appariement(("Tumeur de Leydig", "Gynécomastie"), ("Varicocèle", "Paquet veineux augmenté debout"), ("Spermatocèle", "Kyste de la tête de l’épididyme"), ("Hématome", "Traumatisme récent"))))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-313-01", "313-06", "signes", "Tumeur du testicule", "unique", 4,
    "Masse du testicule : quel examen complémentaire immédiat ?",
    ["Échographie scrotale"],
    ["Marqueurs ensuite", "Bilatérale"],
    "Exploration",
    "Échographie des deux testicules, puis AFP, hCG et LDH avant l’orchidectomie.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+Échographie scrotale", "IRM cérébrale", "Biopsie transscrotale", "Spermogramme seul")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-313-02", "313-01", "biologie", "Tumeur du testicule", "unique", 7,
    "Tumeur testiculaire : quel marqueur n’est jamais élevé dans le séminome pur ?",
    ["Alpha-fœtoprotéine"],
    ["Contingent vitellin", "Traiter comme non séminome"],
    "Biologie",
    "L’hCG peut être modérément élevée dans le séminome.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+Alpha-fœtoprotéine", "hCG", "LDH", "Calcitonine")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-313-03", "313-05", "signes", "Cancer du testicule", "unique", 7,
    "Gynécomastie d’un homme jeune : quel marqueur doser ?",
    ["hCG"],
    ["Palpation des bourses", "Choriocarcinome"],
    "Biologie",
    "Échographie scrotale.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+hCG", "PSA", "ACE", "CA 19-9")))
C(Carte("v70-313-04", "313-06", "sante-publique", "Cancer du testicule", "unique", 7,
    "Suspicion de cancer du testicule : que proposer avant l’orchidectomie ?",
    ["Conservation du sperme"],
    ["CECOS", "Marqueurs prélevés"],
    "Santé publique",
    "Prothèse à proposer aussi.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+Conservation du sperme", "Biopsie transscrotale", "Vasectomie", "Curage")))
C(Carte("v70-313-05", "313-07", "biologie", "Cancer du testicule", "unique", 7,
    "Séminome pur : quel marqueur n’est jamais élevé ?",
    ["AFP"],
    ["Si élevée : composante non séminomateuse", "Yolk sac"],
    "Biologie",
    "hCG modérée possible.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+AFP", "hCG", "LDH", "Aucun, tous montent")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-313-06", "313-04", "sante-publique", "Cancer du testicule", "unique", 7,
    "Cancer du testicule : quel âge typique ?",
    ["20 à 40 ans"],
    ["Premier cancer de l’homme jeune", "Séminome un peu plus tard"],
    "Repère",
    "Autopalpation.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+20 à 40 ans", "Avant 2 ans", "60 à 80 ans", "10 à 14 ans")))
C(Carte("v70-313-07", "313-10", "signes", "Cancer du testicule", "unique", 7,
    "Transillumination positive d’une bourse : quel diagnostic ?",
    ["Hydrocèle"],
    ["Liquide dans la vaginale", "Échographie si palpation gênée"],
    "Sémiologie",
    "Tumeur : opaque.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Hydrocèle", "Séminome", "Torsion", "Varicocèle")))
C(Carte("v71-313-01", "313-09", "biologie", "Marqueurs après orchidectomie", "unique", 6,
    "Tumeur du testicule : quel bilan sanguin répéter après l’orchidectomie ?",
    ["AFP, hCG et LDH"],
    ["Demi-vie", "Décroissance"],
    "Surveillance",
    "La décroissance selon la demi-vie (hCG 1 à 3 jours, AFP 5 à 7 jours) classe la tumeur et dépiste une maladie résiduelle.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+AFP, hCG et LDH", "PSA et testostérone", "CA 19-9 et ACE", "Calcitonine et chromogranine")))
C(Carte("v71-313-02", "313-09", "medicaments", "Chimiothérapie du testicule", "unique", 7,
    "Tumeur germinale métastatique du testicule : quel protocole de chimiothérapie ?",
    ["BEP"],
    ["Cisplatine", "Trois ou quatre cures"],
    "Traitement",
    "Bléomycine, étoposide, cisplatine : 3 cycles si bon pronostic, 4 sinon. Toxicités : poumon, rein, audition.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+BEP", "FOLFOX", "R-CHOP", "ABVD")))
C(Carte("v71-313-03", "313-09", "complications", "Toxicité de la bléomycine", "unique", 6,
    "Protocole BEP : quelle toxicité redouter avec la bléomycine ?",
    ["Fibrose pulmonaire"],
    ["Arrêt du tabac", "DLCO"],
    "Toxicité",
    "Surveiller la DLCO, arrêter le tabac et signaler la bléomycine avant toute anesthésie (éviter l’hyperoxie).",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Fibrose pulmonaire", "Cardiopathie dilatée", "Cystite hémorragique", "Cécité")))
C(Carte("v71-313-04", "313-06", "prises-en-charge", "Voie scrotale", "unique", 5,
    "Suspicion de cancer du testicule : quel geste est proscrit ?",
    ["Biopsie transscrotale"],
    ["Dissémination", "Drainage inguinal"],
    "Erreur à éviter",
    "Ouvrir ou ponctionner le scrotum modifie le drainage lymphatique et dissémine la tumeur : orchidectomie par voie inguinale.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+Biopsie transscrotale", "Échographie Doppler", "Dosage des marqueurs", "Congélation de sperme")))
C(Carte("v71-313-05", "313-07", "medicaments", "Séminome", "unique", 7,
    "Séminome : à quel traitement est-il particulièrement sensible ?",
    ["Radiothérapie"],
    ["Aires lombo-aortiques", "Tumeur germinale"],
    "Traitement",
    "Le séminome est très radiosensible et chimiosensible. Les tumeurs non séminomateuses sont peu radiosensibles.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Radiothérapie", "Hormonothérapie", "Immunothérapie", "Anti-angiogéniques")))
C(Carte("v71-313-06", "313-04", "prises-en-charge", "Cryptorchidie", "unique", 5,
    "Homme opéré d’un testicule non descendu : que lui apprendre ?",
    ["Autopalpation mensuelle"],
    ["Risque persistant", "Dès l’adolescence"],
    "Geste",
    "L’abaissement ne supprime pas le risque de cancer, mais rend le testicule palpable. Une masse conduit à une échographie.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Autopalpation mensuelle", "Dosage annuel d’AFP", "Scanner annuel", "Port d’un suspensoir")))
C(Carte("v71-313-07", "313-07", "prises-en-charge", "Masse résiduelle", "unique", 8,
    "Tumeur non séminomateuse, masse lombo-aortique résiduelle après chimiothérapie : que faire ?",
    ["Curage chirurgical"],
    ["Plus d’un centimètre", "Marqueurs normalisés"],
    "Geste",
    "Toute masse résiduelle de plus de 1 cm est retirée : elle peut contenir du tératome ou de la tumeur active.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Curage chirurgical", "Surveillance simple", "Hormonothérapie", "Antibiothérapie")))
C(Carte("v71-313-08", "313-01", "maladies", "Lymphome testiculaire", "unique", 6,
    "Tumeur du testicule après 60 ans : quel type est le plus fréquent ?",
    ["Lymphome"],
    ["Sujet âgé", "Parfois bilatéral"],
    "Type",
    "Après 60 ans, le lymphome B à grandes cellules domine. Les tumeurs germinales touchent surtout l’homme de 20 à 40 ans.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+Lymphome", "Choriocarcinome", "Tératome", "Tumeur vitelline")))
C(Carte("v71-313-09", "313-01", "biologie", "Un marqueur qui exclut", "unique", 4,
    "Séminome à l’anatomopathologie : quel marqueur élevé contredit ce résultat ?",
    ["Alpha-fœtoprotéine"],
    ["Contingent vitellin", "Tumeur mixte"],
    "Marqueur",
    "Il traduit une composante non séminomateuse.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+Alpha-fœtoprotéine", "hCG totale", "LDH", "PSA")))
C(Carte("v71-313-10", "313-01", "sante-publique", "Un testicule âgé", "unique", 3,
    "Grosse bourse dure à 72 ans : quelle tumeur envisager d’abord ?",
    ["Lymphome"],
    ["Bilatéral parfois", "Atteinte du système nerveux"],
    "Type",
    "Il est volontiers bilatéral.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+Lymphome", "Séminome classique", "Tératome", "Choriocarcinome")))
C(Carte("v71-313-11", "313-04", "etiologies", "Un testicule resté haut", "unique", 2,
    "Testicule non descendu : par combien le risque de séminome est-il multiplié ?",
    ["× 4 à 6"],
    ["Même après abaissement", "Côté opposé aussi"],
    "Risque",
    "Le testicule opposé est un peu concerné aussi.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+× 4 à 6", "× 1,1", "× 50", "× 100")))
C(Carte("v71-313-12", "313-04", "sante-publique", "Le cancer du jeune homme", "unique", 1,
    "Tumeur germinale du testicule : quelle tranche d’âge est touchée ?",
    ["20 à 40 ans"],
    ["Guérison dans plus de 95 % des cas", "Conservation du sperme"],
    "Âge",
    "Une conservation de sperme est proposée avant traitement.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+20 à 40 ans", "5 à 10 ans", "60 à 70 ans", "75 à 85 ans")))
C(Carte("v71-313-13", "313-04", "prises-en-charge", "Sous la douche", "unique", 1,
    "Ancien cryptorchide de 22 ans : quelle habitude lui enseigner ?",
    ["Autopalpation mensuelle"],
    ["Sous la douche", "Consulter si masse dure"],
    "Habitude",
    "Toute masse dure mène à une échographie.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Autopalpation mensuelle", "PSA annuel", "Scanner annuel", "Chaleur locale")))
C(Carte("v71-313-14", "313-07", "prises-en-charge", "Pas par la bourse", "unique", 1,
    "Cancer du testicule : par quelle incision retirer la glande ?",
    ["Inguinale"],
    ["Ligature première du cordon", "Drainage lymphatique respecté"],
    "Voie",
    "Ouvrir la bourse risquerait de semer la tumeur dans un autre territoire.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Inguinale", "Scrotale", "Périnéale", "Lombaire")))
C(Carte("v71-313-15", "313-07", "medicaments", "Une tumeur fragile aux rayons", "unique", 2,
    "Pourquoi le séminome se traite-t-il parfois sans chimiothérapie ni curage : à quoi répond-il très bien ?",
    ["Radiothérapie"],
    ["Ganglions lombo-aortiques", "Faibles doses suffisantes"],
    "Traitement",
    "Des doses faibles suffisent sur les ganglions lombo-aortiques.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Radiothérapie", "Hormonothérapie", "Immunothérapie locale", "Cryothérapie")))
C(Carte("v71-313-16", "313-07", "prises-en-charge", "Ce qui reste après la chimiothérapie", "unique", 3,
    "Marqueurs normalisés, masse rétropéritonéale de 4 cm après un tératocarcinome : quel geste ?",
    ["Curage chirurgical"],
    ["Tératome mature possible", "Résidu à enlever en entier"],
    "Geste",
    "Le résidu peut contenir du tératome, insensible à la chimiothérapie.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Curage chirurgical", "Surveillance simple", "Radiothérapie", "Ponction à l’aiguille fine")))
C(Carte("v71-313-17", "313-10", "signes", "La lampe derrière la bourse", "unique", 1,
    "Grosse bourse indolore qui laisse passer la lumière : quel diagnostic ?",
    ["Hydrocèle"],
    ["Liquide dans la vaginale", "Testicule non palpable"],
    "Diagnostic",
    "Le liquide masque le testicule à la palpation.",
    ("CCAFU · Recommandations françaises du comité de cancérologie de l’AFU, tumeurs germinales du testicule", "https://www.urofrance.org"), saisie=unique("+Hydrocèle", "Cancer du testicule", "Hernie inguino-scrotale", "Hématocèle")))
C(Carte("v71-313-18", "313-06", "prises-en-charge", "Avant le bloc", "unique", 7,
    "Masse testiculaire suspecte à 26 ans : quelle mesure de fertilité avant l’opération ?",
    ["Conservation du sperme"],
    ["CECOS", "Traitements toxiques à venir"],
    "Mesure",
    "On ne retarde pas la chirurgie si l’état ne le permet pas.",
    ("Collège français des urologues · Référentiel, item 313 Tumeurs du testicule", "https://www.urofrance.org"), saisie=unique("+Conservation du sperme", "Injection de testostérone", "Dosage de l’AMH", "Ponction de l’hydrocèle")))
