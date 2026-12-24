"""Item 316 · Syndromes myélodysplasiques."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFH = ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net")
OMS = ("Khoury JD et al. The 5th edition of the WHO Classification of Haematolymphoid Tumours: myeloid neoplasms. Leukemia 2022;36:1703-19", "https://doi.org/10.1038/s41375-022-01613-1")

LOT = Lot(items=[316], theme={316: "hemato"}, icone={316: "droplet"}, etiquette={316: "Myélodysplasies"})
C = LOT.cartes.append

C(Carte("smdy-definition", "316-01", "maladies", "Définition d’un syndrome myélodysplasique", "truefalse", 1,
    "Syndrome myélodysplasique : vrai ou faux ?",
    ["Hémopathie clonale, hématopoïèse inefficace"],
    ["Moelle riche", "Clonal"],
    "Définition",
    "Les syndromes myélodysplasiques (SMD) sont des hémopathies myéloïdes clonales de la cellule souche hématopoïétique, caractérisées par une hématopoïèse inefficace (moelle riche contrastant avec des cytopénies périphériques), des anomalies morphologiques (dysmyélopoïèse) et un risque d’évolution vers une leucémie aiguë myéloïde. Maladie du sujet âgé (âge médian ≈ 70-75 ans), légère prédominance masculine.",
    SFH, saisie=vrai_faux("V C’est une hémopathie clonale | Ce n’est pas une hémopathie clonale", "V La moelle est souvent riche", "V Il peut évoluer en leucémie aiguë | Il n’évolue pas en leucémie aiguë", "F La moelle est habituellement pauvre", "F C’est une maladie de l’enfant | C’est une maladie du sujet âgé")))
C(Carte("smdy-etiologies", "316-02", "etiologies", "Étiologies des SMD", "multi", 2,
    "Facteurs favorisant un syndrome myélodysplasique ?",
    ["Âge, chimiothérapie, radiothérapie, benzène"],
    ["Secondaire", "Toxique"],
    "Étiologies",
    "Le plus souvent primitif, lié au vieillissement (accumulation de mutations, hématopoïèse clonale). SMD secondaires (≈ 10-20 %, pronostic plus sombre) : chimiothérapie antérieure (agents alkylants, inhibiteurs de topo-isomérase II), radiothérapie, exposition au benzène, tabac ; prédispositions constitutionnelles (anémie de Fanconi, mutations germinales de GATA2, RUNX1, DDX41).",
    SFH, saisie=multiple("+Âge avancé", "+Chimiothérapie par agents alkylants", "+Exposition au benzène", "+Radiothérapie antérieure", "Carence en vitamine B12", "Infection à Helicobacter pylori")))
C(Carte("smdy-hemogramme", "316-03", "biologie", "Anomalies de l’hémogramme", "multi", 1,
    "Anomalies de l’hémogramme évocatrices d’un SMD ?",
    ["Anémie macrocytaire arégénérative, cytopénies"],
    ["VGM", "Frottis"],
    "Hémogramme",
    "Anémie (la cytopénie la plus fréquente, souvent isolée au début), macrocytaire ou normocytaire, arégénérative (réticulocytes bas), associée ou non à une neutropénie et une thrombopénie. Au frottis : polynucléaires dégranulés, anomalies de segmentation (pseudo-Pelger-Huët), plaquettes géantes, parfois quelques blastes ; monocytose dans les formes frontières (LMMC). Toute anémie macrocytaire arégénérative du sujet âgé sans carence doit faire évoquer un SMD.",
    SFH, saisie=multiple("+Anémie macrocytaire", "+Réticulocytes bas", "+Polynucléaires dégranulés", "+Thrombopénie possible", "Hyperréticulocytose", "Polyglobulie")))
C(Carte("smdy-myelogramme", "316-04", "biologie", "Anomalies du myélogramme", "multi", 2,
    "Myélogramme d’un syndrome myélodysplasique ?",
    ["Moelle riche, dysplasie, blastes < 20 %"],
    ["Cytogénétique", "Perls"],
    "Myélogramme",
    "Le myélogramme est indispensable : moelle de richesse normale ou augmentée, signes de dysplasie (≥ 10 % de cellules dysplasiques dans au moins une lignée), blastes < 20 % (sinon leucémie aiguë), sidéroblastes en couronne à la coloration de Perls (≥ 15 %, ou ≥ 5 % avec mutation de SF3B1). Caryotype médullaire (del(5q), monosomie 7, trisomie 8, caryotype complexe) et biologie moléculaire, essentiels au pronostic. Divergence : la classification ICC 2022 crée une catégorie SMD/LAM entre 10 et 19 % de blastes, l’OMS 2022 garde le seuil de 20 % pour la leucémie aiguë (FAB : 30 %).",
    OMS, saisie=multiple("+Moelle riche", "+Dysplasie d’au moins une lignée", "+Blastes inférieurs à 20 %", "+Caryotype médullaire", "Moelle aplasique", "Plus de 30 % de blastes")))
C(Carte("smdy-differentiel", "316-05", "biologie", "Bilan du diagnostic différentiel", "multi", 1,
    "Bilan pour éliminer une autre cause de cytopénie macrocytaire ?",
    ["B12, folates, TSH, bilan hépatique, alcool"],
    ["Carence", "Médicaments"],
    "Différentiel",
    "Avant de retenir un SMD : réticulocytes, vitamine B12 et folates, ferritine et bilan martial, TSH, bilan hépatique (alcool, hépatopathie), créatinine, LDH et haptoglobine (hémolyse), sérologie VIH, cuivre (carence, chirurgie bariatrique), électrophorèse des protéines (myélome), recherche de médicaments myélotoxiques ou macrocytaires (méthotrexate, hydroxyurée, antirétroviraux, azathioprine). Une dysplasie peut être réactionnelle (carence, alcool, chimiothérapie récente).",
    SFH, saisie=multiple("+Dosage de la vitamine B12 et des folates", "+TSH", "+Recherche d’une consommation d’alcool", "+Réticulocytes", "Dosage de la PSA", "Sérologie de la toxoplasmose")))
C(Carte("smdy-evolution", "316-06", "complications", "Profil évolutif", "multi", 3,
    "Évolution des syndromes myélodysplasiques ?",
    ["Aggravation des cytopénies, transformation en LAM"],
    ["IPSS-R", "Transfusions"],
    "Évolution",
    "Évolution : aggravation progressive des cytopénies (dépendance transfusionnelle et surcharge martiale, infections, hémorragies) et transformation en leucémie aiguë myéloïde (≈ 25-30 % des patients), de pronostic sombre. Pronostic évalué par l’IPSS-R (blastes médullaires, caryotype, profondeur des cytopénies) ou l’IPSS-M (avec mutations) : SMD de bas risque (traitement de l’anémie : agents stimulant l’érythropoïèse, transfusions, lénalidomide si del(5q), luspatercept) ou de haut risque (azacitidine, allogreffe chez le sujet éligible, seul traitement curatif).",
    SFH, saisie=multiple("+Transformation en leucémie aiguë myéloïde", "+Surcharge martiale post-transfusionnelle", "+Infections liées à la neutropénie", "+Pronostic évalué par l’IPSS-R", "Guérison spontanée fréquente", "Évolution vers une leucémie lymphoïde chronique")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "smdy-definition": "edn-316-01-v58",
    "smdy-etiologies": "lot-316-02",
    "smdy-hemogramme": "lot-316-03",
    "smdy-myelogramme": "lot-316-04",
    "smdy-differentiel": "lot-316-05",
    "smdy-evolution": "lot-316-06"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("smdy-v-nfs", "316-03", "biologie", "Hémogramme d’un SMD", "single", 6,
    "Sujet âgé, anémie macrocytaire arégénérative, B12 et folates normaux : diagnostic ?",
    ["Syndrome myélodysplasique"],
    ["Myélogramme", "Dysplasie", "Sujet âgé"],
    "Moelle inefficace",
    "SMD : anémie macrocytaire (ou normocytaire) arégénérative, souvent associée à d’autres cytopénies (neutropénie, thrombopénie), chez le sujet âgé. Diagnostic au myélogramme (dysplasie, blastes < 20 %) avec caryotype médullaire.",
    SFH, saisie=unique("+Syndrome myélodysplasique", "Anémie ferriprive par saignement", "Hémolyse auto-immune", "Thalassémie mineure")))
C(Carte("smdy-v-ddx", "316-05", "biologie", "Diagnostic différentiel d’un SMD", "truefalse", 6,
    "Cytopénie macrocytaire, bilan avant d’évoquer un SMD : vrai ou faux ?",
    ["B12, folates, TSH, foie, alcool"],
    ["Vitamines", "Thyroïde", "Toxiques"],
    "Éliminer",
    "Avant de retenir un SMD, éliminer les autres causes de macrocytose ou de cytopénie : carence en B12 ou folates, alcool, hépatopathie, hypothyroïdie, médicaments (méthotrexate, hydroxyurée), infections (VIH), cuivre ; réticulocytes pour l’hémolyse.",
    SFH, saisie=vrai_faux("V Une carence en B12 doit être éliminée | Une carence en B12 est sans intérêt",
                          "V L’alcool peut donner une macrocytose | L’alcool ne donne pas de macrocytose",
                          "F Le méthotrexate n’agit pas sur l’hémogramme | Le méthotrexate peut causer une macrocytose")))
C(Carte("smdy-v-def", "316-01", "maladies", "Définition des SMD", "single", 6,
    "Syndrome myélodysplasique : évolution redoutée ?",
    ["Leucémie aiguë myéloïde"],
    ["Blastes", "Transformation", "Clone"],
    "Hémopathie clonale",
    "SMD : hémopathies clonales de la cellule souche avec hématopoïèse inefficace (cytopénies malgré une moelle riche) et dysplasie, exposant à la transformation en leucémie aiguë myéloïde. Pronostic évalué par l’IPSS-R.",
    OMS, saisie=unique("+Leucémie aiguë myéloïde", "Myélome multiple", "Lymphome de Hodgkin classique", "Aplasie médullaire")))
C(Carte("smdy-w-nfs", "316-03", "biologie", "Hémogramme", "single", 6,
    "Syndrome myélodysplasique : anomalie de l’hémogramme la plus fréquente ?",
    ["Anémie macrocytaire arégénérative"],
    ["VGM élevé", "Réticulocytes bas", "Sujet âgé"],
    "Anomalie typique",
    "SMD : cytopénies (anémie macrocytaire ou normocytaire arégénérative la plus fréquente, neutropénie, thrombopénie), anomalies morphologiques sur le frottis (dysgranulopoïèse : polynucléaires dégranulés, pseudo-Pelger). Diagnostic au myélogramme (dysmyélopoïèse, blastes, sidéroblastes) et caryotype.",
    SFH, saisie=unique("+Anémie macrocytaire arégénérative", "Polyglobulie", "Hyperleucocytose", "Thrombocytose isolée supérieure à 600 G/L")))
C(Carte("smdy-w-diff", "316-05", "biologie", "Diagnostic différentiel", "single", 6,
    "Anémie macrocytaire : dosages à faire avant d’évoquer un SMD ?",
    ["Vitamine B12 et folates"],
    ["Carence", "Mégaloblastique", "Éliminer"],
    "Cause curable",
    "Avant d’évoquer un SMD devant une cytopénie macrocytaire : éliminer carence en vitamine B12 et folates, alcool, hypothyroïdie, hépatopathie, médicaments (méthotrexate, hydroxyurée), réticulocytose ; TSH, bilan hépatique, réticulocytes.",
    SFH, saisie=unique("+Vitamine B12 et folates", "Ferritine sans autre dosage", "Troponine", "Électrophorèse de l’hémoglobine")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("smdy-z-hg1", "316-03", "biologie", "Frottis du SMD", "multi", 5,
    "Syndrome myélodysplasique : anomalies morphologiques sur le frottis ?",
    ["Pseudo-Pelger-Huët", "Plaquettes géantes", "Quelques blastes"],
    ["Segmentation", "Taille", "Cellules immatures"],
    "Frottis",
    "Le frottis montre des anomalies morphologiques : polynucléaires hyposegmentés (pseudo-Pelger-Huët) et dégranulés, plaquettes géantes, parfois quelques blastes ; l’anémie macrocytaire arégénérative est souvent isolée au début.",
    SFH, saisie=multiple("+Pseudo-Pelger-Huët", "+Plaquettes géantes", "+Quelques blastes", "Corps de Howell-Jolly", "Hématies en cible")))
C(Carte("smdy-z-hg2", "316-03", "biologie", "Cytopénies", "truefalse", 5,
    "Hémogramme d’un syndrome myélodysplasique : vrai ou faux ?",
    ["Vrai"],
    ["Réticulocytes", "Volume", "Lignées"],
    "Hémogramme",
    "L’anémie est macrocytaire (ou normocytaire), arégénérative, souvent isolée au début ; neutropénie et thrombopénie peuvent s’associer (bi- ou pancytopénie).",
    SFH, saisie=vrai_faux("V L’anémie est arégénérative | L’anémie est fortement régénérative",
                          "V L’anémie peut être isolée au début | L’anémie s’accompagne d’emblée d’une hyperleucocytose",
                          "V Une thrombopénie peut s’associer | Une thrombocytose massive est la règle")))
C(Carte("smdy-z-hg3", "316-03", "biologie", "Avant de conclure", "single", 5,
    "Anémie macrocytaire arégénérative du sujet âgé : dosages à faire avant d’évoquer un SMD ?",
    ["B12 et folates"],
    ["Carence", "Vitamines", "Alcool"],
    "Différentiel",
    "Avant d’évoquer un SMD, on élimine une carence en vitamine B12 ou en folates, un alcoolisme, une hypothyroïdie ou une cause médicamenteuse ; le myélogramme confirme le SMD.",
    SFH, saisie=unique("+B12 et folates", "Troponine et BNP", "Lipase et amylase", "PSA et CA 19-9")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("smdy-h-def1", "316-01", "maladies", "SMD : moelle", "single", 5,
    "Syndrome myélodysplasique : aspect habituel du myélogramme ?",
    ["Moelle riche et dysplasique"],
    ["Cytopénies", "Clonal"],
    "Définition",
    "SMD : hémopathie myéloïde clonale du sujet âgé (âge médian ≈ 70-75 ans) avec hématopoïèse inefficace : moelle riche et dysplasique contrastant avec des cytopénies périphériques (anémie macrocytaire arégénérative surtout) ; évolution possible vers une LAM.",
    SFH, saisie=unique("+Moelle riche et dysplasique", "Moelle pauvre et graisseuse", "Moelle envahie de lymphocytes", "Moelle fibreuse inaspirable")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("smdy-g-dif1", "316-05", "etiologies", "SMD : dysplasie réactionnelle", "multi", 5,
    "Causes de dysplasie médullaire réactionnelle à éliminer avant un SMD ?",
    ["Carence en B12 ou folates", "Alcool", "Médicament myélotoxique"],
    ["Macrocytose", "Clonalité"],
    "Différentiel",
    "Avant de retenir un SMD : vitamine B12, folates, TSH, bilan hépatique, alcool, recherche de médicaments myélotoxiques (méthotrexate, chimiothérapie), VIH, cuivre ; une dysplasie peut être réactionnelle.",
    SFH, saisie=multiple("+Carence en B12 ou folates", "+Alcool", "+Médicament myélotoxique", "Carence martiale isolée", "Thalassémie mineure")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("smdy-e-perls1", "316-04", "biologie", "Sidéroblastes en couronne", "single", 5,
    "Myélogramme d’un SMD : coloration montrant les sidéroblastes en couronne ?",
    ["Perls"],
    ["Fer", "Mitochondries", "Érythroblastes"],
    "Coloration",
    "Myélogramme d’un SMD : moelle riche, dysplasie, blastes < 20 % ; sidéroblastes en couronne à la coloration de Perls ; l’OMS 2022 garde le seuil de 20 % pour la leucémie aiguë, l’ICC 2022 crée une catégorie SMD/LAM entre 10 et 19 %.",
    SFH, saisie=unique("+Perls", "May-Grünwald-Giemsa", "Ziehl-Neelsen", "Gram")))
C(Carte("smdy-e-oms1", "316-04", "seuils", "SMD et LAM : seuil", "single", 5,
    "Classification OMS 2022 : seuil de blastes médullaires définissant la leucémie aiguë ?",
    ["20 %"],
    ["Myélogramme", "Frontière", "ICC"],
    "Seuil",
    "L’OMS 2022 garde le seuil de 20 % de blastes pour la leucémie aiguë ; l’ICC 2022 crée une catégorie SMD/LAM entre 10 et 19 %.",
    OMS, saisie=unique("+20 %", "5 %", "50 %", "2 %")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("smdy-m-eti1", "316-02", "etiologies", "Causes des SMD", "multiple", 5,
    "Étiologies des syndromes myélodysplasiques ?",
    ["Âge", "Chimiothérapie antérieure", "Radiothérapie", "Benzène"],
    ["Clonal", "Secondaire"],
    "Étiologies",
    "SMD primitifs surtout liés à l’âge (accumulation de mutations, hématopoïèse clonale) ; secondaires (≈ 10-20 %, pronostic plus sombre) : chimiothérapie (alkylants, inhibiteurs de topo-isomérase II), radiothérapie, benzène ; prédispositions (mutations germinales de GATA2, Fanconi).",
    SFH, saisie=multiple("+Âge", "+Chimiothérapie antérieure", "+Radiothérapie", "+Benzène", "Carence martiale", "Infection à EBV")))
C(Carte("smdy-m-eti2", "316-02", "seuils", "SMD secondaires", "single", 5,
    "Part des SMD secondaires à un traitement ?",
    ["≈ 10-20 %"],
    ["Iatrogène", "Pronostic"],
    "Épidémiologie",
    "SMD secondaires (thérapie-induits) : ≈ 10-20 %, pronostic plus sombre.",
    SFH, saisie=unique("+≈ 10-20 %", "≈ 70 %", "≈ 1 %", "≈ 50 %")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("smdy-o-evo1", "316-06", "maladies", "SMD : évolution et traitement", "truefalse", 4,
    "Évolution des myélodysplasies : vrai ou faux ?",
    ["Évaluer"],
    ["IPSS-R", "Transformation"],
    "Évolution",
    "Évolution dominée par les cytopénies et le risque de transformation en leucémie aiguë (≈ 25-30 % des patients), corrélé aux blastes médullaires et au caryotype (IPSS-R). Bas risque : traitement de l’anémie (agents stimulant l’érythropoïèse, transfusions). Haut risque : agents hypométhylants, allogreffe chez le sujet éligible.",
    SFH, saisie=vrai_faux("V Transformation en LA chez ≈ 25-30 % | Transformation en LA chez ≈ 95 %", "V Allogreffe chez le sujet éligible | Allogreffe chez chaque patient", "V Pronostic lié aux blastes médullaires | Pronostic sans lien avec les blastes")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("smdy-c-nfs1", "316-03", "biologie", "Hémogramme des myélodysplasies", "truefalse", 3,
    "Syndromes myélodysplasiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cytopénies", "Âgé"],
    "Hémogramme",
    "Anémie macrocytaire arégénérative, isolée ou avec autres cytopénies ; le frottis montre des anomalies morphologiques (anomalies de segmentation des neutrophiles) ; monocytose dans les formes frontières ; on élimine une carence en vitamine B12 ou folates ; diagnostic au myélogramme avec caryotype médullaire.",
    SFH, saisie=vrai_faux("V Anémie macrocytaire arégénérative | Anémie microcytaire régénérative", "V Carence en B12 à éliminer | Carence en B12 confirme le diagnostic", "V Diagnostic au myélogramme | Diagnostic au scanner")))
C(Carte("smdy-c-nfs2", "316-03", "biologie", "Démarche devant une anémie macrocytaire", "order", 3,
    "Anémie macrocytaire arégénérative du sujet âgé : démarche ?",
    ["Éliminer carence B12 et folates", "Frottis sanguin", "Myélogramme avec caryotype"],
    ["Macrocytose", "Moelle"],
    "Étapes",
    "Éliminer une carence en vitamine B12 ou folates, une cause toxique, puis frottis (anomalies morphologiques), puis myélogramme avec caryotype médullaire.",
    SFH, saisie=ordre("Éliminer carence B12 et folates", "Frottis sanguin", "Myélogramme avec caryotype")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("smdy-q2-dd1", "316-05", "biologie", "Dysmyélopoïèse : diagnostic différentiel", "multiple", 4,
    "Suspicion de syndrome myélodysplasique : causes de dysplasie réactionnelle à éliminer ?",
    ["Carence en B12 ou folates", "Alcoolisme", "Chimiothérapie récente", "Carence en cuivre"],
    ["Moelle", "Dysplasie"],
    "Différentiel",
    "Une dysplasie peut être réactionnelle : carence en B12/folates, en cuivre (chirurgie bariatrique), alcool, hépatopathie, chimiothérapie récente, facteurs de croissance, VIH. Bilan : B12, folates, ferritine, électrophorèse des protéines, bilan hépatique, sérologie VIH, avant myélogramme et caryotype médullaire.",
    SFH, saisie=multiple("+Carence en B12 ou folates", "+Alcoolisme", "+Chimiothérapie récente", "+Carence en cuivre", "Hypothyroïdie", "Hypercalcémie")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("smdy-s2-def1", "316-01", "maladies", "Syndromes myélodysplasiques", "truefalse", 3,
    "Âge et hémogramme des myélodysplasies : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Sujet âgé"],
    "Définition",
    "Les syndromes myélodysplasiques sont des hémopathies clonales avec hématopoïèse inefficace : moelle riche contrastant avec des cytopénies périphériques (anémie macrocytaire arégénérative surtout), dysplasie, risque d’évolution en leucémie aiguë. Âge médian ≈ 70-75 ans, légère prédominance masculine. Pronostic évalué par l’IPSS-R.",
    SFH, saisie=vrai_faux("V Moelle riche, sang pauvre | Moelle pauvre, sang riche", "V Anémie macrocytaire | Anémie microcytaire", "V Âge médian ≈ 70-75 ans | Âge médian ≈ 20 ans")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("smdy-u2-mye1", "316-04", "biologie", "Myélogramme des SMD", "truefalse", 3,
    "Myélogramme des syndromes myélodysplasiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Dysplasie"],
    "Blastes",
    "Le myélogramme est indispensable : moelle de richesse normale ou augmentée, signes de dysplasie, blastes < 20 % (sinon leucémie aiguë, OMS) ; la classification ICC 2022 crée une catégorie SMD/LAM entre 10 et 19 %. Sidéroblastes en couronne ≥ 15 %, ou ≥ 5 % avec mutation de SF3B1. Caryotype médullaire : del(5q), monosomie 7.",
    OMS, saisie=vrai_faux("V Moelle souvent riche | Moelle constamment pauvre", "V Leucémie aiguë si blastes ≥ 20 % | Leucémie aiguë si blastes ≥ 5 %", "V Caryotype médullaire indispensable | Caryotype sanguin suffisant")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("smdy-x2-eti1", "316-02", "etiologies", "Causes des syndromes myélodysplasiques", "multiple", 2,
    "Syndromes myélodysplasiques secondaires : causes ?",
    ["Agents alkylants", "Benzène", "Mutation germinale de GATA2"],
    ["Moelle", "Clone"],
    "Secondaire",
    "SMD surtout primitifs du sujet âgé (accumulation de mutations, hématopoïèse clonale). Secondaires (pronostic plus sombre) : chimiothérapie (alkylants, inhibiteurs de topo-isomérase II), radiothérapie, benzène, tabac. Prédispositions constitutionnelles : mutations germinales de GATA2, Fanconi.",
    SFH, saisie=multiple("+Agents alkylants", "+Benzène", "+Mutation germinale de GATA2", "Carence martiale", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("smdy-z2-rx1", "316-05", "etiologies", "Dysplasies réactionnelles", "multiple", 2,
    "Dysplasie réactionnelle : causes toxiques ou carentielles rares ?",
    ["Carence en cuivre", "Alcoolisme", "Méthotrexate"],
    ["Moelle", "Macrocytose"],
    "Réactionnel",
    "Une dysplasie peut être réactionnelle : carence en B12 ou folates (y compris après chirurgie bariatrique), carence en cuivre, alcool, VIH, médicaments (méthotrexate, chimiothérapie), facteurs de croissance. Bilan : B12, folates, TSH, bilan hépatique, électrophorèse des protéines ; myélogramme avec caryotype médullaire.",
    SFH, saisie=multiple("+Carence en cuivre", "+Alcoolisme", "+Méthotrexate", "Hémochromatose", "Carence martiale")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("smdy-c3-tox1", "316-03", "etiologies", "SMD : causes secondaires", "multiple", 3,
    "Syndrome myélodysplasique secondaire : causes ?",
    ["Chimiothérapie antérieure", "Exposition au benzène", "Radiothérapie"],
    ["Moelle", "Toxique"],
    "Causes",
    "SMD : anémie macrocytaire arégénérative, souvent associée à d’autres cytopénies, monocytose dans les formes frontières ; le frottis montre des anomalies morphologiques (dysgranulopoïèse : anomalies de segmentation des neutrophiles type pseudo-Pelger-Huët, dégranulation) ; SMD secondaires : une cause médicamenteuse (chimiothérapie, alkylants), une cause toxique (benzène), radiothérapie.",
    SFH, saisie=multiple("+Chimiothérapie antérieure", "+Exposition au benzène", "+Radiothérapie", "Hémolyse chronique", "Carence en vitamine C")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("smdy-d3-eti1", "316-02", "etiologies", "SMD secondaires", "multiple", 2,
    "Myélodysplasie secondaire : quelles expositions rechercher ?",
    ["Agents alkylants", "Radiothérapie", "Benzène"],
    ["Moelle", "Dysplasie"],
    "Causes",
    "Étiologies des SMD : le plus souvent primitifs, liés à l’âge (médiane ≈ 70 ans, hématopoïèse clonale) ; secondaires (≈ 10-20 %) : chimiothérapie (agents alkylants, inhibiteurs de topo-isomérase II), radiothérapie, benzène, tabac ; prédispositions constitutionnelles rares (Fanconi, GATA2).",
    SFH, saisie=multiple("+Agents alkylants", "+Radiothérapie", "+Benzène", "Hémodialyse au long cours", "Carence en vitamine C")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("smdy-f3-mac1", "316-05", "biologie", "Macrocytose : bilan avant myélodysplasie", "multiple", 2,
    "Anémie macrocytaire : causes à éliminer avant myélogramme ?",
    ["Carence en vitamine B12", "Hypothyroïdie", "Alcoolisme"],
    ["Sang", "Macrocytose"],
    "Bilan",
    "Anémie macrocytaire arégénérative : éliminer d’abord carence en B12 et folates, alcoolisme, hypothyroïdie, hépatopathie, médicaments (méthotrexate, hydroxyurée) ; puis myélogramme pour rechercher un syndrome myélodysplasique (dysmyélopoïèse, blastes < 20 %) chez le sujet âgé.",
    SFH, saisie=multiple("+Carence en vitamine B12", "+Hypothyroïdie", "+Alcoolisme", "Carence martiale", "Thalassémie mineure")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("smdy-g3-frot1", "316-03", "biologie", "SMD : bicytopénie", "unique", 3,
    "Syndrome myélodysplasique : examen confirmant le diagnostic ?",
    ["Myélogramme avec caryotype"],
    ["Moelle", "Dysplasie"],
    "Examen",
    "Syndrome myélodysplasique : cytopénies (anémie macrocytaire arégénérative surtout), dysplasie au frottis (polynucléaires dégranulés, pseudo-Pelger) ; confirmation par myélogramme (dysmyélopoïèse, blastes < 20 %, sidéroblastes en couronne) avec caryotype médullaire (pronostic, score IPSS-R).",
    OMS, saisie=unique("+Myélogramme avec caryotype", "Électrophorèse de l’hémoglobine", "Scanner thoraco-abdominal", "Dosage de l’érythropoïétine")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("smdy-j3-eti1", "316-02", "etiologies", "SMD : étiologies", "multiple", 3,
    "Syndromes myélodysplasiques : causes ?",
    ["Inhibiteurs de topo-isomérase II", "Anémie de Fanconi", "Mutations germinales de GATA2"],
    ["Moelle", "Âge"],
    "SMD",
    "SMD primitifs surtout liés à l’âge (accumulation de mutations, hématopoïèse clonale) ; secondaires (pronostic plus sombre) : chimiothérapie (alkylants, inhibiteurs de topo-isomérase II), radiothérapie, benzène ; prédispositions constitutionnelles : anémie de Fanconi, mutations germinales de GATA2, trisomie 21.",
    SFH, saisie=multiple("+Inhibiteurs de topo-isomérase II", "+Anémie de Fanconi", "+Mutations germinales de GATA2", "Hémodialyse au long cours", "Carence en vitamine C")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("smdy-l3-dd1", "316-05", "biologie", "Myélodysplasie : diagnostic différentiel", "multiple", 2,
    "Anémie macrocytaire arégénérative : bilan avant d’évoquer un syndrome myélodysplasique ?",
    ["Vitamine B12 et folates", "Recherche de médicaments myélotoxiques", "TSH"],
    ["Moelle", "Anémie"],
    "Différentiel",
    "Anémie macrocytaire arégénérative : éliminer d’abord les causes curables (carence en B12 ou folates, y compris après chirurgie bariatrique, carence en cuivre, alcool, hypothyroïdie, médicaments myélotoxiques, bilan martial pour une carence mixte, électrophorèse des protéines) ; une dysplasie peut être réactionnelle ; puis myélogramme avec caryotype médullaire pour rechercher un syndrome myélodysplasique.",
    SFH, saisie=multiple("+Vitamine B12 et folates", "+Recherche de médicaments myélotoxiques", "+TSH", "Électromyogramme", "Ferritine seule")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("smdy-n3-hgr1", "316-03", "biologie", "Myélodysplasie : hémogramme", "truefalse", 2,
    "Syndromes myélodysplasiques : hémogramme et frottis, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Cytopénies"],
    "Hémogramme",
    "Syndromes myélodysplasiques : anémie normocytaire ou macrocytaire arégénérative (la plus fréquente), associée ou non à neutropénie et thrombopénie ; frottis : anomalies morphologiques (dysgranulopoïèse, anomalies de segmentation des neutrophiles type pseudo-Pelger-Huët), monocytose dans les formes frontières ; myélogramme : sidéroblastes en couronne possibles ; pronostic par le score IPSS-R ; éliminer une cause médicamenteuse ou toxique.",
    SFH, saisie=vrai_faux("V Anémie arégénérative | Anémie régénérative", "V Aspect pseudo-Pelger-Huët | Neutrophiles hypersegmentés exclusifs", "F Anémie microcytaire habituelle | Anémie normo- ou macrocytaire")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("smdy-o3-ddx1", "316-05", "biologie", "Macrocytose : bilan différentiel", "order", 2,
    "Anémie macrocytaire arégénérative : remettre le bilan dans l’ordre",
    ["Ordre"],
    ["Macrocytose", "Bilan"],
    "Différentiel",
    "Anémie macrocytaire arégénérative : éliminer d’abord les causes curables : carence en B12 ou folates (y compris après chirurgie bariatrique), alcool, hypothyroïdie, médicaments (méthotrexate, hydroxyurée, chimiothérapie récente), bilan hépatique ; une dysplasie peut être réactionnelle ; puis myélogramme avec caryotype médullaire pour rechercher un syndrome myélodysplasique.",
    SFH, saisie=ordre("Réticulocytes", "Vitamine B12, folates, TSH", "Bilan hépatique et alcool", "Myélogramme avec caryotype")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("smdy-q3-cu1", "316-05", "biologie", "Dysplasie réactionnelle : cuivre", "unique", 2,
    "Anémie macrocytaire après chirurgie bariatrique : carence rare à doser ?",
    ["Cuivre"],
    ["Moelle", "Carence"],
    "Carence",
    "Avant d’évoquer un syndrome myélodysplasique, éliminer d’abord les causes curables de cytopénies et de dysplasie réactionnelle : carences en B12 et folates, carence en cuivre (y compris après chirurgie bariatrique), alcool, médicaments (méthotrexate), VIH, hypothyroïdie ; puis myélogramme avec caryotype médullaire.",
    SFH, saisie=unique("+Cuivre", "Iode", "Fluor", "Sélénium")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("smdy-r3-mye1", "316-05", "biologie", "Syndrome myélodysplasique : examen clé", "unique", 2,
    "Suspicion de syndrome myélodysplasique : examen diagnostique clé ?",
    ["Myélogramme avec caryotype"],
    ["Moelle", "Cytopénie"],
    "Examen clé",
    "Devant une cytopénie inexpliquée (souvent anémie macrocytaire arégénérative du sujet âgé) : éliminer d’abord les causes curables (carences en B12, folates, cuivre, y compris après chirurgie bariatrique, alcool, médicaments) car une dysplasie peut être réactionnelle ; puis myélogramme avec caryotype médullaire pour rechercher un syndrome myélodysplasique.",
    SFH, saisie=unique("+Myélogramme avec caryotype", "Biopsie ganglionnaire", "Électrophorèse des protéines", "Scanner thoraco-abdominal")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-316-01", "316-01", "maladies", "Myélodysplasie", "unique", 5,
    "Syndrome myélodysplasique : proportion de blastes médullaires à ne pas dépasser ?",
    ["20 %"],
    ["Au-delà : leucémie aiguë", "Myélogramme"],
    "Fréquence",
    "≥ 20 % de blastes : leucémie aiguë myéloïde.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+20 %", "1 %", "5 %", "50 %")))
C(Carte("v70-316-02", "316-01", "maladies", "Myélodysplasie", "unique", 4,
    "Myélodysplasie : quel âge est typique ?",
    ["Après 70 ans"],
    ["Anémie macrocytaire", "Rare chez le jeune"],
    "Repère",
    "Âge médian ≈ 70-75 ans.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Après 70 ans", "Vers 20 ans", "Vers 30 ans", "Vers 40 ans")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-316-03", "316-01", "scores", "Myélodysplasie", "unique", 7,
    "Myélodysplasie : quel score guide le pronostic ?",
    ["IPSS-R"],
    ["Caryotype, blastes, cytopénies", "Cinq groupes"],
    "Évaluation",
    "Bas risque : traiter l’anémie ; haut risque : azacitidine ou allogreffe.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+IPSS-R", "Ann Arbor", "FLIPI", "Sokal")))
C(Carte("v70-316-04", "316-01", "medicaments", "Myélodysplasie", "unique", 6,
    "SMD de bas risque anémique : quel traitement en première ligne ?",
    ["Érythropoïétine"],
    ["EPO sérique < 500", "Hémoglobine < 10"],
    "Repère",
    "Transfusions et chélation si échec.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Érythropoïétine", "Vitamine B12", "Corticoïdes", "Hydroxyurée")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-316-05", "316-06", "medicaments", "Syndrome myélodysplasique", "unique", 8,
    "SMD avec délétion 5q isolée : quel médicament ?",
    ["Lénalidomide"],
    ["Femme âgée", "Plaquettes hautes"],
    "Traitement",
    "Diminue nettement les transfusions.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Lénalidomide", "Imatinib", "Ruxolitinib", "Vitamine B12")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-316-06", "316-04", "biologie", "Myélodysplasies", "unique", 7,
    "Sidéroblastes en couronne : quel gène muté ?",
    ["SF3B1"],
    ["Bon pronostic", "Luspatercept"],
    "Génétique",
    "Épissage de l’ARN.",
    ("Khoury JD et al. The 5th edition of the WHO Classification of Haematolymphoid Tumours: myeloid neoplasms. Leukemia 2022;36:1703-19", "https://doi.org/10.1038/s41375-022-01613-1"), saisie=unique("+SF3B1", "BCR-ABL", "JAK2", "FLT3")))
C(Carte("v71-316-01", "316-06", "medicaments", "Myélodysplasie de haut risque", "unique", 8,
    "Myélodysplasie de haut risque non éligible à l’allogreffe : quel traitement de fond ?",
    ["Azacitidine"],
    ["Agent hypométhylant", "Injections sous-cutanées mensuelles"],
    "Traitement",
    "L’agent hypométhylant prolonge la survie des formes de haut risque. Les formes de faible risque relèvent surtout de l’érythropoïétine et des transfusions.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Azacitidine", "Imatinib", "Rituximab", "Hydroxycarbamide")))
C(Carte("v71-316-02", "316-06", "biologie", "SMD anémique", "unique", 7,
    "SMD anémique : quel dosage prédit la réponse à l’érythropoïétine ?",
    ["EPO sérique"],
    ["Avant traitement", "Valeur basse favorable"],
    "Dosage",
    "Un taux d’EPO bas (moins de 200 à 500 UI/L) et peu de transfusions annoncent une bonne réponse.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+EPO sérique", "Fer sérique", "Bilirubine", "Vitamine D")))
C(Carte("v71-316-03", "316-06", "biologie", "SMD transfusé", "unique", 7,
    "SMD très transfusé : à partir de quelle ferritine discuter un chélateur ?",
    ["1 000 µg/L"],
    ["Surcharge en fer", "Espérance de vie suffisante"],
    "Seuil",
    "La chélation se discute vers 20 culots ou une ferritine supérieure à 1 000 µg/L, chez les patients de faible risque.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+1 000 µg/L", "30 µg/L", "100 µg/L", "300 µg/L")))
C(Carte("v71-316-04", "316-06", "biologie", "SMD et caryotype", "unique", 8,
    "SMD : quelle anomalie chromosomique isolée est de mauvais pronostic ?",
    ["Monosomie 7"],
    ["IPSS-R", "Caryotype médullaire"],
    "Anomalie",
    "Monosomie 7 et caryotype complexe sont défavorables. La délétion 5q isolée et la perte de l’Y sont favorables.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Monosomie 7", "Délétion 5q", "Délétion 20q", "Perte du chromosome Y")))
C(Carte("v71-316-05", "316-06", "medicaments", "SMD à sidéroblastes", "unique", 9,
    "SMD avec sidéroblastes en couronne dépendant des transfusions : quel médicament ?",
    ["Luspatercept"],
    ["Mutation SF3B1", "Maturation érythroïde"],
    "Molécule",
    "Le luspatercept favorise la fin de la maturation des érythroblastes. Il réduit les transfusions dans les SMD de bas risque.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Luspatercept", "Rituximab", "Imatinib", "Ruxolitinib")))
C(Carte("v71-316-06", "316-01", "maladies", "Hématopoïèse clonale", "unique", 9,
    "Mutation myéloïde sanguine sans cytopénie ni dysplasie : quel nom ?",
    ["Hématopoïèse clonale (CHIP)"],
    ["Fréquente avec l’âge", "Risque cardiovasculaire"],
    "Nom",
    "CHIP : clone muté d’au moins 2 % sans cytopénie. Il augmente le risque d’hémopathie et de maladies cardiovasculaires.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Hématopoïèse clonale (CHIP)", "SMD de bas risque", "Leucémie aiguë", "Aplasie médullaire")))
C(Carte("v71-316-07", "316-03", "maladies", "Couronne de fer", "unique", 7,
    "Quelle hémopathie montre des sidéroblastes en couronne ?",
    ["Syndrome myélodysplasique"],
    ["Coloration de Perls", "Mutation SF3B1"],
    "Hémopathie",
    "Cette forme a un pronostic plutôt favorable.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Syndrome myélodysplasique", "Thalassémie", "Anémie ferriprive", "Leucémie lymphoïde chronique")))
C(Carte("v71-316-08", "316-06", "medicaments", "Réveiller des gènes éteints", "unique", 3,
    "Quel agent hypométhylant retarde la leucémie aiguë dans une myélodysplasie grave ?",
    ["Azacitidine"],
    ["Sept jours par mois", "Voie sous-cutanée"],
    "Médicament",
    "Il se donne sept jours par mois, sous la peau.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Azacitidine", "Cytarabine à forte dose", "Lénalidomide", "Méthotrexate")))
C(Carte("v71-316-09", "316-06", "medicaments", "Une injection toutes les trois semaines", "unique", 3,
    "Mutation SF3B1 et anémie transfusée : quelle injection toutes les trois semaines ?",
    ["Luspatercept"],
    ["Érythropoïèse terminale", "Sidéroblastes en couronne"],
    "Médicament",
    "Il libère les dernières étapes de l’érythropoïèse.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Luspatercept", "Romiplostim", "Filgrastim", "Eltrombopag")))
C(Carte("v71-316-10", "316-06", "medicaments", "Un immunomodulateur ciblé", "unique", 2,
    "Myélodysplasie transfusée à délétion 5q : quel immunomodulateur oral ?",
    ["Lénalidomide"],
    ["Tératogène", "Cytopénies les premières semaines"],
    "Médicament",
    "Il est tératogène et impose un programme de prévention.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Lénalidomide", "Azacitidine", "Luspatercept", "Hydroxycarbamide")))
C(Carte("v71-316-11", "316-06", "seuils", "Le fer des culots", "unique", 2,
    "Myélodysplasie transfusée au long cours : quelle ferritine fait discuter le déférasirox ?",
    ["1 000 µg/L"],
    ["Cœur et foie menacés", "IRM hépatique"],
    "Seuil",
    "Vingt à trente culots suffisent à l’atteindre.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+1 000 µg/L", "50 µg/L", "300 µg/L", "10 000 µg/L")))
C(Carte("v71-316-12", "316-06", "biologie", "Le chromosome qui manque", "unique", 3,
    "Quelle perte chromosomique isolée assombrit le pronostic d’une myélodysplasie ?",
    ["Monosomie 7"],
    ["Caryotype médullaire", "Score IPSS-R"],
    "Anomalie",
    "Elle classe le caryotype en pronostic défavorable.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Monosomie 7", "Perte du chromosome Y", "Délétion 20q", "Délétion 5q isolée")))
C(Carte("v71-316-13", "316-06", "biologie", "Prédire la réponse", "unique", 2,
    "Anémie d’une myélodysplasie de faible risque : quel dosage guide l’injection hebdomadaire ?",
    ["EPO sérique"],
    ["Moins de 500 UI/L", "Faible besoin transfusionnel"],
    "Dosage",
    "Au-dessous de 500 UI/L, la réponse est probable.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+EPO sérique", "Haptoglobine", "Vitamine B12", "Hepcidine")))
C(Carte("v71-316-14", "316-03", "biologie", "Des blancs trop pâles", "unique", 2,
    "Hémogramme évocateur d’un SMD : quelle anomalie des globules blancs ?",
    ["Des polynucléaires dégranulés"],
    ["Frottis", "Dysgranulopoïèse"],
    "Anomalie",
    "L’anémie est macrocytaire et arégénérative.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Des polynucléaires dégranulés", "Des lymphocytes hyperbasophiles", "Des éosinophiles vacuolés", "Des monocytes binucléés")))
C(Carte("v71-316-15", "316-03", "etiologies", "Vingt ans de station-service", "unique", 2,
    "Syndrome myélodysplasique secondaire : quelle cause professionnelle ?",
    ["Une exposition au benzène"],
    ["Hydrocarbures", "Tableau n° 4"],
    "Cause",
    "Chimiothérapie et radiothérapie antérieures sont les autres causes.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Une exposition au benzène", "Une exposition au bruit", "Une exposition au froid", "Une exposition à la farine")))
C(Carte("v71-316-16", "316-01", "biologie", "Un clone sans maladie", "unique", 9,
    "Variant DNMT3A à 4 % dans le sang, NFS normale à 72 ans : quelle situation ?",
    ["Une hématopoïèse clonale (CHIP)"],
    ["Risque cardiovasculaire", "Moins de 1 % par an"],
    "Situation",
    "Le risque de progression hématologique est de 0,5 à 1 % par an.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Une hématopoïèse clonale (CHIP)", "Une leucémie aiguë", "Une myélodysplasie", "Une aplasie médullaire")))
C(Carte("v71-316-17", "316-01", "scores", "Blastes, caryotype, cytopénies", "unique", 7,
    "Anémie macrocytaire avec dysplasie à la moelle : quel index pronostique calculer ?",
    ["L’IPSS-R"],
    ["Cinq catégories", "Azacitidine si haut risque"],
    "Index",
    "Une version moléculaire intègre désormais les mutations.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+L’IPSS-R", "L’ISS", "Le FLIPI", "Le score de Sokal")))
C(Carte("v71-316-18", "316-04", "mecanismes", "Un gène d’épissage", "unique", 7,
    "Luspatercept : quelle mutation annonce une bonne réponse ?",
    ["SF3B1"],
    ["Épissage de l’ARN", "Coloration de Perls"],
    "Gène",
    "Le pronostic est plutôt favorable.",
    ("Khoury JD et al. The 5th edition of the WHO Classification of Haematolymphoid Tumours: myeloid neoplasms. Leukemia 2022;36:1703-19", "https://doi.org/10.1038/s41375-022-01613-1"), saisie=unique("+SF3B1", "JAK2", "BCR::ABL1", "FLT3")))
C(Carte("v71-316-19", "316-05", "etiologies", "Avant la moelle", "unique", 6,
    "Macrocytose, pancytopénie modérée : quelle carence écarter avant de parler de myélodysplasie ?",
    ["Une carence en B12"],
    ["Mégaloblastes", "Homocystéine"],
    "Carence",
    "Elle peut mimer une dysplasie à la ponction médullaire.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Une carence en B12", "Une carence en fer", "Une carence en vitamine C", "Une carence en iode")))
C(Carte("v71-316-20", "316-05", "biologie", "Un diagnostic par élimination", "unique", 6,
    "Grands globules rouges et cytopénie : quelle carence éliminer avant un SMD ?",
    ["Une carence en B12"],
    ["Réticulocytes bas", "Folates dosés aussi"],
    "Carence",
    "L’alcool et le méthotrexate donnent aussi une macrocytose.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Une carence en B12", "Une carence en zinc", "Une carence en vitamine C", "Une carence en iode")))
C(Carte("v71-316-21", "316-05", "biologie", "Avant de ponctionner", "unique", 6,
    "Cytopénie macrocytaire : que faut-il éliminer avant d’évoquer un SMD ?",
    ["Une carence en B12"],
    ["Alcool et médicaments aussi", "Moelle trompeuse"],
    "À éliminer",
    "Une moelle carencée peut simuler une dysplasie.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Une carence en B12", "Un déficit en G6PD", "Un manque de zinc", "Une thalassémie")))
C(Carte("v71-316-22", "316-01", "complications", "Vingt pour cent", "unique", 6,
    "Myélodysplasie : au-delà de 20 % de blastes, de quoi parle-t-on ?",
    ["Leucémie aiguë myéloïde"],
    ["Transformation", "IPSS-R"],
    "Maladie",
    "Un tiers environ des malades évoluent ainsi.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Leucémie aiguë myéloïde", "Lymphome de Hodgkin", "Myélome indolent", "Leucémie lymphoïde chronique")))
C(Carte("v71-316-23", "316-01", "medicaments", "Une injection par semaine", "unique", 6,
    "Myélodysplasie peu évoluée, hémoglobine à 8,5 : quelle injection hebdomadaire ?",
    ["Érythropoïétine"],
    ["Taux sérique bas", "Moins de transfusions"],
    "Traitement",
    "Le résultat s’apprécie après huit à douze semaines.",
    ("Société française d’hématologie · Référentiel, item 316 Syndromes myélodysplasiques", "https://www.sfh.hematologie.net"), saisie=unique("+Érythropoïétine", "Vitamine B12", "Immunoglobulines", "Interféron")))
