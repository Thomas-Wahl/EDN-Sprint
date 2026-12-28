"""Item 241 · Goitre, nodules thyroïdiens et cancers thyroïdiens."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

SFE = ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001")
TIRADS = ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927")
BETH = ("Ali et al. · Système de Bethesda pour la cytologie thyroïdienne, Thyroid 2023", "https://doi.org/10.1089/thy.2023.0141")
COL = ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org")

LOT = Lot(items=[241], theme={241: "endo"}, icone={241: "thyroid"}, etiquette={241: "Thyroïde"})
C = LOT.cartes.append

C(Carte("goit-def", "241-01", "seuils", "Définition du goitre", "match", 2,
    "Associe chaque situation au volume thyroïdien définissant un goitre.",
    ["Femme > 18 mL, homme > 20 mL à l’échographie"],
    ["Clinique : lobe plus gros que la phalangette du pouce", "Échographie"],
    "Volume",
    "Le goitre est une augmentation du volume de la glande thyroïde : cliniquement, chaque lobe est plus volumineux que la dernière phalange du pouce du patient ; à l’échographie, volume supérieur à 18 mL chez la femme et 20 mL chez l’homme adulte (seuils plus bas chez l’enfant selon l’âge). Il peut être diffus ou nodulaire, euthyroïdien ou dysthyroïdien.",
    COL, saisie=appariement(("Femme adulte", "Plus de 18 mL"), ("Homme adulte", "Plus de 20 mL"), ("Examen clinique", "Lobe plus gros que la phalangette du pouce"))))
C(Carte("goit-imagerie", "241-02", "imagerie", "Imagerie thyroïdienne", "match", 2,
    "Associe chaque situation à l’imagerie indiquée.",
    ["Nodule ou goitre : échographie ; TSH basse : scintigraphie ; goitre plongeant : scanner"],
    ["Pas de scintigraphie si TSH normale", "Iode"],
    "Indication",
    "L’échographie cervicale est l’examen de première intention devant tout goitre ou nodule (volume, structure, score EU-TIRADS, adénopathies). La scintigraphie (iode 123 ou technétium) est indiquée si la TSH est basse ou à la limite basse, pour rechercher un nodule hyperfonctionnel. Le scanner cervico-thoracique, de préférence sans injection d’iode, évalue un goitre plongeant ou compressif. La radiographie et la TEP n’ont pas de place en routine.",
    SFE, saisie=appariement(("Nodule palpable, TSH normale", "Échographie cervicale"), ("Nodule avec TSH basse", "Scintigraphie thyroïdienne"), ("Goitre plongeant compressif", "Scanner cervico-thoracique"))))
C(Carte("goit-scinti", "241-02", "imagerie", "Place de la scintigraphie", "truefalse", 2,
    "Scintigraphie thyroïdienne devant un nodule : vrai ou faux ?",
    ["Seulement si TSH basse ou à la limite basse"],
    ["Nodule chaud", "Pas de cytoponction"],
    "TSH",
    "La scintigraphie n’est indiquée que si la TSH est basse ou à la limite inférieure de la normale, pour identifier un nodule hyperfonctionnel (chaud), qui est quasi toujours bénin et ne nécessite pas de cytoponction. Elle n’est plus réalisée systématiquement devant un nodule à TSH normale.",
    SFE, saisie=vrai_faux("V Elle est indiquée si la TSH est basse | Elle est indiquée si la TSH est élevée", "F Elle est systématique devant tout nodule | Elle n’est pas systématique devant un nodule", "V Un nodule chaud ne justifie pas de cytoponction | Un nodule chaud impose une cytoponction", "V Elle utilise l’iode 123 ou le technétium | Elle utilise du gadolinium")))
C(Carte("goit-facteurs", "241-03", "etiologies", "Facteurs favorisants", "sort", 3,
    "Facteur favorisant un goitre ou un cancer de la thyroïde ?",
    ["Goitre : carence iodée, femme, grossesse, tabac ; cancer : irradiation cervicale, NEM2"],
    ["Enfance", "Hérédité"],
    "Facteur",
    "Goitre et nodules : carence iodée, sexe féminin, grossesse, âge, tabac, hérédité, goitrogènes (lithium), obésité et insulinorésistance. Cancer : irradiation cervicale dans l’enfance (radiothérapie, accidents nucléaires), antécédents familiaux de cancer différencié, néoplasie endocrinienne multiple de type 2 (mutation de RET) pour le cancer médullaire, polypose adénomateuse familiale.",
    COL, saisie=tri("Goitre", "Cancer", a=["Carence iodée", "Grossesse", "Tabac"], b=["Irradiation cervicale dans l’enfance", "Mutation germinale de RET", "Antécédent familial de cancer thyroïdien"])))
C(Carte("goit-etiologies", "241-04", "maladies", "Trois causes de goitre", "match", 2,
    "Associe chaque type de goitre à sa cause.",
    ["Goitre simple ou multinodulaire, Basedow, Hashimoto"],
    ["Diffus ou nodulaire", "Auto-immunité"],
    "Étiologie",
    "Trois grandes causes de goitre : le goitre simple (diffus, euthyroïdien, évoluant vers le goitre multinodulaire, lié notamment à la carence iodée) ; la maladie de Basedow (goitre diffus homogène, vasculaire, soufflant, avec hyperthyroïdie et anticorps anti-récepteur de la TSH) ; la thyroïdite de Hashimoto (goitre ferme, hétérogène, anticorps anti-TPO, évolution vers l’hypothyroïdie).",
    COL, saisie=appariement(("Goitre diffus vasculaire avec exophtalmie", "Maladie de Basedow"), ("Goitre ferme, anticorps anti-TPO élevés", "Thyroïdite de Hashimoto"), ("Goitre multinodulaire euthyroïdien", "Goitre simple évolué"))))
C(Carte("goit-complications", "241-05", "complications", "Complications du goitre", "multi", 2,
    "Complications évolutives d’un goitre multinodulaire ?",
    ["Compression, hyperthyroïdie, rarement cancer"],
    ["Surcharge iodée", "Dyspnée"],
    "Évolution",
    "Complications évolutives du goitre : compression des organes de voisinage (trachée avec dyspnée, œsophage avec dysphagie, nerf récurrent avec dysphonie, veines avec syndrome cave supérieur), surtout si goitre plongeant ; hyperthyroïdie par autonomisation (goitre multinodulaire toxique, notamment après surcharge iodée) ; plus rarement cancérisation d’un nodule. Hématocèle (hémorragie intranodulaire) possible.",
    COL, saisie=multiple("+Compression trachéale", "+Hyperthyroïdie", "+Dysphonie par atteinte récurrentielle", "+Cancer d’un nodule", "Insuffisance surrénale", "Hypercalcémie")))
C(Carte("goit-bilan", "241-06", "biologie", "Bilan d’un goitre", "multi", 2,
    "Examens de première intention devant un goitre ?",
    ["TSH, échographie cervicale ; anticorps selon la TSH"],
    ["Étiologie ensuite", "Basedow si hyperthyroïdie"],
    "Fonction d’abord",
    "Première intention : TSH (complétée par la T4 libre si anormale) et échographie cervicale. Selon la TSH : anticorps anti-TPO si TSH élevée (Hashimoto), anticorps anti-récepteur de la TSH si TSH basse (Basedow) et scintigraphie si nodules. Évaluation de la compression (scanner, explorations fonctionnelles respiratoires) si goitre volumineux ou plongeant.",
    COL, saisie=multiple("+TSH", "+Échographie cervicale", "+Anticorps anti-TPO si TSH élevée", "+Anti-récepteur de la TSH si TSH basse", "Thyroglobuline sérique", "TEP-scanner")))
C(Carte("nod-def", "241-07", "maladies", "Nodule thyroïdien", "truefalse", 1,
    "Nodule thyroïdien : vrai ou faux ?",
    ["Hypertrophie localisée, très fréquente, cancer dans environ 5 %"],
    ["Incidentalome", "Échographie"],
    "Fréquent",
    "Un nodule thyroïdien est une hypertrophie localisée de la glande, palpable ou découverte à l’imagerie (incidentalome). Il est très fréquent : palpable chez 5 % des adultes, échographique chez plus de la moitié après 60 ans, plus fréquent chez la femme. Environ 5 % des nodules sont malins.",
    SFE, saisie=vrai_faux("V La majorité des nodules sont bénins | La majorité des nodules sont malins", "V Les nodules sont plus fréquents chez la femme | Les nodules sont plus fréquents chez l’homme", "F La moitié des nodules sont des cancers | Environ 5 % des nodules sont des cancers", "V Les nodules deviennent plus fréquents avec l’âge | Les nodules deviennent plus rares avec l’âge")))
C(Carte("nod-problemes", "241-08", "methodologie", "Deux questions devant un nodule", "multi", 1,
    "Deux questions à résoudre devant un nodule thyroïdien ?",
    ["Est-il malin ? Est-il hyperfonctionnel ?"],
    ["Cancer", "TSH"],
    "Deux questions",
    "Devant un nodule thyroïdien, deux problématiques : la nature (bénin ou malin, environ 5 % de cancers), évaluée par la clinique, l’échographie (EU-TIRADS) et la cytoponction ; le retentissement fonctionnel (nodule toxique ou hyperfonctionnel), évalué par la TSH et la scintigraphie si TSH basse. La compression est une troisième question pour les gros nodules.",
    SFE, saisie=multiple("+Risque de malignité", "+Caractère hyperfonctionnel", "Origine auto-immune", "Risque infectieux", "Carence en vitamine D", "Âge osseux")))
C(Carte("nod-clinique", "241-09", "signes", "Éléments cliniques suspects", "multi", 2,
    "Éléments cliniques faisant suspecter un nodule malin ?",
    ["Irradiation dans l’enfance, croissance rapide, nodule dur fixé, adénopathie, dysphonie"],
    ["Âge extrême", "Antécédents familiaux"],
    "Suspicion",
    "Arguments cliniques de suspicion : antécédent d’irradiation cervicale dans l’enfance, antécédents familiaux de cancer thyroïdien ou de NEM2, âge inférieur à 20 ans ou supérieur à 60 ans, sexe masculin, nodule dur, irrégulier, fixé, augmentation rapide de volume, adénopathie cervicale, dysphonie (paralysie récurrentielle), dysphagie, flush ou diarrhée motrice (cancer médullaire).",
    SFE, saisie=multiple("+Irradiation cervicale dans l’enfance", "+Nodule dur et fixé", "+Adénopathie cervicale homolatérale", "+Dysphonie", "Nodule mou et mobile", "TSH basse")))
C(Carte("nod-bilan", "241-10", "biologie", "Bilan initial d’un nodule", "multi", 1,
    "Examens de première intention devant un nodule thyroïdien ?",
    ["TSH et échographie cervicale avec score EU-TIRADS"],
    ["Calcitonine discutée", "Nodule chaud si hyperthyroïdie"],
    "Biologie et imagerie",
    "Première intention : dosage de la TSH et échographie cervicale par un opérateur entraîné (taille, score EU-TIRADS, aires ganglionnaires). La calcitonine se discute (avant chirurgie, contexte familial, nodule suspect). Scintigraphie si TSH basse. Les dosages de thyroglobuline et d’anticorps n’ont pas de place dans le diagnostic du nodule.",
    SFE, saisie=multiple("+TSH", "+Échographie cervicale", "+Score EU-TIRADS", "+Exploration des aires ganglionnaires", "Thyroglobuline", "Scintigraphie")))
C(Carte("nod-tirads", "241-10", "scores", "Score EU-TIRADS", "match", 2,
    "Associe chaque score EU-TIRADS à son risque de malignité.",
    ["2 bénin, 3 faible, 4 intermédiaire, 5 élevé"],
    ["Échographie", "Seuil de cytoponction"],
    "Score",
    "EU-TIRADS : 1 absence de nodule ; 2 bénin (kyste pur, spongiforme), risque quasi nul ; 3 faible risque (nodule ovalaire, lisse, iso ou hyperéchogène), 2 à 4 % ; 4 risque intermédiaire (légèrement hypoéchogène), 6 à 17 % ; 5 risque élevé (au moins un signe de forte suspicion : très hypoéchogène, plus épais que large, contours irréguliers, microcalcifications), 26 à 87 %.",
    TIRADS, saisie=appariement(("EU-TIRADS 2", "Bénin"), ("EU-TIRADS 3", "Risque faible"), ("EU-TIRADS 4", "Risque intermédiaire"), ("EU-TIRADS 5", "Risque élevé"))))
C(Carte("nod-echo-signes", "241-10", "imagerie", "Signes échographiques suspects", "multi", 2,
    "Signes échographiques de forte suspicion d’un nodule thyroïdien ?",
    ["Très hypoéchogène, plus épais que large, contours irréguliers, microcalcifications"],
    ["EU-TIRADS 5", "Cytoponction dès 10 mm"],
    "Suspicion",
    "Signes de forte suspicion (EU-TIRADS 5) : nodule très hypoéchogène, forme plus épaisse que large (non ovalaire), contours irréguliers ou spiculés, microcalcifications. S’y ajoutent les adénopathies d’allure métastatique. Les nodules kystiques purs ou spongiformes sont bénins.",
    TIRADS, saisie=multiple("+Très hypoéchogène", "+Plus épais que large", "+Microcalcifications", "+Contours irréguliers", "Kyste pur", "Aspect spongiforme")))
C(Carte("nod-cyto-indic", "241-11", "seuils", "Seuils de cytoponction", "match", 3,
    "Associe chaque score EU-TIRADS à la taille justifiant une cytoponction.",
    ["5 : 10 mm, 4 : 15 mm, 3 : 20 mm"],
    ["Plus grand diamètre", "Adénopathie suspecte"],
    "Taille",
    "Indications de cytoponction échoguidée selon EU-TIRADS et la taille : EU-TIRADS 5 à partir de 10 mm (voire moins si adénopathie suspecte ou contexte à risque), EU-TIRADS 4 à partir de 15 mm, EU-TIRADS 3 à partir de 20 mm. Pas de cytoponction pour EU-TIRADS 2 ni pour un nodule hyperfonctionnel. Une adénopathie suspecte est ponctionnée avec dosage de thyroglobuline dans le liquide.",
    SFE, saisie=appariement(("EU-TIRADS 5", "10 mm"), ("EU-TIRADS 4", "15 mm"), ("EU-TIRADS 3", "20 mm"))))
C(Carte("nod-bethesda", "241-11", "scores", "Classification de Bethesda", "match", 3,
    "Associe chaque catégorie de Bethesda à la conduite habituelle.",
    ["II bénin : surveillance ; VI malin : chirurgie ; I non diagnostique : répéter"],
    ["Six catégories", "Lésion folliculaire"],
    "Bethesda",
    "Le système de Bethesda classe la cytologie en 6 catégories : I non diagnostique (répéter la cytoponction), II bénin (surveillance), III atypies de signification indéterminée (répéter, biologie moléculaire ou chirurgie), IV néoplasme folliculaire (chirurgie diagnostique, souvent lobo-isthmectomie), V suspect de malignité et VI malin (chirurgie).",
    BETH, saisie=appariement(("Bethesda I", "Nouvelle cytoponction"), ("Bethesda II", "Surveillance"), ("Bethesda IV", "Lobo-isthmectomie diagnostique"), ("Bethesda VI", "Thyroïdectomie"))))
C(Carte("nod-histo", "241-12", "maladies", "Types de cancers thyroïdiens", "match", 2,
    "Associe chaque cancer thyroïdien à sa caractéristique.",
    ["Papillaire : lymphatique ; vésiculaire : hématogène ; médullaire : calcitonine ; anaplasique : grave"],
    ["Cellules C", "Pronostic"],
    "Histologie",
    "Cancers différenciés d’origine folliculaire : papillaire (80 à 85 %, extension ganglionnaire lymphatique, excellent pronostic), vésiculaire (extension hématogène, métastases osseuses et pulmonaires). Cancer médullaire (cellules C, sécrétion de calcitonine et d’ACE, forme héréditaire par mutation de RET dans 25 % des cas, NEM2). Cancer anaplasique (sujet âgé, croissance très rapide, pronostic très sombre).",
    COL, saisie=appariement(("Cancer papillaire", "Métastases ganglionnaires cervicales"), ("Cancer vésiculaire", "Métastases osseuses et pulmonaires"), ("Cancer médullaire", "Calcitonine élevée"), ("Cancer anaplasique", "Masse à croissance très rapide du sujet âgé"))))
C(Carte("nod-medullaire", "241-12", "maladies", "Cancer médullaire", "multi", 3,
    "Cancer médullaire de la thyroïde : vrai pour quels éléments ?",
    ["Cellules C, calcitonine, mutation RET, NEM2, dépistage familial"],
    ["NEM 2", "Diarrhée"],
    "Cellules C",
    "Le cancer médullaire dérive des cellules C parafolliculaires : marqueurs calcitonine et ACE, diarrhée motrice et flush possibles. Forme héréditaire dans environ 25 % des cas (mutation germinale de RET, NEM2A avec phéochromocytome et hyperparathyroïdie, NEM2B), justifiant une recherche de mutation chez tout patient et un dépistage familial. Rechercher un phéochromocytome avant la chirurgie.",
    COL, saisie=multiple("+Calcitonine élevée", "+Mutation de RET", "+Recherche de phéochromocytome", "+Dépistage génétique familial", "Origine folliculaire", "Traitement par iode radioactif")))
C(Carte("nod-ttt", "241-13", "prises-en-charge", "Prise en charge des nodules bénins", "match", 2,
    "Associe chaque situation à la prise en charge habituelle.",
    ["Bénin asymptomatique : surveillance ; nodule toxique : iode 131 ou chirurgie ; goitre compressif : thyroïdectomie"],
    ["Pas de lévothyroxine frénatrice", "Radiofréquence"],
    "Traitement",
    "Nodule bénin asymptomatique : surveillance clinique et échographique espacée. Nodule toxique ou goitre multinodulaire toxique : iode radioactif ou chirurgie. Goitre multinodulaire compressif ou plongeant : thyroïdectomie totale. Nodule bénin volumineux symptomatique : chirurgie (lobo-isthmectomie) ou techniques de thermoablation (radiofréquence). Kyste récidivant : alcoolisation.",
    SFE, saisie=appariement(("Nodule bénin asymptomatique", "Surveillance échographique"), ("Nodule toxique", "Iode 131 ou chirurgie"), ("Goitre multinodulaire compressif", "Thyroïdectomie totale"), ("Kyste récidivant", "Alcoolisation"))))
C(Carte("nod-ancien", "241-13", "medicaments", "Lévothyroxine frénatrice", "sort", 3,
    "Nodule thyroïdien : ancienne pratique ou recommandation actuelle ?",
    ["Actuel : pas de lévothyroxine frénatrice, scintigraphie si TSH basse"],
    ["Consensus 2022", "Fibrillation atriale, ostéoporose"],
    "Frénation",
    "Ancienne pratique : traitement frénateur par lévothyroxine pour faire régresser un nodule bénin, scintigraphie systématique devant tout nodule. Pratique actuelle : la lévothyroxine frénatrice n’est plus recommandée (efficacité faible, risques de fibrillation atriale et d’ostéoporose) ; la scintigraphie est réservée aux TSH basses ; l’indication de cytoponction repose sur EU-TIRADS et la taille.",
    SFE, saisie=tri("Ancienne pratique", "Pratique actuelle", a=["Lévothyroxine frénatrice d’un nodule bénin", "Scintigraphie devant tout nodule"], b=["Surveillance d’un nodule bénin", "Scintigraphie si TSH basse", "Cytoponction guidée par EU-TIRADS"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "goit-def": "edn-241-definition",
    "goit-imagerie": "edn-241-imagerie",
    "goit-facteurs": "edn-241-iode",
    "goit-etiologies": "edn-241-etiologie",
    "goit-complications": "edn-241-compression",
    "goit-bilan": "edn-241-tsh",
    "nod-def": "edn-241-nodule",
    "nod-problemes": "edn-241-enjeux",
    "nod-clinique": "edn-241-irradiation",
    "nod-bilan": "edn-241-premier-bilan",
    "nod-cyto-indic": "edn-241-cytoponction",
    "nod-histo": "edn-241-papillaire",
    "nod-ttt": "edn-241-surveillance"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("goit-v-etiol", "241-04", "maladies", "Causes de goitre", "single", 5,
    "Goitre diffus, exophtalmie, TSH effondrée. Cause ?",
    ["Maladie de Basedow"],
    ["Anti-récepteur de la TSH", "Orbite", "Hyperthyroïdie"],
    "Auto-immunité",
    "Trois grandes causes de goitre : goitre simple ou multinodulaire (carence iodée relative, euthyroïdie au début), maladie de Basedow (goitre diffus vasculaire, hyperthyroïdie, exophtalmie, anticorps anti-récepteur de la TSH), thyroïdite de Hashimoto (goitre ferme, hypothyroïdie, anticorps anti-TPO).",
    COL, saisie=unique("+Maladie de Basedow", "Thyroïdite de Hashimoto", "Goitre multinodulaire", "Cancer médullaire")))
C(Carte("goit-v-compl", "241-05", "complications", "Complications du goitre", "truefalse", 5,
    "Évolution d’un goitre multinodulaire : vrai ou faux ?",
    ["Compression, hyperthyroïdie, rarement cancer"],
    ["Trachée", "Iode", "Toxique"],
    "Trois risques",
    "Complications d’un goitre multinodulaire : compression (dyspnée, dysphagie, dysphonie par atteinte récurrentielle à faire évoquer un cancer, syndrome cave supérieur si plongeant), hyperthyroïdie (goitre multinodulaire toxique, parfois déclenchée par un apport iodé : produit de contraste, amiodarone), transformation maligne rare.",
    COL, saisie=vrai_faux("V Un produit de contraste iodé peut déclencher une hyperthyroïdie | Un produit de contraste iodé protège de l’hyperthyroïdie",
                          "V Un goitre plongeant peut comprimer la veine cave supérieure | Un goitre plongeant épargne le médiastin",
                          "F La transformation maligne est la complication la plus fréquente | La transformation maligne est rare")))
C(Carte("nod-v-problemes", "241-08", "maladies", "Deux questions devant un nodule", "match", 5,
    "Associe chaque question posée par un nodule thyroïdien à l’examen qui y répond.",
    ["Fonction : TSH ; malignité : échographie, cytologie"],
    ["Hormone", "Aiguille", "Classification"],
    "Deux problèmes",
    "Un nodule thyroïdien pose deux questions : est-il hyperfonctionnel (TSH ; si basse, scintigraphie : nodule chaud, rarement malin) ? Est-il malin (échographie avec score EU-TIRADS, cytoponction selon la taille et le score, classification de Bethesda) ? La calcitonine se discute selon le contexte (cancer médullaire).",
    SFE, saisie=appariement(("Fonction du nodule", "TSH"), ("Nodule hyperfonctionnel", "Scintigraphie"), ("Risque de malignité", "Échographie EU-TIRADS"), ("Nature cellulaire", "Cytoponction"))))
C(Carte("nod-v-clinique", "241-09", "signes", "Clinique d’un nodule suspect", "truefalse", 6,
    "Nodule thyroïdien suspect de malignité : vrai ou faux ?",
    ["Irradiation, croissance rapide, dysphonie"],
    ["Cou", "Récurrent", "Âge"],
    "Drapeaux rouges",
    "Arguments cliniques de malignité : antécédent d’irradiation cervicale dans l’enfance, antécédent familial de cancer médullaire (NEM 2), âge < 20 ans ou > 60 ans, sexe masculin, nodule dur, irrégulier, fixé, croissance rapide, adénopathies cervicales, dysphonie par paralysie récurrentielle.",
    SFE, saisie=vrai_faux("V Une adénopathie cervicale est un argument de malignité | Une adénopathie cervicale est rassurante",
                          "V Le sexe masculin est un facteur de risque | Le sexe masculin protège",
                          "F Un nodule mou et mobile est très suspect | Un nodule dur et fixé est suspect")))
C(Carte("goit-v-bilan", "241-06", "biologie", "Bilan d’un goitre", "single", 6,
    "Goitre, TSH élevée. Examen biologique suivant ?",
    ["Anticorps anti-TPO"],
    ["Auto-immunité", "Hypothyroïdie", "Hashimoto"],
    "Selon la TSH",
    "Bilan d’un goitre : TSH en première intention, échographie cervicale (volume, nodules, EU-TIRADS). Si TSH basse : T4 libre, anticorps anti-récepteur de la TSH, scintigraphie si besoin. Si TSH élevée : anticorps anti-TPO (Hashimoto). Scanner cervicothoracique sans iode si goitre plongeant ou compressif.",
    COL, saisie=unique("+Anticorps anti-TPO", "Calcitonine", "Thyroglobuline", "Anti-récepteur de la TSH")))
C(Carte("goit-v-def", "241-01", "maladies", "Définition du goitre", "truefalse", 5,
    "Définition du goitre : vrai ou faux ?",
    ["Augmentation du volume thyroïdien"],
    ["Échographie", "mL", "Inspection"],
    "Volume",
    "Le goitre est une augmentation du volume de la thyroïde : à l’échographie, volume > 18 mL chez la femme et > 20 mL chez l’homme (adulte) ; cliniquement, lobes plus gros que la dernière phalange du pouce du patient. Il ne préjuge ni de la fonction (eu-, hypo- ou hyperthyroïdie) ni de la cause.",
    COL, saisie=vrai_faux("V Un goitre peut s’accompagner d’une euthyroïdie | Un goitre impose une dysthyroïdie",
                          "V L’échographie mesure le volume | L’échographie ne mesure pas le volume",
                          "F Le seuil est de 50 mL chez la femme | Le seuil est de 18 mL chez la femme")))
C(Carte("nod-v-def", "241-07", "maladies", "Définition du nodule thyroïdien", "single", 6,
    "Proportion approximative de cancers parmi les nodules thyroïdiens ?",
    ["Environ 5 %"],
    ["Fréquence", "Bénin", "Échographie"],
    "Rare",
    "Un nodule thyroïdien est une hypertrophie localisée de la thyroïde, palpable ou visible à l’échographie. Très fréquent (jusqu’à 50 % des sujets de plus de 50 ans à l’échographie), il est bénin dans environ 95 % des cas ; le cancer (papillaire surtout) concerne environ 5 % des nodules.",
    SFE, saisie=unique("+Environ 5 %", "Environ 50 %", "Environ 25 %", "Moins de 0,01 %")))
C(Carte("goit-w-etiol-hashi", "241-04", "maladies", "Étiologies des goitres", "single", 6,
    "Goitre ferme et irrégulier, TSH élevée, anti-TPO élevés : diagnostic ?",
    ["Thyroïdite de Hashimoto"],
    ["Auto-immunité", "Hypothyroïdie", "Anticorps"],
    "Lymphocytes",
    "Trois grandes causes de goitre : goitre simple ou multinodulaire, maladie de Basedow (TSH basse, anti-récepteur de la TSH) et thyroïdite de Hashimoto (TSH élevée, anti-TPO).",
    COL, saisie=unique("+Thyroïdite de Hashimoto", "Maladie de Basedow", "Thyroïdite de De Quervain", "Goitre multinodulaire toxique de la femme âgée")))
C(Carte("goit-w-compl-iode", "241-05", "complications", "Complications du goitre", "single", 6,
    "Goitre multinodulaire, injection de produit iodé, palpitations et TSH effondrée ?",
    ["Hyperthyroïdie induite par l’iode"],
    ["Nodules autonomes", "Scanner", "Surcharge"],
    "Effet Jod-Basedow",
    "Complications du goitre multinodulaire : compression (dyspnée, dysphagie, dysphonie), hyperthyroïdie (souvent après surcharge iodée), rarement cancer.",
    COL, saisie=unique("+Hyperthyroïdie induite par l’iode", "Hypothyroïdie induite par l’iode", "Cancer anaplasique", "Hémorragie intranodulaire avec hypothyroïdie")))
C(Carte("nod-w-prob-tsh", "241-08", "biologie", "Nodule thyroïdien", "single", 6,
    "Nodule thyroïdien découvert : premier dosage ?",
    ["TSH"],
    ["Fonction", "Hormone", "Hypophyse"],
    "Fonctionnement",
    "Deux questions devant un nodule : est-il hyperfonctionnel (TSH ; scintigraphie si TSH basse) et est-il malin (échographie EU-TIRADS, cytoponction selon taille et score) ?",
    SFE, saisie=unique("+TSH", "Calcitonine", "Thyroglobuline", "Anticorps antirécepteur de la TSH")))
C(Carte("nod-w-clin-dysph", "241-09", "signes", "Nodule suspect", "single", 6,
    "Nodule thyroïdien avec dysphonie récente : signe de ?",
    ["Malignité"],
    ["Récurrent", "Paralysie", "Invasion"],
    "Atteinte nerveuse",
    "Signes cliniques suspects : antécédent d’irradiation cervicale, croissance rapide, nodule dur et fixé, adénopathie, dysphonie (paralysie récurrentielle), âge extrême, sexe masculin.",
    SFE, saisie=unique("+Malignité", "Hyperthyroïdie", "Hypothyroïdie", "Kyste colloïde bénin sans gravité")))
C(Carte("goit-w-bilan-eco", "241-06", "imagerie", "Bilan d’un goitre", "single", 6,
    "Goitre : examen d’imagerie de première intention ?",
    ["Échographie cervicale"],
    ["Volume", "Nodules", "Non irradiant"],
    "Morphologie",
    "Devant un goitre : TSH et échographie cervicale (volume, nodules, adénopathies). Anticorps selon la TSH ; scintigraphie si TSH basse ; scanner sans injection d’iode si goitre plongeant.",
    COL, saisie=unique("+Échographie cervicale", "Scintigraphie", "IRM cervicale", "TEP au FDG du corps entier")))
C(Carte("goit-w-def-vol", "241-01", "seuils", "Définition du goitre", "single", 6,
    "Volume thyroïdien échographique définissant un goitre chez la femme adulte ?",
    ["Plus de 18 mL"],
    ["Échographie", "Lobes", "Sexe"],
    "Seuil féminin",
    "Le goitre est une augmentation du volume thyroïdien : > 18 mL chez la femme, > 20 mL chez l’homme à l’échographie (cliniquement, lobes plus grands que la dernière phalange du pouce).",
    COL, saisie=unique("+Plus de 18 mL", "Plus de 5 mL", "Plus de 50 mL", "Plus de 100 mL")))
C(Carte("nod-w-def-freq", "241-07", "sante-publique", "Nodule thyroïdien", "single", 6,
    "Fréquence des nodules thyroïdiens à l’échographie chez l’adulte ?",
    ["Environ la moitié"],
    ["Âge", "Femme", "Incidentalome"],
    "Très fréquent",
    "Le nodule thyroïdien est une hypertrophie localisée de la glande ; il est retrouvé à l’échographie chez près de la moitié des adultes après 50 ans, plus souvent chez la femme ; environ 5 % sont malins.",
    SFE, saisie=unique("+Environ la moitié", "Moins de 1 %", "Environ 5 %", "Plus de 95 % des adultes")))
C(Carte("goit-w-img-plongeant", "241-02", "imagerie", "Imagerie du goitre", "single", 6,
    "Goitre plongeant avec dyspnée : imagerie pour évaluer l’extension ?",
    ["Scanner cervico-thoracique"],
    ["Trachée", "Médiastin", "Sans iode"],
    "Compression",
    "Un goitre plongeant est évalué par scanner cervico-thoracique, de préférence sans injection d’iode (risque d’hyperthyroïdie), pour mesurer l’extension médiastinale et la compression trachéale.",
    COL, saisie=unique("+Scanner cervico-thoracique", "Scintigraphie", "Échographie Doppler", "Radiographie du cou de profil")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("nod-z-ex1", "241-10", "biologie", "Dosages inutiles", "truefalse", 5,
    "Bilan d’un nodule thyroïdien : vrai ou faux ?",
    ["Vrai"],
    ["Anticorps", "Médullaire", "Kyste"],
    "Bilan",
    "Première intention : TSH et échographie (EU-TIRADS, adénopathies d’allure métastatique). Les dosages d’anticorps n’ont pas de place dans le diagnostic du nodule ; la calcitonine se discute selon le contexte ; les nodules kystiques purs sont bénins.",
    SFE, saisie=vrai_faux("V Les anticorps antithyroïdiens n’aident pas au diagnostic du nodule | Les anticorps antithyroïdiens tranchent bénin ou malin",
                          "V La calcitonine se discute selon le contexte | La calcitonine remplace l’échographie",
                          "V Un nodule kystique pur est bénin | Un nodule kystique pur impose une thyroïdectomie")))
C(Carte("nod-z-ex2", "241-10", "imagerie", "Échographie", "multi", 5,
    "Échographie d’un nodule thyroïdien : éléments à décrire ?",
    ["Score EU-TIRADS", "Taille", "Adénopathies cervicales"],
    ["Risque", "Diamètre", "Ganglions"],
    "Échographie",
    "L’échographie cervicale décrit chaque nodule (taille, score EU-TIRADS 1 à 5) et recherche des adénopathies d’allure métastatique, qui pèsent dans l’indication de cytoponction.",
    TIRADS, saisie=multiple("+Score EU-TIRADS", "+Taille du nodule", "+Adénopathies cervicales", "Fraction d’éjection", "Épaisseur endométriale")))
C(Carte("nod-z-pb1", "241-08", "maladies", "Problématiques du nodule", "match", 5,
    "Associez la question posée par un nodule thyroïdien à son outil.",
    ["Fonction : TSH", "Malignité : échographie puis cytoponction", "Compression : clinique"],
    ["Hormone", "Cancer", "Gros nodule"],
    "Démarche",
    "Deux problématiques : le nodule est-il hyperfonctionnel (TSH, scintigraphie si TSH basse) ? Est-il malin (échographie EU-TIRADS, cytoponction classée selon Bethesda ; environ 5 % de cancers) ? La compression est une troisième question pour les gros nodules, évaluée par la clinique.",
    BETH, saisie=appariement(("Le nodule est-il hyperfonctionnel ?", "Dosage de la TSH"), ("Le nodule est-il malin ?", "Échographie puis cytoponction"), ("Le nodule est-il compressif ?", "Examen clinique"))))
C(Carte("nod-z-pb2", "241-08", "seuils", "Proportion de cancers", "single", 5,
    "Nodule thyroïdien : quelle probabilité de cancer ?",
    ["5 %"],
    ["Rare", "Fréquence", "Bénin"],
    "Épidémiologie",
    "Les nodules thyroïdiens sont très fréquents et majoritairement bénins : environ 5 % sont des cancers.",
    COL, saisie=unique("+5 %", "50 %", "30 %", "80 %")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("goit-u-et1", "241-04", "etiologies", "Causes de goitre", "multi", 5,
    "Goitre : trois grandes causes ?",
    ["Goitre simple", "Maladie de Basedow", "Thyroïdite de Hashimoto"],
    ["Iode", "Auto-immunité", "Hyperthyroïdie"],
    "Étiologies",
    "Trois grandes causes de goitre : goitre simple (carence iodée relative, évoluant vers le goitre multinodulaire), maladie de Basedow (goitre diffus homogène soufflant), thyroïdite de Hashimoto (goitre ferme, hétérogène, hypothyroïdie).",
    COL, saisie=multiple("+Goitre simple", "+Maladie de Basedow", "+Thyroïdite de Hashimoto", "Cancer anaplasique", "Thyroïdite de De Quervain")))
C(Carte("goit-u-et2", "241-04", "signes", "Goitre de Basedow", "single", 5,
    "Goitre diffus, homogène, avec souffle à l’auscultation : cause ?",
    ["Maladie de Basedow"],
    ["Vascularisation", "Thyrotoxicose", "Orbite"],
    "Souffle",
    "Le goitre de la maladie de Basedow est diffus, homogène, vasculaire (soufflant) ; celui de Hashimoto est ferme et hétérogène ; le goitre simple évolue vers le goitre multinodulaire.",
    COL, saisie=unique("+Maladie de Basedow", "Thyroïdite de Hashimoto", "Goitre multinodulaire", "Cancer papillaire")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("nod-s-cli1", "241-09", "signes", "Antécédents familiaux", "single", 5,
    "Nodule thyroïdien : antécédent à rechercher à l’interrogatoire ?",
    ["Cancer médullaire familial"],
    ["NEM2", "Médullaire", "Famille"],
    "Interrogatoire",
    "Arguments cliniques de suspicion d’un nodule : irradiation cervicale dans l’enfance, antécédents familiaux de cancer thyroïdien (médullaire, NEM2), sexe masculin, âges extrêmes, augmentation rapide de volume, nodule dur, adénopathie, dysphonie ou dysphagie.",
    SFE, saisie=unique("+Cancer médullaire familial", "Hypothyroïdie familiale", "Diabète familial", "Asthme allergique chez un parent du premier degré")))
C(Carte("nod-s-cli2", "241-09", "signes", "Examen du nodule", "single", 5,
    "Nodule thyroïdien : caractère à la palpation suspect de malignité ?",
    ["Dur, fixé, avec adénopathie"],
    ["Consistance", "Mobilité", "Cou"],
    "Examen",
    "Un nodule dur, irrégulier, fixé, associé à une adénopathie cervicale, est suspect ; un nodule mou, mobile à la déglutition, est rassurant mais ne dispense pas de l’échographie.",
    SFE, saisie=unique("+Dur, fixé, avec adénopathie", "Mou et mobile", "Douloureux après une virose ORL récente", "Fluctuant")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("goit-j-bil1", "241-06", "imagerie", "Goitre plongeant", "single", 5,
    "Goitre plongeant : imagerie à demander ?",
    ["Scanner cervicothoracique sans iode"],
    ["Médiastin", "Trachée"],
    "Examen",
    "Goitre : TSH en première intention (T4 libre si anormale, anticorps selon le contexte) et échographie cervicale. Goitre plongeant ou compressif : scanner cervicothoracique sans injection d’iode (risque de thyrotoxicose).",
    SFE, saisie=unique("+Scanner cervicothoracique sans iode", "Scintigraphie thyroïdienne au technétium", "Radiographie du cou de profil", "IRM cérébrale avec injection de gadolinium")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("nod-e-palp1", "241-07", "seuils", "Nodule palpable : fréquence", "single", 4,
    "Nodule thyroïdien palpable : fréquence chez l’adulte ?",
    ["Environ 5 %"],
    ["Examen clinique", "Cou", "Femme"],
    "Fréquence",
    "Nodule thyroïdien palpable chez environ 5 % des adultes ; échographique chez près de la moitié après 50 ans, plus de la moitié après 60 ans ; cancer dans environ 5 % des nodules.",
    SFE, saisie=unique("+Environ 5 %", "Environ 50 %", "Moins de 0,1 %", "Environ 90 %")))

# --- couverture 2026-12 (vague 15) ---

# --- couverture 2026-12 (vague 16) ---
C(Carte("nod-r-img1", "241-02", "imagerie", "Goitre et nodules : imagerie", "match", 5,
    "Associer situation et examen d’imagerie",
    ["Associer"],
    ["TIRADS", "Médiastin"],
    "Imagerie",
    "Échographie de première intention (score EU-TIRADS) ; scintigraphie si TSH basse, pour rechercher un nodule hyperfonctionnel (qui est quasi toujours bénin) ; scanner cervico-thoracique de préférence sans injection d’iode pour mesurer l’extension médiastinale d’un goitre plongeant ; IRM et TEP sans place en routine.",
    SFE, saisie=appariement(("TSH basse", "Scintigraphie"), ("Goitre plongeant", "Scanner sans iode"), ("Nodule palpable", "Échographie"))))
C(Carte("nod-r-bet1", "241-11", "biologie", "Cytologie thyroïdienne", "match", 5,
    "Associer catégorie de Bethesda et signification",
    ["Associer"],
    ["Ponction", "Catégories"],
    "Bethesda",
    "Bethesda en 6 catégories : I non diagnostique, II bénin, III atypies de signification indéterminée, IV néoplasme folliculaire, V suspect de malignité, VI malin. Pas de cytoponction pour EU-TIRADS 2 ni pour un nodule hyperfonctionnel ; seuils de taille selon le score, voire moins si adénopathie suspecte (ponctionnée avec dosage de thyroglobuline dans le liquide).",
    BETH, saisie=appariement(("Bethesda II", "Bénin"), ("Bethesda IV", "Néoplasme folliculaire"), ("Bethesda VI", "Malin"), ("Bethesda I", "Non diagnostique"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("nod-t-goi1", "241-01", "maladies", "Goitre", "truefalse", 3,
    "Goitre : formes, fonction et seuils de volume ?",
    ["Évaluer"],
    ["Volume", "Échographie"],
    "Définition",
    "Goitre : augmentation du volume de la thyroïde (> 18 mL chez la femme, > 20 mL chez l’homme à l’échographie ; seuils plus bas chez l’enfant selon l’âge). Il peut être diffus ou nodulaire. Il ne préjuge ni de la fonction thyroïdienne ni de la bénignité.",
    SFE, saisie=vrai_faux("V Peut être nodulaire | Diffus par définition", "V Ne préjuge pas de la fonction | Synonyme d’hyperthyroïdie", "V Seuil plus bas chez l’enfant | Même seuil que l’adulte")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("nod-i-fdr1", "241-03", "etiologies", "Thyroïde : facteurs favorisants", "match", 4,
    "Facteur et pathologie thyroïdienne : appariez.",
    ["Appariement"],
    ["Thyroïde", "Exposition"],
    "Facteurs",
    "Goitre et nodules : carence iodée, goitrogènes, sexe féminin, hérédité, tabac. Cancer : irradiation cervicale dans l’enfance, accidents nucléaires ; cancer médullaire : néoplasie endocrinienne multiple de type 2 (RET) ; cancer papillaire cribriforme : polypose adénomateuse familiale.",
    SFE, saisie=appariement(("Carence iodée", "Goitre"), ("Irradiation dans l’enfance", "Cancer papillaire"), ("NEM 2", "Cancer médullaire"), ("Polypose adénomateuse familiale", "Variant cribriforme"))))
C(Carte("nod-i-fdr2", "241-03", "etiologies", "Cancer thyroïdien : facteurs", "multiple", 4,
    "Cancer thyroïdien : facteurs de risque ?",
    ["Irradiation cervicale dans l’enfance", "Accident nucléaire", "NEM de type 2", "Antécédent familial"],
    ["RET", "Iode"],
    "Cancer",
    "Facteurs de risque de cancer thyroïdien : irradiation cervicale dans l’enfance, accidents nucléaires (Tchernobyl), antécédents familiaux, néoplasie endocrinienne multiple de type 2 (cancer médullaire), polypose adénomateuse familiale.",
    SFE, saisie=multiple("+Irradiation cervicale dans l’enfance", "+Accident nucléaire", "+NEM de type 2", "+Antécédent familial", "Hyperthyroïdie traitée par antithyroïdiens", "Consommation de soja")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("nod-l-his1", "241-12", "maladies", "Types histologiques des cancers thyroïdiens", "match", 3,
    "Cancer thyroïdien et caractéristique : appariez.",
    ["Appariement"],
    ["Thyroïde", "Histologie"],
    "Types",
    "Cancers différenciés d’origine folliculaire : papillaire (80 à 85 %), vésiculaire ; excellent pronostic. Médullaire (cellules C) : calcitonine, diarrhée motrice, forme héréditaire par mutation de RET dans 25 % des cas (NEM2). Anaplasique : sujet âgé, pronostic très sombre.",
    SFE, saisie=appariement(("Papillaire", "80 à 85 %"), ("Médullaire", "Mutation de RET"), ("Anaplasique", "Pronostic très sombre"))))
C(Carte("nod-l-his2", "241-12", "signes", "Cancer médullaire", "multiple", 4,
    "Cancer médullaire de la thyroïde : caractéristiques ?",
    ["Calcitonine élevée", "Diarrhée motrice", "Forme héréditaire possible"],
    ["Cellules C", "Thyroïde"],
    "Caractéristiques",
    "Le cancer médullaire naît des cellules C : calcitonine et ACE élevés, diarrhée motrice, flushs ; forme héréditaire par mutation de RET dans 25 % des cas (NEM2), d’où l’enquête génétique familiale.",
    SFE, saisie=multiple("+Calcitonine élevée", "+Diarrhée motrice", "+Forme héréditaire possible", "Fixation de l’iode radioactif", "Thyroglobuline comme marqueur")))
C(Carte("nod-l-gnt1", "241-13", "prises-en-charge", "Goitre et nodules bénins", "truefalse", 3,
    "Goitre et nodules bénins : vrai ou faux ?",
    ["Évaluer"],
    ["Thyroïde", "Nodule"],
    "Prise en charge",
    "La scintigraphie est réservée aux TSH basses (nodule toxique). Nodule bénin symptomatique : lobo-isthmectomie ou techniques de thermoablation ; goitre compressif ou plongeant : thyroïdectomie. Le traitement freinateur par lévothyroxine est abandonné (efficacité faible, risques de fibrillation atriale et d’ostéoporose).",
    SFE, saisie=vrai_faux("V Scintigraphie si TSH basse | Scintigraphie si TSH normale", "V Freinateur abandonné | Freinateur de première intention", "V Thermoablation possible | Thermoablation contre-indiquée")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 29) ---
C(Carte("nod-w2-def1", "241-07", "seuils", "Nodule thyroïdien : épidémiologie", "truefalse", 2,
    "Nodule thyroïdien, fréquence et risque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "Échographie"],
    "Fréquence",
    "Nodule thyroïdien : hypertrophie localisée de la thyroïde, palpable ou visible à l’échographie. Très fréquent : il est retrouvé à l’échographie chez près de la moitié des adultes après 50 ans, souvent par découverte à l’imagerie fortuite. Il est bénin dans environ 95 % des cas.",
    SFE, saisie=vrai_faux("V Bénin dans environ 95 % | Malin dans environ 50 %", "V Présent chez la moitié après 50 ans | Présent chez 1 % après 50 ans", "V Souvent de découverte fortuite | Souvent révélé par une dysphonie")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("nod-a3-goi1", "241-06", "imagerie", "Goitre : évaluation de la compression", "multiple", 2,
    "Goitre volumineux : évaluation de la compression ?",
    ["Scanner cervicothoracique sans iode", "Explorations fonctionnelles respiratoires", "Examen laryngé"],
    ["Thyroïde", "Cou"],
    "Compression",
    "Première intention : TSH, complétée par la T4 libre si anormale, anticorps selon le contexte, échographie cervicale et scintigraphie si nodules. Évaluation de la compression si goitre volumineux : scanner cervicothoracique sans iode, explorations fonctionnelles respiratoires, examen laryngé.",
    SFE, saisie=multiple("+Scanner cervicothoracique sans iode", "+Explorations fonctionnelles respiratoires", "+Examen laryngé", "Scintigraphie au MIBG", "IRM cérébrale")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("nod-b3-age1", "241-09", "signes", "Nodule thyroïdien : âge", "multiple", 2,
    "Nodule thyroïdien : éléments de l’interrogatoire augmentant le risque de malignité ?",
    ["Âge inférieur à 20 ans", "Irradiation cervicale dans l’enfance", "Sexe masculin"],
    ["Thyroïde", "Nodule"],
    "Interrogatoire",
    "Nodule thyroïdien suspect : âge inférieur à 20 ans ou supérieur à 60 ans, sexe masculin, irradiation cervicale dans l’enfance, antécédents familiaux (cancer médullaire, NEM 2), augmentation rapide de volume, dysphonie par paralysie récurrentielle, nodule dur, adénopathies ; diarrhée motrice (cancer médullaire). Un nodule mou est rassurant mais ne dispense pas de l’échographie.",
    SFE, saisie=multiple("+Âge inférieur à 20 ans", "+Irradiation cervicale dans l’enfance", "+Sexe masculin", "Contraception orale", "Antécédent de goitre familial bénin")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("nod-e3-beth1", "241-11", "biologie", "Bethesda : catégorie I", "unique", 2,
    "Cytologie thyroïdienne Bethesda I : conduite ?",
    ["Répéter le prélèvement"],
    ["Thyroïde", "Cytologie"],
    "Conduite",
    "Cytoponction échoguidée des nodules selon EU-TIRADS et taille ; classification de Bethesda : I non diagnostique (nouvelle cytoponction), II bénin (surveillance), III atypies de signification indéterminée (nouvelle cytoponction ou biologie moléculaire), IV néoplasme folliculaire (chirurgie diagnostique), V suspect, VI malin (chirurgie).",
    BETH, saisie=unique("+Répéter le prélèvement", "Thyroïdectomie totale", "Iode radioactif", "Arrêt du suivi")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("nod-g3-cyt1", "241-06", "imagerie", "Nodule thyroïdien : cytoponction", "unique", 2,
    "Nodule thyroïdien : classification orientant la cytoponction ?",
    ["EU-TIRADS"],
    ["Thyroïde", "Nodule"],
    "Classification",
    "Nodule thyroïdien : TSH en premier (basse : scintigraphie, nodule chaud), échographie avec score EU-TIRADS (1 à 5) qui guide la cytoponction selon la taille ; cytologie classée selon Bethesda (I à VI) ; calcitonine selon le contexte (cancer médullaire).",
    TIRADS, saisie=unique("+EU-TIRADS", "Bethesda", "Child-Pugh", "Gleason")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("nod-k3-def1", "241-07", "seuils", "Nodule thyroïdien : définition", "truefalse", 1,
    "Nodule de la thyroïde, fréquence et malignité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "Cou"],
    "Nodule",
    "Nodule thyroïdien : hypertrophie localisée de la thyroïde, palpable ou visible à l’échographie (incidentalome) ; très fréquent : jusqu’à 50 % des sujets de plus de 50 ans à l’échographie ; environ 5 % sont malins (carcinome papillaire surtout).",
    SFE, saisie=vrai_faux("V Jusqu’à 50 % après 50 ans à l’échographie | Moins de 1 % après 50 ans à l’échographie", "V Carcinome papillaire le plus fréquent | Carcinome anaplasique le plus fréquent", "F Majorité de nodules malins | Environ 5 % de nodules malins")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("nod-l3-goi1", "241-06", "biologie", "Goitre : examens", "multiple", 2,
    "Goitre : examens de première intention ?",
    ["TSH en premier", "Échographie avec EU-TIRADS", "EFR si goitre volumineux compressif"],
    ["Thyroïde", "Cou"],
    "Goitre",
    "Goitre : TSH en premier (complétée par la T4 libre si anormale), échographie avec score EU-TIRADS qui guide la cytoponction selon la taille, cytologie classée selon Bethesda, scintigraphie si TSH basse et nodules ; évaluation de la compression si goitre volumineux : explorations fonctionnelles respiratoires, scanner cervico-thoracique ; calcitonine discutée ; la thyroglobuline n’a pas de place diagnostique.",
    SFE, saisie=multiple("+TSH en premier", "+Échographie avec EU-TIRADS", "+EFR si goitre volumineux compressif", "Dosage de la thyroglobuline", "Scintigraphie systématique")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("nod-o3-goi1", "241-06", "imagerie", "Goitre : examens de première intention", "multiple", 2,
    "Goitre : bilan de première intention ?",
    ["TSH", "Échographie thyroïdienne", "Cytoponction guidée par EU-TIRADS"],
    ["Thyroïde", "Goitre"],
    "Première intention",
    "Première intention devant un goitre : TSH, complétée par la T4 libre si anormale ; échographie thyroïdienne avec score EU-TIRADS qui guide la cytoponction selon la taille (cytologie classée selon Bethesda) ; scintigraphie si TSH basse et nodules ; évaluation de la compression si goitre volumineux (scanner cervicothoracique, explorations fonctionnelles respiratoires) ; la thyroglobuline n’a pas de place diagnostique.",
    SFE, saisie=multiple("+TSH", "+Échographie thyroïdienne", "+Cytoponction guidée par EU-TIRADS", "Thyroglobuline", "Calcitonine en routine")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("nod-q3-tg1", "241-06", "biologie", "Goitre : thyroglobuline", "unique", 2,
    "Goitre : place du dosage de la thyroglobuline au diagnostic ?",
    ["Aucune"],
    ["Thyroïde", "Cou"],
    "Thyroglobuline",
    "Goitre : TSH en première intention, complétée par la T4 libre si anormale ; échographie thyroïdienne qui mesure le volume et caractérise les nodules (TI-RADS) et guide la cytoponction selon la taille ; cytologie classée selon Bethesda ; la thyroglobuline n’a pas de place diagnostique.",
    SFE, saisie=unique("+Aucune", "Systématique", "Si nodule > 1 cm", "Si TSH basse")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("nod-r3-tsh1", "241-06", "biologie", "Nodule thyroïdien : premier dosage", "unique", 2,
    "Nodule thyroïdien : premier dosage biologique ?",
    ["TSH"],
    ["Thyroïde", "Nodule"],
    "Fonction thyroïdienne",
    "Examens de première intention devant un nodule ou un goitre : TSH, complétée par la T4 libre si anormale ; échographie thyroïdienne avec score TIRADS qui guide la cytoponction selon la taille ; cytologie classée selon Bethesda ; scintigraphie si TSH basse ; la thyroglobuline n’a pas de place diagnostique.",
    SFE, saisie=unique("+TSH", "Thyroglobuline", "Calcitonine seule", "T3 libre")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("nod-s3-ioc1", "241-04", "etiologies", "Goitre simple : cause", "unique", 2,
    "Goitre simple : facteur favorisant principal ?",
    ["Carence iodée relative"],
    ["Thyroïde", "Volume"],
    "Facteur",
    "Trois grandes causes de goitre : goitre simple ou multinodulaire (carence iodée relative, facteurs familiaux), maladie de Basedow (goitre diffus homogène soufflant), thyroïdite d’Hashimoto (goitre ferme, hétérogène, anti-TPO élevés) ; échographie et TSH en première intention.",
    SFE, saisie=unique("+Carence iodée relative", "Excès d’apport iodé chronique", "Tabagisme actif", "Contraception orale")))
C(Carte("nod-s3-hem1", "241-05", "complications", "Goitre : douleur brutale", "unique", 2,
    "Goitre nodulaire, douleur cervicale brutale avec augmentation rapide d’un nodule : cause ?",
    ["Hémorragie intranodulaire"],
    ["Cou", "Douleur"],
    "Cause",
    "Complications évolutives d’un goitre : compression des organes de voisinage (trachée avec dyspnée, œsophage avec dysphagie, récurrent avec dysphonie, veines avec circulation collatérale), hyperthyroïdie notamment après surcharge iodée, hémorragie intranodulaire (hématocèle) avec douleur brutale.",
    SFE, saisie=unique("+Hémorragie intranodulaire", "Thyroïdite subaiguë de De Quervain", "Lymphome thyroïdien", "Maladie de Basedow")))
C(Carte("nod-s3-bet1", "241-08", "biologie", "Cytoponction thyroïdienne : classification", "unique", 2,
    "Cytoponction d’un nodule thyroïdien : classification des résultats ?",
    ["Bethesda"],
    ["Nodule", "Cytologie"],
    "Classification",
    "Deux problématiques devant un nodule thyroïdien : est-il fonctionnel (TSH, scintigraphie si TSH basse) et est-il malin (échographie classée EU-TIRADS, cytoponction classée selon Bethesda en six catégories) ; la calcitonine se discute selon le contexte.",
    BETH, saisie=unique("+Bethesda", "EU-TIRADS", "Bosniak", "BI-RADS")))
C(Carte("nod-s3-med1", "241-09", "signes", "Nodule thyroïdien et diarrhée", "unique", 2,
    "Nodule thyroïdien avec diarrhée motrice et flushs : cancer suspecté ?",
    ["Cancer médullaire"],
    ["Cou", "Diarrhée"],
    "Cancer",
    "Nodule thyroïdien suspect : âge inférieur à 20 ans ou supérieur à 60 ans, sexe masculin, antécédent d’irradiation cervicale, augmentation rapide de volume, nodule dur, adénopathies, dysphonie par paralysie récurrentielle ; diarrhée motrice et flushs évoquent un cancer médullaire (calcitonine).",
    SFE, saisie=unique("+Cancer médullaire", "Cancer papillaire", "Cancer vésiculaire", "Lymphome thyroïdien")))
C(Carte("nod-s3-tdm1", "241-02", "imagerie", "Goitre plongeant : scanner", "unique", 2,
    "Goitre plongeant : modalité du scanner cervicothoracique ?",
    ["De préférence sans injection d’iode"],
    ["Cou", "Médiastin"],
    "Modalité",
    "Imagerie devant un goitre ou des nodules : échographie avec score EU-TIRADS en première intention ; scintigraphie si TSH basse pour rechercher un nodule hyperfonctionnel ; scanner cervicothoracique pour mesurer l’extension médiastinale d’un goitre plongeant, de préférence sans injection d’iode.",
    SFE, saisie=unique("+De préférence sans injection d’iode", "Toujours avec injection d’iode", "Inutile, l’échographie suffit au bilan", "Contre-indiqué en cas de goitre")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("nod-ov1-calc", "241-12", "biologie", "Cancer médullaire : marqueur", "unique", 3,
    "Cancer médullaire de la thyroïde : marqueur tumoral sérique ?",
    ["Calcitonine"],
    ["Cellules C", "RET"],
    "Marqueur",
    "Cancer médullaire de la thyroïde (cellules C parafolliculaires, environ 5 % des cancers thyroïdiens) : marqueur calcitonine (et ACE) ; forme familiale dans 25 % des cas par mutation germinale de RET (néoplasie endocrinienne multiple de type 2) ; la thyroglobuline est le marqueur des cancers différenciés d’origine vésiculaire, interprétable après thyroïdectomie totale.",
    SFE, saisie=unique("+Calcitonine", "Thyroglobuline", "Anticorps anti-TPO", "TSH")))
C(Carte("nod-ov1-tg", "241-12", "biologie", "Cancer papillaire : surveillance", "unique", 3,
    "Cancer papillaire après thyroïdectomie totale : marqueur sérique de surveillance ?",
    ["Thyroglobuline"],
    ["Cancer différencié", "Iode 131"],
    "Suivi",
    "Cancer différencié de la thyroïde (papillaire, vésiculaire) : après thyroïdectomie totale (et éventuelle irathérapie), surveillance par la thyroglobuline sérique, dosée avec les anticorps anti-thyroglobuline qui peuvent la fausser, et par l’échographie cervicale ; une valeur indétectable est rassurante ; la calcitonine est le marqueur du cancer médullaire.",
    SFE, saisie=unique("+Thyroglobuline", "Calcitonine", "ACE", "Anti-TPO")))

# --- questions nouvelles v69 ---
C(Carte("v69-241-01", "241-05", "signes", "Bras levés", "unique", 6,
    "Goitre plongeant, visage qui rougit bras levés : quelle structure est comprimée ?",
    ["Veine cave supérieure"],
    ["Manœuvre de Pemberton", "Veines du cou saillantes"],
    "Retour veineux gêné",
    "Lever les bras engage le goitre dans l’orifice thoracique : rougeur, gêne et turgescence jugulaire traduisent une compression veineuse (signe de Pemberton).",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Veine cave supérieure", "Trachée", "Œsophage", "Nerf récurrent")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-241-01", "241-01", "signes", "Goitre", "unique", 5,
    "Goitre : à partir de quelle taille d’un lobe à la palpation ?",
    ["Phalange du pouce du patient"],
    ["Critère clinique OMS", "Lobe latéral"],
    "Seuil",
    "Lobe plus grand que la dernière phalange du pouce du sujet.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Phalange du pouce du patient", "Main fermée du médecin", "Poing", "Ongle de l’examinateur")))
C(Carte("v70-241-02", "241-01", "signes", "Goitre", "unique", 5,
    "Masse cervicale thyroïdienne : quel mouvement la fait monter ?",
    ["Déglutition"],
    ["Verre d’eau", "Ascension"],
    "Sémiologie",
    "Une masse thyroïdienne monte à la déglutition, contrairement à un ganglion.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Déglutition", "Flexion du cou", "Toux", "Rotation")))
C(Carte("v70-241-03", "241-02", "imagerie", "Thyroïde", "unique", 5,
    "Nodule de 8 mm, EU-TIRADS 5 : conduite habituelle ?",
    ["Surveillance échographique"],
    ["Cytoponction si > 10 mm", "Pas d’adénopathie"],
    "Imagerie",
    "EU-TIRADS 5 : ponction > 10 mm ; en dessous, surveillance active possible.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Surveillance échographique", "Chirurgie immédiate", "Iode 131", "Thyroïdectomie totale")))
C(Carte("v70-241-04", "241-02", "imagerie", "Thyroïde", "unique", 5,
    "Nodule EU-TIRADS 3 : taille à partir de laquelle ponctionner ?",
    ["> 20 mm"],
    ["Faible risque", "Isoéchogène"],
    "Seuil",
    "TIRADS 3 : > 20 mm ; 4 : > 15 mm ; 5 : > 10 mm.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+> 20 mm", "> 2 mm", "> 5 mm", "> 60 mm")))
C(Carte("v70-241-05", "241-02", "imagerie", "Thyroïde", "unique", 5,
    "TSH basse et nodule : scintigraphie montrant une fixation intense. Terme ?",
    ["Nodule chaud"],
    ["Presque jamais cancéreux", "Extinction du reste"],
    "Imagerie",
    "Nodule autonome : bénin, traiter l’hyperthyroïdie ; pas de ponction.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Nodule chaud", "Nodule froid", "Goitre plongeant", "Kyste")))
C(Carte("v70-241-06", "241-04", "signes", "Goitre", "unique", 5,
    "Goitre douloureux avec fièvre après un rhume : diagnostic ?",
    ["Thyroïdite de De Quervain"],
    ["Scintigraphie blanche", "VS élevée"],
    "Sémiologie",
    "Douleur irradiant aux oreilles, inflammation, thyrotoxicose transitoire puis hypothyroïdie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Thyroïdite de De Quervain", "Thyroïdite de Hashimoto", "Cancer papillaire", "Goitre simple")))
C(Carte("v70-241-07", "241-04", "signes", "Goitre", "unique", 5,
    "Goitre du Basedow : signe à l’auscultation ?",
    ["Souffle"],
    ["Thrill", "Hypervascularisé"],
    "Sémiologie",
    "Goitre diffus, homogène, élastique, vasculaire : souffle et frémissement.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Souffle", "Silence", "Râles", "Clic")))
C(Carte("v70-241-08", "241-05", "complications", "Goitre", "unique", 5,
    "Goitre plongeant : signe du cou bras levés ?",
    ["Turgescence et rougeur du visage"],
    ["Pemberton", "Veine cave"],
    "Complication",
    "Signe de Pemberton : compression veineuse par le goitre au détroit thoracique.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Turgescence et rougeur du visage", "Pâleur et cyanose des mains", "Tremblement", "Sueurs froides")))
C(Carte("v70-241-09", "241-05", "complications", "Goitre", "unique", 5,
    "Goitre : quel symptôme traduit une compression de l’œsophage ?",
    ["Dysphagie"],
    ["Solides", "Transit"],
    "Complication",
    "Trachée : dyspnée, cornage ; œsophage : dysphagie ; nerf récurrent : dysphonie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Dysphagie", "Dysphonie", "Cornage", "Flush")))
C(Carte("v70-241-10", "241-05", "complications", "Goitre", "unique", 5,
    "Évolution naturelle d’un goitre simple au fil des ans ?",
    ["Devient multinodulaire"],
    ["Autonomisation", "Hyperthyroïdie tardive"],
    "Complication",
    "Diffus chez le jeune, il devient multinodulaire, puis parfois toxique.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Devient multinodulaire", "Disparaît", "Se calcifie en un an", "Se liquéfie")))
C(Carte("v70-241-11", "241-08", "biologie", "Nodule thyroïdien", "unique", 5,
    "Nodule thyroïdien et TSH élevée : quelle maladie évoquer ?",
    ["Hashimoto"],
    ["Anti-TPO", "Pseudo-nodules"],
    "Biologie",
    "TSH haute : anti-TPO, thyroïdite ; cytoponction selon l’échographie.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Hashimoto", "Nodule toxique", "Basedow", "Cancer médullaire")))
C(Carte("v70-241-12", "241-09", "signes", "Nodule thyroïdien", "unique", 5,
    "Antécédent de l’enfance augmentant le risque de cancer thyroïdien ?",
    ["Irradiation du cou"],
    ["Papillaire", "Lymphome traité"],
    "Sémiologie",
    "Irradiation cervicale avant 15 ans : facteur majeur.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Irradiation du cou", "Amygdalectomie", "Appendicite", "Varicelle sévère")))
C(Carte("v70-241-13", "241-10", "imagerie", "Nodule thyroïdien", "unique", 5,
    "Échographie : aspect très suspect d’un nodule ?",
    ["Plus épais que large"],
    ["Microcalcifications", "Hypoéchogène marqué"],
    "Imagerie",
    "Quatre signes forts : non ovale, irrégulier, microcalcifications, très hypoéchogène.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Plus épais que large", "Spongiforme", "Kystique pur", "Hyperéchogène homogène")))
C(Carte("v70-241-14", "241-10", "biologie", "Nodule thyroïdien", "unique", 5,
    "Bethesda VI : conclusion ?",
    ["Malin"],
    ["Chirurgie", "6 classes"],
    "Biologie",
    "I non diagnostique, II bénin, III-IV indéterminé, V suspect, VI malin.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Malin", "Bénin", "Non contributif", "Indéterminé")))
C(Carte("v70-241-15", "241-10", "biologie", "Nodule thyroïdien", "unique", 5,
    "Nodule thyroïdien, TSH normale : doser la T4 ?",
    ["Inutile"],
    ["TSH seule suffit", "HAS"],
    "Biologie",
    "Une TSH normale écarte une dysfonction : pas de T3, T4 ni thyroglobuline.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Inutile", "Obligatoire", "Chaque mois", "Avant toute échographie")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-241-16", "241-02", "scores", "Nodule thyroïdien", "unique", 6,
    "EU-TIRADS 4 : à partir de quelle taille ponctionner ?",
    ["> 15 mm"],
    ["Risque intermédiaire", "Hypoéchogène modéré"],
    "Seuil",
    "TIRADS 5 : > 10 mm ; TIRADS 3 : > 20 mm.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+> 15 mm", "> 3 mm", "> 40 mm", "> 50 mm")))
C(Carte("v70-241-17", "241-07", "etiologies", "Cancer de la thyroïde", "unique", 5,
    "Cancer thyroïdien le plus fréquent : lequel ?",
    ["Papillaire"],
    ["85 % des cas", "Excellent pronostic"],
    "Étiologie",
    "Extension ganglionnaire fréquente, survie à 10 ans > 95 %.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Papillaire", "Médullaire", "Anaplasique", "Vésiculaire")))
C(Carte("v70-241-18", "241-13", "complications", "Chirurgie thyroïdienne", "unique", 5,
    "Fourmillements péribuccaux le lendemain d’une thyroïdectomie : quel dosage ?",
    ["Calcium"],
    ["Hypoparathyroïdie", "Signe de Chvostek"],
    "Biologie",
    "Traiter par calcium et alfacalcidol.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Calcium", "Magnésium", "Potassium", "TSH")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-241-19", "241-01", "signes", "Goitre", "unique", 5,
    "Goitre : comment palper la thyroïde ?",
    ["Par derrière, en avalant"],
    ["Lobe mobile à la déglutition", "Un verre d’eau"],
    "Sémiologie",
    "On mesure aussi le tour de cou.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Par derrière, en avalant", "Couché sur le ventre", "Bras croisés debout", "Bouche fermée en soufflant")))
C(Carte("v70-241-20", "241-04", "etiologies", "Goitre", "unique", 7,
    "Goitre à la puberté chez toute une fratrie avec surdité : quel syndrome ?",
    ["Pendred"],
    ["Trouble de l’organification", "Perchlorate"],
    "Étiologie",
    "La pendrine transporte l’iode et agit dans l’oreille interne.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Pendred", "Marfan", "Alport", "Waardenburg")))
C(Carte("v70-241-21", "241-04", "etiologies", "Goitre", "unique", 7,
    "Quel médicament psychiatrique favorise un goitre ?",
    ["Lithium"],
    ["TSH annuelle", "Bloque la sécrétion hormonale"],
    "Étiologie",
    "Il peut aussi donner une hypothyroïdie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Lithium", "Valproate", "Halopéridol", "Fluoxétine")))
C(Carte("v70-241-22", "241-05", "signes", "Goitre", "unique", 6,
    "Goitre plongeant : quel bruit respiratoire traduit une trachée serrée ?",
    ["Stridor"],
    ["Inspiratoire", "Dyspnée couchée"],
    "Sémiologie",
    "Un scanner sans iode mesure la sténose.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Stridor", "Sibilants", "Crépitants", "Frottement")))
C(Carte("v70-241-23", "241-05", "imagerie", "Goitre", "unique", 7,
    "Goitre compressif : quelle courbe des débits ?",
    ["Plateau inspiratoire"],
    ["Boucle débit-volume aplatie", "Obstacle extrathoracique"],
    "Imagerie",
    "Le scanner cervicothoracique complète.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Plateau inspiratoire", "Convexe normale", "Concave expiratoire seule", "Pointe expiratoire")))
C(Carte("v70-241-24", "241-08", "sante-publique", "Nodule thyroïdien", "unique", 6,
    "Nodules à l’échographie après 60 ans : quelle fréquence chez la femme ?",
    ["≈ 1 sur 2"],
    ["Le plus souvent bénins", "Pas de dépistage"],
    "Santé publique",
    "D’où le risque de surdiagnostic.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+≈ 1 sur 2", "≈ 1 sur 30", "≈ 1 sur 1 000", "≈ 1 sur 20")))
C(Carte("v70-241-25", "241-08", "biologie", "Nodule thyroïdien", "unique", 7,
    "Nodule et antécédent familial de NEM2 : quel dosage ?",
    ["Calcitonine"],
    ["Carcinome médullaire", "Gène RET"],
    "Biologie",
    "À doser aussi avant toute chirurgie thyroïdienne.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Calcitonine", "Thyroglobuline", "Anti-TPO", "PTH seule")))
C(Carte("v70-241-26", "241-09", "signes", "Nodule thyroïdien", "unique", 6,
    "Nodule apparu en quelques heures et douloureux : que suspecter ?",
    ["Hématocèle"],
    ["Saignement dans un nodule", "Bénin"],
    "Sémiologie",
    "La douleur cède en quelques jours.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Hématocèle", "Cancer papillaire", "Métastase", "Nodule toxique")))
C(Carte("v70-241-27", "241-09", "seuils", "Nodule thyroïdien", "unique", 7,
    "Nodule thyroïdien : quels âges augmentent le risque de cancer ?",
    ["< 16 ans ou > 65 ans"],
    ["Extrêmes de la vie", "Homme"],
    "Seuil",
    "À tout âge, l’échographie guide la ponction.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+< 16 ans ou > 65 ans", "20 à 30 ans", "40 à 50 ans", "Aucun")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-241-28", "241-07", "sante-publique", "Nodule thyroïdien", "unique", 7,
    "Nodule thyroïdien de l’enfant : quel risque de cancer ?",
    ["Environ 25 %"],
    ["Plus élevé que chez l’adulte", "Irradiation ancienne"],
    "Proportion",
    "Adulte : environ 5 %.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Environ 25 %", "Environ 1 %", "Environ 5 %", "Environ 90 %")))
C(Carte("v70-241-29", "241-08", "imagerie", "Nodule thyroïdien", "unique", 8,
    "Nodule thyroïdien fixant au TEP : quel risque de malignité ?",
    ["Un tiers environ"],
    ["Découverte fortuite", "Ponction indiquée"],
    "Proportion",
    "Une fixation diffuse évoque plutôt une thyroïdite.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Un tiers environ", "Un sur mille", "Un sur cinquante", "Tous malins")))
C(Carte("v70-241-30", "241-10", "prises-en-charge", "Nodule thyroïdien", "unique", 7,
    "EU-TIRADS 5 : à partir de quelle taille ponctionner ?",
    ["Plus de 10 mm"],
    ["Plus petit : surveillance ou avis", "Adénopathie suspecte"],
    "Seuil",
    "TIRADS 4 : plus de 15 mm ; TIRADS 3 : plus de 20 mm.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Plus de 10 mm", "Plus de 30 mm", "Plus de 20 mm", "Toute taille")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-241-31", "241-01", "etiologies", "Goitre", "unique", 6,
    "Goitre : quel aliment favorise sa survenue dans les zones carencées ?",
    ["Manioc"],
    ["Thiocyanates", "Iode insuffisant"],
    "Nutrition",
    "Tabac et lithium sont aussi goitrigènes.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Manioc", "Riz", "Tomate", "Banane")))
C(Carte("v70-241-32", "241-02", "imagerie", "Goitre", "unique", 7,
    "Dyspnée d’un goitre plongeant : quelle déviation cherche-t-on à la radiographie ?",
    ["Trachéale"],
    ["Compression", "Bras levés : visage rouge"],
    "Imagerie",
    "Signe de Pemberton.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Trachéale", "Œsophagienne", "Cardiaque", "Diaphragmatique")))
C(Carte("v70-241-33", "241-10", "signes", "Nodule thyroïdien", "unique", 7,
    "Nodule thyroïdien : quel signe fonctionnel fait craindre un cancer ?",
    ["Dysphonie"],
    ["Nerf récurrent envahi", "Laryngoscopie"],
    "Sémiologie",
    "Dureté, fixité et adénopathie ont le même poids.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Dysphonie", "Toux grasse", "Sueurs", "Tremblement")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-241-34", "241-04", "etiologies", "Goitre", "unique", 7,
    "Goitre par dyshormonogenèse avec surdité : quelle transmission ?",
    ["Autosomique récessive"],
    ["Syndrome de Pendred", "Parents sains"],
    "Étiologie",
    "Gène SLC26A4.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Autosomique récessive", "Dominante", "Liée à l’X", "Mitochondriale")))
C(Carte("v70-241-35", "241-05", "signes", "Goitre", "unique", 7,
    "Goitre : quelle classification OMS décrit sa taille ?",
    ["Stades 0 à 2"],
    ["Palpation puis inspection", "Visible à distance"],
    "Évaluation",
    "Stade 2 : visible cou en position normale.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Stades 0 à 2", "Stades I à IV", "Grades A à D", "T1 à T4")))
C(Carte("v70-241-36", "241-08", "imagerie", "Nodule thyroïdien", "unique", 7,
    "EU-TIRADS : à quel score ponctionner un nodule de 12 mm ?",
    ["5"],
    ["Forte suspicion", "Dès 10 mm"],
    "Seuil",
    "Score 4 : dès 15 mm.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+5", "1", "2", "3")))
C(Carte("v70-241-37", "241-09", "signes", "Nodule thyroïdien", "unique", 7,
    "Nodule thyroïdien : que fait-il à la déglutition ?",
    ["Il monte"],
    ["Solidaire de la trachée", "Examen par derrière"],
    "Sémiologie",
    "Distingue d’un ganglion.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Il monte", "Il descend", "Il disparaît", "Il reste fixe")))
C(Carte("v70-241-38", "241-09", "etiologies", "Nodule thyroïdien", "unique", 7,
    "Diarrhée, flush et nodule : quelle cellule tumorale ?",
    ["Cellule C"],
    ["Calcitonine", "Mutation RET"],
    "Étiologie",
    "Cancer médullaire.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Cellule C", "Cellule folliculaire", "Lymphocyte", "Cellule parathyroïdienne")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-241-39", "241-03", "sante-publique", "Nodules thyroïdiens", "unique", 7,
    "Quelle prévention après un accident nucléaire pour la thyroïde ?",
    ["Iode stable en comprimés"],
    ["Idéalement 1 heure avant", "Enfants, femmes enceintes d’abord"],
    "Santé publique",
    "130 mg chez l’adulte.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Iode stable en comprimés", "Lévothyroxine", "Sélénium", "Calcitonine")))
C(Carte("v70-241-40", "241-11", "biologie", "Nodules thyroïdiens", "unique", 7,
    "Bethesda V : quelle décision ?",
    ["Chirurgie"],
    ["Suspect de malignité", "Risque ≈ 75 %"],
    "Biologie",
    "VI : malin.",
    ("Ali et al. · Système de Bethesda pour la cytologie thyroïdienne, Thyroid 2023", "https://doi.org/10.1089/thy.2023.0141"), saisie=unique("+Chirurgie", "Surveillance à 5 ans", "Iode 131 seul", "Levothyrox")))
C(Carte("v71-241-01", "241-09", "signes", "Voix qui change", "unique", 4,
    "Nodule thyroïdien et voix devenue rauque : que craindre ?",
    ["Malignité"],
    ["Nerf récurrent envahi", "Nodule dur"],
    "Crainte",
    "Une laryngoscopie vérifie la corde vocale.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Malignité", "Kyste simple", "Thyroïdite silencieuse", "Goitre banal")))
C(Carte("v71-241-02", "241-09", "maladies", "Calcitonine haute", "unique", 5,
    "Quel cancer de la thyroïde produit la calcitonine ?",
    ["Cancer médullaire"],
    ["Gène RET", "NEM 2"],
    "Type",
    "On cherche un phéochromocytome avant d’opérer.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Cancer médullaire", "Cancer papillaire", "Cancer vésiculaire", "Cancer anaplasique")))
C(Carte("v71-241-03", "241-09", "signes", "Avale et regarde", "unique", 2,
    "Boule du cou : que fait-elle à la déglutition si elle est thyroïdienne ?",
    ["Il monte"],
    ["Verre d’eau pendant l’examen", "Trachée solidaire"],
    "Mouvement",
    "Un ganglion du cou, lui, ne bouge pas.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Il monte", "Il disparaît", "Il durcit", "Il bat")))
C(Carte("v71-241-04", "241-04", "mecanismes", "Grossesse et thyroïde", "unique", 2,
    "Pourquoi la thyroïde grossit-elle pendant la grossesse ?",
    ["Carence iodée relative"],
    ["Besoins accrus", "Supplément de 150 µg par jour"],
    "Cause",
    "Les besoins montent, d’où un supplément quotidien.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Carence iodée relative", "Excès de TSH maternelle tumorale", "Kyste du tractus thyréoglosse", "Surdosage en lévothyroxine")))
C(Carte("v71-241-05", "241-04", "signes", "Le stéthoscope sur le cou", "unique", 1,
    "Goitre très vascularisé : qu’entend le stéthoscope ?",
    ["Souffle"],
    ["Hyperthyroïdie auto-immune", "Frémissement palpable"],
    "Bruit",
    "Il traduit un débit sanguin augmenté.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Souffle", "Frottement", "Crépitement", "Claquement")))
C(Carte("v71-241-06", "241-04", "maladies", "Aqueduc du vestibule large", "unique", 3,
    "Aqueduc du vestibule dilaté et goitre : quel syndrome ?",
    ["Pendred"],
    ["Surdité congénitale", "Gène SLC26A4"],
    "Syndrome",
    "Le transport de l’iode est défectueux.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Pendred", "Usher", "Waardenburg", "Turner")))
C(Carte("v71-241-07", "241-04", "medicaments", "Le thymorégulateur", "unique", 1,
    "Quel thymorégulateur peut donner goitre et hypothyroïdie ?",
    ["Lithium"],
    ["TSH tous les six mois", "Marge étroite"],
    "Médicament",
    "La TSH est surveillée pendant tout le traitement.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Lithium", "Valproate", "Lamotrigine", "Carbamazépine")))
C(Carte("v71-241-08", "241-04", "mecanismes", "Parents cousins germains", "unique", 3,
    "Goitre familial par défaut de synthèse hormonale : quelle transmission habituelle ?",
    ["Autosomique récessive"],
    ["Parents porteurs sains", "Consanguinité"],
    "Transmission",
    "Les deux parents sont porteurs sains.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Autosomique récessive", "Autosomique dominante", "Mitochondriale", "Liée au chromosome Y")))
C(Carte("v71-241-09", "241-04", "maladies", "Scintigraphie blanche et VS haute", "unique", 2,
    "Cou dur et sensible, VS à 80, scintigraphie blanche : quel diagnostic ?",
    ["Thyroïdite de De Quervain"],
    ["Virose récente", "AINS ou corticoïdes"],
    "Diagnostic",
    "Elle guérit en quelques semaines à mois.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Thyroïdite de De Quervain", "Maladie de Basedow", "Adénome toxique", "Cancer anaplasique")))
C(Carte("v71-241-10", "241-07", "maladies", "Des grains au microscope", "unique", 2,
    "Quel cancer thyroïdien donne des métastases ganglionnaires mais un excellent pronostic ?",
    ["Papillaire"],
    ["Calcosphérites", "Femme jeune"],
    "Type",
    "La survie à dix ans dépasse 90 %.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Papillaire", "Anaplasique du sujet âgé", "Médullaire", "Lymphome")))
C(Carte("v71-241-11", "241-10", "scores", "La case de droite", "unique", 1,
    "Cytologie Bethesda : que signifie la catégorie la plus élevée ?",
    ["Malin"],
    ["Risque proche de 97 à 99 %", "Chirurgie"],
    "Conclusion",
    "La chirurgie est alors indiquée.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Malin", "Non diagnostique", "Bénin", "Suspect sans certitude")))
C(Carte("v71-241-12", "241-10", "biologie", "Un dosage de trop", "unique", 1,
    "Nodule découvert, TSH à 1,8 : quel intérêt de doser les hormones thyroïdiennes ?",
    ["Inutile"],
    ["TSH suffisante", "Échographie ensuite"],
    "Utilité",
    "La TSH seule guide la suite.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Inutile", "Utile pour dater le nodule", "Obligatoire avant ponction", "À répéter chaque mois")))
C(Carte("v71-241-13", "241-10", "seuils", "Le nodule le plus suspect", "unique", 2,
    "Nodule très hypoéchogène, contours irréguliers : à partir de quelle taille ponctionner ?",
    ["Plus de 10 mm"],
    ["EU-TIRADS 5", "Ganglion suspect à part"],
    "Taille",
    "En dessous, on peut surveiller s’il n’y a pas de ganglion.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Plus de 10 mm", "Plus de 30 mm", "Plus de 40 mm", "Plus de 25 mm")))
C(Carte("v71-241-14", "241-10", "signes", "La voix qui change", "unique", 1,
    "Goitre et voix bitonale : quel symptôme oriente vers une tumeur maligne ?",
    ["Dysphonie"],
    ["Nerf récurrent", "Laryngoscopie"],
    "Signe",
    "Elle traduit une atteinte du nerf récurrent.",
    ("Russ et al. · EU-TIRADS, Eur Thyroid J 2017", "https://doi.org/10.1159/000478927"), saisie=unique("+Dysphonie", "Palpitations nocturnes", "Frilosité", "Tremblement")))
C(Carte("v71-241-15", "241-08", "scores", "De I à VI", "unique", 1,
    "Résultat de cytologie rendu « catégorie IV » : quelle classification ?",
    ["Bethesda"],
    ["Six catégories", "Risque de cancer croissant"],
    "Classification",
    "La catégorie I fait refaire la ponction.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Bethesda", "EU-TIRADS", "Gleason", "Breslow")))
C(Carte("v71-241-16", "241-08", "maladies", "La thyroïde s’épuise", "unique", 1,
    "Petit nodule, TSH à 12, anti-TPO très positifs : quelle maladie ?",
    ["Hashimoto"],
    ["Thyroïdite lymphocytaire", "Hypothyroïdie"],
    "Maladie",
    "Un goitre ferme et hétérogène est habituel.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Hashimoto", "Basedow", "Nodule toxique", "Cancer médullaire")))
C(Carte("v71-241-17", "241-08", "sante-publique", "Une femme sur deux", "unique", 1,
    "Quelle fréquence rassure une patiente devant un nodule de découverte fortuite ?",
    ["≈ 1 sur 2"],
    ["Bénins dans 95 % des cas", "Souvent infracentimétriques"],
    "Fréquence",
    "Cinq pour cent seulement sont des cancers.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+≈ 1 sur 2", "≈ 1 sur 50", "≈ 1 sur 100", "≈ 1 sur 500")))
C(Carte("v71-241-18", "241-08", "biologie", "Une famille à surveiller", "unique", 1,
    "Nodule du cou, père opéré d’un phéochromocytome : quel marqueur doser ?",
    ["Calcitonine"],
    ["Cancer médullaire", "Gène RET"],
    "Marqueur",
    "Un gène RET muté fait opérer préventivement.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Calcitonine", "Thyroglobuline", "Chromogranine seule", "ACE seul")))
C(Carte("v71-241-19", "241-08", "sante-publique", "Une découverte au TEP", "unique", 3,
    "Nodule qui capte le FDG, découvert par hasard : quelle probabilité de cancer ?",
    ["Un tiers environ"],
    ["Cytoponction dès 1 cm", "Fixation focale"],
    "Probabilité",
    "Une cytoponction est donc indiquée.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Un tiers environ", "Moins de 1 %", "Cent pour cent", "Un sur vingt")))
C(Carte("v71-241-20", "241-09", "signes", "Une histoire de famille", "unique", 2,
    "Quel antécédent chez un parent proche alourdit le pronostic d’un nodule cervical ?",
    ["Cancer thyroïdien familial"],
    ["Forme médullaire", "NEM 2"],
    "Antécédent",
    "Une forme médullaire familiale fait chercher une mutation de RET.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Cancer thyroïdien familial", "Goitre familial banal", "Diabète familial", "Vitiligo familial")))
C(Carte("v71-241-21", "241-09", "signes", "Les doigts qui inquiètent", "unique", 1,
    "Masse cervicale antérieure : quels caractères palpatoires inquiètent ?",
    ["Dur, fixé, avec adénopathie"],
    ["Dysphonie", "Croissance rapide"],
    "Caractères",
    "Une dysphonie ou une croissance rapide inquiètent aussi.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Dur, fixé, avec adénopathie", "Mou, mobile, indolore", "Souple, pulsatile, isolé", "Tendu, sensible, récent")))
C(Carte("v71-241-22", "241-09", "complications", "Du sang dans un kyste", "unique", 2,
    "Saignement dans un nodule kystique thyroïdien : quel nom porte-t-il ?",
    ["Hématocèle"],
    ["Douleur brutale", "Régression spontanée"],
    "Nom",
    "Elle régresse le plus souvent sans traitement.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Hématocèle", "Goitre plongeant", "Abcès thyroïdien", "Thyroïdite silencieuse")))
C(Carte("v71-241-23", "241-09", "mecanismes", "La source de la calcitonine", "unique", 2,
    "Quelle cellule de la thyroïde sécrète la calcitonine ?",
    ["Cellule C"],
    ["Crête neurale", "Cancer médullaire"],
    "Type",
    "Sa tumeur est le cancer médullaire.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Cellule C", "Cellule folliculaire", "Cellule principale", "Cellule oxyphile")))
C(Carte("v71-241-24", "241-05", "complications", "Un nodule qui double en une heure", "unique", 2,
    "Masse cervicale soudain grosse et sensible, thyroïde nodulaire connue : que s’est-il passé ?",
    ["Hémorragie intranodulaire"],
    ["Échographie : contenu liquidien", "Régression spontanée habituelle"],
    "Accident",
    "Elle régresse souvent seule en quelques semaines.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Hémorragie intranodulaire", "Abcès de la parotide", "Poussée de Basedow", "Infarctus du larynx")))
C(Carte("v71-241-25", "241-05", "signes", "La manœuvre de Pemberton", "unique", 2,
    "Bras maintenus au-dessus de la tête une minute, goitre endothoracique : que voit-on ?",
    ["Turgescence et rougeur du visage"],
    ["Compression veineuse", "Gêne respiratoire parfois"],
    "Signe",
    "Une gêne respiratoire peut s’y ajouter.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Turgescence et rougeur du visage", "Chute des deux paupières", "Tremblement des doigts", "Pâleur de la face")))
C(Carte("v71-241-26", "241-05", "complications", "Le pain qui passe mal", "unique", 1,
    "Thyroïde très volumineuse, organe digestif comprimé : de quoi se plaint le patient ?",
    ["Dysphagie"],
    ["Aliments solides", "Transit baryté ou scanner"],
    "Plainte",
    "La dysphonie traduirait une atteinte du nerf récurrent.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Dysphagie", "Dysphonie", "Dyspnée", "Otalgie")))
C(Carte("v71-241-27", "241-05", "signes", "Un souffle qui siffle", "unique", 1,
    "Thyroïde plongeante et gêne inspiratoire haute : quel bruit entend-on à distance ?",
    ["Stridor"],
    ["Obstacle trachéal", "Calibre réduit au scanner"],
    "Bruit",
    "Le scanner mesure le calibre trachéal.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Stridor", "Ronchi", "Frottement pleural", "Souffle tubaire")))
C(Carte("v71-241-28", "241-05", "imagerie", "Une boucle écrasée", "unique", 3,
    "Goitre volumineux et dyspnée : quel aspect de la courbe débit-volume prouve l’obstacle ?",
    ["Plateau inspiratoire"],
    ["Obstruction extrathoracique", "Débit limité et constant"],
    "Aspect",
    "Un obstacle extrathoracique limite surtout l’entrée de l’air.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Plateau inspiratoire", "Concavité expiratoire", "Pic expiratoire élevé", "Courbe réduite mais de forme conservée")))
C(Carte("v71-241-29", "241-05", "scores", "Voir ou palper", "unique", 3,
    "Goitre visible cou en position normale : à quelle échelle de l’OMS se réfère-t-on ?",
    ["Stades 0 à 2"],
    ["Palpation puis vue", "Enquêtes de carence en iode"],
    "Échelle",
    "Elle sert aux enquêtes de carence en iode.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Stades 0 à 2", "Grades I à V", "Classes A à D", "Scores de 1 à 10")))
C(Carte("v71-241-30", "241-05", "etiologies", "Après le scanner", "unique", 2,
    "Goitre nodulaire, scanner injecté il y a trois semaines, TSH à 0,01 : quelle cause ?",
    ["Hyperthyroïdie induite par l’iode"],
    ["Effet Jod-Basedow", "Scintigraphie blanche"],
    "Cause",
    "C’est l’effet Jod-Basedow.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Hyperthyroïdie induite par l’iode", "Thyroïdite du post-partum", "Maladie de Basedow", "Prise cachée de lévothyroxine")))
C(Carte("v71-241-31", "241-05", "complications", "Lever les bras et rougir", "unique", 2,
    "Signe de Pemberton présent : quel vaisseau est gêné par la thyroïde rétrosternale ?",
    ["Veine cave supérieure"],
    ["Face congestive", "Thyroïde coincée à l’entrée du thorax"],
    "Vaisseau",
    "Le goitre bouche l’entrée du thorax.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Veine cave supérieure", "Artère carotide externe", "Veine cave inférieure", "Artère vertébrale")))
C(Carte("v71-241-32", "241-05", "mecanismes", "Des nodules avec les années", "unique", 1,
    "Goitre diffus d’une femme de 20 ans : à quoi ressemblera-t-il vers 60 ans sans traitement ?",
    ["Devient multinodulaire"],
    ["Autonomisation progressive", "Hyperthyroïdie tardive possible"],
    "Évolution",
    "Des nodules peuvent devenir autonomes.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Devient multinodulaire", "Disparaît après la ménopause", "Reste homogène", "Se calcifie en bloc")))
C(Carte("v71-241-33", "241-01", "signes", "Avalez, s’il vous plaît", "unique", 1,
    "Boule en avant du cou : quel mouvement prouve son attache à la thyroïde ?",
    ["Déglutition"],
    ["Ascension du larynx", "Verre d’eau utile"],
    "Mouvement",
    "La thyroïde suit alors le larynx.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Déglutition", "Rotation de la tête", "Inspiration profonde", "Toux")))
C(Carte("v71-241-34", "241-01", "signes", "Dans le dos du patient", "unique", 2,
    "Examen de la thyroïde : comment se placer et que demander au malade ?",
    ["Par derrière, en avalant"],
    ["Deux mains autour du cou", "Muscles relâchés"],
    "Technique",
    "Les deux mains entourent le cou.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Par derrière, en avalant", "De face, tête en arrière", "Couché, bouche ouverte", "De profil, en toussant")))
C(Carte("v71-241-35", "241-01", "etiologies", "Une racine qui bloque l’iode", "unique", 3,
    "Village pauvre en iode, goitres nombreux : quel tubercule mal préparé aggrave la situation ?",
    ["Manioc"],
    ["Thiocyanates", "Trempage insuffisant"],
    "Aliment",
    "Il libère des thiocyanates.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Manioc", "Pomme de terre", "Igname cuite", "Carotte")))
C(Carte("v71-241-36", "241-01", "signes", "Un repère propre au malade", "unique", 2,
    "Palper une thyroïde : quand un lobe est-il déclaré trop gros ?",
    ["Phalange du pouce du patient"],
    ["Palpation des deux lobes", "Échographie si doute"],
    "Repère",
    "On compare chaque lobe à ce repère.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 241", "https://www.sfendocrino.org"), saisie=unique("+Phalange du pouce du patient", "Taille d’un œuf", "Largeur de deux doigts du médecin", "Largeur du cou")))
C(Carte("v71-241-37", "241-11", "prises-en-charge", "Suspect de malignité", "unique", 2,
    "Cytoponction thyroïdienne suspecte de cancer papillaire : quelle suite ?",
    ["Chirurgie"],
    ["Risque de cancer de 60 à 75 %", "Lobectomie ou totale"],
    "Suite",
    "Un avis en RCP précise l’étendue du geste.",
    ("Ali et al. · Système de Bethesda pour la cytologie thyroïdienne, Thyroid 2023", "https://doi.org/10.1089/thy.2023.0141"), saisie=unique("+Chirurgie", "Surveillance annuelle", "Iode 131 seul", "Levothyrox freinateur")))
C(Carte("v71-241-38", "241-02", "imagerie", "Attention à la thyroïde", "unique", 2,
    "Goitre qui plonge dans le thorax : quelle précaution pour le scanner ?",
    ["De préférence sans injection d’iode"],
    ["Risque de thyrotoxicose", "TSH dosée avant"],
    "Précaution",
    "Le contraste naturel de la thyroïde suffit souvent.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+De préférence sans injection d’iode", "Toujours avec double injection", "Avec gadolinium", "Après une semaine de lugol")))
C(Carte("v71-241-39", "241-02", "prises-en-charge", "Moins d’un centimètre", "unique", 3,
    "EU-TIRADS 5 de 8 mm, sans ganglion : que proposer d’ordinaire ?",
    ["Surveillance échographique"],
    ["Contrôle à 6 ou 12 mois", "Ponction dès 10 mm"],
    "Conduite",
    "La ponction se discute si le patient le souhaite ou si un ganglion est suspect.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Surveillance échographique", "Thyroïdectomie totale", "Iode radioactif", "Lévothyroxine à forte dose")))
C(Carte("v71-241-40", "241-02", "seuils", "Un nodule peu suspect", "unique", 2,
    "EU-TIRADS 3 : au-dessus de quel diamètre faire une cytoponction ?",
    ["> 20 mm"],
    ["Risque de cancer de 2 à 4 %", "Nodule isoéchogène"],
    "Taille",
    "Le seuil de la catégorie 4 est plus bas.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+> 20 mm", "> 5 mm", "> 10 mm", "> 40 mm")))
C(Carte("v71-241-41", "241-02", "maladies", "Il éteint le reste", "unique", 1,
    "Nodule qui capte tout le traceur, parenchyme éteint : quel terme ?",
    ["Nodule chaud"],
    ["TSH basse", "Rarement cancéreux"],
    "Terme",
    "La cytoponction est alors inutile.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Nodule chaud", "Nodule froid", "Nodule kystique", "Nodule calcifié")))
C(Carte("v71-241-42", "241-02", "seuils", "Risque intermédiaire", "unique", 2,
    "Légère hypoéchogénicité, risque de 6 à 17 % : quelle taille ?",
    ["> 15 mm"],
    ["Légère hypoéchogénicité", "Risque de 6 à 17 %"],
    "Taille",
    "Le retentissement et le souhait du patient comptent aussi.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+> 15 mm", "> 3 mm", "> 8 mm", "> 35 mm")))
C(Carte("v71-241-43", "241-02", "imagerie", "Le tuyau dévié", "unique", 1,
    "Cliché du thorax d’un goitre qui gêne la respiration : quelle déviation chercher ?",
    ["Trachéale"],
    ["Opacité du médiastin supérieur", "Sténose"],
    "Déviation",
    "La courbe débit-volume montre un plateau inspiratoire et expiratoire.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Trachéale", "Aortique", "Costale", "Rachidienne")))
C(Carte("v71-241-44", "241-06", "imagerie", "Un score de 1 à 5", "unique", 1,
    "Goitre : quel examen d’imagerie en première intention ?",
    ["Une échographie avec EU-TIRADS"],
    ["Nodules mesurés", "Après la TSH"],
    "Examen",
    "La cytoponction dépend du score et de la taille.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Une échographie avec EU-TIRADS", "Une scintigraphie à l’iode", "Une TEP", "Une IRM")))
C(Carte("v71-241-45", "241-06", "imagerie", "Une boucle aplatie", "unique", 3,
    "Goitre volumineux compressif : quel examen fonctionnel demander ?",
    ["Des EFR"],
    ["Dyspnée en décubitus", "Trachée déviée"],
    "Examen",
    "Un scanner sans injection précise la compression.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Des EFR", "Un EEG", "Une audiométrie", "Un ECG d’effort")))
C(Carte("v71-241-46", "241-09", "sante-publique", "Une boule qui inquiète", "unique", 7,
    "Nodule thyroïdien : quelles tranches d’âge sont les plus suspectes ?",
    ["< 16 ans ou > 65"],
    ["Sexe masculin", "Irradiation cervicale"],
    "Tranches",
    "La croissance rapide pèse aussi dans la balance.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+< 16 ans ou > 65", "25 à 35 ans", "35 à 45 ans", "45 à 55 ans")))
C(Carte("v71-241-47", "241-13", "biologie", "Une chirurgie du cou", "unique", 5,
    "Crampes des mains après ablation de la thyroïde : quel dosage ?",
    ["Calcium"],
    ["Parathyroïdes", "Signe de Trousseau"],
    "Dosage",
    "On dose aussi la PTH le soir même.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+Calcium", "Sodium", "Fer", "Lithium")))
C(Carte("v71-241-48", "241-03", "medicaments", "Avant le nuage", "unique", 6,
    "Accident nucléaire : quel produit sature la thyroïde pour la protéger ?",
    ["L’iode stable en comprimés"],
    ["Sur consigne du préfet", "Enfants en priorité"],
    "Produit",
    "Il est distribué autour des centrales.",
    ("SFE-AFCE-SFMN · Consensus sur la prise en charge des nodules thyroïdiens, Ann Endocrinol 2022", "https://doi.org/10.1016/j.ando.2022.10.001"), saisie=unique("+L’iode stable en comprimés", "Le sélénium", "La lévothyroxine en gouttes", "Le carbimazole")))
