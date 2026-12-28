"""Item 301 · Tumeurs du côlon et du rectum."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SNFGE = ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd")
CDU = ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org")
INCA = ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr")
HAS = ("HAS · Endoscopie digestive basse : indications en dehors du dépistage en population, 2013 ; surveillance après polypectomie", "https://www.has-sante.fr")

LOT = Lot(items=[301], theme={301: "gastro"}, icone={301: "onco"}, etiquette={301: "Cancer colorectal"})
C = LOT.cartes.append

C(Carte("ccr-histo", "301-01", "maladies", "Types histologiques des tumeurs colorectales", "sort", 2,
    "Range chaque tumeur colorectale : bénigne ou maligne ?",
    ["Adénocarcinome majoritaire parmi les malignes ; adénome, polype hyperplasique bénins"],
    ["Adénocarcinome", "Lieberkühnien"],
    "Histologie",
    "Tumeurs bénignes : polypes adénomateux (tubuleux, tubulo-villeux, villeux), lésions festonnées (polype hyperplasique, adénome ou lésion festonnée sessile), polypes juvéniles et hamartomateux, lipome. Tumeurs malignes : adénocarcinome lieberkühnien dans plus de 95 % des cas (dont la variante mucineuse ou colloïde muqueuse), plus rarement tumeurs neuroendocrines, lymphomes, GIST ; carcinome épidermoïde au niveau du canal anal (autre entité).",
    CDU, saisie=tri("Bénigne", "Maligne", a=["Adénome tubuleux", "Polype hyperplasique", "Lipome"], b=["Adénocarcinome lieberkühnien", "Adénocarcinome mucineux", "Lymphome"])))
C(Carte("ccr-lesions-risque", "301-02", "etiologies", "Lésions à risque de cancer colorectal", "multi", 2,
    "Lésions coliques augmentant le risque de cancer ultérieur ?",
    ["Adénome avancé, lésion festonnée, MICI colique ancienne, polypose"],
    ["Taille et histologie", "MICI ancienne"],
    "Lésions à risque",
    "Augmentent le risque de cancer : adénomes, surtout avancés (taille ≥ 10 mm, contingent villeux, dysplasie de haut grade) et multiples (≥ 3) ; lésions festonnées sessiles (voie festonnée) ; MICI à atteinte colique étendue et ancienne (RCH, Crohn colique, plus de 8 à 10 ans d’évolution) ; polyposes (PAF et autres). Les polypes hyperplasiques de petite taille du rectosigmoïde, la diverticulose et les hémorroïdes n’augmentent pas le risque.",
    CDU, saisie=multiple("+Adénome de 15 mm à contingent villeux", "+Lésion festonnée sessile", "+Rectocolite hémorragique pancolique depuis 12 ans", "Polype hyperplasique rectal de 3 mm", "Diverticulose sigmoïdienne", "Hémorroïdes")))
C(Carte("ccr-acp", "301-03", "methodologie", "Compte-rendu anatomopathologique", "match", 3,
    "Associe chaque terme du compte-rendu ACP à sa signification.",
    ["pT : profondeur ; pN : ganglions ; R0 : exérèse complète"],
    ["TNM", "12 ganglions"],
    "Compte-rendu ACP",
    "Vocabulaire du compte-rendu ACP d’une pièce de colectomie : pT, profondeur d’envahissement pariétal (Tis intramuqueux, T1 sous-muqueuse, T2 musculeuse, T3 sous-séreuse, T4 séreuse ou organes voisins) ; pN, nombre de ganglions envahis sur le nombre examiné (au moins 12 ganglions requis) ; R0, marges saines ; emboles vasculaires, engainements périnerveux, budding, statut MMR ou MSI (instabilité microsatellitaire), RAS et BRAF pour le pronostic et le traitement.",
    CDU, saisie=appariement(("pT", "Profondeur d’envahissement pariétal"), ("pN", "Ganglions envahis sur examinés"), ("R0", "Exérèse complète, marges saines"), ("MSI", "Instabilité microsatellitaire"))))
C(Carte("ccr-polype-def", "301-04", "maladies", "Polype et polypose", "single", 1,
    "Définition d’une polypose colique ?",
    ["Plus de 10 polypes coliques"],
    ["Polype : saillie muqueuse", "Héréditaire"],
    "Polypose",
    "Un polype est une lésion faisant saillie dans la lumière digestive à partir de la muqueuse, quelle que soit sa nature histologique (sessile, pédiculé ou plan). On parle de polypose au-delà d’environ 10 polypes (classiquement plus de 100 dans la PAF classique) ; les polyposes sont souvent héréditaires (PAF, polypose associée à MUTYH, polyposes hamartomateuses).",
    CDU, saisie=unique("+Plus de 10 polypes coliques", "Un polype de plus de 2 cm", "Un polype colique pédiculé", "Adénome en dysplasie de haut grade")))
C(Carte("ccr-filiation", "301-05", "mecanismes", "Filiation adénome-cancer", "order", 1,
    "Classe les étapes de la filiation adénome-cancer.",
    ["Muqueuse normale, adénome, dysplasie de haut grade, cancer intramuqueux, cancer invasif"],
    ["10 ans", "Voie APC"],
    "Filiation",
    "Plus de 80 % des cancers colorectaux naissent d’un adénome : muqueuse normale, adénome en dysplasie de bas grade puis de haut grade, cancer intramuqueux (pTis), puis cancer invasif franchissant la musculaire muqueuse. Cette séquence prend en moyenne une dizaine d’années, ce qui justifie le dépistage et l’exérèse des adénomes. Seule une minorité d’adénomes (environ 1 sur 30) devient un cancer, surtout les adénomes avancés.",
    CDU, saisie=ordre("Muqueuse normale", "Adénome en dysplasie de bas grade", "Dysplasie de haut grade", "Cancer intramuqueux", "Cancer invasif")))
C(Carte("ccr-decouverte", "301-06", "signes", "Circonstances de découverte", "multi", 1,
    "Circonstances de découverte d’un cancer colorectal ?",
    ["Rectorragies, anémie ferriprive, troubles du transit, dépistage, complication"],
    ["Dépistage organisé", "Complication révélatrice"],
    "Découverte",
    "Circonstances : dépistage (test immunologique fécal positif, coloscopie de surveillance) ; rectorragies ou méléna ; anémie ferriprive (surtout côlon droit) ; troubles récents du transit, douleurs abdominales, syndrome rectal (ténesme, épreintes, faux besoins) pour le rectum ; altération de l’état général ; masse palpable ; complication révélatrice : occlusion (côlon gauche), perforation, abcès, métastases hépatiques ; endocardite ou bactériémie à Streptococcus gallolyticus.",
    CDU, saisie=multiple("+Anémie ferriprive", "+Test immunologique fécal positif", "+Syndrome rectal", "+Occlusion colique", "+Endocardite à Streptococcus gallolyticus", "Ictère à bilirubine libre")))
C(Carte("ccr-surveillance", "301-07", "prises-en-charge", "Surveillance après polypectomie", "match", 3,
    "Associe chaque résultat de polypectomie à la coloscopie de contrôle.",
    ["1-2 petits adénomes : 5 ans ; adénome avancé ou ≥ 3 : 3 ans"],
    ["Exérèse complète", "Après 80 ans"],
    "Surveillance",
    "Après exérèse complète : 1 ou 2 adénomes de moins de 10 mm en dysplasie de bas grade, contrôle à 5 ans (certaines recommandations européennes 2020 renvoient au dépistage à 10 ans ; suivre la recommandation française enseignée). Adénome avancé (≥ 10 mm, villeux, dysplasie de haut grade) ou au moins 3 adénomes : coloscopie à 3 ans. Plus de 10 adénomes : contrôle à 1 an et avis génétique. Exérèse fragmentée d’un grand polype : contrôle du site à 3-6 mois. Coloscopie normale ensuite : contrôle à 5 ans.",
    HAS, saisie=appariement(("1 ou 2 adénomes de moins de 10 mm", "Coloscopie à 5 ans"), ("Adénome avancé", "Coloscopie à 3 ans"), ("Plus de 10 adénomes", "Contrôle à 1 an et avis génétique"), ("Exérèse fragmentée d’un grand polype", "Contrôle du site à 3-6 mois"))))
C(Carte("ccr-epid", "301-08", "sante-publique", "Épidémiologie du cancer colorectal", "truefalse", 2,
    "Épidémiologie du cancer colorectal en France : vrai ou faux ?",
    ["≈ 47 000 cas par an, 2e cause de décès par cancer, rectum ≈ un tiers"],
    ["Âge moyen 70 ans", "Dépistage 50-74 ans"],
    "Épidémiologie",
    "Environ 47 000 nouveaux cas par an en France (3e cancer chez l’homme, 2e chez la femme) et environ 17 000 décès (2e cause de décès par cancer). Le rectum représente environ un tiers des localisations. Âge moyen au diagnostic autour de 70 ans, rare avant 50 ans. Survie à 5 ans d’environ 60 %, plus de 90 % au stade localisé. Dépistage organisé par test immunologique tous les 2 ans de 50 à 74 ans.",
    INCA, saisie=vrai_faux("V Deuxième cause de décès par cancer en France | Cause rare de décès par cancer en France", "V Le rectum représente environ un tiers des cas | Le rectum représente 90 % des cas", "F Le pic d’incidence se situe avant 50 ans | La majorité des cas survient après 50 ans", "F Il touche environ 5 000 personnes par an | Il touche environ 47 000 personnes par an")))
C(Carte("ccr-fdr", "301-09", "etiologies", "Facteurs de risque du cancer colorectal", "sort", 1,
    "Range chaque facteur : augmente ou diminue le risque de cancer colorectal ?",
    ["Viande rouge, charcuterie, alcool, tabac, obésité augmentent ; activité physique, fibres diminuent"],
    ["Mode de vie", "Âge"],
    "Facteurs de risque",
    "Facteurs augmentant le risque : âge (> 50 ans), antécédents personnels ou familiaux d’adénome ou de cancer colorectal, MICI, prédispositions génétiques (Lynch, PAF), consommation de viande rouge et de charcuterie, alcool, tabac, surpoids et obésité, sédentarité, acromégalie. Facteurs protecteurs : activité physique, alimentation riche en fibres, aspirine au long cours (non recommandée en prévention primaire en population générale).",
    CDU, saisie=tri("Augmente le risque", "Diminue le risque", a=["Charcuterie", "Obésité", "Alcool", "Maladie de Crohn colique"], b=["Activité physique", "Alimentation riche en fibres"])))
C(Carte("ccr-genetique", "301-10", "prises-en-charge", "Indications d’une consultation d’oncogénétique", "multi", 3,
    "Indications d’une consultation d’oncogénétique devant un cancer colorectal ?",
    ["Cancer avant 60 ans, MSI, critères familiaux, polypose"],
    ["Syndrome de Lynch", "Statut MMR"],
    "Oncogénétique",
    "Le statut MMR/MSI est recherché sur toute tumeur colorectale. Consultation d’oncogénétique si : tumeur MSI ou perte d’expression MMR (hors hyperméthylation de MLH1 avec BRAF muté) ; cancer colorectal avant 60 ans ; deux apparentés au premier degré atteints de cancer du spectre de Lynch (côlon, endomètre, ovaire, voies urinaires, intestin grêle) dont un avant 50 ans ; antécédent personnel d’un autre cancer du spectre ; polypose (plus de 10 adénomes).",
    SNFGE, saisie=multiple("+Cancer colorectal diagnostiqué à 45 ans", "+Tumeur avec instabilité microsatellitaire", "+Plus de 10 adénomes coliques", "+Mère traitée pour un cancer de l’endomètre à 48 ans", "Cancer colorectal à 75 ans sans antécédent", "Diverticulose associée")))
C(Carte("ccr-paf", "301-11", "maladies", "Polypose adénomateuse familiale", "truefalse", 2,
    "Polypose adénomateuse familiale : vrai ou faux ?",
    ["Mutation APC autosomique dominante, centaines d’adénomes, colectomie prophylactique"],
    ["Adolescence", "Duodénum"],
    "PAF",
    "La PAF est liée à une mutation constitutionnelle du gène APC, transmise sur le mode autosomique dominant : des centaines à des milliers d’adénomes colorectaux apparaissent dès l’adolescence, avec un risque de cancer de près de 100 % vers 40 ans en l’absence de traitement. Surveillance endoscopique dès 10-12 ans chez les apparentés porteurs, colectomie prophylactique (souvent coloproctectomie) ; surveillance du duodénum (adénomes, ampullome), tumeurs desmoïdes, hypertrophie de l’épithélium pigmentaire rétinien. La polypose associée à MUTYH est récessive.",
    SNFGE, saisie=vrai_faux("V Transmission autosomique dominante | Transmission autosomique récessive", "V Mutation du gène APC | Mutation du gène MLH1", "F Le risque de cancer est d’environ 10 % | Le risque de cancer est proche de 100 % sans colectomie", "V Le duodénum doit aussi être surveillé | Le duodénum n’a pas à être surveillé")))
C(Carte("ccr-examen", "301-12", "signes", "Examen clinique d’un cancer colorectal", "multi", 1,
    "Gestes de l’examen clinique devant une suspicion de cancer colorectal ?",
    ["Palpation abdominale, foie, aires ganglionnaires, toucher rectal"],
    ["Aire ganglionnaire", "Carcinose"],
    "Examen clinique",
    "Examen clinique : état général (poids, OMS), signes d’anémie, palpation abdominale (masse, hépatomégalie nodulaire, ascite évoquant une carcinose), aires ganglionnaires dont le ganglion de Troisier sus-claviculaire gauche, toucher rectal systématique (tumeur du bas rectum : distance à la marge anale, mobilité, extension circonférentielle, nodules de carcinose dans le cul-de-sac de Douglas), toucher vaginal chez la femme pour le rectum.",
    CDU, saisie=multiple("+Toucher rectal", "+Palpation du foie", "+Recherche d’un ganglion de Troisier", "+Recherche d’une ascite", "Fond d’œil", "Signe de Babinski")))
C(Carte("ccr-premiere", "301-13", "imagerie", "Examen de première intention", "single", 1,
    "Rectorragies et anémie ferriprive à 62 ans : examen de première intention ?",
    ["Coloscopie totale avec biopsies"],
    ["Anesthésie générale", "Préparation colique"],
    "Endoscopie",
    "Devant des symptômes évoquant une tumeur colorectale, l’examen de référence est la coloscopie totale avec biopsies (sous anesthésie, après préparation colique) : elle localise la tumeur, permet le diagnostic histologique et recherche des lésions synchrones. Le test immunologique fécal est un outil de dépistage chez les sujets asymptomatiques, pas un examen diagnostique devant des symptômes. Coloscopie virtuelle (coloscanner) si coloscopie incomplète ou contre-indiquée.",
    CDU, saisie=unique("+Coloscopie avec biopsies", "Test immunologique fécal", "Dosage de l’ACE", "Scanner abdominopelvien injecté")))
C(Carte("ccr-explorations", "301-14", "imagerie", "Examens endoscopiques et radiologiques", "match", 2,
    "Associe chaque examen à son indication dans le cancer colorectal.",
    ["Coloscopie : diagnostic ; scanner TAP : extension ; IRM pelvienne : rectum"],
    ["Écho-endoscopie", "Coloscanner"],
    "Explorations",
    "Coloscopie totale : diagnostic et biopsies, recherche de lésions synchrones. Coloscanner : coloscopie incomplète ou contre-indiquée. Scanner thoraco-abdomino-pelvien injecté : bilan d’extension à distance. IRM pelvienne : bilan locorégional du cancer du rectum (marge circonférentielle, mésorectum). Écho-endoscopie rectale : petites tumeurs rectales (T1, T2). TEP-scanner : non systématique (récidive, ACE élevé isolé, doute sur une métastase).",
    SNFGE, saisie=appariement(("Coloscopie totale", "Diagnostic et biopsies"), ("Scanner thoraco-abdomino-pelvien", "Extension à distance"), ("IRM pelvienne", "Extension locorégionale du rectum"), ("Coloscanner", "Coloscopie incomplète"))))
C(Carte("ccr-extension", "301-15", "imagerie", "Bilan d’extension du cancer du côlon", "multi", 2,
    "Bilan initial d’un adénocarcinome colique prouvé ?",
    ["Scanner thoraco-abdomino-pelvien injecté, ACE, coloscopie totale"],
    ["Foie", "Poumon"],
    "Bilan",
    "Bilan d’un cancer du côlon : examen clinique, coloscopie totale (lésions synchrones), scanner thoraco-abdomino-pelvien avec injection (métastases hépatiques, pulmonaires, carcinose), dosage de l’ACE (valeur pronostique et de suivi, pas diagnostique), évaluation de l’état général et des comorbidités. IRM hépatique si doute au scanner. Pas d’IRM pelvienne pour le côlon (réservée au rectum). Discussion en réunion de concertation pluridisciplinaire.",
    SNFGE, saisie=multiple("+Scanner thoraco-abdomino-pelvien injecté", "+Dosage de l’ACE", "+Coloscopie totale", "IRM pelvienne", "Scintigraphie osseuse", "TEP-scanner")))
C(Carte("ccr-traitement", "301-16", "prises-en-charge", "Traitement des cancers localisés", "match", 3,
    "Associe chaque situation au traitement de référence.",
    ["Côlon : colectomie ± chimio ; rectum moyen-bas : radiochimiothérapie puis exérèse du mésorectum"],
    ["RCP", "Stade III"],
    "Traitement",
    "Côlon localisé : colectomie avec curage ganglionnaire (au moins 12 ganglions) ; chimiothérapie adjuvante (FOLFOX ou CAPOX, 3 à 6 mois) si stade III (N+), à discuter pour certains stades II à haut risque. Polype dégénéré pT1 à faible risque réséqué en endoscopie : surveillance. Rectum moyen ou bas localement avancé (T3-T4 ou N+) : traitement néoadjuvant (radiochimiothérapie ou traitement néoadjuvant total) puis proctectomie avec exérèse totale du mésorectum. Tumeur dMMR/MSI du rectum : immunothérapie possible en RCP.",
    SNFGE, saisie=appariement(("Cancer du côlon N+", "Colectomie puis chimiothérapie adjuvante"), ("Cancer du côlon pT2 N0", "Colectomie seule"), ("Cancer du bas rectum T3 N+", "Radiochimiothérapie puis exérèse du mésorectum"), ("Adénome dégénéré pT1 bas risque réséqué", "Surveillance endoscopique"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ccr-decouverte": "ccr-depistage-test",
    "ccr-polype-def": "edn-301-04-v58",
    "ccr-histo": "lot-301-01",
    "ccr-lesions-risque": "lot-301-02",
    "ccr-acp": "lot-301-03",
    "ccr-filiation": "lot-301-05",
    "ccr-surveillance": "lot-301-07",
    "ccr-epid": "lot-301-08",
    "ccr-fdr": "lot-301-09",
    "ccr-genetique": "lot-301-10",
    "ccr-paf": "lot-301-11",
    "ccr-examen": "lot-301-12",
    "ccr-premiere": "lot-301-13",
    "ccr-explorations": "lot-301-14",
    "ccr-extension": "lot-301-15",
    "ccr-traitement": "lot-301-16"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ccr-v-occl", "301-06", "complications", "Découverte d’un cancer colorectal", "single", 6,
    "Sujet âgé, arrêt des matières et des gaz, distension : cause à évoquer ?",
    ["Cancer du côlon gauche"],
    ["Sténose", "Sigmoïde", "Progressif"],
    "Occlusion basse",
    "Circonstances de découverte : rectorragies, anémie ferriprive, troubles du transit récents, douleurs, altération de l’état général, dépistage (test immunologique fécal), complications (occlusion par cancer du côlon gauche, perforation, métastases hépatiques).",
    CDU, saisie=unique("+Cancer du côlon gauche", "Iléus paralytique postopératoire", "Appendicite", "Hernie hiatale")))
C(Carte("ccr-v-tr", "301-12", "signes", "Examen clinique d’un cancer colorectal", "truefalse", 6,
    "Examen clinique devant une suspicion de cancer colorectal : vrai ou faux ?",
    ["Abdomen, foie, ganglions, toucher rectal"],
    ["Doigt", "Hépatomégalie", "Sus-claviculaire"],
    "Complet",
    "Examen : palpation abdominale (masse, ascite), recherche d’une hépatomégalie (métastases), des aires ganglionnaires (ganglion de Troisier), toucher rectal (tumeur du bas rectum, distance de la marge anale), état général et nutritionnel.",
    CDU, saisie=vrai_faux("V Le toucher rectal fait partie de l’examen | Le toucher rectal est superflu dans l’examen",
                          "V On palpe le foie à la recherche de métastases | On palpe le foie à la recherche de calculs",
                          "F Les aires ganglionnaires ne sont pas examinées | Le ganglion de Troisier est recherché")))
C(Carte("ccr-v-colo", "301-13", "imagerie", "Examen de première intention", "single", 6,
    "Test immunologique fécal positif dans le dépistage organisé. Examen suivant ?",
    ["Coloscopie"],
    ["Biopsies", "Polypes", "Anesthésie"],
    "Exploration totale",
    "Examen de première intention : coloscopie totale avec biopsies (après test fécal positif, rectorragies, anémie ferriprive, symptômes). Coloscanner si coloscopie incomplète ou contre-indiquée. Bilan d’extension : scanner thoraco-abdomino-pelvien, ACE.",
    INCA, saisie=unique("+Coloscopie", "Coloscanner", "Nouveau test fécal", "Échographie abdominale")))
C(Carte("ccr-v-fam", "301-09", "etiologies", "Risque familial de cancer colorectal", "single", 6,
    "Père opéré d’un cancer colorectal à 58 ans. Dépistage de l’enfant ?",
    ["Coloscopie dès 45 ans"],
    ["Premier degré", "Risque élevé", "Avant 65 ans"],
    "Pas le test fécal",
    "Facteurs de risque : âge, antécédent personnel ou familial (parent du premier degré atteint avant 65 ans, ou deux parents) : coloscopie dès 45 ans ou 10 ans avant l’âge du diagnostic du parent ; MICI, syndrome de Lynch, PAF : risque très élevé. Alimentation (viande rouge, charcuterie), alcool, tabac, obésité, sédentarité.",
    HAS, saisie=unique("+Coloscopie dès 45 ans", "Test fécal à 50 ans", "Coloscanner à 60 ans", "Dépistage non indiqué")))
C(Carte("ccr-w-decouv", "301-06", "signes", "Circonstances de découverte", "single", 6,
    "Cancer du côlon droit : circonstance de découverte typique ?",
    ["Anémie ferriprive"],
    ["Saignement occulte", "Asthénie", "Carence martiale"],
    "Côlon droit",
    "Circonstances de découverte : dépistage organisé (test immunologique), rectorragies, troubles du transit récents, douleurs, anémie ferriprive (surtout côlon droit), masse, complications (occlusion, perforation), métastases hépatiques.",
    CDU, saisie=unique("+Anémie ferriprive", "Ictère", "Dysphagie", "Hématémèse abondante d’emblée")))
C(Carte("ccr-w-tr", "301-12", "signes", "Examen clinique", "single", 6,
    "Suspicion de cancer colorectal : geste d’examen indispensable ?",
    ["Toucher rectal"],
    ["Rectum bas", "Doigt", "Sang"],
    "Examen proctologique",
    "Examen clinique : état général, palpation abdominale (masse, hépatomégalie, ascite), toucher rectal (tumeur du bas rectum, sang), aires ganglionnaires (Troisier), recherche de carcinose.",
    SNFGE, saisie=unique("+Toucher rectal", "Toucher vaginal", "Examen des pouls pédieux", "Auscultation cardiaque prolongée")))
C(Carte("ccr-w-exam1", "301-13", "imagerie", "Examens de première intention", "single", 6,
    "Cancer colique prouvé : bilan d’extension de référence ?",
    ["Scanner thoraco-abdomino-pelvien"],
    ["Injecté", "Foie", "Poumon"],
    "Imagerie d’extension",
    "Bilan d’un cancer colique : coloscopie complète avec biopsies, scanner thoraco-abdomino-pelvien injecté, ACE. Rectum : IRM pelvienne et écho-endoscopie pour le bilan locorégional.",
    SNFGE, saisie=unique("+Scanner thoraco-abdomino-pelvien", "TEP-scanner", "Échographie abdominale", "Scintigraphie osseuse de première intention")))
C(Carte("ccr-w-fdr", "301-09", "etiologies", "Facteurs de risque", "single", 6,
    "Facteur alimentaire qui augmente le risque de cancer colorectal ?",
    ["Viande rouge et charcuterie"],
    ["Alimentation", "Transformées", "Cuisson"],
    "Facteur nutritionnel",
    "Facteurs de risque : âge, antécédents personnels ou familiaux de cancer colorectal ou d’adénome avancé, MICI, syndromes héréditaires (Lynch, PAF), viande rouge et charcuterie, alcool, tabac, obésité, sédentarité. Protecteurs : fibres, activité physique.",
    CDU, saisie=unique("+Viande rouge et charcuterie", "Fibres alimentaires", "Produits laitiers", "Fruits et légumes frais en quantité")))
C(Carte("ccr-w-histo", "301-01", "maladies", "Types histologiques", "single", 6,
    "Type histologique du cancer colorectal le plus fréquent ?",
    ["Adénocarcinome lieberkühnien"],
    ["Glandulaire", "Plus de 90 %", "Muqueuse"],
    "Type dominant",
    "Tumeurs malignes colorectales : adénocarcinome lieberkühnien (> 90 %), adénocarcinome mucineux, rarement tumeurs neuroendocrines, lymphomes, GIST. Tumeurs bénignes : polypes adénomateux, hyperplasiques, festonnés, lipomes.",
    CDU, saisie=unique("+Adénocarcinome lieberkühnien", "Carcinome épidermoïde", "Lymphome", "Tumeur neuroendocrine bien différenciée")))
C(Carte("ccr-w-polyp", "301-04", "maladies", "Polypes et polyposes", "single", 6,
    "Polypose adénomateuse familiale : gène muté ?",
    ["APC"],
    ["Autosomique dominant", "Centaines d’adénomes", "Colectomie"],
    "Génétique",
    "Polype : lésion en saillie dans la lumière. Polypose : nombreux polypes (> 10 à 100 selon le type). PAF : mutation de APC, transmission autosomique dominante, centaines d’adénomes dès l’adolescence, colectomie prophylactique.",
    CDU, saisie=unique("+APC", "MLH1", "BRCA1", "KRAS sur les adénomes sporadiques")))
C(Carte("ccr-w-filiation", "301-05", "mecanismes", "Filiation adénome-cancer", "single", 6,
    "Durée moyenne de la transformation d’un adénome en cancer ?",
    ["≈ 10 ans"],
    ["Séquence", "Dysplasie", "Dépistage"],
    "Délai d’évolution",
    "Filiation adénome-cancer : la plupart des cancers colorectaux naissent d’un adénome ; transformation en ≈ 10 ans ; risque accru si taille ≥ 1 cm, contingent villeux, dysplasie de haut grade. L’exérèse des adénomes prévient le cancer.",
    CDU, saisie=unique("+≈ 10 ans", "≈ 6 mois", "≈ 40 ans", "Quelques semaines après l’apparition")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("ccr-s-dec1", "301-06", "signes", "Cancer du rectum", "single", 5,
    "Rectorragies avec faux besoins et ténesme : localisation à évoquer ?",
    ["Cancer du rectum"],
    ["Syndrome rectal", "Toucher rectal", "Épreintes"],
    "Découverte",
    "Circonstances de découverte d’un cancer colorectal : rectorragies, anémie ferriprive (côlon droit), troubles du transit récents, syndrome rectal (faux besoins, ténesme, épreintes) dans le cancer du rectum, douleurs abdominales, altération de l’état général, occlusion, perforation, dépistage ou coloscopie de surveillance.",
    SNFGE, saisie=unique("+Cancer du rectum", "Cancer du côlon droit", "Hémorroïdes internes", "Fissure anale")))
C(Carte("ccr-s-dec2", "301-06", "signes", "Découverte", "truefalse", 5,
    "Circonstances de découverte du cancer colorectal : vrai ou faux ?",
    ["Dépistage, occlusion, AEG"],
    ["Surveillance", "Asymptomatique", "Complication"],
    "Découverte",
    "Le cancer colorectal peut être découvert au dépistage (test immunologique fécal), lors d’une coloscopie de surveillance, par des symptômes (rectorragies, anémie, troubles du transit, douleurs, altération de l’état général) ou une complication (occlusion, perforation).",
    SNFGE, saisie=vrai_faux("V Il peut être découvert lors d’une occlusion | Il n’est découvert qu’au stade de métastases",
                            "V Une coloscopie de surveillance peut le révéler | Une coloscopie de surveillance ne le révèle pas",
                            "V Une altération de l’état général peut révéler | L’état général est préservé jusqu’aux métastases")))
C(Carte("ccr-s-ex1", "301-13", "imagerie", "Test fécal et symptômes", "single", 5,
    "Rectorragies : place du test immunologique fécal ?",
    ["Test fécal inutile, coloscopie d’emblée"],
    ["Asymptomatique", "Dépistage", "Symptôme"],
    "Indication",
    "Le test immunologique fécal est un outil de dépistage chez les sujets asymptomatiques ; devant des symptômes évoquant une tumeur colorectale, ou après test positif, coloscopie totale avec biopsies ; bilan d’extension : scanner TAP, ACE ; écho-endoscopie ou IRM pour le bilan locorégional du rectum.",
    HAS, saisie=unique("+Test fécal inutile, coloscopie d’emblée", "Test fécal d’abord", "Test fécal à répéter dans 2 ans", "Test fécal puis échographie abdominale")))
C(Carte("ccr-s-ex2", "301-13", "imagerie", "Bilan locorégional du rectum", "single", 6,
    "Cancer du rectum : examen de référence du bilan locorégional ?",
    ["IRM pelvienne"],
    ["Mésorectum", "Marge circonférentielle", "Stadification"],
    "Bilan local",
    "Cancer du rectum : IRM pelvienne (extension au mésorectum, marge circonférentielle), complétée par une écho-endoscopie rectale pour les petites tumeurs ; scanner thoraco-abdomino-pelvien pour l’extension à distance.",
    INCA, saisie=unique("+IRM pelvienne", "Échographie abdominale", "TEP-scanner", "Radiographie de l’abdomen")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("ccr-q-fdr1", "301-09", "etiologies", "Facteurs protecteurs", "multi", 4,
    "Facteurs diminuant le risque de cancer colorectal ?",
    ["Activité physique", "Fibres alimentaires", "Aspirine au long cours"],
    ["Protection", "Mode de vie", "Prévention"],
    "Protecteurs",
    "Facteurs de risque : âge, viande rouge et charcuterie, alcool, tabac, obésité, sédentarité, MICI, antécédent familial (parent du premier degré atteint avant 65 ans → coloscopie dès 45 ans) ; protecteurs : activité physique, fibres, aspirine au long cours (non recommandée en prévention primaire en population générale).",
    INCA, saisie=multiple("+Activité physique", "+Fibres alimentaires", "+Aspirine au long cours", "Charcuterie", "Tabagisme")))
C(Carte("ccr-q-fdr2", "301-09", "etiologies", "MICI", "single", 5,
    "Maladie inflammatoire exposant au cancer colorectal ?",
    ["Rectocolite hémorragique"],
    ["Colite", "Inflammation", "Surveillance"],
    "Terrain",
    "Les MICI à atteinte colique étendue et ancienne (rectocolite hémorragique, maladie de Crohn colique) exposent au cancer colorectal et justifient une surveillance endoscopique.",
    SNFGE, saisie=unique("+Rectocolite hémorragique", "Syndrome de l’intestin irritable", "Diverticulose sigmoïdienne", "Hémorroïdes")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("ccr-h-pol1", "301-04", "maladies", "Polype : définition", "truefalse", 5,
    "Polypes et polyposes : vrai ou faux ?",
    ["Polype : saillie quelle que soit l’histologie"],
    ["Muqueuse", "Lumière"],
    "Définition",
    "Un polype est une lésion faisant saillie dans la lumière digestive à partir de la muqueuse, quelle que soit sa nature histologique (adénome, hyperplasique, hamartome). Polypose : plus de 10 polypes ; PAF liée à APC.",
    SNFGE, saisie=vrai_faux("V Un polype hyperplasique reste un polype | Un polype hyperplasique n’est pas un polype",
                          "V La polypose adénomateuse familiale est liée au gène APC | La polypose adénomateuse familiale est liée au gène BRCA1",
                          "F Une polypose désigne au moins 3 polypes | Une polypose désigne plus de 10 polypes")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("ccr-g-ex1", "301-12", "signes", "CCR : examen du foie", "single", 5,
    "Cancer colorectal : signe d’examen évoquant des métastases hépatiques ?",
    ["Hépatomégalie nodulaire"],
    ["Palpation", "Extension"],
    "Examen",
    "Examen devant une suspicion de cancer colorectal : état général, palpation abdominale (masse), du foie (hépatomégalie nodulaire), recherche d’ascite (carcinose), aires ganglionnaires (Troisier), toucher rectal, toucher vaginal chez la femme.",
    SNFGE, saisie=unique("+Hépatomégalie nodulaire", "Splénomégalie isolée", "Circulation veineuse collatérale", "Ictère cutanéo-muqueux")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ccr-f-fil1", "301-05", "seuils", "Adénome : taille", "single", 5,
    "Adénome colique : taille associée à un risque accru de transformation ?",
    ["≥ 1 cm"],
    ["Diamètre", "Risque"],
    "Facteur",
    "Plus de 80 % des cancers colorectaux naissent d’un adénome ; la séquence adénome-cancer prend en moyenne une dizaine d’années ; risque accru si taille ≥ 1 cm, contingent villeux, dysplasie de haut grade, adénomes multiples.",
    SNFGE, saisie=unique("+≥ 1 cm", "≥ 1 mm", "≥ 5 cm", "≥ 3 mm")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ccr-d-hist1", "301-01", "maladies", "Polype festonné", "single", 4,
    "Polype colique précancéreux du côlon droit, plan et festonné : type ?",
    ["Lésion sessile du groupe dentelé"],
    ["Côlon droit", "Voie alternative"],
    "Histologie",
    "Tumeurs coliques : bénignes : polypes adénomateux (tubuleux, tubulo-villeux, villeux), lésion festonnée sessile, polypes hyperplasiques, hamartomateux (Peutz-Jeghers, polypose juvénile) ; malignes : adénocarcinome lieberkühnien (95 %), dont colloïde muqueuse, plus rarement tumeurs neuroendocrines, lymphomes ; carcinome épidermoïde au niveau du canal anal.",
    SNFGE, saisie=unique("+Lésion sessile du groupe dentelé", "Polype hamartomateux", "Polype inflammatoire", "Lipome sous-muqueux")))
C(Carte("ccr-d-hist2", "301-01", "maladies", "Cancer du canal anal", "single", 5,
    "Cancer du canal anal : type histologique habituel ?",
    ["Carcinome épidermoïde"],
    ["HPV", "Malpighien"],
    "Type",
    "Le canal anal est revêtu d’épithélium malpighien : carcinome épidermoïde lié à HPV.",
    SNFGE, saisie=unique("+Carcinome épidermoïde", "Adénocarcinome lieberkühnien", "Tumeur neuroendocrine", "Lymphome")))
C(Carte("ccr-d-hist3", "301-01", "maladies", "Adénomes", "single", 5,
    "Adénome colique au plus fort risque de cancérisation ?",
    ["Villeux"],
    ["Taille", "Dysplasie"],
    "Risque",
    "Le risque augmente avec la taille (> 1 cm), la composante villeuse et la dysplasie de haut grade.",
    SNFGE, saisie=unique("+Villeux", "Tubuleux de 3 mm", "Hyperplasique", "Inflammatoire")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ccr-n-gen2", "301-10", "biologie", "MLH1 hyperméthylé", "single", 5,
    "dMMR avec hyperméthylation de MLH1 et BRAF muté : origine ?",
    ["Sporadique"],
    ["Épigénétique", "Lynch"],
    "Origine",
    "Une perte de MLH1 par hyperméthylation du promoteur avec BRAF muté signe un cancer sporadique, pas un syndrome de Lynch : pas de consultation génétique pour ce seul motif.",
    SNFGE, saisie=unique("+Sporadique", "Syndrome de Lynch", "Polypose adénomateuse", "Syndrome de Peutz-Jeghers")))
C(Carte("ccr-n-loc1", "301-16", "prises-en-charge", "Cancer du côlon localisé", "multiple", 5,
    "Cancer du côlon stade III : traitement ?",
    ["Colectomie avec curage", "Chimiothérapie adjuvante"],
    ["Ganglions", "Oxaliplatine"],
    "Traitement",
    "Côlon : colectomie avec curage ganglionnaire (au moins 12 ganglions examinés) ; chimiothérapie adjuvante (FOLFOX ou CAPOX) 3 à 6 mois si stade III, à discuter pour certains stades II à haut risque. Rectum : traitement néoadjuvant (radiochimiothérapie ou traitement néoadjuvant total) puis exérèse totale du mésorectum ; tumeur dMMR/MSI du rectum : immunothérapie.",
    SNFGE, saisie=multiple("+Colectomie avec curage", "+Chimiothérapie adjuvante", "Radiothérapie première", "Surveillance simple", "Hormonothérapie")))
C(Carte("ccr-n-loc2", "301-16", "seuils", "Curage colique", "single", 5,
    "Colectomie carcinologique : nombre minimal de ganglions examinés ?",
    ["12"],
    ["Curage", "Staging"],
    "Seuil",
    "Au moins 12 ganglions doivent être examinés pour une stadification fiable.",
    INCA, saisie=unique("+12", "3", "30", "50")))
C(Carte("ccr-n-loc3", "301-16", "prises-en-charge", "Rectum dMMR", "single", 5,
    "Cancer du rectum dMMR/MSI localisé : traitement innovant ?",
    ["Immunothérapie"],
    ["Instabilité", "Préservation"],
    "Option",
    "Les tumeurs dMMR/MSI du rectum répondent remarquablement à l’immunothérapie anti-PD-1, permettant parfois d’éviter la chirurgie.",
    SNFGE, saisie=unique("+Immunothérapie", "Hormonothérapie", "Curiethérapie", "Thérapie anti-EGFR")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ccr-m-im1", "301-15", "imagerie", "Bilan du cancer du côlon", "multiple", 4,
    "Cancer du côlon : bilan d’imagerie initial ?",
    ["Scanner TAP", "IRM hépatique si doute", "Coloscopie complète"],
    ["Foie", "Poumon"],
    "Extension",
    "Bilan d’un cancer du côlon : examen clinique, coloscopie complète, scanner thoraco-abdomino-pelvien injecté, IRM hépatique si doute au scanner, ACE ; pas d’IRM pelvienne pour le côlon (réservée au rectum) ; évaluation de l’état général ; discussion en RCP.",
    INCA, saisie=multiple("+Scanner TAP", "+IRM hépatique si doute", "+Coloscopie complète", "IRM pelvienne", "Scintigraphie osseuse")))
C(Carte("ccr-m-acp1", "301-03", "methodologie", "Compte rendu ACP colique", "multiple", 5,
    "Pièce de colectomie : éléments du compte rendu ACP ?",
    ["Ganglions examinés", "Emboles vasculaires", "Engainements périnerveux", "Statut MSI"],
    ["pTNM", "Marges"],
    "ACP",
    "Compte rendu : type histologique, grade, pT (envahissement pariétal, organes voisins), pN avec au moins 12 ganglions requis, marges, emboles vasculaires, engainements périnerveux, budding ; statut MMR/MSI ; RAS pour le ciblage, BRAF pour le pronostic.",
    SNFGE, saisie=multiple("+Ganglions examinés", "+Emboles vasculaires", "+Engainements périnerveux", "+Statut MSI", "Statut HER2", "Récepteurs hormonaux")))
C(Carte("ccr-m-acp2", "301-03", "seuils", "Curage colique", "single", 4,
    "Colectomie pour cancer : ganglions minimum à examiner ?",
    ["12"],
    ["Curage", "pN"],
    "Qualité",
    "Au moins 12 ganglions doivent être examinés pour un pN fiable.",
    SNFGE, saisie=unique("+12", "3", "25", "6")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ccr-r-rec1", "301-14", "imagerie", "Cancer du rectum : bilan", "match", 5,
    "Associer examen et apport dans le cancer du rectum",
    ["Associer"],
    ["Pelvis", "Synchrones"],
    "Examens",
    "IRM pelvienne : extension pariétale et marge circonférentielle ; écho-endoscopie rectale : petites tumeurs rectales ; coloscopie complète : recherche de lésions synchrones (coloscanner si incomplète) ; scanner TAP : métastases ; un ACE élevé isolé ne fait pas le diagnostic.",
    INCA, saisie=appariement(("Marge circonférentielle", "IRM pelvienne"), ("Petite tumeur superficielle", "Écho-endoscopie"), ("Lésions synchrones", "Coloscopie complète"), ("Métastases", "Scanner TAP"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ccr-i-sur1", "301-07", "prises-en-charge", "Surveillance après adénomes", "match", 5,
    "Résultat de la coloscopie et contrôle : appariez.",
    ["Appariement"],
    ["Polypes", "Exérèse"],
    "Surveillance",
    "Recommandation française enseignée : 1 ou 2 adénomes < 10 mm sans dysplasie de haut grade : coloscopie à 5 ans. 3 adénomes ou plus, ou ≥ 10 mm, ou composante villeuse, ou dysplasie de haut grade : coloscopie à 3 ans. Exérèse fragmentée d’une lésion ≥ 20 mm : contrôle à 3-6 mois. Coloscopie normale ensuite : retour au dépistage. Certaines recommandations européennes 2020 renvoient au dépistage à 10 ans les adénomes à bas risque.",
    SNFGE, saisie=appariement(("1 ou 2 petits adénomes", "Coloscopie à 5 ans"), ("Adénome de 10 mm ou plus", "Coloscopie à 3 ans"), ("Exérèse fragmentée de 20 mm", "Contrôle à 3-6 mois"))))
C(Carte("ccr-i-sur2", "301-07", "prises-en-charge", "Dysplasie de haut grade : contrôle", "unique", 5,
    "Adénome de 6 mm en dysplasie de haut grade, exérèse complète : prochaine coloscopie ?",
    ["À 3 ans"],
    ["Haut risque", "Exérèse"],
    "Contrôle",
    "Après exérèse complète, un adénome avec dysplasie de haut grade, ≥ 10 mm ou ≥ 3 adénomes justifient une coloscopie à 3 ans ; si normale, contrôle ensuite à 5 ans.",
    SNFGE, saisie=unique("+À 3 ans", "À 10 ans", "À 1 mois", "Retour au test immunologique")))
C(Carte("ccr-i-sur3", "301-07", "prises-en-charge", "Après coloscopie de contrôle normale", "vrai_faux", 5,
    "Surveillance des adénomes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Recommandation", "Contrôle"],
    "Suivi",
    "Après exérèse complète d’adénomes à bas risque : coloscopie à 5 ans (recommandation française enseignée ; certaines recommandations européennes 2020 renvoient au dépistage à 10 ans). Coloscopie de contrôle normale : espacement des contrôles.",
    SNFGE, saisie=vrai_faux("V Bas risque : contrôle à 5 ans | Bas risque : contrôle à 1 an", "V Haut risque : contrôle à 3 ans | Haut risque : contrôle à 10 ans", "V Contrôle normal : surveillance espacée | Contrôle normal : surveillance rapprochée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ccr-l-paf1", "301-11", "maladies", "Polypose adénomateuse familiale", "truefalse", 3,
    "PAF : âge du risque et surveillance, vrai ou faux ?",
    ["Évaluer"],
    ["APC", "Côlon"],
    "Définition",
    "PAF (mutation APC, autosomique dominante) : des centaines à des milliers d’adénomes colorectaux apparaissent dès l’adolescence, avec un risque de cancer de près de 100 % vers 40 ans en l’absence de traitement. Manifestations extra-coliques : adénomes duodénaux, tumeurs desmoïdes, hypertrophie de l’épithélium pigmentaire rétinien. Surveillance endoscopique dès 10-12 ans chez les apparentés porteurs ; chirurgie prophylactique, souvent coloproctectomie.",
    SNFGE, saisie=vrai_faux("V Risque de cancer ≈ 100 % vers 40 ans | Risque de cancer ≈ 10 % vers 40 ans", "V Surveillance dès 10-12 ans | Surveillance dès 50 ans", "V Tumeurs desmoïdes associées | Tumeurs desmoïdes sans lien")))
C(Carte("ccr-l-paf2", "301-11", "signes", "PAF : manifestations extra-coliques", "multiple", 4,
    "PAF : manifestations extra-coliques ?",
    ["Tumeurs desmoïdes", "Adénomes duodénaux", "Hypertrophie de l’épithélium pigmentaire rétinien"],
    ["APC", "Syndrome"],
    "Extra-côlon",
    "Manifestations extra-coliques de la PAF : adénomes duodénaux et périampullaires (cancer duodénal, surveillance), tumeurs desmoïdes, hypertrophie congénitale de l’épithélium pigmentaire rétinien, ostéomes, kystes épidermoïdes (syndrome de Gardner).",
    INCA, saisie=multiple("+Tumeurs desmoïdes", "+Adénomes duodénaux", "+Hypertrophie de l’épithélium pigmentaire rétinien", "Taches café au lait", "Lentigines péribuccales")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ccr-c-exa1", "301-13", "imagerie", "Examens d’une tumeur colorectale", "match", 3,
    "Situation et examen de première intention : appariez.",
    ["Appariement"],
    ["Côlon", "Rectum"],
    "Examens",
    "Sujet asymptomatique 50-74 ans : test immunologique fécal (dépistage). Test fécal positif ou symptômes évocateurs : coloscopie totale après préparation colique. Cancer du rectum : IRM pelvienne pour le bilan locorégional, complétée par une écho-endoscopie rectale pour les petites tumeurs.",
    INCA, saisie=appariement(("Asymptomatique 50-74 ans", "Test immunologique fécal"), ("Test fécal positif", "Coloscopie totale"), ("Cancer du rectum", "IRM pelvienne"))))
C(Carte("ccr-c-exa2", "301-13", "imagerie", "Test fécal chez le symptomatique", "unique", 3,
    "Rectorragies et anémie : examen ?",
    ["Coloscopie"],
    ["Symptômes", "Côlon"],
    "Indication",
    "Devant des symptômes évoquant une tumeur colorectale, la coloscopie est d’emblée indiquée ; le test immunologique fécal est réservé au dépistage des sujets asymptomatiques.",
    HAS, saisie=unique("+Coloscopie", "Test immunologique fécal", "Coloscopie virtuelle de dépistage", "Lavement baryté")))
C(Carte("ccr-c-fdr1", "301-09", "etiologies", "Niveaux de risque de CCR", "match", 3,
    "Niveau de risque de cancer colorectal et dépistage : appariez.",
    ["Appariement"],
    ["Côlon", "Dépistage"],
    "Niveaux",
    "Risque moyen (50-74 ans) : test immunologique fécal. Risque élevé (parent du premier degré atteint avant 65 ans, ou deux parents) : coloscopie dès 45 ans ou 10 ans avant l’âge du diagnostic du parent ; MICI à atteinte colique étendue. Risque très élevé (Lynch, polypose adénomateuse familiale) : consultation d’oncogénétique et coloscopies rapprochées.",
    INCA, saisie=appariement(("Risque moyen", "Test immunologique fécal"), ("Parent du 1er degré avant 65 ans", "Coloscopie dès 45 ans"), ("Syndrome de Lynch", "Oncogénétique et coloscopies rapprochées"))))
C(Carte("ccr-c-fdr2", "301-09", "etiologies", "Dépistage familial", "unique", 3,
    "Père atteint à 48 ans d’un cancer colorectal : 1re coloscopie du fils ?",
    ["38 ans"],
    ["Famille", "Calcul"],
    "Calcul",
    "Parent du premier degré atteint avant 65 ans : coloscopie dès 45 ans ou 10 ans avant l’âge du diagnostic du parent (48 − 10 = 38 ans).",
    ("HAS · Cancer colorectal : sujets à risque élevé et très élevé (2017)", "https://www.has-sante.fr/jcms/c_2772744/fr/cancer-colorectal-modalites-de-depistage-et-de-prevention-chez-les-sujets-a-risque-eleve-et-tres-eleve"), saisie=unique("+38 ans", "50 ans", "65 ans", "25 ans")))
C(Carte("ccr-c-fdr3", "301-09", "etiologies", "Aspirine et prévention", "truefalse", 3,
    "Facteurs de risque du cancer colorectal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prévention", "Côlon"],
    "Facteurs",
    "Facteurs : âge, antécédents personnels ou familiaux de cancer colorectal ou d’adénome, MICI à atteinte colique étendue, alcool, tabac, viande rouge et charcuterie, obésité, sédentarité ; l’aspirine n’est pas recommandée en prévention primaire en population générale.",
    INCA, saisie=vrai_faux("V Aspirine non recommandée en population générale | Aspirine recommandée en population générale", "V MICI colique étendue : risque | MICI colique étendue : protection", "V Charcuterie favorisante | Charcuterie protectrice")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("ccr-q2-his1", "301-01", "maladies", "Histologie des tumeurs colorectales", "truefalse", 3,
    "Tumeurs coliques et anales : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Histologie"],
    "Histologie",
    "Tumeurs coliques bénignes : adénomes (tubuleux, villeux, festonnés), dont le risque augmente avec la taille, la composante villeuse et la dysplasie de haut grade. Malignes : adénocarcinome (dont colloïde muqueux), plus rarement tumeurs neuroendocrines, lymphomes. Le canal anal est revêtu d’épithélium malpighien : carcinome épidermoïde (HPV).",
    INCA, saisie=vrai_faux("V Côlon : adénocarcinome | Côlon : carcinome épidermoïde", "V Canal anal : épidermoïde | Canal anal : adénocarcinome", "V Risque croissant avec la taille | Risque indépendant de la taille")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("ccr-s2-ade1", "301-05", "mecanismes", "Filiation adénome-cancer", "truefalse", 2,
    "Séquence adénome-cancer colorectal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Polype"],
    "Filiation",
    "Plus de 80 % des cancers colorectaux naissent d’un adénome ; la séquence adénome-cancer prend en moyenne une dizaine d’années, ce qui justifie le dépistage et l’exérèse des polypes. Risque de transformation accru si taille ≥ 1 cm, contingent villeux, dysplasie de haut grade.",
    SNFGE, saisie=vrai_faux("V Environ 10 ans | Environ 10 semaines", "V > 80 % via un adénome | < 10 % via un adénome", "V Contingent villeux : risque accru | Contingent villeux : protecteur")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("ccr-u2-gen1", "301-10", "prises-en-charge", "Cancer colorectal : consultation d’oncogénétique", "multiple", 3,
    "Cancer colorectal : indications de consultation d’oncogénétique ?",
    ["Tumeur avec perte d’expression MMR (hors méthylation MLH1)", "Deux apparentés au 1er degré avec cancer du spectre de Lynch", "Antécédent personnel d’un autre cancer du spectre", "Polypose adénomateuse"],
    ["Côlon", "Hérédité"],
    "Oncogénétique",
    "Consultation d’oncogénétique si : tumeur MSI ou perte d’expression MMR (hors hyperméthylation de MLH1 avec BRAF muté), deux apparentés au premier degré atteints de cancer du spectre de Lynch dont un avant 50 ans, antécédent personnel d’un autre cancer du spectre, polypose (≥ 10 adénomes). Un seul apparenté atteint après 50 ans augmente le risque (coloscopie dès 45 ans), mais pas de consultation génétique pour ce seul motif.",
    SNFGE, saisie=multiple("+Tumeur avec perte d’expression MMR (hors méthylation MLH1)", "+Deux apparentés au 1er degré avec cancer du spectre de Lynch", "+Antécédent personnel d’un autre cancer du spectre", "+Polypose adénomateuse", "Un apparenté au 1er degré atteint à 70 ans", "Cancer colorectal sporadique à 80 ans sans antécédent familial")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ccr-w2-pol1", "301-04", "maladies", "Définition d’un polype", "unique", 1,
    "Polype digestif : définition ?",
    ["Saillie de la muqueuse dans la lumière"],
    ["Côlon", "Lésion"],
    "Relief",
    "Un polype est une lésion en saillie dans la lumière digestive à partir de la muqueuse, quelle que soit sa nature (adénome, hyperplasique, festonné, inflammatoire). Une polypose correspond à de nombreux polypes (plus de 100 dans la PAF classique).",
    SNFGE, saisie=unique("+Saillie de la muqueuse dans la lumière", "Ulcération creusante de la paroi", "Épaississement pariétal circonférentiel diffus", "Compression extrinsèque du tube digestif")))
C(Carte("ccr-w2-pol2", "301-04", "maladies", "Polyposes héréditaires", "match", 3,
    "Associer chaque situation à sa caractéristique.",
    ["Appariement"],
    ["Côlon", "Génétique"],
    "Nombre",
    "PAF classique : plus de 100 adénomes dès l’adolescence, transmission dominante (APC). PAF atténuée : 10 à 100 adénomes, plus tardive. Polypose associée à MUTYH : transmission récessive. Syndrome de Lynch : peu de polypes mais cancer précoce, transmission dominante.",
    SNFGE, saisie=appariement(("PAF classique", "Plus de 100 adénomes"), ("PAF atténuée", "10 à 100 adénomes"), ("Polypose MUTYH", "Transmission récessive"), ("Syndrome de Lynch", "Peu de polypes, cancer précoce"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ccr-x2-pt1", "301-03", "imagerie", "Stade T du cancer colorectal", "match", 2,
    "Associer chaque stade T à l’atteinte pariétale.",
    ["Appariement"],
    ["Côlon", "Pathologie"],
    "Paroi",
    "pTNM colorectal : Tis intramuqueux, T1 sous-muqueuse, T2 musculeuse, T3 sous-séreuse, T4 séreuse ou organes voisins. Le compte-rendu précise aussi les marges, les emboles, le nombre de ganglions (≥ 12), le statut MMR/MSI, RAS et BRAF pour le pronostic et le traitement.",
    INCA, saisie=appariement(("T1", "Sous-muqueuse"), ("T2", "Musculeuse"), ("T3", "Sous-séreuse"), ("T4", "Séreuse ou organes voisins"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("ccr-z2-rec1", "301-13", "imagerie", "Bilan locorégional du cancer du rectum", "match", 2,
    "Associer chaque examen du cancer colorectal à son rôle.",
    ["Appariement"],
    ["Côlon", "Tumeur"],
    "Imagerie",
    "Devant des symptômes évoquant une tumeur colorectale : coloscopie totale après préparation colique avec biopsies et recherche des lésions synchrones (le test immunologique n’est pas un examen diagnostique devant des symptômes). Cancer du rectum : IRM pelvienne pour le bilan locorégional, complétée par une écho-endoscopie rectale pour les petites tumeurs ; scanner thoraco-abdomino-pelvien pour l’extension.",
    CDU, saisie=appariement(("IRM pelvienne", "Bilan locorégional du rectum"), ("Écho-endoscopie rectale", "Petites tumeurs rectales"), ("Scanner thoraco-abdomino-pelvien", "Extension à distance"), ("Coloscopie totale", "Lésions synchrones"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ccr-b3-tr1", "301-12", "signes", "Toucher rectal : intérêt", "multiple", 2,
    "Toucher rectal dans un cancer du rectum : informations apportées ?",
    ["Distance à la marge anale", "Mobilité de la tumeur", "Nodules de carcinose"],
    ["Rectum", "Examen"],
    "Toucher",
    "Examen clinique devant un cancer colorectal : palpation abdominale (masse, hépatomégalie nodulaire, ascite évoquant une carcinose), aires ganglionnaires (Troisier), toucher rectal (tumeur du bas rectum : distance à la marge anale, mobilité, nodules de carcinose dans le cul-de-sac de Douglas), toucher vaginal chez la femme pour le rectum.",
    SNFGE, saisie=multiple("+Distance à la marge anale", "+Mobilité de la tumeur", "+Nodules de carcinose", "Taille des métastases hépatiques", "Statut KRAS de la tumeur")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ccr-c3-pafm1", "301-04", "maladies", "PAF : caractéristiques", "multiple", 2,
    "Polypose adénomateuse familiale : caractéristiques ?",
    ["Gène APC", "Transmission autosomique dominante", "Colectomie prophylactique"],
    ["Côlon", "Génétique"],
    "Caractéristiques",
    "Polype : saillie de la muqueuse dans la lumière, quelle que soit l’histologie ; polypose : plus de 10 polypes ; les polyposes sont souvent héréditaires : polypose adénomateuse familiale (gène APC, transmission autosomique dominante, centaines d’adénomes dès l’adolescence, cancer quasi constant sans colectomie prophylactique), polypose associée à MUTYH, polyposes hamartomateuses (Peutz-Jeghers, juvénile).",
    SNFGE, saisie=multiple("+Gène APC", "+Transmission autosomique dominante", "+Colectomie prophylactique", "Polypes hamartomateux", "Transmission liée à l’X")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ccr-d3-ris1", "301-02", "etiologies", "Lésions précancéreuses coliques", "multiple", 2,
    "Lésions coliques à risque de cancer ultérieur ?",
    ["Adénome de plus de 10 mm", "Lésion festonnée sessile", "RCH ancienne et étendue"],
    ["Côlon", "Polypes"],
    "Lésions",
    "Lésions coliques augmentant le risque de cancer : adénomes (risque selon taille ≥ 10 mm, contingent villeux, dysplasie de haut grade, nombre), lésions festonnées sessiles (côlon droit), MICI colique ancienne et étendue (RCH, Crohn colique, surtout avec cholangite sclérosante), polyposes (PAF, MUTYH) ; les polypes hyperplasiques de petite taille du rectosigmoïde ne comportent pas de risque.",
    SNFGE, saisie=multiple("+Adénome de plus de 10 mm", "+Lésion festonnée sessile", "+RCH ancienne et étendue", "Petit polype hyperplasique rectal", "Diverticulose sigmoïdienne")))
C(Carte("ccr-d3-histo1", "301-01", "maladies", "Tumeurs coliques : histologie", "match", 2,
    "Tumeur colorectale et caractère : appariez.",
    ["Appariement"],
    ["Côlon", "Histologie"],
    "Types",
    "Tumeurs coliques : bénignes (adénomes tubuleux, tubulo-villeux, villeux au plus fort risque ; lésions festonnées ; polypes hyperplasiques ; lipomes), malignes (adénocarcinome lieberkühnien dans plus de 95 % des cas, tumeurs neuroendocrines, lymphomes, GIST) ; canal anal : carcinome épidermoïde.",
    CDU, saisie=appariement(("Adénome villeux", "Fort risque de cancérisation"), ("Adénocarcinome lieberkühnien", "Cancer colique le plus fréquent"), ("Carcinome épidermoïde", "Canal anal"), ("Lipome", "Tumeur bénigne sous-muqueuse"))))
C(Carte("ccr-d3-ttt1", "301-16", "prises-en-charge", "Cancer colorectal localisé : traitement", "match", 2,
    "Situation de cancer colorectal et traitement : appariez.",
    ["Appariement"],
    ["Côlon", "Rectum"],
    "Traitements",
    "Cancers colorectaux localisés : côlon : colectomie avec curage (≥ 12 ganglions) puis chimiothérapie adjuvante si stade III (FOLFOX ou CAPOX) ; rectum moyen ou bas localement avancé : radiochimiothérapie ou traitement néoadjuvant total puis exérèse totale du mésorectum ; rectum dMMR/MSI : immunothérapie ; adénocarcinome superficiel : résection endoscopique possible.",
    CDU, saisie=appariement(("Côlon stade III", "Colectomie puis chimiothérapie"), ("Rectum bas localement avancé", "Traitement néoadjuvant puis exérèse"), ("Rectum dMMR/MSI", "Immunothérapie"), ("Lésion superficielle", "Résection endoscopique"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ccr-e3-bil1", "301-15", "imagerie", "Cancer du rectum : IRM", "unique", 2,
    "Cancer du rectum : examen du bilan locorégional ?",
    ["IRM pelvienne"],
    ["Rectum", "Bilan"],
    "Bilan",
    "Bilan initial d’un cancer colorectal : coloscopie complète avec biopsies, scanner thoraco-abdomino-pelvien injecté, ACE ; pour le rectum : IRM pelvienne (extension locorégionale, marge circonférentielle) ± écho-endoscopie rectale (petites tumeurs) ; TEP si doute sur des métastases.",
    SNFGE, saisie=unique("+IRM pelvienne", "Lavement baryté", "Échographie abdominale", "Coloscopie virtuelle")))
C(Carte("ccr-e3-acp1", "301-03", "methodologie", "ACP : résection R1", "unique", 2,
    "Compte rendu ACP : signification de R1 ?",
    ["Reliquat tumoral microscopique"],
    ["Côlon", "Anatomopathologie"],
    "Résection",
    "Compte rendu d’anatomie et cytologie pathologiques : type histologique, grade, pT (profondeur d’infiltration pariétale), pN (ganglions envahis sur ≥ 12 examinés), emboles vasculaires et périnerveux, marges : R0 (exérèse complète), R1 (reliquat microscopique), R2 (reliquat macroscopique) ; statut MSI/RAS/BRAF.",
    INCA, saisie=unique("+Reliquat tumoral microscopique", "Exérèse complète", "Reliquat macroscopique", "Récidive locale dans l’année suivante")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ccr-i3-bil1", "301-15", "imagerie", "Cancer du côlon : bilan initial", "multiple", 2,
    "Cancer du côlon : bilan initial ?",
    ["Scanner thoraco-abdomino-pelvien injecté", "Coloscopie complète", "IRM hépatique si doute"],
    ["Côlon", "Cancer"],
    "Bilan",
    "Bilan initial d’un cancer colorectal : examen clinique, évaluation de l’état général, coloscopie complète, scanner thoraco-abdomino-pelvien avec injection, ACE ; IRM hépatique si doute au scanner ; rectum : IRM pelvienne ± écho-endoscopie rectale ; discussion en réunion de concertation pluridisciplinaire.",
    INCA, saisie=multiple("+Scanner thoraco-abdomino-pelvien injecté", "+Coloscopie complète", "+IRM hépatique si doute", "TEP-scanner en première intention", "Scintigraphie osseuse systématique")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ccr-n3-img1", "301-15", "imagerie", "Cancer colorectal : bilan initial", "match", 2,
    "Associer chaque localisation de cancer colorectal à son bilan d’imagerie",
    ["Appariement"],
    ["Côlon", "Rectum"],
    "Bilan",
    "Bilan initial d’un cancer colorectal : examen clinique et évaluation de l’état général, coloscopie complète avec biopsies, ACE ; cancer du côlon : scanner thoraco-abdomino-pelvien injecté ; cancer du rectum : en plus IRM pelvienne ± écho-endoscopie rectale (tumeurs superficielles) ; discussion en réunion de concertation pluridisciplinaire.",
    SNFGE, saisie=appariement(("Extension à distance", "Scanner thoraco-abdomino-pelvien"), ("Extension locale du rectum", "IRM pelvienne"), ("Petite tumeur rectale superficielle", "Écho-endoscopie rectale"), ("Recherche de lésions synchrones", "Coloscopie complète"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ccr-u3-rec1", "301-08", "sante-publique", "Cancer colorectal : âge", "unique", 2,
    "Cancer colorectal : tranche d’âge de la majorité des cas ?",
    ["Après 50 ans"],
    ["Côlon", "Âge"],
    "Âge",
    "Épidémiologie du cancer colorectal : ≈ 47 000 nouveaux cas par an, deuxième cause de décès par cancer ; le rectum représente environ un tiers des cas ; plus de 90 % des cas après 50 ans (âge moyen au diagnostic ≈ 70 ans) ; dépistage organisé de 50 à 74 ans par test immunologique fécal.",
    INCA, saisie=unique("+Après 50 ans", "Avant 30 ans", "Entre 30 et 40 ans", "Uniquement après 90 ans")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-301-01", "301-05", "mecanismes", "Cancer colorectal", "unique", 5,
    "Quel gène est le plus souvent altéré au début de la filière adénome ?",
    ["APC"],
    ["Voie Wnt", "Polypose familiale"],
    "Génétique",
    "APC, puis KRAS, puis TP53 dans l’instabilité chromosomique.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+APC", "BRCA2", "RET", "CFTR")))
C(Carte("v70-301-02", "301-06", "signes", "Cancer colorectal", "unique", 4,
    "Constipation alternant avec diarrhée depuis un mois à 65 ans : quel examen ?",
    ["Coloscopie"],
    ["Cancer à exclure", "Trouble récent"],
    "Exploration",
    "Toute modification récente du transit après 50 ans impose une coloscopie.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Coloscopie", "Échographie du foie", "Coproculture", "Transit du grêle")))
C(Carte("v70-301-03", "301-06", "complications", "Cancer colorectal", "unique", 5,
    "Cancer du côlon perforé en amont : quel segment éclate par distension ?",
    ["Cæcum"],
    ["Valvule continente", "Diastatique"],
    "Anatomie",
    "La perforation diastatique touche le cæcum, segment le plus large.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Cæcum", "Transverse gauche", "Sigmoïde", "Angle gauche")))
C(Carte("v70-301-04", "301-12", "signes", "Cancer colorectal", "unique", 4,
    "Cancer colorectal : quelle aire ganglionnaire palper à distance ?",
    ["Sus-claviculaire gauche"],
    ["Ganglion de Troisier", "Canal thoracique"],
    "Sémiologie",
    "Le ganglion de Troisier traduit une dissémination abdominale.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Sus-claviculaire gauche", "Épitrochléenne", "Préauriculaire", "Poplitée")))
C(Carte("v70-301-05", "301-12", "signes", "Cancer colorectal", "unique", 5,
    "Toucher rectal : tumeur palpable à quelle distance maximale de la marge ?",
    ["7 à 8 cm"],
    ["Rectum bas et moyen", "Doigt"],
    "Seuil",
    "Le doigt explore les 7-8 derniers centimètres.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+7 à 8 cm", "2 à 3 cm", "15 à 18 cm", "20 à 25 cm")))
C(Carte("v70-301-06", "301-14", "imagerie", "Cancer colorectal", "unique", 5,
    "Quel examen évalue le mieux une petite tumeur superficielle du rectum ?",
    ["Écho-endoscopie rectale"],
    ["T1 ou T2", "Exérèse locale"],
    "Exploration",
    "Écho-endoscopie pour les T1-T2, IRM pour les T3-T4.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Écho-endoscopie rectale", "Coproscanner", "Scanner sans injection", "Lavement opaque")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-301-07", "301-02", "mecanismes", "Cancer colorectal", "unique", 5,
    "Quelle lésion précède la plupart des cancers du côlon ?",
    ["Adénome"],
    ["5 à 10 ans", "Polypectomie"],
    "Mécanisme",
    "La voie festonnée représente 15 à 20 % des cancers.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Adénome", "Diverticule", "Hémorroïde", "Lipome")))
C(Carte("v70-301-08", "301-02", "sante-publique", "Cancer colorectal", "unique", 6,
    "Apparenté du premier degré atteint à 50 ans : à quel âge débuter la coloscopie ?",
    ["40 ans"],
    ["Dix ans avant", "Tous les 5 ans"],
    "Repère",
    "45 ans ou 10 ans avant l’âge du cas index.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+40 ans", "20 ans", "60 ans", "70 ans")))
C(Carte("v70-301-09", "301-12", "biologie", "Cancer colorectal", "unique", 5,
    "Cancer du côlon opéré : quel marqueur suivre ?",
    ["ACE"],
    ["Tous les 3 mois", "Récidive"],
    "Biologie",
    "Pas de valeur de dépistage.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+ACE", "Calcitonine", "PSA", "AFP")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-301-10", "301-06", "complications", "Cancer colorectal", "unique", 7,
    "Endocardite à Streptococcus gallolyticus : que rechercher ?",
    ["Tumeur colique"],
    ["Coloscopie", "Ancien S. bovis"],
    "Complication",
    "Adénome ou cancer dans plus de la moitié des cas.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Tumeur colique", "Tumeur bronchique", "Foyer dentaire", "Ulcère gastrique")))
C(Carte("v70-301-11", "301-06", "signes", "Cancer colorectal", "unique", 6,
    "Masse palpable de la fosse iliaque droite et anémie : quel cancer ?",
    ["Cæcum"],
    ["Transit peu modifié", "Coloscopie complète"],
    "Sémiologie",
    "Le calibre large retarde l’occlusion.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Cæcum", "Angle gauche", "Sigmoïde", "Canal anal")))
C(Carte("v70-301-12", "301-12", "signes", "Cancer colorectal", "unique", 7,
    "Toucher rectal d’une tumeur : que note-t-on pour prévoir la chirurgie ?",
    ["Distance à la marge anale"],
    ["Mobilité", "Tonus du sphincter"],
    "Sémiologie",
    "Une tumeur fixée évoque un stade T4.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Distance à la marge anale", "Température locale", "Volume de la prostate", "Nombre de selles")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-301-13", "301-04", "signes", "Polyposes", "unique", 7,
    "Peutz-Jeghers : quel signe visible au visage ?",
    ["Lentigines des lèvres"],
    ["Taches brunes périorales", "Hamartomes du grêle"],
    "Sémiologie",
    "Invaginations répétées, risque de cancers.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Lentigines des lèvres", "Vitiligo", "Éruption en ailes de papillon", "Télangiectasies")))
C(Carte("v70-301-14", "301-05", "mecanismes", "Cancer colorectal", "unique", 8,
    "Voie festonnée du cancer colique : quel gène est muté ?",
    ["BRAF"],
    ["Côlon droit", "Hyperméthylation"],
    "Génétique",
    "Environ 15 à 20 % des cancers colorectaux.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+BRAF", "APC", "SMAD4", "BRCA2")))
C(Carte("v70-301-15", "301-10", "biologie", "Syndrome de Lynch", "unique", 7,
    "Cancer de l’endomètre à 45 ans : quelle analyse tumorale oriente vers Lynch ?",
    ["Protéines MMR"],
    ["Immunohistochimie", "Ou recherche MSI"],
    "Biologie",
    "MSH6 est souvent en cause dans l’endomètre.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Protéines MMR", "HER2", "Récepteurs hormonaux", "Ki-67")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-301-16", "301-05", "mecanismes", "Cancer colorectal", "unique", 7,
    "Séquence adénome-carcinome : quel oncogène est activé tôt ?",
    ["KRAS"],
    ["Après APC", "Avant TP53"],
    "Mécanisme",
    "Résistance aux anti-EGFR.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+KRAS", "TP53", "RB1", "HER2")))
C(Carte("v70-301-17", "301-13", "imagerie", "Cancer colorectal", "unique", 7,
    "Sténose tumorale infranchissable à l’endoscope : quel examen montre l’amont ?",
    ["Coloscanner"],
    ["Lésion synchrone à chercher", "Avant la chirurgie"],
    "Exploration",
    "À compléter après la chirurgie.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+Coloscanner", "Lavement baryté simple", "Échographie", "Vidéocapsule du grêle")))
C(Carte("v70-301-18", "301-13", "biologie", "Cancer colorectal", "unique", 7,
    "Cancer colique : à quoi sert l’ACE ?",
    ["Surveiller après traitement"],
    ["Prélèvement avant chirurgie", "Peu spécifique"],
    "Biologie",
    "Élevé aussi chez le fumeur.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+Surveiller après traitement", "Dépister", "Diagnostiquer", "Choisir l’anesthésie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-301-19", "301-03", "signes", "Cancer colorectal", "unique", 7,
    "Côlon : jusqu’où va une tumeur T3 ?",
    ["Sous-séreuse"],
    ["T4 : péritoine viscéral", "TNM"],
    "Sémiologie",
    "T2 : musculeuse.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Sous-séreuse", "Sous-muqueuse", "Musculeuse", "Organe voisin")))
C(Carte("v70-301-20", "301-03", "signes", "Cancer colorectal", "unique", 7,
    "Côlon, 4 ganglions envahis ou plus : quel N ?",
    ["N2"],
    ["N1 : 1 à 3", "Stade III"],
    "Sémiologie",
    "Chimiothérapie adjuvante.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+N2", "N0", "N1", "N3")))
C(Carte("v70-301-21", "301-11", "sante-publique", "Polypose familiale", "unique", 7,
    "PAF : quelle tumeur bénigne agressive survient après colectomie ?",
    ["Tumeur desmoïde"],
    ["Mésentère, paroi", "Traumatisme chirurgical"],
    "Santé publique",
    "Syndrome de Gardner.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Tumeur desmoïde", "Léiomyosarcome", "Neurinome", "Tumeur stromale")))
C(Carte("v70-301-22", "301-16", "prises-en-charge", "Cancer colorectal", "unique", 7,
    "Cancer du côlon stade III : quel délai maximal avant la chimiothérapie ?",
    ["6 à 8 semaines"],
    ["Après la chirurgie", "FOLFOX ou CAPOX"],
    "Échéance",
    "Durée : 3 à 6 mois.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+6 à 8 semaines", "24 heures", "6 mois", "1 an")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-301-23", "301-08", "sante-publique", "Cancer colorectal", "unique", 7,
    "Cancer colorectal : combien de nouveaux cas par an en France ?",
    ["≈ 47 000"],
    ["Côlon : deux tiers", "≈ 17 000 décès"],
    "Santé publique",
    "Deuxième cause de décès par cancer.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+≈ 47 000", "≈ 4 000", "≈ 10 000", "≈ 500 000")))
C(Carte("v71-301-01", "301-05", "mecanismes", "Temps du polype", "unique", 5,
    "Combien d’années un adénome met-il à devenir un cancer du côlon ?",
    ["10 ans environ"],
    ["Fenêtre de dépistage", "Coloscopie"],
    "Durée",
    "C’est cette lenteur qui rend le dépistage efficace.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+10 ans environ", "1 an environ", "30 ans environ", "50 ans environ")))
C(Carte("v71-301-02", "301-05", "seuils", "Gros polype", "unique", 5,
    "Quelle taille rend un adénome colique « avancé » ?",
    ["1 cm"],
    ["Villeux ou dysplasie de haut grade", "Contrôle à trois ans"],
    "Taille",
    "Au-delà, le risque de cancer grimpe nettement.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+1 cm", "2 mm", "4 mm", "6 cm")))
C(Carte("v71-301-03", "301-05", "mecanismes", "Premier gène", "unique", 6,
    "Quelle première mutation lance la filière classique du cancer colique ?",
    ["APC"],
    ["Gène gardien", "Polypose familiale"],
    "Gène",
    "KRAS vient ensuite, puis TP53 au moment où la tumeur devient invasive.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+APC", "TP53", "BRCA1", "RET")))
C(Carte("v71-301-04", "301-05", "mecanismes", "Voie festonnée", "unique", 8,
    "Les lésions festonnées du côlon portent souvent une mutation de quel gène ?",
    ["BRAF"],
    ["Côlon droit", "Méthylation, instabilité"],
    "Gène",
    "Avec une instabilité des microsatellites, elle écarte en pratique un syndrome de Lynch.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+BRAF", "NRAS", "HER2", "MUTYH")))
C(Carte("v71-301-05", "301-05", "mecanismes", "Oncogène précoce", "unique", 7,
    "Quel oncogène fait grossir l’adénome avant l’invasion ?",
    ["KRAS"],
    ["Anti-EGFR inefficaces si muté", "Quatre cancers sur dix"],
    "Oncogène",
    "On le cherche avant de prescrire cétuximab ou panitumumab.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+KRAS", "APC", "TP53", "MLH1")))
C(Carte("v71-301-06", "301-10", "biologie", "MLH1 éteint", "unique", 9,
    "Quelle mutation tumorale exclut presque un syndrome de Lynch ?",
    ["BRAF V600E"],
    ["MLH1 perdu", "Hyperméthylation, forme sporadique"],
    "Mutation",
    "La méthylation du promoteur de MLH1 a la même valeur.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+BRAF V600E", "KRAS G12D", "TP53", "APC")))
C(Carte("v71-301-07", "301-10", "biologie", "Utérus et Lynch", "unique", 7,
    "Quel syndrome fait analyser les protéines MMR d’un cancer utérin ?",
    ["Syndrome de Lynch"],
    ["Protéines MMR", "Avant 50 ans"],
    "Syndrome",
    "Coloscopie tous les deux ans, et surveillance gynécologique.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Syndrome de Lynch", "Syndrome de Cowden", "Syndrome de Gardner", "Syndrome de Li-Fraumeni")))
C(Carte("v71-301-08", "301-01", "maladies", "Voie de la méthylation", "unique", 6,
    "Quelle anomalie plane du côlon droit mène au cancer par méthylation ?",
    ["Lésion festonnée sessile"],
    ["Chapeau de mucus", "Voie MSI"],
    "Anomalie",
    "Difficile à voir, elle explique une part des cancers d’intervalle.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Lésion festonnée sessile", "Polype hyperplasique du rectum", "Angiodysplasie", "Pseudopolype inflammatoire")))
C(Carte("v71-301-09", "301-01", "maladies", "HPV et marge anale", "unique", 4,
    "HPV 16 : de quelle tumeur maligne de l’anus est-il responsable ?",
    ["Carcinome épidermoïde"],
    ["Radiochimiothérapie", "VIH"],
    "Tumeur",
    "La chirurgie n’est pas le premier traitement.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Carcinome épidermoïde", "Adénocarcinome", "Mélanome", "Lymphome")))
C(Carte("v71-301-10", "301-10", "biologie", "Pas une histoire de famille", "unique", 6,
    "Perte de MLH1 par méthylation du promoteur : quel type de cancer colorectal ?",
    ["Sporadique"],
    ["BRAF V600E fréquent", "Sujet âgé, côlon droit"],
    "Type",
    "Aucune enquête familiale n’est alors nécessaire.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Sporadique", "Syndrome de Lynch", "Polypose familiale", "Forme juvénile héréditaire")))
C(Carte("v71-301-11", "301-10", "biologie", "Immunohistochimie de la pièce", "unique", 5,
    "Endomètre tumoral avant 50 ans : que faut-il rechercher sur la pièce ?",
    ["Protéines MMR"],
    ["MLH1, MSH2, MSH6, PMS2", "Consultation d’oncogénétique"],
    "Analyse",
    "Une perte d’expression fait discuter le test constitutionnel.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Protéines MMR", "Récepteur HER2", "Protéine S100", "Mutation EGFR")))
C(Carte("v71-301-12", "301-10", "biologie", "Une mutation qui rassure la famille", "unique", 6,
    "Tumeur colique MSI : quel marqueur tumoral oriente vers une origine non héréditaire ?",
    ["BRAF V600E"],
    ["Avec perte de MLH1", "Méthylation associée"],
    "Marqueur",
    "Son absence fait proposer le test constitutionnel.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+BRAF V600E", "KRAS G12C", "PIK3CA H1047R", "EGFR L858R")))
C(Carte("v71-301-13", "301-10", "etiologies", "Côlon et utérus en famille", "unique", 4,
    "Quelle prédisposition associe cancer du côlon et de l’endomètre ?",
    ["Syndrome de Lynch"],
    ["Critères d’Amsterdam", "Coloscopie tous les deux ans"],
    "Maladie",
    "La transmission est autosomique dominante.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Syndrome de Lynch", "Syndrome de Peutz-Jeghers", "Polypose adénomateuse familiale", "Syndrome de Cowden")))
C(Carte("v71-301-14", "301-06", "maladies", "Le trognon de pomme", "unique", 1,
    "Sténose courte en trognon de pomme du sigmoïde : quel diagnostic ?",
    ["Cancer du côlon gauche"],
    ["Occlusion", "Troubles du transit"],
    "Diagnostic",
    "Les formes droites se révèlent plutôt par une anémie.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Cancer du côlon gauche", "Colite ischémique cicatricielle", "Diverticulose", "Volvulus du cæcum")))
C(Carte("v71-301-15", "301-06", "maladies", "À portée de doigt", "unique", 1,
    "Tumeur à six centimètres de la marge anale : quel cancer ?",
    ["Cancer du rectum"],
    ["IRM pelvienne", "Toucher pelvien"],
    "Localisation",
    "L’IRM du pelvis précise l’extension locale.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Cancer du rectum", "Cancer du sigmoïde", "Cancer de la prostate", "Cancer de l’anus")))
C(Carte("v71-301-16", "301-06", "imagerie", "Quand le test immunologique parle", "unique", 1,
    "Sang occulte trouvé dans les selles au dépistage : quel examen ?",
    ["Coloscopie"],
    ["Préparation la veille", "Biopsies"],
    "Examen",
    "Un test positif impose l’exploration complète, sans refaire le test.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Coloscopie", "Coloscanner à l’eau de principe", "Second test immunologique", "Rectoscopie")))
C(Carte("v71-301-17", "301-06", "etiologies", "Une bactérie bavarde", "unique", 3,
    "Bactériémie à Clostridium septicum : que rechercher ?",
    ["Tumeur colique"],
    ["Porte d’entrée digestive", "Endoscopie"],
    "Recherche",
    "Ce germe, comme S. gallolyticus, passe par une muqueuse digestive lésée.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Tumeur colique", "Abcès dentaire", "Lithiase vésiculaire", "Pied diabétique")))
C(Carte("v71-301-18", "301-13", "imagerie", "Le bas du tube digestif", "unique", 1,
    "Quel examen mesure la distance entre tumeur et fascia recti ?",
    ["IRM pelvienne"],
    ["Marge circonférentielle", "Avant radiochimiothérapie"],
    "Examen",
    "Elle décide d’un traitement avant la chirurgie.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+IRM pelvienne", "TEP au FDG", "Transit baryté", "Scanner thoracique")))
C(Carte("v71-301-19", "301-13", "imagerie", "Au-delà du rétrécissement", "unique", 2,
    "Tumeur que l’endoscope ne franchit pas : quel examen voit le reste du cadre ?",
    ["Coloscanner"],
    ["Insufflation", "Tumeur synchrone"],
    "Examen",
    "Une coloscopie complète est refaite après la chirurgie.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+Coloscanner", "Rectoscopie rigide", "Échographie abdominale", "Radiographie de l’abdomen")))
C(Carte("v71-301-20", "301-13", "biologie", "Un marqueur pour après", "unique", 2,
    "Quel est le rôle d’un marqueur mesuré tous les trois mois ?",
    ["Surveiller après traitement"],
    ["Dosage de référence avant chirurgie", "Tous les trois mois"],
    "Utilité",
    "Une hausse fait chercher une récidive.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+Surveiller après traitement", "Dépister la population", "Affirmer le cancer", "Typer la tumeur")))
C(Carte("v71-301-21", "301-15", "imagerie", "Le mésorectum en images", "unique", 2,
    "Quel examen décide d’un traitement avant la chirurgie du rectum ?",
    ["IRM pelvienne"],
    ["Décide de la radiochimiothérapie", "Écho-endoscopie si petite tumeur"],
    "Examen",
    "Il guide l’indication d’un traitement néoadjuvant.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+IRM pelvienne", "Lavement baryté", "Cystoscopie", "Scanner cérébral")))
C(Carte("v71-301-22", "301-09", "sante-publique", "Au menu du dimanche", "unique", 1,
    "Côlon et assiette : quels aliments limiter en prévention du cancer ?",
    ["Viande rouge et charcuterie"],
    ["Moins de 500 g et de 150 g par semaine", "Fibres protectrices"],
    "Aliments",
    "Les fibres ont l’effet inverse.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+Viande rouge et charcuterie", "Poisson et volaille", "Légumes secs et céréales complètes", "Produits laitiers")))
C(Carte("v71-301-23", "301-09", "etiologies", "Un côlon enflammé depuis longtemps", "unique", 1,
    "Colite étendue évoluant depuis douze ans : quelle maladie impose des coloscopies de surveillance ?",
    ["Rectocolite hémorragique"],
    ["Risque après huit à dix ans", "Biopsies et chromoendoscopie"],
    "Maladie",
    "Le risque monte avec la durée et l’étendue.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+Rectocolite hémorragique", "Diverticulose colique", "Syndrome de l’intestin irritable", "Colite ischémique guérie")))
C(Carte("v71-301-24", "301-09", "sante-publique", "Un calcul de famille", "unique", 2,
    "Frère opéré d’un cancer du côlon à 48 ans : quand débuter l’endoscopie chez sa sœur ?",
    ["38 ans"],
    ["Apparenté au premier degré", "Contrôle tous les cinq ans"],
    "Âge",
    "La règle : 45 ans, ou dix ans avant l’âge du parent atteint.",
    ("HAS · Cancer colorectal : sujets à risque élevé et très élevé (2017)", "https://www.has-sante.fr/jcms/c_2772744/fr/cancer-colorectal-modalites-de-depistage-et-de-prevention-chez-les-sujets-a-risque-eleve-et-tres-eleve"), saisie=unique("+38 ans", "48 ans", "25 ans", "55 ans")))
C(Carte("v71-301-25", "301-04", "seuils", "Compter les polypes", "unique", 2,
    "Coloscopie : à partir de combien de lésions parle-t-on de polypose ?",
    ["Plus de 10 polypes coliques"],
    ["Consultation d’oncogénétique", "APC ou MUTYH"],
    "Définition",
    "Une consultation d’oncogénétique est proposée.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Plus de 10 polypes coliques", "Plus de 2 polypes coliques", "Plus de 5 polypes gastriques", "Plus de 500 polypes coliques")))
C(Carte("v71-301-26", "301-04", "mecanismes", "Un mot qui décrit une forme", "unique", 1,
    "« Polype » est un terme macroscopique : que désigne-t-il ?",
    ["Saillie muqueuse dans la lumière"],
    ["Pédiculé ou sessile", "Histologie nécessaire"],
    "Définition",
    "Seule l’histologie en donne la nature.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Saillie muqueuse dans la lumière", "Ulcère creusant", "Cancer invasif", "Dilatation d’une veine")))
C(Carte("v71-301-27", "301-04", "signes", "Des taches autour de la bouche", "unique", 2,
    "Adolescent, invaginations à répétition, polypes hamartomateux du grêle : quel signe cutané ?",
    ["Lentigines des lèvres"],
    ["Gène STK11", "Muqueuse des joues aussi"],
    "Signe",
    "La muqueuse des joues est aussi atteinte.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Lentigines des lèvres", "Taches café au lait", "Xanthélasma", "Angiomes stellaires")))
C(Carte("v71-301-28", "301-02", "mecanismes", "Avant le cancer, le polype", "unique", 1,
    "Coloscopie de dépistage : quelle lésion bénigne enlève-t-on pour éviter le cancer ?",
    ["Adénome"],
    ["Dysplasie", "Une dizaine d’années d’évolution"],
    "Lésion",
    "Il lui faut une dizaine d’années pour dégénérer.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Adénome", "Diverticule", "Hémorroïde", "Lipome")))
C(Carte("v71-301-29", "301-02", "seuils", "Un calcul avec le cas index", "unique", 2,
    "Frère opéré d’un cancer colique à 50 ans : quel âge pour la première coloscopie ?",
    ["40 ans"],
    ["Le plus précoce de deux repères", "Puis tous les cinq ans"],
    "Âge",
    "On répète l’examen tous les cinq ans.",
    ("HAS · Cancer colorectal, sujets à risque élevé, 2017", "https://www.has-sante.fr/jcms/c_2772744/fr/cancer-colorectal-modalites-de-depistage-et-de-prevention-chez-les-sujets-a-risque-eleve-et-tres-eleve"), saisie=unique("+40 ans", "20 ans", "60 ans", "70 ans")))
C(Carte("v71-301-30", "301-12", "signes", "Sous le rebord costal droit", "unique", 1,
    "Cancer du côlon : que sent la main si le foie est métastatique ?",
    ["Hépatomégalie nodulaire"],
    ["Bord inférieur bosselé", "Consistance dure"],
    "Palpation",
    "Le scanner confirmera les lésions.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Hépatomégalie nodulaire", "Hépatomégalie pulsatile", "Foie petit et lisse", "Reflux hépatojugulaire")))
C(Carte("v71-301-31", "301-12", "signes", "La longueur de l’index", "unique", 2,
    "Tumeur rectale non perçue au toucher : quelle hauteur le doigt a-t-il explorée ?",
    ["7 à 8 cm"],
    ["Moyen rectum en partie accessible", "Marge anale pour repère"],
    "Hauteur",
    "Le rectum mesure environ 15 cm.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+7 à 8 cm", "1 à 2 cm", "15 à 18 cm", "20 à 25 cm")))
C(Carte("v71-301-32", "301-12", "signes", "Le ganglion de Troisier", "unique", 2,
    "Tumeur digestive disséminée : dans quel creux palper une adénopathie à distance ?",
    ["Sus-claviculaire gauche"],
    ["Terminaison du canal thoracique", "Ganglion de Virchow"],
    "Siège",
    "Le canal thoracique s’abouche dans la veine de ce côté.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Sus-claviculaire gauche", "Axillaire droit", "Inguinal gauche", "Sous-maxillaire droit")))
C(Carte("v71-301-33", "301-16", "methodologie", "Compter pour ne pas se tromper", "unique", 2,
    "Compte rendu pN0 d’un cancer colique : combien de ganglions au moins pour y croire ?",
    ["12"],
    ["Qualité du curage", "Sinon chimiothérapie à discuter"],
    "Nombre",
    "En dessous, un stade II peut justifier une chimiothérapie.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+12", "2", "5", "40")))
C(Carte("v71-301-34", "301-16", "medicaments", "Une tumeur qui fond sans bistouri", "unique", 3,
    "Instabilité des microsatellites et tumeur rectale : quel traitement peut éviter l’opération ?",
    ["Immunothérapie"],
    ["Anti-PD-1", "Réponse complète fréquente"],
    "Traitement",
    "Les réponses complètes permettent de surveiller sans opérer.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Immunothérapie", "Hormonothérapie", "Embolisation", "Corticothérapie")))
C(Carte("v71-301-35", "301-16", "seuils", "Ne pas laisser passer l’été", "unique", 2,
    "Ganglions envahis après hémicolectomie : dans quel délai débuter l’oxaliplatine ?",
    ["6 à 8 semaines"],
    ["Cicatrisation acquise", "Trois ou six mois de cures"],
    "Délai",
    "Au-delà, le bénéfice diminue.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+6 à 8 semaines", "2 à 3 jours", "5 à 6 mois", "10 à 12 mois")))
C(Carte("v71-301-36", "301-03", "seuils", "Compter pour bien classer", "unique", 2,
    "Curage d’une colectomie carcinologique : combien de ganglions analyser au moins ?",
    ["12"],
    ["Qualité du stade N", "En dessous, risque de sous-classement"],
    "Nombre",
    "Un nombre insuffisant est un argument pour discuter une chimiothérapie.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+12", "3", "6", "30")))
C(Carte("v71-301-37", "301-03", "methodologie", "La lettre R du compte rendu", "unique", 2,
    "Résections R0, R1 et R2 : que signifie celle du milieu ?",
    ["Reliquat tumoral microscopique"],
    ["Marge envahie sur la lame", "Champ opératoire propre"],
    "Signification",
    "R0 désigne une exérèse complète, R2 un reliquat visible.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Reliquat tumoral microscopique", "Exérèse complète", "Reliquat visible à l’œil nu", "Récidive à un an")))
C(Carte("v71-301-38", "301-03", "mecanismes", "Avant de percer la paroi", "unique", 2,
    "Tumeur qui dépasse la musculeuse colique sans percer le péritoine : quelle couche ?",
    ["Sous-séreuse"],
    ["Au-delà de la musculeuse", "Classée T3"],
    "Couche",
    "Le T4 perfore le péritoine ou envahit un organe voisin.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Sous-séreuse", "Sous-muqueuse", "Muqueuse", "Organe voisin")))
C(Carte("v71-301-39", "301-03", "seuils", "Compter les ganglions malades", "unique", 2,
    "Six ganglions métastatiques sur dix-huit : quelle catégorie ganglionnaire colique ?",
    ["N2"],
    ["Stade III", "Quatre atteints au minimum"],
    "Catégorie",
    "Un à trois ganglions atteints correspondent au N1.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+N2", "N0", "N1", "M1")))
C(Carte("v71-301-40", "301-05", "mecanismes", "Juste avant de franchir", "unique", 3,
    "Filiation de l’adénome : quelle étape suit la dysplasie de haut grade ?",
    ["Le cancer intramuqueux"],
    ["Musculaire muqueuse respectée", "Pas de ganglion"],
    "Étape",
    "Le risque ganglionnaire apparaît avec l’envahissement de la sous-muqueuse.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Le cancer intramuqueux", "La muqueuse normale", "La métastase hépatique", "Le polype hyperplasique")))
C(Carte("v71-301-41", "301-05", "mecanismes", "Doux comme du velours", "unique", 2,
    "Séquence adénome-cancer colorectal : quel contingent accroît le risque ?",
    ["Un contingent villeux"],
    ["> 25 %", "> 1 cm"],
    "Contingent",
    "Plus de 80 % des cancers passent par un adénome.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 301", "https://www.snfge.org"), saisie=unique("+Un contingent villeux", "Un contingent tubuleux pur", "Un contingent graisseux", "Un contingent musculaire")))
C(Carte("v71-301-42", "301-14", "imagerie", "Profond ou superficiel", "unique", 5,
    "Exérèse locale d’une petite tumeur basse : quel examen mesure d’abord l’invasion ?",
    ["Écho-endoscopie rectale"],
    ["Haute fréquence", "Couches de la paroi"],
    "Examen",
    "L’IRM est meilleure pour les tumeurs plus avancées.",
    ("SNFGE · Thésaurus national de cancérologie digestive, cancer du côlon et du rectum", "https://www.snfge.org/tncd"), saisie=unique("+Écho-endoscopie rectale", "Lavement baryté", "TEP-scanner", "Échographie abdominale")))
C(Carte("v71-301-43", "301-09", "prises-en-charge", "Une histoire de famille", "unique", 6,
    "Un parent au premier degré atteint à 60 ans : quelle surveillance du côlon ?",
    ["Coloscopie dès 45 ans"],
    ["Tous les cinq ans", "Hors dépistage organisé"],
    "Surveillance",
    "On avance l’âge si le cas index était plus jeune.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+Coloscopie dès 45 ans", "Test immunologique dès 40 ans", "Coloscopie dès 25 ans", "Coloscanner dès 70 ans")))
C(Carte("v71-301-44", "301-08", "sante-publique", "Un chiffre à cinq zéros", "unique", 7,
    "Cancer colorectal en France : quel est son rang parmi les causes de mort par cancer ?",
    ["Deuxième"],
    ["Après le poumon", "≈ 17 000 décès par an"],
    "Rang",
    "On compte environ 47 000 nouveaux cas par an.",
    ("INCa · Dépistage organisé du cancer colorectal ; panorama des cancers en France", "https://www.e-cancer.fr"), saisie=unique("+Deuxième", "Première", "Cinquième", "Dixième")))
