"""Item 285 · Diarrhée chronique chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org")
ESPGHAN = ("Husby S et al. ESPGHAN guidelines for diagnosing coeliac disease 2020. J Pediatr Gastroenterol Nutr 2020;70:141-56", "https://doi.org/10.1097/MPG.0000000000002497")
ESSCD = ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125")
PED = ("Collège national des pédiatres universitaires · Pédiatrie, item 285 Diarrhée chronique de l’enfant", "https://www.sfpediatrie.com")

LOT = Lot(items=[285], theme={285: "gastro"}, icone={285: "stomach"}, etiquette={285: "Diarrhée chronique"})
C = LOT.cartes.append

C(Carte("dch-enfant", "285-01", "etiologies", "Diarrhée chronique de l’enfant", "multi", 3,
    "Diarrhée chronique de l’enfant : causes organiques à rechercher ?",
    ["Cœliaque, mucoviscidose, APLV, giardiose"],
    ["Croissance", "Sueur"],
    "Pédiatrie",
    "Première étape : la courbe de croissance. Croissance normale et enfant en bon état → diarrhée fonctionnelle (diarrhée prandiale du jeune enfant, « côlon irritable » entre 1 et 4 ans, selles avec débris alimentaires). Cassure staturo-pondérale → cause organique : maladie cœliaque, mucoviscidose (insuffisance pancréatique exocrine), allergie aux protéines du lait de vache, giardiose, MICI, déficit immunitaire, intolérance au lactose (après 3-5 ans). Bilan : NFS, ferritine, albumine, IgA anti-transglutaminase avec IgA totales, test de la sueur, élastase fécale, calprotectine, parasitologie des selles.",
    PED, saisie=multiple("+Maladie cœliaque", "+Mucoviscidose", "+Allergie aux protéines du lait de vache", "+Giardiose", "Diarrhée prandiale si cassure pondérale", "Hyperthyroïdie comme cause principale")))
C(Carte("dch-coeliaque-diag", "285-02", "biologie", "Diagnostic de la maladie cœliaque", "truefalse", 3,
    "Diagnostic de maladie cœliaque : vrai ou faux ?",
    ["Sans biopsie possible chez l’enfant"],
    ["Seuil", "Adulte"],
    "Diagnostic",
    "Toujours sous régime avec gluten. Sérologie : IgA anti-transglutaminase tissulaire (tTG) avec dosage des IgA totales. Adulte : biopsies duodénales (≥ 4 dans D2 et 1 à 2 dans le bulbe) obligatoires, atrophie villositaire avec hyperlymphocytose intraépithéliale (Marsh). Enfant : diagnostic sans biopsie si IgA anti-tTG ≥ 10 fois la normale ET anticorps anti-endomysium positifs sur un second prélèvement (ESPGHAN 2020). Divergence : ESPGHAN 2012 exigeait aussi des symptômes et le typage HLA DQ2/DQ8, ce qui n’est plus requis depuis 2020 ; chez l’adulte, la biopsie reste la règle.",
    ESPGHAN, saisie=vrai_faux("V Le régime doit contenir du gluten pendant le bilan | Le gluten doit être exclu pendant le bilan", "V Chez l’adulte la biopsie duodénale est requise | Chez l’adulte la sérologie suffit", "V Le seuil pédiatrique est 10 fois la normale | Le seuil pédiatrique est 2 fois la normale", "F Le typage HLA est exigé depuis 2020 | Le typage HLA n’est plus requis depuis 2020", "F La sérologie se fait après le régime sans gluten")))
C(Carte("dch-coeliaque-pec", "285-03", "prises-en-charge", "Traitement de la maladie cœliaque", "multi", 1,
    "Maladie cœliaque : principes du traitement ?",
    ["Régime sans gluten strict à vie"],
    ["Céréales", "Malabsorption"],
    "Régime",
    "Régime sans gluten strict et à vie, chez l’adulte comme chez l’enfant : exclusion du blé, du seigle et de l’orge (et dérivés, épeautre, kamut) ; l’avoine pure non contaminée est en général tolérée. Riz, maïs, sarrasin, quinoa, pomme de terre autorisés. Correction des carences (fer, folates, calcium, vitamine D), éducation par une diététicienne, remboursement partiel des produits sans gluten. Pas de traitement médicamenteux spécifique. Un régime sans gluten ne doit jamais être débuté avant le diagnostic.",
    ESSCD, saisie=multiple("+Exclusion du blé, du seigle et de l’orge", "+Supplémentation en fer et vitamine D si carence", "+Suivi par une diététicienne", "Régime sans gluten pendant 2 ans puis arrêt", "Exclusion du riz et du maïs", "Corticoïdes au long cours")))
C(Carte("dch-definition", "285-04", "maladies", "Définition de la diarrhée chronique", "single", 1,
    "Durée définissant une diarrhée chronique ?",
    ["Plus de 4 semaines"],
    ["Durée", "Selles"],
    "Définition",
    "Diarrhée chronique : selles trop fréquentes (> 3 par jour), et/ou trop abondantes (> 300 g/j), et/ou de consistance anormale (molles à liquides, Bristol 6-7), évoluant depuis plus de 4 semaines. À distinguer de la fausse diarrhée du constipé (selles liquides après plusieurs jours sans selles) et de l’incontinence anale, qui doivent être recherchées à l’interrogatoire et au toucher rectal.",
    CDU, saisie=unique("+Plus de 4 semaines", "Plus de 3 jours", "Plus de 7 jours", "Plus de 6 mois")))
C(Carte("dch-mecanismes", "285-05", "mecanismes", "Mécanismes de la diarrhée chronique", "multi", 1,
    "Quels sont les mécanismes de diarrhée chronique ?",
    ["Motrice, osmotique, malabsorption, sécrétoire, lésionnelle"],
    ["Cinq", "Jeûne"],
    "Mécanismes",
    "Cinq mécanismes, souvent intriqués : motrice (accélération du transit), osmotique (soluté non absorbable, cède au jeûne), malabsorption ou maldigestion (stéatorrhée, carences), sécrétoire (sécrétion hydro-électrolytique, persiste au jeûne), lésionnelle ou exsudative (atteinte de la muqueuse : glaires, sang, inflammation).",
    CDU, saisie=multiple("+Motrice", "+Osmotique", "+Malabsorption", "+Sécrétoire", "+Lésionnelle", "Obstructive")))
C(Carte("dch-orientation", "285-06", "signes", "Orientation clinique", "match", 2,
    "Associez chaque élément clinique au mécanisme évoqué.",
    ["Débris alimentaires → motrice"],
    ["Selles", "Jeûne"],
    "Orientation",
    "Interrogatoire : ancienneté, nombre et aspect des selles, horaires (postprandiales, nocturnes), impériosités, effet du jeûne, amaigrissement, médicaments (dans les 3 mois), voyages, signes extradigestifs, antécédents chirurgicaux. Motrice : selles postprandiales impérieuses avec débris non digérés, cèdent aux ralentisseurs. Malabsorption : selles abondantes, graisseuses, « mastic », carences. Lésionnelle : glaires, sang, syndrome inflammatoire. Sécrétoire : selles hydriques abondantes persistant au jeûne, hypokaliémie. Osmotique : arrêt au jeûne.",
    CDU, saisie=appariement(("Débris alimentaires non digérés", "Diarrhée motrice"), ("Selles graisseuses et carences", "Malabsorption"), ("Glaires et sang", "Diarrhée lésionnelle"), ("Arrêt complet au jeûne", "Diarrhée osmotique"), ("Persistance au jeûne et hypokaliémie", "Diarrhée sécrétoire"))))
C(Carte("dch-medicaments", "285-07", "medicaments", "Médicaments et diarrhée chronique", "multi", 2,
    "Médicaments fréquemment responsables de diarrhée chronique ?",
    ["Metformine, colchicine, IPP, laxatifs"],
    ["Interrogatoire", "Colite microscopique"],
    "Iatrogénie",
    "Toujours chercher un médicament introduit dans les mois précédents : metformine, colchicine, laxatifs (dont prise cachée), magnésium, antibiotiques, AINS, IPP et ISRS (colites microscopiques), olmésartan (entéropathie avec atrophie villositaire), mycophénolate, chimiothérapies, inhibiteurs de points de contrôle immunitaire, digitaliques, surdosage en lévothyroxine, orlistat (stéatorrhée), acarbose.",
    CDU, saisie=multiple("+Metformine", "+Colchicine", "+Inhibiteur de la pompe à protons", "+Olmésartan", "Lopéramide", "Codéine")))
C(Carte("dch-bilan", "285-08", "biologie", "Bilan de première intention", "multi", 1,
    "Examens biologiques systématiques devant une diarrhée chronique ?",
    ["NFS, CRP, iono, albumine, TSH, sérologie cœliaque"],
    ["Carences", "Thyroïde"],
    "Bilan",
    "En première intention, systématiquement : hémogramme, CRP, ionogramme sanguin (kaliémie), albumine, ferritine, folates, vitamine B12, calcémie, TP (vitamine K), TSH, IgA anti-transglutaminase avec IgA totales. La calprotectine fécale oriente vers une cause lésionnelle. L’examen parasitologique des selles se fait selon le contexte (voyage, immunodépression). Puis endoscopies (iléocoloscopie avec biopsies étagées, gastroscopie avec biopsies duodénales) selon l’orientation.",
    CDU, saisie=multiple("+TSH", "+IgA anti-transglutaminase et IgA totales", "+Ferritine, folates et vitamine B12", "+Albuminémie", "Dosage du VIP d’emblée", "Test au D-xylose")))
C(Carte("dch-strategie", "285-09", "prises-en-charge", "Stratégie d’exploration", "order", 2,
    "Ordonnez la stratégie d’exploration d’une diarrhée chronique.",
    ["Interrogatoire, biologie, endoscopies, examens spécialisés"],
    ["Étapes", "Biopsies"],
    "Stratégie",
    "1) Éliminer une fausse diarrhée et une incontinence, interrogatoire (médicaments) et examen clinique. 2) Bilan biologique de première intention. 3) Endoscopies : iléocoloscopie avec biopsies étagées même si la muqueuse paraît normale (colite microscopique), gastroscopie avec biopsies duodénales ; indiquées d’emblée si signes d’alarme ou âge > 50 ans. 4) Examens de seconde intention orientés : fécalogramme (stéatorrhée, trou osmotique), élastase fécale, imagerie du grêle et du pancréas, test respiratoire, dosages hormonaux. Un syndrome de l’intestin irritable reste un diagnostic d’élimination.",
    CDU, saisie=ordre("Éliminer une fausse diarrhée", "Interrogatoire avec médicaments", "Biologie de première intention", "Iléocoloscopie et gastroscopie avec biopsies", "Examens spécialisés orientés")))
C(Carte("dch-motrice", "285-10", "etiologies", "Diarrhée motrice", "multi", 2,
    "Causes de diarrhée motrice ?",
    ["Intestin irritable, hyperthyroïdie, neuropathie diabétique"],
    ["Transit", "Postprandial"],
    "Motrice",
    "Diarrhée motrice : selles fréquentes, impérieuses, matinales et postprandiales, avec débris alimentaires non digérés, sans amaigrissement important, cédant aux ralentisseurs du transit (lopéramide). Causes : syndrome de l’intestin irritable (de loin la plus fréquente), hyperthyroïdie, neuropathie végétative (diabète, amylose), tumeurs neuroendocrines (syndrome carcinoïde), carcinome médullaire de la thyroïde, causes postchirurgicales (vagotomie, résection iléocæcale).",
    CDU, saisie=multiple("+Syndrome de l’intestin irritable", "+Hyperthyroïdie", "+Neuropathie diabétique", "+Syndrome carcinoïde", "Insuffisance pancréatique exocrine", "Maladie cœliaque")))
C(Carte("dch-osmotique", "285-11", "etiologies", "Diarrhée osmotique", "multi", 2,
    "Diarrhée osmotique : vrais énoncés ?",
    ["Cède au jeûne, trou osmotique élevé"],
    ["Laxatifs", "Lactase"],
    "Osmotique",
    "Diarrhée osmotique : liée à un soluté non absorbable, elle cède au jeûne ; trou osmotique fécal (290 − 2 × [Na + K]) > 125 mOsm/kg (normal < 50). Causes : laxatifs osmotiques (macrogol, lactulose, sels de magnésium), polyols (sorbitol des chewing-gums et produits « sans sucre »), déficit en lactase (hypolactasie). Diagnostic par l’interrogatoire, l’épreuve d’éviction et éventuellement le test respiratoire à l’hydrogène.",
    CDU, saisie=multiple("+Elle cède au jeûne", "+Le sorbitol peut la provoquer", "+Le trou osmotique fécal est augmenté", "Elle s’accompagne d’une hypokaliémie majeure", "Elle persiste à jeun")))
C(Carte("dch-malabsorption", "285-12", "etiologies", "Malabsorption et maldigestion", "sort", 2,
    "Maldigestion ou malabsorption pariétale ?",
    ["Pancréatite chronique : maldigestion"],
    ["Pancréas", "Grêle"],
    "Malabsorption",
    "Syndrome de malabsorption : selles abondantes, graisseuses, stéatorrhée > 7 g/24 h, amaigrissement, carences (fer, folates, B12, vitamines A, D, E, K, albumine, calcium). Maldigestion (défaut de digestion intraluminale) : insuffisance pancréatique exocrine (pancréatite chronique, cancer du pancréas, mucoviscidose), cholestase. Malabsorption pariétale (atteinte de la muqueuse du grêle) : maladie cœliaque, maladie de Crohn, grêle court, maladie de Whipple, giardiose, pullulation bactérienne, lymphome.",
    CDU, saisie=tri("Maldigestion", "Malabsorption pariétale", a=["Pancréatite chronique", "Mucoviscidose", "Cancer du pancréas"], b=["Maladie cœliaque", "Maladie de Whipple", "Grêle court", "Maladie de Crohn du grêle"])))
C(Carte("dch-coeliaque-epid", "285-13", "sante-publique", "Épidémiologie de la maladie cœliaque", "multi", 3,
    "Terrains associés à un risque accru de maladie cœliaque ?",
    ["Apparentés, diabète de type 1, trisomie 21"],
    ["HLA", "Maladies associées"],
    "Terrain",
    "Prévalence ≈ 1 % en Europe, majoritairement non diagnostiquée, prédominance féminine, deux pics (enfance et 20-40 ans). Terrain génétique : HLA DQ2 (≈ 95 %) ou DQ8 (valeur prédictive négative). Groupes à risque à dépister : apparentés au premier degré (≈ 10 %), diabète de type 1, thyroïdite auto-immune, déficit en IgA, trisomie 21, syndrome de Turner, hépatopathies auto-immunes, dermatite herpétiforme.",
    ESSCD, saisie=multiple("+Apparenté au premier degré atteint", "+Diabète de type 1", "+Trisomie 21", "+Thyroïdite auto-immune", "HLA B27", "Tabagisme actif")))
C(Carte("dch-coeliaque-signes", "285-14", "signes", "Signes de la maladie cœliaque", "multi", 2,
    "Signes évocateurs de maladie cœliaque ?",
    ["Carence martiale, cytolyse, ostéoporose, aphtose"],
    ["Pauci-symptomatique", "Extradigestif"],
    "Clinique",
    "Forme classique : diarrhée de malabsorption, amaigrissement, ballonnement, chez l’enfant cassure de la courbe pondérale puis staturale. Formes pauci-symptomatiques fréquentes : anémie ferriprive inexpliquée ou réfractaire, carence en folates, hypertransaminasémie isolée, ostéopénie ou ostéoporose, aphtose buccale, hypoplasie de l’émail, retard pubertaire, infertilité, fausses couches, neuropathie, ataxie, dermatite herpétiforme (vésicules prurigineuses des faces d’extension), asthénie.",
    ESSCD, saisie=multiple("+Anémie ferriprive inexpliquée", "+Hypertransaminasémie isolée", "+Dermatite herpétiforme", "+Ostéoporose précoce", "Polyglobulie", "Hypercalcémie")))
C(Carte("dch-coeliaque-positif", "285-15", "maladies", "Diagnostic positif de la maladie cœliaque", "multi", 2,
    "Éléments du diagnostic positif de maladie cœliaque chez l’adulte ?",
    ["Sérologie, atrophie villositaire, réponse au régime"],
    ["Histologie", "Lymphocytes"],
    "Diagnostic positif",
    "Diagnostic positif chez l’adulte : association d’anticorps IgA anti-transglutaminase (ou anti-endomysium) positifs et d’une atrophie villositaire avec hyperlymphocytose intraépithéliale (> 25 lymphocytes pour 100 entérocytes) et hyperplasie des cryptes sur les biopsies duodénales, sous régime avec gluten, confirmée par l’amélioration clinique et la négativation de la sérologie sous régime sans gluten. Le typage HLA ne sert qu’à exclure le diagnostic (valeur prédictive négative).",
    ESSCD, saisie=multiple("+Anticorps anti-transglutaminase IgA positifs", "+Atrophie villositaire duodénale", "+Hyperlymphocytose intraépithéliale", "+Amélioration sous régime sans gluten", "Typage HLA DQ2 positif suffisant", "Anticorps anti-gliadine natifs isolés")))
C(Carte("dch-iga", "285-16", "biologie", "Déficit en IgA et sérologie", "single", 2,
    "Pourquoi doser les IgA totales avec la sérologie cœliaque ?",
    ["Déficit en IgA : faux négatif"],
    ["IgG", "Association"],
    "Piège sérologique",
    "Le déficit en IgA est 10 à 15 fois plus fréquent chez les cœliaques (≈ 2-3 % d’entre eux) et rend les anticorps IgA faussement négatifs. Il faut donc toujours doser les IgA totales ; en cas de déficit, rechercher les anticorps de classe IgG (anti-transglutaminase ou anti-peptides déamidés de la gliadine) et discuter les biopsies.",
    ESPGHAN, saisie=unique("+Déficit en IgA : faux négatif", "Pour évaluer l’atrophie villositaire", "Pour dépister un myélome", "Pour suivre l’observance du régime")))
C(Carte("dch-coeliaque-ttt", "285-17", "prises-en-charge", "Principes du traitement de la maladie cœliaque", "truefalse", 2,
    "Régime sans gluten : vrai ou faux ?",
    ["Négativation de la sérologie en 6-12 mois"],
    ["Observance", "Avoine"],
    "Régime",
    "Le régime sans gluten strict à vie fait disparaître les symptômes en quelques semaines, normalise la sérologie en 6 à 12 mois et permet la repousse villositaire (souvent incomplète chez l’adulte, 1 à 2 ans). Il corrige les carences, améliore la densité osseuse et réduit le risque de lymphome. La première cause d’échec est la mauvaise observance (gluten caché). Un régime « pauvre en gluten » ne suffit pas.",
    ESSCD, saisie=vrai_faux("V La sérologie se négative en 6 à 12 mois | La sérologie se négative en 2 semaines", "V L’échec est surtout dû à la mauvaise observance | L’échec est surtout dû à une résistance au régime", "V Le régime réduit le risque de lymphome | Le régime augmente le risque de lymphome", "F Un régime pauvre en gluten suffit | Une éviction stricte du gluten est nécessaire", "F Le régime peut être arrêté à l’âge adulte | Le régime se poursuit à vie")))
C(Carte("dch-coeliaque-complic", "285-18", "complications", "Complications de la maladie cœliaque", "multi", 3,
    "Complications de la maladie cœliaque ?",
    ["Lymphome T, adénocarcinome du grêle, sprue réfractaire"],
    ["Régime", "Os"],
    "Complications",
    "Complications : ostéoporose (densitométrie au diagnostic chez l’adulte), hyposplénisme (vaccination antipneumococcique), sprue réfractaire (persistance de l’atrophie malgré un régime bien suivi), lymphome T associé à une entéropathie, adénocarcinome du grêle, cancers ORL et de l’œsophage, infertilité. Surveillance : clinique, observance (diététicienne), sérologie à 6 et 12 mois puis annuelle, bilan des carences ; nouvelle biopsie si non-réponse.",
    ESSCD, saisie=multiple("+Lymphome T", "+Adénocarcinome du grêle", "+Sprue réfractaire", "+Ostéoporose", "Cancer de la prostate", "Cirrhose biliaire obligatoire")))
C(Carte("dch-secretoire", "285-19", "etiologies", "Diarrhée sécrétoire", "multi", 3,
    "Causes de diarrhée sécrétoire ?",
    ["Colite microscopique, tumeur neuroendocrine, adénome villeux"],
    ["Jeûne", "Kaliémie"],
    "Sécrétoire",
    "Diarrhée sécrétoire : selles hydriques abondantes (> 500 g/j), persistant au jeûne, trou osmotique < 50 mOsm/kg, hypokaliémie, déshydratation. Causes : colites microscopiques (lymphocytaire et collagène, la plus fréquente, femme âgée, médicaments ; biopsies coliques étagées sur muqueuse normale), tumeurs endocrines (VIPome, gastrinome ou Zollinger-Ellison, syndrome carcinoïde, carcinome médullaire de la thyroïde), adénome villeux rectal, malabsorption des sels biliaires (après résection iléale), médicaments, infections (cryptosporidiose chez l’immunodéprimé).",
    CDU, saisie=multiple("+Colite microscopique", "+VIPome", "+Adénome villeux du rectum", "+Malabsorption des sels biliaires", "Intolérance au lactose", "Prise de sorbitol")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dch-definition": "edn-285-04-v58",
    "dch-coeliaque-ttt": "edn-285-17-v58",
    "dch-coeliaque-diag": "lot-285-02",
    "dch-coeliaque-pec": "lot-285-03",
    "dch-coeliaque-signes": "lot-285-14",
    "dch-coeliaque-positif": "lot-285-15",
    "dch-iga": "lot-285-16",
    "dch-enfant": "lot-285-01",
    "dch-mecanismes": "lot-285-05",
    "dch-orientation": "lot-285-06",
    "dch-medicaments": "lot-285-07",
    "dch-bilan": "lot-285-08",
    "dch-strategie": "lot-285-09",
    "dch-motrice": "lot-285-10",
    "dch-osmotique": "lot-285-11",
    "dch-malabsorption": "lot-285-12",
    "dch-coeliaque-epid": "lot-285-13",
    "dch-coeliaque-complic": "lot-285-18",
    "dch-secretoire": "lot-285-19"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 14) ---
C(Carte("dch-n-rsg1", "285-03", "prises-en-charge", "Régime sans gluten", "multiple", 5,
    "Maladie cœliaque : aliments autorisés ?",
    ["Riz", "Maïs", "Pomme de terre", "Avoine pure"],
    ["Céréales", "Contamination"],
    "Régime",
    "Régime sans gluten strict et à vie (blé, seigle, orge exclus), chez l’adulte comme chez l’enfant ; riz, maïs, pomme de terre autorisés ; l’avoine pure non contaminée est en général tolérée. Pas de traitement médicamenteux spécifique ; remboursement partiel des produits sans gluten ; régime jamais débuté avant le diagnostic.",
    ESSCD, saisie=multiple("+Riz", "+Maïs", "+Pomme de terre", "+Avoine pure", "Seigle", "Orge")))
C(Carte("dch-n-rsg2", "285-03", "prises-en-charge", "Régime avant diagnostic", "single", 5,
    "Suspicion de maladie cœliaque : régime sans gluten quand ?",
    ["Après le diagnostic"],
    ["Sérologie", "Biopsies"],
    "Moment",
    "Un régime sans gluten ne doit pas être débuté avant le diagnostic (sérologie et biopsies) : il négative les examens.",
    ESSCD, saisie=unique("+Après le diagnostic", "Dès la suspicion clinique", "Avant la sérologie", "Avant la fibroscopie")))
C(Carte("dch-n-dg1", "285-15", "biologie", "Histologie de la maladie cœliaque", "multiple", 5,
    "Maladie cœliaque : lésions des biopsies duodénales ?",
    ["Atrophie villositaire", "Hyperplasie des cryptes", "Lymphocytose intra-épithéliale"],
    ["Marsh", "Entérocytes"],
    "Histologie",
    "Biopsies duodénales : atrophie villositaire, hyperplasie des cryptes, lymphocytose intra-épithéliale > 25 lymphocytes pour 100 entérocytes ; diagnostic confirmé par l’amélioration sous régime. Le typage HLA DQ2/DQ8 ne sert qu’à exclure le diagnostic (valeur prédictive négative).",
    ESSCD, saisie=multiple("+Atrophie villositaire", "+Hyperplasie des cryptes", "+Lymphocytose intra-épithéliale", "Granulomes épithélioïdes", "Abcès cryptiques")))
C(Carte("dch-n-dg2", "285-15", "biologie", "HLA et maladie cœliaque", "single", 5,
    "Typage HLA DQ2/DQ8 : intérêt dans la maladie cœliaque ?",
    ["Exclure le diagnostic"],
    ["Prédictive", "Négative"],
    "Intérêt",
    "Le typage HLA DQ2/DQ8 a une excellente valeur prédictive négative : son absence exclut pratiquement la maladie ; sa présence ne la prouve pas.",
    ESSCD, saisie=unique("+Exclure le diagnostic", "Confirmer le diagnostic", "Suivre l’observance", "Dépister les apparentés")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dch-m-mec1", "285-05", "mecanismes", "Mécanismes de diarrhée chronique", "match", 5,
    "Associer mécanisme de diarrhée et argument",
    ["Associer"],
    ["Arrêt alimentaire", "Selles"],
    "Cinq mécanismes",
    "Cinq mécanismes : osmotique (soluté non absorbable, cède au jeûne, trou osmotique élevé), sécrétoire (sécrétion hydro-électrolytique, persiste au jeûne), malabsorption (stéatorrhée), motrice (accélération du transit, aliments non digérés), lésionnelle (glaires, sang, calprotectine).",
    CDU, saisie=appariement(("Osmotique", "Cède au jeûne"), ("Sécrétoire", "Persiste au jeûne"), ("Malabsorption", "Stéatorrhée"), ("Motrice", "Débris alimentaires"), ("Lésionnelle", "Glaires et sang"))))
C(Carte("dch-m-ex1", "285-08", "biologie", "Diarrhée chronique : première intention", "multiple", 4,
    "Diarrhée chronique : biologie de première intention ?",
    ["NFS", "Ionogramme sanguin", "CRP", "TSH"],
    ["Cœliaque", "Calprotectine"],
    "Bilan",
    "En première intention : NFS, CRP, ionogramme sanguin, albumine, ferritine, folates, B12, TSH, anticorps anti-transglutaminase ; la calprotectine fécale oriente vers une cause lésionnelle ; l’examen parasitologique des selles se fait selon le contexte. Morphologie : iléocoloscopie avec biopsies étagées, gastroscopie avec biopsies duodénales.",
    CDU, saisie=multiple("+NFS", "+Ionogramme sanguin", "+CRP", "+TSH", "Scintigraphie", "Dosage de la gastrine")))
C(Carte("dch-m-str1", "285-09", "imagerie", "Coloscopie et diarrhée chronique", "single", 5,
    "Diarrhée chronique, muqueuse colique normale en coloscopie : geste ?",
    ["Biopsies étagées"],
    ["Microscopique", "Collagène"],
    "Stratégie",
    "Iléocoloscopie avec biopsies étagées même si la muqueuse paraît normale (colite microscopique) ; l’intestin irritable reste un diagnostic d’élimination.",
    CDU, saisie=unique("+Biopsies étagées", "Arrêt des explorations", "Coloscopie de contrôle à 1 an", "Coloscanner")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dch-r-osm1", "285-11", "biologie", "Trou osmotique fécal", "match", 5,
    "Associer valeur et interprétation",
    ["Associer"],
    ["Selles", "Sodium"],
    "Osmotique",
    "Diarrhée osmotique liée à un soluté non absorbable (laxatifs osmotiques, sorbitol des chewing-gums, lactose) ; cède au jeûne ; trou osmotique fécal = 290 − 2 × [Na + K] : > 125 mOsm/kg oriente vers une diarrhée osmotique, normal < 50 (sécrétoire) ; éventuellement test respiratoire à l’hydrogène.",
    CDU, saisie=appariement(("Trou osmotique > 125", "Diarrhée osmotique"), ("Trou osmotique < 50", "Diarrhée sécrétoire"), ("Formule", "290 − 2 × (Na + K)"))))
C(Carte("dch-r-coe1", "285-14", "signes", "Maladie cœliaque : signes", "multiple", 4,
    "Maladie cœliaque : manifestations extradigestives ?",
    ["Dermatite herpétiforme", "Hypoplasie de l’émail", "Retard pubertaire", "Anémie ferriprive"],
    ["Gluten", "Pauci-symptomatique"],
    "Signes",
    "Formes pauci-symptomatiques fréquentes ; diarrhée de malabsorption, chez l’enfant cassure de la courbe pondérale ; extradigestives : anémie ferriprive, dermatite herpétiforme (vésicules prurigineuses des faces d’extension), hypoplasie de l’émail, aphtes, retard pubertaire, infertilité, ostéopénie, cytolyse.",
    ESSCD, saisie=multiple("+Dermatite herpétiforme", "+Hypoplasie de l’émail", "+Retard pubertaire", "+Anémie ferriprive", "Polyglobulie", "Hypercalcémie")))
C(Carte("dch-r-mal1", "285-12", "maladies", "Maldigestion ou malabsorption", "match", 5,
    "Associer cause et mécanisme",
    ["Associer"],
    ["Stéatorrhée", "Grêle"],
    "Mécanismes",
    "Stéatorrhée > 7 g/24 h, selles abondantes ; maldigestion : défaut de digestion intraluminale (insuffisance pancréatique exocrine, cholestase) ; malabsorption : atteinte de la muqueuse du grêle (maladie cœliaque, Crohn, Whipple) ; pullulation bactérienne.",
    CDU, saisie=appariement(("Insuffisance pancréatique exocrine", "Maldigestion"), ("Maladie cœliaque", "Malabsorption"), ("Anse borgne", "Pullulation bactérienne"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("dch-t-def1", "285-04", "maladies", "Diarrhée chronique", "truefalse", 3,
    "Diarrhée chronique : vrai ou faux ?",
    ["Évaluer"],
    ["Bristol", "Constipé"],
    "Définition",
    "Diarrhée chronique : selles trop fréquentes (> 3/j) ou trop liquides (Bristol 6-7) depuis plus de 4 semaines. À distinguer de la fausse diarrhée du constipé (selles liquides après plusieurs jours sans selles) et de l’incontinence anale, qui doivent être recherchées à l’interrogatoire.",
    CDU, saisie=vrai_faux("V Plus de 4 semaines | Plus de 3 jours", "V Bristol 6-7 | Bristol 1-2", "V Fausse diarrhée du constipé à éliminer | Fausse diarrhée : synonyme de diarrhée chronique")))
C(Carte("dch-t-def2", "285-04", "signes", "Fausse diarrhée", "single", 3,
    "Selles liquides après plusieurs jours sans selles : évoquer ?",
    ["Fausse diarrhée du constipé"],
    ["Fécalome", "Âgé"],
    "Définition",
    "Fausse diarrhée du constipé : selles liquides après plusieurs jours sans selles (fécalome chez le sujet âgé) ; à rechercher à l’interrogatoire et au toucher rectal.",
    CDU, saisie=unique("+Fausse diarrhée du constipé", "Maladie cœliaque", "Diarrhée motrice", "Colite microscopique lymphocytaire")))
C(Carte("dch-t-def3", "285-04", "signes", "Incontinence anale", "single", 4,
    "Diarrhée chronique : diagnostic différentiel fréquent ?",
    ["Incontinence anale"],
    ["Interrogatoire", "Urgence"],
    "Définition",
    "L’incontinence anale est souvent présentée comme une « diarrhée » : à rechercher à l’interrogatoire.",
    CDU, saisie=unique("+Incontinence anale", "Hémorroïdes", "Fissure anale", "Rectite")))
C(Carte("dch-t-mec1", "285-06", "signes", "Orientation du mécanisme", "match", 4,
    "Diarrhée chronique : orientation ?",
    ["Appariement"],
    ["Interrogatoire", "Mécanisme"],
    "Orientation",
    "Interrogatoire : ancienneté, nombre et aspect des selles, horaire, voyages, médicaments dans les 3 mois, antécédents chirurgicaux. Diarrhée motrice : selles impérieuses, postprandiales, qui cèdent aux ralentisseurs. Malabsorption : selles graisseuses, amaigrissement, carences. Lésionnelle : sang, glaires, syndrome inflammatoire. Osmotique : cède au jeûne.",
    CDU, saisie=appariement(("Cède au jeûne", "Osmotique"), ("Sang et glaires", "Lésionnelle"), ("Selles graisseuses", "Malabsorption"), ("Cède aux ralentisseurs", "Motrice"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("dch-i-enf1", "285-01", "etiologies", "Diarrhée chronique de l’enfant", "match", 4,
    "Contexte de diarrhée chronique et hypothèse : appariez.",
    ["Appariement"],
    ["Croissance", "Courbe"],
    "Orientation",
    "Enfant en bon état, croissance normale : diarrhée fonctionnelle (diarrhée prandiale du jeune enfant ou « côlon irritable » entre 1 et 4 ans, selles avec débris alimentaires). Cassure staturo-pondérale : cause organique (maladie cœliaque, allergie aux protéines du lait de vache, mucoviscidose avec insuffisance pancréatique exocrine, MICI).",
    PED, saisie=appariement(("Croissance normale, débris alimentaires", "Diarrhée fonctionnelle"), ("Cassure pondérale après introduction du gluten", "Maladie cœliaque"), ("Stéatorrhée et infections respiratoires", "Mucoviscidose"))))
C(Carte("dch-i-enf2", "285-01", "biologie", "Diarrhée chronique de l’enfant : examens", "multiple", 4,
    "Diarrhée chronique avec cassure staturo-pondérale : examens ?",
    ["Anticorps anti-transglutaminase IgA", "IgA totales", "Test de la sueur", "Élastase fécale"],
    ["Organique", "Courbe"],
    "Bilan",
    "Cassure staturo-pondérale : cause organique. Bilan : NFS, ferritine, albumine, anticorps anti-transglutaminase IgA avec IgA totales, test de la sueur, élastase fécale, calprotectine (MICI), examen parasitologique des selles. Enfant en bon état : pas d’examen, diarrhée fonctionnelle.",
    PED, saisie=multiple("+Anticorps anti-transglutaminase IgA", "+IgA totales", "+Test de la sueur", "+Élastase fécale", "Coloscopie d’emblée", "IRM abdominale de première intention")))
C(Carte("dch-i-enf3", "285-01", "maladies", "Côlon irritable du jeune enfant", "unique", 4,
    "Jeune enfant, selles molles avec débris, croissance normale : diagnostic ?",
    ["Diarrhée fonctionnelle"],
    ["Bon état", "Courbe"],
    "Fonctionnel",
    "Diarrhée prandiale du jeune enfant (« côlon irritable » entre 1 et 4 ans) : selles avec débris alimentaires, bon état général, croissance normale ; pas d’examen, éviter les excès de jus de fruits, alimentation normale.",
    PED, saisie=unique("+Diarrhée fonctionnelle", "Maladie cœliaque", "Mucoviscidose", "Maladie de Crohn")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("dch-l-iga1", "285-16", "biologie", "Déficit en IgA et maladie cœliaque", "truefalse", 3,
    "Maladie cœliaque et déficit en IgA : vrai ou faux ?",
    ["Évaluer"],
    ["Sérologie", "Gluten"],
    "Piège",
    "Le déficit en IgA est 10 à 15 fois plus fréquent chez les cœliaques (≈ 2-3 % d’entre eux) et rend les anticorps IgA faussement négatifs. Il faut donc doser les IgA totales avec les anti-transglutaminase IgA ; en cas de déficit, rechercher les anticorps de classe IgG (anti-peptides déamidés de la gliadine, anti-transglutaminase IgG).",
    ESSCD, saisie=vrai_faux("V IgA totales dosées avec la sérologie | IgA totales dosées après sérologie négative", "V Déficit : anticorps IgG à rechercher | Déficit : sérologie inutile", "V Déficit plus fréquent chez les cœliaques | Déficit plus rare chez les cœliaques")))
C(Carte("dch-l-iga2", "285-16", "biologie", "Sérologie en cas de déficit en IgA", "unique", 3,
    "Suspicion de maladie cœliaque, IgA totales effondrées : anticorps à doser ?",
    ["Anti-peptides déamidés de la gliadine IgG"],
    ["Sérologie", "Gluten"],
    "Choix",
    "En cas de déficit en IgA, les anticorps de classe IgA sont faussement négatifs : rechercher les anticorps de classe IgG (anti-peptides déamidés de la gliadine, anti-transglutaminase IgG).",
    CDU, saisie=unique("+Anti-peptides déamidés de la gliadine IgG", "Anti-transglutaminase IgA", "Anti-endomysium IgA", "IgE spécifiques au blé")))
C(Carte("dch-l-trt1", "285-17", "prises-en-charge", "Régime sans gluten", "multiple", 3,
    "Régime sans gluten strict : bénéfices ?",
    ["Repousse villositaire", "Correction des carences", "Amélioration de la densité osseuse"],
    ["Gluten", "Intestin"],
    "Bénéfices",
    "Le régime sans gluten strict et à vie (blé, seigle, orge) permet la repousse villositaire, corrige les carences, améliore la densité osseuse et réduit le risque de lymphome.",
    ESSCD, saisie=multiple("+Repousse villositaire", "+Correction des carences", "+Amélioration de la densité osseuse", "Guérison permettant la reprise du gluten", "Disparition du déficit en IgA")))
C(Carte("dch-l-med1", "285-07", "etiologies", "Diarrhée chronique médicamenteuse", "match", 4,
    "Médicament et mécanisme de diarrhée : appariez.",
    ["Appariement"],
    ["Iatrogénie", "Selles"],
    "Médicaments",
    "Chercher un médicament introduit dans les mois précédents : olmésartan (entéropathie avec atrophie villositaire), IPP et AINS (colites microscopiques), inhibiteurs de points de contrôle immunitaire (colite), laxatifs (dont prise cachée), surdosage en lévothyroxine, metformine, colchicine.",
    CDU, saisie=appariement(("Olmésartan", "Atrophie villositaire"), ("Lansoprazole", "Colite microscopique"), ("Anti-PD-1", "Colite immunologique"), ("Lévothyroxine en surdosage", "Accélération du transit"))))
C(Carte("dch-l-sec1", "285-19", "biologie", "Diarrhée sécrétoire", "truefalse", 4,
    "Diarrhée sécrétoire : vrai ou faux ?",
    ["Évaluer"],
    ["Selles", "Électrolytes"],
    "Caractéristiques",
    "Diarrhée sécrétoire : selles hydriques abondantes, persistant au jeûne, trou osmotique < 50 mOsm/kg. Causes : colites microscopiques (biopsies coliques étagées sur muqueuse normale), tumeurs endocrines (carcinome médullaire de la thyroïde, VIPome, carcinoïde), diarrhée par malabsorption des sels biliaires après résection iléale, laxatifs stimulants.",
    CDU, saisie=vrai_faux("V Persiste au jeûne | Disparaît au jeûne", "V Trou osmotique < 50 mOsm/kg | Trou osmotique > 125 mOsm/kg", "V Biopsies sur muqueuse normale | Biopsies inutiles si muqueuse normale")))
C(Carte("dch-l-cpl1", "285-18", "complications", "Maladie cœliaque : complications et surveillance", "multiple", 4,
    "Maladie cœliaque de l’adulte : surveillance ?",
    ["Sérologie à 6 et 12 mois", "Densitométrie au diagnostic", "Vaccination antipneumococcique"],
    ["Gluten", "Lymphome"],
    "Surveillance",
    "Surveillance : sérologie à 6 et 12 mois puis annuelle, densitométrie au diagnostic chez l’adulte, vaccination antipneumococcique (hyposplénisme), nouvelle biopsie si non-réponse. Complications : maladie cœliaque réfractaire (persistance de l’atrophie malgré un régime bien suivi), lymphome T associé à une entéropathie, adénocarcinome du grêle, ostéoporose.",
    ESSCD, saisie=multiple("+Sérologie à 6 et 12 mois", "+Densitométrie au diagnostic", "+Vaccination antipneumococcique", "Coloscopie annuelle", "Biopsie duodénale mensuelle")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("dch-a-dia1", "285-02", "biologie", "Maladie cœliaque sans biopsie", "multiple", 4,
    "Enfant : diagnostic de maladie cœliaque sans biopsie, conditions ESPGHAN 2020 ?",
    ["Anti-tTG ≥ 10 N", "Anti-endomysium positifs", "Second prélèvement"],
    ["Pédiatrie", "Sérologie"],
    "Critères",
    "ESPGHAN 2020 : diagnostic sans biopsie si IgA anti-tTG ≥ 10 fois la normale et anticorps anti-endomysium positifs sur un second prélèvement (ESPGHAN 2012 exigeait aussi des symptômes et le HLA). Chez l’adulte, la biopsie reste la règle.",
    ESPGHAN, saisie=multiple("+Anti-tTG ≥ 10 N", "+Anti-endomysium positifs", "+Second prélèvement", "IgG antigliadine", "Test respiratoire")))
C(Carte("dch-a-epi1", "285-13", "sante-publique", "Groupes à risque cœliaque", "multiple", 3,
    "Maladie cœliaque : groupes à dépister ?",
    ["Diabète de type 1", "Trisomie 21", "Apparentés au 1er degré"],
    ["Terrain", "Dépistage"],
    "Groupes",
    "Prévalence ≈ 1 % en Europe, majoritairement non diagnostiquée, prédominance féminine, deux pics. Dépister : diabète de type 1, thyroïdite auto-immune, trisomie 21, Turner, apparentés au 1er degré, déficit en IgA.",
    ESSCD, saisie=multiple("+Diabète de type 1", "+Trisomie 21", "+Apparentés au 1er degré", "Asthme", "Hypertension")))
C(Carte("dch-a-epi2", "285-13", "sante-publique", "Prévalence cœliaque", "unique", 2,
    "Maladie cœliaque en Europe : prévalence ?",
    ["≈ 1 %"],
    ["Fréquence", "Population"],
    "Prévalence",
    "Prévalence ≈ 1 % en Europe, majoritairement non diagnostiquée ; HLA-DQ2/DQ8 a surtout une valeur prédictive négative.",
    ESSCD, saisie=unique("+≈ 1 %", "≈ 0,01 %", "≈ 10 %", "≈ 25 %")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dch-w2-cel1", "285-03", "prises-en-charge", "Traitement de la maladie cœliaque", "truefalse", 2,
    "Traitement de la maladie cœliaque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gluten", "Intestin"],
    "Régime",
    "Régime sans gluten strict et à vie (blé, seigle, orge, épeautre), chez l’adulte comme chez l’enfant ; l’avoine pure non contaminée est en général tolérée. Pas de traitement médicamenteux spécifique. Correction des carences (fer, folates, vitamine D, calcium). Remboursement partiel des produits sans gluten. Le régime doit être débuté après la biopsie, car il négative les examens.",
    CDU, saisie=vrai_faux("V Régime après les biopsies | Régime avant les biopsies", "V Épeautre exclu | Épeautre autorisé", "V Remboursement partiel des produits | Produits non remboursés")))
C(Carte("dch-w2-ex1", "285-08", "biologie", "Diarrhée chronique : examens de première intention", "multiple", 2,
    "Diarrhée chronique : examens de première intention ?",
    ["NFS, CRP, ionogramme, albumine", "Anticorps anti-transglutaminase IgA", "TSH", "Calprotectine fécale"],
    ["Selles", "Intestin"],
    "Première intention",
    "En première intention : NFS, CRP, ionogramme, albumine, ferritine, folates, B12, TSH, anticorps anti-transglutaminase IgA avec dosage des IgA totales. La calprotectine fécale oriente vers une cause lésionnelle. L’examen parasitologique des selles se fait selon le contexte. Puis endoscopies : gastroscopie avec biopsies duodénales, iléocoloscopie avec biopsies étagées.",
    CDU, saisie=multiple("+NFS, CRP, ionogramme, albumine", "+Anticorps anti-transglutaminase IgA", "+TSH", "+Calprotectine fécale", "TEP-scanner", "IRM cérébrale")))
C(Carte("dch-w2-str1", "285-09", "biologie", "Exploration d’une diarrhée chronique", "match", 3,
    "Associer chaque mécanisme de diarrhée chronique à l’examen orientant.",
    ["Appariement"],
    ["Selles", "Mécanisme"],
    "Stratégie",
    "Diarrhée osmotique : trou osmotique fécal élevé, cède au jeûne. Malabsorption pancréatique : élastase fécale basse. Colite microscopique : coloscopie normale mais biopsies anormales. Lésions du grêle : imagerie du grêle (entéro-IRM). Endoscopies indiquées d’emblée si signes d’alarme. Un syndrome de l’intestin irritable reste un diagnostic d’élimination.",
    CDU, saisie=appariement(("Diarrhée osmotique", "Trou osmotique fécal"), ("Insuffisance pancréatique exocrine", "Élastase fécale"), ("Colite microscopique", "Biopsies coliques étagées"))))
C(Carte("dch-w2-mot1", "285-10", "etiologies", "Diarrhée motrice", "truefalse", 3,
    "Diarrhée motrice : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Transit", "Selles"],
    "Caractéristiques",
    "Diarrhée motrice : selles fréquentes, impérieuses, postprandiales, avec débris alimentaires non digérés, cédant aux ralentisseurs du transit, sans amaigrissement important. Causes : syndrome de l’intestin irritable, hyperthyroïdie, carcinoïde, médullaire de la thyroïde, résection iléocæcale, neuropathie diabétique.",
    CDU, saisie=vrai_faux("V Débris alimentaires non digérés | Selles graisseuses abondantes", "V Cède aux ralentisseurs | Résiste aux ralentisseurs", "V Hyperthyroïdie | Hypothyroïdie")))
C(Carte("dch-w2-hla1", "285-15", "biologie", "Typage HLA et maladie cœliaque", "truefalse", 3,
    "Typage HLA DQ2/DQ8 dans la maladie cœliaque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gluten", "Génétique"],
    "Valeur prédictive",
    "Diagnostic : anticorps anti-transglutaminase IgA, biopsies duodénales (atrophie villositaire), confirmée par l’amélioration clinique sous régime. Le typage HLA DQ2/DQ8 a une excellente valeur prédictive négative : son absence exclut pratiquement la maladie, mais sa présence ne la prouve pas (fréquent dans la population).",
    CDU, saisie=vrai_faux("V Excellente valeur prédictive négative | Excellente valeur prédictive positive", "V Absence : maladie quasi exclue | Absence : diagnostic confirmé", "V Présence fréquente chez les sujets sains | Présence rare chez les sujets sains")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dch-x2-mec1", "285-05", "mecanismes", "Mécanismes de diarrhée chronique", "match", 2,
    "Associer chaque mécanisme de diarrhée chronique à son exemple.",
    ["Appariement"],
    ["Côlon", "Selles"],
    "Mécanismes",
    "Cinq mécanismes : osmotique (soluté non absorbable, trou osmotique élevé), sécrétoire (sécrétion hydro-électrolytique : tumeurs endocrines, colite microscopique), malabsorption (atteinte de la muqueuse : maladie cœliaque), motrice (accélération du transit : hyperthyroïdie), lésionnelle ou exsudative (MICI).",
    CDU, saisie=appariement(("Osmotique", "Lactulose"), ("Sécrétoire", "Tumeur endocrine"), ("Malabsorption", "Maladie cœliaque"), ("Motrice", "Hyperthyroïdie"), ("Exsudative", "Maladie de Crohn"))))
C(Carte("dch-x2-osm1", "285-11", "etiologies", "Causes de diarrhée osmotique", "multiple", 2,
    "Causes de diarrhée osmotique ?",
    ["Sels de magnésium", "Sorbitol", "Déficit en lactase"],
    ["Selles", "Sucre"],
    "Soluté",
    "Diarrhée osmotique : soluté non absorbable, cède au jeûne, trou osmotique fécal élevé. Causes : laxatifs osmotiques et sels de magnésium, sorbitol des chewing-gums et produits « sans sucre », déficit en lactase (test respiratoire à l’hydrogène éventuellement).",
    CDU, saisie=multiple("+Sels de magnésium", "+Sorbitol", "+Déficit en lactase", "Tumeur carcinoïde", "Gastrinome")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dch-d3-mot1", "285-10", "maladies", "Diarrhée motrice", "multiple", 2,
    "Diarrhée motrice : caractéristiques ?",
    ["Selles postprandiales précoces", "Aliments non digérés", "Efficacité des ralentisseurs du transit"],
    ["Intestin", "Diarrhée"],
    "Caractéristiques",
    "Diarrhée motrice : selles impérieuses, postprandiales précoces, fréquentes, peu abondantes, avec aliments non digérés (lientérie), cédant aux ralentisseurs du transit ; causes : syndrome de l’intestin irritable, hyperthyroïdie, neuropathie diabétique (dysautonomie), carcinoïde, cancer médullaire de la thyroïde, après chirurgie digestive.",
    CDU, saisie=multiple("+Selles postprandiales précoces", "+Aliments non digérés", "+Efficacité des ralentisseurs du transit", "Persistance au jeûne avec trou osmotique bas", "Diarrhée nocturne persistante au jeûne")))
C(Carte("dch-d3-exp1", "285-09", "signes", "Diarrhée chronique : mécanismes", "match", 2,
    "Mécanisme de diarrhée chronique et indice : appariez.",
    ["Appariement"],
    ["Selles", "Mécanisme"],
    "Mécanismes",
    "Stratégie d’exploration d’une diarrhée chronique : interrogatoire et examen, biologie de première intention, endoscopies avec biopsies étagées même si muqueuse normale, puis examens orientés par le mécanisme : malabsorption (stéatorrhée, carences), osmotique (cède au jeûne, trou osmotique fécal > 125 mOsm/kg), sécrétoire (persiste au jeûne, trou osmotique bas), motrice (lientérie), lésionnelle (glaires, sang).",
    CDU, saisie=appariement(("Stéatorrhée", "Malabsorption"), ("Cède au jeûne", "Osmotique"), ("Persiste au jeûne", "Sécrétoire"), ("Glaires et sang", "Lésionnelle"))))
C(Carte("dch-d3-bio1", "285-08", "biologie", "Diarrhée chronique : 1re intention", "multiple", 2,
    "Diarrhée chronique : biologie systématique de première intention ?",
    ["TSH", "Anti-transglutaminase IgA", "Albuminémie"],
    ["Selles", "Bilan"],
    "Bilan",
    "Diarrhée chronique : examens biologiques systématiques de première intention : NFS, CRP, ionogramme, créatinine, albumine, bilan martial, folates et vitamine B12, TP, TSH, anticorps anti-transglutaminase IgA avec dosage des IgA totales ; coloscopie et endoscopie haute avec biopsies selon l’orientation.",
    CDU, saisie=multiple("+TSH", "+Anti-transglutaminase IgA", "+Albuminémie", "Dosage de la gastrine", "Dosage de la chromogranine A")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dch-e3-meca1", "285-05", "mecanismes", "Diarrhée sécrétoire : test", "unique", 3,
    "Diarrhée persistant au jeûne, trou osmotique faible : mécanisme ?",
    ["Sécrétoire"],
    ["Selles", "Électrolytes"],
    "Mécanisme",
    "Cinq mécanismes de diarrhée chronique : motrice (selles impérieuses, postprandiales, résidus non digérés), osmotique (cède au jeûne, trou osmotique élevé > 50), malabsorption/maldigestion (stéatorrhée), sécrétoire (persiste au jeûne, trou osmotique faible), lésionnelle (inflammatoire : sang, glaires).",
    CDU, saisie=unique("+Sécrétoire", "Osmotique", "Motrice", "Malabsorption")))
C(Carte("dch-e3-iga1", "285-16", "biologie", "Maladie cœliaque : déficit IgA", "truefalse", 2,
    "Déficit en IgA et sérologie cœliaque : pièges, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intestin", "Anticorps"],
    "Déficit IgA",
    "Le déficit en IgA est plus fréquent chez les cœliaques (≈ 2-3 % vs 0,2 % en population générale) et donne de faux négatifs des anticorps anti-transglutaminase IgA : doser systématiquement les IgA totales ; si déficit : anticorps de classe IgG (anti-transglutaminase IgG, anti-peptides déamidés de la gliadine IgG) ; biopsies duodénales.",
    ESSCD, saisie=vrai_faux("V Plus fréquent chez les cœliaques | Moins fréquent chez les cœliaques", "V Doser les IgA totales | IgA totales inutiles", "F Anti-transglutaminase IgA fiables | Anti-transglutaminase IgA faussement négatifs")))
C(Carte("dch-e3-coel1", "285-18", "complications", "Maladie cœliaque : complications osseuses", "multiple", 2,
    "Maladie cœliaque : complications non tumorales ?",
    ["Ostéoporose", "Hyposplénisme", "Infertilité"],
    ["Intestin", "Gluten"],
    "Complications",
    "Complications de la maladie cœliaque : ostéopénie/ostéoporose (ostéodensitométrie), anémie carentielle, hyposplénisme, infertilité, sprue réfractaire, lymphome T, adénocarcinome du grêle ; surveillance : régime sans gluten (observance), sérologie à 6 et 12 mois puis annuelle, densitométrie.",
    ESSCD, saisie=multiple("+Ostéoporose", "+Hyposplénisme", "+Infertilité", "Cirrhose biliaire", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("dch-i3-bil1", "285-08", "biologie", "Diarrhée chronique : bilan initial", "multiple", 2,
    "Diarrhée depuis 2 mois : dosages et tests de selles à prescrire ?",
    ["Ferritine et vitamine B12", "Anticorps anti-transglutaminase", "Calprotectine fécale"],
    ["Intestin", "Selles"],
    "Bilan",
    "Diarrhée chronique : examens biologiques systématiques (NFS, CRP, ionogramme, albumine, ferritine, vitamine B12, folates, TSH, anticorps anti-transglutaminase) ; calprotectine fécale (oriente vers une cause lésionnelle) ; examen parasitologique des selles selon le contexte ; iléocoloscopie avec biopsies étagées ; gastroscopie avec biopsies duodénales selon l’orientation.",
    CDU, saisie=multiple("+Ferritine et vitamine B12", "+Anticorps anti-transglutaminase", "+Calprotectine fécale", "Lipasémie", "Troponine")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dch-j3-str1", "285-09", "biologie", "Diarrhée chronique : exploration", "truefalse", 2,
    "Exploration d’une diarrhée chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intestin", "Selles"],
    "Stratégie",
    "Stratégie : 1) interrogatoire et examen ; 2) bilan biologique de première intention (NFS, CRP, ionogramme, TSH, sérologie cœliaque, calprotectine) ; 3) iléocoloscopie avec biopsies étagées même si la muqueuse paraît normale (colite microscopique) ; endoscopies indiquées d’emblée si signes d’alarme ; puis imagerie du grêle (entéro-IRM), test respiratoire, dosages hormonaux ; le syndrome de l’intestin irritable reste un diagnostic d’élimination.",
    CDU, saisie=vrai_faux("V Biopsies étagées même si muqueuse normale | Biopsies seulement si muqueuse anormale", "V Endoscopie d’emblée si signes d’alarme | Endoscopie différée malgré des signes d’alarme", "F Intestin irritable : diagnostic de première intention | Intestin irritable : diagnostic d’élimination")))
C(Carte("dch-j3-mec1", "285-05", "mecanismes", "Diarrhée chronique : mécanismes", "match", 3,
    "Associer chaque mécanisme de diarrhée à son indice",
    ["Appariement"],
    ["Intestin", "Selles"],
    "Mécanismes",
    "Cinq mécanismes : osmotique (soluté non absorbable, trou osmotique élevé > 50, cède au jeûne), sécrétoire (sécrétion hydro-électrolytique, trou osmotique faible, persiste au jeûne), malabsorption (stéatorrhée), motrice (accélération du transit), lésionnelle (sang, glaires).",
    CDU, saisie=appariement(("Osmotique", "Trou osmotique élevé"), ("Sécrétoire", "Persiste au jeûne"), ("Motrice", "Accélération du transit"), ("Malabsorption", "Stéatorrhée"))))
C(Carte("dch-j3-osm1", "285-11", "etiologies", "Diarrhée osmotique : causes", "truefalse", 2,
    "Diarrhée osmotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Sucre"],
    "Osmotique",
    "Diarrhée osmotique liée à un soluté non absorbable : lactose (déficit en lactase), sorbitol des chewing-gums et produits « sans sucre », laxatifs osmotiques, magnésium ; trou osmotique fécal > 125 mOsm/kg ; elle cède au jeûne ; diagnostic par l’interrogatoire, l’épreuve d’éviction, éventuellement le test respiratoire à l’hydrogène.",
    CDU, saisie=vrai_faux("V Cède au jeûne | Persiste au jeûne", "V Sorbitol des produits sans sucre en cause | Sorbitol sans effet sur les selles", "F Trou osmotique fécal bas | Trou osmotique fécal élevé")))
C(Carte("dch-j3-coel1", "285-14", "signes", "Maladie cœliaque : signes", "multiple", 2,
    "Maladie cœliaque : manifestations possibles ?",
    ["Cassure de la courbe pondérale", "Hypertransaminasémie isolée", "Vésicules prurigineuses des faces d’extension"],
    ["Gluten", "Intestin"],
    "Cœliaque",
    "Forme classique : diarrhée de malabsorption, amaigrissement, chez l’enfant cassure de la courbe pondérale ; formes pauci-symptomatiques fréquentes : anémie par carence en fer ou en folates, hypertransaminasémie isolée, ostéopénie, aphtose, dermatite herpétiforme (vésicules prurigineuses des faces d’extension), infertilité, fausses couches.",
    CDU, saisie=multiple("+Cassure de la courbe pondérale", "+Hypertransaminasémie isolée", "+Vésicules prurigineuses des faces d’extension", "Hypercalcémie", "Hyperthyroïdie")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("dch-k3-med1", "285-07", "medicaments", "Diarrhée chronique médicamenteuse", "multiple", 2,
    "Diarrhée chronique : médicaments fréquemment en cause ?",
    ["Metformine", "Mycophénolate", "Inhibiteurs de points de contrôle immunitaire"],
    ["Selles", "Médicament"],
    "Iatrogène",
    "Toujours chercher un médicament introduit dans les mois précédents : laxatifs (dont prise cachée), magnésium, metformine, antibiotiques, colchicine, mycophénolate, inhibiteurs de points de contrôle immunitaire (colite) ; IPP, AINS, sertraline : colites microscopiques ; olmésartan : entéropathie avec atrophie villositaire.",
    CDU, saisie=multiple("+Metformine", "+Mycophénolate", "+Inhibiteurs de points de contrôle immunitaire", "Lopéramide", "Codéine")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("dch-n3-exa1", "285-08", "biologie", "Diarrhée chronique : 1re intention", "multiple", 2,
    "Diarrhée depuis plus de 4 semaines : bilan sanguin initial ?",
    ["Anticorps anti-transglutaminase IgA", "TSH", "Hémogramme et CRP", "Ferritine"],
    ["Selles", "Bilan"],
    "Première intention",
    "Examens biologiques systématiques de première intention : hémogramme, CRP, ionogramme, albumine, ferritine, folates, B12, TSH, anticorps anti-transglutaminase IgA avec dosage des IgA totales ; la calprotectine fécale oriente vers une cause lésionnelle ; l’examen parasitologique des selles se fait selon le contexte ; puis iléocoloscopie avec biopsies étagées, gastroscopie avec biopsies duodénales selon l’orientation.",
    CDU, saisie=multiple("+Anticorps anti-transglutaminase IgA", "+TSH", "+Hémogramme et CRP", "+Ferritine", "Dosage de la gastrinémie d’emblée", "Dosage de la chromogranine A")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("dch-p3-ord1", "285-08", "prises-en-charge", "Diarrhée chronique : démarche", "order", 2,
    "Diarrhée chronique : ordre de la démarche d’exploration",
    ["Ordre"],
    ["Selles", "Bilan"],
    "Démarche",
    "Diarrhée chronique : examens biologiques systématiques de première intention (hémogramme, CRP, ionogramme, albumine, ferritine, B12, folates, TSH, anticorps anti-transglutaminase IgA) ; puis calprotectine fécale qui oriente vers une cause lésionnelle, examen parasitologique des selles selon le contexte ; puis endoscopies avec biopsies selon l’orientation (gastroscopie avec biopsies duodénales, iléocoloscopie avec biopsies étagées).",
    CDU, saisie=ordre("Biologie systématique de première intention", "Calprotectine fécale", "Endoscopies avec biopsies selon l’orientation")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("dch-ov1-lact", "285-05", "maladies", "Troubles digestifs après le lait", "unique", 3,
    "Ballonnements et diarrhée après les produits laitiers, adulte d’origine asiatique : hypothèse ?",
    ["Intolérance au lactose"],
    ["Hypolactasie", "Diarrhée osmotique"],
    "Origine",
    "Intolérance au lactose : déficit en lactase (hypolactasie primaire de l’adulte, très fréquente en Asie, en Afrique et autour de la Méditerranée, ou secondaire à une atteinte du grêle) ; diarrhée osmotique, ballonnements et flatulences après ingestion de lait, disparaissant au jeûne ; test d’éviction ; fromages affinés et yaourts souvent tolérés.",
    CDU, saisie=unique("+Intolérance au lactose", "Maladie cœliaque", "Allergie aux protéines du lait", "Pancréatite chronique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-285-01", "285-06", "signes", "Diarrhée chronique", "unique", 5,
    "Diarrhée motrice : quel délai entre ingestion et selle au test au carmin ?",
    ["Moins de 8 heures"],
    ["Colorant rouge", "Hyperthyroïdie"],
    "Échéance",
    "Le carmin apparaît en moins de 8 h et disparaît en 24 h.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Moins de 8 heures", "Plus de 72 heures", "24 à 48 heures", "Exactement 36 heures")))
C(Carte("v70-285-02", "285-17", "medicaments", "Maladie cœliaque", "unique", 4,
    "Maladie cœliaque : quelles céréales supprimer ?",
    ["Blé, seigle, orge"],
    ["À vie", "Gluten"],
    "Traitement",
    "Riz, maïs, sarrasin et quinoa sont autorisés.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Blé, seigle, orge", "Riz, maïs, millet", "Sarrasin et quinoa", "Soja et lentilles")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-285-03", "285-12", "signes", "Malabsorption", "unique", 5,
    "Diarrhée par malabsorption : quel aspect des selles ?",
    ["Grasses et flottantes"],
    ["Amaigrissement", "Stéatorrhée"],
    "Sémiologie",
    "Stéatorrhée si > 7 g de graisses par jour.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Grasses et flottantes", "Dures et noires", "Sanglantes", "Liquides en eau de riz")))
C(Carte("v70-285-04", "285-12", "biologie", "Maldigestion", "unique", 6,
    "Suspicion d’insuffisance pancréatique exocrine : quel dosage dans les selles ?",
    ["Élastase fécale"],
    ["< 200 µg/g", "Pancréatite chronique"],
    "Biologie",
    "Traitement : extraits pancréatiques aux repas.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Élastase fécale", "Calprotectine", "Sang occulte", "Clairance de l’alpha-1-antitrypsine")))
C(Carte("v70-285-05", "285-12", "etiologies", "Malabsorption", "unique", 6,
    "Malabsorption après résection iléale : quelle vitamine manque ?",
    ["B12"],
    ["Dernière anse grêle", "Sels biliaires aussi"],
    "Nutrition",
    "La diarrhée aux sels biliaires répond à la colestyramine.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+B12", "B1", "B6", "K seule")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-285-06", "285-17", "medicaments", "Maladie cœliaque", "unique", 7,
    "Maladie cœliaque : quel vaccin rattraper en priorité ?",
    ["Pneumocoque"],
    ["Hyposplénisme", "Corps de Howell-Jolly"],
    "Vaccination",
    "Ostéodensitométrie et bilan carentiel complètent le suivi.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Pneumocoque", "Fièvre jaune", "Choléra", "Typhoïde")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-285-07", "285-06", "signes", "Diarrhée chronique", "unique", 7,
    "Diarrhée chronique : quelle origine si selles huileuses et flottantes ?",
    ["Malabsorption"],
    ["Amaigrissement", "Test à l’élastase"],
    "Sémiologie",
    "Pancréas ou grêle.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Malabsorption", "Diarrhée motrice", "Côlon irritable", "Diarrhée factice")))
C(Carte("v70-285-08", "285-06", "signes", "Diarrhée chronique", "unique", 7,
    "Diarrhée chronique avec flush : quelle tumeur ?",
    ["Neuroendocrine"],
    ["Sérotonine, 5-HIAA", "Foie métastatique"],
    "Sémiologie",
    "Cœur droit à surveiller.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Neuroendocrine", "Lymphome gastrique", "Adénome colique", "GIST")))
C(Carte("v70-285-09", "285-06", "signes", "Diarrhée chronique", "unique", 7,
    "Diarrhée nocturne : quel caractère faut-il lui attribuer ?",
    ["Organique"],
    ["Réveille le patient", "Coloscopie"],
    "Sémiologie",
    "Le côlon irritable respecte la nuit.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Organique", "Fonctionnel", "Alimentaire", "Psychogène")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-285-10", "285-09", "biologie", "Diarrhée chronique", "unique", 7,
    "Diarrhée exsudative : quel test confirme la fuite protéique ?",
    ["Clairance de l’alpha-1-antitrypsine"],
    ["Hypoalbuminémie", "Œdèmes"],
    "Exploration",
    "Lymphangiectasies, Crohn.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Clairance de l’alpha-1-antitrypsine", "Test au xylose", "Test respiratoire", "Élastase")))
C(Carte("v70-285-11", "285-10", "biologie", "Diarrhée chronique", "unique", 7,
    "Diarrhée motrice : quel test confirme l’accélération du transit ?",
    ["Test au rouge carmin"],
    ["Colorant avalé", "Résultat positif avant 8 h"],
    "Exploration",
    "TSH, sérotonine ensuite.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Test au rouge carmin", "Test au lactose", "Test à la sueur", "Test de Schilling")))
C(Carte("v70-285-12", "285-10", "etiologies", "Diarrhée chronique", "unique", 7,
    "Diarrhée motrice et flushs : quelle tumeur ?",
    ["Tumeur neuroendocrine du grêle"],
    ["5-HIAA urinaires", "Métastases hépatiques"],
    "Étiologie",
    "Analogue de la somatostatine.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Tumeur neuroendocrine du grêle", "Insulinome", "Adénome villeux", "Lymphome")))
C(Carte("v70-285-13", "285-11", "etiologies", "Diarrhée chronique", "unique", 7,
    "Diarrhée après chewing-gums sans sucre : quel mécanisme ?",
    ["Osmotique"],
    ["Sorbitol, xylitol", "Cesse à l’arrêt"],
    "Étiologie",
    "Trou osmotique élevé.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Osmotique", "Sécrétoire", "Volumogénique", "Exsudative")))
C(Carte("v70-285-14", "285-15", "signes", "Maladie cœliaque", "unique", 7,
    "Coudes et genoux couverts de vésicules, régime sans gluten efficace : quelle maladie ?",
    ["Dermatite herpétiforme"],
    ["IgA granulaires", "Papilles dermiques"],
    "Sémiologie",
    "Dapsone et régime.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Dermatite herpétiforme", "Pemphigoïde", "Psoriasis", "Lichen")))
C(Carte("v70-285-15", "285-15", "biologie", "Maladie cœliaque", "unique", 7,
    "Anticorps anti-transglutaminase négatifs : quelle carence fausse le test ?",
    ["IgA"],
    ["Dosage pondéral associé", "Alors rechercher des IgG"],
    "Biologie",
    "2 à 3 % des cœliaques.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+IgA", "IgM", "Fer", "Complément")))
C(Carte("v70-285-16", "285-17", "complications", "Maladie cœliaque", "unique", 7,
    "Maladie cœliaque négligée : quel lymphome craindre ?",
    ["Lymphome T intestinal"],
    ["Sprue réfractaire", "Amaigrissement"],
    "Complication",
    "Adénocarcinome du grêle aussi.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Lymphome T intestinal", "Folliculaire", "Hodgkin", "Lymphome du MALT")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-285-17", "285-07", "etiologies", "Diarrhée chronique", "unique", 7,
    "Anti-inflammatoire, IPP, sertraline et diarrhée hydrique après 60 ans : quelle colite ?",
    ["Colite microscopique"],
    ["Coloscopie macroscopiquement normale", "Biopsies"],
    "Étiologie",
    "Budésonide.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Colite microscopique", "Colite pseudomembraneuse", "Crohn", "RCH")))
C(Carte("v70-285-18", "285-18", "complications", "Maladie cœliaque", "unique", 7,
    "Cœliaque sous régime strict, rechute de diarrhée et amaigrissement : quelle tumeur ?",
    ["Lymphome T du grêle"],
    ["Sprue réfractaire", "Capsule, entéro-IRM"],
    "Complication",
    "Écart de régime d’abord.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Lymphome T du grêle", "Adénome du côlon", "Mélanome", "Tumeur carcinoïde")))
C(Carte("v71-285-01", "285-17", "prises-en-charge", "Régime sans gluten", "unique", 3,
    "Maladie cœliaque : combien de temps suivre le régime sans gluten ?",
    ["À vie"],
    ["Prévention du lymphome", "Même sans symptôme"],
    "Durée",
    "L’intolérance ne guérit pas. La reprise du gluten fait rechuter les lésions, parfois sans symptôme.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+À vie", "6 mois", "2 ans", "Jusqu’à la puberté")))
C(Carte("v71-285-02", "285-17", "imagerie", "Os et maladie cœliaque", "unique", 6,
    "Maladie cœliaque de l’adulte : quel examen osseux au diagnostic ?",
    ["Ostéodensitométrie"],
    ["Malabsorption du calcium", "Vitamine D"],
    "Examen",
    "L’ostéoporose est fréquente et s’améliore avec le régime. On dose aussi la vitamine D.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Ostéodensitométrie", "Scintigraphie osseuse", "Radiographie du crâne", "IRM du rachis")))
C(Carte("v71-285-03", "285-17", "medicaments", "Céréales du régime", "unique", 3,
    "Gluten : quelles céréales en contiennent ?",
    ["Blé, seigle, orge"],
    ["Épeautre aussi", "Pain, pâtes, bière"],
    "Céréales",
    "Riz, maïs et sarrasin sont permis. L’avoine pure est souvent tolérée.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Blé, seigle, orge", "Riz, maïs, sarrasin", "Maïs, millet, quinoa", "Riz, sorgho, teff")))
C(Carte("v71-285-04", "285-17", "prises-en-charge", "Rate paresseuse", "unique", 7,
    "Maladie cœliaque : à cause de l’hyposplénisme, contre quel germe vacciner ?",
    ["Pneumocoque"],
    ["Bactérie encapsulée", "Méningocoque aussi"],
    "Germe",
    "La rate fonctionne mal chez une partie des patients, d’où un risque de sepsis.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Pneumocoque", "Rotavirus", "Bacille de Koch", "Papillomavirus")))
C(Carte("v71-285-05", "285-17", "complications", "Cancer de l’intestin grêle", "unique", 7,
    "Sprue réfractaire : quelle tumeur maligne redouter ?",
    ["Lymphome T intestinal"],
    ["Reprise de la diarrhée malgré le régime", "Amaigrissement"],
    "Lymphome",
    "La sprue réfractaire peut le précéder. L’adénocarcinome du grêle est l’autre cancer.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Lymphome T intestinal", "Lymphome de Burkitt", "Lymphome du MALT gastrique", "Maladie de Hodgkin")))
C(Carte("v71-285-06", "285-17", "medicaments", "Durée du régime", "unique", 2,
    "Un patient cœliaque guéri peut-il un jour remanger du pain ordinaire ?",
    ["Non, régime à vie"],
    ["Villosités à nouveau détruites", "Même sans symptôme"],
    "Réponse",
    "La muqueuse se détruit de nouveau, parfois sans aucun signe.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Non, régime à vie", "Oui, après 1 an", "Oui, après 5 ans", "Oui, à la ménopause")))
C(Carte("v71-285-07", "285-17", "imagerie", "Os du cœliaque", "unique", 5,
    "Quel examen mesure la perte osseuse d’un adulte cœliaque ?",
    ["Ostéodensitométrie"],
    ["Calcium mal absorbé", "Vitamine D"],
    "Examen",
    "Le régime améliore la densité osseuse, surtout la première année.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Ostéodensitométrie", "Scintigraphie osseuse", "IRM du bassin", "Radiographie du crâne")))
C(Carte("v71-285-08", "285-12", "signes", "Des selles qui collent", "unique", 1,
    "Pancréatite chronique : que raconte le patient sur ses selles ?",
    ["Grasses et flottantes"],
    ["Stéatorrhée", "Amaigrissement"],
    "Aspect",
    "Elles laissent une trace huileuse dans la cuvette.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Grasses et flottantes", "Noires et collantes", "Rouges et glaireuses", "Dures et en billes")))
C(Carte("v71-285-09", "285-12", "biologie", "Une enzyme qui résiste", "unique", 2,
    "Diabète et stéatorrhée chez un alcoolique : quel dosage simple explore le pancréas ?",
    ["Élastase fécale"],
    ["Moins de 200 µg/g", "Un échantillon suffit"],
    "Dosage",
    "Elle n’est pas modifiée par les enzymes prises en gélules.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Élastase fécale", "Calprotectine fécale", "Lipasémie", "Amylasurie")))
C(Carte("v71-285-10", "285-12", "complications", "Sans les derniers mètres de grêle", "unique", 2,
    "Crohn opéré de 80 cm d’iléon : quel déficit vitaminique prévenir ?",
    ["B12"],
    ["Injections à vie", "Anémie macrocytaire"],
    "Vitamine",
    "Elle est absorbée uniquement à cet endroit.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+B12", "B1", "C", "B9")))
C(Carte("v71-285-11", "285-11", "mecanismes", "Le sucre qui appelle l’eau", "unique", 2,
    "Lactose non digéré ou sorbitol : par quel mécanisme donnent-ils la diarrhée ?",
    ["Osmotique"],
    ["Cesse à jeun", "Trou anionique fécal élevé"],
    "Mécanisme",
    "Elle cesse quand le patient ne mange plus.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Osmotique", "Sécrétoire", "Motrice", "Exsudative")))
C(Carte("v71-285-12", "285-07", "maladies", "Normale à l’œil nu", "unique", 2,
    "Diarrhée aqueuse, coloscopie d’aspect normal, biopsies anormales : quel diagnostic ?",
    ["Colite microscopique"],
    ["Budésonide", "Biopsies étagées"],
    "Diagnostic",
    "Le budésonide est très efficace.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Colite microscopique", "Colite pseudomembraneuse", "Colopathie fonctionnelle", "Diverticulite")))
C(Carte("v71-285-13", "285-06", "signes", "La chasse d’eau ne suffit pas", "unique", 1,
    "Selles grasses, collantes, difficiles à évacuer et maigreur : quelle origine ?",
    ["Malabsorption"],
    ["Stéatorrhée", "Élastase fécale"],
    "Origine",
    "La stéatorrhée dépasse alors 7 g par jour.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Malabsorption", "Sécrétion de VIP", "Accélération du transit", "Fausse diarrhée")))
C(Carte("v71-285-14", "285-06", "maladies", "Rougeurs après le fromage", "unique", 2,
    "Visage qui rougit, selles liquides, foie nodulaire : quelle famille de tumeur ?",
    ["Neuroendocrine"],
    ["5-HIAA urinaires", "Iléon"],
    "Tumeur",
    "Le dosage des 5-HIAA urinaires l’affirme.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Neuroendocrine", "Stromale", "Lymphomateuse", "Épidermoïde")))
C(Carte("v71-285-15", "285-06", "signes", "Réveillé par l’envie", "unique", 1,
    "Diarrhée qui tire du sommeil : est-elle fonctionnelle ou autre ?",
    ["Organique"],
    ["Coloscopie", "Contre un SII"],
    "Caractère",
    "L’intestin irritable laisse dormir.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Organique", "Psychogène", "Liée au stress", "Feinte")))
C(Carte("v71-285-16", "285-06", "biologie", "La couleur au chronomètre", "unique", 2,
    "Repas marqué au carmin : quel temps d’apparition signe un transit accéléré ?",
    ["Moins de 8 heures"],
    ["Hyperthyroïdie, SII", "Selles impérieuses"],
    "Délai",
    "Le ralentisseur du transit est alors efficace.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Moins de 8 heures", "Plus de 48 heures", "Plus de 24 heures", "Trois jours")))
C(Carte("v71-285-17", "285-09", "biologie", "Une protéine qui ne se digère pas", "unique", 3,
    "Œdèmes et albumine basse sans protéinurie : comment prouver la perte dans les selles ?",
    ["Clairance de l’alpha-1-antitrypsine"],
    ["Selles des 24 heures et sang", "Maladie de Waldmann"],
    "Test",
    "Il compare le taux des selles à celui du sang.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Clairance de l’alpha-1-antitrypsine", "Dosage de l’élastase fécale", "Test au D-xylose", "Calprotectine fécale")))
C(Carte("v71-285-18", "285-15", "signes", "La peau aussi dit non au gluten", "unique", 3,
    "IgA granuleuses au sommet des papilles dermiques, prurit intense des coudes : quelle maladie ?",
    ["Dermatite herpétiforme"],
    ["Dapsone", "Atrophie villeuse fréquente"],
    "Maladie",
    "La dapsone calme le prurit en quelques jours.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Dermatite herpétiforme", "Pemphigus vulgaire", "Pemphigoïde bulleuse", "Dermatite séborrhéique")))
C(Carte("v71-285-19", "285-15", "biologie", "Surtout utile quand il est négatif", "unique", 3,
    "Ni DQ2 ni DQ8 chez un patient déjà au régime : que permet ce résultat ?",
    ["Exclure le diagnostic"],
    ["Valeur prédictive négative proche de 100 %", "Un tiers de porteurs sains"],
    "Intérêt",
    "Un tiers de la population porte ces groupes sans être malade.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Exclure le diagnostic", "Affirmer la maladie", "Doser le gluten caché", "Prédire un lymphome")))
C(Carte("v71-285-20", "285-17", "prises-en-charge", "Une bouchée de trop", "unique", 2,
    "Régime sans gluten : quelle est la première cause d’échec ?",
    ["Une mauvaise observance"],
    ["Diététicien", "Anticorps persistants"],
    "Cause",
    "Les écarts sont souvent involontaires.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Une mauvaise observance", "Une allergie au riz", "Une résistance génétique", "Un excès de lait")))
C(Carte("v71-285-21", "285-17", "complications", "Deux ans après", "unique", 2,
    "Régime sans gluten bien suivi : que montrent les biopsies de contrôle ?",
    ["Une repousse villositaire"],
    ["Biopsies", "Un à deux ans"],
    "Bénéfice",
    "La densité osseuse s’améliore également.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Une repousse villositaire", "Une hypertrophie colique", "Un raccourcissement du grêle", "Une sécrétion acide accrue")))
C(Carte("v71-285-22", "285-10", "biologie", "Une gélule colorée", "unique", 7,
    "Transit trop rapide : quel test simple le mesure à la maison ?",
    ["Test au rouge carmin"],
    ["Première selle colorée", "Moins de huit heures"],
    "Test",
    "Le ralentisseur corrige l’accélération, pas la malabsorption.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Test au rouge carmin", "Test à la sécrétine", "Test de Schilling", "Scotch-test")))
C(Carte("v71-285-23", "285-10", "etiologies", "Des joues rouges et des urgences", "unique", 7,
    "Bouffées de chaleur, valve tricuspide épaissie, selles motrices : quelle tumeur ?",
    ["Tumeur neuroendocrine du grêle"],
    ["5-HIAA urinaires", "Métastases hépatiques"],
    "Tumeur",
    "Les flushs signent presque toujours des métastases du foie.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 285 Diarrhée chronique", "https://www.snfge.org"), saisie=unique("+Tumeur neuroendocrine du grêle", "Phéochromocytome", "Insulinome", "Lymphome gastrique")))
C(Carte("v71-285-24", "285-03", "medicaments", "Un paquet à trier", "unique", 5,
    "Maladie cœliaque : quels aliments autorisés remplacent le blé ?",
    ["Riz, maïs, pomme de terre"],
    ["Farine pour galettes", "Logo épi barré"],
    "Aliment",
    "L’avoine n’est admise que si elle est pure.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Riz, maïs, pomme de terre", "Orge, seigle, épeautre", "Boulgour, semoule, kamut", "Malt, son, chapelure")))
C(Carte("v71-285-25", "285-03", "medicaments", "Ne rien changer à table", "unique", 5,
    "Éviction du gluten : à quel moment du parcours cœliaque la commencer ?",
    ["Après le diagnostic histologique"],
    ["Anticorps faussement négatifs sinon", "Atrophie qui guérit"],
    "Moment",
    "Il faut parfois réintroduire le gluten avant l’endoscopie.",
    ("Al-Toma A et al. European Society for the Study of Coeliac Disease guideline for adults. United European Gastroenterol J 2019;7:583-613", "https://doi.org/10.1177/2050640619844125"), saisie=unique("+Après le diagnostic histologique", "Dès le premier rendez-vous", "Avant la prise de sang", "Entre sérologie et endoscopie")))
