"""Item 292 · Diagnostic des cancers : signes d’appel, investigations, stade, pronostic."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr")
UICC = ("UICC · TNM Classification of Malignant Tumours, 8th edition (2017)", "https://www.uicc.org/resources/tnm")
INCA = ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr")

LOT = Lot(items=[292], theme={292: "prevention"}, icone={292: "onco"}, etiquette={292: "Diagnostic des cancers"})
C = LOT.cartes.append

C(Carte("dgk-terrain", "292-01", "signes", "Terrain et points d’appel", "multi", 1,
    "Éléments du terrain et points d’appel évoquant un cancer ?",
    ["Âge, tabac, symptôme persistant, AEG"],
    ["Facteurs de risque", "Persistance"],
    "Terrain",
    "Terrain : âge, tabac, alcool, expositions professionnelles (amiante, benzène), antécédents personnels (lésion précancéreuse, cancer) et familiaux (prédisposition génétique), infections (HPV, VHB, VHC). Points d’appel : symptôme local persistant ou inhabituel (masse, saignement, toux, dysphagie, modification du transit, adénopathie), signes généraux, syndrome paranéoplasique, anomalie biologique ou d’imagerie fortuite, dépistage organisé ou individuel.",
    CNEC, saisie=multiple("+Tabagisme", "+Exposition à l’amiante", "+Toux persistante chez un fumeur", "+Saignement inexpliqué", "Fracture traumatique à haute énergie", "Rhinite allergique saisonnière")))
C(Carte("dgk-syndrome-tumoral", "292-02", "signes", "Syndromes tumoraux", "match", 2,
    "Associez chaque manifestation à son mécanisme tumoral.",
    ["Ictère → compression de la voie biliaire"],
    ["Compression", "Envahissement"],
    "Syndrome tumoral",
    "Le syndrome tumoral regroupe les manifestations liées à la présence physique de la tumeur primitive ou de ses métastases : masse palpable, compression (ictère par compression de la voie biliaire, syndrome cave supérieur), obstruction (occlusion, dysphagie, atélectasie), envahissement (douleur, paralysie récurrentielle, fracture pathologique), ulcération et saignement (hématurie, rectorragie, hémoptysie).",
    CNEC, saisie=appariement(("Ictère", "Compression de la voie biliaire"), ("Syndrome cave supérieur", "Compression médiastinale"), ("Fracture pathologique", "Métastase osseuse"), ("Hémoptysie", "Ulcération bronchique"))))
C(Carte("dgk-demarche", "292-03", "prises-en-charge", "Démarche diagnostique", "order", 1,
    "Ordonnez la démarche diagnostique d’un cancer.",
    ["Suspicion, preuve histologique, bilans, RCP, annonce"],
    ["Biopsie", "RCP"],
    "Démarche",
    "1) Suspicion clinique, biologique ou radiologique. 2) Preuve histologique (biopsie, anatomopathologie), indispensable avant tout traitement sauf rares exceptions. 3) Bilan d’extension (stade TNM). 4) Bilan préthérapeutique (état du patient). 5) Réunion de concertation pluridisciplinaire (RCP). 6) Annonce dans le cadre du dispositif d’annonce et remise du programme personnalisé de soins (PPS).",
    INCA, saisie=ordre("Suspicion clinique ou radiologique", "Preuve histologique", "Bilan d’extension", "Bilan préthérapeutique", "Réunion de concertation pluridisciplinaire", "Consultation d’annonce et PPS")))
C(Carte("dgk-paraneo", "292-04", "maladies", "Principaux syndromes paranéoplasiques", "multi", 2,
    "Syndromes paranéoplasiques classiques ?",
    ["SIADH, hypercalcémie, Lambert-Eaton, hippocratisme"],
    ["À distance", "Hormones"],
    "Paranéoplasiques",
    "Syndrome paranéoplasique : manifestation à distance de la tumeur, non liée à l’envahissement, due à une sécrétion (hormone, cytokine) ou à une réaction auto-immune ; il peut précéder le cancer et régresse avec son traitement. Endocriniens : SIADH, hypercalcémie par PTHrP, Cushing par ACTH ectopique, hypoglycémie. Neurologiques : syndrome de Lambert-Eaton, encéphalite limbique, dégénérescence cérébelleuse, neuronopathie sensitive. Dermatologiques : dermatomyosite, acanthosis nigricans. Hématologiques : polyglobulie, thromboses (syndrome de Trousseau). Ostéoarticulaires : hippocratisme digital, ostéoarthropathie hypertrophiante pneumique. Fièvre tumorale.",
    CNEC, saisie=multiple("+SIADH", "+Hypercalcémie humorale", "+Syndrome de Lambert-Eaton", "+Ostéoarthropathie hypertrophiante pneumique", "Fracture pathologique sur métastase", "Ictère par compression")))
C(Carte("dgk-paraneo-cancers", "292-05", "etiologies", "Manifestations des syndromes paranéoplasiques", "match", 3,
    "Associez chaque syndrome paranéoplasique au cancer typique.",
    ["Lambert-Eaton → cancer bronchique à petites cellules"],
    ["Bronche", "Ovaire"],
    "Associations",
    "Associations classiques : syndrome de Lambert-Eaton, SIADH et Cushing paranéoplasique (cancer bronchique à petites cellules), hypercalcémie par PTHrP (carcinomes épidermoïdes), polyglobulie (cancer du rein, carcinome hépatocellulaire), dégénérescence cérébelleuse anti-Yo (ovaire, sein), acanthosis nigricans (adénocarcinome gastrique), dermatomyosite (ovaire, poumon, digestif), hippocratisme digital (cancer bronchique).",
    CNEC, saisie=appariement(("Syndrome de Lambert-Eaton", "Cancer bronchique à petites cellules"), ("Polyglobulie", "Cancer du rein"), ("Dégénérescence cérébelleuse anti-Yo", "Cancer de l’ovaire"), ("Acanthosis nigricans", "Adénocarcinome gastrique"))))
C(Carte("dgk-signes-generaux", "292-06", "signes", "Signes généraux en cancérologie", "multi", 1,
    "Signes généraux évocateurs en cancérologie ?",
    ["Asthénie, anorexie, amaigrissement, fièvre, sueurs"],
    ["AEG", "Performance status"],
    "Signes généraux",
    "Signes généraux : altération de l’état général (asthénie, anorexie, amaigrissement), fièvre prolongée inexpliquée, sueurs nocturnes (lymphomes), prurit (lymphome de Hodgkin). L’état général est coté par le performance status OMS/ECOG (0 : activité normale ; 4 : alitement permanent), facteur pronostique et décisionnel majeur.",
    CNEC, saisie=multiple("+Amaigrissement inexpliqué", "+Fièvre prolongée", "+Sueurs nocturnes", "+Asthénie", "Prise de poids rapide isolée", "Polyurie isolée")))
C(Carte("dgk-biologie", "292-07", "biologie", "Altérations biologiques", "multi", 2,
    "Altérations biologiques fréquentes au cours des cancers ?",
    ["Anémie, syndrome inflammatoire, hypercalcémie, LDH"],
    ["Non spécifique", "Calcium"],
    "Biologie",
    "La biologie n’affirme pas un cancer mais oriente et évalue le retentissement : anémie (inflammatoire, ferriprive par saignement, envahissement médullaire), thrombocytose, syndrome inflammatoire (CRP, VS), hypercalcémie (métastases osseuses, PTHrP), LDH élevées (masse tumorale, lymphomes), cholestase ou cytolyse (métastases hépatiques), insuffisance rénale (obstacle, myélome), troubles de l’hémostase (CIVD). Il n’existe pas de « bilan de dépistage » biologique du cancer.",
    CNEC, saisie=multiple("+Anémie inflammatoire", "+Hypercalcémie", "+Élévation des LDH", "+Cholestase sur métastases hépatiques", "Un bilan sanguin normal élimine un cancer", "Hypocholestérolémie diagnostique")))
C(Carte("dgk-marqueurs", "292-08", "biologie", "Marqueurs tumoraux", "truefalse", 1,
    "Marqueurs tumoraux : vrai ou faux ?",
    ["Utiles au suivi, pas au diagnostic"],
    ["Dépistage", "Exceptions"],
    "Marqueurs",
    "Les marqueurs tumoraux sériques (ACE, CA 19-9, CA 15-3, CA 125) ne sont ni sensibles ni spécifiques : ils ne servent pas au dépistage ni au diagnostic et ne remplacent jamais la preuve histologique. Ils servent au suivi de la réponse au traitement et à la détection des rechutes, s’ils étaient élevés initialement, et ont parfois une valeur pronostique. Exceptions : AFP et hCG dans les tumeurs germinales du testicule (diagnostic, pronostic, suivi), AFP dans la surveillance du cirrhotique, PSA dans le dépistage individuel du cancer de la prostate, calcitonine dans le cancer médullaire de la thyroïde.",
    CNEC, saisie=vrai_faux("V Ils servent au suivi s’ils étaient élevés au diagnostic | Ils servent au suivi même s’ils étaient normaux au diagnostic", "V AFP et hCG sont utiles dans les tumeurs germinales | AFP et hCG sont inutiles dans les tumeurs germinales", "V Ils ne remplacent pas la biopsie | Ils peuvent remplacer la biopsie", "F L’ACE sert au dépistage du cancer colorectal | L’ACE ne sert pas au dépistage du cancer colorectal", "F Un CA 125 normal élimine un cancer de l’ovaire | Un CA 125 normal n’élimine pas un cancer de l’ovaire")))
C(Carte("dgk-anapath", "292-09", "methodologie", "Place de l’anatomopathologie", "multi", 1,
    "Rôle de l’examen anatomopathologique en cancérologie ?",
    ["Diagnostic de certitude, type, grade, biomarqueurs"],
    ["Diagnostic", "Théranostique"],
    "Anatomopathologie",
    "L’examen anatomopathologique apporte le diagnostic de certitude de cancer (indispensable avant traitement, sauf exceptions), précise le type histologique, le grade, le stade pathologique (pTNM) sur pièce opératoire, les marges, et recherche des biomarqueurs pronostiques et prédictifs de la réponse aux traitements (immunohistochimie : HER2, récepteurs hormonaux, PD-L1 ; biologie moléculaire : EGFR, KRAS, BRAF, instabilité microsatellitaire). Le prélèvement peut être conservé en tumorothèque.",
    CNEC, saisie=multiple("+Diagnostic de certitude", "+Type histologique et grade", "+Biomarqueurs prédictifs", "+Marges de résection", "Remplacé par le TEP-scanner", "Facultatif si le marqueur tumoral est élevé")))
C(Carte("dgk-vocabulaire", "292-10", "methodologie", "Vocabulaire du compte rendu", "match", 3,
    "Associez chaque terme anatomopathologique à sa définition.",
    ["In situ → sans franchissement de la membrane basale"],
    ["Épithélium", "Conjonctif"],
    "Vocabulaire",
    "Carcinome : tumeur maligne épithéliale (adénocarcinome : glandulaire ; carcinome épidermoïde : malpighien). Sarcome : tumeur maligne conjonctive. In situ : pas de franchissement de la membrane basale. Infiltrant ou invasif : franchissement de la membrane basale. Emboles : cellules tumorales dans les vaisseaux sanguins ou lymphatiques. Engainements périnerveux. Différenciation (grade) : ressemblance au tissu d’origine. Résection R0 (marges saines), R1 (envahissement microscopique), R2 (macroscopique).",
    CNEC, saisie=appariement(("Carcinome in situ", "Membrane basale non franchie"), ("Sarcome", "Tumeur maligne conjonctive"), ("Adénocarcinome", "Tumeur maligne glandulaire"), ("Résection R1", "Envahissement microscopique des marges"))))
C(Carte("dgk-extension-prether", "292-11", "methodologie", "Bilan d’extension et bilan préthérapeutique", "sort", 1,
    "Bilan d’extension ou bilan préthérapeutique ?",
    ["FEVG avant anthracyclines : préthérapeutique"],
    ["Tumeur", "Patient"],
    "Distinguer",
    "Le bilan d’extension évalue la maladie : extension locale, régionale (ganglions) et à distance (métastases), pour établir le stade TNM. Le bilan préthérapeutique évalue le patient et sa capacité à recevoir les traitements : état général (PS), comorbidités, fonctions d’organes (FEVG avant anthracyclines ou trastuzumab, fonction rénale avant cisplatine, EFR avant chirurgie pulmonaire), évaluation gériatrique, état dentaire, préservation de la fertilité.",
    CNEC, saisie=tri("Bilan d’extension", "Bilan préthérapeutique", a=["Scanner thoraco-abdomino-pelvien", "TEP-scanner", "Scintigraphie osseuse"], b=["FEVG avant anthracyclines", "Créatininémie avant cisplatine", "Évaluation gériatrique"])))
C(Carte("dgk-rationnel", "292-12", "methodologie", "Rationnel du bilan d’extension", "truefalse", 3,
    "Rationnel du bilan d’extension : vrai ou faux ?",
    ["Guidé par l’histoire naturelle du cancer"],
    ["Conséquence", "Stade"],
    "Rationnel",
    "Le bilan d’extension est guidé par l’histoire naturelle de chaque cancer (voies de dissémination lymphatique et sites métastatiques préférentiels), adapté au stade présumé et aux référentiels, et limité aux examens dont le résultat modifie la prise en charge : pas de bilan exhaustif systématique (par exemple pas de scintigraphie osseuse pour un petit cancer du sein localisé asymptomatique).",
    CNEC, saisie=vrai_faux("V Il suit l’histoire naturelle du cancer | Il ignore l’histoire naturelle du cancer", "V Il ne comporte que des examens utiles à la décision | Il comporte l’ensemble des examens disponibles", "V Il dépend du stade présumé", "F Il est identique d’un cancer à l’autre", "F Il comprend toujours un TEP et une IRM cérébrale | Il ne comprend pas toujours un TEP et une IRM cérébrale")))
C(Carte("dgk-prether-clinique", "292-13", "prises-en-charge", "Bilan préthérapeutique clinique", "multi", 3,
    "Éléments du bilan préthérapeutique clinique ?",
    ["PS, état nutritionnel, comorbidités, G8"],
    ["Gériatrie", "Fertilité"],
    "Préthérapeutique",
    "Bilan préthérapeutique clinique : performance status, poids et perte de poids, état nutritionnel (dénutrition), comorbidités et traitements (interactions), dépistage de fragilité gériatrique par le score G8 (≤ 14 : évaluation gériatrique approfondie), état dentaire (avant radiothérapie ORL ou bisphosphonates), préservation de la fertilité chez le sujet jeune, évaluation psychologique et sociale, souhaits du patient.",
    CNEC, saisie=multiple("+Performance status", "+Évaluation de l’état nutritionnel", "+Score G8 chez le sujet âgé", "+Consultation dentaire avant bisphosphonates", "Dosage des marqueurs tumoraux pour décider", "Biopsie de la tumeur")))
C(Carte("dgk-tnm", "292-14", "scores", "Stadification TNM", "multi", 1,
    "Classification TNM : vrais énoncés ?",
    ["T tumeur, N ganglions, M métastases"],
    ["Clinique", "Préfixes"],
    "TNM",
    "TNM (UICC, 8e édition) : T = taille et extension locale de la tumeur primitive, N = envahissement des ganglions lymphatiques régionaux, M = métastases à distance (M0/M1). Préfixes : c (clinique et imagerie), p (pathologique, sur pièce opératoire), y (après traitement néoadjuvant). Les combinaisons TNM sont regroupées en stades I à IV, base des décisions thérapeutiques et du pronostic. Les hémopathies utilisent d’autres classifications (Ann Arbor, Binet).",
    UICC, saisie=multiple("+T décrit la tumeur primitive", "+N décrit les ganglions régionaux", "+Le préfixe p désigne le stade pathologique", "+Le préfixe y suit un traitement néoadjuvant", "Ganglions à distance classés N3", "Le grade fait partie du TNM")))
C(Carte("dgk-pronostic-clinique", "292-15", "scores", "Facteurs pronostiques cliniques", "multi", 2,
    "Facteurs pronostiques cliniques en cancérologie ?",
    ["Stade, performance status, dénutrition, comorbidités"],
    ["Extension", "État général"],
    "Pronostic clinique",
    "Facteurs pronostiques cliniques : stade TNM (le plus important), performance status, perte de poids et dénutrition, comorbidités, âge physiologique et fragilité, caractère symptomatique de la maladie, et certains facteurs propres à chaque cancer. Ils guident la décision thérapeutique en RCP.",
    CNEC, saisie=multiple("+Stade TNM", "+Performance status", "+Perte de poids", "+Comorbidités", "Groupe sanguin", "Latéralité de la main dominante")))
C(Carte("dgk-pronostic-anapath", "292-16", "scores", "Facteurs pronostiques anatomopathologiques", "multi", 3,
    "Facteurs pronostiques anatomopathologiques ?",
    ["Type, grade, pT, pN, emboles, marges"],
    ["Ki-67", "Invasion"],
    "Pronostic anatomopathologique",
    "Facteurs pronostiques anatomopathologiques : type histologique, grade de différenciation, taille et extension (pT), nombre de ganglions envahis (pN), emboles vasculaires et lymphatiques, engainements périnerveux, qualité de l’exérèse (R0, R1, R2), index de prolifération (Ki-67), biomarqueurs (HER2, récepteurs hormonaux, instabilité microsatellitaire).",
    CNEC, saisie=multiple("+Grade histologique", "+Nombre de ganglions envahis", "+Emboles lymphovasculaires", "+Marges de résection", "Âge du chirurgien", "Couleur macroscopique de la pièce")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dgk-syndrome-tumoral": "edn-292-02-v58",
    "dgk-demarche": "edn-292-03-v58",
    "dgk-terrain": "lot-292-01",
    "dgk-signes-generaux": "lot-292-06",
    "dgk-marqueurs": "lot-292-08",
    "dgk-anapath": "lot-292-09",
    "dgk-vocabulaire": "lot-292-10",
    "dgk-extension-prether": "lot-292-11",
    "dgk-rationnel": "lot-292-12",
    "dgk-prether-clinique": "lot-292-13",
    "dgk-tnm": "lot-292-14",
    "dgk-pronostic-clinique": "lot-292-15",
    "dgk-pronostic-anapath": "lot-292-16",
    "dgk-paraneo": "lot-292-04",
    "dgk-paraneo-cancers": "lot-292-05"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 13) ---
C(Carte("dgk-b-pns1", "292-04", "signes", "Syndrome paranéoplasique", "truefalse", 4,
    "Syndrome paranéoplasique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Distance", "Sécrétion"],
    "Définition",
    "Syndrome paranéoplasique : manifestation à distance de la tumeur, non liée à l’envahissement, due à une sécrétion (hormone, cytokine) ou à une réaction auto-immune. Il peut précéder le cancer et régresse avec son traitement. Exemples : SIADH, Cushing par ACTH ectopique, hypercalcémie par PTHrp, Lambert-Eaton, dermatomyosite, hippocratisme digital.",
    CNEC, saisie=vrai_faux("V Il peut précéder le diagnostic du cancer | Il survient après le diagnostic du cancer", "V Il régresse avec le traitement du cancer | Il persiste malgré la guérison du cancer", "V Il n’est pas lié à l’envahissement | Il est lié à l’envahissement local", "V Il peut être auto-immun | Il est d’origine infectieuse")))
C(Carte("dgk-b-pns2", "292-04", "signes", "Cushing paranéoplasique", "single", 4,
    "Cushing par ACTH ectopique : cancer classique ?",
    ["Bronchique à petites cellules"],
    ["Hypokaliémie", "Neuroendocrine"],
    "Cancer",
    "Le Cushing par ACTH ectopique (hypokaliémie, mélanodermie, évolution rapide) est classique du cancer bronchique à petites cellules et des tumeurs neuroendocrines.",
    INCA, saisie=unique("+Bronchique à petites cellules", "Adénocarcinome prostatique", "Carcinome épidermoïde ORL", "Lymphome de Hodgkin")))
C(Carte("dgk-b-pns3", "292-04", "signes", "Hypercalcémie paranéoplasique", "single", 5,
    "Hypercalcémie humorale paranéoplasique : médiateur ?",
    ["PTHrp"],
    ["Épidermoïde", "PTH basse"],
    "Médiateur",
    "L’hypercalcémie humorale (PTH basse) est due à la PTHrp, surtout dans les carcinomes épidermoïdes.",
    CNEC, saisie=unique("+PTHrp", "Calcitonine", "Vitamine D", "Parathormone")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dgk-n-ps1", "292-06", "scores", "Performance status OMS", "match", 5,
    "Associer score OMS et état",
    ["Associer"],
    ["ECOG", "Pronostic"],
    "Score",
    "Le performance status OMS/ECOG est un facteur pronostique : 0 = activité normale ; 1 = symptomatique, travail léger possible ; 2 = alité < 50 % de la journée ; 3 = alité > 50 % ; 4 = alitement permanent.",
    CNEC, saisie=appariement(("0", "Activité normale"), ("2", "Alité moins de la moitié du jour"), ("4", "Alitement permanent"))))
C(Carte("dgk-n-ps2", "292-06", "signes", "Signes généraux en cancérologie", "multiple", 5,
    "Cancer : signes généraux possibles ?",
    ["Amaigrissement", "Fièvre", "Sueurs nocturnes", "Asthénie"],
    ["Paranéoplasique", "Hodgkin"],
    "Signes",
    "Altération de l’état général (asthénie, anorexie, amaigrissement), fièvre, sueurs nocturnes (lymphome de Hodgkin), prurit ; facteur pronostique.",
    CNEC, saisie=multiple("+Amaigrissement", "+Fièvre", "+Sueurs nocturnes", "+Asthénie", "Hypertension artérielle", "Prise de poids")))
C(Carte("dgk-n-ap1", "292-09", "biologie", "Rôle de l’anatomopathologie", "multiple", 5,
    "Anatomopathologie en cancérologie : apports ?",
    ["Type histologique", "Stade pathologique", "Biomarqueurs prédictifs"],
    ["Preuve", "Tumorothèque"],
    "Apports",
    "L’examen anatomopathologique, indispensable avant traitement sauf exceptions, affirme le diagnostic, précise le type histologique, le grade, le stade pathologique (pTNM), les marges, et recherche des biomarqueurs pronostiques et prédictifs de la réponse aux traitements ; le prélèvement peut être conservé en tumorothèque.",
    INCA, saisie=multiple("+Type histologique", "+Stade pathologique", "+Biomarqueurs prédictifs", "Performance status", "Comorbidités")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dgk-m-ter1", "292-01", "signes", "Points d’appel d’un cancer", "multiple", 4,
    "Points d’appel évocateurs d’un cancer ?",
    ["Altération de l’état général", "Modification du transit", "Syndrome paranéoplasique", "Saignement inexpliqué"],
    ["Terrain", "Précancéreux"],
    "Orientation",
    "Terrain : âge, antécédents personnels et familiaux, lésion précancéreuse, prédisposition génétique, expositions (tabac, alcool, profession). Points d’appel : altération de l’état général, saignement, modification du transit, masse, douleur persistante, syndrome paranéoplasique.",
    INCA, saisie=multiple("+Altération de l’état général", "+Modification du transit", "+Syndrome paranéoplasique", "+Saignement inexpliqué", "Prise de poids", "Fièvre de 24 h")))
C(Carte("dgk-m-bio1", "292-07", "biologie", "Biologie et cancer", "truefalse", 4,
    "Biologie et cancer : vrai ou faux ?",
    ["Évaluer"],
    ["Retentissement", "Orientation"],
    "Biologie",
    "Il n’existe pas de bilan biologique de dépistage du cancer ; la biologie n’affirme pas un cancer mais oriente et évalue le retentissement : anémie ferriprive par saignement ou inflammatoire, cytopénies par envahissement médullaire, hypercalcémie, LDH (masse tumorale), cholestase.",
    INCA, saisie=vrai_faux("V La biologie oriente sans affirmer le cancer | La biologie affirme le cancer", "V Marqueurs tumoraux inadaptés au dépistage | Marqueurs tumoraux adaptés au dépistage", "V LDH élevées : reflet de la masse tumorale | LDH élevées : reflet de la fonction rénale")))
C(Carte("dgk-m-ext1", "292-11", "prises-en-charge", "Extension ou pré-thérapeutique", "match", 5,
    "Associer examen et bilan",
    ["Associer"],
    ["TNM", "Capacité"],
    "Bilans",
    "Bilan d’extension : établir le stade TNM (scanner TAP, TEP). Bilan pré-thérapeutique : capacité du patient à recevoir les traitements (état général, performance status, fonctions d’organes : fonction rénale avant cisplatine, échocardiographie avant anthracyclines ou trastuzumab, EFR avant chirurgie pulmonaire).",
    UICC, saisie=appariement(("Scanner thoraco-abdomino-pelvien", "Extension"), ("Créatinine avant cisplatine", "Pré-thérapeutique"), ("TEP-scanner", "Stade TNM"), ("EFR avant lobectomie", "Opérabilité"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("dgk-t-pro2", "292-15", "scores", "Facteur pronostique majeur", "single", 3,
    "Cancer : facteur pronostique clinique le plus important ?",
    ["Stade TNM"],
    ["Extension", "Classification"],
    "Pronostic",
    "Le stade d’extension (TNM) est le facteur pronostique le plus important, avant l’état général.",
    UICC, saisie=unique("+Stade TNM", "Âge civil au diagnostic", "Sexe du patient", "Délai de diagnostic")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dgk-o-syn1", "292-02", "signes", "Syndrome tumoral", "multiple", 3,
    "Syndrome tumoral : manifestations ?",
    ["Masse palpable", "Dysphagie", "Occlusion", "Paralysie récurrentielle"],
    ["Compression", "Envahissement"],
    "Définition",
    "Le syndrome tumoral regroupe les manifestations liées à la présence physique de la tumeur primitive : masse palpable, obstruction (dysphagie, occlusion, ictère), compression ou envahissement (paralysie récurrentielle, syndrome cave), saignement, douleur.",
    CNEC, saisie=multiple("+Masse palpable", "+Dysphagie", "+Occlusion", "+Paralysie récurrentielle", "Hypercalcémie humorale", "Hippocratisme digital")))
C(Carte("dgk-o-tnm1", "292-14", "methodologie", "Classification TNM", "truefalse", 3,
    "Classification TNM : vrai ou faux ?",
    ["Évaluer"],
    ["UICC", "Stades"],
    "TNM",
    "TNM (UICC, 8e édition) : T tumeur, N ganglions, M métastases ; préfixes c (clinique), p (sur pièce opératoire), y (après traitement néoadjuvant) ; combinaisons regroupées en stades I à IV, base des décisions thérapeutiques. Les hémopathies utilisent d’autres classifications (Ann Arbor, Binet).",
    UICC, saisie=vrai_faux("V Préfixe p sur pièce opératoire | Préfixe p sur imagerie", "V Hémopathies classées autrement | Hémopathies classées en TNM", "V Stades I à IV | Stades A à Z")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("dgk-l-pnp1", "292-05", "signes", "Syndromes paranéoplasiques", "match", 3,
    "Syndrome paranéoplasique et cancer classique : appariez.",
    ["Appariement"],
    ["Hormones", "Tumeurs"],
    "Associations",
    "Associations classiques : hypercalcémie par PTHrP (carcinomes épidermoïdes, rein), Cushing paranéoplasique et SIADH (cancer bronchique à petites cellules), polyglobulie (rein, carcinome hépatocellulaire), hippocratisme digital (cancer bronchique), syndrome de Lambert-Eaton (petites cellules).",
    CNEC, saisie=appariement(("Hypercalcémie par PTHrP", "Carcinome épidermoïde"), ("Cushing paranéoplasique", "Cancer bronchique à petites cellules"), ("Polyglobulie", "Carcinome hépatocellulaire"), ("Hippocratisme digital", "Cancer bronchique"))))
C(Carte("dgk-l-mar1", "292-08", "biologie", "Marqueurs tumoraux", "truefalse", 3,
    "Marqueurs sériques : place réelle, vrai ou faux ?",
    ["Évaluer"],
    ["Sang", "Suivi"],
    "Principes",
    "Les marqueurs tumoraux sériques ne sont ni sensibles ni spécifiques : ils ne servent pas au dépistage (sauf PSA en individuel), ne remplacent pas la preuve histologique et servent surtout au suivi sous traitement (ACE, CA 19-9, CA 15-3, CA 125). Exceptions diagnostiques : AFP et hCG des tumeurs germinales, calcitonine dans le cancer médullaire de la thyroïde.",
    INCA, saisie=vrai_faux("V Surtout pour le suivi | Surtout pour le dépistage", "V Ne remplacent pas l’histologie | Remplacent la biopsie", "V Calcitonine : cancer médullaire | Calcitonine : cancer papillaire")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("dgk-a-ext1", "292-12", "methodologie", "Principe du bilan d’extension", "truefalse", 3,
    "Extension tumorale : choisir les examens, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dissémination", "Référentiel"],
    "Principes",
    "Bilan guidé par l’histoire naturelle (voies de dissémination lymphatique, sites métastatiques préférentiels) et le stade, conforme aux référentiels, limité aux examens qui modifient la prise en charge : pas de scintigraphie osseuse pour un petit cancer du sein localisé asymptomatique.",
    INCA, saisie=vrai_faux("V Guidé par les sites métastatiques préférentiels | Identique pour chaque cancer", "V Limité aux examens utiles à la décision | Le plus complet possible d’emblée", "V Petit sein localisé : pas de scintigraphie | Petit sein localisé : scintigraphie conseillée")))
C(Carte("dgk-a-ext2", "292-12", "methodologie", "Utilité d’un examen d’extension", "unique", 3,
    "Bilan d’extension : critère pour prescrire un examen ?",
    ["Résultat modifiant le traitement"],
    ["Décision", "Pertinence"],
    "Critère",
    "Un examen d’extension n’est prescrit que si son résultat modifie la prise en charge, selon les référentiels et l’histoire naturelle du cancer.",
    INCA, saisie=unique("+Résultat modifiant le traitement", "Demande du patient", "Disponibilité de l’appareil", "Âge supérieur à 50 ans")))
C(Carte("dgk-a-pro1", "292-16", "biologie", "Facteurs pronostiques anatomopathologiques", "multiple", 3,
    "Compte rendu anatomopathologique : facteurs pronostiques ?",
    ["Emboles vasculaires", "Marges d’exérèse", "Grade"],
    ["Tumeur", "Pronostic"],
    "Facteurs",
    "Type histologique, grade, taille, envahissement ganglionnaire, emboles vasculaires, engainements périnerveux, qualité de l’exérèse (marges), index de prolifération (Ki-67), récepteurs hormonaux, instabilité microsatellitaire.",
    CNEC, saisie=multiple("+Emboles vasculaires", "+Marges d’exérèse", "+Grade", "Groupe sanguin", "Côté opéré")))
C(Carte("dgk-a-voc1", "292-10", "biologie", "Vocabulaire anatomopathologique", "match", 3,
    "Terme et définition : appariez.",
    ["Appariement"],
    ["Compte rendu", "Tumeur"],
    "Vocabulaire",
    "Emboles : cellules tumorales dans les vaisseaux sanguins ou lymphatiques. Différenciation : ressemblance au tissu d’origine. Engainements périnerveux : cellules autour des nerfs. Infiltrant : franchissement de la membrane basale.",
    CNEC, saisie=appariement(("Emboles", "Cellules tumorales intravasculaires"), ("Différenciation", "Ressemblance au tissu d’origine"), ("Infiltrant", "Membrane basale franchie"), ("Engainement", "Envahissement autour des nerfs"))))
C(Carte("dgk-a-pre1", "292-13", "prises-en-charge", "Bilan préthérapeutique clinique", "multiple", 3,
    "Bilan préthérapeutique d’un cancer : éléments cliniques ?",
    ["Score G8 si âgé", "Préservation de la fertilité", "État nutritionnel"],
    ["Avant traitement", "Terrain"],
    "Bilan",
    "État général (OMS), comorbidités, perte de poids et dénutrition, score G8 de fragilité gériatrique puis évaluation gériatrique approfondie si anormal, préservation de la fertilité chez le sujet jeune, contexte psychosocial.",
    CNEC, saisie=multiple("+Score G8 si âgé", "+Préservation de la fertilité", "+État nutritionnel", "Score de Glasgow", "Score de Wells")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dgk-u2-anp1", "292-09", "methodologie", "Place de l’anatomopathologie en cancérologie", "truefalse", 2,
    "Examen anatomopathologique en cancérologie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Biopsie", "Tumeur"],
    "Preuve histologique",
    "L’examen anatomopathologique (biopsie ou sur pièce opératoire) affirme le diagnostic de cancer et est indispensable avant traitement sauf exceptions. Il précise le type histologique, le grade, les marges, le stade pTNM, et recherche des biomarqueurs pronostiques et prédictifs de la réponse aux traitements (récepteurs hormonaux, HER2, mutations). Le prélèvement peut être conservé en tumorothèque.",
    INCA, saisie=vrai_faux("V Indispensable avant traitement sauf exceptions | Facultatif si l’imagerie est typique", "V Biomarqueurs prédictifs (HER2) | Biomarqueurs réservés à la recherche", "V Conservation possible en tumorothèque | Destruction prévue après analyse")))
C(Carte("dgk-u2-dem1", "292-03", "methodologie", "Démarche diagnostique en cancérologie", "order", 2,
    "Ordonner la démarche diagnostique d’un cancer.",
    ["Ordre"],
    ["Tumeur", "Patient"],
    "Étapes",
    "Démarche : suspicion clinique, imagerie et biologique, preuve anatomopathologique (indispensable avant tout traitement sauf rares exceptions), bilan d’extension (stade TNM), réunion de concertation pluridisciplinaire, annonce dans le cadre du dispositif d’annonce avec remise du programme personnalisé de soins.",
    INCA, saisie=ordre("Preuve anatomopathologique", "Bilan d’extension", "Réunion de concertation pluridisciplinaire", "Consultation d’annonce et PPS")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dgk-w2-pnp1", "292-04", "signes", "Syndromes paranéoplasiques neurologiques", "match", 3,
    "Associer chaque anomalie paranéoplasique à son tableau.",
    ["Appariement"],
    ["Tumeur", "Neurologie"],
    "Cible",
    "Syndrome paranéoplasique : manifestation à distance de la tumeur, par sécrétion hormonale ou réaction auto-immune. Anti-Hu : neuronopathie sensitive, encéphalite limbique (cancer bronchique à petites cellules). Anti-Yo : dégénérescence cérébelleuse (ovaire, sein). Anti-canaux calciques : Lambert-Eaton. ACTH ectopique : Cushing.",
    CNEC, saisie=appariement(("Anticorps anti-Hu", "Neuronopathie sensitive"), ("Anticorps anti-Yo", "Dégénérescence cérébelleuse"), ("Anticorps anti-canaux calciques", "Lambert-Eaton"), ("Sécrétion d’ACTH ectopique", "Syndrome de Cushing"))))
C(Carte("dgk-w2-def1", "292-04", "mecanismes", "Définition du syndrome paranéoplasique", "unique", 1,
    "Syndrome paranéoplasique : définition ?",
    ["Manifestation à distance de la tumeur"],
    ["Cancer", "Mécanisme"],
    "Sécrétion",
    "Syndrome paranéoplasique : manifestation à distance de la tumeur, non liée à l’envahissement local ni aux métastases, due à une sécrétion (hormone, cytokine) ou à une réaction auto-immune. Il peut précéder la découverte du cancer et évolue souvent avec lui.",
    CNEC, saisie=unique("+Manifestation à distance de la tumeur", "Envahissement direct par contiguïté", "Métastase symptomatique à distance", "Effet indésirable de la chimiothérapie")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("dgk-y2-st1", "292-02", "signes", "Syndrome tumoral", "unique", 2,
    "Syndrome tumoral : définition ?",
    ["Effets physiques de la masse"],
    ["Tumeur", "Volume"],
    "Présence",
    "Le syndrome tumoral regroupe les manifestations liées à la présence physique de la tumeur primitive ou de ses métastases (masse, compression, obstruction, envahissement, ulcération, hémorragie), à distinguer des syndromes paranéoplasiques.",
    CNEC, saisie=unique("+Effets physiques de la masse", "Sécrétions hormonales à distance", "Réactions auto-immunes à distance", "Altération de l’état général")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dgk-d3-dem1", "292-03", "methodologie", "Démarche diagnostique des cancers", "order", 1,
    "Démarche diagnostique d’un cancer : dans l’ordre ?",
    ["Ordre"],
    ["Cancer", "Diagnostic"],
    "Ordre",
    "Démarche diagnostique d’un cancer : suspicion clinique ou de dépistage, preuve histologique (biopsie, analyse anatomopathologique, sauf exceptions), bilan d’extension et bilan du terrain, discussion en RCP, consultation d’annonce et remise du programme personnalisé de soins (PPS).",
    CNEC, saisie=ordre("Suspicion clinique", "Preuve histologique", "Bilan d’extension", "Discussion en RCP", "Consultation d’annonce")))
C(Carte("dgk-d3-app1", "292-01", "signes", "Cancer : points d’appel", "multiple", 1,
    "Symptômes devant faire évoquer un cancer ?",
    ["Dysphonie persistante", "Amaigrissement inexpliqué", "Adénopathie dure fixée"],
    ["Cancer", "Symptômes"],
    "Points d’appel",
    "Terrain et points d’appel d’un cancer : âge, tabac, alcool, expositions professionnelles, antécédents familiaux ; symptôme persistant ou inexpliqué (toux, dysphonie, dysphagie, saignement, masse palpable, adénopathie dure, modification du transit, ulcération chronique), altération de l’état général, syndrome paranéoplasique, thrombose veineuse non provoquée.",
    CNEC, saisie=multiple("+Dysphonie persistante", "+Amaigrissement inexpliqué", "+Adénopathie dure fixée", "Rhinorrhée claire saisonnière", "Toux aiguë fébrile de 3 jours")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dgk-e3-ps1", "292-06", "scores", "Performance status", "unique", 2,
    "Patient alité plus de 50 % de la journée : score OMS ?",
    ["3"],
    ["Autonomie", "Cancer"],
    "Score",
    "Signes généraux en cancérologie : asthénie, anorexie, amaigrissement, fièvre, sueurs ; état général : performance status OMS (ECOG) : 0 activité normale, 1 symptômes mais ambulatoire, 2 alité < 50 % de la journée, autonome, 3 alité > 50 %, autonomie limitée, 4 grabataire.",
    UICC, saisie=unique("+3", "1", "0", "2")))
C(Carte("dgk-e3-bil1", "292-11", "methodologie", "Bilan préthérapeutique : exemples", "multiple", 2,
    "Bilan préthérapeutique avant chimiothérapie : examens ?",
    ["FEVG avant anthracycline", "Clairance de la créatinine", "Audiogramme avant cisplatine"],
    ["Cancer", "Traitement"],
    "Préthérapeutique",
    "Bilan d’extension : recherche de la diffusion locorégionale et métastatique (scanner TAP, TEP, IRM, scintigraphie selon le cancer) pour le stade TNM ; bilan préthérapeutique : évalue la capacité à recevoir le traitement : fonction rénale et hépatique, NFS, FEVG (anthracyclines, trastuzumab), audiogramme (cisplatine), EFR (bléomycine), état nutritionnel, gériatrique.",
    CNEC, saisie=multiple("+FEVG avant anthracycline", "+Clairance de la créatinine", "+Audiogramme avant cisplatine", "Scanner TAP pour le stade", "Coloscopie systématique")))
C(Carte("dgk-e3-pro1", "292-15", "scores", "Pronostic : dénutrition", "truefalse", 2,
    "Pronostic en cancérologie : stade, dénutrition, état général, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cancer", "Pronostic"],
    "Pronostic",
    "Facteurs pronostiques cliniques : stade TNM (le plus important), performance status, dénutrition (perte de poids), comorbidités, âge physiologique, symptômes ; facteurs biologiques (LDH, albumine), histologiques (grade) et moléculaires.",
    INCA, saisie=vrai_faux("V Stade TNM le plus important | Âge civil le plus important", "V Dénutrition de mauvais pronostic | Dénutrition sans impact pronostique", "F Performance status sans valeur pronostique | Performance status pronostique")))
C(Carte("dgk-e3-tum1", "292-02", "signes", "Syndrome tumoral : compressions", "match", 2,
    "Compression tumorale et manifestation : appariez.",
    ["Appariement"],
    ["Tumeur", "Compression"],
    "Compressions",
    "Syndrome tumoral : manifestations liées à l’effet de masse local de la tumeur ou de ses métastases : masse palpable, compression (voie biliaire : ictère ; veine cave supérieure : œdème en pèlerine ; uretères : insuffisance rénale ; moelle : paraplégie ; nerf récurrent : dysphonie), obstruction (occlusion), envahissement (douleurs), saignement.",
    CNEC, saisie=appariement(("Veine cave supérieure", "Œdème en pèlerine"), ("Nerf récurrent", "Dysphonie"), ("Uretères", "Insuffisance rénale"), ("Moelle épinière", "Paraplégie"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dgk-j3-bil1", "292-11", "prises-en-charge", "Bilan d’extension vs pré-thérapeutique", "match", 2,
    "Associer chaque élément à son objectif",
    ["Appariement"],
    ["Cancer", "Bilan initial"],
    "Bilans",
    "Bilan d’extension : recherche de la diffusion locorégionale et à distance pour établir le stade TNM ; bilan pré-thérapeutique : évalue la capacité à recevoir le traitement : état général, fonctions d’organes, fonction rénale avant cisplatine, échographie cardiaque avant anthracyclines, EFR avant chirurgie pulmonaire, évaluation gériatrique.",
    INCA, saisie=appariement(("Bilan d’extension", "Établir le stade TNM"), ("Bilan pré-thérapeutique", "Capacité à recevoir le traitement"), ("Fonction rénale", "Avant cisplatine"), ("Échographie cardiaque", "Avant anthracyclines"))))
C(Carte("dgk-j3-ps1", "292-06", "scores", "Performance status", "match", 2,
    "Associer chaque grade de performance status à sa définition",
    ["Appariement"],
    ["Cancer", "Autonomie"],
    "OMS/ECOG",
    "L’état général est coté par le performance status OMS/ECOG : 0 = activité normale ; 1 = symptômes mais ambulatoire, travail léger possible ; 2 = alité < 50 % de la journée, autonome, incapable de travailler ; 3 = alité > 50 % ; 4 = grabataire ; c’est un facteur pronostique et décisionnel.",
    INCA, saisie=appariement(("0", "Activité normale"), ("1", "Symptômes, travail léger possible"), ("2", "Alité moins de la moitié de la journée"), ("4", "Grabataire"))))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-292-01", "292-07", "imagerie", "Métastases", "unique", 5,
    "Métastases hépatiques diffuses : quel dosage s’élève en premier ?",
    ["Phosphatases alcalines et GGT"],
    ["Cholestase anictérique", "Infiltration"],
    "Biologie",
    "La cholestase anictérique est le signe biologique le plus sensible.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Phosphatases alcalines et GGT", "Créatinine et urée", "Troponine", "Lipase")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-292-02", "292-08", "biologie", "Marqueurs tumoraux", "unique", 8,
    "Marqueur qui monte juste après la première chimiothérapie : que penser ?",
    ["Lyse tumorale possible"],
    ["Pic transitoire", "Recontrôler avant de changer"],
    "Biologie",
    "Deux hausses successives sont plus parlantes.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Lyse tumorale possible", "Progression certaine", "Erreur de patient", "Allergie au traitement")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-292-03", "292-03", "signes", "Cancérologie", "unique", 7,
    "Démarche diagnostique d’un cancer : quelle preuve est indispensable ?",
    ["Histologique"],
    ["Avant tout traitement", "Rares exceptions"],
    "Sémiologie",
    "CHC sur cirrhose : imagerie parfois suffisante.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Histologique", "Biologique", "Radiologique", "Clinique")))
C(Carte("v70-292-04", "292-03", "sante-publique", "Cancérologie", "unique", 7,
    "TNM : que précise la lettre M ?",
    ["Métastases à distance"],
    ["M0 ou M1", "T : tumeur, N : ganglions"],
    "Santé publique",
    "cTNM clinique, pTNM anatomique.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Métastases à distance", "Marges", "Mitoses", "Multifocalité")))
C(Carte("v70-292-05", "292-03", "sante-publique", "Cancérologie", "unique", 7,
    "Performance status à 2 : que signifie-t-il ?",
    ["Alité moins d’un demi-jour"],
    ["Échelle OMS de 0 à 4", "Autonome, incapable de travailler"],
    "Santé publique",
    "3 : alité plus de la moitié.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Alité moins d’un demi-jour", "Activité normale", "Grabataire", "Gêne légère à l’effort seul")))
C(Carte("v70-292-06", "292-09", "imagerie", "Cancérologie", "unique", 7,
    "Marge « R1 » après chirurgie : que signifie-t-elle ?",
    ["Résidu microscopique"],
    ["Tumeur au contact de l’encre", "R0 : marges saines"],
    "Imagerie",
    "R2 : visible à l’œil nu.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Résidu microscopique", "Résection complète", "Résidu macroscopique", "Récidive à un an")))
C(Carte("v70-292-07", "292-09", "sante-publique", "Cancérologie", "unique", 7,
    "Examen extemporané : pendant quel temps le demande-t-on ?",
    ["L’intervention"],
    ["Réponse en 20 à 30 minutes", "Coupe congelée"],
    "Exploration",
    "Moins fiable que l’examen définitif.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+L’intervention", "La consultation", "La chimiothérapie", "Le suivi à un an")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-292-08", "292-01", "signes", "Signes d’appel de cancer", "unique", 7,
    "Hippocratisme digital récent : quel cancer chercher ?",
    ["Bronchique"],
    ["Ostéoarthropathie hypertrophiante", "Scanner du thorax"],
    "Sémiologie",
    "Aussi mésothéliome.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Bronchique", "Ovarien", "Laryngé", "Cutané")))
C(Carte("v70-292-09", "292-06", "signes", "Signes généraux en cancérologie", "unique", 7,
    "Capable de se soigner mais ne travaille plus, au lit < 50 % : quel OMS ?",
    ["2"],
    ["Performance status", "ECOG"],
    "Seuil",
    "3 : alité plus de la moitié.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+2", "3", "1", "4")))
C(Carte("v70-292-10", "292-08", "biologie", "Marqueurs tumoraux", "unique", 7,
    "Quel marqueur sert au dépistage organisé en population générale ?",
    ["Aucun"],
    ["Spécificité insuffisante", "Suivi surtout"],
    "Biologie",
    "PSA : décision partagée.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Aucun", "PSA", "CA 19-9", "ACE")))
C(Carte("v70-292-11", "292-14", "signes", "TNM", "unique", 7,
    "TNM : que signifie Tis ?",
    ["Carcinome in situ"],
    ["Membrane basale intacte", "Pas de métastase"],
    "Sémiologie",
    "T0 : pas de tumeur retrouvée.",
    ("UICC · TNM Classification of Malignant Tumours, 8th edition (2017)", "https://www.uicc.org/resources/tnm"), saisie=unique("+Carcinome in situ", "Tumeur inconnue", "Tumeur inopérable", "Tumeur récidivante")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-292-12", "292-05", "etiologies", "Syndromes paranéoplasiques", "unique", 7,
    "Hyponatrémie par SIADH : quel cancer du poumon ?",
    ["À petites cellules"],
    ["ADH ectopique", "Aussi Lambert-Eaton"],
    "Étiologie",
    "Chimiothérapie rapide.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+À petites cellules", "Adénocarcinome", "Épidermoïde", "Carcinoïde bronchique typique")))
C(Carte("v70-292-13", "292-10", "sante-publique", "Compte rendu anatomopathologique", "unique", 7,
    "Résection R2 : que signifie-t-elle ?",
    ["Reste tumoral visible"],
    ["R0 : complète", "Décrite par le chirurgien"],
    "Santé publique",
    "R1 : microscopique.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Reste tumoral visible", "Marges saines", "Reste microscopique", "Deux ganglions atteints")))
C(Carte("v71-292-01", "292-01", "signes", "Doigts bombés", "unique", 5,
    "Des ongles en verre de montre apparus en trois mois évoquent quel cancer ?",
    ["Bronchique"],
    ["Syndrome paranéoplasique", "Douleurs des poignets"],
    "Cancer",
    "Avec des douleurs osseuses, on parle d’ostéoarthropathie hypertrophiante de Pierre Marie.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Bronchique", "Colique", "Thyroïdien", "Prostatique")))
C(Carte("v71-292-02", "292-09", "methodologie", "La réponse pendant que l’on opère", "unique", 1,
    "Extemporané : à quel moment le chirurgien reçoit-il le résultat ?",
    ["Pendant l’intervention"],
    ["Coupe congelée", "Adapte le geste"],
    "Moment",
    "Le tissu est congelé puis coupé.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Pendant l’intervention", "Une semaine plus tard", "La veille du bloc", "À la consultation de contrôle")))
C(Carte("v71-292-03", "292-09", "signes", "Un liseré douteux", "unique", 2,
    "Compte rendu opératoire « R1 » : que reste-t-il chez le patient ?",
    ["Résidu microscopique"],
    ["R0 : marges saines", "R2 : macroscopique"],
    "Signification",
    "R2 désigne un reste visible à l’œil nu.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Résidu microscopique", "Résidu visible à l’œil nu", "Aucune cellule tumorale", "Métastase hépatique")))
C(Carte("v71-292-04", "292-03", "maladies", "La dernière lettre du trio", "unique", 1,
    "Classification TNM : foie, os ou poumon atteints modifient quelle information ?",
    ["Métastases à distance"],
    ["Codées 0 ou 1", "Au-delà des ganglions régionaux"],
    "Lettre M",
    "Elle vaut 0 ou 1.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Métastases à distance", "Taille de la tumeur", "Ganglions régionaux", "Grade histologique")))
C(Carte("v71-292-05", "292-14", "maladies", "Encore derrière la membrane", "unique", 1,
    "Compte rendu de conisation classé pTis : que lire au patient ?",
    ["Carcinome in situ"],
    ["Membrane basale respectée", "Pas de métastase possible"],
    "Signification",
    "La membrane basale est respectée.",
    ("UICC · TNM Classification of Malignant Tumours, 8th edition (2017)", "https://www.uicc.org/resources/tnm"), saisie=unique("+Carcinome in situ", "Tumeur invasive débutante", "Tumeur non retrouvée", "Tumeur étendue aux organes voisins")))
C(Carte("v71-292-06", "292-03", "scores", "Debout plus que couché", "unique", 2,
    "Patient autonome mais incapable de travailler, OMS 2 : combien de temps passe-t-il au lit ?",
    ["Alité moins d’un demi-jour"],
    ["Prend soin de lui-même", "Seuil habituel d’une chimiothérapie"],
    "Définition",
    "Il prend soin de lui-même.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Alité moins d’un demi-jour", "Alité en permanence", "Alité plus de la moitié du temps", "Activité professionnelle normale")))
C(Carte("v71-292-07", "292-06", "scores", "Plus de temps allongé que debout", "unique", 2,
    "Métastatique levé quelques heures par jour, aide partielle pour la toilette : quel OMS ?",
    ["3"],
    ["Chimiothérapie à discuter", "Au lit plus de la moitié du jour"],
    "Score",
    "La chimiothérapie devient souvent déraisonnable.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+3", "0", "1", "4")))
C(Carte("v71-292-08", "292-06", "scores", "Autonome, mais plus au bureau", "unique", 2,
    "Patiente autonome pour ses soins, souvent debout, sans activité professionnelle : quel OMS ?",
    ["2"],
    ["Couchée moins de la moitié du jour", "Traitement souvent possible"],
    "Score",
    "Un traitement oncologique reste souvent possible.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+2", "0", "4", "5")))
C(Carte("v71-292-09", "292-01", "signes", "Ce ganglion ne bouge pas", "unique", 2,
    "Symptômes devant faire évoquer un cancer : quel ganglion ?",
    ["Une adénopathie dure fixée"],
    ["Indolore", "Sus-claviculaire"],
    "Ganglion",
    "Dysphonie persistante et amaigrissement inexpliqué alertent aussi.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Une adénopathie dure fixée", "Une adénopathie molle et mobile", "Une adénopathie sensible et fluctuante", "Une adénopathie petite et ancienne")))
C(Carte("v71-292-10", "292-01", "signes", "Une toux de trop", "unique", 1,
    "Terrain et point d’appel d’un cancer : quel symptôme banal chez un fumeur ?",
    ["Une toux persistante"],
    ["Radiographie", "Trois semaines"],
    "Symptôme",
    "Une modification récente de la toux a la même valeur.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Une toux persistante", "Une toux de deux jours", "Un éternuement", "Un rhume des foins")))
C(Carte("v71-292-11", "292-01", "signes", "Une horloge déréglée", "unique", 1,
    "Après 50 ans, quel changement digestif récent est un point d’appel de cancer ?",
    ["Une modification du transit"],
    ["Coloscopie", "Sang dans les selles"],
    "Signe",
    "Une altération de l’état général ou un syndrome paranéoplasique sont d’autres alertes.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Une modification du transit", "Une aérophagie ancienne", "Une intolérance aux épices", "Une régurgitation après le café")))
C(Carte("v71-292-12", "292-12", "sante-publique", "Seulement si cela change la suite", "unique", 2,
    "Bilan d’extension d’un cancer : quels examens faut-il choisir ?",
    ["Ceux utiles à la décision"],
    ["Stade présumé", "Sites préférentiels"],
    "Critère de choix",
    "Un petit cancer du sein localisé ne demande pas de scintigraphie.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Ceux utiles à la décision", "Tous ceux disponibles", "Les plus récents", "Ceux demandés par la famille")))
C(Carte("v71-292-13", "292-12", "mecanismes", "Là où il aime aller", "unique", 2,
    "Extension tumorale : qu’est-ce qui guide le choix des examens ?",
    ["Les sites métastatiques préférentiels"],
    ["Histoire naturelle", "Stade présumé"],
    "Guide",
    "On se limite aux examens utiles à la décision.",
    ("INCa · Dispositif d’annonce et parcours de soins en cancérologie", "https://www.e-cancer.fr"), saisie=unique("+Les sites métastatiques préférentiels", "L’âge du radiologue", "Le groupe sanguin", "Le sexe du patient seul")))
C(Carte("v71-292-14", "292-08", "biologie", "Le pic qui trompe", "unique", 8,
    "ACE en hausse à J10 de la première cure, scanner stable : quelle explication ?",
    ["Une lyse tumorale possible"],
    ["Pic transitoire", "Recontrôle"],
    "Explication",
    "On ne change pas de traitement sur ce seul résultat précoce.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Une lyse tumorale possible", "Un échec certain", "Une seconde tumeur", "Une erreur d’étiquetage")))
C(Carte("v71-292-15", "292-07", "biologie", "Des enzymes de la bile", "unique", 5,
    "Foie envahi par des métastases : quelles enzymes montent avant la bilirubine ?",
    ["Phosphatases alcalines et GGT"],
    ["Cholestase anictérique", "LDH aussi"],
    "Enzymes",
    "La bilirubine monte plus tard.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Phosphatases alcalines et GGT", "Amylase et lipase", "CPK et troponine", "Aldolase et rénine")))
C(Carte("v71-292-16", "292-07", "biologie", "Une prise de sang réclamée", "unique", 4,
    "Marqueurs tumoraux chez un sujet sain : que faut-il en dire ?",
    ["Inadaptés au dépistage"],
    ["Faux positifs", "Suivi sous traitement"],
    "Usage",
    "La biologie oriente, l’anatomopathologie affirme.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Inadaptés au dépistage", "Obligatoires dès 50 ans", "Remplacés par la CRP", "Suffisants pour conclure")))
C(Carte("v71-292-17", "292-08", "biologie", "Un tube pour tout voir ?", "unique", 7,
    "Dépistage organisé en population générale : quelle prise de sang prévoir ?",
    ["Aucune"],
    ["Réservés au suivi", "Trop de faux positifs"],
    "Dosage",
    "La cinétique après traitement est leur vrai usage.",
    ("Collège national des enseignants de cancérologie · Référentiel, item 292 Diagnostic des cancers", "https://www.e-cancer.fr"), saisie=unique("+Aucune", "L’ACE", "Le CA 125", "Le CA 19-9")))
