"""Item 28 · Infection urinaire au cours de la grossesse."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SPILF = ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com")
CNGOF = ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr")

LOT = Lot(items=[28], theme={28: "gyn"}, icone={28: "bladder"}, etiquette={28: "IU et grossesse"})
C = LOT.cartes.append

C(Carte("iug-facteurs", "28-01", "mecanismes", "Facteurs favorisants", "multi", 1,
    "Facteurs favorisant les infections urinaires pendant la grossesse ?",
    ["Progestérone, compression urétérale, glycosurie"],
    ["Hormones", "Utérus"],
    "Physiopathologie",
    "Facteurs : imprégnation progestéronique (relâchement des fibres musculaires lisses, dilatation des uretères et stase), compression des uretères par l’utérus gravide (surtout à droite, d’où la fréquence des pyélonéphrites droites), modifications physico-chimiques de l’urine (glycosurie, pH alcalin, aminoacidurie), raccourcissement relatif de l’urètre et modifications de l’immunité. Facteurs de risque : antécédents d’infection urinaire, uropathie, diabète, bas niveau socio-économique.",
    CNGOF, saisie=multiple("+Effet myorelaxant de la progestérone", "+Compression urétérale par l’utérus", "+Glycosurie physiologique", "+Antécédent d’infection urinaire", "Acidification marquée des urines", "Augmentation du tonus vésical")))
C(Carte("iug-germes", "28-02", "germes", "Germes des IU gravidiques", "single", 1,
    "Germe le plus fréquent des infections urinaires gravidiques ?",
    ["Escherichia coli"],
    ["Entérobactérie", "Streptocoque"],
    "Germes",
    "Escherichia coli est responsable d’environ 70 à 85 % des infections urinaires gravidiques. Autres : autres entérobactéries (Klebsiella, Proteus, Enterobacter), entérocoques, Streptococcus agalactiae (streptocoque du groupe B : une bactériurie à SGB pendant la grossesse impose une antibioprophylaxie per-partum), Staphylococcus saprophyticus.",
    SPILF, saisie=unique("+Escherichia coli", "Staphylococcus aureus", "Pseudomonas aeruginosa", "Chlamydia trachomatis", "Candida albicans")))
C(Carte("iug-colonisation-def", "28-03", "seuils", "Colonisation urinaire gravidique", "single", 2,
    "Colonisation urinaire gravidique : critère de bactériurie ?",
    ["≥ 10⁵ UFC/mL, même germe"],
    ["Asymptomatique", "Seuil"],
    "Définition",
    "Colonisation urinaire gravidique (bactériurie asymptomatique) : femme enceinte sans signe clinique, ECBU avec bactériurie ≥ 10⁵ UFC/mL d’un même germe. Pendant la grossesse, une seule culture positive suffit (contrairement à la population générale où deux cultures sont nécessaires). La leucocyturie n’est pas requise. Non traitée, elle évolue vers une pyélonéphrite dans 20 à 40 % des cas.",
    SPILF, saisie=unique("+≥ 10⁵ UFC/mL, même germe", "≥ 10³ UFC/mL avec leucocyturie", "≥ 10⁸ UFC/mL sur deux cultures", "Bactériurie quelle que soit la quantité")))
C(Carte("iug-depistage", "28-04", "prises-en-charge", "Dépistage de la colonisation gravidique", "multi", 2,
    "Dépistage de la colonisation urinaire gravidique : vrais énoncés ?",
    ["BU mensuelle dès le 4e mois"],
    ["Risque", "Bactériurie"],
    "Dépistage",
    "Femme sans facteur de risque : bandelette urinaire mensuelle à partir du 4e mois ; ECBU si leucocytes ou nitrites positifs. Femme à risque (uropathie, diabète, antécédent de cystite récidivante) : ECBU d’emblée à la première consultation puis mensuel. Toute colonisation gravidique est traitée, d’emblée selon l’antibiogramme, avec ECBU de contrôle 8 à 10 jours après la fin du traitement puis surveillance mensuelle jusqu’à l’accouchement.",
    SPILF, saisie=multiple("+Bandelette mensuelle à partir du 4e mois", "+ECBU mensuel si facteur de risque", "+Traitement systématique", "+ECBU de contrôle après traitement", "Pas de traitement si asymptomatique", "Antibiothérapie probabiliste sans antibiogramme")))
C(Carte("iug-colonisation-ttt", "28-05", "medicaments", "Traitement de la colonisation gravidique", "order", 2,
    "Classez les antibiotiques de la colonisation gravidique par ordre de préférence.",
    ["Amoxicilline, pivmécillinam, fosfomycine, triméthoprime"],
    ["Antibiogramme", "Spectre"],
    "Traitement",
    "Colonisation gravidique : traitement adapté à l’antibiogramme, par ordre de préférence (SPILF 2015) : amoxicilline 7 jours, pivmécillinam 7 jours, fosfomycine-trométamol dose unique, triméthoprime 7 jours (à éviter avant 12 SA), puis nitrofurantoïne, cotrimoxazole (éviter au 1er trimestre), amoxicilline-acide clavulanique, céfixime ou ciprofloxacine. Préférer le spectre le plus étroit.",
    SPILF, saisie=ordre("Amoxicilline", "Pivmécillinam", "Fosfomycine-trométamol", "Triméthoprime")))
C(Carte("iug-cystite-clinique", "28-06", "signes", "Cystite gravidique : clinique", "multi", 1,
    "Signes de cystite aiguë gravidique ?",
    ["Brûlures, pollakiurie, sans fièvre ni lombalgie"],
    ["Mictionnels", "Fièvre"],
    "Cystite",
    "Cystite gravidique : signes fonctionnels urinaires (brûlures mictionnelles, pollakiurie, impériosités, parfois hématurie, douleurs hypogastriques), sans fièvre ni douleur lombaire. Rechercher des contractions utérines. La présence de fièvre ou d’une douleur lombaire oriente vers une pyélonéphrite.",
    CNGOF, saisie=multiple("+Brûlures mictionnelles", "+Pollakiurie", "+Absence de fièvre", "+Impériosités mictionnelles", "Fièvre à 39 °C", "Douleur lombaire franche")))
C(Carte("iug-cystite-bio", "28-07", "biologie", "Cystite gravidique : biologie", "truefalse", 2,
    "Diagnostic biologique de la cystite gravidique : vrai ou faux ?",
    ["ECBU systématique, BU insuffisante"],
    ["Leucocyturie", "Seuil"],
    "Biologie",
    "Un ECBU est toujours réalisé, avant l’antibiothérapie (la bandelette ne suffit pas). Seuils : leucocyturie ≥ 10⁴/mL et bactériurie ≥ 10³ UFC/mL pour E. coli et S. saprophyticus, ≥ 10⁴ UFC/mL pour les autres entérobactéries et entérocoques. Le traitement est débuté sans attendre le résultat.",
    SPILF, saisie=vrai_faux("V Un ECBU est obligatoire | Un ECBU est facultatif", "V Le seuil pour E. coli est 10³ UFC/mL", "V Le traitement débute sans attendre l’antibiogramme | Le traitement attend le résultat de l’antibiogramme", "F Une bandelette positive suffit au diagnostic | Une bandelette positive impose un ECBU", "F Le seuil est 10⁵ UFC/mL quel que soit le germe")))
C(Carte("iug-cystite-ttt", "28-08", "medicaments", "Cystite gravidique : traitement", "single", 2,
    "Antibiotique probabiliste de première intention d’une cystite gravidique ?",
    ["Fosfomycine-trométamol"],
    ["Dose unique", "Relais"],
    "Traitement",
    "Cystite gravidique : traitement probabiliste immédiat par fosfomycine-trométamol en dose unique (1re intention), pivmécillinam 7 jours en 2e intention, puis adaptation à l’antibiogramme (amoxicilline, triméthoprime après 12 SA…), durée totale 7 jours sauf fosfomycine. ECBU de contrôle 8 à 10 jours après la fin du traitement puis ECBU mensuel jusqu’à l’accouchement. Les fluoroquinolones ne sont pas de première intention.",
    SPILF, saisie=unique("+Fosfomycine-trométamol", "Ofloxacine", "Ciprofloxacine 3 jours", "Doxycycline", "Gentamicine")))
C(Carte("iug-pna-clinique", "28-09", "signes", "Pyélonéphrite gravidique : clinique", "multi", 1,
    "Signes de pyélonéphrite aiguë gravidique ?",
    ["Fièvre, douleur lombaire, signes urinaires"],
    ["Côté", "Utérus"],
    "PNA",
    "Pyélonéphrite gravidique : fièvre > 38 °C, frissons, douleur lombaire (le plus souvent droite), signes de cystite inconstants, parfois troubles digestifs. Rechercher des signes de gravité (sepsis, choc) et une menace d’accouchement prématuré (contractions utérines, modifications cervicales). Hospitalisation habituelle, avec surveillance obstétricale (rythme cardiaque fœtal).",
    CNGOF, saisie=multiple("+Fièvre avec frissons", "+Douleur lombaire droite", "+Contractions utérines possibles", "+Risque d’accouchement prématuré", "Absence de fièvre", "Prise en charge ambulatoire")))
C(Carte("iug-pna-bio", "28-10", "biologie", "Pyélonéphrite gravidique : biologie", "multi", 2,
    "Examens biologiques d’une pyélonéphrite gravidique ?",
    ["ECBU, hémocultures, NFS, CRP, créatinine"],
    ["Avant antibiotique", "Retentissement"],
    "Biologie",
    "ECBU avant antibiothérapie (leucocyturie ≥ 10⁴/mL, bactériurie ≥ 10³ UFC/mL pour E. coli, ≥ 10⁴ pour les autres), hémocultures, NFS, CRP, créatinine (avec ionogramme) pour évaluer le retentissement. Bilan obstétrical associé (monitoring fœtal, échographie obstétricale si besoin).",
    SPILF, saisie=multiple("+ECBU avant antibiothérapie", "+Hémocultures", "+CRP", "+Créatininémie", "Uroscanner", "Dosage de la procalcitonine")))
C(Carte("iug-pna-ttt", "28-11", "medicaments", "Pyélonéphrite gravidique : traitement", "multi", 3,
    "Traitement de la pyélonéphrite aiguë gravidique ?",
    ["C3G IV puis relais adapté, 10-14 jours"],
    ["C3G injectable", "Traitement prolongé"],
    "Traitement",
    "Hospitalisation initiale (habituelle). Antibiothérapie probabiliste par C3G parentérale (céfotaxime ou ceftriaxone), avec aminoside (amikacine) si signes de gravité ; relais oral adapté à l’antibiogramme après 48 h d’apyrexie (amoxicilline, amoxicilline-acide clavulanique, céfixime, cotrimoxazole à éviter au 1er trimestre). Durée totale 10 à 14 jours. Fluoroquinolones seulement en l’absence d’alternative. ECBU de contrôle 8 à 10 jours après la fin puis mensuel.",
    SPILF, saisie=multiple("+Céfotaxime ou ceftriaxone en probabiliste", "+Aminoside si signes de gravité", "+Relais selon l’antibiogramme", "+Durée totale de 10 à 14 jours", "Fosfomycine dose unique", "Fluoroquinolone de première intention")))
C(Carte("iug-imagerie", "28-12", "imagerie", "Imagerie des IU gravidiques", "sort", 2,
    "Imagerie indiquée ou non indiquée ?",
    ["PNA gravidique : échographie rénale"],
    ["Obstacle", "Irradiation"],
    "Imagerie",
    "Pyélonéphrite gravidique : échographie des voies urinaires (recherche d’un obstacle ou d’une dilatation pathologique, sachant qu’une dilatation modérée à droite est physiologique), urgente si signes de gravité. Pas d’imagerie pour une colonisation ou une cystite gravidique. Le scanner (irradiant, produit de contraste) est évité ; l’IRM sans gadolinium est possible si l’échographie ne suffit pas.",
    SPILF, saisie=tri("Indiquée", "Non indiquée", a=["Échographie rénale pour une PNA", "Échographie urgente si sepsis"], b=["Imagerie pour une colonisation", "Imagerie pour une cystite simple", "Uroscanner de première intention"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "iug-facteurs": "lot-028-01",
    "iug-germes": "lot-028-02",
    "iug-colonisation-def": "lot-028-03",
    "iug-depistage": "lot-028-04",
    "iug-colonisation-ttt": "lot-028-05",
    "iug-cystite-clinique": "lot-028-06",
    "iug-cystite-bio": "lot-028-07",
    "iug-cystite-ttt": "lot-028-08",
    "iug-pna-clinique": "lot-028-09",
    "iug-imagerie": "lot-028-12"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("iug-w-colon", "28-04", "medicaments", "Colonisation urinaire gravidique", "single", 6,
    "Colonisation urinaire gravidique : conduite ?",
    ["Antibiotique selon l’antibiogramme"],
    ["Traitement adapté", "Pas de probabiliste", "Contrôle"],
    "Traitement",
    "Colonisation gravidique (bactériurie ≥ 10^5 UFC/mL sans symptôme) : dépistage mensuel par BU dès le 4e mois (ECBU si facteur de risque) ; traitement selon l’antibiogramme (amoxicilline 1re intention) puis ECBU de contrôle.",
    SPILF, saisie=unique("+Antibiotique selon l’antibiogramme", "Abstention", "Fluoroquinolone probabiliste", "Antibioprophylaxie continue jusqu’au terme")))
C(Carte("iug-ov2-adap", "028-08", "medicaments", "Cystite gravidique : traitement adapté", "unique", 3,
    "Cystite gravidique, E. coli sensible à l’amoxicilline : traitement adapté ?",
    ["Amoxicilline 7 jours"],
    ["Grossesse", "Antibiogramme"],
    "Adapté",
    "Cystite gravidique : fosfomycine-trométamol en dose unique en probabiliste (2e intention : pivmécillinam), puis selon l’antibiogramme, par ordre de préférence : amoxicilline, pivmécillinam, fosfomycine-trométamol, triméthoprime (à éviter les 2 premiers mois) ; durée 7 jours sauf fosfomycine ; ECBU de contrôle 8 à 10 jours après, puis mensuel.",
    SPILF, saisie=unique("+Amoxicilline 7 jours", "Ofloxacine 3 jours", "Doxycycline 7 jours", "Amoxicilline dose unique")))
C(Carte("iug-w-cyst-clin", "28-06", "signes", "Clinique de la cystite gravidique", "single", 6,
    "Cystite gravidique : signe clinique typique ?",
    ["Brûlures mictionnelles sans fièvre"],
    ["Pollakiurie", "Apyrexie", "Urgenturie"],
    "Signes urinaires",
    "Cystite gravidique : brûlures mictionnelles, pollakiurie, urgenturie, hématurie possible, sans fièvre ni douleur lombaire ; toujours confirmer par ECBU.",
    CNGOF, saisie=unique("+Brûlures mictionnelles sans fièvre", "Fièvre à 40 °C", "Douleur lombaire", "Contractions utérines douloureuses régulières")))
C(Carte("iug-w-cyst-bio", "28-07", "biologie", "Biologie de la cystite gravidique", "single", 6,
    "Cystite gravidique à E. coli : seuil de bactériurie à l’ECBU ?",
    ["≥ 10^3 UFC/mL"],
    ["Leucocyturie", "Escherichia coli", "Symptômes"],
    "Seuil",
    "Cystite : leucocyturie ≥ 10^4/mL et bactériurie ≥ 10^3 UFC/mL pour E. coli et S. saprophyticus (≥ 10^4 pour les autres) chez la femme ; ECBU obligatoire pendant la grossesse.",
    SPILF, saisie=unique("+≥ 10^3 UFC/mL", "≥ 10^1 UFC/mL", "≥ 10^7 UFC/mL", "≥ 10^9 UFC/mL")))
C(Carte("iug-w-pna-clin", "28-09", "signes", "Clinique de la pyélonéphrite gravidique", "single", 6,
    "Pyélonéphrite de la grossesse : quel rein est surtout touché ?",
    ["Droit"],
    ["Dextrorotation", "Compression urétérale", "Lombaire"],
    "Latéralité",
    "Pyélonéphrite gravidique : fièvre, frissons, douleur lombaire (plus souvent droite, dextrorotation utérine), signes urinaires ; risque de MAP et de sepsis ; hospitalisation.",
    CNGOF, saisie=unique("+Droit", "Gauche", "Bilatéral", "Indifférent")))
C(Carte("iug-w-pna-bio", "28-10", "biologie", "Biologie de la pyélonéphrite gravidique", "single", 6,
    "Pyélonéphrite gravidique : examen bactériologique associé à l’ECBU ?",
    ["Hémocultures"],
    ["Bactériémie", "Fièvre", "Sepsis"],
    "Prélèvement sanguin",
    "PNA gravidique : ECBU, hémocultures, NFS, CRP, créatininémie ; échographie rénale ; enregistrement cardiotocographique et évaluation obstétricale (MAP).",
    SPILF, saisie=unique("+Hémocultures", "Coproculture", "Prélèvement de gorge", "Sérologie de la toxoplasmose")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("iug-e-pna1", "028-09", "signes", "PNA gravidique : cystite", "truefalse", 3,
    "Pyélonéphrite aiguë gravidique : vrai ou faux ?",
    ["Fièvre, douleur lombaire, signes urinaires inconstants"],
    ["Uretère", "Compression", "Progestérone"],
    "Fréquence",
    "Pyélonéphrite gravidique : fièvre, douleur lombaire (souvent droite), signes de cystite inconstants, parfois troubles digestifs ; ECBU avant antibiotiques et échographie rénale.",
    SPILF, saisie=vrai_faux("F Des signes de cystite sont présents dans la plupart des cas | Les signes de cystite peuvent manquer",
                           "V La douleur lombaire siège plus souvent à droite | La douleur lombaire siège plus souvent à gauche",
                           "V Des troubles digestifs peuvent s’y associer | Des troubles digestifs excluent ce diagnostic")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("iug-b-cys1", "028-06", "signes", "Cystite gravidique : clinique", "single", 4,
    "Femme enceinte, brûlures mictionnelles, apyrétique, sans douleur lombaire : diagnostic ?",
    ["Cystite gravidique"],
    ["Signes fonctionnels", "Grossesse"],
    "Diagnostic",
    "Cystite gravidique : signes fonctionnels urinaires (brûlures, pollakiurie), douleurs hypogastriques, sans fièvre ni douleur lombaire ; la présence de fièvre ou d’une douleur lombaire oriente vers une pyélonéphrite. Rechercher des contractions utérines.",
    SPILF, saisie=unique("+Cystite gravidique", "Pyélonéphrite aiguë gravidique", "Colonisation urinaire gravidique", "Menace d’accouchement prématuré")))
C(Carte("iug-b-cys2", "028-06", "signes", "Cystite gravidique : examen", "single", 5,
    "Cystite pendant la grossesse : à rechercher à l’examen ?",
    ["Contractions utérines"],
    ["Prématurité", "Obstétrical"],
    "Retentissement",
    "Toute infection urinaire gravidique fait rechercher des contractions utérines (menace d’accouchement prématuré).",
    CNGOF, saisie=unique("+Contractions utérines", "Œdèmes des membres inférieurs", "Souffle cardiaque maternel", "Adénopathies inguinales")))
C(Carte("iug-b-pna1", "028-10", "biologie", "ECBU gravidique", "single", 4,
    "PNA gravidique à E. coli : seuil de bactériurie ?",
    ["≥ 10³ UFC/mL"],
    ["Escherichia", "Leucocyturie"],
    "Seuil",
    "PNA gravidique : ECBU (leucocyturie ≥ 10⁴/mL, bactériurie ≥ 10³ UFC/mL pour E. coli et S. saprophyticus, ≥ 10⁴ pour les autres), hémocultures, NFS, CRP, créatinine ; échographie rénale pour évaluer le retentissement (dilatation, obstacle). Bilan obstétrical associé : monitoring, échographie obstétricale si besoin.",
    SPILF, saisie=unique("+≥ 10³ UFC/mL", "≥ 10⁷ UFC/mL", "≥ 10 UFC/mL", "≥ 10⁶ UFC/mL")))
C(Carte("iug-b-pna2", "028-10", "imagerie", "PNA gravidique : imagerie", "single", 5,
    "PNA gravidique : imagerie ?",
    ["Échographie rénale"],
    ["Dilatation", "Retentissement"],
    "Examen",
    "Échographie rénale pour évaluer le retentissement (dilatation, obstacle) ; pas de scanner injecté.",
    SPILF, saisie=unique("+Échographie rénale", "Uroscanner injecté en urgence", "Urographie intraveineuse", "Scintigraphie rénale DMSA")))
C(Carte("iug-b-pna3", "028-10", "biologie", "PNA gravidique : obstétrique", "multi", 5,
    "PNA gravidique : bilan obstétrical associé ?",
    ["Monitoring, échographie obstétricale"],
    ["Fœtus", "Contractions"],
    "Fœtal",
    "Bilan obstétrical : enregistrement cardiotocographique, recherche de contractions, échographie obstétricale si besoin, col.",
    CNGOF, saisie=multiple("+Enregistrement cardiotocographique", "+Échographie obstétricale", "+Examen du col", "Amniocentèse de principe", "Dosage de la β-hCG")))
C(Carte("iug-b-trt2", "028-08", "prises-en-charge", "Cystite gravidique : 2e intention", "single", 5,
    "Cystite gravidique : 2e intention probabiliste ?",
    ["Pivmécillinam 7 jours"],
    ["Bêtalactamine", "Durée"],
    "Molécule",
    "En 2e intention : pivmécillinam 7 jours, puis adaptation à l’antibiogramme.",
    SPILF, saisie=unique("+Pivmécillinam 7 jours", "Ofloxacine 3 jours", "Cotrimoxazole au 1er trimestre", "Gentamicine IV 10 jours")))
C(Carte("iug-b-trt3", "028-08", "prises-en-charge", "Cystite gravidique : contrôle", "single", 5,
    "Cystite gravidique traitée : ECBU de contrôle quand ?",
    ["8 à 10 jours après la fin"],
    ["Guérison", "Mensuel"],
    "Suivi",
    "ECBU de contrôle 8 à 10 jours après la fin du traitement, puis mensuel jusqu’à l’accouchement.",
    SPILF, saisie=unique("+8 à 10 jours après la fin", "Le lendemain du début du traitement", "À l’accouchement", "Six mois après le traitement")))
C(Carte("iug-b-trt4", "028-08", "prises-en-charge", "Triméthoprime et grossesse", "single", 5,
    "Triméthoprime chez la femme enceinte : à partir de quand ?",
    ["Après 12 SA"],
    ["Antifolique", "Premier trimestre"],
    "Terme",
    "Le triméthoprime, antifolique, est évité au premier trimestre ; utilisable après 12 SA.",
    CNGOF, saisie=unique("+Après 12 SA", "Dès la conception", "Après 37 SA", "Au post-partum")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("iug-n-col1", "028-04", "biologie", "Colonisation gravidique : seuil", "single", 4,
    "Colonisation urinaire gravidique : définition ?",
    ["Bactériurie ≥ 10^5 sans symptôme"],
    ["Monomicrobienne", "Asymptomatique"],
    "Seuil",
    "Colonisation gravidique : bactériurie ≥ 10^5 UFC/mL d’un seul germe sans symptôme. Dépistage par bandelette mensuelle à partir du 4e mois (nitrites positifs ou leucocytes → ECBU), ou ECBU d’emblée à la première consultation si antécédent de cystite récidivante ou uropathie. Traitement adapté à l’antibiogramme (amoxicilline 1re intention si sensible, fosfomycine…), puis surveillance mensuelle jusqu’à l’accouchement.",
    SPILF, saisie=unique("+Bactériurie ≥ 10^5 sans symptôme", "Leucocyturie isolée", "Bactériurie ≥ 10^3 avec fièvre", "Nitrites positifs à la bandelette")))
C(Carte("iug-n-col2", "028-04", "prises-en-charge", "Suivi après traitement", "single", 5,
    "Colonisation gravidique traitée : surveillance ?",
    ["ECBU mensuel jusqu’à l’accouchement"],
    ["Récidive", "Pyélonéphrite"],
    "Suivi",
    "Après traitement, ECBU de contrôle puis mensuel jusqu’à l’accouchement (risque de pyélonéphrite).",
    CNGOF, saisie=unique("+ECBU mensuel jusqu’à l’accouchement", "Pas de contrôle", "Échographie rénale mensuelle", "Bandelette à l’accouchement")))
C(Carte("iug-n-col3", "028-04", "prises-en-charge", "Dépistage ciblé", "single", 4,
    "Antécédent de cystites récidivantes, début de grossesse : dépistage ?",
    ["ECBU dès la 1re consultation"],
    ["Risque", "Mensuel"],
    "Dépistage",
    "Chez la femme à risque (cystites récidivantes, uropathie, diabète), ECBU d’emblée à la première consultation puis mensuel.",
    SPILF, saisie=unique("+ECBU dès la 1re consultation", "Bandelette au 9e mois", "Dépistage au 3e trimestre", "Échographie rénale")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("iug-m-col1", "028-05", "medicaments", "Colonisation gravidique : traitement", "single", 5,
    "Colonisation urinaire gravidique à E. coli sensible : premier choix ?",
    ["Amoxicilline"],
    ["Antibiogramme", "Spectre"],
    "Choix",
    "Colonisation gravidique (SPILF 2015) : traitement adapté à l’antibiogramme, par ordre de préférence amoxicilline, pivmécillinam, fosfomycine-trométamol, puis triméthoprime (à éviter au 1er trimestre), nitrofurantoïne, cotrimoxazole, amoxicilline-acide clavulanique… Préférer le spectre le plus étroit.",
    SPILF, saisie=unique("+Amoxicilline", "Ceftriaxone", "Ofloxacine", "Imipénème")))
C(Carte("iug-m-col2", "028-03", "maladies", "Colonisation gravidique", "truefalse", 5,
    "Colonisation urinaire gravidique, définition et évolution : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bactériurie", "Asymptomatique"],
    "Notions",
    "Colonisation urinaire gravidique : bactériurie asymptomatique chez une femme enceinte sans signe clinique ; une seule culture positive suffit, contrairement à la population générale où deux cultures sont nécessaires ; elle évolue vers une pyélonéphrite dans 20 à 40 % des cas non traitée, d’où le traitement.",
    SPILF, saisie=vrai_faux("V Une seule culture positive suffit | Deux cultures positives sont nécessaires", "V Elle évolue vers une pyélonéphrite dans 20 à 40 % des cas | Elle évolue vers une pyélonéphrite dans moins de 1 % des cas", "V Elle se traite selon l’antibiogramme | Elle se surveille sans traitement")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("iug-t-bio1", "028-07", "biologie", "ECBU gravidique", "single", 4,
    "Cystite gravidique : seuil de leucocyturie ?",
    ["≥ 10^4/mL"],
    ["ECBU", "Bactériurie"],
    "Diagnostic",
    "Cystite gravidique : ECBU avant l’antibiothérapie ; leucocyturie ≥ 10^4/mL et bactériurie ≥ 10^3 UFC/mL (E. coli, S. saprophyticus) ou ≥ 10^4 pour les autres germes.",
    SPILF, saisie=unique("+≥ 10^4/mL", "≥ 10^2/mL", "≥ 10^6/mL", "≥ 10^8/mL")))
C(Carte("iug-t-germ1", "028-02", "germes", "Streptocoque B urinaire", "single", 4,
    "Bactériurie à SGB pendant la grossesse : conséquence ?",
    ["Antibioprophylaxie per-partum"],
    ["Agalactiae", "Nouveau-né"],
    "Germes",
    "Une bactériurie à streptocoque du groupe B pendant la grossesse est traitée et impose une antibioprophylaxie per-partum (prévention de l’infection néonatale) ; germes : E. coli, autres entérobactéries (Klebsiella, Proteus), S. saprophyticus, SGB.",
    SPILF, saisie=unique("+Antibioprophylaxie per-partum", "Césarienne programmée", "Surveillance sans traitement jusqu’au terme", "Interruption de grossesse")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("iug-o-pna1", "028-11", "prises-en-charge", "Pyélonéphrite gravidique", "multiple", 4,
    "Pyélonéphrite gravidique simple : prise en charge ?",
    ["C3G parentérale probabiliste", "Relais oral selon antibiogramme", "ECBU 8-10 jours après la fin"],
    ["Hospitalisation", "Contrôle"],
    "Traitement",
    "Hospitalisation initiale ; C3G parentérale (céfotaxime, ceftriaxone) puis relais oral adapté à l’antibiogramme après 48 h d’apyrexie ; durée 10-14 jours ; ECBU 8-10 jours après la fin puis mensuel jusqu’à l’accouchement. Fluoroquinolones seulement en l’absence d’alternative ; cotrimoxazole à éviter au 1er trimestre.",
    SPILF, saisie=multiple("+C3G parentérale probabiliste", "+Relais oral selon antibiogramme", "+ECBU 8-10 jours après la fin", "Fluoroquinolone orale", "Cotrimoxazole au premier trimestre")))
C(Carte("iug-o-pna2", "028-11", "medicaments", "Antibiotiques et grossesse", "truefalse", 4,
    "Antibiotiques des infections urinaires gravidiques : vrai ou faux ?",
    ["Évaluer"],
    ["Femme enceinte", "Tératogénicité"],
    "Choix",
    "Cotrimoxazole : à éviter au 1er trimestre (antifolate) ; fluoroquinolones : seulement si pas d’alternative ; amoxicilline, céphalosporines, fosfomycine et pivmécillinam sont utilisables.",
    SPILF, saisie=vrai_faux("V Cotrimoxazole à éviter au premier trimestre | Cotrimoxazole préféré au premier trimestre", "V Fluoroquinolone si pas d’alternative | Fluoroquinolone en première intention", "V Céphalosporines utilisables | Céphalosporines contre-indiquées")))
C(Carte("iug-o-fdr1", "028-01", "mecanismes", "Infection urinaire gravidique : facteurs favorisants", "multiple", 3,
    "Grossesse : facteurs favorisant l’infection urinaire ?",
    ["Relâchement musculaire par la progestérone", "Compression urétérale par l’utérus", "Urètre court"],
    ["Stase", "Dextrorotation"],
    "Physiopathologie",
    "La progestérone relâche les fibres musculaires lisses (stase urétérale), l’utérus gravide comprime l’uretère (surtout à droite, dextrorotation) ; l’urètre court de la femme facilite l’ascension des germes. La pyélonéphrite est plus souvent droite.",
    CNGOF, saisie=multiple("+Relâchement musculaire par la progestérone", "+Compression urétérale par l’utérus", "+Urètre court", "Hyperacidité des urines", "Baisse du débit de filtration")))
C(Carte("iug-o-fdr2", "028-01", "signes", "Côté de la pyélonéphrite gravidique", "unique", 3,
    "Pyélonéphrite gravidique : côté le plus souvent atteint ?",
    ["Droit"],
    ["Dextrorotation", "Uretère"],
    "Latéralité",
    "La dextrorotation de l’utérus gravide comprime davantage l’uretère droit : la dilatation pyélocalicielle et la pyélonéphrite sont plus souvent droites.",
    CNGOF, saisie=unique("+Droit", "Gauche", "Bilatéral d’emblée", "Sans prédominance")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("iug-l-img1", "028-12", "imagerie", "Imagerie et pyélonéphrite gravidique", "truefalse", 3,
    "Infection urinaire de la femme enceinte : imagerie, vrai ou faux ?",
    ["Évaluer"],
    ["Grossesse", "Rein"],
    "Imagerie",
    "Pyélonéphrite gravidique : échographie des voies urinaires à la recherche d’un obstacle ou d’une dilatation pathologique, sachant qu’une dilatation modérée à droite est physiologique ; l’IRM sans gadolinium est possible si l’échographie ne suffit pas ; on évite le scanner avec produit de contraste. Pas d’imagerie pour une cystite ou une colonisation.",
    CNGOF, saisie=vrai_faux("V Dilatation modérée à droite physiologique | Dilatation modérée à droite impose un drainage", "V IRM sans gadolinium possible | Uroscanner injecté en première intention", "V Pas d’imagerie pour une cystite | Échographie rénale pour une cystite simple")))
C(Carte("iug-l-img2", "028-12", "imagerie", "Examen de première intention", "unique", 3,
    "Pyélonéphrite gravidique : imagerie de première intention ?",
    ["Échographie des voies urinaires"],
    ["Grossesse", "Obstacle"],
    "Examen",
    "En cas de pyélonéphrite chez la femme enceinte, l’échographie des voies urinaires recherche un obstacle ou une dilatation pathologique ; l’IRM sans gadolinium est réservée aux cas où l’échographie ne suffit pas.",
    SPILF, saisie=unique("+Échographie des voies urinaires", "Uroscanner injecté", "Abdomen sans préparation", "Scintigraphie rénale au DMSA en urgence")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("iug-s2-cys1", "028-08", "medicaments", "Cystite gravidique : traitement", "truefalse", 3,
    "Cystite chez une femme enceinte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Vessie"],
    "Traitement",
    "Cystite gravidique : ECBU puis traitement probabiliste immédiat par fosfomycine-trométamol en dose unique, puis adaptation à l’antibiogramme (amoxicilline, pivmécillinam…) ; durée totale 7 jours sauf fosfomycine ; le triméthoprime est évité au premier trimestre ; les fluoroquinolones ne sont pas de première intention. ECBU de contrôle puis ECBU mensuel jusqu’à l’accouchement.",
    SPILF, saisie=vrai_faux("V Fosfomycine en probabiliste | Ofloxacine en probabiliste", "V ECBU mensuel ensuite | ECBU au terme seulement", "V Triméthoprime évité au 1er trimestre | Triméthoprime préféré au 1er trimestre")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("iug-u2-pna1", "028-10", "biologie", "Bilan d’une PNA gravidique", "multiple", 3,
    "Pyélonéphrite aiguë gravidique : examens du bilan initial ?",
    ["ECBU avant antibiotique", "Hémocultures", "NFS, CRP, créatinine avec ionogramme", "Échographie des voies urinaires"],
    ["Fièvre", "Lombes"],
    "Grossesse",
    "PNA gravidique : ECBU avant antibiothérapie, hémocultures, NFS, CRP, créatininémie avec ionogramme, échographie rénale (dilatation des cavités ; une dilatation droite modérée est physiologique), bilan obstétrical (monitoring, recherche de contractions). Pas de scanner injecté en première intention. Germes : E. coli surtout ; S. saprophyticus dans la cystite de la femme jeune.",
    SPILF, saisie=multiple("+ECBU avant antibiotique", "+Hémocultures", "+NFS, CRP, créatinine avec ionogramme", "+Échographie des voies urinaires", "Scanner abdominopelvien injecté", "Cystoscopie")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("iug-w2-col1", "028-04", "prises-en-charge", "Colonisation urinaire gravidique", "truefalse", 3,
    "Traiter une colonisation urinaire gravidique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Asymptomatique"],
    "Dépistage",
    "Dépistage mensuel par bandelette (leucocytes, nitrites positifs) à partir du 4e mois, ou ECBU mensuel si haut risque (uropathie, diabète, antécédent de cystite récidivante). Toute colonisation est traitée selon l’antibiogramme : amoxicilline 1re intention si sensible, sinon pivmécillinam, fosfomycine…, durée 7 jours (fosfomycine dose unique). ECBU de contrôle puis mensuel.",
    SPILF, saisie=vrai_faux("V Traitée même asymptomatique | Non traitée si asymptomatique", "V Amoxicilline si souche sensible | Fluoroquinolone de première intention", "V ECBU mensuel si uropathie | ECBU au 9e mois si uropathie")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("iug-x2-col1", "028-05", "medicaments", "Colonisation urinaire gravidique", "unique", 2,
    "Colonisation urinaire gravidique : antibiothérapie ?",
    ["Selon les sensibilités du germe"],
    ["Grossesse", "Urine"],
    "Spectre",
    "Colonisation urinaire gravidique : traitement adapté à l’antibiogramme, spectre le plus étroit : amoxicilline en 1re intention, puis pivmécillinam, fosfomycine-trométamol, triméthoprime (à éviter avant 12 SA), nitrofurantoïne, amoxicilline-acide clavulanique, céfixime.",
    SPILF, saisie=unique("+Selon les sensibilités du germe", "Ofloxacine empirique", "Abstention thérapeutique", "Ceftriaxone probabiliste prolongée")))
C(Carte("iug-x2-sgb1", "028-02", "germes", "Streptocoque B et grossesse", "truefalse", 2,
    "Bactériurie gravidique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Urine"],
    "Germes",
    "Germes : Escherichia coli surtout, autres entérobactéries (Klebsiella, Proteus), Staphylococcus saprophyticus, Streptococcus agalactiae. Une bactériurie à streptocoque B pendant la grossesse est traitée et impose une antibioprophylaxie per-partum (prévention de l’infection néonatale).",
    SPILF, saisie=vrai_faux("V E. coli au premier rang | Klebsiella au premier rang", "V Streptocoque B : traité | Streptocoque B : ignoré", "V Streptocoque B : antibioprophylaxie per-partum | Streptocoque B : sans conséquence à l’accouchement")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("iug-b3-cys1", "028-08", "medicaments", "Cystite gravidique : durée et adaptation", "truefalse", 2,
    "Cystite gravidique : traitement et suivi, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Urines"],
    "Traitement",
    "Cystite gravidique : ECBU puis traitement probabiliste immédiat par fosfomycine-trométamol en dose unique (2e intention pivmécillinam), puis adaptation à l’antibiogramme, durée totale 7 jours sauf fosfomycine ; triméthoprime après 12 SA ; les fluoroquinolones ne sont pas de première intention ; ECBU de contrôle 8 à 10 jours après la fin.",
    SPILF, saisie=vrai_faux("V Adaptation à l’antibiogramme | Pas d’ECBU avant traitement", "V Fluoroquinolones hors 1re intention | Fluoroquinolones en 1re intention", "V ECBU de contrôle | Pas de contrôle si asymptomatique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("iug-c3-cys2", "028-06", "signes", "Cystite gravidique : signes", "truefalse", 2,
    "Signes de cystite gravidique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Urines"],
    "Signes",
    "Cystite aiguë gravidique : signes fonctionnels urinaires (brûlures, pollakiurie), douleurs hypogastriques, hématurie possible, sans fièvre ni douleur lombaire ; fièvre ou douleur lombaire oriente vers une pyélonéphrite ; rechercher des contractions (menace d’accouchement prématuré).",
    SPILF, saisie=vrai_faux("V Hématurie possible | Hématurie exclut le diagnostic", "V Sans fièvre | Fièvre habituelle", "V Rechercher des contractions | Contractions sans intérêt")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("iug-d3-dil1", "028-10", "imagerie", "PNA gravidique : échographie", "unique", 2,
    "PNA gravidique : dilatation pyélocalicielle droite modérée à l’échographie ?",
    ["Souvent physiologique"],
    ["Rein", "Grossesse"],
    "Interprétation",
    "PNA gravidique : ECBU, hémocultures, NFS, CRP, créatinine ; échographie rénale (dilatation des cavités, obstacle, abcès : une dilatation droite modérée est physiologique) ; pas de scanner injecté en première intention ; bilan obstétrical : recherche de contractions, monitoring, échographie obstétricale ; germe : E. coli surtout (S. saprophyticus dans la cystite de la femme jeune).",
    CNGOF, saisie=unique("+Souvent physiologique", "Obstacle à drainer en urgence", "Abcès rénal", "Indication à un scanner injecté")))
C(Carte("iug-d3-colo1", "028-03", "biologie", "Colonisation gravidique : leucocyturie", "truefalse", 2,
    "Bactériurie asymptomatique gravidique : critères et conduite, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Urine", "Grossesse"],
    "Critères",
    "Colonisation urinaire gravidique : bactériurie asymptomatique chez une femme enceinte sans signe clinique, ≥ 10⁵ UFC/mL d’un même germe ; la leucocyturie n’est pas requise ; pendant la grossesse, toute colonisation est traitée (antibiothérapie adaptée à l’antibiogramme), dépistage mensuel par bandelette dès le 4e mois.",
    SPILF, saisie=vrai_faux("V Leucocyturie non requise | Leucocyturie indispensable", "V Traitement antibiotique | Abstention thérapeutique", "F Seuil de 10³ UFC/mL | Seuil de 10⁵ UFC/mL")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("iug-e3-ctrl1", "028-05", "prises-en-charge", "Colonisation gravidique : suivi", "unique", 2,
    "Colonisation urinaire gravidique traitée : suivi ?",
    ["ECBU mensuel jusqu’à l’accouchement"],
    ["Grossesse", "Urine"],
    "Suivi",
    "Colonisation urinaire gravidique : traitement selon l’antibiogramme pendant 7 jours (amoxicilline, pivmécillinam, fosfomycine trométamol en dose unique, triméthoprime après le 1er trimestre, nitrofurantoïne, cotrimoxazole) ; ECBU de contrôle 8 à 10 jours après la fin du traitement puis ECBU mensuel jusqu’à l’accouchement.",
    SPILF, saisie=unique("+ECBU mensuel jusqu’à l’accouchement", "Contrôle inutile", "ECBU seulement au 9e mois", "Bandelette urinaire hebdomadaire isolée")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("iug-i3-cyst1", "028-06", "signes", "Cystite gravidique : diagnostic", "truefalse", 2,
    "Cystite aiguë gravidique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Urines"],
    "Cystite",
    "Cystite aiguë gravidique : signes fonctionnels urinaires (pollakiurie, brûlures), douleurs hypogastriques, sans fièvre ni douleur lombaire ; toujours confirmer par ECBU ; l’association d’une fièvre ou d’une douleur lombaire oriente vers une pyélonéphrite ; risque de menace d’accouchement prématuré.",
    SPILF, saisie=vrai_faux("V Confirmer par ECBU | Bandelette suffisante sans ECBU", "V Sans fièvre ni douleur lombaire | Fièvre et douleur lombaire de règle", "F Pas de risque obstétrical | Risque de menace d’accouchement prématuré")))
C(Carte("iug-i3-pna1", "028-10", "imagerie", "PNA gravidique : bilan", "truefalse", 2,
    "Pyélonéphrite chez une femme enceinte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Rein"],
    "Bilan",
    "PNA gravidique : ECBU, hémocultures, NFS-CRP, créatinine ; échographie rénale pour évaluer le retentissement et rechercher un obstacle (une dilatation droite modérée est physiologique) ; pas de scanner injecté en première intention ; évaluation obstétricale (recherche de contractions) ; hospitalisation.",
    SPILF, saisie=vrai_faux("V Dilatation droite modérée physiologique | Dilatation droite modérée pathologique", "V Échographie rénale | Scanner injecté en première intention", "F Pas d’évaluation obstétricale | Recherche de contractions utérines")))
C(Carte("iug-i3-ctrt1", "028-08", "medicaments", "Cystite gravidique : traitement", "truefalse", 2,
    "Traitement de la cystite gravidique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Urines"],
    "Traitement",
    "Cystite gravidique : traitement probabiliste immédiat par fosfomycine-trométamol en dose unique ; pivmécillinam 7 jours en 2e intention ; adaptation à l’antibiogramme (amoxicilline, triméthoprime après 12 SA…) ; durée totale 7 jours sauf fosfomycine ; ECBU de contrôle.",
    SPILF, saisie=vrai_faux("V Fosfomycine en dose unique en première intention | Fluoroquinolone en première intention", "V Pivmécillinam en 2e intention | Nitrofurantoïne en 1re intention", "F Attendre l’antibiogramme pour traiter | Traitement probabiliste immédiat")))
C(Carte("iug-ov2-kleb", "028-07", "seuils", "Cystite gravidique : seuil hors E. coli", "unique", 3,
    "Cystite gravidique à Klebsiella pneumoniae : seuil de bactériurie significatif ?",
    ["≥ 10^4 UFC/mL"],
    ["Grossesse", "ECBU", "Entérobactérie"],
    "Seuil",
    "Seuils de bactériurie chez la femme, enceinte ou non : ≥ 10^3 UFC/mL pour E. coli et S. saprophyticus, ≥ 10^4 UFC/mL pour les autres entérobactéries (Klebsiella, Proteus…), les entérocoques et les autres bactéries ; leucocyturie ≥ 10^4/mL.",
    SPILF, saisie=unique("+≥ 10^4 UFC/mL", "≥ 10^3 UFC/mL", "≥ 10^5 UFC/mL", "≥ 10^2 UFC/mL")))
C(Carte("iug-i3-pnac1", "028-09", "signes", "PNA gravidique : clinique", "multiple", 2,
    "Pyélonéphrite gravidique : éléments cliniques à rechercher ?",
    ["Contractions utérines", "Modifications cervicales", "Rythme cardiaque fœtal"],
    ["Grossesse", "Rein"],
    "Clinique",
    "Pyélonéphrite gravidique : fièvre, douleur lombaire ; rechercher des signes de gravité et une menace d’accouchement prématuré (contractions utérines, modifications cervicales), rythme cardiaque fœtal ; hospitalisation habituelle avec surveillance obstétricale.",
    CNGOF, saisie=multiple("+Contractions utérines", "+Modifications cervicales", "+Rythme cardiaque fœtal", "Protéinurie massive", "Mouvements actifs fœtaux absents depuis la conception")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("iug-j3-col1", "028-05", "medicaments", "Colonisation urinaire gravidique", "truefalse", 2,
    "Colonisation urinaire gravidique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Urine"],
    "Colonisation",
    "Colonisation urinaire gravidique : toujours traitée, traitement adapté à l’antibiogramme : par ordre de préférence amoxicilline, pivmécillinam, fosfomycine-trométamol dose unique, triméthoprime après le 1er trimestre, nitrofurantoïne, amoxicilline-acide clavulanique… Préférer le spectre le plus étroit ; ECBU de contrôle 8 à 10 jours après la fin du traitement puis mensuel.",
    SPILF, saisie=vrai_faux("V Traitement selon l’antibiogramme | Traitement probabiliste sans antibiogramme", "V Fosfomycine-trométamol en dose unique possible | Fosfomycine-trométamol pendant 14 jours", "F Triméthoprime au 1er trimestre | Triméthoprime après le 1er trimestre")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("iug-n3-cyst1", "028-08", "medicaments", "Cystite gravidique : traitement", "truefalse", 2,
    "Cystite aiguë gravidique : traitement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Urines"],
    "Traitement",
    "Cystite gravidique : antibiothérapie adaptée à l’antibiogramme d’emblée ou probabiliste par fosfomycine-trométamol en dose unique ; en deuxième intention pivmécillinam (7 jours) ; selon l’antibiogramme : amoxicilline, triméthoprime après 12 SA (antifolique), nitrofurantoïne, durée totale 7 jours sauf fosfomycine ; ECBU de contrôle 8-10 jours après puis mensuel.",
    SPILF, saisie=vrai_faux("V Fosfomycine en dose unique | Fosfomycine pendant 7 jours", "V ECBU de contrôle | Pas d’ECBU après traitement", "F Triméthoprime dès la conception | Triméthoprime après 12 SA")))
C(Carte("iug-n3-bio1", "028-07", "biologie", "Cystite gravidique : ECBU", "truefalse", 2,
    "Cystite gravidique : critères de l’ECBU, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "ECBU"],
    "ECBU",
    "Pendant la grossesse, la bandelette ne suffit pas : ECBU obligatoire ; leucocyturie ≥ 10^4/mL et bactériurie ≥ 10^3 UFC/mL pour E. coli et Staphylococcus saprophyticus, ≥ 10^4 UFC/mL pour les autres bactéries (≥ 10^5 dans la colonisation asymptomatique) ; E. coli est le germe le plus fréquent.",
    SPILF, saisie=vrai_faux("V Leucocyturie ≥ 10^4/mL | Leucocyturie ≥ 10^6/mL", "V E. coli : seuil 10^3 UFC/mL | E. coli : seuil 10^6 UFC/mL", "F Bandelette suffisante | ECBU indispensable")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("iug-o3-col1", "028-07", "biologie", "Colonisation urinaire gravidique", "truefalse", 2,
    "Colonisation urinaire pendant la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Bactériurie"],
    "Colonisation",
    "Colonisation urinaire gravidique : bactériurie ≥ 10^5 UFC/mL d’un même germe sur un seul ECBU, sans symptôme ; dépistage mensuel par bandelette à partir du 4e mois (ECBU si facteur de risque) ; elle doit être traitée pendant la grossesse (risque de pyélonéphrite et d’accouchement prématuré), avec ECBU de contrôle ; E. coli, Staphylococcus saprophyticus, streptocoque B.",
    SPILF, saisie=vrai_faux("V Traitée pendant la grossesse | Abstention pendant la grossesse", "V Seuil ≥ 10^5 UFC/mL | Seuil ≥ 10^2 UFC/mL", "F Dépistage inutile | Dépistage mensuel")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-028-01", "028-09", "signes", "Pyélonéphrite gravidique", "unique", 7,
    "Pyélonéphrite de la femme enceinte : quel signe à la percussion ?",
    ["Douleur costolombaire"],
    ["Fosse lombaire droite", "Fièvre"],
    "Sémiologie",
    "Hospitalisation initiale.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Douleur costolombaire", "Matité hépatique", "Tympanisme", "Douleur épaule gauche")))
C(Carte("v70-028-02", "028-09", "etiologies", "Pyélonéphrite gravidique", "unique", 7,
    "Grossesse : quelle hormone ralentit l’uretère ?",
    ["Progestérone"],
    ["Muscle lisse relâché", "Stase urinaire"],
    "Biologie",
    "Compression par l’utérus également.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Progestérone", "Ocytocine", "Prolactine", "Hormone de croissance")))
C(Carte("v70-028-03", "028-09", "complications", "Pyélonéphrite gravidique", "unique", 7,
    "Pyélonéphrite gravidique : quelle surveillance fœtale après 24 SA ?",
    ["Monitoring cardiaque"],
    ["Contractions utérines", "Tachycardie fœtale"],
    "Complication",
    "Échographie obstétricale également.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Monitoring cardiaque", "Amniocentèse", "Biopsie du trophoblaste", "EEG maternel")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-028-04", "028-01", "sante-publique", "Infections urinaires de la grossesse", "unique", 7,
    "Bactériurie asymptomatique non traitée : quel risque pour la mère ?",
    ["Pyélonéphrite"],
    ["20 à 40 % des cas", "Traitement systématique"],
    "Santé publique",
    "Prématurité aussi.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Pyélonéphrite", "Incontinence", "Cancer", "Cystocèle")))
C(Carte("v70-028-05", "028-01", "sante-publique", "Infections urinaires de la grossesse", "unique", 7,
    "Bandelette urinaire de dépistage : à quel rythme pendant la grossesse ?",
    ["Tous les mois dès 4 mois"],
    ["ECBU si positive", "ECBU d’emblée si haut risque"],
    "Santé publique",
    "Haut risque : uropathie, diabète.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Tous les mois dès 4 mois", "Une seule fois", "Chaque jour", "Au 9e mois seulement")))
C(Carte("v70-028-06", "028-06", "signes", "Infection urinaire gravidique", "unique", 7,
    "Colonisation gravidique non traitée : quelle évolution fréquente ?",
    ["Pyélonéphrite"],
    ["20 à 40 % des cas", "Deuxième moitié de grossesse"],
    "Sémiologie",
    "Risque de prématurité.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Pyélonéphrite", "Insuffisance rénale chronique", "Vaginose", "Cancer")))
C(Carte("v70-028-07", "028-11", "signes", "Pyélonéphrite gravidique", "unique", 7,
    "Pyélonéphrite gravidique après 25 SA : quel enregistrement demander ?",
    ["Rythme cardiaque fœtal"],
    ["Hospitalisation initiale", "Contractions fréquentes"],
    "Exploration",
    "Échographie obstétricale.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Rythme cardiaque fœtal", "Caryotype", "Score de Manning quotidien", "Amniocentèse")))
C(Carte("v71-028-01", "028-03", "signes", "Cystite gravidique", "unique", 4,
    "Femme enceinte, bactériurie significative : quel symptôme fait parler de cystite ?",
    ["Brûlures mictionnelles"],
    ["Absents dans la colonisation", "Bas appareil"],
    "Symptôme",
    "La colonisation est sans symptôme par définition. La fièvre et la douleur lombaire feraient évoquer une pyélonéphrite.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Brûlures mictionnelles", "Douleur lombaire fébrile", "Contractions régulières", "Œdèmes des jambes")))
C(Carte("v71-028-02", "028-03", "biologie", "Seuil de l’ECBU", "unique", 5,
    "ECBU d’une femme enceinte sans symptôme : à partir de quel compte bactérien traiter ?",
    ["10⁵ UFC/mL"],
    ["Un seul germe", "Leucocyturie facultative"],
    "Seuil",
    "En cas de cystite, le seuil est plus bas : 10³ UFC/mL pour E. coli.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+10⁵ UFC/mL", "10² UFC/mL", "10³ UFC/mL", "10⁸ UFC/mL")))
C(Carte("v71-028-03", "028-03", "signes", "Cystite gravidique", "unique", 4,
    "Colonisation ou cystite de la grossesse : quel symptôme les sépare ?",
    ["Brûlures mictionnelles"],
    ["Pollakiurie", "Traitement sans attendre"],
    "Symptôme",
    "Sans symptôme, on attend l’antibiogramme ; avec symptômes, on traite d’emblée par fosfomycine.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Brûlures mictionnelles", "Contractions", "Nausées", "Œdèmes")))
C(Carte("v71-028-04", "028-10", "imagerie", "Dilaté ou obstrué ?", "unique", 2,
    "Enceinte de 28 SA, fièvre et lombalgie droite : quelle imagerie sans rayon ?",
    ["Échographie rénale"],
    ["Dilatation droite physiologique", "Obstacle à écarter"],
    "Imagerie",
    "Une dilatation droite modérée est banale à ce terme.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Échographie rénale", "Uroscanner injecté", "Radiographie d’abdomen", "Urographie intraveineuse")))
C(Carte("v71-028-05", "028-10", "seuils", "Le seuil d’E. coli", "unique", 2,
    "E. coli et fièvre chez une femme enceinte : quelle bactériurie suffit au diagnostic ?",
    ["≥ 10³ UFC/mL"],
    ["Leucocyturie associée", "Hospitalisation initiale"],
    "Seuil",
    "Il vaut pour E. coli et Staphylococcus saprophyticus.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+≥ 10³ UFC/mL", "≥ 10 UFC/mL", "≥ 100 000 UFC/mL", "≥ 1 000 000 UFC/mL")))
C(Carte("v71-028-06", "028-02", "germes", "Un germe du tube digestif", "unique", 1,
    "Bandelette positive chez une femme enceinte : quelle bactérie attendre à l’ECBU ?",
    ["Escherichia coli"],
    ["Bacille à Gram négatif", "Flore digestive"],
    "Bactérie",
    "C’est un bacille à Gram négatif de la flore digestive.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Escherichia coli", "Streptococcus agalactiae", "Proteus mirabilis", "Staphylococcus saprophyticus")))
C(Carte("v71-028-07", "028-11", "imagerie", "Deux cœurs à surveiller", "unique", 1,
    "Fièvre et fosse lombaire douloureuse à 30 SA : quel enregistrement pour le bébé ?",
    ["Rythme cardiaque fœtal"],
    ["Contractions associées", "Menace d’accouchement prématuré"],
    "Enregistrement",
    "On cherche aussi des contractions.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Rythme cardiaque fœtal", "Électroencéphalogramme", "Holter maternel", "Tocométrie seule")))
C(Carte("v71-028-08", "028-04", "prises-en-charge", "Aucun signe, et pourtant on traite", "unique", 2,
    "ECBU mensuel positif chez une femme enceinte sans plainte : quelle conduite ?",
    ["Antibiotique selon l’antibiogramme"],
    ["Risque de pyélonéphrite", "Contrôle 8 à 10 jours après"],
    "Conduite",
    "Hors grossesse, on s’abstiendrait.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Antibiotique selon l’antibiogramme", "Abstention et contrôle après l’accouchement", "Fluoroquinolone d’emblée", "Sonde à demeure")))
C(Carte("v71-028-09", "028-04", "maladies", "Beaucoup de bactéries, aucune plainte", "unique", 2,
    "Seuil de culture et clinique muette au cours d’une grossesse : quelle définition retenir ?",
    ["Bactériurie ≥ 10^5 sans symptôme"],
    ["Un seul germe", "Deux à dix pour cent des grossesses"],
    "Définition",
    "Elle touche 2 à 10 % des grossesses.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Bactériurie ≥ 10^5 sans symptôme", "Leucocyturie isolée sans germe", "Bactériurie ≥ 10^2 avec brûlures", "Nitrites négatifs sans fièvre")))
C(Carte("v71-028-10", "028-04", "prises-en-charge", "Ne pas attendre le quatrième mois", "unique", 3,
    "Grossesse et diabète ou cystites à répétition : quel dépistage urinaire, à partir de quand ?",
    ["ECBU dès la 1re consultation"],
    ["Puis chaque mois", "Uropathie également"],
    "Dépistage",
    "On le répète ensuite tous les mois.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+ECBU dès la 1re consultation", "Bandelette au troisième trimestre", "Échographie rénale au 5e mois", "Aucun avant 28 SA")))
C(Carte("v71-028-11", "028-09", "signes", "Un côté plus exposé", "unique", 1,
    "Quel uretère l’utérus gravide comprime-t-il surtout ?",
    ["Droit"],
    ["Détroit supérieur", "Veine ovarienne dilatée"],
    "Côté",
    "L’utérus tourne vers ce côté en montant dans l’abdomen.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Droit", "Gauche", "Aucun des deux", "Les deux également")))
C(Carte("v71-028-12", "028-09", "signes", "Le rein sous le poing", "unique", 1,
    "Ébranlement du flanc chez une enceinte fébrile : que cherche-t-on ?",
    ["Douleur costolombaire"],
    ["Souvent à droite", "Manœuvre douce du poing"],
    "Signe",
    "Elle manque parfois, surtout au début.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Douleur costolombaire", "Matité déclive", "Contraction utérine", "Bruit hydroaérique")))
C(Carte("v71-028-13", "028-09", "mecanismes", "Le relâchement hormonal", "unique", 1,
    "Quelle hormone relâche le muscle lisse des voies urinaires gravides ?",
    ["Progestérone"],
    ["Péristaltisme ralenti", "Corps jaune puis placenta"],
    "Hormone",
    "La stase urinaire favorise la multiplication des bactéries.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Progestérone", "Ocytocine", "Prolactine", "Hormone lactogène placentaire")))
C(Carte("v71-028-14", "028-09", "prises-en-charge", "Deux tracés sur le papier", "unique", 1,
    "Fièvre maternelle à 30 SA : quel enregistrement vérifie le bien-être fœtal ?",
    ["Monitoring cardiaque"],
    ["Capteurs sur le ventre maternel", "Contractions tracées aussi"],
    "Enregistrement",
    "La fièvre maternelle accélère le cœur du fœtus.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Monitoring cardiaque", "Électroencéphalogramme", "Spirométrie", "Holter tensionnel")))
C(Carte("v71-028-15", "028-03", "biologie", "Sans globules blancs", "unique", 2,
    "Grossesse : que penser de l’absence de globules blancs devant 10⁶ E. coli ?",
    ["Leucocyturie non requise"],
    ["Sans symptôme", "Même germe"],
    "Critère",
    "Le compte bactérien suffit à définir la bactériurie asymptomatique gravidique.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Leucocyturie non requise", "Leucocyturie indispensable", "Résultat à refaire sous antibiotique", "Souillure certaine")))
C(Carte("v71-028-16", "028-03", "complications", "Négliger une culture", "unique", 2,
    "Colonisation urinaire gravidique non traitée : dans quelle proportion évolue-t-elle vers une pyélonéphrite ?",
    ["20 à 40 % des cas"],
    ["Stase urinaire", "Dépistage mensuel"],
    "Proportion",
    "C’est ce risque qui justifie le traitement, contrairement à la femme non enceinte.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+20 à 40 % des cas", "1 à 2 % des cas", "80 à 90 % des cas", "5 pour mille cas")))
C(Carte("v71-028-17", "028-07", "medicaments", "Neuf heures du matin", "unique", 2,
    "Cystite gravidique : quand débuter l’antibiotique ?",
    ["Aussitôt après l’ECBU"],
    ["Fosfomycine", "ECBU prélevé"],
    "Moment",
    "On adapte ensuite selon les résultats.",
    ("SPILF · Diagnostic et antibiothérapie des infections urinaires bactériennes communautaires de l’adulte (2015, actualisation 2017)", "https://www.infectiologie.com"), saisie=unique("+Aussitôt après l’ECBU", "Après l’échographie", "Après l’accouchement", "Après deux cultures")))
C(Carte("v71-028-18", "028-06", "complications", "Des bactéries silencieuses", "unique", 7,
    "Traiter une colonisation urinaire muette de la grossesse : que veut-on éviter ?",
    ["Pyélonéphrite"],
    ["ECBU mensuel", "Accouchement prématuré"],
    "Risque",
    "On traite donc sans attendre de symptôme.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Pyélonéphrite", "Glomérulonéphrite", "Lithiase coralliforme", "Cancer de vessie")))
C(Carte("v71-028-19", "028-01", "complications", "La fièvre après le silence", "unique", 7,
    "Colonisation urinaire de la grossesse laissée sans traitement : quelle complication rénale ?",
    ["Pyélonéphrite"],
    ["20 à 40 % des cas", "Menace d’accouchement prématuré"],
    "Complication",
    "C’est la raison du dépistage mensuel par bandelette.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Pyélonéphrite", "Lithiase coralliforme", "Glomérulonéphrite", "Nécrose corticale")))
C(Carte("v71-028-20", "028-01", "sante-publique", "Une bandelette par visite", "unique", 7,
    "Grossesse sans risque urinaire : à quelle fréquence chercher une colonisation ?",
    ["Tous les mois dès 4 mois"],
    ["Nitrites ou leucocytes", "ECBU si positive"],
    "Fréquence",
    "En cas de risque élevé, c’est un ECBU mensuel.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 28 Infection urinaire et grossesse", "https://www.cngof.fr"), saisie=unique("+Tous les mois dès 4 mois", "Une fois à terme", "Chaque semaine", "Uniquement si fièvre")))
